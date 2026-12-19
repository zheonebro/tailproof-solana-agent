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

1. **Research** — polls CoinGecko onchain `new_pools`, `trending_pools`,
   and the `megafilter` endpoint for Solana every 2 minutes; filters by
   liquidity and pool age; stores the raw JSON snapshot before any scoring.
   Young pools below the liquidity gate enter a nursery and are promoted
   once their reserve crosses it.
2. **Monitor** — re-checks tracked pools (watchlist, nursery, and pools
   already alerted as opportunities) with pool-detail calls and stored
   reserve samples, so liquidity deltas and buy/sell flow are measured
   from real history. Cycles run download-manager style: pool
   evaluations are parallel segments (8 at a time) ordered by urgency
   — opportunity pools and fast-falling reserves first — safety and
   tradability checks overlap, and the sampling cadence is anchored
   at 60 seconds instead of 60 seconds plus cycle time. Measured
   before the change: a median 32.4-second sequential cycle for 30
   decisions, against a median 34.7-minute time-to-drain after an
   opportunity alert. Measured after (4 Dec 2026, first 5 cycles):
   median cycle span 7.2 seconds for 25–37 decisions, sampling
   interval about 56 seconds instead of about 96. Detection is a race, so the segments overlap
   the per-pool network latency; SQLite state makes every cycle
   resumable after a restart, like a resumed download.
3. **Decide** — deterministic 0–100 score: liquidity & depth (25),
   buy/sell flow & organic volume (25, scaled by transaction-count
   confidence), Solana on-chain safety — mint/freeze authority and top-10
   holder concentration (30), Jupiter tradability including a reversed
   token→SOL sellability quote (20).
   `ALERT_OPPORTUNITY` requires score ≥ 75 **and** both authorities
   revoked, pool age ≥ 30 minutes, ≥ 10 hourly transactions, buy and sell
   price impact each known and ≤ 5%, top-10 holder share between 15%
   and 50%, and a flow component below 20/25. The last two gates target
   the launch-frenzy signature measured at the 4 Dec gate: pools whose
   flow component reached 20+ (one-sided buy frenzy) survived only 20%
   of the time, and pools with top-10 share under 15% (launch
   distribution phase) only 25%. The age gate was raised from 10 to 30
   minutes on 3 Dec 2026 after measurement showed pools alerted at
   10–12 minutes drained 4 of 9 times, while pools alerted after
   80 minutes survived 6 of 6; raising it further to 60 was tested at
   the 4 Dec gate and rejected, because an eventual-alert simulation
   showed waiting does not preserve that precision (launch pools keep
   draining in hours 2–4).
   A >30% reserve drop against a baseline sampled 10–20 minutes earlier
   raises `ALERT_RISK`, unless the same token's liquidity moved to a
   successor pool (bonding-curve migration), which is tracked instead of
   alerted. A definitively missing sell route raises `ALERT_RISK` as a
   honeypot signal, except on bonding-curve DEXes where it is expected
   before graduation unless holders are also concentrated.
4. **Act** — sends a structured Telegram alert with per-number sources,
   publishes the decision to the live dashboard, and writes
   `pool | score | decision | sha256(snapshot)` to the Solana Devnet Memo
   program so anyone can verify the agent acted, and on exactly which data.

## Screenshots

Live dashboard captured from the running agent on 6 Dec 2026. Market data
shown in these screenshots is attributed as **Data by Coingecko API**.

![TailProof dashboard overview with live statistics and evaluation summary](docs/screenshots/dashboard-overview.png)

*Overview: live decision, alert, Devnet memo, and tracked-pool counters,
plus the public evaluation summary.*

![TailProof recent decisions with color-coded outcomes and Solscan proof links](docs/screenshots/dashboard-decisions.png)

*Recent decisions: color-coded opportunity, risk, watchlist, and ignore
outcomes with flags and clickable Devnet proof links.*

![TailProof watchlist with nursery, watch, and opportunity pools](docs/screenshots/dashboard-watchlist.png)

*Watchlist: nursery, watch, and opportunity pools with last reserve and
last-checked time.*

## Role of the CoinGecko API

