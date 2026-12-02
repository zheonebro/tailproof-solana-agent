import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from scoring import Decision, PoolMetrics, SafetyChecks, Tradability, evaluate


def good_pool(**over) -> PoolMetrics:
    base = dict(
        reserve_usd=48_210,
        reserve_usd_15m_ago=42_900,
        volume_h1_usd=112_450,
        buys_m15=94,
        sells_m15=31,
        buys_h1=310,
        sells_h1=120,
        pool_age_minutes=38,
    )
    base.update(over)
    return PoolMetrics(**base)


def safe() -> SafetyChecks:
    return SafetyChecks(mint_authority_revoked=True, freeze_authority_revoked=True, top10_holder_pct=18.4)


def tradable() -> Tradability:
    return Tradability(buy_price_impact_pct=0.42, sell_route_exists=True, sell_price_impact_pct=0.55)


def test_strong_safe_pool_is_opportunity():
    result = evaluate(good_pool(), safe(), tradable())
    assert result.decision is Decision.ALERT_OPPORTUNITY
    assert result.total >= 75


def test_mint_authority_active_blocks_opportunity():
    s = SafetyChecks(mint_authority_revoked=False, freeze_authority_revoked=True, top10_holder_pct=10.0)
    result = evaluate(good_pool(), s, tradable())
    assert result.decision is not Decision.ALERT_OPPORTUNITY
    assert "MINT_AUTHORITY_ACTIVE" in result.flags


def test_unknown_authorities_block_opportunity():
    s = SafetyChecks(mint_authority_revoked=None, freeze_authority_revoked=None, top10_holder_pct=None)
    result = evaluate(good_pool(), s, tradable())
    assert result.decision is not Decision.ALERT_OPPORTUNITY


def test_liquidity_drain_is_risk_alert():
    result = evaluate(good_pool(reserve_usd=30_000, reserve_usd_15m_ago=50_000), safe(), tradable())
    assert result.decision is Decision.ALERT_RISK
    assert "LIQUIDITY_DRAIN" in result.flags


def test_no_sell_route_is_honeypot_risk():
    t = Tradability(buy_price_impact_pct=0.4, sell_route_exists=False, sell_price_impact_pct=None)
    result = evaluate(good_pool(), safe(), t)
    assert result.decision is Decision.ALERT_RISK
    assert "NO_SELL_ROUTE" in result.flags


def test_wash_volume_is_penalized():
    organic = evaluate(good_pool(volume_h1_usd=60_000), safe(), tradable())
    washed = evaluate(good_pool(volume_h1_usd=48_210 * 8), safe(), tradable())
    assert washed.components["flow"] < organic.components["flow"]


def test_thin_pool_is_ignored():
    thin = good_pool(reserve_usd=5_200, reserve_usd_15m_ago=5_100, volume_h1_usd=900,
                     buys_h1=8, sells_h1=7, buys_m15=2, sells_m15=2)
    t = Tradability(buy_price_impact_pct=6.5, sell_route_exists=True, sell_price_impact_pct=7.0)
    result = evaluate(thin, safe(), t)
    assert result.decision is Decision.IGNORE


def test_sell_heavy_flow_scores_low():
    result = evaluate(good_pool(buys_h1=40, sells_h1=200), safe(), tradable())
    assert result.components["flow"] < 5
