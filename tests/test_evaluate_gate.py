import importlib.util
from datetime import datetime, timedelta, timezone
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "evaluate_gate", Path(__file__).resolve().parent.parent / "tools" / "evaluate_gate.py"
)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

T0 = datetime(2026, 12, 3, 4, 22, 59, tzinfo=timezone.utc)


def test_baseline_picks_sample_in_10_20_window_closest_to_15():
    samples = [
        (T0 - timedelta(minutes=14), 36_777.0),
        (T0 - timedelta(minutes=13), 37_048.0),
        (T0 - timedelta(minutes=2), 100.0),
    ]
    picked = mod.baseline_sample(samples, T0)
    assert picked is not None
    assert picked[1] == 36_777.0  # 14m old, closest to the 15m target


def test_baseline_none_when_only_stale_sample_exists():
    samples = [(T0 - timedelta(minutes=753), 10_000.0)]
    assert mod.baseline_sample(samples, T0) is None


def test_baseline_none_when_no_sample_at_or_before_10m():
    samples = [(T0 - timedelta(minutes=5), 10_000.0)]
    assert mod.baseline_sample(samples, T0) is None


def test_classify_drain_confirmed_when_sample_in_fetched_at_window():
    # 9 Dec live case (pool 9BJ7toBg): fetched_at 23:19:05, baseline
    # sample 22:59:19 is 19m46s old — inside the 10-20m window.
    fetched_at = datetime(2026, 12, 9, 23, 19, 5, tzinfo=timezone.utc)
    samples = [
        (fetched_at - timedelta(minutes=19, seconds=46), 31_935.0),
        (fetched_at - timedelta(minutes=9, seconds=22), 31_935.0),
        (fetched_at, 0.0),
    ]
    cls, age = mod.classify_drain(samples, fetched_at, False, "meteora-damm-v2")
    assert cls == "CONFIRMED_DRAIN"
    assert age == 19.8


def test_classify_drain_stale_when_window_misses_despite_history():
    # Same samples judged at decided_at 23:19:41 (36s later): the
    # 22:59:19 sample is 22s too early, 23:09:43 is 2s too late —
    # history exists, so this is genuinely stale, and it is why the
    # audit must use fetched_at, not decided_at, as t0.
    decided_at = datetime(2026, 12, 9, 23, 19, 41, tzinfo=timezone.utc)
    samples = [
        (decided_at - timedelta(minutes=20, seconds=22), 31_935.0),
        (decided_at - timedelta(minutes=9, seconds=58), 31_935.0),
        (decided_at, 0.0),
    ]
    cls, age = mod.classify_drain(samples, decided_at, False, "meteora-damm-v2")
    assert cls == "STALE_BASELINE"
    assert age is None


def test_classify_drain_unverifiable_when_no_history_predates_window():
    # Pool first seen inside the window (or its older samples were
    # pruned): no retained sample at or before t0-10m, so the
    # evidence that could prove a fresh baseline is gone.
    samples = [(T0 - timedelta(minutes=5), 10_000.0), (T0, 0.0)]
    cls, age = mod.classify_drain(samples, T0, False, "pumpswap")
    assert cls == "UNVERIFIABLE_BASELINE"
    assert age is None


def test_classify_drain_migration_and_bonding():
    samples = [(T0 - timedelta(minutes=15), 20_000.0), (T0, 0.0)]
    assert mod.classify_drain(samples, T0, True, "pumpswap")[0] == "MIGRATION_FALSE"
    assert mod.classify_drain(samples, T0, False, "meteora-dbc")[0] == "UNCONFIRMED_BONDING"


def test_estimate_cumulative_calls_counts_decisions_plus_research():
    now = datetime(2026, 12, 7, 3, 10, tzinfo=timezone.utc)
    first = "2026-12-07T02:10:00+00:00"
    # 1 hour span = 30 research cycles x 3 list calls = 90
    assert mod.estimate_cumulative_calls(1000, first, now) == 1090
    assert mod.estimate_cumulative_calls(1000, None, now) == 1000
