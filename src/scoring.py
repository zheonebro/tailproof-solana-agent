"""Deterministic scoring engine for TailProof.

Every number in a decision comes from a named input metric, so an alert can
be audited back to the CoinGecko snapshot and the Solana checks that produced
it. No LLM is involved in scoring.

Weights (total 100):
  - Liquidity & depth .......... 25
  - Buy/sell flow & volume ..... 25
  - On-chain safety (Solana) ... 30
  - Tradability (Jupiter) ...... 20

Hard gates:
  - ALERT_OPPORTUNITY requires mint AND freeze authority explicitly revoked.
  - A >30% liquidity drop inside 15 minutes is ALERT_RISK (drain).
  - No Jupiter sell route (token -> SOL) at a decent score is ALERT_RISK
    (honeypot / unsellable trap).
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field
from enum import Enum


class Decision(str, Enum):
    ALERT_OPPORTUNITY = "ALERT_OPPORTUNITY"
    ALERT_RISK = "ALERT_RISK"
    WATCHLIST = "WATCHLIST"
    IGNORE = "IGNORE"


@dataclass
class PoolMetrics:
    reserve_usd: float
    reserve_usd_15m_ago: float | None = None
    volume_h1_usd: float = 0.0
    buys_m15: int = 0
    sells_m15: int = 0
    buys_h1: int = 0
    sells_h1: int = 0
    pool_age_minutes: float = 0.0


@dataclass
class SafetyChecks:
    # None = check could not be completed (e.g. RPC failure). Unknown is
    # never treated as safe.
    mint_authority_revoked: bool | None = None
    freeze_authority_revoked: bool | None = None
    top10_holder_pct: float | None = None  # 0..100


@dataclass
class Tradability:
    buy_price_impact_pct: float | None = None   # SOL -> token, 1 SOL
    sell_route_exists: bool | None = None       # token -> SOL (reversed quote)
    sell_price_impact_pct: float | None = None


@dataclass
class ScoreResult:
    total: float
    components: dict[str, float]
    decision: Decision
    flags: list[str] = field(default_factory=list)
    reasons: list[str] = field(default_factory=list)


def _clamp(x: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return max(lo, min(hi, x))


def liquidity_score(m: PoolMetrics) -> tuple[float, list[str]]:
    reasons: list[str] = []
    if m.reserve_usd <= 0:
        return 0.0, ["reserve_in_usd is zero"]
    # Log scale: $5k -> 0 points, $100k -> full 25 points.
    frac = _clamp(math.log10(m.reserve_usd / 5_000) / math.log10(100_000 / 5_000))
    score = 25.0 * frac
    reasons.append(f"reserve_in_usd=${m.reserve_usd:,.0f} -> liquidity {score:.1f}/25")
    return score, reasons


def flow_score(m: PoolMetrics) -> tuple[float, list[str]]:
    reasons: list[str] = []
    buys, sells = m.buys_h1, m.sells_h1
    if buys + sells == 0:
        buys, sells = m.buys_m15, m.sells_m15
    total_tx = buys + sells
    if total_tx == 0:
        return 0.0, ["no transactions in window"]
    ratio = buys / total_tx
    # ratio 0.40 -> 0, 0.50 -> 12.5, 0.65 -> ~20, >=0.75 -> 25
    score = 25.0 * _clamp((ratio - 0.40) / 0.35)
    reasons.append(f"buy ratio {ratio:.2f} ({buys} buys / {sells} sells) -> flow {score:.1f}/25")
    # Wash-trading guard: hourly volume many times the reserve is not organic.
    if m.reserve_usd > 0:
        turnover = m.volume_h1_usd / m.reserve_usd
        if turnover > 6:
            score *= 0.25
            reasons.append(f"volume/reserve turnover {turnover:.1f}x > 6x -> wash penalty x0.25")
        elif turnover > 3:
            score *= 0.5
            reasons.append(f"volume/reserve turnover {turnover:.1f}x > 3x -> wash penalty x0.5")
    return score, reasons


def safety_score(s: SafetyChecks) -> tuple[float, list[str], list[str]]:
    reasons: list[str] = []
    flags: list[str] = []
    score = 0.0
    if s.mint_authority_revoked is True:
        score += 12.0
        reasons.append("mint authority revoked (+12)")
    elif s.mint_authority_revoked is False:
        flags.append("MINT_AUTHORITY_ACTIVE")
        reasons.append("mint authority ACTIVE (+0)")
    else:
        score += 4.0
        flags.append("MINT_AUTHORITY_UNKNOWN")
        reasons.append("mint authority unknown (+4)")
    if s.freeze_authority_revoked is True:
        score += 12.0
        reasons.append("freeze authority revoked (+12)")
    elif s.freeze_authority_revoked is False:
        flags.append("FREEZE_AUTHORITY_ACTIVE")
        reasons.append("freeze authority ACTIVE (+0)")
    else:
        score += 4.0
        flags.append("FREEZE_AUTHORITY_UNKNOWN")
        reasons.append("freeze authority unknown (+4)")
    if s.top10_holder_pct is None:
        score += 1.0
        reasons.append("top-10 holder share unknown (+1)")
    elif s.top10_holder_pct <= 20:
        score += 6.0
        reasons.append(f"top-10 holders {s.top10_holder_pct:.1f}% (+6)")
    elif s.top10_holder_pct <= 30:
        score += 4.0
        reasons.append(f"top-10 holders {s.top10_holder_pct:.1f}% (+4)")
    elif s.top10_holder_pct <= 50:
        score += 2.0
        flags.append("HOLDER_CONCENTRATION_HIGH")
        reasons.append(f"top-10 holders {s.top10_holder_pct:.1f}% (+2)")
    else:
        flags.append("HOLDER_CONCENTRATION_HIGH")
        reasons.append(f"top-10 holders {s.top10_holder_pct:.1f}% (+0)")
    return score, reasons, flags


def tradability_score(t: Tradability) -> tuple[float, list[str], list[str]]:
    reasons: list[str] = []
    flags: list[str] = []
    score = 0.0
    if t.buy_price_impact_pct is None:
        reasons.append("no Jupiter buy quote (+0)")
        flags.append("NO_BUY_ROUTE")
    elif t.buy_price_impact_pct <= 1.0:
        score += 10.0
        reasons.append(f"buy price impact {t.buy_price_impact_pct:.2f}% (+10)")
    elif t.buy_price_impact_pct <= 3.0:
        score += 7.0
        reasons.append(f"buy price impact {t.buy_price_impact_pct:.2f}% (+7)")
    elif t.buy_price_impact_pct <= 5.0:
        score += 4.0
        reasons.append(f"buy price impact {t.buy_price_impact_pct:.2f}% (+4)")
    else:
        score += 1.0
        reasons.append(f"buy price impact {t.buy_price_impact_pct:.2f}% (+1)")
    if t.sell_route_exists is True:
        if t.sell_price_impact_pct is not None and t.sell_price_impact_pct <= 3.0:
            score += 10.0
            reasons.append(f"sell route exists, impact {t.sell_price_impact_pct:.2f}% (+10)")
        else:
            score += 4.0
            reasons.append("sell route exists but impact high/unknown (+4)")
    elif t.sell_route_exists is False:
        flags.append("NO_SELL_ROUTE")
        reasons.append("NO sell route token->SOL (+0) — honeypot signal")
    else:
        score += 2.0
        flags.append("SELL_ROUTE_UNKNOWN")
        reasons.append("sell route unknown (+2)")
    return score, reasons, flags


def evaluate(m: PoolMetrics, s: SafetyChecks, t: Tradability) -> ScoreResult:
    liq, r1 = liquidity_score(m)
    flow, r2 = flow_score(m)
    safe, r3, f3 = safety_score(s)
    trad, r4, f4 = tradability_score(t)
    total = round(liq + flow + safe + trad, 1)
    flags = f3 + f4
    reasons = r1 + r2 + r3 + r4

    # Drain rule first: a tracked pool losing >30% of its reserve in 15
    # minutes is a risk alert regardless of the composite score.
    if m.reserve_usd_15m_ago and m.reserve_usd_15m_ago > 0:
        drop = 1.0 - (m.reserve_usd / m.reserve_usd_15m_ago)
        if drop > 0.30:
            flags.append("LIQUIDITY_DRAIN")
            reasons.append(
                f"reserve dropped {drop * 100:.1f}% in 15m "
                f"(${m.reserve_usd_15m_ago:,.0f} -> ${m.reserve_usd:,.0f})"
            )
            return ScoreResult(total, {"liquidity": liq, "flow": flow, "safety": safe, "tradability": trad},
                               Decision.ALERT_RISK, flags, reasons)

    authorities_safe = (s.mint_authority_revoked is True) and (s.freeze_authority_revoked is True)

    if total >= 75 and authorities_safe and t.sell_route_exists is True:
        decision = Decision.ALERT_OPPORTUNITY
    elif total >= 50 and t.sell_route_exists is False:
        decision = Decision.ALERT_RISK  # attractive-looking but unsellable
    elif total >= 50:
        decision = Decision.WATCHLIST
    else:
        decision = Decision.IGNORE

    return ScoreResult(
        total,
        {"liquidity": round(liq, 1), "flow": round(flow, 1), "safety": round(safe, 1), "tradability": round(trad, 1)},
        decision,
        flags,
        reasons,
    )
