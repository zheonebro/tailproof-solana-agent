# TailProof preliminary evaluation gate, 3 Dec 2026

- Generated: 2026-12-03T04:08:28.031665+00:00 (UTC) by `tools/evaluate_gate.py` (read-only, local data only)
- Database: `tailproof.db`; decisions evaluated: 408 of 408 stored
- Snapshot span: 2026-12-02T13:58:01.762901+00:00 to 2026-12-03T04:08:26.889090+00:00 (1113 snapshots)
- Active segments (gap > 30m splits): 2; active hours: 1.6
  - 2026-12-02T13:58:01.762901+00:00 .. 2026-12-02T15:29:02.221124+00:00
  - 2026-12-03T04:01:03.251639+00:00 .. 2026-12-03T04:08:26.889090+00:00

## Decision distribution

| Decision | Decisions | Unique pools | Alerts sent | With memo receipt |
|---|---:|---:|---:|---:|
| ALERT_OPPORTUNITY | 110 | 35 | 42 | 42 |
| ALERT_RISK | 34 | 11 | 12 | 12 |
| WATCHLIST | 232 | 38 | 0 | 0 |
| IGNORE | 32 | 32 | 0 | 0 |

## ALERT_OPPORTUNITY outcomes (first alert per pool)

Labels from reserve samples after the first alert: SURVIVED60/30 = reserve at the 60/30-minute horizon at least 50% of alert reserve; DRAINED = reserve fell under 10% of alert reserve within 3 hours with no successor pool; MIGRATED = reserve collapsed but a same-token successor pool held at least $500; DECLINED = last sample inside 3 hours between 10% and 50%; CENSORED = no sample at least 30 minutes after the alert.

