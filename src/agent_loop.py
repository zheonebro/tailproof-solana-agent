"""TailProof agent loop: Research -> Monitor -> Decide -> Act.

Call budget: the Analyst plan allows 500k calls until 31 Dec. Research runs
every 2 minutes (2 calls) and monitoring is capped at 20 watchlist pools
(1 call each per minute), which keeps the whole hackathon window near
300k calls worst case.
"""
from __future__ import annotations

import asyncio
from datetime import datetime, timedelta, timezone

from .coingecko_client import CoinGeckoClient, parse_pool
from .config import Config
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
MONITOR_INTERVAL_S = 60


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
        self.client = client or CoinGeckoClient(cfg.coingecko_api_key)
        self.verifier = verifier or SolanaVerifier(
            cfg.solana_rpc_urls, cfg.solana_devnet_rpc_url, cfg.devnet_keypair_path
        )
        self.notifier = notifier or TelegramNotifier(
            cfg.telegram_bot_token, cfg.telegram_chat_id, helper_path=cfg.telegram_helper_path
        )
        self._monitor_cycles = 0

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
        for fetch in (self.client.new_pools, self.client.trending_pools, self.client.megafilter):
            try:
                result = await fetch()
            except Exception as exc:  # one failing endpoint must not kill the cycle
                print(f"[tailproof] research fetch failed: {exc}")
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
                    try:
                        outcome = await self._evaluate_and_act(pool, result.fetched_at, snapshot_id, result.raw)
                        evaluated.append(outcome)
                    except Exception as exc:  # isolate per-pool failures
                        print(f"[tailproof] evaluate failed for {pool['address']}: {exc}")
                elif pool["reserve_in_usd"] >= NURSERY_MIN_RESERVE_USD:
                    if self.store.watch_count("nursery") < NURSERY_CAP:
                        self.store.watch_add(pool["address"], pool["reserve_in_usd"],
                                             result.fetched_at, kind="nursery")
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
        outcomes: list[dict] = []
        for entry in self.store.watch_all():
            address = entry["pool_address"]
            if entry.get("kind") == "nursery" and self._monitor_cycles % NURSERY_CHECK_EVERY != 1:
                continue
            try:
                result = await self.client.pool_detail("solana", address)
            except Exception as exc:  # one failing pool must not starve the cycle
                print(f"[tailproof] monitor fetch failed for {address}: {exc}")
                continue
            snapshot_id = self.store.save_snapshot(result.fetched_at, result.endpoint, address, result.raw)
            data = result.raw.get("data")
            if not data:
                continue
            pool = parse_pool(data, result.fetched_at)
            self.store.upsert_pool(pool, result.fetched_at)
            self.store.add_reserve_sample(address, result.fetched_at, pool["reserve_in_usd"])
            if pool["pool_age_minutes"] > MAX_POOL_AGE_MINUTES:
                self.store.watch_remove(address)
                continue
            if entry.get("kind") == "nursery":
                if pool["reserve_in_usd"] >= MIN_RESERVE_USD:
                    self._track(address, pool["reserve_in_usd"], result.fetched_at, kind="watch")
                elif pool["reserve_in_usd"] < NURSERY_DROP_RESERVE_USD:
                    self.store.watch_remove(address)
                    continue
                else:
                    self.store.watch_add(address, pool["reserve_in_usd"], result.fetched_at, kind="nursery")
                    continue
            reserve_15m = self.store.reserve_baseline(address, result.fetched_at)
            # A collapsed pool with no fresh baseline (for example the
            # first cycle after an outage) is dead weight, not a fresh
            # 15-minute drain: retire it quietly with an auditable
            # IGNORE decision instead of a misleading risk alert.
            if reserve_15m is None and pool["reserve_in_usd"] < NURSERY_DROP_RESERVE_USD:
                outcome = await self._record_retired(pool, result.fetched_at, snapshot_id)
                outcomes.append(outcome)
                continue
            # Reserve collapse with a fresh baseline: migration or drain?
            if reserve_15m and reserve_15m >= 2_000 and pool["reserve_in_usd"] < 0.7 * reserve_15m:
                successor = await self._check_migration(pool)
                if successor is not None:
                    outcome = await self._record_migration(
                        pool, successor, result.fetched_at, snapshot_id, result.raw)
                    outcomes.append(outcome)
                    continue
            try:
                outcome = await self._evaluate_and_act(pool, result.fetched_at, snapshot_id, result.raw, reserve_15m)
            except Exception as exc:  # isolate per-pool failures
                print(f"[tailproof] monitor evaluate failed for {address}: {exc}")
                continue
            outcomes.append(outcome)
        return outcomes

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

    async def _record_migration(self, pool: dict, successor: dict, fetched_at: str,
                                snapshot_id: int, raw_snapshot: dict) -> dict:
        metrics = _metrics_from(pool, None)
        safety = await self.verifier.safety(pool["base_mint"]) if pool["base_mint"] else _unknown_safety()
        tradability = await self.verifier.tradability(pool["base_mint"]) if pool["base_mint"] else _unknown_tradability()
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
        safety = await self.verifier.safety(pool["base_mint"]) if pool["base_mint"] else _unknown_safety()
        tradability = await self.verifier.tradability(pool["base_mint"]) if pool["base_mint"] else _unknown_tradability()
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
            now = loop.time()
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
            await asyncio.sleep(MONITOR_INTERVAL_S)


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
