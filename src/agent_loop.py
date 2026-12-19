"""TailProof agent loop: Research -> Monitor -> Decide -> Act.

Call budget: the Analyst plan allows 500k calls until 31 Dec. Research runs
every 2 minutes (2 calls) and monitoring is capped at 20 watchlist pools
(1 call each per minute), which keeps the whole hackathon window near
300k calls worst case.
"""
from __future__ import annotations

import asyncio
from datetime import datetime, timedelta, timezone

from .coingecko_client import CoinGeckoClient, FetchResult, parse_pool
from .config import Config
from .geckoterminal_client import MULTI_BATCH, GeckoTerminalClient
from .notifier import TelegramNotifier, format_alert
from .scoring import Decision, PoolMetrics, evaluate
from .solana_verifier import SolanaVerifier
from .storage import Store

MIN_RESERVE_USD = 5_000
NURSERY_MIN_RESERVE_USD = 1_000
NURSERY_DROP_RESERVE_USD = 500
MAX_POOL_AGE_MINUTES = 24 * 60
# Tracked pools get a full evaluation each monitor cycle. Opportunity
# pools are tracked too (kind "opp"): an alert the agent never looks at
# again cannot be checked for drains and cannot be scored for
# precision. Watchlist pools yield their slot to opportunity pools.
TRACKED_CAP = 30
NURSERY_CAP = 30
NURSERY_CHECK_EVERY = 3  # nursery pools are reserve-checked every 3rd cycle
MIGRATION_MIN_SUCCESSOR_RESERVE_USD = 500
ALERT_COOLDOWN = timedelta(minutes=30)
RESEARCH_INTERVAL_S = 120
# 90s, not 60s: the 7 Dec 2026 gate measured a 2,243.5/hour fetch rate
# against the 500,000-call Analyst cap, with ~136k calls already spent
# since 2 Dec — at 60s the projection reaches ~585k by the 15 Dec
# submit deadline. At 90s the rate scales to ~1,500/hour and the
# projection to ~436k, a ~64k margin. Detection cost is ~30s of extra
# sampling delay against a 34.7-minute median time-to-drain.
MONITOR_INTERVAL_S = 90
# Download-manager segmentation: pool evaluations run as parallel
# segments instead of one sequential queue. Measured 4 Dec 2026: the
# sequential monitor cycle spanned a median 32.4s for 30 decisions
# (1.11s per decision, mostly verifier latency), while the median
# time-to-drain after an opportunity alert was 34.7 minutes and 77%
# of drains landed within 60 minutes. Detection is a race: segments
# overlap the per-pool network latency, and pools are ordered by
# urgency (opportunity pools and fast-falling reserves first) so the
# pools closest to draining are re-checked first. The CoinGecko
# rate limiter still paces API calls; SQLite state makes every cycle
# resumable after a restart, like a resumed download.
SEGMENTS = 8


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _metrics_from(pool: dict, reserve_15m_ago: float | None) -> PoolMetrics:
    return PoolMetrics(
        reserve_usd=pool["reserve_in_usd"],
        reserve_usd_15m_ago=reserve_15m_ago,
        volume_h1_usd=pool["volume_h1_usd"],
        buys_m15=pool["buys_m15"],
        sells_m15=pool["sells_m15"],
        buys_h1=pool["buys_h1"],
        sells_h1=pool["sells_h1"],
        pool_age_minutes=pool["pool_age_minutes"],
        dex_id=pool.get("dex_id", ""),
    )


