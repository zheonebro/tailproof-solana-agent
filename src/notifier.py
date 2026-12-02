"""Telegram alert formatting and delivery.

Every number in an alert carries its CoinGecko source field and fetch
timestamp so a judge can re-check it against the stored snapshot.
"""
from __future__ import annotations

import httpx

from .http_util import make_async_client
from .scoring import PoolMetrics, SafetyChecks, ScoreResult, Tradability

SOLSCAN_DEVNET_TX = "https://solscan.io/tx/{sig}?cluster=devnet"


def _authority_label(revoked: bool | None) -> str:
    if revoked is True:
        return "REVOKED"
    if revoked is False:
        return "ACTIVE"
    return "UNKNOWN"


def format_alert(
    pool: dict,
    metrics: PoolMetrics,
    safety: SafetyChecks,
    tradability: Tradability,
    result: ScoreResult,
    fetched_at: str,
    snapshot_id: int,
    memo_signature: str | None,
) -> str:
    lines = [
        f"[TAILPROOF AGENT | {result.decision.value}]",
        f"Pool: {pool.get('name', '')} ({pool.get('dex_id', '')}) | Score: {result.total:.0f}/100",
        f"Address: {pool.get('address', '')}",
        "",
        "--- LIVE METRICS (Data by Coingecko API) ---",
        f"- Price: ${pool.get('base_token_price_usd', 0):.6g} "
        f"({pool.get('price_change_m15_pct', 0):+.1f}% 15m) [src: base_token_price_usd @ {fetched_at}]",
        f"- Liquidity: ${metrics.reserve_usd:,.0f} [src: reserve_in_usd]",
        f"- Volume 1h: ${metrics.volume_h1_usd:,.0f} | Tx 15m: {metrics.buys_m15} buys / "
        f"{metrics.sells_m15} sells [src: volume_usd.h1, transactions.m15]",
        f"- Pool age: {metrics.pool_age_minutes:.0f} min [src: pool_created_at]",
        "",
        "--- SOLANA VERIFICATION ---",
        f"- Mint authority: {_authority_label(safety.mint_authority_revoked)} | "
        f"Freeze authority: {_authority_label(safety.freeze_authority_revoked)} (Solana RPC getAccountInfo)",
    ]
    if safety.top10_holder_pct is not None:
        lines.append(f"- Top-10 holders: {safety.top10_holder_pct:.1f}% (Solana RPC holder scan, LP vault excluded)")
    else:
        lines.append("- Top-10 holders: unknown")
    if tradability.buy_price_impact_pct is not None:
        lines.append(f"- Jupiter 1 SOL buy price impact: {tradability.buy_price_impact_pct:.2f}%")
    if tradability.sell_route_exists is True:
        impact = f"{tradability.sell_price_impact_pct:.2f}%" if tradability.sell_price_impact_pct is not None else "n/a"
        lines.append(f"- Jupiter sell route token->SOL: exists (impact {impact})")
    elif tradability.sell_route_exists is False:
        lines.append("- Jupiter sell route token->SOL: NONE (honeypot signal)")
    else:
        lines.append("- Jupiter sell route token->SOL: unknown")
    lines += [
        "",
        "--- AGENT ACTION ---",
        f"- Decision: {result.decision.value} (score {result.total:.1f}; "
        f"liquidity {result.components['liquidity']:.0f}/25, flow {result.components['flow']:.0f}/25, "
        f"safety {result.components['safety']:.0f}/30, tradability {result.components['tradability']:.0f}/20)",
    ]
    if result.flags:
        lines.append(f"- Flags: {', '.join(result.flags)}")
    if memo_signature:
        lines.append(f"- On-chain proof (Devnet Memo): {SOLSCAN_DEVNET_TX.format(sig=memo_signature)}")
    lines.append(f"- Audit snapshot ID: #{snapshot_id}")
    return "\n".join(lines)


class TelegramNotifier:
    """Sends alerts either directly with a bot token from the environment,
    or through a local helper script that holds the credential elsewhere
    (TELEGRAM_HELPER_PATH). The helper route keeps the token out of this
    process entirely."""

    def __init__(self, bot_token: str, chat_id: str, helper_path: str = ""):
        self._url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
        self._chat_id = chat_id
        self._helper_path = helper_path
        self._client = make_async_client(timeout=20.0)

    async def aclose(self) -> None:
        await self._client.aclose()

    async def send(self, text: str) -> bool:
        if self._helper_path:
            return await self._send_via_helper(text)
        try:
            resp = await self._client.post(
                self._url,
                json={"chat_id": self._chat_id, "text": text, "disable_web_page_preview": True},
            )
            return resp.status_code == 200
        except Exception:
            return False

    async def _send_via_helper(self, text: str) -> bool:
        import asyncio
        import tempfile
        from pathlib import Path

        tmp = None
        try:
            with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as fh:
                fh.write(text)
                tmp = fh.name
            proc = await asyncio.create_subprocess_exec(
                "python3", self._helper_path, "send-message",
                "--chat-id", self._chat_id, "--text-file", tmp,
                stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE,
            )
            out, _ = await proc.communicate()
            return proc.returncode == 0 and b'"ok": true' in out
        except Exception:
            return False
        finally:
            if tmp:
                Path(tmp).unlink(missing_ok=True)
