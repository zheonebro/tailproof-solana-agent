"""MCP server protocol + tool tests (stdio JSON-RPC surface)."""
import asyncio
import json
import os
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.coingecko_client import FetchResult
from src.mcp_server import TailProofMCP
from src.scoring import Decision, SafetyChecks, ScoreResult, Tradability
from src.storage import Store
from tests.test_agent_loop import _pool_item


class FakeClient:
    async def pool_detail(self, network, address):
        now = datetime.now(timezone.utc).isoformat()
        return FetchResult(f"/onchain/networks/solana/pools/{address}", now,
                           {"data": _pool_item(address, 48_210)})

    async def aclose(self):
        pass


class FakeVerifier:
    async def safety(self, mint):
        return SafetyChecks(mint_authority_revoked=True, freeze_authority_revoked=True, top10_holder_pct=18.4)

    async def tradability(self, mint):
        return Tradability(buy_price_impact_pct=0.42, sell_route_exists=True, sell_price_impact_pct=0.55)

    async def aclose(self):
        pass


def _server(tmp_path, with_clients=True):
    store = Store(str(tmp_path / "test.db"))
    result = ScoreResult(88.0, {"liquidity": 20.0, "flow": 18.0, "safety": 30.0, "tradability": 20.0},
                         Decision.ALERT_OPPORTUNITY, [], ["fixture"])
    store.save_decision(datetime.now(timezone.utc).isoformat(), "PoolStrong111", result, None, "MemoSig999")
    store.watch_add("PoolStrong111", 48_210, datetime.now(timezone.utc).isoformat(), kind="opp")
    if with_clients:
        return TailProofMCP(store, client=FakeClient(), verifier=FakeVerifier())
    return TailProofMCP(store)


def _call(server, name, arguments=None):
    resp = asyncio.run(server.handle({
        "jsonrpc": "2.0", "id": 7, "method": "tools/call",
        "params": {"name": name, "arguments": arguments or {}},
    }))
    return resp["result"]


def test_initialize_and_tools_list(tmp_path):
    server = _server(tmp_path)
    init = asyncio.run(server.handle({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}}))
    assert init["result"]["serverInfo"]["name"] == "tailproof"
    assert init["result"]["protocolVersion"] == "2024-11-05"
    listing = asyncio.run(server.handle({"jsonrpc": "2.0", "id": 2, "method": "tools/list"}))
    names = [t["name"] for t in listing["result"]["tools"]]
    assert names == ["tailproof_stats", "tailproof_recent_decisions", "tailproof_watchlist",
                     "tailproof_pool_check", "tailproof_verify_receipt"]
    for tool in listing["result"]["tools"]:
        assert tool["inputSchema"]["type"] == "object"


def test_stats_tool(tmp_path):
    result = _call(_server(tmp_path), "tailproof_stats")
    payload = json.loads(result["content"][0]["text"])
    assert result["isError"] is False
    assert payload["decisions"] == 1
    assert payload["devnet_memos"] == 1
    assert payload["attribution"] == "Data by Coingecko API"
    assert "58.6%" in payload["evaluation"]["backtest_eventual_precision"]


def test_recent_decisions_filter(tmp_path):
    server = _server(tmp_path)
    payload = json.loads(_call(server, "tailproof_recent_decisions",
                               {"decision": "ALERT_RISK"})["content"][0]["text"])
    assert payload["decisions"] == []
    payload = json.loads(_call(server, "tailproof_recent_decisions")["content"][0]["text"])
    assert payload["decisions"][0]["memo_signature"] == "MemoSig999"


def test_pool_check_scores_live_without_side_effects(tmp_path):
    server = _server(tmp_path)
    payload = json.loads(_call(server, "tailproof_pool_check",
                               {"pool_address": "PoolStrong111"})["content"][0]["text"])
    assert payload["decision"] == "ALERT_OPPORTUNITY"
    assert payload["score"] > 75
    assert "read-only" in payload["side_effects"]
    assert payload["stored_history"][0]["memo_signature"] == "MemoSig999"
    # Read-only: no new decision or alert rows were written.
    stats = json.loads(_call(server, "tailproof_stats")["content"][0]["text"])
    assert stats["decisions"] == 1
    assert stats["alerts_sent"] == 0


def test_pool_check_without_clients_degrades(tmp_path):
    payload = json.loads(_call(_server(tmp_path, with_clients=False), "tailproof_pool_check",
                               {"pool_address": "PoolStrong111"})["content"][0]["text"])
    assert "unavailable" in payload["live_check"]
    assert payload["stored_history"]


def test_verify_receipt_roundtrip(tmp_path):
    server = _server(tmp_path)
    payload = json.loads(_call(server, "tailproof_verify_receipt",
                               {"memo_signature": "MemoSig999"})["content"][0]["text"])
    assert payload["found"] is True
    assert payload["pool_address"] == "PoolStrong111"
    assert payload["solscan"].endswith("MemoSig999?cluster=devnet")
    missing = json.loads(_call(server, "tailproof_verify_receipt",
                               {"memo_signature": "Nope"})["content"][0]["text"])
    assert missing["found"] is False


def test_unknown_tool_and_method_errors(tmp_path):
    server = _server(tmp_path)
    result = _call(server, "tailproof_nope")
    assert result["isError"] is True
    resp = asyncio.run(server.handle({"jsonrpc": "2.0", "id": 3, "method": "bogus/method"}))
    assert resp["error"]["code"] == -32601
    note = asyncio.run(server.handle({"jsonrpc": "2.0", "method": "notifications/initialized"}))
    assert note is None
