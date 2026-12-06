import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from fastapi.testclient import TestClient

from src.dashboard import create_app
from src.scoring import Decision, ScoreResult
from src.storage import Store


def test_dashboard_shows_decisions_and_attribution(tmp_path):
    store = Store(str(tmp_path / "dash.db"))
    result = ScoreResult(
        total=84.0,
        components={"liquidity": 20.0, "flow": 18.0, "safety": 28.0, "tradability": 18.0},
        decision=Decision.ALERT_OPPORTUNITY,
        flags=[],
        reasons=["reserve_in_usd=$48,210"],
    )
    store.save_decision("2026-12-10T14:22:05+00:00", "PoolStrong111", result, 42, "FakeMemoSig111")
    store.record_alert("PoolStrong111", Decision.ALERT_OPPORTUNITY.value, "2026-12-10T14:22:06+00:00")
    store.watch_add("PoolStrong111", 48_210, "2026-12-10T14:22:05+00:00", kind="opp")
    client = TestClient(create_app(store))
    page = client.get("/")
    assert page.status_code == 200
    assert "Data by Coingecko API" in page.text
    assert "Total decisions" in page.text
    assert "Alerts sent" in page.text
    assert "Devnet memos" in page.text
    assert "Tracked pools" in page.text
    assert "1 opportunity" in page.text
    assert "40.0%" in page.text
    assert "FRENZY_FLOW" in page.text
    assert "58.6%" in page.text
    assert "7.2 sec" in page.text
    assert 'class="decision-badge decision-opportunity"' in page.text
    assert "ALERT_OPPORTUNITY" in page.text
    assert "FakeMemoSig111" in page.text
    assert "https://solscan.io/tx/FakeMemoSig111?cluster=devnet" in page.text
    api = client.get("/api/decisions")
    assert api.json()[0]["pool_address"] == "PoolStrong111"
