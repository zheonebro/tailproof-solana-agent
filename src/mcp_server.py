"""TailProof MCP server: expose the agent's live evidence to other agents.

Model Context Protocol over stdio (JSON-RPC 2.0, newline-delimited).
Any MCP client (Claude Desktop, Cursor, Codex, custom orchestrators)
can ask TailProof what it has seen, what it decided, and whether a
pool passes its gates right now. Tools are read-only: pool checks
score live data but never send alerts and never write receipts, so
an external agent cannot trigger side effects through this surface.

Run:  python -m src.mcp_server
Data by Coingecko API.
"""
from __future__ import annotations

import asyncio
import json
import sys
from datetime import datetime, timezone

from .coingecko_client import CoinGeckoClient, parse_pool
from .config import Config
from .scoring import PoolMetrics, SafetyChecks, Tradability, evaluate
from .solana_verifier import SolanaVerifier
from .storage import Store

PROTOCOL_VERSION = "2024-11-05"
SERVER_INFO = {"name": "tailproof", "version": "1.0.0"}
SOLSCAN_DEVNET_TX = "https://solscan.io/tx/{sig}?cluster=devnet"

GATE_SUMMARY = {
    "gate_2026_12_04": "FAIL 1/5: precision 40.0% on 130 labelled pools",
    "fix_deployed": "FRENZY_FLOW (flow>=20 blocks) + LAUNCH_DISTRIBUTION (top10<15% blocks)",
    "backtest_eventual_precision": "58.6% (17/29)",
    "cycle_span": "median 7.2s (download-manager segments, was 32.4s sequential)",
    "next_gate": "2026-12-07",
}

TOOLS = [
    {
        "name": "tailproof_stats",
        "description": "Live TailProof counters (decisions, alerts, Devnet receipts, tracked pools) plus the latest evaluation-gate summary. Data by Coingecko API.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
    {
        "name": "tailproof_recent_decisions",
        "description": "Most recent agent decisions with score, decision, flags and Devnet proof signature. Optionally filter by decision (ALERT_OPPORTUNITY, ALERT_RISK, WATCHLIST, IGNORE).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "limit": {"type": "integer", "minimum": 1, "maximum": 50, "default": 10},
                "decision": {"type": "string", "enum": ["ALERT_OPPORTUNITY", "ALERT_RISK", "WATCHLIST", "IGNORE"]},
            },
            "additionalProperties": False,
        },
    },
    {
        "name": "tailproof_watchlist",
        "description": "Pools currently tracked by the agent (kind opp/watch/nursery) with last reserve and check time.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "kind": {"type": "string", "enum": ["opp", "watch", "nursery"]},
            },
            "additionalProperties": False,
        },
    },
    {
        "name": "tailproof_pool_check",
        "description": "Score one Solana pool right now with TailProof's live gates (CoinGecko pool data, Solana mint/freeze + holder checks, Jupiter sell-route test). Read-only: sends no alert and writes no receipt. Also returns the pool's stored decision history.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "pool_address": {"type": "string", "description": "Solana pool (pair) address"},
            },
            "required": ["pool_address"],
            "additionalProperties": False,
        },
    },
    {
        "name": "tailproof_verify_receipt",
        "description": "Resolve a Solana Devnet memo signature to the TailProof decision it proves (pool, score, decision, flags, reasons) with a Solscan link.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "memo_signature": {"type": "string"},
            },
            "required": ["memo_signature"],
            "additionalProperties": False,
        },
    },
]


def _result(req_id, result: dict) -> dict:
    return {"jsonrpc": "2.0", "id": req_id, "result": result}


def _error(req_id, code: int, message: str) -> dict:
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": code, "message": message}}


def _tool_text(payload: dict, is_error: bool = False) -> dict:
    return {
        "content": [{"type": "text", "text": json.dumps(payload, indent=2)}],
        "isError": is_error,
    }


