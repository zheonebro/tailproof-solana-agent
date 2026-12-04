# TailProof evaluation gate, 4 Dec 2026 (executed 5 Dec: scheduled run was throttled)

- Generated: 2026-12-04T18:46:15.661850+00:00 (UTC) by `tools/evaluate_gate.py` (read-only, local data only)
- Database: `tailproof.db`; decisions evaluated: 26603 of 27029 stored; era filter: decisions at/after 2026-12-03T04:09:00+00:00
- Snapshot span: 2026-12-03T04:01:03.251639+00:00 to 2026-12-04T18:45:50.820505+00:00 (32952 snapshots)
- Active segments (gap > 30m splits): 2; active hours: 29.7
  - 2026-12-03T04:01:03.251639+00:00 .. 2026-12-03T05:54:34.404952+00:00
  - 2026-12-03T14:54:26.715194+00:00 .. 2026-12-04T18:45:50.820505+00:00

## Decision distribution

| Decision | Decisions | Unique pools | Alerts sent | With memo receipt |
|---|---:|---:|---:|---:|
| ALERT_OPPORTUNITY | 7710 | 140 | 521 | 520 |
| ALERT_RISK | 390 | 388 | 388 | 388 |
| WATCHLIST | 17680 | 1106 | 0 | 0 |
| IGNORE | 823 | 818 | 0 | 0 |

## ALERT_OPPORTUNITY outcomes (first alert per pool)

Labels from reserve samples after the first alert: SURVIVED60/30 = reserve at the 60/30-minute horizon at least 50% of alert reserve; DRAINED = reserve fell under 10% of alert reserve within 3 hours with no successor pool; MIGRATED = reserve collapsed but a same-token successor pool held at least $500; DECLINED = last sample inside 3 hours between 10% and 50%; CENSORED = no sample at least 30 minutes after the alert.

