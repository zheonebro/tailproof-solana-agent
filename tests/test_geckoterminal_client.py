import asyncio
import os
import sys
from datetime import datetime, timedelta, timezone

import httpx
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.coingecko_client import parse_pool
from src.geckoterminal_client import MULTI_BATCH, GeckoTerminalClient


def _gt_pool_item(address: str = "PoolGT111") -> dict:
    created = (datetime.now(timezone.utc) - timedelta(minutes=42)).isoformat()
    return {
        "id": f"solana_{address}",
        "type": "pool",
        "attributes": {
            "address": address,
            "name": "TOKENX / SOL",
            "base_token_price_usd": "0.00412",
            "reserve_in_usd": "48210.55",
            "volume_usd": {"m5": "100", "h1": "112450", "h6": "300000", "h24": "900000"},
            "transactions": {"m15": {"buys": 60, "sells": 40}, "h1": {"buys": 210, "sells": 140}},
            "price_change_percentage": {"m15": "18.4", "h1": "42.0"},
            "pool_created_at": created,
        },
        "relationships": {
            "dex": {"data": {"id": "pumpswap", "type": "dex"}},
            "base_token": {"data": {"id": "solana_MintAddr1111111111111111111111111111111", "type": "token"}},
            "quote_token": {"data": {"id": "solana_So11111111111111111111111111111111111111112", "type": "token"}},
        },
    }


def _client_with_transport(handler) -> GeckoTerminalClient:
    client = GeckoTerminalClient(per_minute=6000)
    client._client = httpx.AsyncClient(
        base_url="https://api.geckoterminal.com/api/v2",
        transport=httpx.MockTransport(handler),
    )
    return client


def test_parse_pool_handles_geckoterminal_shape():
    fetched_at = datetime.now(timezone.utc).isoformat()
    pool = parse_pool(_gt_pool_item(), fetched_at)
    assert pool["address"] == "PoolGT111"
    assert pool["dex_id"] == "pumpswap"
    assert pool["base_mint"] == "MintAddr1111111111111111111111111111111"
    assert pool["reserve_in_usd"] == pytest.approx(48210.55)
    assert pool["buys_m15"] == 60
    assert 41 < pool["pool_age_minutes"] < 43


def test_megafilter_substitutes_new_pools_page_2():
    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["path"] = request.url.path
        seen["page"] = request.url.params.get("page")
        return httpx.Response(200, json={"data": []})

    client = _client_with_transport(handler)
    result = asyncio.run(client.megafilter())
    assert seen["path"] == "/api/v2/networks/solana/new_pools"
    assert seen["page"] == "2"
    assert result.endpoint == "/networks/solana/new_pools"


def test_pools_multi_path_and_batch_cap():
    seen = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["path"] = request.url.path
        return httpx.Response(200, json={"data": [_gt_pool_item("PoolA"), _gt_pool_item("PoolB")]})

    client = _client_with_transport(handler)
    result = asyncio.run(client.pools_multi("solana", ["PoolA", "PoolB"]))
    assert seen["path"] == "/api/v2/networks/solana/pools/multi/PoolA,PoolB"
    assert len(result.raw["data"]) == 2
    with pytest.raises(ValueError):
        asyncio.run(client.pools_multi("solana", [f"P{i}" for i in range(MULTI_BATCH + 1)]))