class TailProofMCP:
    def __init__(self, store: Store, client: CoinGeckoClient | None = None,
                 verifier: SolanaVerifier | None = None):
        self.store = store
        self.client = client
        self.verifier = verifier

    async def handle(self, request: dict) -> dict | None:
        method = request.get("method", "")
        req_id = request.get("id")
        if method == "initialize":
            return _result(req_id, {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {"tools": {}},
                "serverInfo": SERVER_INFO,
            })
        if method.startswith("notifications/"):
            return None
        if method == "ping":
            return _result(req_id, {})
        if method == "tools/list":
            return _result(req_id, {"tools": TOOLS})
        if method == "tools/call":
            params = request.get("params") or {}
            name = params.get("name", "")
            arguments = params.get("arguments") or {}
            try:
                payload = await self._call_tool(name, arguments)
                return _result(req_id, _tool_text(payload))
            except KeyError:
                return _result(req_id, _tool_text({"error": f"unknown tool: {name}"}, is_error=True))
            except Exception as exc:  # tool failures stay inside the protocol
                return _result(req_id, _tool_text({"error": str(exc)}, is_error=True))
        return _error(req_id, -32601, f"method not found: {method}")

    async def _call_tool(self, name: str, arguments: dict) -> dict:
        if name == "tailproof_stats":
            stats = self.store.dashboard_stats()
            stats["evaluation"] = GATE_SUMMARY
            stats["attribution"] = "Data by Coingecko API"
            return stats
        if name == "tailproof_recent_decisions":
            limit = int(arguments.get("limit", 10))
            rows = self.store.recent_decisions(limit=50)
            wanted = arguments.get("decision")
            if wanted:
                rows = [r for r in rows if r["decision"] == wanted]
            return {"decisions": rows[:limit]}
        if name == "tailproof_watchlist":
            rows = self.store.watch_all()
            kind = arguments.get("kind")
            if kind:
                rows = [r for r in rows if r.get("kind") == kind]
            return {"tracked": rows}
        if name == "tailproof_pool_check":
            return await self._pool_check(str(arguments["pool_address"]))
        if name == "tailproof_verify_receipt":
            return self._verify_receipt(str(arguments["memo_signature"]))
        raise KeyError(name)

    async def _pool_check(self, pool_address: str) -> dict:
        history = self.store.pool_decisions(pool_address, limit=5)
        if self.client is None or self.verifier is None:
            return {
                "pool_address": pool_address,
                "live_check": "unavailable: MCP server started without CoinGecko/Solana clients",
                "stored_history": history,
            }
        result = await self.client.pool_detail("solana", pool_address)
        data = result.raw.get("data")
        if not data:
            return {"pool_address": pool_address, "error": "pool not found on CoinGecko", "stored_history": history}
        pool = parse_pool(data, result.fetched_at)
        baseline = self.store.reserve_baseline(pool_address, result.fetched_at)
        metrics = PoolMetrics(
            reserve_usd=pool["reserve_in_usd"],
            reserve_usd_15m_ago=baseline,
            volume_h1_usd=pool["volume_h1_usd"],
            buys_m15=pool["buys_m15"], sells_m15=pool["sells_m15"],
            buys_h1=pool["buys_h1"], sells_h1=pool["sells_h1"],
            pool_age_minutes=pool["pool_age_minutes"],
            dex_id=pool.get("dex_id", ""),
        )
        if pool["base_mint"]:
            safety, tradability = await asyncio.gather(
                self.verifier.safety(pool["base_mint"]),
                self.verifier.tradability(pool["base_mint"]),
            )
        else:
            safety, tradability = SafetyChecks(), Tradability()
        scored = evaluate(metrics, safety, tradability)
        return {
            "pool_address": pool_address,
            "checked_at": datetime.now(timezone.utc).isoformat(),
            "pool": {
                "name": pool.get("name", ""), "dex_id": pool.get("dex_id", ""),
                "reserve_usd": pool["reserve_in_usd"],
                "pool_age_minutes": pool["pool_age_minutes"],
                "base_mint": pool.get("base_mint", ""),
            },
            "score": scored.total,
            "components": scored.components,
            "decision": scored.decision.value,
            "flags": scored.flags,
            "reasons": scored.reasons,
            "side_effects": "none: read-only check, no alert sent, no receipt written",
            "stored_history": history,
            "attribution": "Data by Coingecko API",
        }

    def _verify_receipt(self, memo_signature: str) -> dict:
        decision = self.store.decision_by_memo(memo_signature)
        if decision is None:
            return {"memo_signature": memo_signature, "found": False,
                    "error": "no stored decision carries this receipt"}
        decision["found"] = True
        decision["solscan"] = SOLSCAN_DEVNET_TX.format(sig=memo_signature)
        return decision

    async def run_stdio(self) -> None:
        loop = asyncio.get_running_loop()
        while True:
            line = await loop.run_in_executor(None, sys.stdin.readline)
            if not line:
                return
            line = line.strip()
            if not line:
                continue
            try:
                request = json.loads(line)
            except json.JSONDecodeError:
                sys.stdout.write(json.dumps(_error(None, -32700, "parse error")) + "\n")
                sys.stdout.flush()
                continue
            response = await self.handle(request)
            if response is not None:
                sys.stdout.write(json.dumps(response) + "\n")
                sys.stdout.flush()


async def _main() -> None:
    cfg = Config.from_env(require_coingecko=False, require_telegram=False)
    store = Store()
    client = CoinGeckoClient(cfg.coingecko_api_key) if cfg.coingecko_api_key else None
    verifier = SolanaVerifier(cfg.solana_rpc_urls, cfg.solana_devnet_rpc_url, cfg.devnet_keypair_path)
    server = TailProofMCP(store, client=client, verifier=verifier)
    try:
        await server.run_stdio()
    finally:
        if client is not None:
            await client.aclose()
        await verifier.aclose()
        store.close()


if __name__ == "__main__":
    asyncio.run(_main())