| First alert (UTC) | Pool | DEX | Score | Age m | Tx | Top10 % | Buy/Sell impact % | Reserve $ | Label |
|---|---|---|---:|---:|---:|---:|---|---:|---|
| 2026-12-03T04:09 | uGJxymSR Jellykit / SOL | pumpswap | 84 | 1222.4 | 596 | 18.6 | 0.03/2.08 | 70853.0 | SURVIVED60 |
| 2026-12-03T04:09 | DTa2dU78 S-CLAUDIA / SOL | pumpswap | 97 | 159.2 | 19762 | 23.1 | 0.73/1.27 | 92427.0 | SURVIVED60 |
| 2026-12-03T04:09 | FaPTECtY ishoespeed / SOL | pumpswap | 76 | 682.3 | 457 | 31.5 | 0.51/2.85 | 24247.0 | SURVIVED60 |
| 2026-12-03T04:11 | 4a4WEZF5 TERMINUS / SPCXx | raydium | 76 | 433.9 | 3026 | 20.3 | 4.6/0.22 | 55640.0 | SURVIVED60 |
| 2026-12-03T04:18 | CCkDRrgd Buffett / SOL | pumpswap | 93 | 10.1 | 1347 | 3.7 | 0.3/0.98 | 41523.0 | DRAINED |
| 2026-12-03T04:32 | AqRuLkzV Christmas / SOL | pumpswap | 92 | 11.0 | 1449 | 4.8 | 0.21/1.17 | 35928.0 | DRAINED |
| 2026-12-03T04:43 | 2E2jnDZX Omni / STONK | raydium | 75 | 318.1 | 1268 | 32.8 | 0.79/2.88 | 24001.0 | SURVIVED60 |
| 2026-12-03T04:50 | BJf3BkCx Epstein / SOL | pumpswap | 82 | 10.1 | 763 | 13.2 | 1.01/1.41 | 15517.0 | SURVIVED60 |
| 2026-12-03T04:54 | DB8cQZac GROKIA / SOL | pumpswap | 75 | 11.8 | 224 | 8.3 | 0.94/1.22 | 17465.0 | DRAINED |
| 2026-12-03T04:56 | 4nZAxpZk Gold / SOL | pumpswap | 76 | 10.3 | 183 | 1.9 | 0.7/1.65 | 15732.0 | SURVIVED30 |
| 2026-12-03T04:56 | 4FkvS9Cc Warren / SOL | pumpswap | 80 | 10.4 | 2468 | 14.0 | 0.0/1.42 | 147522.0 | SURVIVED30 |
| 2026-12-03T05:12 | 9Xnq81YN ONE / SOL | pumpswap | 78 | 10.1 | 2503 | 24.0 | 0.0/1.69 | 119072.0 | DRAINED |
| 2026-12-03T05:16 | 43gS1ZQJ MARS / SOL | pumpswap | 76 | 88.7 | 16849 | 20.3 | 1.84/0.47 | 62293.0 | SURVIVED60 |
| 2026-12-03T05:16 | 5NebDRVV Christmas / SOL | pumpswap | 91 | 10.7 | 1334 | 5.5 | 0.54/0.83 | 35281.0 | SURVIVED30 |
| 2026-12-03T05:23 | 5NwcAUVe TABHOARD / USDC | raydium | 80 | 10.3 | 119 | 10.1 | 1.42/1.1 | 13101.0 | SURVIVED30 |
| 2026-12-03T05:23 | DDtrK6qT 巴菲特 / SOL | pumpswap | 90 | 10.6 | 1172 | 1.6 | 0.22/0.61 | 31199.0 | CENSORED |
| 2026-12-03T05:28 | 716UVP5Q PQC / SOL | pumpswap | 82 | 11.8 | 816 | 19.3 | 0.88/1.86 | 11952.0 | DECLINED |
| 2026-12-03T05:33 | Ab4buS89 BUFFVAULT / SOL | pumpswap | 76 | 88.7 | 8435 | 22.7 | 0.47/2.89 | 23311.0 | DECLINED |
| 2026-12-03T05:42 | 7eWsD38F UGOS / SOL | pumpswap | 90 | 11.7 | 1512 | 3.8 | 0.03/1.44 | 30881.0 | DECLINED |
| 2026-12-03T05:45 | 36ifJPY6 forma / SOL | meteora-dbc | 76 | 14.9 | 15 | 0.5 | 0.45/0.66 | 27665.0 | DECLINED |
| 2026-12-03T15:06 | ryQsNtFK PQC / SOL | pumpswap | 75 | 670.1 | 1950 | 28.8 | 0.29/2.62 | 34151.0 | SURVIVED60 |
| 2026-12-03T15:32 | 7NzYfPf9 LEAN / JupSOL | meteora-damm-v2 | 76 | 31.5 | 32 | 32.2 | 2.33/1.43 | 66697.0 | SURVIVED60 |
| 2026-12-03T16:00 | FynF2GxJ INUX / SOL | pumpswap | 81 | 30.2 | 6285 | 12.5 | 0.0/1.11 | 118976.0 | DRAINED |
| 2026-12-03T16:36 | EVaKtD79 Vague / SOL | pumpswap | 81 | 30.4 | 2128 | 6.9 | 0.0/None | 21642.0 | SURVIVED60 |
| 2026-12-03T17:35 | C37MMGQG ACR / SOL | pumpswap | 91 | 30.9 | 35 | 20.7 | 0.0/0.81 | 3658086.0 | SURVIVED60 |
| 2026-12-03T17:53 | 8KMrnLuo MARS / SOL | pumpswap | 76 | 62.2 | 781 | 9.8 | 0.69/0.92 | 25418.0 | DRAINED |
| 2026-12-03T17:55 | 9af7tFem JENSEN / SOL | pumpswap | 94 | 30.5 | 2220 | 12.9 | 0.53/0.6 | 48884.0 | DRAINED |
| 2026-12-03T18:00 | 2uXsNqPc QRL / SOL | pumpswap | 80 | 31.6 | 7292 | 16.0 | 0.0/1.67 | 120025.0 | SURVIVED60 |
| 2026-12-03T18:00 | 92XHSCk9 CATE / SOL | pumpswap | 88 | 32.0 | 2018 | 5.2 | 0.28/1.43 | 24692.0 | DRAINED |
| 2026-12-03T18:43 | CUNdrgXi PASCAL / SOL | pumpswap | 79 | 30.2 | 7507 | 14.2 | 0.38/0.38 | 169171.0 | SURVIVED60 |
| 2026-12-03T18:43 | 4cYRT1rm Xmas / SOL | pumpswap | 89 | 30.5 | 2214 | 12.5 | 1.77/0.0 | 40379.0 | SURVIVED60 |
| 2026-12-03T18:47 | 5KWYQ2yK PQCAT / SOL | pumpswap | 92 | 31.0 | 3082 | 6.6 | 0.62/0.64 | 39613.0 | DRAINED |
| 2026-12-03T19:08 | DuFNc17M SPLPerp / SOL | pumpswap | 84 | 31.4 | 2177 | 22.2 | 0.98/0.92 | 19878.0 | SURVIVED60 |
| 2026-12-03T19:25 | 33d8Y5em PQC Panic / SOL | pumpswap | 90 | 30.3 | 1938 | 8.6 | 1.49/0.0 | 41193.0 | DRAINED |
| 2026-12-03T19:28 | FH1mCWbt PQC / SOL | pumpswap | 75 | 31.2 | 421 | 7.4 | 0.62/1.25 | 20001.0 | DRAINED |
| 2026-12-03T19:28 | 8eALSrF8 $SUSDUCK / SOL | pumpswap | 77 | 31.5 | 2709 | 9.0 | 0.5/0.78 | 38089.0 | SURVIVED60 |
| 2026-12-03T19:37 | BJaZRzxS SuperELON / SOL | pumpswap | 79 | 31.8 | 6611 | 10.4 | 0.0/1.43 | 123114.0 | DRAINED |
| 2026-12-03T20:13 | 7yFMtAif Buffett / SOL | pumpswap | 77 | 164.6 | 1854 | 5.4 | 0.05/1.15 | 44620.0 | DRAINED |
| 2026-12-03T20:28 | E1dPdxof Datacat / SOL | pumpswap | 83 | 30.5 | 986 | 15.8 | 0.32/1.34 | 24527.0 | CENSORED |
| 2026-12-03T20:28 | BESLzAtN INO / SOL | pumpswap | 88 | 31.0 | 1363 | 15.6 | 0.79/0.92 | 25180.0 | DRAINED |
| 2026-12-03T20:42 | 2i9BuxSh BUFFVAULT / SOL | pumpswap | 76 | 66.4 | 9649 | 30.3 | 0.64/2.76 | 23335.0 | DRAINED |
| 2026-12-03T21:13 | 67bzHdQJ JENSEN / SOL | pumpswap | 87 | 30.6 | 2378 | 10.0 | 1.54/0.0 | 40841.0 | DRAINED |
| 2026-12-03T21:18 | 9TT1YCrc Xmas Cat / SOL | pumpswap | 88 | 30.9 | 3110 | 7.8 | 2.43/0.0 | 32665.0 | DRAINED |
| 2026-12-03T21:26 | 9D9Cp2kH WEB / SOL | pumpswap | 89 | 30.9 | 3017 | 0.8 | 0.27/1.28 | 27160.0 | DRAINED |
| 2026-12-03T21:52 | 4TKzNPco SQI / SOL | pumpswap | 79 | 255.4 | 1379 | 45.5 | 0.68/2.63 | 25421.0 | SURVIVED60 |
| 2026-12-03T22:07 | 6X7U732E 呱呱🐸 / SOL | pumpswap | 79 | 30.1 | 2249 | 8.2 | 0.0/1.62 | 38115.0 | DRAINED |
| 2026-12-03T22:09 | HcnmUwDt QEPE / SOL | pumpswap | 98 | 116.8 | 19099 | 22.3 | 0.72/1.01 | 110288.0 | SURVIVED60 |
| 2026-12-03T22:23 | 86YiUKtM MARS / SOL | pumpswap | 75 | 38.4 | 817 | 10.7 | 0.58/1.19 | 23345.0 | CENSORED |
| 2026-12-03T22:55 | 2311p3bG Vague / SOL | pumpswap | 84 | 30.2 | 2216 | 7.7 | 1.44/0.49 | 20545.0 | DRAINED |
| 2026-12-03T22:57 | 4FzPvKnU ACR / SOL | pumpswap | 84 | 32.1 | 13 | 20.7 | 0.0/1.76 | 1569618.0 | SURVIVED60 |
| 2026-12-03T22:59 | EQXXZ3x8 蚁巢 / SOL | pumpswap | 93 | 31.4 | 3079 | 9.5 | 0.45/0.81 | 41363.0 | DRAINED |
| 2026-12-03T23:09 | ACWmSHyW PQC Panic / SOL | pumpswap | 89 | 32.0 | 1993 | 8.1 | 1.83/0.28 | 40042.0 | DRAINED |
| 2026-12-03T23:09 | 7ieWfytK USFF / SOL | pumpswap | 87 | 30.1 | 17 | 0.3 | 0.04/0.6 | 701622.0 | SURVIVED60 |
| 2026-12-03T23:22 | 3qAj7shF Democat / SOL | pumpswap | 91 | 31.4 | 3038 | 8.8 | 0.42/0.96 | 34540.0 | DRAINED |
| 2026-12-03T23:28 | DFw6Xmes QRL / SOL | pumpswap | 79 | 30.5 | 7610 | 19.8 | 0.0/1.93 | 109383.0 | DRAINED |
| 2026-12-03T23:36 | B5jfY3wd ACR / SOL | pumpswap | 79 | 32.3 | 7796 | 11.2 | 0.0/1.35 | 123857.0 | DRAINED |
| 2026-12-04T00:11 | 57iNCjmK BUFFVAULT / SOL | pumpswap | 79 | 66.9 | 8129 | 31.3 | 0.62/2.98 | 20419.0 | DRAINED |
| 2026-12-04T00:11 | jPwesvdW Democat / SOL | pumpswap | 92 | 31.8 | 2910 | 6.9 | 0.61/0.74 | 36144.0 | DRAINED |
| 2026-12-04T00:11 | 5Kid6Vat TERMINUS / SOL | pumpswap | 94 | 31.4 | 2483 | 10.6 | 0.21/0.98 | 47002.0 | DRAINED |
| 2026-12-04T00:20 | 8P3j8nWH OPCAT / WBTC | pumpswap | 75 | 180.7 | 2086 | 36.8 | 0.74/0.15 | 40465.0 | SURVIVED60 |
| 2026-12-04T00:30 | GyPwifEW QI / SOL | pumpswap | 80 | 30.3 | 7114 | 14.5 | 0.0/1.45 | 135634.0 | SURVIVED60 |
| 2026-12-04T00:35 | EkCzpi8c QRL / SOL | pumpswap | 79 | 31.3 | 7913 | 14.6 | 0.0/1.22 | 136639.0 | DRAINED |
| 2026-12-04T00:37 | J2ZLKPgg VAULT / SOL | pumpswap | 80 | 30.7 | 6278 | 7.4 | 0.0/1.56 | 109662.0 | SURVIVED30 |
| 2026-12-04T00:42 | F29i1fHr VAULT / SOL | pumpswap | 78 | 32.5 | 5725 | 8.7 | 0.0/1.25 | 85602.0 | CENSORED |
| 2026-12-04T00:44 | DwwXNuv8 QRL / SOL | pumpswap | 77 | 30.0 | 7983 | 22.4 | 0.0/1.62 | 104455.0 | DRAINED |
| 2026-12-04T00:51 | 3XmVEeNA QI / SOL | raydium-clmm | 94 | 30.5 | 772 | 18.8 | 0.26/0.3 | 51301.0 | SURVIVED60 |
| 2026-12-04T00:52 | EzmChLvK JENSEN / SOL | pumpswap | 92 | 30.6 | 2357 | 9.7 | 0.62/0.56 | 46514.0 | DRAINED |
| 2026-12-04T00:54 | Cnm4Gxed ASI / SOL | pumpswap | 94 | 30.3 | 2900 | 8.5 | 0.17/0.99 | 48352.0 | DRAINED |
| 2026-12-04T00:57 | 89kx8H48 Christmas / SOL | pumpswap | 94 | 32.5 | 2240 | 11.0 | 0.5/0.63 | 52454.0 | DRAINED |
| 2026-12-04T01:21 | 4r412oL2 QI / SOL | pumpswap | 93 | 31.2 | 2241 | 12.0 | 0.62/0.53 | 48158.0 | DRAINED |
| 2026-12-04T01:36 | FEeCaowC OPCAT / SOL | pumpswap | 94 | 31.0 | 2239 | 12.6 | 0.84/0.31 | 49489.0 | DRAINED |
| 2026-12-04T01:51 | 5aRi4Z79 USPR / SOL | pumpswap | 90 | 30.8 | 3795 | 0.6 | 0.22/0.45 | 422530.0 | SURVIVED60 |
| 2026-12-04T01:51 | 2G67ZhuX 中本聪 / SOL | pumpswap | 96 | 31.1 | 2928 | 19.9 | 0.36/0.65 | 65227.0 | DRAINED |
| 2026-12-04T02:56 | 3qBDgLxj Santa dog / SOL | pumpswap | 84 | 32.2 | 2417 | 11.5 | 0.74/None | 41437.0 | CENSORED |
| 2026-12-04T02:58 | 5rBbVuEK Jordglob / SOL | pumpswap | 100 | 31.8 | 4727 | 6.9 | 0.33/0.81 | 147745.0 | DRAINED |
| 2026-12-04T03:37 | E6N8od5j Jordglob / SOL | pumpswap | 78 | 30.3 | 9438 | 12.8 | 0.0/1.76 | 96770.0 | SURVIVED30 |
| 2026-12-04T03:39 | 5y2xA2Bt 后量子解密 / SOL | pumpswap | 82 | 32.8 | 2898 | 27.2 | 0.0/None | 30739.0 | DRAINED |
| 2026-12-04T03:43 | 8YTSND1f QI / SOL | pumpswap | 81 | 30.8 | 6408 | 10.8 | 0.0/1.04 | 132640.0 | DRAINED |
| 2026-12-04T03:45 | DeMmyJA9 VIDA / SOL | pumpswap | 84 | 31.3 | 15 | 10.5 | 1.2/0.0 | 148346.0 | SURVIVED60 |
| 2026-12-04T03:47 | 7UppXDYp QRL / SOL | pumpswap | 80 | 31.2 | 7507 | 15.5 | 0.0/1.6 | 119893.0 | DRAINED |
| 2026-12-04T04:04 | B5N96Kdv Struggle / SOL | pumpswap | 92 | 30.3 | 2244 | 11.5 | 0.32/0.9 | 43273.0 | DRAINED |
| 2026-12-04T04:06 | ARH9mx2o Jordglob / SOL | pumpswap | 78 | 31.2 | 8221 | 12.5 | 0.0/1.53 | 100807.0 | DRAINED |
| 2026-12-04T04:11 | BW6QDjTJ QI / SOL | pumpswap | 93 | 97.8 | 12939 | 25.3 | 0.51/1.35 | 100925.0 | SURVIVED60 |
| 2026-12-04T04:20 | 385gBW8D MARS / SOL | pumpswap | 80 | 30.1 | 680 | 11.0 | 0.25/1.19 | 31989.0 | DRAINED |
| 2026-12-04T04:58 | D62dQhAy SQI / SOL | pumpswap | 80 | 30.8 | 7419 | 15.1 | 0.0/1.65 | 117906.0 | DRAINED |
| 2026-12-04T05:24 | 4KZ7d2Gs MARS / SOL | pumpswap | 78 | 33.7 | 716 | 11.4 | 0.0/1.5 | 29755.0 | DRAINED |
| 2026-12-04T05:27 | HoUrZaqP MINECRAFT2 / SOL | pumpswap | 76 | 33.6 | 462 | 11.8 | 0.75/1.07 | 21285.0 | DRAINED |
| 2026-12-04T05:59 | 58oYLkJh FSD / SOL | pumpswap | 77 | 30.4 | 7648 | 21.7 | 0.0/1.51 | 125046.0 | SURVIVED60 |
| 2026-12-04T06:00 | C7UaS1vn Emmy / SOL | pumpswap | 92 | 134.1 | 14565 | 20.8 | 1.86/1.15 | 87022.0 | SURVIVED60 |
| 2026-12-04T06:13 | 8sp3EXPQ Santa dog / SOL | pumpswap | 90 | 30.2 | 2336 | 14.6 | 0.88/0.37 | 40780.0 | DRAINED |
| 2026-12-04T06:26 | G3mZNgno Datacat / SOL | pumpswap | 88 | 30.9 | 2279 | 7.9 | 0.6/1.12 | 23430.0 | DRAINED |
| 2026-12-04T06:31 | 5vXoWvGU 10 / SOL | pumpswap | 94 | 31.0 | 3194 | 8.5 | 0.0/1.3 | 49622.0 | CENSORED |
| 2026-12-04T06:45 | 5znnvRy2 Cyberdiner / SOL | pumpswap | 79 | 31.7 | 6629 | 15.9 | 0.0/1.27 | 134741.0 | SURVIVED30 |
| 2026-12-04T06:49 | 9vJMnJXh WIENER / SOL | pumpswap | 77 | 30.4 | 2368 | 8.7 | 0.19/1.15 | 36243.0 | DRAINED |
| 2026-12-04T07:02 | EsghL3sR Jordglob / SOL | pumpswap | 76 | 357.4 | 1957 | 30.5 | 0.51/2.95 | 23515.0 | SURVIVED60 |
| 2026-12-04T07:24 | B6GNjz8e ELON / SOL | pumpswap | 79 | 30.3 | 7669 | 13.0 | 0.0/1.66 | 102731.0 | SURVIVED60 |
| 2026-12-04T07:26 | 2EMkvytH q/acc / SOL | pumpswap | 75 | 1425.8 | 480 | 38.6 | 0.7/2.89 | 20234.0 | SURVIVED60 |
| 2026-12-04T07:31 | C4gAGQZ2 毒うさ / SOL | pumpswap | 80 | 31.4 | 7494 | 12.5 | 0.0/0.98 | 149925.0 | DRAINED |
| 2026-12-04T07:34 | M8FmsUgD GORP / SOL | pumpswap | 89 | 30.1 | 2261 | 9.3 | 1.63/0.45 | 44796.0 | DRAINED |
| 2026-12-04T07:54 | GywQGfs4 ICE / SOL | pumpswap | 78 | 32.7 | 3315 | 5.5 | 0.6/0.79 | 32705.0 | DRAINED |
| 2026-12-04T08:35 | Dy1hDex7 Jesus / SOL | pumpswap | 75 | 30.3 | 7356 | 12.1 | 1.42/0.0 | 99257.0 | DRAINED |
| 2026-12-04T08:54 | GFnsAfKf Democat / SOL | pumpswap | 92 | 30.3 | 3067 | 15.0 | 0.68/0.65 | 36786.0 | SURVIVED30 |
| 2026-12-04T09:25 | WRri2t4v Datacat / SOL | pumpswap | 87 | 31.0 | 2354 | 7.5 | 0.86/0.95 | 21319.0 | DRAINED |
| 2026-12-04T09:34 | qUs54Nbf EVAA / SOL | pumpswap | 77 | 30.7 | 18 | 0.0 | 0.89/0.96 | 21166.0 | SURVIVED60 |
| 2026-12-04T09:56 | 6QBZTrQj Jesus / SOL | pumpswap | 80 | 263.5 | 3284 | 27.8 | 0.0/2.51 | 47356.0 | SURVIVED60 |
| 2026-12-04T10:08 | 82wbVKvT Jesus / SOL | pumpswap | 90 | 30.3 | 2286 | 10.3 | 0.47/0.8 | 38160.0 | CENSORED |
| 2026-12-04T10:29 | 92jUUmiJ MINECRAFT2 / SOL | pumpswap | 77 | 41.1 | 561 | 13.0 | 0.41/1.21 | 25756.0 | DRAINED |
| 2026-12-04T10:42 | 8RQ4iPMS ELON / SOL | pumpswap | 75 | 64.2 | 727 | 13.7 | 0.43/1.08 | 29063.0 | SURVIVED60 |
| 2026-12-04T10:51 | AKwc3WHg Datacat / SOL | pumpswap | 87 | 30.8 | 2248 | 7.6 | 0.42/1.51 | 19990.0 | DRAINED |
| 2026-12-04T11:11 | 2rQs5GVs Galactic / SOL | pumpswap | 91 | 30.7 | 3236 | 4.3 | 0.54/0.81 | 34953.0 | SURVIVED30 |
| 2026-12-04T11:16 | DHVnFztX Pois / SOL | pumpswap | 78 | 31.8 | 8494 | 12.0 | 0.0/1.38 | 100718.0 | DRAINED |
| 2026-12-04T11:44 | Frnsd31j ICE / SOL | pumpswap | 90 | 30.1 | 3276 | 12.3 | 1.16/0.02 | 45730.0 | DRAINED |
| 2026-12-04T11:44 | 6z2hXuCf Gold / SOL | pumpswap | 79 | 30.5 | 7551 | 10.6 | 0.34/0.53 | 98600.0 | SURVIVED60 |
| 2026-12-04T12:01 | 812uLfFp Kibo / SOL | pumpswap | 75 | 57.4 | 994 | 10.6 | 0.8/0.78 | 26819.0 | DRAINED |
| 2026-12-04T12:01 | Dehb2kyS Democat / SOL | pumpswap | 92 | 31.2 | 2978 | 19.3 | 0.68/0.54 | 40188.0 | CENSORED |
| 2026-12-04T12:03 | 9jbhrhNT G0TF / SOL | pumpswap | 78 | 30.5 | 7200 | 21.6 | 0.0/1.37 | 124256.0 | SURVIVED30 |
| 2026-12-04T12:16 | 44yy949s Lucy / SOL | pumpswap | 76 | 35.2 | 481 | 12.6 | 0.62/1.19 | 21246.0 | DRAINED |
| 2026-12-04T12:36 | CLWSHsMs EVAA / SOL | pumpswap | 75 | 30.2 | 16 | 0.0 | 0.39/1.44 | 21226.0 | SURVIVED30 |
| 2026-12-04T13:19 | FiTuQCCo G0TF / SOL | pumpswap | 85 | 31.0 | 33 | 3.7 | 1.92/0.37 | 61694.0 | SURVIVED60 |
| 2026-12-04T13:19 | 8ybk9Vgv Suzy / SOL | pumpswap | 79 | 31.1 | 9470 | 11.1 | 0.0/0.88 | 112571.0 | DRAINED |
| 2026-12-04T13:22 | 3xac2nwR Datacat / SOL | pumpswap | 88 | 32.8 | 2398 | 11.7 | 0.12/1.59 | 22681.0 | DRAINED |
| 2026-12-04T14:02 | GSGJeEDr Musk / SOL | pumpswap | 92 | 33.1 | 2264 | 12.9 | 0.27/0.94 | 41545.0 | DRAINED |
| 2026-12-04T15:20 | DSBoR9gM Lucy / SOL | pumpswap | 76 | 38.0 | 1178 | 25.9 | 0.77/1.06 | 20685.0 | SURVIVED60 |
| 2026-12-04T15:25 | 45A3CRYZ JENSEN / SOL | pumpswap | 90 | 30.9 | 2304 | 10.2 | 0.17/1.08 | 37271.0 | DRAINED |
| 2026-12-04T15:56 | ADEPXsqg G0TF / SOL | pumpswap | 80 | 30.9 | 8365 | 17.6 | 0.0/1.27 | 108919.0 | DRAINED |
| 2026-12-04T16:11 | 5JfRNPhT VAULT / SOL | pumpswap | 79 | 31.0 | 8555 | 14.4 | 0.25/0.5 | 162409.0 | DRAINED |
| 2026-12-04T16:29 | 6NUqcmKX Suzy / SOL | pumpswap | 76 | 30.5 | 2342 | 9.1 | 0.18/1.23 | 30604.0 | DRAINED |
| 2026-12-04T16:31 | HnEZVYBZ Democat / SOL | pumpswap | 90 | 31.2 | 2977 | 7.3 | 0.82/0.59 | 29308.0 | DRAINED |
| 2026-12-04T16:40 | 45GnQMPa 黄仁勋 / SOL | pumpswap | 91 | 32.2 | 2279 | 10.6 | 0.41/0.82 | 40262.0 | DRAINED |
| 2026-12-04T16:50 | 8E9B4aBo QI / SOL | pumpswap | 92 | 30.8 | 2323 | 11.5 | 0.82/0.74 | 48535.0 | DRAINED |
| 2026-12-04T16:50 | 5PnciLqd Musk / SOL | pumpswap | 92 | 30.9 | 2255 | 12.4 | 0.18/1.01 | 42785.0 | SURVIVED60 |
| 2026-12-04T17:03 | DfPMZWui Quantum AI / SOL | pumpswap | 89 | 30.2 | 2317 | 7.5 | 0.67/0.82 | 27630.0 | DRAINED |
| 2026-12-04T17:15 | AzzUMker OFFCUT / SOL | pumpswap | 76 | 30.8 | 2391 | 10.8 | 0.72/0.71 | 30948.0 | DRAINED |
| 2026-12-04T17:31 | 8J8PNi7n Suzy / SOL | pumpswap | 76 | 300.2 | 2131 | 21.6 | 0.87/1.75 | 38869.0 | SURVIVED60 |
| 2026-12-04T17:43 | 4zV71kA8 Musk / SOL | pumpswap | 92 | 31.0 | 2266 | 11.6 | 0.3/0.91 | 41352.0 | DRAINED |
| 2026-12-04T17:45 | Bk9SuH2q CLAUDIA / SOL | pumpswap | 76 | 33.0 | 451 | 11.8 | 0.42/1.43 | 20355.0 | SURVIVED30 |
| 2026-12-04T17:52 | 3BUJ6exv PQC / SOL | pumpswap | 75 | 34.1 | 429 | 5.8 | 0.0/1.55 | 23958.0 | SURVIVED30 |
| 2026-12-04T18:13 | 5Mxvorfq QRL / SOL | pumpswap | 92 | 30.2 | 2923 | 8.8 | 0.33/0.93 | 36854.0 | DRAINED |
| 2026-12-04T18:20 | BKFBu5qC ACR / SOL | pumpswap | 82 | 30.0 | 2303 | 0.1 | 0.22/0.4 | 1636054.0 | CENSORED |
| 2026-12-04T18:20 | FkPAJitv Gold / SOL | pumpswap | 84 | 30.3 | 2645 | 4.9 | 1.52/0.21 | 21438.0 | CENSORED |