| First alert (UTC) | Pool | DEX | Score | Age m | Tx | Top10 % | Buy/Sell impact % | Reserve $ | Label |
|---|---|---|---:|---:|---:|---:|---|---:|---|
| 2026-12-02T13:58 | 3xwCGDWi Warren / BRK.Bx | raydium | 84 | 880.5 | 2001 | 24.9 | 0.26/1.92 | 87408.0 | SURVIVED60 |
| 2026-12-02T13:58 | EvsNVnUz CatBoy / SOL | pumpswap | 82 | 820.5 | 14948 | 11.6 | 0.71/1.04 | 112869.0 | SURVIVED60 |
| 2026-12-02T14:06 | 5PqF1GrX 12/05 / SOL | meteora-damm-v2 | 85 | 0.8 | 65 | 2.8 | 0.45/0.64 | 34166.0 | CENSORED |
| 2026-12-02T14:06 | 4WZSNDmm Buffett / SOL | pumpswap | 90 | 0.9 | 76 | 6.3 | 0.82/0.7 | 30279.0 | CENSORED |
| 2026-12-02T14:06 | uGJxymSR Jellykit / SOL | pumpswap | 76 | 380.3 | 6482 | 20.0 | 0.09/2.64 | 72653.0 | SURVIVED60 |
| 2026-12-02T14:08 | C1U4STpd DOJO / SOL | meteora-damm-v2 | 91 | 0.4 | 2 | 1.4 | 0.68/0.17 | 33965.0 | CENSORED |
| 2026-12-02T14:11 | CpnHDTWU Warren / SOL | pumpswap | 77 | 0.9 | 31 | 10.6 | 1.24/2.47 | 8677.0 | CENSORED |
| 2026-12-02T14:13 | FaG6Z12N Moon / SOL | meteora-damm-v2 | 86 | 0.7 | 70 | 1.6 | 0.0/1.08 | 34563.0 | CENSORED |
| 2026-12-02T14:13 | EdvmruD7 Jellykit / SOL | meteora-dbc | 80 | 1.0 | 3 | 4.3 | 87.97/0.0 | 28225.0 | CENSORED |
| 2026-12-02T14:13 | ArkTPJg2 Moon / SOL | meteora-damm-v2 | 78 | 1.1 | 79 | 3.0 | 0.0/None | 14555.0 | CENSORED |
| 2026-12-02T14:14 | BYgxteZZ BLUEBERRY / SOL | meteora-dbc | 75 | 2.1 | 83 | 9.6 | 2.77/2.91 | 28297.0 | DRAINED |
| 2026-12-02T14:21 | 6UjSiHoo ELF / SOL | pumpswap | 76 | 3.5 | 64 | 16.9 | 22.98/0.0 | 16869.0 | CENSORED |
| 2026-12-02T14:40 | 4ARa5FsG CHARITY / SOL | meteora-damm-v2 | 91 | 0.7 | 1 | 2.6 | 0.0/2.86 | 34462.0 | CENSORED |
| 2026-12-02T14:50 | HX13o7M3 JUDE / SOL | pumpswap | 81 | 0.5 | 5 | 14.0 | 1.99/1.38 | 14859.0 | CENSORED |
| 2026-12-02T14:51 | 4jsxfyAB YIELD / SOL | meteora-dbc | 90 | 1.1 | 8 | 0.5 | 0.84/0.27 | 29035.0 | CENSORED |
| 2026-12-02T14:53 | 9U849oMQ WEB / SOL | pumpswap | 88 | 1.9 | 89 | 4.5 | 1.51/0.0 | 32602.0 | CENSORED |
| 2026-12-02T14:53 | FWXwTg8v BOZO / SOL | meteora-dbc | 86 | 2.3 | 6 | 0.5 | 1.68/0.97 | 28233.0 | CENSORED |
| 2026-12-02T15:02 | E5RX8yjW 巴菲特纪念币 / SOL | meteora-damm-v2 | 79 | 1.5 | 309 | 3.9 | 0.0/None | 23544.0 | CENSORED |
| 2026-12-02T15:02 | 3dxrhvwB cashdog / SOL | meteora-damm-v2 | 84 | 2.0 | 439 | 4.1 | 0.76/1.1 | 15177.0 | CENSORED |
| 2026-12-02T15:03 | 4ygTMauq Jellykit / SOL | meteora-dbc | 81 | 5.3 | 9 | 4.3 | 85.74/0.86 | 29418.0 | MIGRATED |
| 2026-12-02T15:07 | HbF4gZka BUFFETT / BRK.Bx | pumpswap | 75 | 961.1 | 243 | 19.7 | 0.9/2.86 | 18557.0 | SURVIVED60 |
| 2026-12-02T15:13 | GHKut9QQ Gold / SOL | pumpswap | 79 | 1.0 | 22 | 4.6 | 1.53/1.4 | 11673.0 | CENSORED |
| 2026-12-02T15:15 | HgPUJDjQ PEAR / SOL | pumpswap | 78 | 1.9 | 13 | 12.8 | 0.0/None | 14332.0 | CENSORED |
| 2026-12-02T15:16 | HWDjBUuQ WRAPPED / SOL | pumpswap | 83 | 2.3 | 25 | 10.2 | 0.77/1.82 | 13251.0 | CENSORED |
| 2026-12-02T15:16 | Ac4Esnh5 AIDOG / SOL | meteora-damm-v2 | 82 | 2.4 | 38 | 4.1 | 0.57/1.65 | 25328.0 | CENSORED |
| 2026-12-02T15:18 | Eeh8oxn8 CLAUDE / SOL | meteora-damm-v2 | 87 | 0.7 | 3 | 5.5 | 1.16/0.0 | 29913.0 | CENSORED |
| 2026-12-02T15:24 | KxYHUcLD CATE / SOL | pumpswap | 79 | 1.5 | 23 | 7.4 | 1.56/1.29 | 11714.0 | CENSORED |
| 2026-12-02T15:25 | HewB5V7Y STONK / SOL | pumpswap | 97 | 2.0 | 3 | 9.1 | 0.0/0.68 | 72838.0 | CENSORED |
| 2026-12-03T04:01 | 3YHw2EdW MARS / SOL | pumpswap | 83 | 1.2 | 117 | 6.6 | 0.0/0.07 | 12434.0 | CENSORED |
| 2026-12-03T04:01 | DTa2dU78 S-CLAUDIA / SOL | pumpswap | 97 | 151.5 | 19121 | 23.2 | 0.88/1.12 | 88834.0 | CENSORED |
| 2026-12-03T04:01 | FaPTECtY ishoespeed / SOL | pumpswap | 77 | 674.7 | 538 | 31.4 | 0.79/2.56 | 24462.0 | CENSORED |
| 2026-12-03T04:03 | ESEfBBDz Coin / SOL | pumpswap | 79 | 0.2 | 1 | 1.3 | 1.31/1.69 | 11589.0 | CENSORED |
| 2026-12-03T04:03 | AqbWeA1x TERMINUS / SOL | meteora-dbc | 83 | 1.1 | 7 | 7.4 | 0.0/None | 25900.0 | CENSORED |
| 2026-12-03T04:07 | EpBPAHQ4 MARS / SOL | meteora-dbc | 76 | 0.6 | 7 | 0.5 | 7.53/None | 33806.0 | CENSORED |
| 2026-12-03T04:07 | 5YAo7Fth KG / SOL | pumpswap | 99 | 0.9 | 79 | 6.6 | 0.0/1.57 | 107106.0 | CENSORED |