CoinGecko is the agent's only market-data source (Analyst plan):
`/onchain/networks/solana/new_pools`, `/trending_pools`, `/pools/megafilter`,
`/pools/{address}`, and `/tokens/{address}/pools` (the token-pools call
distinguishes a bonding-curve migration from a liquidity drain). The
client also wraps `/tokens/{address}`, `/pools/{address}/ohlcv/minute`,
and `/simple/price`. Screens that show this data carry the
"Data by Coingecko API" attribution.

Fallback (added 19 Dec 2026, after the Analyst monthly credit cap was
exhausted): `DATA_SOURCE=geckoterminal` switches discovery and
monitoring to the free GeckoTerminal public API, which serves the same
JSON:API pool objects. The monitor batches through `pools/multi`
(30 addresses per call) to stay inside the free rate limit, and
megafilter is substituted by `new_pools` page 2. Scoring, safety
checks, alerts, and receipts are unchanged; every snapshot records the
real endpoint it came from.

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

## MCP server (for other agents)

TailProof exposes its live evidence over the Model Context Protocol
(stdio JSON-RPC), so Claude Desktop, Cursor, Codex or a custom
orchestrator can query the agent directly:

```bash
python -m src.mcp_server
```

Tools: `tailproof_stats` (live counters + evaluation-gate summary),
`tailproof_recent_decisions`, `tailproof_watchlist`,
`tailproof_pool_check` (score one pool with the live gates,
read-only — no alert sent, no receipt written), and
`tailproof_verify_receipt` (resolve a Devnet memo signature to the
decision it proves). Example client config:

```json
{
  "mcpServers": {
    "tailproof": {
      "command": "python",
      "args": ["-m", "src.mcp_server"],
      "cwd": "/path/to/tailproof-solana-agent"
    }
  }
}
```

The Devnet memo wallet needs a small amount of Devnet SOL. The public RPC
faucet is closed and the web faucet blocks automated agents, so fund the
wallet once by any means (for example https://faucet.solana.com in a
normal browser); afterwards `tools/devnet_pow.py` can refill it through
the public proof-of-work faucet program. Memo receipts are optional: if
the wallet is empty, alerts still go out and the receipt is skipped.

## Evaluation

The agent is evaluated against pre-registered gates instead of
hand-picked examples. `tools/evaluate_gate.py` labels every unique
`ALERT_OPPORTUNITY` pool by what its reserve did after the first alert
(survived, drained, migrated, declined, or censored for lack of
follow-up data), audits every drain alert for baseline freshness and
bonding-curve migration, and checks five criteria: censored share
under 30%, at least 10 labelled pools, precision at least 50%, zero
stale-baseline drain alerts, and migration-false drains under 50%.

- Preliminary gate, 3 Dec 2026: **FAIL (2/5)** — precision 66.7% on
  only 6 labelled pools, 82.9% of opportunity pools censored because
  alerted pools were not tracked afterwards, and 5 drain alerts fired
  from stale baselines after an agent outage. Full report and the
  fixes applied the same day: [docs/evaluation-2026-12-03.md](docs/evaluation-2026-12-03.md).
- Interim post-fix check, 3 Dec 2026 evening: **PASS (5/5)** on
  1 hour 45 minutes of post-fix data plus restart samples — precision
  57.9% on 19 labelled pools, censored share 5.0%, zero stale-baseline
  drain alerts, 13 confirmed drains and 1 unconfirmed bonding-curve
  drain. The four drained opportunity pools were all alerted at age
  10–12 minutes, which is why the age gate rose to 30 minutes.
