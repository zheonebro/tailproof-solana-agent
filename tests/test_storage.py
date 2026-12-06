import os
import sys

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