- Label counts: {'SURVIVED60': 4, 'CENSORED': 29, 'DRAINED': 1, 'MIGRATED': 1}
- Labelled pools: 6; precision (survived or migrated-alive / labelled): 66.7%
- Censored share: 82.9% of 35 opportunity pools

### Score calibration (first-alert score vs label)

| Score bucket | Pools | Survived | Migrated | Drained | Declined | Censored |
|---|---:|---:|---:|---:|---:|---:|
| 75-79 | 13 | 2 | 0 | 1 | 0 | 10 |
| 80-84 | 11 | 2 | 1 | 0 | 0 | 8 |
| 85-89 | 5 | 0 | 0 | 0 | 0 | 5 |
| 90-100 | 6 | 0 | 0 | 0 | 0 | 6 |

## ALERT_RISK drain audit

Baseline age recomputed from stored samples: the sample the pre-fix logic would have used (latest at or before alert-15m). Fresh = 10-20 minutes old. A successor pool for the same token reclassifies a bonding-curve reserve collapse as migration.

| First drain (UTC) | Pool | DEX | Baseline age m | Drop % | Successor | Classification |
|---|---|---|---:|---:|---|---|
| 2026-12-02T14:37 | BYgxteZZ | meteora-dbc | 17.0 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-02T14:54 | 9qMoQWL7 | meteora-dbc | 20.1 | 100.0 | yes | STALE_BASELINE |
| 2026-12-02T15:14 | 4ygTMauq | meteora-dbc | 15.7 | 100.0 | yes | MIGRATION_FALSE |
| 2026-12-02T15:21 | GY3WrTAr | meteora-dbc | 15.5 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-03T04:02 | CG9CSJZk | meteora-damm-v2 | 753.3 | 100.0 | no | STALE_BASELINE |
| 2026-12-03T04:02 | 8jeaFKJq | pumpswap | 753.3 | 100.0 | no | STALE_BASELINE |
| 2026-12-03T04:02 | 7fqBz3Bz | pumpswap | 758.4 | 100.0 | no | STALE_BASELINE |
| 2026-12-03T04:02 | XwXRWrZB | raydium | 758.5 | 36.7 | no | STALE_BASELINE |

- Drain classifications: {'UNCONFIRMED_BONDING': 2, 'STALE_BASELINE': 5, 'MIGRATION_FALSE': 1}

## NO_SELL_ROUTE risk audit

| Alert (UTC) | Pool | DEX | Score | Top10 % |
|---|---|---|---:|---:|
| 2026-12-02T14:12 | 9qMoQWL7 | meteora-dbc | 54 | 0.6 |
| 2026-12-02T14:58 | F5L99Fo2 | pump-fun | 52 | 49.7 |
| 2026-12-02T15:13 | 6SiDFeGC | pump-fun | 56 | 47.4 |
| 2026-12-03T04:03 | 9NybQPG7 | pump-fun | 61 | 49.1 |

