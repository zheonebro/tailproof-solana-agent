# TailProof architecture

## Flow

```
CoinGecko Analyst API (REST)
  new_pools / trending_pools ──► research cycle (2 min)
  pools/{address} ─────────────► monitor cycle (1 min, watchlist ≤ 20)
        │ raw JSON snapshot stored first (SQLite)
        ▼
  parse_pool ──► PoolMetrics (reserve_in_usd, volume_usd.h1,
                 transactions m15/h1, pool_created_at)
        │
        ├──► Solana mainnet RPC (read-only)
        │      getAccountInfo (jsonParsed) → mint/freeze authority
        │      getTokenSupply + getTokenLargestAccounts → top-10 %
        ├──► Jupiter Quote API (lite-api, read-only)
        │      SOL→token (1 SOL) → buy price impact
        │      token→SOL (reversed) → sellability / honeypot test
        ▼
  scoring.evaluate ──► 0–100 deterministic score + decision
        │              liquidity 25 · flow 25 · safety 30 · tradability 20
        │              ALERT_OPPORTUNITY ≥75 + authorities revoked
        │              ALERT_RISK: >30% reserve drop in 15m, or no sell route
        ▼
  Act ──► Telegram alert (per-number CoinGecko sources, 30-min cooldown)
      ──► Solana Devnet Memo receipt: pool|score|decision|sha256(snapshot)
      ──► FastAPI dashboard (decisions + watchlist, attribution badge)
```

## Endpoint mapping

| Purpose | Endpoint |
|---|---|
| Discover new pools | `GET /onchain/networks/solana/new_pools` |
| Momentum candidates | `GET /onchain/networks/solana/trending_pools` |
| Watchlist refresh | `GET /onchain/networks/solana/pools/{address}` |
| Token context | `GET /onchain/networks/solana/tokens/{address}` |
| Drain confirmation | `GET /onchain/networks/solana/pools/{address}/ohlcv/minute` |
| SOL/USD reference | `GET /simple/price?ids=solana&vs_currencies=usd` |

Base URL (paid plans): `https://pro-api.coingecko.com/api/v3`, header
`x-cg-pro-api-key`. Analyst plan: 500k calls, 500 RPM, access until
31 Dec 2026. The client self-limits to 400 calls/min and the watchlist cap
keeps worst-case usage near 300k calls for the whole window.

## Safety rules in code

- Unknown safety checks are never treated as safe; `ALERT_OPPORTUNITY`
  requires mint **and** freeze authority explicitly revoked.
- A missing Jupiter sell route at a decent score is `ALERT_RISK`
  (honeypot), not an opportunity.
- Wash-trading guard: hourly volume above 3×/6× the reserve cuts the flow
  score by half/quarter.
- API keys live only in `.env`; `tests/test_no_secrets.py` must pass before
  every push.