- Label counts: {'SURVIVED60': 39, 'DRAINED': 74, 'SURVIVED30': 13, 'CENSORED': 10, 'DECLINED': 4}
- Labelled pools: 130; precision (survived or migrated-alive / labelled): 40.0%
- Censored share: 7.1% of 140 opportunity pools

### Score calibration (first-alert score vs label)

| Score bucket | Pools | Survived | Migrated | Drained | Declined | Censored |
|---|---:|---:|---:|---:|---:|---:|
| 75-79 | 67 | 31 | 0 | 32 | 2 | 2 |
| 80-84 | 17 | 8 | 0 | 4 | 1 | 4 |
| 85-89 | 17 | 2 | 0 | 15 | 0 | 0 |
| 90-100 | 39 | 11 | 0 | 23 | 1 | 4 |

### Age-gate cohorts (first alert before/after 2026-12-03T14:56:30Z)

| Cohort | Pools | Labelled | Survived | Migrated alive | Drained | Declined | Censored | Precision |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| age gate 10m | 20 | 19 | 11 | 0 | 4 | 4 | 1 | 57.9% |
| age gate 30m | 120 | 111 | 41 | 0 | 70 | 0 | 9 | 36.9% |

## ALERT_RISK drain audit

Baseline age recomputed from stored samples with the same rule the agent uses (storage.reserve_baseline): a sample 10-20 minutes old, closest to 15 minutes. A drain with no sample in that window could not have fired from a fresh baseline and counts as stale. A successor pool for the same token reclassifies a bonding-curve reserve collapse as migration.

