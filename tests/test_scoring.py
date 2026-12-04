import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from scoring import Decision, PoolMetrics, SafetyChecks, Tradability, evaluate


def good_pool(**over) -> PoolMetrics:
    base = dict(
        reserve_usd=48_210,
        reserve_usd_15m_ago=42_900,
        volume_h1_usd=112_450,
        buys_m15=60,
        sells_m15=40,
        buys_h1=210,
        sells_h1=140,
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


def test_young_pool_is_held_at_watchlist():
    result = evaluate(good_pool(pool_age_minutes=2.0), safe(), tradable())
    assert result.decision is Decision.WATCHLIST
    assert "YOUNG_POOL" in result.flags


def test_thin_flow_is_held_at_watchlist():
    result = evaluate(good_pool(buys_h1=3, sells_h1=0, buys_m15=3, sells_m15=0), safe(), tradable())
    assert result.decision is Decision.WATCHLIST
    assert "THIN_FLOW" in result.flags


def test_high_buy_impact_blocks_opportunity():
    t = Tradability(buy_price_impact_pct=87.97, sell_route_exists=True, sell_price_impact_pct=0.86)
    result = evaluate(good_pool(), safe(), t)
    assert result.decision is Decision.WATCHLIST
    assert "HIGH_BUY_IMPACT" in result.flags


def test_unknown_sell_impact_blocks_opportunity():
    t = Tradability(buy_price_impact_pct=0.5, sell_route_exists=True, sell_price_impact_pct=None)
    result = evaluate(good_pool(), safe(), t)
    assert result.decision is Decision.WATCHLIST
    assert "HIGH_SELL_IMPACT" in result.flags


def test_flow_small_sample_confidence_scaling():
    few = evaluate(good_pool(buys_h1=5, sells_h1=0, buys_m15=5, sells_m15=0), safe(), tradable())
    many = evaluate(good_pool(buys_h1=500, sells_h1=0, buys_m15=50, sells_m15=0), safe(), tradable())
    assert few.components["flow"] < many.components["flow"]


def test_bonding_curve_no_sell_route_is_watchlist_when_dispersed():
    t = Tradability(buy_price_impact_pct=0.4, sell_route_exists=False, sell_price_impact_pct=None)
    result = evaluate(good_pool(dex_id="meteora-dbc"), safe(), t)
    assert result.decision is Decision.WATCHLIST
    assert "BONDING_CURVE_NO_JUPITER_SELL_ROUTE" in result.flags


def test_bonding_curve_no_sell_route_is_risk_when_concentrated():
    s = SafetyChecks(mint_authority_revoked=True, freeze_authority_revoked=True, top10_holder_pct=49.0)
    t = Tradability(buy_price_impact_pct=0.4, sell_route_exists=False, sell_price_impact_pct=None)
    result = evaluate(good_pool(dex_id="pump-fun"), s, t)
    assert result.decision is Decision.ALERT_RISK


def test_frenzy_flow_is_held_at_watchlist_even_at_45_minutes():
    # 4 Dec gate: flow>=20 bucket precision 20% (10/49); a 45-minute pool
    # in launch frenzy must wait, not alert.
    result = evaluate(good_pool(pool_age_minutes=45.0, buys_h1=900, sells_h1=100,
                                buys_m15=300, sells_m15=30), safe(), tradable())
    assert result.decision is Decision.WATCHLIST
    assert "FRENZY_FLOW" in result.flags
    assert result.components["flow"] >= 20


def test_calm_45_minute_pool_alerts():
    result = evaluate(good_pool(pool_age_minutes=45.0), safe(), tradable())
    assert result.decision is Decision.ALERT_OPPORTUNITY
    assert result.components["flow"] < 20


def test_launch_distribution_top10_below_15_is_held():
    # 4 Dec gate: top10<15 bucket precision 25% (20/80).
    s = SafetyChecks(mint_authority_revoked=True, freeze_authority_revoked=True, top10_holder_pct=8.0)
    result = evaluate(good_pool(pool_age_minutes=45.0), s, tradable())
    assert result.decision is Decision.WATCHLIST
    assert "LAUNCH_DISTRIBUTION" in result.flags


def test_top10_at_15_passes_distribution_gate():
    s = SafetyChecks(mint_authority_revoked=True, freeze_authority_revoked=True, top10_holder_pct=15.0)
    result = evaluate(good_pool(pool_age_minutes=45.0), s, tradable())
    assert result.decision is Decision.ALERT_OPPORTUNITY


def test_pool_under_30_minutes_is_held_at_watchlist():
    # 3 Dec evening measurement: pools alerted at 10-12m drained 4 of 9.
    result = evaluate(good_pool(pool_age_minutes=20.0), safe(), tradable())
    assert result.decision is Decision.WATCHLIST
    assert "YOUNG_POOL" in result.flags


def test_bags_fm_no_sell_route_is_watchlist_when_dispersed():
    t = Tradability(buy_price_impact_pct=0.4, sell_route_exists=False, sell_price_impact_pct=None)
    result = evaluate(good_pool(dex_id="bags-fm"), safe(), t)
    assert result.decision is Decision.WATCHLIST
    assert "BONDING_CURVE_NO_JUPITER_SELL_ROUTE" in result.flags


def test_small_baseline_cannot_fire_drain():
    result = evaluate(good_pool(reserve_usd=400, reserve_usd_15m_ago=900), safe(), tradable())
    assert "LIQUIDITY_DRAIN" not in result.flags
