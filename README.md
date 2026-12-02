# TailProof — Solana Long-Tail Pool & Risk Sentinel

TailProof is an autonomous AI agent that discovers new long-tail liquidity
pools on Solana with the CoinGecko API, verifies each token's on-chain
safety directly on Solana, tests real swap feasibility through Jupiter,
scores every candidate with a deterministic engine, and acts: structured
Telegram alerts, a live audit dashboard, and a verifiable decision receipt
written to Solana Devnet. **Every number in every alert traces back to a
named CoinGecko field with a timestamp** — no hallucinated figures.

Built for the Long Tail hackathon (CoinGecko API × Superteam), AI Agents track.

## How it works

Research → Monitor → Decide → Act

1. **Research** — polls CoinGecko onchain `new_pools` and `trending_pools`
   for Solana every 2 minutes; filters by liquidity and pool age; stores the
   raw JSON snapshot before any scoring.
2. **Monitor** — re-checks watchlisted pools every minute (pool detail +
   1-minute OHLCV) and tracks liquidity deltas and buy/sell flow.
3. **Decide** — deterministic 0–100 score: liquidity & depth (25),
   buy/sell flow & organic volume (25), Solana on-chain safety — mint/freeze
   authority and top-10 holder concentration (30), Jupiter tradability
   including a reversed token→SOL sellability quote (20).
   `ALERT_OPPORTUNITY` requires score ≥ 75 **and** both authorities revoked;
   a >30% liquidity drop in 15 minutes or a missing sell route raises
   `ALERT_RISK`.
4. **Act** — sends a structured Telegram alert with per-number sources,
   publishes the decision to the live dashboard, and writes
   `pool | score | decision | sha256(snapshot)` to the Solana Devnet Memo
   program so anyone can verify the agent acted, and on exactly which data.

## Role of the CoinGecko API

CoinGecko is the agent's only market-data source (Analyst plan):
`/onchain/networks/solana/new_pools`, `/trending_pools`, `/pools/{address}`,
`/tokens/{address}`, `/pools/{address}/ohlcv/minute`, and `/simple/price`.
Screens that show this data carry the "Data by Coingecko API" attribution.

## Role of Solana

- **Mainnet read-only RPC** — SPL mint/freeze authority state and top-10
  holder concentration for every candidate.
- **Jupiter Quote API** — real swap feasibility (price impact) in both
  directions; the reversed quote is the honeypot/sellability test.
- **Devnet Memo program** — permanent, clickable proof of each high-priority
  decision.

## Run it

```bash
cp .env.example .env   # fill in COINGECKO_API_KEY, TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID
pip install -r requirements.txt
python -m src.agent_loop
python -m src.dashboard   # live audit view on http://localhost:8000
```

Tests (scoring edge cases + pre-push secret scan):

```bash
pytest tests/
```

The Devnet memo wallet needs a small amount of Devnet SOL. The public RPC
faucet is closed and the web faucet blocks automated agents, so fund the
wallet once by any means (for example https://faucet.solana.com in a
normal browser); afterwards `tools/devnet_pow.py` can refill it through
the public proof-of-work faucet program. Memo receipts are optional: if
the wallet is empty, alerts still go out and the receipt is skipped.

## Layout

- `src/coingecko_client.py` — Analyst API client, rate limiter, raw snapshots
- `src/solana_verifier.py` — RPC safety checks, Jupiter quotes, Devnet memo
- `src/scoring.py` — deterministic scoring engine and decision rules
- `src/agent_loop.py` — Research → Monitor → Decide → Act orchestrator
- `src/notifier.py` — Telegram alert formatting and delivery
- `src/dashboard.py` — FastAPI live audit dashboard
- `src/storage.py` — SQLite snapshots, watchlist, decisions