- Evaluation gate, 4 Dec 2026 (executed 5 Dec after the scheduled run
  was throttled by the runtime): **FAIL (1/5)** — censored share 7.1%,
  130 labelled pools, zero stale-baseline drains, migration-false
  drains 1.0% (263 confirmed drains, 27 unconfirmed bonding-curve,
  3 migration-false), but precision **40.0%** (52 survived, 74 drained,
  4 declined). Cohort split: age-gate 10m era 57.9% (11/19), age-gate
  30m era 36.9% (41/111). The drained pools carried the launch-frenzy
  signature: median flow component 23.4/25 vs 13.0 for survivors,
  median score 87 vs 79. Fixes deployed the same day: a frenzy gate
  (flow component ≥ 20 blocks the alert) and a launch-distribution
  gate (top-10 share < 15% blocks the alert). Backtest on the 30m
  cohort: first-alert precision 71.4% (15/21); eventual-alert
  simulation (held pools re-evaluated each cycle, outcomes labelled
  from the delayed alert) 58.6% (17/29, 32 pools kept), vs 36.9% for
  the previous gates. Full report:
  [docs/evaluation-2026-12-04.md](docs/evaluation-2026-12-04.md).
- Evaluation gate, 7 Dec 2026: **FAIL (3/5)** — precision 63.1% on
  65 labelled pools (41 survived), censored share 69.5% (148 of 213),
  migration-false drains 1.0%, but 386 stale-baseline drains. Both
  failures were retention artifacts: the 48-hour prune had deleted
  the samples the audit needs, and every stale drain was a first
  drain before the prune cutoff. Frenzy era alone: 60.7% precision
  (34/56), above the 58.6% backtest. Fixes deployed the same day:
  samples for pools that ever alerted are kept 14 days, monitor
  cadence 60s → 90s (call budget to 15 Dec projected at ~436k of
  500k). Full report:
  [docs/evaluation-2026-12-07.md](docs/evaluation-2026-12-07.md).
- Evaluation gate, 11 Dec 2026 (frenzy era,
  `--since 2026-12-04T18:50:30+00:00`): **PASS (5/5)** — censored
  share 15.5%, 164 labelled pools, precision **57.3%** (94 survived,
  69 drained, 1 declined, 30 censored), migration-false drains 0.1%,
  zero stale-baseline drains. The first run of this gate read FAIL
  (4/5) on 94 stale drains, but root-cause analysis showed the defect
  was in the audit, not the agent: the audit recomputed baselines
  from `decided_at` while the agent decides from the snapshot
  `fetched_at`, and verification takes seconds — the one live case
  (9 Dec) had its baseline sample 22s outside the shifted window
  and the next sample 2s outside it. Fix in `tools/evaluate_gate.py`:
  the audit now uses the snapshot `fetched_at` as t0, and drains
  whose baseline window predates retained samples (48h prune before
  the 14-day retention fix) are reported as UNVERIFIABLE (93, all
  4–5 Dec), not counted as stale. Re-run: 1,370 confirmed drains,
  114 unconfirmed bonding-curve, 1 migration-false, 0 stale.
  The retention fix is confirmed working: censored share fell from
  69.5% to 15.5%. Full report:
  [docs/evaluation-2026-12-11.md](docs/evaluation-2026-12-11.md).

## What was built since 1 Dec 2026

Everything in this repository: the CoinGecko client with rate limiting
and raw-snapshot storage, the Solana verifier (RPC safety checks,
Jupiter buy/sell probes, Devnet memo receipts), the deterministic
scoring engine, the Research → Monitor → Decide → Act agent loop with
nursery promotion and migration-aware drain detection, the Telegram
notifier, the FastAPI audit dashboard, the evaluation-gate tooling,
and 60 tests including a pre-push secret scan. The agent runs 24/7
under systemd and has been collecting live decisions since 2 Dec 2026.

## Layout

- `src/coingecko_client.py` — Analyst API client, rate limiter, raw snapshots
- `src/solana_verifier.py` — RPC safety checks, Jupiter quotes, Devnet memo
- `src/scoring.py` — deterministic scoring engine and decision rules
- `src/agent_loop.py` — Research → Monitor → Decide → Act orchestrator
- `src/notifier.py` — Telegram alert formatting and delivery
- `src/dashboard.py` — FastAPI live audit dashboard
- `src/storage.py` — SQLite snapshots, watchlist, decisions
- `tools/evaluate_gate.py` — read-only evaluation-gate analysis (precision,
  drain audit, call budget) against pre-registered criteria
- `docs/screenshots/` — live dashboard screenshots captured from real data
- `docs/video-demo-framework.md` — timed shot list, voiceover, assets, and
  production checklist for the ≤3-minute hackathon demo