class Agent:
    def __init__(self, cfg: Config, store: Store | None = None,
                 client: CoinGeckoClient | None = None,
                 verifier: SolanaVerifier | None = None,
                 notifier: TelegramNotifier | None = None):
        self.cfg = cfg
        self.store = store or Store()
        if client is not None:
            self.client = client
        elif cfg.data_source == "geckoterminal":
            self.client = GeckoTerminalClient()
        else:
            self.client = CoinGeckoClient(cfg.coingecko_api_key)
        self.verifier = verifier or SolanaVerifier(
            cfg.solana_rpc_urls, cfg.solana_devnet_rpc_url, cfg.devnet_keypair_path
        )
        self.notifier = notifier or TelegramNotifier(
            cfg.telegram_bot_token, cfg.telegram_chat_id, helper_path=cfg.telegram_helper_path
        )
        self._monitor_cycles = 0
        self._segments = asyncio.Semaphore(SEGMENTS)

    async def aclose(self) -> None:
        await self.client.aclose()
        await self.verifier.aclose()
        await self.notifier.aclose()
        self.store.close()

    async def research_cycle(self) -> list[dict]:
        """Discover young Solana pools and evaluate fresh candidates.

        Sources: new_pools (brand-new), trending_pools, and megafilter
        (catches young pools that already crossed the reserve threshold but
        scrolled off the new_pools page). Young pools below the reserve
        threshold enter the nursery and are promoted by the monitor cycle
        once their reserve crosses it.
        """
        evaluated: list[dict] = []
        seen: set[str] = set()
        # Segment 1: the three discovery endpoints download in parallel.
        fetches = await asyncio.gather(
            self.client.new_pools(), self.client.trending_pools(), self.client.megafilter(),
            return_exceptions=True,
        )
        candidates: list[tuple[dict, str, int, dict]] = []
        for result in fetches:
            if isinstance(result, BaseException):  # one failing endpoint must not kill the cycle
                print(f"[tailproof] research fetch failed: {result}")
                continue
            snapshot_id = self.store.save_snapshot(result.fetched_at, result.endpoint, None, result.raw)
            for item in result.raw.get("data", []) or []:
                pool = parse_pool(item, result.fetched_at)
                if not pool["address"] or pool["address"] in seen:
                    continue
                seen.add(pool["address"])
                self.store.upsert_pool(pool, result.fetched_at)
                self.store.add_reserve_sample(pool["address"], result.fetched_at, pool["reserve_in_usd"])
                if pool["pool_age_minutes"] > MAX_POOL_AGE_MINUTES:
                    continue
                if pool["reserve_in_usd"] >= MIN_RESERVE_USD:
                    candidates.append((pool, result.fetched_at, snapshot_id, result.raw))
                elif pool["reserve_in_usd"] >= NURSERY_MIN_RESERVE_USD:
                    if self.store.watch_count("nursery") < NURSERY_CAP:
                        self.store.watch_add(pool["address"], pool["reserve_in_usd"],
                                             result.fetched_at, kind="nursery")
        # Segment 2: candidate evaluations run as parallel segments,
        # youngest pools first (they drain fastest).
        candidates.sort(key=lambda c: c[0]["pool_age_minutes"])

        async def _segment(pool, fetched_at, snapshot_id, raw):
            async with self._segments:
                try:
                    return await self._evaluate_and_act(pool, fetched_at, snapshot_id, raw)
                except Exception as exc:  # isolate per-pool failures
                    print(f"[tailproof] evaluate failed for {pool['address']}: {exc}")
                    return None

        outcomes = await asyncio.gather(*(_segment(*c) for c in candidates))
        evaluated.extend(o for o in outcomes if o is not None)
        return evaluated

    def _track(self, address: str, reserve_usd: float, at: str, kind: str) -> None:
        """Add a pool to tracked monitoring within TRACKED_CAP.

        Opportunity pools evict the longest-tracked watchlist pool;
        watchlist pools only enter when a slot is free or another
        watchlist pool can yield. Already-tracked pools just refresh.
        """
        tracked = self.store.watch_count("watch") + self.store.watch_count("opp")
        existing = {e["pool_address"]: e["kind"] for e in self.store.watch_all()}
        if existing.get(address) == "opp" and kind == "watch":
            kind = "opp"  # an alerted pool keeps its tracking priority
        if address not in existing and tracked >= TRACKED_CAP:
            evicted = self.store.watch_evict_oldest("watch")
            if evicted is None:
                if kind != "opp":
                    return  # watchlist pools never evict opportunity pools
                self.store.watch_evict_oldest("opp")
        self.store.watch_add(address, reserve_usd, at, kind=kind)

    async def _check_migration(self, pool: dict) -> dict | None:
        """When a pool's reserve collapses, look for a successor pool
        holding the same token's liquidity. Bonding-curve pools report
        reserve 0 after graduation while trading continues elsewhere;
        that is a migration, not a drain. Returns the successor pool
        dict when one holds at least the minimum reserve, else None.
        """
        mint = pool.get("base_mint")
        if not mint:
            return None
        # Local knowledge first: a sibling already discovered by research
        # with a reserve sample from the last hour.
        for sibling in self.store.sibling_pools(mint, pool["address"]):
            latest = self.store.latest_reserve(sibling["address"])
            if not latest or latest[1] < MIGRATION_MIN_SUCCESSOR_RESERVE_USD:
                continue
            age_minutes = (_now() - datetime.fromisoformat(latest[0])).total_seconds() / 60.0
            if age_minutes <= 60:
                return {"address": sibling["address"], "reserve_in_usd": latest[1],
                        "dex_id": sibling["dex_id"]}
        try:
            result = await self.client.token_pools("solana", mint)
        except Exception as exc:
            print(f"[tailproof] migration check failed for {pool['address']}: {exc}")
            return None
        self.store.save_snapshot(result.fetched_at, result.endpoint, pool["address"], result.raw)
        best: dict | None = None
        for item in result.raw.get("data", []) or []:
            candidate = parse_pool(item, result.fetched_at)
            if not candidate["address"] or candidate["address"] == pool["address"]:
                continue
            self.store.upsert_pool(candidate, result.fetched_at)
            self.store.add_reserve_sample(candidate["address"], result.fetched_at,
                                          candidate["reserve_in_usd"])
            if candidate["reserve_in_usd"] >= MIGRATION_MIN_SUCCESSOR_RESERVE_USD:
                if best is None or candidate["reserve_in_usd"] > best["reserve_in_usd"]:
                    best = candidate
        return best

    async def monitor_cycle(self) -> list[dict]:
        """Re-check tracked pools; the 15-minute reserve baseline comes
        from stored samples so drain detection uses real history, and
        only samples taken 10-20 minutes ago count as a baseline.
        Nursery pools are reserve-checked every few cycles until they
        cross the reserve threshold, then promoted and fully evaluated.
        Pools older than the 24-hour scope leave tracking."""
        self._monitor_cycles += 1
        entries = [
            e for e in self.store.watch_all()
            if not (e.get("kind") == "nursery" and self._monitor_cycles % NURSERY_CHECK_EVERY != 1)
        ]
        entries.sort(key=self._priority_key)
        prefetched = await self._prefetch_monitor(entries)

        async def _segment(entry):
            async with self._segments:
                return await self._monitor_one(entry, prefetched.get(entry["pool_address"]))

        outcomes = await asyncio.gather(*(_segment(e) for e in entries))
        return [o for o in outcomes if o is not None]

    async def _prefetch_monitor(self, entries: list[dict]) -> dict[str, FetchResult]:
        """Batch-fetch tracked pools when the client supports it
        (GeckoTerminal free tier: ~30 calls/minute cannot afford one
        call per pool). Each pool keeps its own auditable snapshot:
        the pool object plus the included token/dex records it
        references. A failed chunk skips those pools this cycle
        instead of falling back to per-pool calls that would blow
        the rate limit."""
        pools_multi = getattr(self.client, "pools_multi", None)
        if pools_multi is None or not entries:
            return {}
        prefetched: dict[str, FetchResult] = {}
        addresses = [e["pool_address"] for e in entries]
        for start in range(0, len(addresses), MULTI_BATCH):
            chunk = addresses[start:start + MULTI_BATCH]
            try:
                result = await pools_multi("solana", chunk)
            except Exception as exc:
                print(f"[tailproof] monitor batch fetch failed ({len(chunk)} pools): {exc}")
                continue
            included = result.raw.get("included", []) or []
            for item in result.raw.get("data", []) or []:
                address = (item.get("attributes", {}) or {}).get("address", "")
                if not address:
                    continue
                rel = item.get("relationships", {}) or {}
                wanted = {
                    (rel.get(key, {}).get("data", {}) or {}).get("id")
                    for key in ("base_token", "quote_token", "dex")
                }
                raw = {
                    "data": item,
                    "included": [inc for inc in included if inc.get("id") in wanted],
                }
                prefetched[address] = FetchResult(
                    endpoint="/networks/solana/pools/multi",
                    fetched_at=result.fetched_at,
                    raw=raw,
                )
        return prefetched

    def _priority_key(self, entry: dict) -> tuple[int, float]:
        """Download-manager queue order: opportunity pools first, then
        pools whose reserve is falling fastest, nursery last. The
        pools closest to draining get re-checked first."""
        kind_rank = {"opp": 0, "watch": 1, "nursery": 2}.get(entry.get("kind"), 1)
        decline = 1.0
        latest = self.store.latest_reserve(entry["pool_address"])
        if latest:
            baseline = self.store.reserve_baseline(entry["pool_address"], latest[0])
            if baseline:
                decline = latest[1] / baseline
        return (kind_rank, decline)

    async def _monitor_one(self, entry: dict, prefetched: FetchResult | None = None) -> dict | None:
        address = entry["pool_address"]
        if prefetched is not None:
            result = prefetched
        elif hasattr(self.client, "pools_multi"):
            # Batch mode: a pool missing from the batch response was
            # either in a failed chunk or delisted upstream. Skip it
            # this cycle; per-pool fallback would blow the free
            # rate limit. A pool unseen for over 24 hours is delisted
            # for good and leaves tracking.
            latest = self.store.latest_reserve(address)
            if latest:
                unseen_minutes = (_now() - datetime.fromisoformat(latest[0])).total_seconds() / 60.0
                if unseen_minutes > MAX_POOL_AGE_MINUTES:
                    self.store.watch_remove(address)
            return None
        else:
            try:
                result = await self.client.pool_detail("solana", address)
            except Exception as exc:  # one failing pool must not starve the cycle
                print(f"[tailproof] monitor fetch failed for {address}: {exc}")
                return None
        snapshot_id = self.store.save_snapshot(result.fetched_at, result.endpoint, address, result.raw)
        data = result.raw.get("data")
        if not data:
            return None
        pool = parse_pool(data, result.fetched_at)
        self.store.upsert_pool(pool, result.fetched_at)
        self.store.add_reserve_sample(address, result.fetched_at, pool["reserve_in_usd"])
        if pool["pool_age_minutes"] > MAX_POOL_AGE_MINUTES:
            self.store.watch_remove(address)
            return None
        if entry.get("kind") == "nursery":
            if pool["reserve_in_usd"] >= MIN_RESERVE_USD:
                self._track(address, pool["reserve_in_usd"], result.fetched_at, kind="watch")
            elif pool["reserve_in_usd"] < NURSERY_DROP_RESERVE_USD:
                self.store.watch_remove(address)
                return None
            else:
                self.store.watch_add(address, pool["reserve_in_usd"], result.fetched_at, kind="nursery")
                return None
        reserve_15m = self.store.reserve_baseline(address, result.fetched_at)
        # A collapsed pool with no fresh baseline (for example the
        # first cycle after an outage) is dead weight, not a fresh
        # 15-minute drain: retire it quietly with an auditable
        # IGNORE decision instead of a misleading risk alert.
        if reserve_15m is None and pool["reserve_in_usd"] < NURSERY_DROP_RESERVE_USD:
            return await self._record_retired(pool, result.fetched_at, snapshot_id)
        # Reserve collapse with a fresh baseline: migration or drain?
        if reserve_15m and reserve_15m >= 2_000 and pool["reserve_in_usd"] < 0.7 * reserve_15m:
            successor = await self._check_migration(pool)
            if successor is not None:
                return await self._record_migration(
                    pool, successor, result.fetched_at, snapshot_id, result.raw)
        try:
            return await self._evaluate_and_act(pool, result.fetched_at, snapshot_id, result.raw, reserve_15m)
        except Exception as exc:  # isolate per-pool failures
            print(f"[tailproof] monitor evaluate failed for {address}: {exc}")
            return None

    async def _record_retired(self, pool: dict, fetched_at: str, snapshot_id: int) -> dict:
        from .scoring import ScoreResult

        result = ScoreResult(
            0.0, {"liquidity": 0.0, "flow": 0.0, "safety": 0.0, "tradability": 0.0},
            Decision.IGNORE, ["STALE_BASELINE_DEAD_POOL"],
            [f"reserve ${pool['reserve_in_usd']:,.0f} with no fresh 15m baseline; retired without a drain claim"],
        )
        decision_id = self.store.save_decision(_now().isoformat(), pool["address"], result, snapshot_id, None)
        self.store.watch_remove(pool["address"])
        return {"pool": pool["address"], "score": 0.0, "decision": Decision.IGNORE.value,
                "flags": result.flags, "alert_sent": False, "memo_signature": None,
                "decision_id": decision_id}

    async def _verify(self, pool: dict):
        """Safety and tradability are independent checks: run them as
        parallel segments instead of one after the other."""
        if not pool["base_mint"]:
            return _unknown_safety(), _unknown_tradability()
        return await asyncio.gather(
            self.verifier.safety(pool["base_mint"]),
            self.verifier.tradability(pool["base_mint"]),
        )

    async def _record_migration(self, pool: dict, successor: dict, fetched_at: str,
                                snapshot_id: int, raw_snapshot: dict) -> dict:
        metrics = _metrics_from(pool, None)
        safety, tradability = await self._verify(pool)
        result = evaluate(metrics, safety, tradability)
        result.decision = Decision.WATCHLIST
        if "POOL_MIGRATED" not in result.flags:
            result.flags.append("POOL_MIGRATED")
        result.reasons.append(
            f"reserve moved to successor pool {successor['address']} "
            f"({successor.get('dex_id', '')}, ${successor['reserve_in_usd']:,.0f}); migration, not a drain"
        )
        decision_id = self.store.save_decision(_now().isoformat(), pool["address"], result, snapshot_id, None)
        self.store.watch_remove(pool["address"])
        self._track(successor["address"], successor["reserve_in_usd"], fetched_at, kind="watch")
        return {"pool": pool["address"], "score": result.total, "decision": result.decision.value,
                "flags": result.flags, "alert_sent": False, "memo_signature": None,
                "decision_id": decision_id}

    async def _evaluate_and_act(self, pool: dict, fetched_at: str, snapshot_id: int,
                                raw_snapshot: dict, reserve_15m_ago: float | None = None) -> dict:
        metrics = _metrics_from(pool, reserve_15m_ago)
        safety, tradability = await self._verify(pool)
        result = evaluate(metrics, safety, tradability)
        decided_at = _now().isoformat()

        memo_signature: str | None = None
        alert_sent = False
        if result.decision in (Decision.ALERT_OPPORTUNITY, Decision.ALERT_RISK):
            if self._cooldown_passed(pool["address"], result.decision.value):
                memo_signature = await self.verifier.write_memo_receipt(
                    pool["address"], result.total, result.decision.value, raw_snapshot
                )
                text = format_alert(pool, metrics, safety, tradability, result,
                                    fetched_at, snapshot_id, memo_signature)
                alert_sent = await self.notifier.send(text)
                if alert_sent:
                    self.store.record_alert(pool["address"], result.decision.value, decided_at)
            if result.decision is Decision.ALERT_OPPORTUNITY:
                # Keep watching alerted pools: drain detection and
                # precision measurement both need the follow-up data.
                self._track(pool["address"], pool["reserve_in_usd"], decided_at, kind="opp")
            else:
                # A drained or unsellable pool is terminal. Leaving it
                # tracked would repeat the same risk decision every
                # cycle and waste monitor budget on a dead pool.
                self.store.watch_remove(pool["address"])
        elif result.decision is Decision.WATCHLIST:
            self._track(pool["address"], pool["reserve_in_usd"], decided_at, kind="watch")
        elif result.decision is Decision.IGNORE:
            self.store.watch_remove(pool["address"])

        decision_id = self.store.save_decision(
            decided_at, pool["address"], result, snapshot_id, memo_signature
        )
        return {
            "pool": pool["address"],
            "score": result.total,
            "decision": result.decision.value,
            "flags": result.flags,
            "alert_sent": alert_sent,
            "memo_signature": memo_signature,
            "decision_id": decision_id,
        }

    def _cooldown_passed(self, pool_address: str, decision: str) -> bool:
        last = self.store.last_alert_at(pool_address, decision)
        if last is None:
            return True
        return _now() - datetime.fromisoformat(last) >= ALERT_COOLDOWN

    async def run(self) -> None:
        last_research = 0.0
        last_prune = 0.0
        loop = asyncio.get_running_loop()
        while True:
            cycle_start = loop.time()
            now = cycle_start
            try:
                if now - last_research >= RESEARCH_INTERVAL_S:
                    await self.research_cycle()
                    last_research = now
                await self.monitor_cycle()
                if now - last_prune >= 3600:
                    self.store.prune_snapshots()
                    last_prune = now
            except Exception as exc:  # keep the agent alive across API hiccups
                print(f"[tailproof] cycle error: {exc}")
            # Cadence-anchored sleep: the sampling interval stays at
            # MONITOR_INTERVAL_S instead of interval + cycle duration,
            # so parallel segments translate into fresher samples.
            elapsed = loop.time() - cycle_start
            print(f"[tailproof] cycle span {elapsed:.1f}s")
            await asyncio.sleep(max(0.0, MONITOR_INTERVAL_S - elapsed))


def _unknown_safety():
    from .scoring import SafetyChecks

    return SafetyChecks()


def _unknown_tradability():
    from .scoring import Tradability

    return Tradability()


async def _main() -> None:
    cfg = Config.from_env(require_coingecko=True, require_telegram=False)
    if not cfg.telegram_chat_id or not (cfg.telegram_bot_token or cfg.telegram_helper_path):
        raise RuntimeError(
            "Telegram alerts need TELEGRAM_CHAT_ID plus TELEGRAM_BOT_TOKEN or TELEGRAM_HELPER_PATH"
        )
    agent = Agent(cfg)
    try:
        await agent.run()
    finally:
        await agent.aclose()


if __name__ == "__main__":
    asyncio.run(_main())
