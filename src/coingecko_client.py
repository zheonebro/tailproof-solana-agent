"""CoinGecko Analyst API client (onchain endpoints).

Base URL for paid plans: https://pro-api.coingecko.com/api/v3 with header
``x-cg-pro-api-key``. Every response is returned together with its raw JSON
so the caller can persist an auditable snapshot before any scoring happens.
"""
from __future__ import annotations

import asyncio
import time
from dataclasses import dataclass
from datetime import datetime, timezone

import httpx

from .http_util import make_async_client

BASE_URL = "https://pro-api.coingecko.com/api/v3"


def _f(value, default: float = 0.0) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def _i(value, default: int = 0) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


@dataclass
class FetchResult:
    endpoint: str
    fetched_at: str  # ISO-8601 UTC
    raw: dict


class RateLimiter:
    """Simple token bucket: at most ``per_minute`` requests per minute."""

    def __init__(self, per_minute: int = 400):
        self._interval = 60.0 / max(per_minute, 1)
        self._lock = asyncio.Lock()
        self._next_at = 0.0

    async def wait(self) -> None:
        async with self._lock:
            now = time.monotonic()
            start = max(now, self._next_at)
            self._next_at = start + self._interval
        delay = start - now
        if delay > 0:
            await asyncio.sleep(delay)


class CoinGeckoClient:
    def __init__(self, api_key: str, per_minute: int = 400, timeout: float = 20.0):
        self._client = make_async_client(
            base_url=BASE_URL,
            headers={"x-cg-pro-api-key": api_key, "accept": "application/json"},
            timeout=timeout,
        )
        self._limiter = RateLimiter(per_minute)

    async def aclose(self) -> None:
        await self._client.aclose()

    async def _get(self, path: str, params: dict | None = None) -> FetchResult:
        last_exc: Exception | None = None
        for attempt in range(4):
            await self._limiter.wait()
            try:
                resp = await self._client.get(path, params=params or {})
                if resp.status_code == 429 or resp.status_code >= 500:
                    await asyncio.sleep(2 ** attempt)
                    continue
                resp.raise_for_status()
                return FetchResult(
                    endpoint=path,
                    fetched_at=datetime.now(timezone.utc).isoformat(),
                    raw=resp.json(),
                )
            except httpx.HTTPError as exc:  # network error or non-retryable status
                last_exc = exc
                if isinstance(exc, httpx.HTTPStatusError) and exc.response.status_code < 500:
                    raise
                await asyncio.sleep(2 ** attempt)
        raise RuntimeError(f"CoinGecko request failed after retries: {path}") from last_exc

    async def new_pools(self, network: str = "solana", page: int = 1) -> FetchResult:
        return await self._get(
            f"/onchain/networks/{network}/new_pools",
            {"include": "base_token,quote_token,dex", "page": page},
        )

    async def trending_pools(self, network: str = "solana") -> FetchResult:
        return await self._get(
            f"/onchain/networks/{network}/trending_pools",
            {"include": "base_token,quote_token,dex"},
        )

    async def megafilter(self, network: str = "solana") -> FetchResult:
        """Pools matching broad filters; catches young pools that already
        crossed the reserve threshold but scrolled off the new_pools page."""
        return await self._get(
            "/onchain/pools/megafilter",
            {"networks": network, "include": "base_token,quote_token,dex"},
        )

    async def pool_detail(self, network: str, address: str) -> FetchResult:
        return await self._get(
            f"/onchain/networks/{network}/pools/{address}",
            {"include": "base_token,quote_token,dex"},
        )

    async def token_detail(self, network: str, address: str) -> FetchResult:
        return await self._get(f"/onchain/networks/{network}/tokens/{address}")

    async def token_pools(self, network: str, token_address: str) -> FetchResult:
        """All pools for one token; used to tell a bonding-curve
        migration (liquidity moved to a successor pool) from a drain."""
        return await self._get(
            f"/onchain/networks/{network}/tokens/{token_address}/pools",
            {"include": "base_token,quote_token,dex"},
        )

    async def pool_ohlcv_minute(self, network: str, address: str, limit: int = 60) -> FetchResult:
        return await self._get(
            f"/onchain/networks/{network}/pools/{address}/ohlcv/minute",
            {"aggregate": 1, "limit": limit},
        )

    async def sol_price_usd(self) -> FetchResult:
        return await self._get("/simple/price", {"ids": "solana", "vs_currencies": "usd"})


def parse_pool(item: dict, fetched_at: str) -> dict:
    """Flatten one pool object from a list/detail response into plain fields.

    Every value keeps the API field it came from in the caller-visible dict so
    alerts can cite sources (e.g. ``reserve_in_usd``).
    """
    attrs = item.get("attributes", {}) or {}
    rel = item.get("relationships", {}) or {}
    tx = attrs.get("transactions", {}) or {}
    vol = attrs.get("volume_usd", {}) or {}
    created = attrs.get("pool_created_at")
    age_minutes = 0.0
    if created:
        try:
            created_dt = datetime.fromisoformat(created.replace("Z", "+00:00"))
            fetched_dt = datetime.fromisoformat(fetched_at)
            age_minutes = max(0.0, (fetched_dt - created_dt).total_seconds() / 60.0)
        except ValueError:
            age_minutes = 0.0
    return {
        "address": attrs.get("address", ""),
        "name": attrs.get("name", ""),
        "dex_id": (rel.get("dex", {}).get("data", {}) or {}).get("id", ""),
        "base_mint": (rel.get("base_token", {}).get("data", {}) or {}).get("id", "").split("_")[-1],
        "quote_mint": (rel.get("quote_token", {}).get("data", {}) or {}).get("id", "").split("_")[-1],
        "base_token_price_usd": _f(attrs.get("base_token_price_usd")),
        "reserve_in_usd": _f(attrs.get("reserve_in_usd")),
        "volume_h1_usd": _f(vol.get("h1")),
        "buys_m15": _i((tx.get("m15", {}) or {}).get("buys")),
        "sells_m15": _i((tx.get("m15", {}) or {}).get("sells")),
        "buys_h1": _i((tx.get("h1", {}) or {}).get("buys")),
        "sells_h1": _i((tx.get("h1", {}) or {}).get("sells")),
        "price_change_m15_pct": _f((attrs.get("price_change_percentage", {}) or {}).get("m15")),
        "price_change_h1_pct": _f((attrs.get("price_change_percentage", {}) or {}).get("h1")),
        "pool_created_at": created or "",
        "pool_age_minutes": age_minutes,
    }
