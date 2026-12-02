import asyncio
import os
import sys
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.agent_loop import Agent
from src.coingecko_client import FetchResult
from src.config import Config
from src.scoring import SafetyChecks, Tradability
from src.storage import Store


def _pool_item(address: str, reserve: float, created_minutes_ago: int = 38) -> dict:
    created = (datetime.now(timezone.utc) - timedelta(minutes=created_minutes_ago)).isoformat()
    return {
        "attributes": {
            "address": address,
            "name": "TOKENX / SOL",
            "base_token_price_usd": "0.00412",
            "reserve_in_usd": str(reserve),
            "volume_usd": {"h1": "112450"},
            "transactions": {"m15": {"buys": 94, "sells": 31}, "h1": {"buys": 310, "sells": 120}},
            "price_change_percentage": {"m15": "18.4", "h1": "42.0"},
            "pool_created_at": created,
        },
        "relationships": {
            "dex": {"data": {"id": "raydium"}},
            "base_token": {"data": {"id": "solana_MintAddr1111111111111111111111111111111"}},
            "quote_token": {"data": {"id": "solana_So11111111111111111111111111111111111111112"}},
        },
    }


class FakeClient:
    def __init__(self, detail_reserve: float = 48_210):
        self.detail_reserve = detail_reserve

    async def new_pools(self, network="solana", page=1):
        now = datetime.now(timezone.utc).isoformat()
        return FetchResult("/onchain/networks/solana/new_pools", now,
                           {"data": [_pool_item("PoolStrong111", 48_210), _pool_item("PoolThin222", 3_000)]})

    async def trending_pools(self, network="solana"):
        now = datetime.now(timezone.utc).isoformat()
        return FetchResult("/onchain/networks/solana/trending_pools", now, {"data": []})

    async def megafilter(self, network="solana"):
        now = datetime.now(timezone.utc).isoformat()
        return FetchResult("/onchain/pools/megafilter", now, {"data": []})

    async def pool_detail(self, network, address):
        now = datetime.now(timezone.utc).isoformat()
        return FetchResult(f"/onchain/networks/solana/pools/{address}", now,
                           {"data": _pool_item(address, self.detail_reserve)})

    async def aclose(self):
        pass


class FakeVerifier:
    async def safety(self, mint):
        return SafetyChecks(mint_authority_revoked=True, freeze_authority_revoked=True, top10_holder_pct=18.4)

    async def tradability(self, mint):
        return Tradability(buy_price_impact_pct=0.42, sell_route_exists=True, sell_price_impact_pct=0.55)

    async def write_memo_receipt(self, pool_address, score, decision, raw):
        return "FakeMemoSig111"

    async def aclose(self):
        pass


class FakeNotifier:
    def __init__(self):
        self.sent = []

    async def send(self, text):
        self.sent.append(text)
        return True

    async def aclose(self):
        pass


def _agent(tmp_path, detail_reserve=48_210):
    store = Store(str(tmp_path / "test.db"))
    notifier = FakeNotifier()
    agent = Agent(Config(), store=store, client=FakeClient(detail_reserve),
                  verifier=FakeVerifier(), notifier=notifier)
    return agent, store, notifier


def test_research_cycle_alerts_on_strong_pool(tmp_path):
    agent, store, notifier = _agent(tmp_path)
    outcomes = asyncio.run(agent.research_cycle())
    # Thin pool (reserve $3,000) is filtered before evaluation.
    assert len(outcomes) == 1
    assert outcomes[0]["decision"] == "ALERT_OPPORTUNITY"
    assert outcomes[0]["alert_sent"] is True
    assert outcomes[0]["memo_signature"] == "FakeMemoSig111"
    assert len(notifier.sent) == 1
    assert "Data by Coingecko API" in notifier.sent[0]
    assert "reserve_in_usd" in notifier.sent[0]
    decisions = store.recent_decisions()
    assert decisions[0]["decision"] == "ALERT_OPPORTUNITY"


def test_monitor_cycle_detects_drain(tmp_path):
    agent, store, notifier = _agent(tmp_path, detail_reserve=30_000)
    past = (datetime.now(timezone.utc) - timedelta(minutes=16)).isoformat()
    store.watch_add("PoolStrong111", 50_000, past)
    store.add_reserve_sample("PoolStrong111", past, 50_000)
    outcomes = asyncio.run(agent.monitor_cycle())
    assert len(outcomes) == 1
    assert outcomes[0]["decision"] == "ALERT_RISK"
    assert "LIQUIDITY_DRAIN" in outcomes[0]["flags"]


def test_research_puts_thin_young_pool_in_nursery(tmp_path):
    agent, store, notifier = _agent(tmp_path)
    asyncio.run(agent.research_cycle())
    entries = {e["pool_address"]: e for e in store.watch_all()}
    # PoolThin222 ($3,000) is below the $5,000 gate but above the nursery floor.
    assert entries["PoolThin222"]["kind"] == "nursery"


def test_monitor_promotes_nursery_pool_over_threshold(tmp_path):
    agent, store, notifier = _agent(tmp_path, detail_reserve=48_210)
    now = datetime.now(timezone.utc).isoformat()
    store.watch_add("PoolThin222", 3_000, now, kind="nursery")
    outcomes = asyncio.run(agent.monitor_cycle())
    assert len(outcomes) == 1
    assert outcomes[0]["pool"] == "PoolThin222"
    entries = {e["pool_address"]: e for e in store.watch_all()}
    assert entries["PoolThin222"]["kind"] == "watch"


def test_monitor_drops_nursery_pool_below_floor(tmp_path):
    agent, store, notifier = _agent(tmp_path, detail_reserve=120)
    now = datetime.now(timezone.utc).isoformat()
    store.watch_add("PoolThin222", 3_000, now, kind="nursery")
    outcomes = asyncio.run(agent.monitor_cycle())
    assert outcomes == []
    assert store.watch_all() == []
