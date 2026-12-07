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


def test_estimate_cumulative_calls_counts_decisions_plus_research():
    now = datetime(2026, 12, 7, 3, 10, tzinfo=timezone.utc)
    first = "2026-12-07T02:10:00+00:00"
    # 1 hour span = 30 research cycles x 3 list calls = 90
    assert mod.estimate_cumulative_calls(1000, first, now) == 1090
    assert mod.estimate_cumulative_calls(1000, None, now) == 1000
