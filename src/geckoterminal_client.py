"""GeckoTerminal free public API client (onchain endpoints).

Drop-in alternative to the CoinGecko Analyst client for when the
monthly credit cap is exhausted (19 Dec 2026: HTTP 429, error 10006,
overage off). GeckoTerminal serves the same JSON:API pool objects
(reserve_in_usd, volume_usd, transactions, price_change_percentage,
pool_created_at, dex/base_token relationships), so parse_pool and
every downstream consumer work unchanged.

Differences that matter:
- No API key; free tier allows ~30 calls/minute, so the limiter
  paces at 25/minute and the monitor batches pool fetches through
  pools/multi (up to 30 addresses per call).
- No megafilter endpoint: megafilter() substitutes new_pools page 2,
  which covers the same "young pool that scrolled off page 1" gap.
  The recorded endpoint string stays truthful about the real path.
"""
from __future__ import annotations

import asyncio
from datetime import datetime, timezone

import httpx

from .coingecko_client import FetchResult, RateLimiter
from .http_util import make_async_client

BASE_URL = "https://api.geckoterminal.com/api/v2"
MULTI_BATCH = 30


class GeckoTerminalClient:
    def __init__(self, per_minute: int = 25, timeout: float = 20.0):
        self._client = make_async_client(
            base_url=BASE_URL,
            headers={"accept": "application/json"},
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
            except httpx.HTTPError as exc:
                last_exc = exc
                if isinstance(exc, httpx.HTTPStatusError) and exc.response.status_code < 500:
                    raise
                await asyncio.sleep(2 ** attempt)
        raise RuntimeError(f"GeckoTerminal request failed after retries: {path}") from last_exc

    async def new_pools(self, network: str = "solana", page: int = 1) -> FetchResult:
        return await self._get(
            f"/networks/{network}/new_pools",
            {"include": "base_token,quote_token,dex", "page": page},
        )

    async def trending_pools(self, network: str = "solana") -> FetchResult:
        return await self._get(
            f"/networks/{network}/trending_pools",
            {"include": "base_token,quote_token,dex"},
        )

    async def megafilter(self, network: str = "solana") -> FetchResult:
        """No megafilter on the free API: page 2 of new_pools covers
        young pools that already scrolled off the first page."""
        return await self.new_pools(network, page=2)

    async def pool_detail(self, network: str, address: str) -> FetchResult:
        return await self._get(
            f"/networks/{network}/pools/{address}",
            {"include": "base_token,quote_token,dex"},
        )

    async def pools_multi(self, network: str, addresses: list[str]) -> FetchResult:
        """Batch pool fetch, up to MULTI_BATCH addresses per call.
        This is what keeps the monitor inside the free rate limit:
        ~52 tracked pools cost 2 calls per cycle instead of 52."""
        if len(addresses) > MULTI_BATCH:
            raise ValueError(f"pools_multi takes at most {MULTI_BATCH} addresses")
        return await self._get(
            f"/networks/{network}/pools/multi/{','.join(addresses)}",
            {"include": "base_token,quote_token,dex"},
        )

    async def token_pools(self, network: str, token_address: str) -> FetchResult:
        return await self._get(
            f"/networks/{network}/tokens/{token_address}/pools",
            {"include": "base_token,quote_token,dex"},
        )