| First drain (UTC) | Pool | DEX | Baseline age m | Drop % | Successor | Classification |
|---|---|---|---:|---:|---|---|
| 2026-12-03T04:22 | CCkDRrgd | pumpswap | 14.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T04:23 | ANmcVpbN | pumpswap | 12.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T04:37 | Cn6yfHDG | pumpswap | 14.5 | 33.7 | no | CONFIRMED_DRAIN |
| 2026-12-03T04:41 | AqRuLkzV | pumpswap | 14.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T04:57 | DB8cQZac | pumpswap | 14.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T05:02 | HpvFQPR9 | meteora-damm-v2 | 15.5 | 43.3 | no | CONFIRMED_DRAIN |
| 2026-12-03T05:04 | F5v3QqmB | pumpswap | 14.2 | 31.7 | no | CONFIRMED_DRAIN |
| 2026-12-03T05:11 | Eg5bN32c | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T05:25 | 9Xnq81YN | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T05:31 | 8XXz2Aai | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T05:33 | CF3UiiYj | meteora-dbc | 15.2 | 40.6 | no | UNCONFIRMED_BONDING |
| 2026-12-03T05:40 | FYEge4pg | meteora-damm-v2 | 13.9 | 34.9 | no | CONFIRMED_DRAIN |
| 2026-12-03T05:48 | 4yUnjZ3t | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T05:52 | HaBzipqf | meteora-damm-v2 | 10.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T15:08 | DtittxeZ | meteora-damm-v2 | 14.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T15:23 | C9vxs1yq | pumpswap | 14.2 | 40.9 | no | CONFIRMED_DRAIN |
| 2026-12-03T15:23 | 26nRB7ni | meteora-dbc | 14.6 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-03T15:34 | F7wLy8YE | pumpswap | 11.6 | 34.2 | no | CONFIRMED_DRAIN |
| 2026-12-03T15:37 | BBGpz4Vf | meteora-damm-v2 | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T15:55 | FZbHsVTJ | pumpswap | 14.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T15:55 | G7KYy8bG | pumpswap | 13.3 | 32.8 | no | CONFIRMED_DRAIN |
| 2026-12-03T16:01 | 36Hcq2dN | meteora-damm-v2 | 17.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T16:08 | JrvvgcYz | pumpswap | 12.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T16:11 | GUC5PKEE | raydium | 15.1 | 32.7 | no | CONFIRMED_DRAIN |
| 2026-12-03T16:14 | AZJsxxen | meteora-damm-v2 | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T16:15 | 3G33MZ97 | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T16:24 | BvHMqPxR | meteora-dbc | 11.0 | 100.0 | yes | MIGRATION_FALSE |
| 2026-12-03T16:26 | 7iSooMTX | meteora-damm-v2 | 12.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T16:36 | JDNKyVcf | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T16:40 | 8XqNeZuK | pumpswap | 15.6 | 97.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T16:52 | GZp31MGA | pumpswap | 14.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T16:52 | BrZjKRns | pumpswap | 10.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T17:00 | GMVBkp8V | pumpswap | 14.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T17:05 | 3vykjjoC | pumpswap | 11.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T17:15 | FogtL919 | meteora-damm-v2 | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T17:31 | 8Z7kQJ6U | pumpswap | 13.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T17:49 | FynF2GxJ | pumpswap | 15.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T17:50 | 7ZXhFjuk | meteora-damm-v2 | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T17:50 | Dryc98iG | meteora-damm-v2 | 12.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T17:58 | D6X5MmuA | meteora-damm-v2 | 17.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T18:15 | 9af7tFem | pumpswap | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T18:17 | 3mQoDdfK | pumpswap | 15.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T18:21 | GgfM2TFj | meteora-damm-v2 | 10.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T18:23 | DTa2dU78 | pumpswap | 15.1 | 36.5 | no | CONFIRMED_DRAIN |
| 2026-12-03T18:25 | 7DzBssGR | meteora-dbc | 10.6 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-03T18:35 | HvyEzGB3 | meteora-damm-v2 | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T18:42 | EVaKtD79 | pumpswap | 15.7 | 68.3 | no | CONFIRMED_DRAIN |
| 2026-12-03T18:43 | 32giy6mW | pumpswap | 14.5 | 90.3 | no | CONFIRMED_DRAIN |
| 2026-12-03T18:45 | 8KMrnLuo | pumpswap | 15.0 | 99.9 | no | CONFIRMED_DRAIN |
| 2026-12-03T19:02 | 92XHSCk9 | pumpswap | 14.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T19:07 | DvHyV1Zs | pumpswap | 14.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T19:08 | 2x7J9FFC | meteora-dbc | 13.1 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-03T19:17 | 5KWYQ2yK | pumpswap | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T19:17 | Cst7kWY1 | pumpswap | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T19:28 | EmQZ1pNL | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T19:30 | GJfXWw6Z | meteora-damm-v2 | 14.8 | 100.0 | yes | MIGRATION_FALSE |
| 2026-12-03T19:30 | Hzv1aKoU | pumpswap | 14.8 | 87.3 | no | CONFIRMED_DRAIN |
| 2026-12-03T19:30 | GWZoyggd | meteora-damm-v2 | 11.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T19:40 | 33d8Y5em | pumpswap | 15.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T19:44 | H4uCHXAy | meteora-dbc | 11.2 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-03T19:57 | BpS1DhpC | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T19:57 | 4yuFWmUA | pumpswap | 12.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T20:03 | 94mpS8wb | pumpswap | 16.1 | 36.8 | no | CONFIRMED_DRAIN |
| 2026-12-03T20:22 | AZZWkUcs | pumpswap | 10.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T20:31 | 7yFMtAif | pumpswap | 14.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T20:32 | 914MAq3g | pumpswap | 14.2 | 98.7 | no | CONFIRMED_DRAIN |
| 2026-12-03T20:34 | BJaZRzxS | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T20:47 | BESLzAtN | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T20:51 | 6phEcUFC | meteora-damm-v2 | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T20:53 | CfEhQh9A | meteora-damm-v2 | 10.3 | 99.9 | no | CONFIRMED_DRAIN |
| 2026-12-03T20:55 | 2i9BuxSh | pumpswap | 15.8 | 92.1 | no | CONFIRMED_DRAIN |
| 2026-12-03T21:04 | 9KzMdRbH | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T21:15 | E64PbNiC | meteora-damm-v2 | 10.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T21:18 | HUexFEX2 | meteora-dbc | 14.4 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-03T21:23 | ABSUB9Sh | meteora-dbc | 11.8 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-03T21:24 | FH1mCWbt | pumpswap | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T21:29 | 9TT1YCrc | pumpswap | 15.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T21:56 | 67bzHdQJ | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T21:57 | 4ig9QFU3 | meteora-damm-v2 | 15.0 | 33.3 | no | CONFIRMED_DRAIN |
| 2026-12-03T22:04 | 9D9Cp2kH | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T22:05 | A1aXgepQ | pumpswap | 15.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T22:12 | EysphQHL | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T22:15 | 63qs3y8v | meteora-dbc | 12.1 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-03T22:21 | B8BRUjoM | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T22:30 | 56Bi1UUd | pumpswap | 11.3 | 58.5 | yes | MIGRATION_FALSE |
| 2026-12-03T22:35 | 8mgcCY4r | meteora-damm-v2 | 10.5 | 35.6 | no | CONFIRMED_DRAIN |
| 2026-12-03T22:38 | 9AXLNkL1 | meteora-damm-v2 | 13.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T22:40 | 7VVcXcp3 | pumpswap | 11.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T22:46 | Er5pUMqh | meteora-damm-v2 | 12.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T22:51 | 3dTbcudH | pumpswap | 11.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T22:59 | EyCasqcr | pumpswap | 14.5 | 60.3 | no | CONFIRMED_DRAIN |
| 2026-12-03T23:06 | BcxAsJaK | pumpswap | 14.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T23:06 | 3M55xgsK | meteora-damm-v2 | 10.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T23:09 | Ghf65TPs | pumpswap | 10.5 | 87.3 | no | CONFIRMED_DRAIN |
| 2026-12-03T23:13 | h1M9pm3j | meteora-damm-v2 | 15.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T23:15 | 6X7U732E | pumpswap | 13.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T23:37 | EA6cTWfd | pumpswap | 13.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T23:39 | EQXXZ3x8 | pumpswap | 14.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T23:39 | 3qAj7shF | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T23:43 | ACWmSHyW | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T23:43 | HQHwupNF | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T23:53 | 97NDE4bs | meteora-dbc | 15.9 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-03T23:56 | HpD5RNa7 | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T23:59 | HyDBm1tY | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-03T23:59 | CdSwDebo | pumpswap | 10.9 | 86.3 | no | CONFIRMED_DRAIN |
| 2026-12-04T00:01 | B5jfY3wd | pumpswap | 14.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T00:03 | 3ZG9brX3 | pumpswap | 14.2 | 32.4 | no | CONFIRMED_DRAIN |
| 2026-12-04T00:12 | C6niAPGv | pumpswap | 14.9 | 87.2 | no | CONFIRMED_DRAIN |
| 2026-12-04T00:13 | 2311p3bG | pumpswap | 14.9 | 98.2 | no | CONFIRMED_DRAIN |
| 2026-12-04T00:14 | DFw6Xmes | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T00:21 | 5Kid6Vat | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T00:26 | jPwesvdW | pumpswap | 14.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T00:26 | ALHAmDp1 | pumpswap | 14.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T00:44 | 57iNCjmK | pumpswap | 14.4 | 94.5 | no | CONFIRMED_DRAIN |
| 2026-12-04T00:47 | HiXtm7CN | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T00:52 | 3hS9ewnx | pumpswap | 11.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T00:52 | DpSt7GWS | pumpswap | 11.5 | 85.2 | no | CONFIRMED_DRAIN |
| 2026-12-04T00:54 | 9Smm9Ggu | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T00:54 | EDSmBY4t | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T01:07 | 7ahpXFWD | meteora-damm-v2 | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T01:09 | EzmChLvK | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T01:09 | 6FADRKU5 | meteora-damm-v2 | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T01:10 | GyNRy4JA | pumpswap | 14.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T01:13 | 89kx8H48 | pumpswap | 15.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T01:17 | AckdZQKk | pumpswap | 13.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T01:19 | Cnm4Gxed | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T01:30 | FdsdJSMa | pumpswap | 12.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T01:33 | C21MxP6W | pumpswap | 15.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T01:37 | 7AZVPT9B | meteora-dbc | 15.2 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-04T01:45 | 4r412oL2 | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T01:45 | db4Dvq75 | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T01:51 | FifqSRax | meteora-dbc | 13.0 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-04T01:54 | FMvKdeZq | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T02:02 | 2G67ZhuX | pumpswap | 14.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T02:11 | FEeCaowC | pumpswap | 17.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T02:20 | EMvQpKvq | pumpswap | 13.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T02:33 | XVGALLY6 | meteora-dbc | 11.1 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-04T02:41 | FCMT9FQ7 | meteora-dbc | 11.6 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-04T02:46 | 424CXePr | pumpswap | 11.5 | 88.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T02:48 | Fqgg6Fjx | meteora-dbc | 15.1 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-04T02:53 | H59eSLJP | pumpswap | 14.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T03:04 | 6F2oiiRX | pumpswap | 13.9 | 46.9 | no | CONFIRMED_DRAIN |
| 2026-12-04T03:11 | 8K7aPCV1 | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T03:13 | EkCzpi8c | pumpswap | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T03:14 | F992kz54 | pumpswap | 11.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T03:21 | DkSwkjRy | pumpswap | 11.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T03:25 | DwwXNuv8 | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T03:28 | 2WvH3y8k | meteora-damm-v2 | 13.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T03:30 | GyPwifEW | pumpswap | 14.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T03:30 | EysN2nMJ | pumpswap | 10.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T03:40 | J4E29PZY | pumpswap | 14.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T03:57 | 6Zq3XRvr | pumpswap | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T03:57 | GmFS53t2 | meteora-dbc | 10.7 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-04T03:59 | 5y2xA2Bt | pumpswap | 14.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T04:25 | 5rBbVuEK | pumpswap | 15.9 | 99.3 | no | CONFIRMED_DRAIN |
| 2026-12-04T04:27 | 7UppXDYp | pumpswap | 15.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T04:28 | 59vYYXRi | meteora-dbc | 12.0 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-04T04:33 | ARH9mx2o | pumpswap | 15.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T04:35 | B5N96Kdv | pumpswap | 15.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T04:50 | ECFR3GTt | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T04:53 | 385gBW8D | pumpswap | 16.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T04:59 | 3CJKvT9F | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T05:02 | 3vgkhhrS | pumpswap | 14.7 | 94.5 | no | CONFIRMED_DRAIN |
| 2026-12-04T05:04 | Ao9Ab38G | pumpswap | 15.1 | 53.8 | no | CONFIRMED_DRAIN |
| 2026-12-04T05:07 | AYXhfUUk | pumpswap | 16.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T05:14 | EKq5nygZ | meteora-dbc | 10.9 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-04T05:24 | BG6vFPgj | pumpswap | 15.0 | 40.1 | no | CONFIRMED_DRAIN |
| 2026-12-04T05:27 | 8YTSND1f | pumpswap | 15.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T05:43 | HoUrZaqP | pumpswap | 16.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T05:43 | 4AeteZf2 | pumpswap | 14.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T05:48 | 4KZ7d2Gs | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T05:50 | 61dnnRe2 | pumpswap | 16.1 | 87.3 | no | CONFIRMED_DRAIN |
| 2026-12-04T05:54 | CXzZd2oE | pumpswap | 13.0 | 98.6 | no | CONFIRMED_DRAIN |
| 2026-12-04T05:59 | 4nzQFwgs | meteora-damm-v2 | 15.2 | 45.8 | no | CONFIRMED_DRAIN |
| 2026-12-04T06:00 | D62dQhAy | pumpswap | 15.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T06:01 | DqoQNPrE | pumpswap | 11.5 | 87.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T06:01 | FcCqsXJk | pumpswap | 11.6 | 98.9 | no | CONFIRMED_DRAIN |
| 2026-12-04T06:08 | EQszQs8w | meteora-dbc | 11.7 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-04T06:15 | ByBFuJxh | pumpswap | 15.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T06:26 | 9QGExCMV | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T06:30 | HAprdCAy | pumpswap | 14.8 | 88.5 | no | CONFIRMED_DRAIN |
| 2026-12-04T06:47 | FSdDUcAs | pumpswap | 12.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T06:47 | GJeBpqPi | meteora-dbc | 12.8 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-04T06:55 | 8sp3EXPQ | pumpswap | 15.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T07:02 | 9vJMnJXh | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T07:04 | 82ZAFN4b | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T07:07 | 9ygfFGWu | meteora-damm-v2 | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T07:13 | TW2nT995 | pumpswap | 15.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T07:20 | 7hMzexuU | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T07:34 | 7EP4ruFB | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T07:34 | Ecokc8YT | meteora-dbc | 15.1 | 72.0 | no | UNCONFIRMED_BONDING |
| 2026-12-04T07:34 | 8ri8efLz | pumpswap | 12.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T07:46 | G3mZNgno | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T07:52 | C7UaS1vn | pumpswap | 14.9 | 76.9 | no | CONFIRMED_DRAIN |
| 2026-12-04T07:52 | 4NmrZh3e | pumpswap | 11.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T07:59 | M8FmsUgD | pumpswap | 14.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T08:10 | GywQGfs4 | pumpswap | 16.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T08:14 | 4MUdHDQX | pumpswap | 10.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T08:19 | CiAjsxZW | pumpswap | 13.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T08:19 | 6JQNiL14 | pumpswap | 10.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T08:19 | 8kxVq33B | pumpswap | 10.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T08:25 | 7S8AUHcA | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T08:27 | N74d3gvF | pumpswap | 14.9 | 99.9 | no | CONFIRMED_DRAIN |
| 2026-12-04T08:27 | CQAyZpzJ | meteora-dbc | 10.3 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-04T08:31 | 4qoyxMpb | pumpswap | 14.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T08:33 | C4gAGQZ2 | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T08:50 | Dy1hDex7 | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T08:50 | HggVat4V | meteora-dbc | 10.9 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-04T08:52 | 5jBJuJKF | pumpswap | 15.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T08:54 | 6hz61gtg | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T08:55 | 6RTj7dC4 | pumpswap | 12.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T09:02 | 5ig3t8sm | meteora-damm-v2 | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T09:06 | J6au93t7 | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T09:14 | Ax5ZvuvD | meteora-damm-v2 | 14.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T09:25 | 85LwPkt6 | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T09:29 | 6nMWY5xX | meteora-damm-v2 | 14.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T09:37 | GFnsAfKf | pumpswap | 15.1 | 34.2 | no | CONFIRMED_DRAIN |
| 2026-12-04T09:41 | 8cMa8Ysi | meteora-damm-v2 | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T09:43 | FSrnXB7J | pumpswap | 14.1 | 30.5 | no | CONFIRMED_DRAIN |
| 2026-12-04T09:43 | 9WXcZ9vd | pumpswap | 14.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T09:45 | 5UMcrg7Y | meteora-dbc | 14.8 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-04T09:52 | 4z2Lfptk | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T10:21 | WRri2t4v | pumpswap | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T10:25 | 82wbVKvT | pumpswap | 15.2 | 88.1 | no | CONFIRMED_DRAIN |
| 2026-12-04T10:32 | 6AKMGwdT | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T10:35 | AxEQdqXq | pumpswap | 15.6 | 39.9 | no | CONFIRMED_DRAIN |
| 2026-12-04T11:03 | 8h9xqjNQ | pumpswap | 14.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T11:09 | AduJzs1M | pumpswap | 15.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T11:11 | 9QiGzEQh | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T11:22 | 5RSxoPbc | pumpswap | 11.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T11:26 | 12z5vAuj | pumpswap | 11.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T11:33 | DHVnFztX | pumpswap | 15.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T11:34 | HGXvM9dg | pumpswap | 15.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T11:37 | BkBFQzXc | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T11:54 | 92jUUmiJ | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T11:54 | 6KjrDA6o | pumpswap | 12.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T11:57 | 2rQs5GVs | pumpswap | 14.9 | 42.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T12:09 | 42EPevu2 | pumpswap | 14.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T12:23 | 4ZY8hZ2K | pumpswap | 13.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T12:26 | B4GCxt3z | meteora-dbc | 12.6 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-04T12:28 | Dehb2kyS | pumpswap | 14.3 | 43.9 | no | CONFIRMED_DRAIN |
| 2026-12-04T12:31 | Frnsd31j | pumpswap | 15.4 | 97.5 | no | CONFIRMED_DRAIN |
| 2026-12-04T12:34 | AKwc3WHg | pumpswap | 15.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T12:45 | 5eE8UV8k | pumpswap | 16.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T12:47 | Ek5Mxj9f | meteora-damm-v2 | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T13:00 | 3ZuWSjVw | meteora-damm-v2 | 11.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T13:08 | 44yy949s | pumpswap | 14.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T13:08 | 6iSjwrPP | meteora-damm-v2 | 14.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T13:08 | 8F1c7iu7 | pumpswap | 14.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T13:08 | 9b7haG4M | meteora-damm-v2 | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T13:12 | 9m3zEgn3 | meteora-damm-v2 | 13.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T13:22 | 5zahpLJv | pumpswap | 13.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T13:34 | 8ybk9Vgv | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T13:34 | Rc1kaoEQ | meteora-damm-v2 | 10.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T13:41 | 3Xg7UGZH | meteora-damm-v2 | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T13:49 | 2bn9A7bm | meteora-damm-v2 | 13.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T13:58 | 3xac2nwR | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T13:58 | FmWd1cbe | pumpswap | 12.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T14:02 | EqiLnLeZ | pumpswap | 15.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T15:03 | HcnmUwDt | pumpswap | 14.7 | 31.3 | no | CONFIRMED_DRAIN |
| 2026-12-04T15:12 | D4Q624wC | pumpswap | 11.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T15:12 | Cezb31a9 | pumpswap | 12.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T15:22 | 8vvYaTsz | pumpswap | 13.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T15:33 | C9zMKmtE | meteora-dbc | 12.0 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-04T15:34 | 2SkLUyFo | pumpswap | 13.9 | 35.2 | no | CONFIRMED_DRAIN |
| 2026-12-04T15:39 | 5GkfxkTk | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T15:39 | E62u3CjM | meteora-dbc | 11.6 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-04T15:41 | 8RQ4iPMS | pumpswap | 14.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T15:46 | 2kHSs1dn | meteora-damm-v2 | 12.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T16:04 | 45A3CRYZ | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T16:04 | CcpZmGjA | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T16:22 | DSBoR9gM | pumpswap | 15.0 | 58.7 | no | CONFIRMED_DRAIN |
| 2026-12-04T16:26 | 8LqCpUzf | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T16:29 | 8wjzKUEM | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T16:33 | 6NUqcmKX | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T16:56 | ADEPXsqg | pumpswap | 15.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T17:01 | 61Mf37Fn | pumpswap | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T17:04 | BRP856g3 | pumpswap | 11.3 | 33.7 | no | CONFIRMED_DRAIN |
| 2026-12-04T17:06 | 45GnQMPa | pumpswap | 14.8 | 99.9 | no | CONFIRMED_DRAIN |
| 2026-12-04T17:08 | FMreGD9X | meteora-damm-v2 | 11.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T17:11 | HnEZVYBZ | pumpswap | 14.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T17:29 | 8E9B4aBo | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T17:35 | HvFkc4NX | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T17:37 | AzzUMker | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T17:50 | 8MD8P487 | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T17:54 | DfPMZWui | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T17:56 | F9S4Gu4x | pumpswap | 12.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T17:58 | 4zV71kA8 | pumpswap | 14.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T18:04 | 5JfRNPhT | pumpswap | 14.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T18:13 | 2ZVd323C | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T18:13 | jtkLNcHj | meteora-damm-v2 | 14.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-04T18:13 | Eqc4T4U6 | meteora-dbc | 11.0 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-04T18:35 | 5Mxvorfq | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |

- Drain classifications: {'CONFIRMED_DRAIN': 263, 'UNCONFIRMED_BONDING': 27, 'MIGRATION_FALSE': 3}

## NO_SELL_ROUTE risk audit

| Alert (UTC) | Pool | DEX | Score | Top10 % |
|---|---|---|---:|---:|
| 2026-12-03T04:22 | CCkDRrgd | pumpswap | 37 | 6.6 |
| 2026-12-03T04:23 | ANmcVpbN | pumpswap | 33 | 17.4 |
| 2026-12-03T04:28 | FxD4VaHh | pump-fun | 55 | 49.6 |
| 2026-12-03T04:34 | 22v7yAGz | pump-fun | 52 | 49.9 |
| 2026-12-03T04:41 | AqRuLkzV | pumpswap | 37 | 8.7 |
| 2026-12-03T04:54 | F9Xob6N7 | bags-fm | 82 | 0.5 |
| 2026-12-03T05:25 | 3r62HQRC | pump-fun | 58 | 49.4 |
| 2026-12-03T05:28 | DDtrK6qT | pumpswap | 72 | 5.0 |
| 2026-12-03T05:37 | 57Ukacig | pumpswap | 63 | 23.2 |
| 2026-12-03T05:41 | E75J5ubZ | pump-fun | 53 | 49.4 |
| 2026-12-03T16:17 | 8AHRWPab | pump-fun | 66 | 48.4 |
| 2026-12-03T16:40 | 8XqNeZuK | pumpswap | 44 | 2.3 |
| 2026-12-03T16:49 | AgDT8HjK | pump-fun | 52 | 49.4 |
| 2026-12-03T16:52 | 7Tn63MTd | pump-fun | 55 | 49.5 |
| 2026-12-03T16:52 | GZp31MGA | pumpswap | 37 | 13.7 |
| 2026-12-03T17:09 | Asf9jJ7n | pump-fun | 51 | 49.8 |
| 2026-12-03T17:32 | A9Qgiez4 | pump-fun | 63 | 49.3 |
| 2026-12-03T17:49 | FynF2GxJ | pumpswap | 33 | 3.1 |
| 2026-12-03T18:38 | H5pKXKC8 | pump-fun | 60 | 48.9 |
| 2026-12-03T18:38 | DAtEqfJp | pump-fun | 57 | 49.2 |
| 2026-12-03T18:52 | 6mYZkNKd | pump-fun | 57 | 48.8 |
| 2026-12-03T19:15 | AKZS5fCY | pumpswap | 70 | 6.0 |
| 2026-12-03T19:19 | Gdsri3qd | pumpswap | 70 | 5.0 |
| 2026-12-03T19:33 | 2uXsNqPc | pumpswap | 60 | 8.3 |
| 2026-12-03T20:15 | EtoFEPkk | pumpswap | 71 | 3.2 |
| 2026-12-03T20:32 | 914MAq3g | pumpswap | 37 | 3.9 |
| 2026-12-03T20:34 | BJaZRzxS | pumpswap | 33 | 15.5 |
| 2026-12-03T20:43 | 6aCifSDa | pump-fun | 58 | 46.4 |
| 2026-12-03T20:50 | E1dPdxof | pumpswap | 64 | 16.6 |
| 2026-12-03T21:00 | BFRWY4J1 | stonkfun | 53 | 0.5 |
| 2026-12-03T21:02 | Atv6CDzE | pumpswap | 68 | 50.0 |
| 2026-12-03T21:32 | CiCe1aUy | pump-fun | 59 | 45.1 |
| 2026-12-03T21:35 | Czz6enMm | pump-fun | 55 | 47.8 |
| 2026-12-03T21:35 | 2BxfnjQr | pump-fun | 60 | 49.6 |
| 2026-12-03T21:42 | 8eUMLcui | pumpswap | 70 | 1.2 |
| 2026-12-03T21:59 | 8M8tJn1H | pumpswap | 73 | 6.2 |
| 2026-12-03T22:12 | EysphQHL | pumpswap | 29 | 23.3 |
| 2026-12-03T22:39 | BrYBZ8eQ | pump-fun | 58 | 48.6 |
| 2026-12-03T22:53 | 86YiUKtM | pumpswap | 58 | 13.3 |
| 2026-12-03T23:15 | CUNdrgXi | pumpswap | 55 | 43.6 |
| 2026-12-03T23:17 | 37ttpvRa | pump-fun | 62 | 48.4 |
| 2026-12-03T23:27 | H7QtwHDH | pump-fun | 55 | 50.4 |
| 2026-12-03T23:27 | GSqaU3Rt | pump-fun | 51 | 49.4 |
| 2026-12-04T00:05 | 5nZZ1zcn | pump-fun | 51 | 49.8 |
| 2026-12-04T00:14 | DFw6Xmes | pumpswap | 33 | 4.4 |
| 2026-12-04T00:22 | EEXeT4cj | pump-fun | 52 | 48.6 |
| 2026-12-04T00:46 | 997kwujw | pump-fun | 52 | 46.9 |
| 2026-12-04T00:54 | EDSmBY4t | pumpswap | 35 | 7.5 |
| 2026-12-04T00:56 | 94hmR55L | pump-fun | 51 | 44.3 |
| 2026-12-04T00:58 | 86KYDqs9 | pump-fun | 63 | 49.0 |
| 2026-12-04T00:59 | F29i1fHr | pumpswap | 60 | 9.2 |
| 2026-12-04T01:03 | G62gZWpr | pump-fun | 59 | 48.2 |
| 2026-12-04T01:12 | J2ZLKPgg | pumpswap | 54 | 50.1 |
| 2026-12-04T01:32 | DSYjJgjK | pumpswap | 55 | 13.6 |
| 2026-12-04T01:41 | F8ti6UQ8 | pump-fun | 53 | 48.6 |
| 2026-12-04T01:47 | EehwBQ5g | pump-fun | 56 | 48.8 |
| 2026-12-04T02:13 | HmiH98dQ | pump-fun | 53 | 44.9 |
| 2026-12-04T02:20 | EMvQpKvq | pumpswap | 35 | 4.3 |
| 2026-12-04T02:58 | 3qBDgLxj | pumpswap | 56 | 6.8 |
| 2026-12-04T03:04 | 6F2oiiRX | pumpswap | 59 | 16.2 |
| 2026-12-04T03:13 | EkCzpi8c | pumpswap | 34 | 24.2 |
| 2026-12-04T03:25 | 5M9wxAh8 | pump-fun | 56 | 48.9 |
| 2026-12-04T03:25 | DwwXNuv8 | pumpswap | 33 | 10.4 |
| 2026-12-04T03:30 | GyPwifEW | pumpswap | 37 | 5.5 |
| 2026-12-04T03:44 | DCShcLE3 | pump-fun | 65 | 48.7 |
| 2026-12-04T03:53 | 6eJeo8cR | pumpswap | 72 | 2.4 |
| 2026-12-04T03:57 | 6Zq3XRvr | pumpswap | 36 | 14.4 |
| 2026-12-04T03:59 | 5y2xA2Bt | pumpswap | 33 | 37.7 |
| 2026-12-04T04:05 | 62cVA821 | pump-fun | 65 | 47.2 |
| 2026-12-04T04:08 | CHYJZpxc | pump-fun | 53 | 49.4 |
| 2026-12-04T04:11 | 2qetqRk4 | pump-fun | 55 | 47.3 |
| 2026-12-04T04:25 | 5rBbVuEK | pumpswap | 37 | 1.7 |
| 2026-12-04T04:29 | 6s6KHqD5 | pump-fun | 62 | 41.6 |
| 2026-12-04T04:32 | E6N8od5j | pumpswap | 59 | 10.9 |
| 2026-12-04T04:33 | ARH9mx2o | pumpswap | 34 | 12.8 |
| 2026-12-04T04:50 | ECFR3GTt | pumpswap | 29 | 38.1 |
| 2026-12-04T06:00 | 9PfnMXJh | pump-fun | 56 | 49.2 |
| 2026-12-04T06:00 | D62dQhAy | pumpswap | 36 | 8.5 |
| 2026-12-04T06:26 | 9QGExCMV | pumpswap | 36 | 14.4 |
| 2026-12-04T06:27 | 94DwG6Hk | pump-fun | 54 | 49.4 |
| 2026-12-04T06:31 | C2d3sqkX | pumpswap | 61 | 15.3 |
| 2026-12-04T06:37 | GkMeBu93 | pump-fun | 51 | 49.3 |
| 2026-12-04T06:58 | 4cXLuVXD | pump-fun | 56 | 47.8 |
| 2026-12-04T06:59 | 5vXoWvGU | pumpswap | 65 | 11.4 |
| 2026-12-04T07:13 | TW2nT995 | pumpswap | 32 | 16.8 |
| 2026-12-04T07:19 | 8KoyqegP | pumpswap | 52 | 8.8 |
| 2026-12-04T07:26 | 5znnvRy2 | pumpswap | 57 | 21.3 |
| 2026-12-04T07:34 | 7EP4ruFB | pumpswap | 37 | 6.2 |
| 2026-12-04T08:03 | 2HA3sx5T | pump-fun | 55 | 49.3 |
| 2026-12-04T08:17 | 2DngZX7s | pump-fun | 51 | 44.4 |
| 2026-12-04T08:19 | CiAjsxZW | pumpswap | 34 | 16.7 |
| 2026-12-04T08:25 | B6GNjz8e | pumpswap | 58 | 8.2 |
| 2026-12-04T08:33 | C4gAGQZ2 | pumpswap | 35 | 9.2 |
| 2026-12-04T08:35 | 58oYLkJh | pumpswap | 60 | 7.8 |
| 2026-12-04T08:46 | GeiEwqTE | pump-fun | 72 | 47.9 |
| 2026-12-04T08:50 | Dy1hDex7 | pumpswap | 34 | 13.0 |
| 2026-12-04T09:25 | HVegAnte | pumpswap | 53 | 16.2 |
| 2026-12-04T10:14 | 7akxqVG6 | pumpswap | 57 | 13.1 |
| 2026-12-04T10:32 | 6AKMGwdT | pumpswap | 37 | 19.7 |
| 2026-12-04T10:34 | A5som8Lc | pump-fun | 53 | 48.5 |
| 2026-12-04T10:34 | 4piLqYNU | pump-fun | 50 | 49.5 |
| 2026-12-04T10:34 | 5wyNkiss | pump-fun | 55 | 45.8 |
| 2026-12-04T10:43 | D6Azo8cc | pump-fun | 55 | 49.6 |
| 2026-12-04T10:50 | CQrn74dH | pump-fun | 53 | 49.6 |
| 2026-12-04T11:15 | 4PpMV49R | pump-fun | 51 | 50.0 |
| 2026-12-04T11:24 | 33GnbnBm | pump-fun | 58 | 48.6 |
| 2026-12-04T11:33 | DHVnFztX | pumpswap | 34 | 13.5 |
| 2026-12-04T11:34 | HGXvM9dg | pumpswap | 36 | 17.5 |
| 2026-12-04T11:54 | qUs54Nbf | pumpswap | 54 | 0.5 |
| 2026-12-04T12:38 | 9jbhrhNT | pumpswap | 60 | 18.0 |
| 2026-12-04T12:45 | 5eE8UV8k | pumpswap | 33 | 18.6 |
| 2026-12-04T13:22 | 5zahpLJv | pumpswap | 33 | 18.0 |
| 2026-12-04T13:31 | 7PdF5FzL | pump-fun | 52 | 48.6 |
| 2026-12-04T13:34 | CLWSHsMs | pumpswap | 65 | 1.9 |
| 2026-12-04T13:38 | 2cb9hyVU | pump-fun | 58 | 47.5 |
| 2026-12-04T13:59 | DmgDiXeH | pumpswap | 71 | 2.3 |
| 2026-12-04T14:41 | DnTJHsuv | pumpswap | 61 | 2.3 |
| 2026-12-04T14:46 | 4wx4w9uc | pump-fun | 52 | 48.7 |
| 2026-12-04T15:36 | 6z2hXuCf | pumpswap | 58 | 11.1 |
| 2026-12-04T15:44 | 5HMrkre4 | pump-fun | 53 | 49.2 |
| 2026-12-04T16:57 | 31dy4ojt | pumpswap | 59 | 40.9 |
| 2026-12-04T17:01 | 61Mf37Fn | pumpswap | 37 | 11.3 |
| 2026-12-04T17:50 | GWka42ra | pump-fun | 56 | 49.6 |
| 2026-12-04T17:57 | DeMmyJA9 | pumpswap | 81 | 10.4 |
| 2026-12-04T18:04 | 5JfRNPhT | pumpswap | 34 | 11.1 |
| 2026-12-04T18:05 | 87WniMKo | pumpswap | 70 | 2.0 |
| 2026-12-04T18:18 | 27g1fqNo | pump-fun | 53 | 48.9 |
| 2026-12-04T18:18 | 7kaG65AM | pump-fun | 62 | 49.0 |
| 2026-12-04T18:23 | 3BUJ6exv | pumpswap | 57 | 7.2 |
| 2026-12-04T18:39 | 59PWaTVo | pump-fun | 53 | 49.6 |

## CoinGecko call budget

- Snapshots stored (one per CoinGecko fetch): 32952
- Active hours: 29.7; fetch rate: 1107.7/hour
- Projected fetches by 15 Dec 18:00 WIB at current rate: 316,772 of 500,000 Analyst calls

## Watchlist health (current)

- Tracked by kind: {'opp': 16, 'nursery': 30, 'watch': 7}
- Tracked pools whose latest reserve is under $500: 0

## Gate criteria

| Criterion | Result | Measured |
|---|---|---|
| Censored opportunity share under 30% | PASS | 7.1% |
| At least 10 labelled opportunity pools | PASS | 130 |
| Opportunity precision at least 50% | FAIL | 40.0% |
| Zero stale-baseline drain alerts | PASS | 0 |
| Migration-false drains under 50% of drain pools | PASS | 1.0% |

**Gate verdict: FAIL** (4/5 criteria). A FAIL names the specific defect to fix before the next gate; it is not a verdict on the hackathon entry itself.
