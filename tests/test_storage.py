import os
import sys
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.scoring import Decision, ScoreResult
from src.storage import Store


def _result(decision):
    return ScoreResult(
        total=80.0,
        components={"liquidity": 20.0, "flow": 18.0, "safety": 28.0, "tradability": 14.0},
        decision=decision,
        flags=[],
        reasons=["test"],
    )


def test_dashboard_stats_counts_decisions_alerts_memos_and_tracking(tmp_path):
    store = Store(str(tmp_path / "stats.db"))
    store.save_decision(
        "2026-12-06T01:00:00+00:00", "PoolOpp", _result(Decision.ALERT_OPPORTUNITY), 1, "MemoSig"
    )
    store.save_decision(
        "2026-12-06T02:00:00+00:00", "PoolRisk", _result(Decision.ALERT_RISK), 2, None
    )
    store.record_alert("PoolOpp", Decision.ALERT_OPPORTUNITY.value, "2026-12-06T01:00:01+00:00")
    store.watch_add("PoolOpp", 50_000, "2026-12-06T01:00:00+00:00", kind="opp")
    store.watch_add("PoolWatch", 25_000, "2026-12-06T01:00:00+00:00", kind="watch")
    store.watch_add("PoolNursery", 2_500, "2026-12-06T01:00:00+00:00", kind="nursery")

    stats = store.dashboard_stats()

    assert stats == {
        "decisions": 2,
        "alerts_sent": 1,
        "devnet_memos": 1,
        "tracked_pools": 3,
        "tracked_by_kind": {"opp": 1, "watch": 1, "nursery": 1},
        "latest_decision_at": "2026-12-06T02:00:00+00:00",
    }


def test_prune_keeps_alerted_pool_samples_for_14_days(tmp_path):
    # 7 Dec 2026 gate: the 48h prune deleted the evidence the gate
    # audits (4 Dec gate labelled 130 pools, 7 Dec gate only 65; all
    # 386 stale-baseline drains sat before the prune cutoff).
    store = Store(str(tmp_path / "prune.db"))
    now = datetime.now(timezone.utc)
    three_days = (now - timedelta(days=3)).isoformat()
    fifteen_days = (now - timedelta(days=15)).isoformat()
    one_hour = (now - timedelta(hours=1)).isoformat()
    store.save_decision(three_days, "PoolAlerted", _result(Decision.ALERT_OPPORTUNITY), 1, None)
    store.save_decision(three_days, "PoolRisk", _result(Decision.ALERT_RISK), 2, None)
    store.save_snapshot(three_days, "/pools", "PoolAlerted", {"data": {}})
    store.save_snapshot(fifteen_days, "/pools", "PoolPlain", {"data": {}})
    store.add_reserve_sample("PoolAlerted", three_days, 10_000)
    store.add_reserve_sample("PoolAlerted", fifteen_days, 9_000)
    store.add_reserve_sample("PoolRisk", fifteen_days, 9_000)
    store.add_reserve_sample("PoolPlain", three_days, 10_000)
    store.add_reserve_sample("PoolPlain", one_hour, 11_000)

    deleted_snapshots = store.prune_snapshots()

    assert deleted_snapshots == 2  # snapshots still prune at 48h
    assert store.reserve_near("PoolAlerted", three_days) == 10_000  # alerted, 3d: kept
    assert store.reserve_near("PoolAlerted", fifteen_days) is None  # alerted, 15d: pruned
    assert store.reserve_near("PoolRisk", fifteen_days) is None  # alerted, 15d: pruned
    assert store.reserve_near("PoolPlain", three_days) is None  # unalerted, 3d: pruned
    assert store.reserve_near("PoolPlain", one_hour) == 11_000  # unalerted, recent: kept
