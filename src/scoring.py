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
  - A >30% liquidity drop inside 15 minutes is ALERT_RISK (drain). The
    caller must supply a baseline sampled 10-20 minutes ago; a stale
    baseline never produces a drain verdict (see storage.reserve_baseline).
  - No Jupiter sell route (token -> SOL) at a decent score is ALERT_RISK
    (honeypot / unsellable trap), except on bonding-curve DEXes where a
    missing Jupiter route is expected before graduation unless holders
    are also concentrated.

Opportunity gates added at the 3 Dec 2026 preliminary evaluation gate
(measured on live decisions from 2 Dec; see docs/evaluation-2026-12-03.md):
pools that survived 60 minutes after an opportunity alert were all at
least 6 hours old with 240+ hourly transactions and buy/sell price
impact under 3%, while the two drained opportunity pools were 2-5
minutes old and several alerts carried buy impact above 20% or under
10 hourly transactions. ALERT_OPPORTUNITY therefore also requires:
pool age >= 10 minutes, >= 10 hourly transactions, buy and sell price
impact each known and <= 5%, and top-10 holder share known and <= 50%.
A pool scoring >= 75 that fails a gate becomes WATCHLIST so the monitor
keeps observing it instead of alerting on thin evidence.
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


BONDING_CURVE_DEXES = {"meteora-dbc", "pump-fun", "raydium-launchlab", "bags-fm"}
# Raised 10 -> 30 on 3 Dec 2026 evening: in the first post-fix labelled
# sample, opportunity pools alerted at age 10-12m drained 4 of 9 times,
# while pools alerted after 80m survived 6 of 6. Young pools stay on the
# watchlist and can still alert at 30m with more evidence.
# Age 60 was tested at the 4 Dec gate and rejected: an eventual-alert
# simulation (alert delayed to 60m, outcome labelled from the delayed
# alert) gave 39.6% precision, because launch pools keep draining in
# hours 2-4; the 73% first-alert figure for age>=60 was discovery-age
# selection, not an effect of waiting.
MIN_OPPORTUNITY_AGE_MINUTES = 30.0
MIN_OPPORTUNITY_TX = 10
MAX_OPPORTUNITY_IMPACT_PCT = 5.0
MAX_OPPORTUNITY_TOP10_PCT = 50.0
# 4 Dec 2026 gate (docs/evaluation-2026-12-04.md): precision 40.0% on
# 130 labelled pools. In the 30m cohort, drained pools had median flow
# 23.4/25 vs 13.0 for survivors; the flow>=20 bucket precision was 20%
# (10/49) and top-10 share under 15% precision was 25% (20/80) — the
# launch-frenzy signature. Chosen package (flow<20 and top10>=15):
# first-alert backtest 71.4% (15/21), eventual-alert simulation 58.6%
# (17/29, 32 pools kept), vs 36.9% for the previous gates.
MAX_OPPORTUNITY_FLOW = 20.0
MIN_OPPORTUNITY_TOP10_PCT = 15.0
MIN_DRAIN_BASELINE_USD = 2_000.0
FLOW_FULL_CONFIDENCE_TX = 30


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
    dex_id: str = ""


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
    # Small-sample guard: a buy ratio from a handful of transactions is
    # noise, not flow. Scale confidence in until 30 transactions.
    confidence = min(1.0, total_tx / FLOW_FULL_CONFIDENCE_TX)
    if confidence < 1.0:
        score *= confidence
        reasons.append(
            f"buy ratio {ratio:.2f} ({buys} buys / {sells} sells) -> flow {score:.1f}/25 "
            f"(small-sample confidence x{confidence:.2f} at {total_tx} tx)"
        )
    else:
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
    # minutes is a risk alert regardless of the composite score. The
    # baseline must be material (>= $2,000) so tiny-pool noise cannot
    # fire it; freshness of the baseline sample is enforced by the
    # caller (storage.reserve_baseline only returns 10-20 minute samples).
    if m.reserve_usd_15m_ago and m.reserve_usd_15m_ago >= MIN_DRAIN_BASELINE_USD:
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

    tx_h1 = m.buys_h1 + m.sells_h1
    if tx_h1 == 0:
        tx_h1 = m.buys_m15 + m.sells_m15

    opportunity_gates: list[tuple[bool, str, str]] = [
        (authorities_safe, "AUTHORITIES_NOT_REVOKED", "mint/freeze authority not both revoked"),
        (t.sell_route_exists is True, "NO_SELL_ROUTE", "no confirmed sell route"),
        (m.pool_age_minutes >= MIN_OPPORTUNITY_AGE_MINUTES, "YOUNG_POOL",
         f"pool age {m.pool_age_minutes:.1f}m < {MIN_OPPORTUNITY_AGE_MINUTES:.0f}m observation window"),
        (tx_h1 >= MIN_OPPORTUNITY_TX, "THIN_FLOW", f"only {tx_h1} transactions in window"),
        (t.buy_price_impact_pct is not None and t.buy_price_impact_pct <= MAX_OPPORTUNITY_IMPACT_PCT,
         "HIGH_BUY_IMPACT", f"buy price impact {t.buy_price_impact_pct}% exceeds {MAX_OPPORTUNITY_IMPACT_PCT:.0f}%"),
        (t.sell_price_impact_pct is not None and t.sell_price_impact_pct <= MAX_OPPORTUNITY_IMPACT_PCT,
         "HIGH_SELL_IMPACT", f"sell price impact {t.sell_price_impact_pct}% exceeds {MAX_OPPORTUNITY_IMPACT_PCT:.0f}%"),
        (s.top10_holder_pct is not None and s.top10_holder_pct <= MAX_OPPORTUNITY_TOP10_PCT,
         "HOLDER_CONCENTRATION_HIGH", f"top-10 holder share {s.top10_holder_pct}% exceeds {MAX_OPPORTUNITY_TOP10_PCT:.0f}%"),
        (flow < MAX_OPPORTUNITY_FLOW, "FRENZY_FLOW",
         f"flow component {flow:.1f}/25 >= {MAX_OPPORTUNITY_FLOW:.0f}: launch-frenzy signature "
         f"(4 Dec gate: flow>=20 bucket precision 20%)"),
        (s.top10_holder_pct is not None and s.top10_holder_pct >= MIN_OPPORTUNITY_TOP10_PCT,
         "LAUNCH_DISTRIBUTION",
         f"top-10 holder share {s.top10_holder_pct}% < {MIN_OPPORTUNITY_TOP10_PCT:.0f}%: "
         f"launch-distribution frenzy signature (4 Dec gate: top10<15 bucket precision 25%)"),
    ]
    failed_gates = [(flag, why) for ok, flag, why in opportunity_gates if not ok]

    if total >= 75 and not failed_gates:
        decision = Decision.ALERT_OPPORTUNITY
    elif total >= 50 and t.sell_route_exists is False:
        # Attractive-looking but unsellable. On bonding-curve DEXes a
        # missing Jupiter route is normal before graduation, so it only
        # becomes a honeypot risk when holders are also concentrated.
        bonding = m.dex_id in BONDING_CURVE_DEXES
        concentrated = s.top10_holder_pct is not None and s.top10_holder_pct > 40.0
        if bonding and not concentrated:
            decision = Decision.WATCHLIST
            if "BONDING_CURVE_NO_JUPITER_SELL_ROUTE" not in flags:
                flags.append("BONDING_CURVE_NO_JUPITER_SELL_ROUTE")
            reasons.append("no Jupiter sell route yet on bonding-curve DEX; observing until graduation")
        else:
            decision = Decision.ALERT_RISK
    elif total >= 75 and failed_gates:
        decision = Decision.WATCHLIST
    elif total >= 50:
        decision = Decision.WATCHLIST
    else:
        decision = Decision.IGNORE

    if decision is Decision.WATCHLIST and total >= 50:
        for flag, why in failed_gates:
            if flag not in flags:
                flags.append(flag)
            reasons.append(f"opportunity gate held: {why}")

    return ScoreResult(
        total,
        {"liquidity": round(liq, 1), "flow": round(flow, 1), "safety": round(safe, 1), "tradability": round(trad, 1)},
        decision,
        flags,
        reasons,
    )