## CoinGecko call budget

- Snapshots stored (one per CoinGecko fetch): 1113
- Active hours: 1.6; fetch rate: 678.6/hour
- Projected fetches by 15 Dec 18:00 WIB at current rate: 201,218 of 500,000 Analyst calls

## Watchlist health (current)

- Tracked by kind: {'nursery': 30, 'watch': 14}
- Tracked pools whose latest reserve is under $500: 3

## Gate criteria

| Criterion | Result | Measured |
|---|---|---|
| Censored opportunity share under 30% | FAIL | 82.9% |
| At least 10 labelled opportunity pools | FAIL | 6 |
| Opportunity precision at least 50% | PASS | 66.7% |
| Zero stale-baseline drain alerts | FAIL | 5 |
| Migration-false drains under 50% of drain pools | PASS | 12.5% |

**Gate verdict: FAIL** (2/5 criteria). A FAIL names the specific defect to fix before the next gate; it is not a verdict on the hackathon entry itself.

## Addendum (manual, 3 Dec 2026): live successor check and fixes applied

The script above uses local data only. A live CoinGecko token-pools
check on 3 Dec 2026 for the two UNCONFIRMED_BONDING drain pools found
a meteora-damm-v2 successor pool for both tokens (BLUEBERRY successor
created 2 Dec 14:13 UTC; charity successor created 2 Dec 15:17 UTC),
each holding about $1 of reserve by 3 Dec. Both tokens therefore
migrated off their bonding-curve pools and then died in the successor
pool; the original "reserve dropped 100% in 15m" alerts described the
bonding-curve pool correctly but misread a migration lifecycle event
as a drain. The local DRAINED label for BLUEBERRY in the table above
stands as the local-data label; the live check reclassifies the event
as migration followed by token death.

Fixes applied the same day, each tied to a measured defect above:

1. Opportunity pools now enter tracked monitoring (kind `opp`), and
   young pools scoring as WATCHLIST are tracked from birth, so the
   censored share (82.9%) can fall: every alert gets follow-up samples.
2. Drain baselines must be sampled 10-20 minutes before the decision
   (`storage.reserve_baseline`); stale baselines retire dead pools
   quietly instead of firing drain alerts (5 stale alerts above).
3. Reserve collapses check for a same-token successor pool (local
   siblings, then the CoinGecko token-pools endpoint); a successor
   holding at least $500 reclassifies the event as POOL_MIGRATED and
   tracking moves to the successor.
4. Drained or unsellable pools leave tracking after their alert
   instead of repeating the same risk decision every cycle.
5. ALERT_OPPORTUNITY now requires pool age at least 10 minutes, at
   least 10 hourly transactions, buy and sell price impact each known
   and at most 5%, and top-10 holder share at most 50%. Survived pools
   above were 380+ minutes old with 240+ transactions and impact
   under 3%; drained or censored alerts included 1-5 minute pools,
   1-9 transaction pools, and buy impact up to 88%. Flow scoring also
   scales by transaction-count confidence under 30 transactions.
6. A missing Jupiter sell route on bonding-curve DEXes is a honeypot
   risk only when holders are also concentrated (top-10 above 40%);
   all four NO_SELL_ROUTE risk alerts above were bonding-curve pools.
   Transient Jupiter failures (429/5xx/network) now report unknown
   instead of a definitive no-route.
7. Tracked pools older than 24 hours leave monitoring, and nursery
   pools are reserve-checked every third cycle to protect the
   CoinGecko call budget (projected 201k of 500k calls above).

The 4 Dec gate re-runs `tools/evaluate_gate.py --since <fix deploy
time>` so the criteria judge post-fix decisions, with this report as
the pre-fix baseline. The 7 Dec gate repeats the same criteria on a
larger labelled sample.
