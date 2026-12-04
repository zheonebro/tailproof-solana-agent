"""Download-manager segmentation tests: parallel pool segments,
priority queue order, and per-pool failure isolation."""
import asyncio
import os
import sys
import time
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.agent_loop import Agent
from src.coingecko_client import FetchResult
from src.config import Config
from src.scoring import SafetyChecks, Tradability
from src.storage import Store
from tests.test_agent_loop import FakeNotifier, _pool_item


class SlowClient:
    """pool_detail with latency; records start order and peak in-flight."""

    def __init__(self, delay: float = 0.05, fail_on: str | None = None):
        self.delay = delay
        self.fail_on = fail_on
        self.started: list[str] = []
        self.inflight = 0
        self.max_inflight = 0

    async def pool_detail(self, network, address):
        self.started.append(address)
        self.inflight += 1
        self.max_inflight = max(self.max_inflight, self.inflight)
        try:
            await asyncio.sleep(self.delay)
            if address == self.fail_on:
                raise RuntimeError("boom")
            now = datetime.now(timezone.utc).isoformat()
            return FetchResult(f"/onchain/networks/solana/pools/{address}", now,
                               {"data": _pool_item(address, 48_210)})
        finally:
            self.inflight -= 1

    async def token_pools(self, network, token_address):
        now = datetime.now(timezone.utc).isoformat()
        return FetchResult(f"/onchain/networks/solana/tokens/{token_address}/pools", now, {"data": []})

    async def aclose(self):
        pass


class SlowVerifier:
    def __init__(self, delay: float = 0.05):
        self.delay = delay
        self.events: list[tuple[str, float]] = []

    async def safety(self, mint):
        self.events.append(("safety_start", time.monotonic()))
        await asyncio.sleep(self.delay)
        self.events.append(("safety_end", time.monotonic()))
        return SafetyChecks(mint_authority_revoked=True, freeze_authority_revoked=True, top10_holder_pct=18.4)

    async def tradability(self, mint):
        self.events.append(("trad_start", time.monotonic()))
        await asyncio.sleep(self.delay)
        self.events.append(("trad_end", time.monotonic()))
        return Tradability(buy_price_impact_pct=0.42, sell_route_exists=True, sell_price_impact_pct=0.55)

    async def write_memo_receipt(self, pool_address, score, decision, raw):
        return "FakeMemoSig111"

    async def aclose(self):
        pass


def _agent(tmp_path, client=None, verifier=None):
    store = Store(str(tmp_path / "test.db"))
    agent = Agent(Config(), store=store, client=client or SlowClient(),
                  verifier=verifier or SlowVerifier(), notifier=FakeNotifier())
    return agent, store


def _seed_watch(store, n=12):
    past = (datetime.now(timezone.utc) - timedelta(minutes=16)).isoformat()
    for i in range(n):
        addr = f"Pool{i:03d}"
        store.watch_add(addr, 48_210, past)
        store.add_reserve_sample(addr, past, 48_210)


def test_monitor_cycle_runs_pool_segments_in_parallel(tmp_path):
    client = SlowClient(delay=0.05)
    agent, store = _agent(tmp_path, client=client, verifier=SlowVerifier(delay=0.05))
    _seed_watch(store, 12)
    start = time.monotonic()
    outcomes = asyncio.run(agent.monitor_cycle())
    elapsed = time.monotonic() - start
    assert len(outcomes) == 12
    # Sequential floor: 12 pools x (0.05 fetch + 0.05 safety + 0.05 tradability) = 1.8s.
    assert elapsed < 1.0
    assert client.max_inflight >= 4


def test_monitor_priority_opportunity_pools_first(tmp_path):
    client = SlowClient(delay=0.01)
    agent, store = _agent(tmp_path, client=client, verifier=SlowVerifier(delay=0.0))
    _seed_watch(store, 6)
    past = (datetime.now(timezone.utc) - timedelta(minutes=16)).isoformat()
    store.watch_add("PoolOpp999", 48_210, past, kind="opp")
    store.add_reserve_sample("PoolOpp999", past, 48_210)
    asyncio.run(agent.monitor_cycle())
    assert client.started[0] == "PoolOpp999"


def test_monitor_failure_isolation_under_concurrency(tmp_path):
    client = SlowClient(delay=0.01, fail_on="Pool003")
    agent, store = _agent(tmp_path, client=client, verifier=SlowVerifier(delay=0.0))
    _seed_watch(store, 8)
    outcomes = asyncio.run(agent.monitor_cycle())
    assert len(outcomes) == 7
    assert all(o["pool"] != "Pool003" for o in outcomes)


def test_safety_and_tradability_overlap(tmp_path):
    verifier = SlowVerifier(delay=0.08)
    agent, store = _agent(tmp_path, verifier=verifier)
    pool = {"base_mint": "MintAddr111"}
    start = time.monotonic()
    asyncio.run(agent._verify(pool))
    elapsed = time.monotonic() - start
    # Sequential would take >= 0.16s; overlapped segments take ~0.08s.
    assert elapsed < 0.14
    kinds = [k for k, _ in verifier.events]
    assert kinds.index("trad_start") < kinds.index("safety_end")
