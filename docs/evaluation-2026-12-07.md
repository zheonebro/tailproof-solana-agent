# TailProof evaluation gate, 7 Dec 2026

- Generated: 2026-12-07T03:09:59.263215+00:00 (UTC) by `tools/evaluate_gate.py` (read-only, local data only)
- Database: `tailproof.db`; decisions evaluated: 125001 of 125476 stored; era filter: decisions at/after 2026-12-03T04:09:00+00:00
- Snapshot span: 2026-12-05T02:56:11.328414+00:00 to 2026-12-07T03:05:05.005265+00:00 (108021 snapshots)
- Active segments (gap > 30m splits): 1; active hours: 48.1
  - 2026-12-05T02:56:11.328414+00:00 .. 2026-12-07T03:05:05.005265+00:00

## Decision distribution

| Decision | Decisions | Unique pools | Alerts sent | With memo receipt |
|---|---:|---:|---:|---:|
| ALERT_OPPORTUNITY | 17304 | 213 | 876 | 874 |
| ALERT_RISK | 1438 | 1417 | 1425 | 1422 |
| WATCHLIST | 103191 | 3995 | 0 | 0 |
| IGNORE | 3068 | 2811 | 0 | 0 |

## ALERT_OPPORTUNITY outcomes (first alert per pool)

Labels from reserve samples after the first alert: SURVIVED60/30 = reserve at the 60/30-minute horizon at least 50% of alert reserve; DRAINED = reserve fell under 10% of alert reserve within 3 hours with no successor pool; MIGRATED = reserve collapsed but a same-token successor pool held at least $500; DECLINED = last sample inside 3 hours between 10% and 50%; CENSORED = no sample at least 30 minutes after the alert.

| First alert (UTC) | Pool | DEX | Score | Age m | Tx | Top10 % | Buy/Sell impact % | Reserve $ | Label |
|---|---|---|---:|---:|---:|---:|---|---:|---|
| 2026-12-03T04:09 | uGJxymSR Jellykit / SOL | pumpswap | 84 | 1222.4 | 596 | 18.6 | 0.03/2.08 | 70853.0 | DECLINED |
| 2026-12-03T04:09 | DTa2dU78 S-CLAUDIA / SOL | pumpswap | 97 | 159.2 | 19762 | 23.1 | 0.73/1.27 | 92427.0 | CENSORED |
| 2026-12-03T04:09 | FaPTECtY ishoespeed / SOL | pumpswap | 76 | 682.3 | 457 | 31.5 | 0.51/2.85 | 24247.0 | CENSORED |
| 2026-12-03T04:11 | 4a4WEZF5 TERMINUS / SPCXx | raydium | 76 | 433.9 | 3026 | 20.3 | 4.6/0.22 | 55640.0 | CENSORED |
| 2026-12-03T04:18 | CCkDRrgd Buffett / SOL | pumpswap | 93 | 10.1 | 1347 | 3.7 | 0.3/0.98 | 41523.0 | CENSORED |
| 2026-12-03T04:32 | AqRuLkzV Christmas / SOL | pumpswap | 92 | 11.0 | 1449 | 4.8 | 0.21/1.17 | 35928.0 | CENSORED |
| 2026-12-03T04:43 | 2E2jnDZX Omni / STONK | raydium | 75 | 318.1 | 1268 | 32.8 | 0.79/2.88 | 24001.0 | CENSORED |
| 2026-12-03T04:50 | BJf3BkCx Epstein / SOL | pumpswap | 82 | 10.1 | 763 | 13.2 | 1.01/1.41 | 15517.0 | CENSORED |
| 2026-12-03T04:54 | DB8cQZac GROKIA / SOL | pumpswap | 75 | 11.8 | 224 | 8.3 | 0.94/1.22 | 17465.0 | CENSORED |
| 2026-12-03T04:56 | 4nZAxpZk Gold / SOL | pumpswap | 76 | 10.3 | 183 | 1.9 | 0.7/1.65 | 15732.0 | CENSORED |
| 2026-12-03T04:56 | 4FkvS9Cc Warren / SOL | pumpswap | 80 | 10.4 | 2468 | 14.0 | 0.0/1.42 | 147522.0 | CENSORED |
| 2026-12-03T05:12 | 9Xnq81YN ONE / SOL | pumpswap | 78 | 10.1 | 2503 | 24.0 | 0.0/1.69 | 119072.0 | CENSORED |
| 2026-12-03T05:16 | 43gS1ZQJ MARS / SOL | pumpswap | 76 | 88.7 | 16849 | 20.3 | 1.84/0.47 | 62293.0 | CENSORED |
| 2026-12-03T05:16 | 5NebDRVV Christmas / SOL | pumpswap | 91 | 10.7 | 1334 | 5.5 | 0.54/0.83 | 35281.0 | CENSORED |
| 2026-12-03T05:23 | 5NwcAUVe TABHOARD / USDC | raydium | 80 | 10.3 | 119 | 10.1 | 1.42/1.1 | 13101.0 | CENSORED |
| 2026-12-03T05:23 | DDtrK6qT 巴菲特 / SOL | pumpswap | 90 | 10.6 | 1172 | 1.6 | 0.22/0.61 | 31199.0 | CENSORED |
| 2026-12-03T05:28 | 716UVP5Q PQC / SOL | pumpswap | 82 | 11.8 | 816 | 19.3 | 0.88/1.86 | 11952.0 | CENSORED |
| 2026-12-03T05:33 | Ab4buS89 BUFFVAULT / SOL | pumpswap | 76 | 88.7 | 8435 | 22.7 | 0.47/2.89 | 23311.0 | CENSORED |
| 2026-12-03T05:42 | 7eWsD38F UGOS / SOL | pumpswap | 90 | 11.7 | 1512 | 3.8 | 0.03/1.44 | 30881.0 | CENSORED |
| 2026-12-03T05:45 | 36ifJPY6 forma / SOL | meteora-dbc | 76 | 14.9 | 15 | 0.5 | 0.45/0.66 | 27665.0 | CENSORED |
| 2026-12-03T15:06 | ryQsNtFK PQC / SOL | pumpswap | 75 | 670.1 | 1950 | 28.8 | 0.29/2.62 | 34151.0 | CENSORED |
| 2026-12-03T15:32 | 7NzYfPf9 LEAN / JupSOL | meteora-damm-v2 | 76 | 31.5 | 32 | 32.2 | 2.33/1.43 | 66697.0 | CENSORED |
| 2026-12-03T16:00 | FynF2GxJ INUX / SOL | pumpswap | 81 | 30.2 | 6285 | 12.5 | 0.0/1.11 | 118976.0 | CENSORED |
| 2026-12-03T16:36 | EVaKtD79 Vague / SOL | pumpswap | 81 | 30.4 | 2128 | 6.9 | 0.0/None | 21642.0 | CENSORED |
| 2026-12-03T17:35 | C37MMGQG ACR / SOL | pumpswap | 91 | 30.9 | 35 | 20.7 | 0.0/0.81 | 3658086.0 | CENSORED |
| 2026-12-03T17:53 | 8KMrnLuo MARS / SOL | pumpswap | 76 | 62.2 | 781 | 9.8 | 0.69/0.92 | 25418.0 | CENSORED |
| 2026-12-03T17:55 | 9af7tFem JENSEN / SOL | pumpswap | 94 | 30.5 | 2220 | 12.9 | 0.53/0.6 | 48884.0 | CENSORED |
| 2026-12-03T18:00 | 2uXsNqPc QRL / SOL | pumpswap | 80 | 31.6 | 7292 | 16.0 | 0.0/1.67 | 120025.0 | CENSORED |
| 2026-12-03T18:00 | 92XHSCk9 CATE / SOL | pumpswap | 88 | 32.0 | 2018 | 5.2 | 0.28/1.43 | 24692.0 | CENSORED |
| 2026-12-03T18:43 | CUNdrgXi PASCAL / SOL | pumpswap | 79 | 30.2 | 7507 | 14.2 | 0.38/0.38 | 169171.0 | CENSORED |
| 2026-12-03T18:43 | 4cYRT1rm Xmas / SOL | pumpswap | 89 | 30.5 | 2214 | 12.5 | 1.77/0.0 | 40379.0 | CENSORED |
| 2026-12-03T18:47 | 5KWYQ2yK PQCAT / SOL | pumpswap | 92 | 31.0 | 3082 | 6.6 | 0.62/0.64 | 39613.0 | CENSORED |
| 2026-12-03T19:08 | DuFNc17M SPLPerp / SOL | pumpswap | 84 | 31.4 | 2177 | 22.2 | 0.98/0.92 | 19878.0 | CENSORED |
| 2026-12-03T19:25 | 33d8Y5em PQC Panic / SOL | pumpswap | 90 | 30.3 | 1938 | 8.6 | 1.49/0.0 | 41193.0 | CENSORED |
| 2026-12-03T19:28 | FH1mCWbt PQC / SOL | pumpswap | 75 | 31.2 | 421 | 7.4 | 0.62/1.25 | 20001.0 | CENSORED |
| 2026-12-03T19:28 | 8eALSrF8 $SUSDUCK / SOL | pumpswap | 77 | 31.5 | 2709 | 9.0 | 0.5/0.78 | 38089.0 | CENSORED |
| 2026-12-03T19:37 | BJaZRzxS SuperELON / SOL | pumpswap | 79 | 31.8 | 6611 | 10.4 | 0.0/1.43 | 123114.0 | CENSORED |
| 2026-12-03T20:13 | 7yFMtAif Buffett / SOL | pumpswap | 77 | 164.6 | 1854 | 5.4 | 0.05/1.15 | 44620.0 | CENSORED |
| 2026-12-03T20:28 | E1dPdxof Datacat / SOL | pumpswap | 83 | 30.5 | 986 | 15.8 | 0.32/1.34 | 24527.0 | CENSORED |
| 2026-12-03T20:28 | BESLzAtN INO / SOL | pumpswap | 88 | 31.0 | 1363 | 15.6 | 0.79/0.92 | 25180.0 | CENSORED |
| 2026-12-03T20:42 | 2i9BuxSh BUFFVAULT / SOL | pumpswap | 76 | 66.4 | 9649 | 30.3 | 0.64/2.76 | 23335.0 | CENSORED |
| 2026-12-03T21:13 | 67bzHdQJ JENSEN / SOL | pumpswap | 87 | 30.6 | 2378 | 10.0 | 1.54/0.0 | 40841.0 | CENSORED |
| 2026-12-03T21:18 | 9TT1YCrc Xmas Cat / SOL | pumpswap | 88 | 30.9 | 3110 | 7.8 | 2.43/0.0 | 32665.0 | CENSORED |
| 2026-12-03T21:26 | 9D9Cp2kH WEB / SOL | pumpswap | 89 | 30.9 | 3017 | 0.8 | 0.27/1.28 | 27160.0 | CENSORED |
| 2026-12-03T21:52 | 4TKzNPco SQI / SOL | pumpswap | 79 | 255.4 | 1379 | 45.5 | 0.68/2.63 | 25421.0 | SURVIVED60 |
| 2026-12-03T22:07 | 6X7U732E 呱呱🐸 / SOL | pumpswap | 79 | 30.1 | 2249 | 8.2 | 0.0/1.62 | 38115.0 | CENSORED |
| 2026-12-03T22:09 | HcnmUwDt QEPE / SOL | pumpswap | 98 | 116.8 | 19099 | 22.3 | 0.72/1.01 | 110288.0 | CENSORED |
| 2026-12-03T22:23 | 86YiUKtM MARS / SOL | pumpswap | 75 | 38.4 | 817 | 10.7 | 0.58/1.19 | 23345.0 | CENSORED |
| 2026-12-03T22:55 | 2311p3bG Vague / SOL | pumpswap | 84 | 30.2 | 2216 | 7.7 | 1.44/0.49 | 20545.0 | CENSORED |
| 2026-12-03T22:57 | 4FzPvKnU ACR / SOL | pumpswap | 84 | 32.1 | 13 | 20.7 | 0.0/1.76 | 1569618.0 | CENSORED |
| 2026-12-03T22:59 | EQXXZ3x8 蚁巢 / SOL | pumpswap | 93 | 31.4 | 3079 | 9.5 | 0.45/0.81 | 41363.0 | CENSORED |
| 2026-12-03T23:09 | ACWmSHyW PQC Panic / SOL | pumpswap | 89 | 32.0 | 1993 | 8.1 | 1.83/0.28 | 40042.0 | CENSORED |
| 2026-12-03T23:09 | 7ieWfytK USFF / SOL | pumpswap | 87 | 30.1 | 17 | 0.3 | 0.04/0.6 | 701622.0 | CENSORED |
| 2026-12-03T23:22 | 3qAj7shF Democat / SOL | pumpswap | 91 | 31.4 | 3038 | 8.8 | 0.42/0.96 | 34540.0 | CENSORED |
| 2026-12-03T23:28 | DFw6Xmes QRL / SOL | pumpswap | 79 | 30.5 | 7610 | 19.8 | 0.0/1.93 | 109383.0 | CENSORED |
| 2026-12-03T23:36 | B5jfY3wd ACR / SOL | pumpswap | 79 | 32.3 | 7796 | 11.2 | 0.0/1.35 | 123857.0 | CENSORED |
| 2026-12-04T00:11 | 57iNCjmK BUFFVAULT / SOL | pumpswap | 79 | 66.9 | 8129 | 31.3 | 0.62/2.98 | 20419.0 | CENSORED |
| 2026-12-04T00:11 | jPwesvdW Democat / SOL | pumpswap | 92 | 31.8 | 2910 | 6.9 | 0.61/0.74 | 36144.0 | CENSORED |
| 2026-12-04T00:11 | 5Kid6Vat TERMINUS / SOL | pumpswap | 94 | 31.4 | 2483 | 10.6 | 0.21/0.98 | 47002.0 | CENSORED |
| 2026-12-04T00:20 | 8P3j8nWH OPCAT / WBTC | pumpswap | 75 | 180.7 | 2086 | 36.8 | 0.74/0.15 | 40465.0 | DECLINED |
| 2026-12-04T00:30 | GyPwifEW QI / SOL | pumpswap | 80 | 30.3 | 7114 | 14.5 | 0.0/1.45 | 135634.0 | CENSORED |
| 2026-12-04T00:35 | EkCzpi8c QRL / SOL | pumpswap | 79 | 31.3 | 7913 | 14.6 | 0.0/1.22 | 136639.0 | CENSORED |
| 2026-12-04T00:37 | J2ZLKPgg VAULT / SOL | pumpswap | 80 | 30.7 | 6278 | 7.4 | 0.0/1.56 | 109662.0 | CENSORED |
| 2026-12-04T00:42 | F29i1fHr VAULT / SOL | pumpswap | 78 | 32.5 | 5725 | 8.7 | 0.0/1.25 | 85602.0 | CENSORED |
| 2026-12-04T00:44 | DwwXNuv8 QRL / SOL | pumpswap | 77 | 30.0 | 7983 | 22.4 | 0.0/1.62 | 104455.0 | CENSORED |
| 2026-12-04T00:51 | 3XmVEeNA QI / SOL | raydium-clmm | 94 | 30.5 | 772 | 18.8 | 0.26/0.3 | 51301.0 | CENSORED |
| 2026-12-04T00:52 | EzmChLvK JENSEN / SOL | pumpswap | 92 | 30.6 | 2357 | 9.7 | 0.62/0.56 | 46514.0 | CENSORED |
| 2026-12-04T00:54 | Cnm4Gxed ASI / SOL | pumpswap | 94 | 30.3 | 2900 | 8.5 | 0.17/0.99 | 48352.0 | CENSORED |
| 2026-12-04T00:57 | 89kx8H48 Christmas / SOL | pumpswap | 94 | 32.5 | 2240 | 11.0 | 0.5/0.63 | 52454.0 | CENSORED |
| 2026-12-04T01:21 | 4r412oL2 QI / SOL | pumpswap | 93 | 31.2 | 2241 | 12.0 | 0.62/0.53 | 48158.0 | CENSORED |
| 2026-12-04T01:36 | FEeCaowC OPCAT / SOL | pumpswap | 94 | 31.0 | 2239 | 12.6 | 0.84/0.31 | 49489.0 | CENSORED |
| 2026-12-04T01:51 | 5aRi4Z79 USPR / SOL | pumpswap | 90 | 30.8 | 3795 | 0.6 | 0.22/0.45 | 422530.0 | CENSORED |
| 2026-12-04T01:51 | 2G67ZhuX 中本聪 / SOL | pumpswap | 96 | 31.1 | 2928 | 19.9 | 0.36/0.65 | 65227.0 | CENSORED |
| 2026-12-04T02:56 | 3qBDgLxj Santa dog / SOL | pumpswap | 84 | 32.2 | 2417 | 11.5 | 0.74/None | 41437.0 | CENSORED |
| 2026-12-04T02:58 | 5rBbVuEK Jordglob / SOL | pumpswap | 100 | 31.8 | 4727 | 6.9 | 0.33/0.81 | 147745.0 | CENSORED |
| 2026-12-04T03:37 | E6N8od5j Jordglob / SOL | pumpswap | 78 | 30.3 | 9438 | 12.8 | 0.0/1.76 | 96770.0 | CENSORED |
| 2026-12-04T03:39 | 5y2xA2Bt 后量子解密 / SOL | pumpswap | 82 | 32.8 | 2898 | 27.2 | 0.0/None | 30739.0 | CENSORED |
| 2026-12-04T03:43 | 8YTSND1f QI / SOL | pumpswap | 81 | 30.8 | 6408 | 10.8 | 0.0/1.04 | 132640.0 | CENSORED |
| 2026-12-04T03:45 | DeMmyJA9 VIDA / SOL | pumpswap | 84 | 31.3 | 15 | 10.5 | 1.2/0.0 | 148346.0 | CENSORED |
| 2026-12-04T03:47 | 7UppXDYp QRL / SOL | pumpswap | 80 | 31.2 | 7507 | 15.5 | 0.0/1.6 | 119893.0 | CENSORED |
| 2026-12-04T04:04 | B5N96Kdv Struggle / SOL | pumpswap | 92 | 30.3 | 2244 | 11.5 | 0.32/0.9 | 43273.0 | CENSORED |
| 2026-12-04T04:06 | ARH9mx2o Jordglob / SOL | pumpswap | 78 | 31.2 | 8221 | 12.5 | 0.0/1.53 | 100807.0 | CENSORED |
| 2026-12-04T04:11 | BW6QDjTJ QI / SOL | pumpswap | 93 | 97.8 | 12939 | 25.3 | 0.51/1.35 | 100925.0 | SURVIVED60 |
| 2026-12-04T04:20 | 385gBW8D MARS / SOL | pumpswap | 80 | 30.1 | 680 | 11.0 | 0.25/1.19 | 31989.0 | CENSORED |
| 2026-12-04T04:58 | D62dQhAy SQI / SOL | pumpswap | 80 | 30.8 | 7419 | 15.1 | 0.0/1.65 | 117906.0 | CENSORED |
| 2026-12-04T05:24 | 4KZ7d2Gs MARS / SOL | pumpswap | 78 | 33.7 | 716 | 11.4 | 0.0/1.5 | 29755.0 | CENSORED |
| 2026-12-04T05:27 | HoUrZaqP MINECRAFT2 / SOL | pumpswap | 76 | 33.6 | 462 | 11.8 | 0.75/1.07 | 21285.0 | CENSORED |
| 2026-12-04T05:59 | 58oYLkJh FSD / SOL | pumpswap | 77 | 30.4 | 7648 | 21.7 | 0.0/1.51 | 125046.0 | CENSORED |
| 2026-12-04T06:00 | C7UaS1vn Emmy / SOL | pumpswap | 92 | 134.1 | 14565 | 20.8 | 1.86/1.15 | 87022.0 | CENSORED |
| 2026-12-04T06:13 | 8sp3EXPQ Santa dog / SOL | pumpswap | 90 | 30.2 | 2336 | 14.6 | 0.88/0.37 | 40780.0 | CENSORED |
| 2026-12-04T06:26 | G3mZNgno Datacat / SOL | pumpswap | 88 | 30.9 | 2279 | 7.9 | 0.6/1.12 | 23430.0 | CENSORED |
| 2026-12-04T06:31 | 5vXoWvGU 10 / SOL | pumpswap | 94 | 31.0 | 3194 | 8.5 | 0.0/1.3 | 49622.0 | CENSORED |
| 2026-12-04T06:45 | 5znnvRy2 Cyberdiner / SOL | pumpswap | 79 | 31.7 | 6629 | 15.9 | 0.0/1.27 | 134741.0 | CENSORED |
| 2026-12-04T06:49 | 9vJMnJXh WIENER / SOL | pumpswap | 77 | 30.4 | 2368 | 8.7 | 0.19/1.15 | 36243.0 | CENSORED |
| 2026-12-04T07:02 | EsghL3sR Jordglob / SOL | pumpswap | 76 | 357.4 | 1957 | 30.5 | 0.51/2.95 | 23515.0 | CENSORED |
| 2026-12-04T07:24 | B6GNjz8e ELON / SOL | pumpswap | 79 | 30.3 | 7669 | 13.0 | 0.0/1.66 | 102731.0 | CENSORED |
| 2026-12-04T07:26 | 2EMkvytH q/acc / SOL | pumpswap | 75 | 1425.8 | 480 | 38.6 | 0.7/2.89 | 20234.0 | CENSORED |
| 2026-12-04T07:31 | C4gAGQZ2 毒うさ / SOL | pumpswap | 80 | 31.4 | 7494 | 12.5 | 0.0/0.98 | 149925.0 | CENSORED |
| 2026-12-04T07:34 | M8FmsUgD GORP / SOL | pumpswap | 89 | 30.1 | 2261 | 9.3 | 1.63/0.45 | 44796.0 | CENSORED |
| 2026-12-04T07:54 | GywQGfs4 ICE / SOL | pumpswap | 78 | 32.7 | 3315 | 5.5 | 0.6/0.79 | 32705.0 | CENSORED |
| 2026-12-04T08:35 | Dy1hDex7 Jesus / SOL | pumpswap | 75 | 30.3 | 7356 | 12.1 | 1.42/0.0 | 99257.0 | CENSORED |
| 2026-12-04T08:54 | GFnsAfKf Democat / SOL | pumpswap | 92 | 30.3 | 3067 | 15.0 | 0.68/0.65 | 36786.0 | CENSORED |
| 2026-12-04T09:25 | WRri2t4v Datacat / SOL | pumpswap | 87 | 31.0 | 2354 | 7.5 | 0.86/0.95 | 21319.0 | CENSORED |
| 2026-12-04T09:34 | qUs54Nbf EVAA / SOL | pumpswap | 77 | 30.7 | 18 | 0.0 | 0.89/0.96 | 21166.0 | CENSORED |
| 2026-12-04T09:56 | 6QBZTrQj Jesus / SOL | pumpswap | 80 | 263.5 | 3284 | 27.8 | 0.0/2.51 | 47356.0 | SURVIVED60 |
| 2026-12-04T10:08 | 82wbVKvT Jesus / SOL | pumpswap | 90 | 30.3 | 2286 | 10.3 | 0.47/0.8 | 38160.0 | CENSORED |
| 2026-12-04T10:29 | 92jUUmiJ MINECRAFT2 / SOL | pumpswap | 77 | 41.1 | 561 | 13.0 | 0.41/1.21 | 25756.0 | CENSORED |
| 2026-12-04T10:42 | 8RQ4iPMS ELON / SOL | pumpswap | 75 | 64.2 | 727 | 13.7 | 0.43/1.08 | 29063.0 | CENSORED |
| 2026-12-04T10:51 | AKwc3WHg Datacat / SOL | pumpswap | 87 | 30.8 | 2248 | 7.6 | 0.42/1.51 | 19990.0 | CENSORED |
| 2026-12-04T11:11 | 2rQs5GVs Galactic / SOL | pumpswap | 91 | 30.7 | 3236 | 4.3 | 0.54/0.81 | 34953.0 | CENSORED |
| 2026-12-04T11:16 | DHVnFztX Pois / SOL | pumpswap | 78 | 31.8 | 8494 | 12.0 | 0.0/1.38 | 100718.0 | CENSORED |
| 2026-12-04T11:44 | Frnsd31j ICE / SOL | pumpswap | 90 | 30.1 | 3276 | 12.3 | 1.16/0.02 | 45730.0 | CENSORED |
| 2026-12-04T11:44 | 6z2hXuCf Gold / SOL | pumpswap | 79 | 30.5 | 7551 | 10.6 | 0.34/0.53 | 98600.0 | CENSORED |
| 2026-12-04T12:01 | 812uLfFp Kibo / SOL | pumpswap | 75 | 57.4 | 994 | 10.6 | 0.8/0.78 | 26819.0 | CENSORED |
| 2026-12-04T12:01 | Dehb2kyS Democat / SOL | pumpswap | 92 | 31.2 | 2978 | 19.3 | 0.68/0.54 | 40188.0 | CENSORED |
| 2026-12-04T12:03 | 9jbhrhNT G0TF / SOL | pumpswap | 78 | 30.5 | 7200 | 21.6 | 0.0/1.37 | 124256.0 | CENSORED |
| 2026-12-04T12:16 | 44yy949s Lucy / SOL | pumpswap | 76 | 35.2 | 481 | 12.6 | 0.62/1.19 | 21246.0 | CENSORED |
| 2026-12-04T12:36 | CLWSHsMs EVAA / SOL | pumpswap | 75 | 30.2 | 16 | 0.0 | 0.39/1.44 | 21226.0 | CENSORED |
| 2026-12-04T13:19 | FiTuQCCo G0TF / SOL | pumpswap | 85 | 31.0 | 33 | 3.7 | 1.92/0.37 | 61694.0 | SURVIVED60 |
| 2026-12-04T13:19 | 8ybk9Vgv Suzy / SOL | pumpswap | 79 | 31.1 | 9470 | 11.1 | 0.0/0.88 | 112571.0 | CENSORED |
| 2026-12-04T13:22 | 3xac2nwR Datacat / SOL | pumpswap | 88 | 32.8 | 2398 | 11.7 | 0.12/1.59 | 22681.0 | CENSORED |
| 2026-12-04T14:02 | GSGJeEDr Musk / SOL | pumpswap | 92 | 33.1 | 2264 | 12.9 | 0.27/0.94 | 41545.0 | CENSORED |
| 2026-12-04T15:20 | DSBoR9gM Lucy / SOL | pumpswap | 76 | 38.0 | 1178 | 25.9 | 0.77/1.06 | 20685.0 | CENSORED |
| 2026-12-04T15:25 | 45A3CRYZ JENSEN / SOL | pumpswap | 90 | 30.9 | 2304 | 10.2 | 0.17/1.08 | 37271.0 | CENSORED |
| 2026-12-04T15:56 | ADEPXsqg G0TF / SOL | pumpswap | 80 | 30.9 | 8365 | 17.6 | 0.0/1.27 | 108919.0 | CENSORED |
| 2026-12-04T16:11 | 5JfRNPhT VAULT / SOL | pumpswap | 79 | 31.0 | 8555 | 14.4 | 0.25/0.5 | 162409.0 | CENSORED |
| 2026-12-04T16:29 | 6NUqcmKX Suzy / SOL | pumpswap | 76 | 30.5 | 2342 | 9.1 | 0.18/1.23 | 30604.0 | CENSORED |
| 2026-12-04T16:31 | HnEZVYBZ Democat / SOL | pumpswap | 90 | 31.2 | 2977 | 7.3 | 0.82/0.59 | 29308.0 | CENSORED |
| 2026-12-04T16:40 | 45GnQMPa 黄仁勋 / SOL | pumpswap | 91 | 32.2 | 2279 | 10.6 | 0.41/0.82 | 40262.0 | CENSORED |
| 2026-12-04T16:50 | 8E9B4aBo QI / SOL | pumpswap | 92 | 30.8 | 2323 | 11.5 | 0.82/0.74 | 48535.0 | CENSORED |
| 2026-12-04T16:50 | 5PnciLqd Musk / SOL | pumpswap | 92 | 30.9 | 2255 | 12.4 | 0.18/1.01 | 42785.0 | SURVIVED60 |
| 2026-12-04T17:03 | DfPMZWui Quantum AI / SOL | pumpswap | 89 | 30.2 | 2317 | 7.5 | 0.67/0.82 | 27630.0 | CENSORED |
| 2026-12-04T17:15 | AzzUMker OFFCUT / SOL | pumpswap | 76 | 30.8 | 2391 | 10.8 | 0.72/0.71 | 30948.0 | CENSORED |
| 2026-12-04T17:31 | 8J8PNi7n Suzy / SOL | pumpswap | 76 | 300.2 | 2131 | 21.6 | 0.87/1.75 | 38869.0 | SURVIVED60 |
| 2026-12-04T17:43 | 4zV71kA8 Musk / SOL | pumpswap | 92 | 31.0 | 2266 | 11.6 | 0.3/0.91 | 41352.0 | CENSORED |
| 2026-12-04T17:45 | Bk9SuH2q CLAUDIA / SOL | pumpswap | 76 | 33.0 | 451 | 11.8 | 0.42/1.43 | 20355.0 | CENSORED |
| 2026-12-04T17:52 | 3BUJ6exv PQC / SOL | pumpswap | 75 | 34.1 | 429 | 5.8 | 0.0/1.55 | 23958.0 | CENSORED |
| 2026-12-04T18:13 | 5Mxvorfq QRL / SOL | pumpswap | 92 | 30.2 | 2923 | 8.8 | 0.33/0.93 | 36854.0 | CENSORED |
| 2026-12-04T18:20 | BKFBu5qC ACR / SOL | pumpswap | 82 | 30.0 | 2303 | 0.1 | 0.22/0.4 | 1636054.0 | SURVIVED60 |
| 2026-12-04T18:20 | FkPAJitv Gold / SOL | pumpswap | 84 | 30.3 | 2645 | 4.9 | 1.52/0.21 | 21438.0 | CENSORED |
| 2026-12-04T18:45 | uWAUoGW8 G0TF / SOL | pumpswap | 81 | 30.2 | 6380 | 17.4 | 0.0/1.77 | 99470.0 | CENSORED |
| 2026-12-04T18:47 | DKiz4SEN RED Friday / SOL | pumpswap | 80 | 31.6 | 2346 | 11.5 | 0.72/0.91 | 47058.0 | CENSORED |
| 2026-12-04T21:51 | 6F1qfeSH NOF / SOL | pumpswap | 80 | 30.3 | 6144 | 16.8 | 0.0/1.33 | 95534.0 | CENSORED |
| 2026-12-04T22:34 | 2UqiWUH9 G0TF / SOL | pumpswap | 80 | 30.9 | 7359 | 15.5 | 0.0/1.45 | 120360.0 | CENSORED |
| 2026-12-05T00:04 | 816f29Z4 ACR / SOL | meteora-dbc | 78 | 31.3 | 13 | 49.7 | 0.0/0.66 | 1010581.0 | CENSORED |
| 2026-12-05T00:26 | 49WkfviA FLOAT / SOL | pumpswap | 78 | 122.6 | 1526 | 36.0 | 0.23/0.93 | 39040.0 | CENSORED |
| 2026-12-05T01:02 | 5pmFnrMs QRL / SOL | pumpswap | 79 | 30.6 | 6336 | 16.1 | 0.0/2.07 | 95309.0 | SURVIVED60 |
| 2026-12-05T01:38 | HDdRBMyV P=NIS / SOL | pumpswap | 75 | 63.0 | 72472 | 19.6 | 0.0/0.0 | 73100.0 | SURVIVED60 |
| 2026-12-05T03:14 | A6krqhJ5 QRL / SOL | pumpswap | 80 | 30.9 | 6993 | 15.3 | 0.0/0.95 | 109408.0 | SURVIVED30 |
| 2026-12-05T03:21 | 2Lf1qBYY Rings / SOL | pumpswap | 80 | 55.6 | 7244 | 15.2 | 0.0/0.82 | 131171.0 | SURVIVED60 |
| 2026-12-05T04:17 | ByULCyf6 QNTA / SOL | pumpswap | 78 | 30.2 | 7302 | 22.5 | 0.0/1.41 | 106727.0 | SURVIVED30 |
| 2026-12-05T04:52 | CM7YWk2A GANG / SOL | pumpswap | 83 | 68.9 | 2411 | 34.7 | 0.6/0.46 | 52039.0 | CENSORED |
| 2026-12-05T05:37 | FWvHazr3 ACR / SOL | pumpswap | 78 | 30.3 | 7153 | 21.4 | 0.14/0.68 | 107724.0 | SURVIVED60 |
| 2026-12-05T07:04 | 2RSfpku7 QBTC / SOL | pumpswap | 82 | 208.6 | 11389 | 27.9 | 0.82/0.31 | 58368.0 | SURVIVED60 |
| 2026-12-05T09:18 | AdcyR6ZA QRL / SOL | pumpswap | 79 | 30.8 | 6562 | 15.6 | 0.0/1.82 | 99708.0 | SURVIVED60 |
| 2026-12-05T11:20 | 3wVQ5GgK Democat / SOL | pumpswap | 75 | 58.5 | 3687 | 17.9 | 0.21/1.3 | 23216.0 | DRAINED |
| 2026-12-05T11:27 | 2cuyZcga PATOSHI / SOL | pumpswap | 78 | 30.1 | 7370 | 20.6 | 0.0/1.14 | 120063.0 | DRAINED |
| 2026-12-05T12:41 | F7fbZ9JL Jesus / SOL | pumpswap | 76 | 81.7 | 1384 | 28.8 | 0.75/0.5 | 36455.0 | CENSORED |
| 2026-12-05T13:53 | Cwx3JxNH NOF / SOL | pumpswap | 80 | 30.2 | 6506 | 17.2 | 0.0/1.92 | 83603.0 | DRAINED |
| 2026-12-05T13:54 | GSt6whq4 CATE / SOL | pumpswap | 79 | 31.7 | 8909 | 16.1 | 0.0/1.01 | 92026.0 | SURVIVED60 |
| 2026-12-05T14:05 | 3rP8heLX QI / SOL | pumpswap | 78 | 30.5 | 3726 | 16.3 | 0.0/1.14 | 107466.0 | SURVIVED60 |
| 2026-12-05T14:24 | 7us8wsdy 988 / SOL | pumpswap | 75 | 40.9 | 1120 | 17.9 | 0.99/0.8 | 18325.0 | SURVIVED30 |
| 2026-12-05T15:31 | 9nkbz8cX NO / SOL | pumpswap | 78 | 65.3 | 1625 | 33.3 | 0.0/1.35 | 42356.0 | SURVIVED60 |
| 2026-12-05T15:48 | 2kL8RRTo FEPE / SOL | pumpswap | 77 | 1351.4 | 791 | 49.2 | 1.52/1.02 | 31234.0 | SURVIVED60 |
| 2026-12-05T16:26 | HBr2Cn1q $SUSDUCK / SOL | pumpswap | 89 | 53.1 | 3177 | 15.2 | 0.0/1.17 | 48267.0 | DRAINED |
| 2026-12-05T16:32 | FfCaZUrz USAID / SOL | pumpswap | 78 | 55.6 | 11127 | 16.2 | 0.0/1.31 | 119055.0 | CENSORED |
| 2026-12-05T17:18 | 2hEL6YST P=U55Y / SOL | pumpswap | 76 | 53.0 | 2763 | 20.9 | 2.28/0.18 | 44065.0 | SURVIVED60 |
| 2026-12-05T17:33 | 3AwGuqop GANG / SOL | pumpswap | 77 | 42.0 | 3334 | 15.1 | 0.81/0.42 | 29172.0 | DRAINED |
| 2026-12-05T18:22 | FxpwNmYe STEADY / SOL | pumpswap | 80 | 30.6 | 6192 | 16.9 | 0.0/1.44 | 87335.0 | DRAINED |
| 2026-12-05T20:31 | DnG7tHqu $SUSDUCK / SOL | pumpswap | 88 | 55.8 | 3327 | 15.7 | 0.66/0.4 | 48727.0 | DRAINED |
| 2026-12-05T21:08 | oKcFrMA7 ACR / SOL | pumpswap | 80 | 43.7 | 7907 | 16.4 | 0.0/1.26 | 114275.0 | CENSORED |
| 2026-12-05T21:42 | 3QEjh8vM MEMESTONK / SOL | pumpswap | 76 | 42.7 | 17624 | 29.3 | 0.85/1.14 | 69599.0 | SURVIVED60 |
| 2026-12-05T22:02 | Cx5rq6FX Green cat / SOL | pumpswap | 76 | 44.1 | 3574 | 18.3 | 1.12/0.12 | 35991.0 | DRAINED |
| 2026-12-05T22:35 | HqPHTLhC Quantum AI / SOL | pumpswap | 79 | 54.2 | 3876 | 16.6 | 0.13/1.11 | 35462.0 | DRAINED |
| 2026-12-05T22:58 | BLdimHFd ACR / SOL | pumpswap | 80 | 30.0 | 6235 | 17.2 | 0.0/1.77 | 90292.0 | DRAINED |
| 2026-12-05T23:01 | 5ZR37chq P=NIS / SOL | pumpswap | 78 | 31.1 | 8078 | 18.4 | 0.0/1.91 | 94401.0 | DRAINED |
| 2026-12-05T23:58 | AnrsZsvG Blep / SOL | pumpswap | 75 | 427.6 | 769 | 32.0 | 0.77/2.53 | 19880.0 | SURVIVED60 |
| 2026-12-06T02:08 | 6kRGSUwP Quantum AI / SOL | pumpswap | 75 | 51.8 | 3579 | 20.0 | 0.62/0.67 | 29472.0 | DRAINED |
| 2026-12-06T02:35 | BYybjxtr MOGMAS / SOL | pumpswap | 79 | 30.9 | 8351 | 17.0 | 0.0/1.73 | 98065.0 | DRAINED |
| 2026-12-06T04:02 | 9R4empFu guy / SOL | pumpswap | 80 | 36.7 | 5640 | 19.5 | 0.0/0.9 | 115862.0 | DRAINED |
| 2026-12-06T04:14 | GKNby9NV Democat / SOL | pumpswap | 76 | 33.7 | 3275 | 15.7 | 0.0/0.5 | 25461.0 | SURVIVED30 |
| 2026-12-06T04:35 | DnMuuKAZ QRL / SOL | pumpswap | 78 | 41.0 | 3498 | 15.7 | 0.64/1.29 | 31604.0 | CENSORED |
| 2026-12-06T04:56 | Gk8KsJ73 QST / SOL | pumpswap | 78 | 30.9 | 7727 | 21.9 | 0.0/1.65 | 111743.0 | CENSORED |
| 2026-12-06T05:03 | 3m42M6hC Dog / SOL | pumpswap | 80 | 32.9 | 5038 | 18.2 | 0.0/1.33 | 111295.0 | DRAINED |
| 2026-12-06T06:13 | Hwyomjx4 Quantum AI / SOL | pumpswap | 75 | 36.5 | 3400 | 21.6 | 0.68/2.3 | 28430.0 | SURVIVED30 |
| 2026-12-06T06:58 | 5fQaMNMb qrBTC / SOL | pumpswap | 76 | 227.6 | 18755 | 24.8 | 2.14/0.15 | 56080.0 | SURVIVED60 |
| 2026-12-06T07:14 | 3GTU9oQm QRL / SOL | pumpswap | 80 | 30.6 | 7389 | 15.4 | 0.0/1.18 | 101829.0 | SURVIVED60 |
| 2026-12-06T07:27 | 5Cj2DQnX ACR / SOL | pumpswap | 78 | 30.3 | 7208 | 22.3 | 0.0/1.45 | 109572.0 | DRAINED |
| 2026-12-06T08:10 | 4yqpZyTs Quantum AI / SOL | pumpswap | 77 | 50.7 | 3891 | 25.8 | 0.37/0.9 | 34700.0 | CENSORED |
| 2026-12-06T08:25 | Gc2d77RZ Datacat / SOL | pumpswap | 75 | 34.4 | 1038 | 39.9 | 0.0/1.78 | 29212.0 | SURVIVED30 |
| 2026-12-06T08:49 | BpMcR8Kd btc Danger / SOL | pumpswap | 80 | 32.8 | 4999 | 19.3 | 0.0/1.24 | 113827.0 | DRAINED |
| 2026-12-06T09:45 | 8S87FDn8 PMC / SOL | pumpswap | 88 | 342.1 | 18377 | 20.7 | 0.88/1.47 | 51828.0 | SURVIVED60 |
| 2026-12-06T10:33 | 2AmNoWEh Colossus 2 / SOL | pumpswap | 79 | 31.1 | 5799 | 15.3 | 0.0/1.09 | 114301.0 | DRAINED |
| 2026-12-06T12:41 | Bqnv9YGM Colossus 2 / SOL | pumpswap | 79 | 38.6 | 7039 | 15.8 | 0.0/0.92 | 120258.0 | CENSORED |
| 2026-12-06T13:39 | Hf5xzhLU QRL / SOL | pumpswap | 80 | 30.8 | 6904 | 16.7 | 0.0/1.91 | 105181.0 | SURVIVED60 |
| 2026-12-06T14:52 | AUehrmuC FIGHT / SOL | pumpswap | 80 | 32.5 | 5185 | 16.2 | 0.0/1.09 | 125657.0 | SURVIVED60 |
| 2026-12-06T15:51 | 2SsqUyn6 Blip / WBTC | pumpswap | 76 | 204.6 | 5326 | 23.5 | 0.01/2.94 | 58876.0 | SURVIVED60 |
| 2026-12-06T16:27 | A2f8cNCS Blip / SOL | meteora | 77 | 211.5 | 277 | 21.4 | 0.91/1.86 | 23365.0 | SURVIVED60 |
| 2026-12-06T16:34 | 7vtW6noZ Blip / SOL | pumpswap | 80 | 30.6 | 6188 | 15.3 | 0.0/1.67 | 95776.0 | DRAINED |
| 2026-12-06T17:06 | 5GgUA8FE TEST / SOL | pumpswap | 75 | 864.7 | 904 | 31.7 | 0.65/2.38 | 28888.0 | SURVIVED60 |
| 2026-12-06T18:02 | A3BXHzvt MINT / SOL | raydium | 76 | 425.7 | 1405 | 34.0 | 0.97/2.42 | 28396.0 | SURVIVED60 |
| 2026-12-06T18:38 | FMWtE6yV ACR / SOL | pumpswap | 75 | 31.8 | 7015 | 25.7 | 0.06/0.75 | 65884.0 | SURVIVED60 |
| 2026-12-06T18:39 | DxPNdhCk SI / SOL | pumpswap | 77 | 31.0 | 5247 | 24.0 | 0.08/0.75 | 77495.0 | SURVIVED60 |
| 2026-12-06T21:32 | DPZE4nCe QRL / SOL | pumpswap | 76 | 30.8 | 7301 | 23.0 | 0.24/1.81 | 83814.0 | DRAINED |
| 2026-12-06T22:26 | 8XCYgR5x QBTC / SOL | pumpswap | 76 | 339.2 | 512 | 34.7 | 1.24/1.84 | 25734.0 | SURVIVED60 |
| 2026-12-07T00:49 | 9xCXtPje ARC / SOL | pumpswap | 80 | 68.4 | 3326 | 15.1 | 0.14/0.97 | 48348.0 | DRAINED |
| 2026-12-07T01:52 | BWHNdMnd CATE / SOL | pumpswap | 75 | 137.3 | 1337 | 28.4 | 0.55/0.62 | 41504.0 | SURVIVED60 |
| 2026-12-07T02:11 | 4vvTL94e QRL / SOL | pumpswap | 79 | 47.4 | 13536 | 16.1 | 0.3/0.43 | 174988.0 | SURVIVED30 |
| 2026-12-07T02:30 | AqkieM2x ACR / SOL | pumpswap | 78 | 30.0 | 7240 | 24.0 | 0.0/1.52 | 108907.0 | CENSORED |
| 2026-12-07T02:31 | APdpFarT GOTF / SOL | pumpswap | 89 | 30.3 | 23 | 20.7 | 0.95/0.0 | 203310.0 | SURVIVED30 |
| 2026-12-07T02:33 | 36vBGSKR VIND / SOL | pumpswap | 78 | 87.0 | 1325 | 34.5 | 0.27/0.83 | 49069.0 | DRAINED |
| 2026-12-07T02:43 | 4jMyuPXz PumpFrog / SOL | pumpswap | 75 | 31.9 | 12546 | 23.2 | 0.78/1.33 | 73021.0 | CENSORED |
| 2026-12-07T02:48 | bFFhKc4d LAURA / SOL | pumpswap | 86 | 122.8 | 6894 | 21.0 | 1.34/0.0 | 149535.0 | CENSORED |

- Label counts: {'DECLINED': 2, 'CENSORED': 148, 'SURVIVED60': 33, 'SURVIVED30': 8, 'DRAINED': 22}
- Labelled pools: 65; precision (survived or migrated-alive / labelled): 63.1%
- Censored share: 69.5% of 213 opportunity pools

### Score calibration (first-alert score vs label)

| Score bucket | Pools | Survived | Migrated | Drained | Declined | Censored |
|---|---:|---:|---:|---:|---:|---:|
| 75-79 | 127 | 34 | 0 | 18 | 1 | 74 |
| 80-84 | 25 | 3 | 0 | 2 | 1 | 19 |
| 85-89 | 22 | 2 | 0 | 2 | 0 | 18 |
| 90-100 | 39 | 2 | 0 | 0 | 0 | 37 |

### Eras (first alert: age gate 10m / age gate 30m / frenzy gates)

| Era | Pools | Labelled | Survived | Migrated alive | Drained | Declined | Censored | Precision |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| age gate 10m (< 2026-12-03T14:56:30Z) | 20 | 1 | 0 | 0 | 0 | 1 | 19 | 0.0% |
| age gate 30m (2026-12-03T14:56:30Z .. 2026-12-04T18:50:30Z) | 122 | 8 | 7 | 0 | 0 | 1 | 114 | 87.5% |
| frenzy gates (>= 2026-12-04T18:50:30Z) | 71 | 56 | 34 | 0 | 22 | 0 | 15 | 60.7% |

## ALERT_RISK drain audit

Baseline age recomputed from stored samples with the same rule the agent uses (storage.reserve_baseline): a sample 10-20 minutes old, closest to 15 minutes. A drain with no sample in that window could not have fired from a fresh baseline and counts as stale. A successor pool for the same token reclassifies a bonding-curve reserve collapse as migration.

| First drain (UTC) | Pool | DEX | Baseline age m | Drop % | Successor | Classification |
|---|---|---|---:|---:|---|---|
| 2026-12-03T04:22 | CCkDRrgd | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T04:23 | ANmcVpbN | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T04:37 | Cn6yfHDG | pumpswap | None | 33.7 | no | STALE_BASELINE |
| 2026-12-03T04:41 | AqRuLkzV | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T04:57 | DB8cQZac | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T05:02 | HpvFQPR9 | meteora-damm-v2 | None | 43.3 | no | STALE_BASELINE |
| 2026-12-03T05:04 | F5v3QqmB | pumpswap | None | 31.7 | no | STALE_BASELINE |
| 2026-12-03T05:11 | Eg5bN32c | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T05:25 | 9Xnq81YN | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T05:31 | 8XXz2Aai | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T05:33 | CF3UiiYj | meteora-dbc | None | 40.6 | no | STALE_BASELINE |
| 2026-12-03T05:40 | FYEge4pg | meteora-damm-v2 | None | 34.9 | no | STALE_BASELINE |
| 2026-12-03T05:48 | 4yUnjZ3t | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T05:52 | HaBzipqf | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T15:08 | DtittxeZ | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T15:23 | C9vxs1yq | pumpswap | None | 40.9 | no | STALE_BASELINE |
| 2026-12-03T15:23 | 26nRB7ni | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T15:34 | F7wLy8YE | pumpswap | None | 34.2 | no | STALE_BASELINE |
| 2026-12-03T15:37 | BBGpz4Vf | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T15:55 | FZbHsVTJ | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T15:55 | G7KYy8bG | pumpswap | None | 32.8 | no | STALE_BASELINE |
| 2026-12-03T16:01 | 36Hcq2dN | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T16:08 | JrvvgcYz | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T16:11 | GUC5PKEE | raydium | None | 32.7 | no | STALE_BASELINE |
| 2026-12-03T16:14 | AZJsxxen | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T16:15 | 3G33MZ97 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T16:24 | BvHMqPxR | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T16:26 | 7iSooMTX | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T16:36 | JDNKyVcf | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T16:40 | 8XqNeZuK | pumpswap | None | 97.0 | no | STALE_BASELINE |
| 2026-12-03T16:52 | GZp31MGA | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T16:52 | BrZjKRns | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T17:00 | GMVBkp8V | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T17:05 | 3vykjjoC | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T17:15 | FogtL919 | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T17:31 | 8Z7kQJ6U | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T17:49 | FynF2GxJ | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T17:50 | 7ZXhFjuk | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T17:50 | Dryc98iG | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T17:58 | D6X5MmuA | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T18:15 | 9af7tFem | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T18:17 | 3mQoDdfK | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T18:21 | GgfM2TFj | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T18:23 | DTa2dU78 | pumpswap | None | 36.5 | no | STALE_BASELINE |
| 2026-12-03T18:25 | 7DzBssGR | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T18:35 | HvyEzGB3 | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T18:42 | EVaKtD79 | pumpswap | None | 68.3 | no | STALE_BASELINE |
| 2026-12-03T18:43 | 32giy6mW | pumpswap | None | 90.3 | no | STALE_BASELINE |
| 2026-12-03T18:45 | 8KMrnLuo | pumpswap | None | 99.9 | no | STALE_BASELINE |
| 2026-12-03T19:02 | 92XHSCk9 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T19:07 | DvHyV1Zs | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T19:08 | 2x7J9FFC | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T19:17 | 5KWYQ2yK | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T19:17 | Cst7kWY1 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T19:28 | EmQZ1pNL | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T19:30 | GJfXWw6Z | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T19:30 | Hzv1aKoU | pumpswap | None | 87.3 | no | STALE_BASELINE |
| 2026-12-03T19:30 | GWZoyggd | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T19:40 | 33d8Y5em | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T19:44 | H4uCHXAy | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T19:57 | BpS1DhpC | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T19:57 | 4yuFWmUA | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T20:03 | 94mpS8wb | pumpswap | None | 36.8 | no | STALE_BASELINE |
| 2026-12-03T20:22 | AZZWkUcs | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T20:31 | 7yFMtAif | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T20:32 | 914MAq3g | pumpswap | None | 98.7 | no | STALE_BASELINE |
| 2026-12-03T20:34 | BJaZRzxS | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T20:47 | BESLzAtN | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T20:51 | 6phEcUFC | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T20:53 | CfEhQh9A | meteora-damm-v2 | None | 99.9 | no | STALE_BASELINE |
| 2026-12-03T20:55 | 2i9BuxSh | pumpswap | None | 92.1 | no | STALE_BASELINE |
| 2026-12-03T21:04 | 9KzMdRbH | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T21:15 | E64PbNiC | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T21:18 | HUexFEX2 | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T21:23 | ABSUB9Sh | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T21:24 | FH1mCWbt | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T21:29 | 9TT1YCrc | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T21:56 | 67bzHdQJ | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T21:57 | 4ig9QFU3 | meteora-damm-v2 | None | 33.3 | no | STALE_BASELINE |
| 2026-12-03T22:04 | 9D9Cp2kH | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T22:05 | A1aXgepQ | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T22:12 | EysphQHL | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T22:15 | 63qs3y8v | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T22:21 | B8BRUjoM | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T22:30 | 56Bi1UUd | pumpswap | None | 58.5 | no | STALE_BASELINE |
| 2026-12-03T22:35 | 8mgcCY4r | meteora-damm-v2 | None | 35.6 | no | STALE_BASELINE |
| 2026-12-03T22:38 | 9AXLNkL1 | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T22:40 | 7VVcXcp3 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T22:46 | Er5pUMqh | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T22:51 | 3dTbcudH | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T22:59 | EyCasqcr | pumpswap | None | 60.3 | no | STALE_BASELINE |
| 2026-12-03T23:06 | BcxAsJaK | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T23:06 | 3M55xgsK | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T23:09 | Ghf65TPs | pumpswap | None | 87.3 | no | STALE_BASELINE |
| 2026-12-03T23:13 | h1M9pm3j | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T23:15 | 6X7U732E | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T23:37 | EA6cTWfd | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T23:39 | EQXXZ3x8 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T23:39 | 3qAj7shF | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T23:43 | ACWmSHyW | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T23:43 | HQHwupNF | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T23:53 | 97NDE4bs | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T23:56 | HpD5RNa7 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T23:59 | HyDBm1tY | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-03T23:59 | CdSwDebo | pumpswap | None | 86.3 | no | STALE_BASELINE |
| 2026-12-04T00:01 | B5jfY3wd | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T00:03 | 3ZG9brX3 | pumpswap | None | 32.4 | no | STALE_BASELINE |
| 2026-12-04T00:12 | C6niAPGv | pumpswap | None | 87.2 | no | STALE_BASELINE |
| 2026-12-04T00:13 | 2311p3bG | pumpswap | None | 98.2 | no | STALE_BASELINE |
| 2026-12-04T00:14 | DFw6Xmes | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T00:21 | 5Kid6Vat | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T00:26 | jPwesvdW | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T00:26 | ALHAmDp1 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T00:44 | 57iNCjmK | pumpswap | None | 94.5 | no | STALE_BASELINE |
| 2026-12-04T00:47 | HiXtm7CN | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T00:52 | 3hS9ewnx | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T00:52 | DpSt7GWS | pumpswap | None | 85.2 | no | STALE_BASELINE |
| 2026-12-04T00:54 | 9Smm9Ggu | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T00:54 | EDSmBY4t | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T01:07 | 7ahpXFWD | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T01:09 | EzmChLvK | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T01:09 | 6FADRKU5 | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T01:10 | GyNRy4JA | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T01:13 | 89kx8H48 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T01:17 | AckdZQKk | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T01:19 | Cnm4Gxed | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T01:30 | FdsdJSMa | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T01:33 | C21MxP6W | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T01:37 | 7AZVPT9B | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T01:45 | 4r412oL2 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T01:45 | db4Dvq75 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T01:51 | FifqSRax | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T01:54 | FMvKdeZq | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T02:02 | 2G67ZhuX | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T02:11 | FEeCaowC | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T02:20 | EMvQpKvq | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T02:33 | XVGALLY6 | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T02:41 | FCMT9FQ7 | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T02:46 | 424CXePr | pumpswap | None | 88.0 | no | STALE_BASELINE |
| 2026-12-04T02:48 | Fqgg6Fjx | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T02:53 | H59eSLJP | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T03:04 | 6F2oiiRX | pumpswap | None | 46.9 | no | STALE_BASELINE |
| 2026-12-04T03:11 | 8K7aPCV1 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T03:13 | EkCzpi8c | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T03:14 | F992kz54 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T03:21 | DkSwkjRy | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T03:25 | DwwXNuv8 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T03:28 | 2WvH3y8k | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T03:30 | GyPwifEW | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T03:30 | EysN2nMJ | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T03:40 | J4E29PZY | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T03:57 | 6Zq3XRvr | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T03:57 | GmFS53t2 | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T03:59 | 5y2xA2Bt | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T04:25 | 5rBbVuEK | pumpswap | None | 99.3 | no | STALE_BASELINE |
| 2026-12-04T04:27 | 7UppXDYp | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T04:28 | 59vYYXRi | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T04:33 | ARH9mx2o | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T04:35 | B5N96Kdv | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T04:50 | ECFR3GTt | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T04:53 | 385gBW8D | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T04:59 | 3CJKvT9F | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T05:02 | 3vgkhhrS | pumpswap | None | 94.5 | no | STALE_BASELINE |
| 2026-12-04T05:04 | Ao9Ab38G | pumpswap | None | 53.8 | no | STALE_BASELINE |
| 2026-12-04T05:07 | AYXhfUUk | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T05:14 | EKq5nygZ | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T05:24 | BG6vFPgj | pumpswap | None | 40.1 | no | STALE_BASELINE |
| 2026-12-04T05:27 | 8YTSND1f | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T05:43 | HoUrZaqP | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T05:43 | 4AeteZf2 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T05:48 | 4KZ7d2Gs | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T05:50 | 61dnnRe2 | pumpswap | None | 87.3 | no | STALE_BASELINE |
| 2026-12-04T05:54 | CXzZd2oE | pumpswap | None | 98.6 | no | STALE_BASELINE |
| 2026-12-04T05:59 | 4nzQFwgs | meteora-damm-v2 | None | 45.8 | no | STALE_BASELINE |
| 2026-12-04T06:00 | D62dQhAy | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T06:01 | DqoQNPrE | pumpswap | None | 87.0 | no | STALE_BASELINE |
| 2026-12-04T06:01 | FcCqsXJk | pumpswap | None | 98.9 | no | STALE_BASELINE |
| 2026-12-04T06:08 | EQszQs8w | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T06:15 | ByBFuJxh | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T06:26 | 9QGExCMV | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T06:30 | HAprdCAy | pumpswap | None | 88.5 | no | STALE_BASELINE |
| 2026-12-04T06:47 | FSdDUcAs | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T06:47 | GJeBpqPi | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T06:55 | 8sp3EXPQ | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T07:02 | 9vJMnJXh | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T07:04 | 82ZAFN4b | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T07:07 | 9ygfFGWu | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T07:13 | TW2nT995 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T07:20 | 7hMzexuU | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T07:34 | 7EP4ruFB | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T07:34 | Ecokc8YT | meteora-dbc | None | 72.0 | no | STALE_BASELINE |
| 2026-12-04T07:34 | 8ri8efLz | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T07:46 | G3mZNgno | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T07:52 | C7UaS1vn | pumpswap | None | 76.9 | no | STALE_BASELINE |
| 2026-12-04T07:52 | 4NmrZh3e | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T07:59 | M8FmsUgD | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T08:10 | GywQGfs4 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T08:14 | 4MUdHDQX | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T08:19 | CiAjsxZW | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T08:19 | 6JQNiL14 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T08:19 | 8kxVq33B | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T08:25 | 7S8AUHcA | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T08:27 | N74d3gvF | pumpswap | None | 99.9 | no | STALE_BASELINE |
| 2026-12-04T08:27 | CQAyZpzJ | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T08:31 | 4qoyxMpb | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T08:33 | C4gAGQZ2 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T08:50 | Dy1hDex7 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T08:50 | HggVat4V | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T08:52 | 5jBJuJKF | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T08:54 | 6hz61gtg | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T08:55 | 6RTj7dC4 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T09:02 | 5ig3t8sm | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T09:06 | J6au93t7 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T09:14 | Ax5ZvuvD | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T09:25 | 85LwPkt6 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T09:29 | 6nMWY5xX | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T09:37 | GFnsAfKf | pumpswap | None | 34.2 | no | STALE_BASELINE |
| 2026-12-04T09:41 | 8cMa8Ysi | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T09:43 | FSrnXB7J | pumpswap | None | 30.5 | no | STALE_BASELINE |
| 2026-12-04T09:43 | 9WXcZ9vd | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T09:45 | 5UMcrg7Y | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T09:52 | 4z2Lfptk | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T10:21 | WRri2t4v | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T10:25 | 82wbVKvT | pumpswap | None | 88.1 | no | STALE_BASELINE |
| 2026-12-04T10:32 | 6AKMGwdT | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T10:35 | AxEQdqXq | pumpswap | None | 39.9 | no | STALE_BASELINE |
| 2026-12-04T11:03 | 8h9xqjNQ | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T11:09 | AduJzs1M | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T11:11 | 9QiGzEQh | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T11:22 | 5RSxoPbc | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T11:26 | 12z5vAuj | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T11:33 | DHVnFztX | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T11:34 | HGXvM9dg | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T11:37 | BkBFQzXc | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T11:54 | 92jUUmiJ | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T11:54 | 6KjrDA6o | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T11:57 | 2rQs5GVs | pumpswap | None | 42.0 | no | STALE_BASELINE |
| 2026-12-04T12:09 | 42EPevu2 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T12:23 | 4ZY8hZ2K | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T12:26 | B4GCxt3z | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T12:28 | Dehb2kyS | pumpswap | None | 43.9 | no | STALE_BASELINE |
| 2026-12-04T12:31 | Frnsd31j | pumpswap | None | 97.5 | no | STALE_BASELINE |
| 2026-12-04T12:34 | AKwc3WHg | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T12:45 | 5eE8UV8k | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T12:47 | Ek5Mxj9f | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T13:00 | 3ZuWSjVw | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T13:08 | 44yy949s | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T13:08 | 6iSjwrPP | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T13:08 | 8F1c7iu7 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T13:08 | 9b7haG4M | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T13:12 | 9m3zEgn3 | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T13:22 | 5zahpLJv | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T13:34 | 8ybk9Vgv | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T13:34 | Rc1kaoEQ | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T13:41 | 3Xg7UGZH | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T13:49 | 2bn9A7bm | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T13:58 | 3xac2nwR | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T13:58 | FmWd1cbe | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T14:02 | EqiLnLeZ | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T15:03 | HcnmUwDt | pumpswap | None | 31.3 | no | STALE_BASELINE |
| 2026-12-04T15:12 | D4Q624wC | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T15:12 | Cezb31a9 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T15:22 | 8vvYaTsz | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T15:33 | C9zMKmtE | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T15:34 | 2SkLUyFo | pumpswap | None | 35.2 | no | STALE_BASELINE |
| 2026-12-04T15:39 | 5GkfxkTk | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T15:39 | E62u3CjM | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T15:41 | 8RQ4iPMS | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T15:46 | 2kHSs1dn | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T16:04 | 45A3CRYZ | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T16:04 | CcpZmGjA | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T16:22 | DSBoR9gM | pumpswap | None | 58.7 | no | STALE_BASELINE |
| 2026-12-04T16:26 | 8LqCpUzf | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T16:29 | 8wjzKUEM | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T16:33 | 6NUqcmKX | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T16:56 | ADEPXsqg | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T17:01 | 61Mf37Fn | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T17:04 | BRP856g3 | pumpswap | None | 33.7 | no | STALE_BASELINE |
| 2026-12-04T17:06 | 45GnQMPa | pumpswap | None | 99.9 | no | STALE_BASELINE |
| 2026-12-04T17:08 | FMreGD9X | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T17:11 | HnEZVYBZ | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T17:29 | 8E9B4aBo | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T17:35 | HvFkc4NX | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T17:37 | AzzUMker | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T17:50 | 8MD8P487 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T17:54 | DfPMZWui | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T17:56 | F9S4Gu4x | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T17:58 | 4zV71kA8 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T18:04 | 5JfRNPhT | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T18:13 | 2ZVd323C | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T18:13 | jtkLNcHj | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T18:13 | Eqc4T4U6 | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T18:35 | 5Mxvorfq | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T19:15 | Bk9SuH2q | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T19:15 | 4mPFGtoQ | pumpswap | None | 34.0 | no | STALE_BASELINE |
| 2026-12-04T19:15 | 7oWUfS5H | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T19:21 | FBcqhCec | pumpswap | None | 99.8 | no | STALE_BASELINE |
| 2026-12-04T19:21 | B19gPdhv | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T19:25 | FkPAJitv | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T19:28 | BnuATSgP | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T19:33 | 7MWf4bfZ | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T19:33 | 76ZE8XrJ | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T19:52 | H1GgcgCx | pumpswap | None | 40.6 | no | STALE_BASELINE |
| 2026-12-04T19:59 | 5FWMQFo4 | pumpswap | None | 99.8 | no | STALE_BASELINE |
| 2026-12-04T19:59 | AVzyRher | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T20:02 | 6MpEoc3B | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T20:03 | 29bWW5qR | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T20:14 | 3CW8eYkh | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T20:28 | 8N3BDk83 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T20:32 | 4W9YtUxQ | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T20:38 | 8y26eFFH | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T20:45 | Ev2vqAGF | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T20:50 | 7T69EUYp | pumpswap | None | 99.8 | no | STALE_BASELINE |
| 2026-12-04T21:02 | Hpnhqv3c | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T21:12 | C3hgrSoo | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T21:19 | 7F35Q5co | raydium | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T21:34 | 8sWWufM9 | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T21:36 | EbBMPJUK | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T21:36 | EdbfvHrP | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T21:39 | GXsDPjFg | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T21:47 | B4P5sA26 | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T21:51 | FpCtnqxR | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T21:52 | DAFKzE7c | pumpswap | None | 34.7 | no | STALE_BASELINE |
| 2026-12-04T21:54 | AsmT9e6M | pumpswap | None | 99.9 | no | STALE_BASELINE |
| 2026-12-04T21:56 | kEPUQx4m | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T21:57 | 8uKsvNpG | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T22:01 | 8DJxR11S | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T22:02 | 7girqprq | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T22:15 | 76qwaMcm | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T22:19 | 2Rh6BAmN | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T22:26 | DF98gFjG | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T22:27 | DhALnAYC | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T22:28 | AasoimE1 | pumpswap | None | 99.9 | no | STALE_BASELINE |
| 2026-12-04T22:30 | 3MUiwoio | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T22:43 | 887GzGRZ | pumpswap | None | 43.3 | no | STALE_BASELINE |
| 2026-12-04T22:53 | 9FW1umZC | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T22:56 | FNifiHXS | pumpswap | None | 68.2 | no | STALE_BASELINE |
| 2026-12-04T23:01 | ATe1gtv4 | pump-fun | None | 49.5 | no | STALE_BASELINE |
| 2026-12-04T23:20 | 2UqiWUH9 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T23:35 | 6xKtkPN6 | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T23:40 | DjxFUdtz | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T23:48 | 7Kwrg3H9 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T23:55 | 44gCNPQr | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T23:56 | FBcSVaKS | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-04T23:59 | J4S9kYZW | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T00:08 | 4iGpmtcJ | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T00:12 | 5g2E5t75 | pumpswap | None | 98.6 | no | STALE_BASELINE |
| 2026-12-05T00:15 | 816f29Z4 | meteora-dbc | None | 99.7 | no | STALE_BASELINE |
| 2026-12-05T00:18 | AN3mumJn | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T00:26 | 2WeBq9vA | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T00:28 | AjRNVDga | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T00:42 | C6SPHu95 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T00:44 | 49WkfviA | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T00:55 | 8uj8TTJ1 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T01:03 | 8U3uBEX7 | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T01:18 | HfdVrfvV | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T01:25 | Aur66Ewg | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T01:25 | CVWgJX7q | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T01:25 | 7skY54zY | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T01:26 | 4uDH6Xbv | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T01:31 | CqT4DK2Z | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T01:35 | 4BZnngwj | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T01:44 | BYJ61VEn | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T01:47 | 7QW17Px9 | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T01:47 | 4zAPocFk | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T01:49 | EXLFGGep | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T01:52 | 6rxgFZVo | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T01:58 | CkubELcS | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T02:02 | DNfsL6sk | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T02:05 | Hs7H9q7Y | pumpswap | None | 30.2 | no | STALE_BASELINE |
| 2026-12-05T02:14 | G6aiHHHS | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T02:23 | 9hrPx1UE | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T02:24 | FGsUYQeP | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T02:31 | CJcejj3d | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T02:32 | 2Yc9drms | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T02:40 | 2o25ST7b | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T02:43 | 92yENaX2 | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T02:44 | Huqk62WD | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T02:44 | F7K7dmvC | meteora-dbc | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T02:45 | 3nvYiK9m | raydium | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T02:51 | AcrD5xvN | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T02:51 | 5E95LYhZ | meteora-damm-v2 | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T02:54 | J31HYJsj | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T02:59 | 8CDzfTPx | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T03:02 | 3Wx1HVCL | pumpswap | None | 30.3 | no | STALE_BASELINE |
| 2026-12-05T03:02 | APFbgTCB | pumpswap | None | 100.0 | no | STALE_BASELINE |
| 2026-12-05T03:06 | 4xyY6m96 | pumpswap | 10.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T03:13 | BgJ1Vefw | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T03:13 | ChMkF39x | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T03:24 | GCi6dRAv | pumpswap | 12.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T03:24 | 9Bo2GHEs | pumpswap | 12.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T03:24 | FKax3rro | pumpswap | 10.6 | 82.9 | no | CONFIRMED_DRAIN |
| 2026-12-05T03:43 | Euwn5HGe | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T04:10 | 462sGGbz | pumpswap | 14.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T04:19 | A1UJKdyg | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T04:20 | 2etpD4dq | meteora-dbc | 12.4 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T04:22 | 5hurwKCF | meteora-damm-v2 | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T04:22 | 8wJQyaLj | pumpswap | 12.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T04:26 | 3God3sqA | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T04:34 | 6cE2M3rZ | pumpswap | 10.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T04:35 | Dz2FiMyM | pumpswap | 14.9 | 34.6 | no | CONFIRMED_DRAIN |
| 2026-12-05T04:39 | F39rJdRY | pumpswap | 15.2 | 88.1 | no | CONFIRMED_DRAIN |
| 2026-12-05T04:44 | CdWHV8DS | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T04:54 | ABgFsrqY | meteora-dbc | 10.4 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T04:55 | C8XcWZNK | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T05:07 | 14NiiSug | pumpswap | 13.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T05:12 | 9oGD2aXS | pumpswap | 15.3 | 98.4 | no | CONFIRMED_DRAIN |
| 2026-12-05T05:13 | 2Fswhpwa | pumpswap | 11.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T05:18 | CM7YWk2A | pumpswap | 15.5 | 49.1 | no | CONFIRMED_DRAIN |
| 2026-12-05T05:21 | f1PsnQSx | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T05:27 | Hw1eTuVV | meteora-dbc | 15.2 | 100.0 | yes | MIGRATION_FALSE |
| 2026-12-05T05:33 | H2NN2QCS | meteora-damm-v2 | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T05:38 | JEAzXk44 | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T05:47 | 2JpiodXz | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T05:50 | pdxrRuzc | meteora-dbc | 12.2 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T05:51 | APsJBcgd | pumpswap | 14.9 | 99.8 | no | CONFIRMED_DRAIN |
| 2026-12-05T05:51 | 5uCv5HKC | meteora-damm-v2 | 13.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T05:54 | 6uEB9eP5 | pumpswap | 14.3 | 87.8 | no | CONFIRMED_DRAIN |
| 2026-12-05T05:54 | 637PYMZv | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T05:57 | 13TXSZ5P | pumpswap | 11.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T06:03 | aPyu4cSp | pumpswap | 13.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T06:14 | Fk2T5tDg | pumpswap | 14.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T06:18 | 8uvib7Dh | meteora-damm-v2 | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T06:22 | 3Y51P1cV | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T06:29 | 6hPZQMen | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T06:30 | EkEZ4uAq | pumpswap | 15.0 | 93.1 | no | CONFIRMED_DRAIN |
| 2026-12-05T06:54 | AZtue1E2 | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T06:55 | C4bwoVos | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T06:59 | EydMMWYN | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T07:02 | FDPwrmyf | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T07:07 | 9SdQb5Wn | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T07:07 | JrYojvse | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T07:15 | 3bU9Lz3Q | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T07:15 | CrwCHebT | meteora-damm-v2 | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T07:29 | BH5m7uJY | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T07:37 | AqhbagHG | meteora-damm-v2 | 10.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T07:39 | 6cRhnjwT | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T07:47 | 6ZJV4ghF | meteora-dbc | 15.5 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T07:52 | 5UNSPd2W | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T07:56 | NByk1oo2 | pumpswap | 16.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T07:57 | J8dhtqzM | meteora-dbc | 13.5 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T07:58 | J4e4dpNL | pumpswap | 14.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T08:05 | GhtEunuU | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T08:06 | AnbsCCWA | pumpswap | 10.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T08:06 | 7hCpv4oR | pumpswap | 15.4 | 98.2 | no | CONFIRMED_DRAIN |
| 2026-12-05T08:20 | CFy8w2PE | pumpswap | 14.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T08:21 | BS2fwvnL | meteora-damm-v2 | 14.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T08:31 | 8TkP6kDF | pumpswap | 10.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T08:36 | 9UubmA9B | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T08:40 | 2Lf1qBYY | pumpswap | 15.3 | 48.5 | no | CONFIRMED_DRAIN |
| 2026-12-05T08:40 | HHatvopV | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T08:44 | Uk27fM6Y | pumpswap | 14.2 | 99.8 | no | CONFIRMED_DRAIN |
| 2026-12-05T08:46 | A6zPAWV7 | meteora-damm-v2 | 12.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T08:52 | Ah6DmTar | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T08:53 | FWGRXLps | pumpswap | 15.0 | 38.3 | no | CONFIRMED_DRAIN |
| 2026-12-05T08:57 | fT6LVXwo | pumpswap | 13.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T09:10 | GR4uxb6m | pumpswap | 12.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T09:12 | 6fpAH8UP | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T09:14 | HntDxbmU | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T09:15 | 4sVBYYsV | meteora-dbc | 15.4 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T09:21 | 5XsTyx5q | meteora-damm-v2 | 12.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T09:21 | CVXo9Fcc | pumpswap | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T09:24 | 3wsJwtYK | meteora-dbc | 15.2 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T09:26 | Hi2fbb7J | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T09:33 | 7rDkBrvy | meteora-damm-v2 | 11.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T09:41 | 3vChRXvd | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T09:49 | 8riBt6nr | pumpswap | 10.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T09:49 | J44MnNGt | meteora-dbc | 15.2 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T09:49 | J88BZsHs | pumpswap | 11.4 | 86.7 | no | CONFIRMED_DRAIN |
| 2026-12-05T09:52 | 4LWg4dG9 | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T09:58 | 6V2Hd4rh | meteora-dbc | 14.2 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T10:00 | EwQkJV4C | pumpswap | 10.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T10:05 | 6gVBbW29 | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T10:07 | AsJ9ytyj | meteora-damm-v2 | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T10:11 | BDZWRPMc | pumpswap | 11.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T10:13 | 8cH49wwe | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T10:15 | EiWPKthq | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T10:16 | 66vbWcb5 | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T10:17 | DpBMMb71 | pumpswap | 13.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T10:30 | FYrKp77u | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T10:37 | A7weiaPn | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T10:40 | p7iZ68NK | meteora-dbc | 10.2 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T10:41 | 8mHaT8w6 | pumpswap | 11.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T10:43 | GpCAJZKf | pumpswap | 11.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T10:52 | Cst31yEX | pumpswap | 10.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T10:53 | E67gt7QP | meteora-damm-v2 | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T10:57 | 8G9zPMhf | pumpswap | 15.2 | 92.6 | no | CONFIRMED_DRAIN |
| 2026-12-05T11:04 | HuXebQd4 | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T11:06 | 9ecj2wnq | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T11:09 | B9fQ5RNL | pumpswap | 14.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T11:10 | 3r2efkde | meteora-damm-v2 | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T11:31 | 4fvG5Pv3 | pumpswap | 14.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T11:35 | 7eUxtexs | pumpswap | 14.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T11:35 | 7C1qWGV8 | pumpswap | 14.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T11:37 | 3wVQ5GgK | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T11:54 | FtUAWUEV | pumpswap | 15.2 | 89.7 | no | CONFIRMED_DRAIN |
| 2026-12-05T11:54 | 2cuyZcga | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T12:00 | R1NwCCkv | pumpswap | 10.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T12:09 | 2FDDSrDw | pumpswap | 15.0 | 99.6 | no | CONFIRMED_DRAIN |
| 2026-12-05T12:09 | 5qr9esH6 | pumpswap | 11.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T12:21 | 3U2aDnpo | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T12:24 | FLx4cmnd | meteora-dbc | 12.3 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T12:24 | H4xpSKMB | pumpswap | 10.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T12:27 | 3Utttk7d | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T12:41 | GDCxu1An | pumpswap | 15.2 | 86.2 | no | CONFIRMED_DRAIN |
| 2026-12-05T12:42 | 2P3Rh9YZ | pumpswap | 15.1 | 91.2 | no | CONFIRMED_DRAIN |
| 2026-12-05T12:45 | 8yGV8Bi4 | pumpswap | 11.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T12:47 | F7fbZ9JL | pumpswap | 15.0 | 54.7 | no | CONFIRMED_DRAIN |
| 2026-12-05T12:48 | 5nFE75Ly | pumpswap | 10.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T12:48 | 9Ukb8ktt | pumpswap | 12.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T12:49 | 71UQwLd3 | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T12:49 | 3HHbwQrw | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T12:49 | 9sKLmZnv | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T12:51 | CEp3p6tW | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T12:58 | 5gv2JyYU | pumpswap | 12.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T13:00 | EKhFr3RD | meteora-dbc | 10.2 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T13:00 | EEReTpDV | pumpswap | 14.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T13:02 | 9nwnmufA | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T13:02 | 8hCdaeje | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T13:02 | 3JmDyDBx | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T13:04 | 5RzkP3Af | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T13:04 | 3xQmAFRf | pumpswap | 10.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T13:12 | Jku8mrff | pumpswap | 14.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T13:12 | C6RieFQQ | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T13:16 | 27VQM2aH | pumpswap | 15.1 | 51.7 | no | CONFIRMED_DRAIN |
| 2026-12-05T13:19 | 12aDmk4h | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T13:22 | 8ahmmXQz | pumpswap | 10.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T13:22 | 6wf7rEn9 | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T13:34 | 4yygV3uw | pumpswap | 12.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T13:42 | 9qrZkqne | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T13:42 | 2kxrTU7Y | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T13:45 | 9CnxQ7DT | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T13:51 | 61rRkEMk | pumpswap | 12.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T13:58 | 4iFvboPV | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T13:59 | 4QSsp3Vr | meteora-damm-v2 | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T14:01 | HDrjtfMQ | meteora-damm-v2 | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T14:11 | EKysHL9F | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T14:13 | 8C6ewSf5 | meteora-dbc | 15.0 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T14:23 | Cc5Gr48b | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T14:24 | 2XEUuMv1 | meteora-dbc | 15.1 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T14:25 | 9VGZW8Ra | meteora-dbc | 11.1 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T14:30 | BKFBu5qC | pumpswap | 15.2 | 99.9 | no | CONFIRMED_DRAIN |
| 2026-12-05T14:33 | D77chAMV | pumpswap | 15.1 | 98.3 | no | CONFIRMED_DRAIN |
| 2026-12-05T14:33 | ECCnXtVu | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T14:33 | C4LYT2ZQ | meteora-damm-v2 | 11.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T14:38 | AqmbjuZN | meteora-dbc | 12.4 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T14:43 | EkiuXz5N | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T14:46 | DtGUPcBw | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T14:48 | 2phyx1sH | pumpswap | 15.1 | 50.8 | no | CONFIRMED_DRAIN |
| 2026-12-05T14:50 | DC69idAD | pumpswap | 15.1 | 31.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T14:55 | 6uetri7i | meteora-dbc | 13.2 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T14:55 | 3wF6Cpvp | meteora-damm-v2 | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T14:57 | 8CyH24sQ | pumpswap | 15.0 | 34.3 | no | CONFIRMED_DRAIN |
| 2026-12-05T15:05 | 4p7B29rZ | pumpswap | 15.1 | 37.2 | no | CONFIRMED_DRAIN |
| 2026-12-05T15:06 | 7us8wsdy | pumpswap | 15.3 | 53.2 | no | CONFIRMED_DRAIN |
| 2026-12-05T15:19 | E6nZUKYP | pumpswap | 11.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T15:22 | 122Nsfh1 | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T15:26 | 7xb2KKEF | meteora-dbc | 15.2 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T15:32 | 9KKCuxv4 | pumpswap | 12.3 | 93.3 | no | CONFIRMED_DRAIN |
| 2026-12-05T15:34 | AeRTxXRd | meteora-dbc | 10.2 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T15:41 | HmKCXrYm | meteora-dbc | 11.1 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T15:42 | HtgQMCqn | pumpswap | 15.0 | 89.5 | no | CONFIRMED_DRAIN |
| 2026-12-05T15:42 | FjpgT51R | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T15:45 | H9BSyVt2 | meteora-damm-v2 | 13.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T15:48 | Eqb8rPQs | meteora-dbc | 11.1 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T15:49 | 8DGeAfH2 | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T15:51 | GbsZS7Mu | meteora-dbc | 11.2 | 100.0 | yes | MIGRATION_FALSE |
| 2026-12-05T15:53 | 49XufsHq | pumpswap | 15.0 | 87.9 | no | CONFIRMED_DRAIN |
| 2026-12-05T15:56 | 3wKjqbng | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T15:57 | 6ho5igQT | meteora-damm-v2 | 13.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T16:02 | Ew2nnLfX | pumpswap | 12.3 | 93.3 | no | CONFIRMED_DRAIN |
| 2026-12-05T16:13 | Cwx3JxNH | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T16:18 | 13KWuV36 | meteora-dbc | 10.2 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T16:21 | F7KTCBLL | meteora-dbc | 15.0 | 32.4 | no | UNCONFIRMED_BONDING |
| 2026-12-05T16:21 | 4xS9Wkbm | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T16:28 | HBr2Cn1q | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T16:39 | DT89uboA | meteora-dbc | 15.2 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T16:39 | 45GzTGRh | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T16:48 | 7iksHTU2 | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T16:52 | GYAaJTc4 | pumpswap | 10.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T16:54 | ENWVyrJg | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T16:56 | HV2xxKcQ | raydium | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T17:11 | 56mYC7aa | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T17:14 | 97TAapHw | pumpswap | 15.3 | 91.6 | no | CONFIRMED_DRAIN |
| 2026-12-05T17:18 | CXxEi3PP | pumpswap | 10.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T17:18 | HQXXhnLY | pumpswap | 15.3 | 76.6 | no | CONFIRMED_DRAIN |
| 2026-12-05T17:24 | 5NCrdcMb | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T17:24 | 5BPt2F6b | pumpswap | 12.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T17:30 | 6ytWhmnB | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T17:32 | 5Z76YtzE | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T17:33 | 9Lvkn8HQ | meteora-dbc | 11.2 | 100.0 | yes | MIGRATION_FALSE |
| 2026-12-05T17:33 | CyyvmEhg | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T17:40 | DmCgthUD | pumpswap | 14.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T17:51 | Bjc9EEke | raydium-launchlab | 10.4 | 30.6 | no | UNCONFIRMED_BONDING |
| 2026-12-05T17:53 | CgQop3Kt | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T17:57 | EnTkejUk | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T17:58 | HakoGcnB | pumpswap | 10.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T17:58 | 4LkbWAor | pump-fun | 10.3 | 35.7 | no | UNCONFIRMED_BONDING |
| 2026-12-05T18:00 | 67tfNz4V | pump-fun | 10.1 | 35.4 | no | UNCONFIRMED_BONDING |
| 2026-12-05T18:01 | 7pRypoNo | meteora-damm-v2 | 11.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T18:13 | 3AwGuqop | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T18:23 | 4qzwNsJk | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T18:28 | CPgLVhGc | pumpswap | 15.2 | 38.5 | no | CONFIRMED_DRAIN |
| 2026-12-05T18:29 | FCYqUzpX | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T18:31 | 2AmGn3Mb | meteora-damm-v2 | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T18:33 | DnBSas5J | pumpswap | 15.2 | 87.1 | no | CONFIRMED_DRAIN |
| 2026-12-05T18:34 | 88eERZ9C | meteora-dbc | 10.2 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T18:34 | 8VBg7eLC | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T18:35 | 9PHppErr | meteora-damm-v2 | 11.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T18:48 | 6cyJD65P | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T18:49 | 4qKrWS1Y | meteora-dbc | 14.7 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T18:50 | Din5uTq1 | pumpswap | 13.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T18:56 | 5ryoRMwt | pumpswap | 10.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T18:56 | 5YRJJV2B | meteora-damm-v2 | 13.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T19:05 | CSgdgLL8 | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T19:17 | 6Qmoztx8 | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T19:18 | 7W37h4tB | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T19:20 | 5F8E1Shx | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T19:24 | 8fneWXaD | pumpswap | 14.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T19:31 | G5yrf3Nv | meteora-dbc | 15.1 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T19:36 | 2vUE3VcT | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T19:40 | TtDG43Se | meteora-dbc | 14.3 | 61.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T19:44 | 2ENbhKrc | meteora-damm-v2 | 12.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T19:45 | 4U1c5ofY | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T19:46 | q1aavh5y | pumpswap | 15.1 | 31.8 | no | CONFIRMED_DRAIN |
| 2026-12-05T19:49 | HVCzo8kq | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T19:54 | 8Qx6xiXh | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T20:17 | 9ob15N9F | pumpswap | 13.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T20:17 | 8Uad3fGA | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T20:20 | HDGtSKud | pumpswap | 15.2 | 32.5 | no | CONFIRMED_DRAIN |
| 2026-12-05T20:23 | FgpYUFZV | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T20:26 | 57o4eN2A | pumpswap | 10.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T20:36 | 34eKmvKN | meteora-damm-v2 | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T20:36 | DC931hbH | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T20:40 | FxpwNmYe | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T20:40 | ANG5Trbn | meteora-damm-v2 | 14.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T20:48 | Fhkz9dU6 | bags-fm | 11.0 | 49.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T20:51 | DnG7tHqu | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T20:51 | 4jdUeMEz | pumpswap | 14.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T20:58 | 9WSGka12 | meteora-damm-v2 | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T21:05 | 2RSfpku7 | pumpswap | 14.6 | 30.7 | no | CONFIRMED_DRAIN |
| 2026-12-05T21:09 | FD8yJK8o | meteora-damm-v2 | 11.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T21:19 | FduFKPAX | meteora-dbc | 12.7 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T21:22 | 7wq5vX2Q | meteora-damm-v2 | 12.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T21:24 | GjbjX8rY | meteora-damm-v2 | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T21:33 | oKcFrMA7 | pumpswap | 15.6 | 38.6 | no | CONFIRMED_DRAIN |
| 2026-12-05T21:40 | 5DLkwxnU | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T21:41 | 6mWF5rcQ | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T21:41 | M2TDt7W1 | pumpswap | 15.0 | 81.5 | no | CONFIRMED_DRAIN |
| 2026-12-05T21:51 | 6WyGKVqF | meteora-damm-v2 | 10.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T21:53 | 5QtjmMpH | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T22:01 | ESkrDFUx | pumpswap | 14.7 | 31.1 | no | CONFIRMED_DRAIN |
| 2026-12-05T22:09 | AEe7hdZL | pumpswap | 12.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T22:13 | 5VmY75N5 | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T22:18 | E2TZNxXA | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T22:20 | 9fxfjeMU | meteora-damm-v2 | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T22:23 | F7gNtUCz | meteora-damm-v2 | 10.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T22:24 | 9C3bZ6Ba | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T22:25 | 3ZfATphk | meteora-dbc | 14.5 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T22:31 | Cx5rq6FX | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T22:47 | 2hEL6YST | pumpswap | 15.3 | 47.1 | no | CONFIRMED_DRAIN |
| 2026-12-05T22:52 | 27H3f2Nb | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T22:54 | HqPHTLhC | pumpswap | 14.8 | 98.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T22:56 | 8umZ3ynM | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T22:57 | C6nJE5at | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T23:05 | 3rP8heLX | pumpswap | 15.4 | 35.3 | no | CONFIRMED_DRAIN |
| 2026-12-05T23:17 | 2VMLbus1 | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T23:20 | 2rj3pBWh | pumpswap | 14.8 | 32.2 | no | CONFIRMED_DRAIN |
| 2026-12-05T23:23 | 6jMWGCnz | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T23:27 | 8kqftMVo | pumpswap | 12.3 | 31.5 | no | CONFIRMED_DRAIN |
| 2026-12-05T23:31 | BLdimHFd | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T23:32 | BXYMWsma | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T23:35 | 6ncdfnex | meteora-dbc | 10.4 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-05T23:35 | CxZ4NoJM | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T23:39 | 4AvwmvSF | pumpswap | 12.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T23:44 | Awv78zwe | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T23:44 | 77w4nzp8 | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T23:44 | 9fEGcVik | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T23:49 | 5ZR37chq | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-05T23:49 | 6G8xGcwd | pumpswap | 15.5 | 91.1 | no | CONFIRMED_DRAIN |
| 2026-12-05T23:55 | CLK2kqCL | pumpswap | 14.6 | 89.9 | no | CONFIRMED_DRAIN |
| 2026-12-06T00:05 | GE4W1zcL | pumpswap | 11.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T00:05 | FeG1K6wT | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T00:08 | 93HjqBkb | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T00:10 | FPFcp2Po | pumpswap | 15.1 | 30.5 | no | CONFIRMED_DRAIN |
| 2026-12-06T00:11 | 5QsdBCJh | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T00:13 | Ds7QzDx2 | pumpswap | 15.1 | 93.7 | no | CONFIRMED_DRAIN |
| 2026-12-06T00:15 | 2rqLXGdH | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T00:18 | 9D7QSzqa | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T00:36 | ABfc42PJ | meteora-damm-v2 | 10.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T00:44 | 7y6humFB | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T00:52 | 4TAHCrim | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T00:55 | 7JjYrTd3 | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T00:58 | 9esqU9hF | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T01:04 | Hq4y781o | pumpswap | 14.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T01:06 | 4tnzKuCH | pumpswap | 15.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T01:20 | DsYY26Jk | meteora-dbc | 15.2 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-06T01:21 | K5defWga | meteora-dbc | 13.2 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-06T01:23 | 9nGAfSXS | meteora-dbc | 11.3 | 100.0 | yes | MIGRATION_FALSE |
| 2026-12-06T01:44 | 46cYy7Lt | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T01:50 | Dk5vwC17 | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T01:50 | 3UCvthQs | pumpswap | 15.2 | 99.7 | no | CONFIRMED_DRAIN |
| 2026-12-06T01:55 | CVQoWkHj | pumpswap | 15.2 | 41.7 | no | CONFIRMED_DRAIN |
| 2026-12-06T01:55 | 4MED2FXB | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T01:57 | 3ncGPvdX | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T02:00 | 9bbFkhnx | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T02:05 | HqPg9BwX | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T02:08 | 7Htx2y2g | pumpswap | 14.7 | 99.6 | no | CONFIRMED_DRAIN |
| 2026-12-06T02:14 | 6kRGSUwP | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T02:18 | EPH8dRd5 | meteora-dbc | 11.1 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-06T02:27 | GrooRkB5 | pump-fun | 10.2 | 34.0 | no | UNCONFIRMED_BONDING |
| 2026-12-06T02:34 | BtQ7rbi8 | pumpswap | 15.2 | 98.7 | no | CONFIRMED_DRAIN |
| 2026-12-06T02:42 | 5MCM8z2N | raydium-launchlab | 10.3 | 33.9 | no | UNCONFIRMED_BONDING |
| 2026-12-06T02:45 | QLfPuTZF | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T02:48 | GJMXCYrW | meteora-dbc | 11.1 | 100.0 | yes | MIGRATION_FALSE |
| 2026-12-06T02:59 | G3QHKMEz | pumpswap | 10.2 | 67.1 | no | CONFIRMED_DRAIN |
| 2026-12-06T03:01 | 5hKS1ei4 | pumpswap | 15.0 | 99.9 | no | CONFIRMED_DRAIN |
| 2026-12-06T03:08 | HKFie7We | pumpswap | 15.1 | 30.1 | no | CONFIRMED_DRAIN |
| 2026-12-06T03:17 | 9cKhP4Pv | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T03:24 | DXdsJq1x | meteora-dbc | 14.3 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-06T03:25 | F7kqkZkT | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T03:26 | AENjoVZB | pumpswap | 13.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T03:26 | 883UCQhJ | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T03:33 | 5xpzUBbP | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T03:34 | Ae2BGiJq | pumpswap | 15.1 | 32.3 | no | CONFIRMED_DRAIN |
| 2026-12-06T03:36 | DoXJZzhW | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T03:43 | 7etrn684 | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T03:44 | 3cFxxTb1 | pumpswap | 14.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T03:45 | 7GBwntdu | pumpswap | 12.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T03:48 | AqdhTopZ | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T03:52 | H9ZUuczU | pumpswap | 15.1 | 99.9 | no | CONFIRMED_DRAIN |
| 2026-12-06T04:02 | GbV4eFNk | meteora-dbc | 15.0 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-06T04:02 | kLMBC6Vf | pumpswap | 11.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T04:24 | 6wouCFKZ | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T04:27 | 9R4empFu | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T04:28 | 28bXkY76 | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T04:29 | Ct1CkGKL | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T04:33 | FNsjs47C | pumpswap | 15.1 | 89.6 | no | CONFIRMED_DRAIN |
| 2026-12-06T04:48 | DecPRqJ7 | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T04:54 | HmPWTJa3 | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T04:58 | 92EAS2bd | pumpswap | 14.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T05:03 | 8KWkuStf | pumpswap | 11.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T05:09 | H4axCpXX | pumpswap | 14.9 | 40.3 | no | CONFIRMED_DRAIN |
| 2026-12-06T05:10 | FAMyxMqv | pumpswap | 15.1 | 39.2 | no | CONFIRMED_DRAIN |
| 2026-12-06T05:10 | 9xHtkVTV | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T05:11 | BYybjxtr | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T05:21 | HpedQoVc | meteora-dbc | 11.2 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-06T05:26 | DMjgZZCQ | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T05:27 | 3q3j9Naw | meteora-dbc | 11.2 | 100.0 | yes | MIGRATION_FALSE |
| 2026-12-06T05:29 | qwfyBP5w | pumpswap | 15.0 | 31.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T05:29 | 4eng1dRX | pumpswap | 15.0 | 33.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T05:31 | 3m42M6hC | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T05:33 | GuXWGxHp | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T05:49 | G8wmwHsp | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T05:57 | 2T19W5Nu | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T06:27 | 7QZRwDbR | pumpswap | 11.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T06:27 | 4733SoTn | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T06:32 | 9rvkC6fe | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T06:36 | A4raFP22 | pumpswap | 13.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T06:37 | GygsYwF5 | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T06:39 | DNTR735x | pumpswap | 10.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T06:48 | 4JSNtJWA | pumpswap | 11.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T06:49 | 5KKEG9ik | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T06:49 | 92cGwS4A | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T06:54 | 2PoKwFaf | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T06:55 | Hwyomjx4 | pumpswap | 14.5 | 37.9 | no | CONFIRMED_DRAIN |
| 2026-12-06T06:57 | 8d2PUirV | pumpswap | 10.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T06:57 | 65pKLj3A | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T07:06 | DTYSdDpn | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T07:09 | ApJPzEz9 | meteora-damm-v2 | 10.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T07:11 | 5aEsQTKP | pumpswap | 14.7 | 30.9 | no | CONFIRMED_DRAIN |
| 2026-12-06T07:17 | 4FuBnaT1 | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T07:17 | 6yuPz7w1 | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T07:21 | EK8EQCWJ | pumpswap | 14.6 | 44.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T07:26 | 2LQDQezn | meteora-dbc | 13.5 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-06T07:26 | 8bUD8d6e | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T07:30 | Gf1nepbE | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T07:46 | 9Sc8mzSW | pumpswap | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T07:54 | 8uyyXrkj | pumpswap | 15.5 | 39.9 | no | CONFIRMED_DRAIN |
| 2026-12-06T07:54 | DuWGUjgK | meteora-damm-v2 | 13.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T07:59 | JCAyh8Vy | pumpswap | 11.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T08:06 | xtgU3mFP | meteora-dbc | 10.3 | 43.6 | no | UNCONFIRMED_BONDING |
| 2026-12-06T08:07 | 4WraiKUz | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T08:07 | A13CCCuk | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T08:32 | 4yqpZyTs | pumpswap | 15.3 | 64.6 | no | CONFIRMED_DRAIN |
| 2026-12-06T08:49 | CW7h5t31 | meteora-damm-v2 | 12.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T08:50 | 7XqAsZd4 | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T08:54 | 5pW8yLBN | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T09:13 | Gc2d77RZ | pumpswap | 14.8 | 37.2 | no | CONFIRMED_DRAIN |
| 2026-12-06T09:20 | Gfk5k1V8 | meteora-damm-v2 | 12.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T09:21 | 9vAq9FmZ | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T09:29 | G2rBNeh5 | meteora-dbc | 10.7 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-06T09:38 | FcDb1sdt | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T09:39 | 4MiRXPhe | pumpswap | 12.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T09:40 | BpMcR8Kd | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T09:40 | 5Cj2DQnX | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T09:51 | E3T65pRP | meteora-damm-v2 | 10.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T10:09 | 3Q24KXy7 | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T10:09 | 95dXuKTY | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T10:17 | 9rdHtMzv | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T10:21 | 3g4jShXU | meteora-dbc | 10.3 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-06T10:23 | J75m9yfY | meteora-dbc | 10.3 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-06T10:27 | 225TojnH | pumpswap | 10.3 | 41.5 | no | CONFIRMED_DRAIN |
| 2026-12-06T10:27 | 2GnwZgeJ | meteora-damm-v2 | 14.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T10:27 | BwCfgMGp | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T10:31 | HEtR5xA4 | meteora-damm-v2 | 10.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T10:31 | GvnKkmer | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T10:33 | GYkK5N1C | pumpswap | 14.4 | 91.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T10:39 | Bu9k8wyR | pumpswap | 15.3 | 88.4 | no | CONFIRMED_DRAIN |
| 2026-12-06T10:41 | 3GTU9oQm | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T10:44 | 2AmNoWEh | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T10:48 | D8LoDLQR | meteora-dbc | 13.2 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-06T10:48 | 5u8edTdH | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T10:50 | 6Pwd8oQe | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T10:51 | CEhCYruC | pumpswap | 10.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T10:58 | 9N91TGcZ | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T11:05 | 2iVjp4uD | pumpswap | 12.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T11:08 | GBjfeqLi | meteora-damm-v2 | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T11:08 | BZQCFt2F | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T11:10 | EUZ8S9W3 | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T11:13 | 4B1FL9vp | pumpswap | 12.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T11:17 | 7GK896GE | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T11:21 | Dgth8Nwa | meteora-dbc | 12.3 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-06T11:21 | 5HnLgNfz | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T11:24 | 4deuEPgG | pumpswap | 13.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T11:29 | 97AQpnEd | pumpswap | 15.2 | 98.4 | no | CONFIRMED_DRAIN |
| 2026-12-06T11:36 | G7ZDyWsL | pumpswap | 11.3 | 70.9 | no | CONFIRMED_DRAIN |
| 2026-12-06T11:42 | EY3U4KKQ | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T11:42 | 9KrDCjQA | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T11:45 | GYsz1Ezx | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T11:48 | EvAW8CVk | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T11:52 | AQrJGsU5 | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T11:55 | FSMMPQ5U | pumpswap | 15.4 | 31.4 | no | CONFIRMED_DRAIN |
| 2026-12-06T11:55 | 29q2FXUB | pumpswap | 15.5 | 86.4 | no | CONFIRMED_DRAIN |
| 2026-12-06T11:56 | 232ukJnY | pumpswap | 14.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T11:57 | 8wbTQozw | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T12:06 | GFV2WTHK | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T12:08 | GGgbieXU | pumpswap | 11.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T12:08 | 7PxjMz9E | pumpswap | 11.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T12:16 | 6nELP5Sw | pumpswap | 10.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T12:19 | Cy3NicDM | pumpswap | 14.6 | 31.8 | no | CONFIRMED_DRAIN |
| 2026-12-06T12:26 | 7c53xEcA | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T12:27 | FdxgV5gs | pumpswap | 11.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T12:35 | 9WJpvbdp | pumpswap | 10.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T12:46 | 4svDDqUt | meteora-dbc | 11.8 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-06T12:49 | EF3WAfv7 | pumpswap | 14.6 | 99.7 | no | CONFIRMED_DRAIN |
| 2026-12-06T12:53 | CQdchHLE | pumpswap | 14.4 | 38.3 | no | CONFIRMED_DRAIN |
| 2026-12-06T12:54 | AGJsdcLJ | pumpswap | 11.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T13:14 | 6KnbVBzr | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T13:24 | 9AYNrSqX | meteora-dbc | 11.6 | 100.0 | yes | MIGRATION_FALSE |
| 2026-12-06T13:30 | 66Y2mNFn | meteora-damm-v2 | 10.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T13:32 | GMVYtoKC | pumpswap | 13.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T13:34 | BztYUXSM | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T13:43 | 5fVLhfDq | pumpswap | 15.2 | 46.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T13:48 | Ge7ieggK | meteora-damm-v2 | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T13:52 | BQfDfpG9 | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T13:56 | EYby3bGY | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T13:56 | 4eJTuQba | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T14:06 | 8kNcNUj4 | meteora-dbc | 15.4 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-06T14:06 | 5tKKpmRR | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T14:06 | 3gVXHG62 | meteora-damm-v2 | 11.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T14:11 | 2e9fDrBL | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T14:14 | D7qMJ6WN | pumpswap | 14.7 | 40.9 | no | CONFIRMED_DRAIN |
| 2026-12-06T14:15 | 4awgpVnq | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T14:20 | 7wMu9Rdg | pumpswap | 14.8 | 37.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T14:28 | FUtGixAf | pumpswap | 11.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T14:28 | FyrCYpov | pumpswap | 11.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T14:43 | FmvFFYqy | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T14:44 | 9TXB4GAh | meteora-damm-v2 | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T14:48 | 9g86ugFr | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T14:48 | AiiWgSzN | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T14:52 | 6yCqvVED | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T14:52 | 12Bm3a7Q | meteora-damm-v2 | 13.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T14:52 | 5B7svLFn | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T15:03 | ArTfMte8 | meteora-damm-v2 | 14.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T15:12 | 5scntxdY | pumpswap | 11.2 | 32.1 | no | CONFIRMED_DRAIN |
| 2026-12-06T15:12 | 87HKafLx | pumpswap | 13.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T15:18 | 27VhjxYU | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T15:18 | H472X2MY | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T15:23 | 4zD82W3n | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T15:32 | 7PWi4Jdx | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T15:44 | cYBuhvAj | pumpswap | 15.5 | 33.5 | no | CONFIRMED_DRAIN |
| 2026-12-06T15:46 | 6HCQT26P | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T15:48 | ATKemXDG | meteora-damm-v2 | 12.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T15:50 | HPxACpTH | meteora-damm-v2 | 12.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T15:58 | 5A1asZyt | meteora-damm-v2 | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T16:07 | 3QEjh8vM | pumpswap | 14.8 | 30.2 | no | CONFIRMED_DRAIN |
| 2026-12-06T16:18 | Be5GQWBo | meteora-damm-v2 | 14.2 | 100.0 | yes | MIGRATION_FALSE |
| 2026-12-06T16:26 | 8S87FDn8 | pumpswap | 15.5 | 53.3 | no | CONFIRMED_DRAIN |
| 2026-12-06T16:28 | HqdqFr5F | meteora-dbc | 11.3 | 100.0 | yes | MIGRATION_FALSE |
| 2026-12-06T16:29 | HphtPZKX | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T16:34 | LwvtKuNi | pumpswap | 10.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T16:36 | GMD3i6PY | pumpswap | 15.1 | 30.5 | no | CONFIRMED_DRAIN |
| 2026-12-06T16:41 | 8bEfuDhW | pumpswap | 10.3 | 32.9 | no | CONFIRMED_DRAIN |
| 2026-12-06T16:41 | DdBFPbfc | meteora-dbc | 10.3 | 42.0 | no | UNCONFIRMED_BONDING |
| 2026-12-06T16:46 | DHSFwbsU | pumpswap | 12.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T16:49 | H9jatNQd | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T16:52 | 9LKw7hXh | meteora-dbc | 10.4 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-06T16:54 | 6sKhzG2K | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T17:04 | 66Pzx14E | meteora-dbc | 11.3 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-06T17:06 | Br8zUBxb | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T17:06 | CiqBuL45 | pump-fun | 10.3 | 33.2 | no | UNCONFIRMED_BONDING |
| 2026-12-06T17:13 | 6XWaT597 | pumpswap | 15.1 | 81.4 | no | CONFIRMED_DRAIN |
| 2026-12-06T17:26 | 2KKjYmzB | meteora-damm-v2 | 14.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T17:39 | 7TccuMWX | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T17:39 | Dh1iRpr3 | pumpswap | 14.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T17:45 | 4dUt8q56 | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T17:45 | 9E6M6jXX | pumpswap | 13.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T17:45 | 2wWsL9t7 | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T17:53 | 93eijtUi | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T17:53 | A94X5jrB | meteora-damm-v2 | 13.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T18:04 | 7vtW6noZ | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T18:07 | obNzifwt | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T18:13 | DKoJC8Tb | meteora-dbc | 15.2 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-06T18:16 | 9ePPXcLT | meteora-dbc | 15.2 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-06T18:21 | 4aUcBfHY | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T18:22 | 78PEZdDS | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T18:26 | 3v552DvX | raydium | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T18:44 | Eu4EAhHn | meteora-damm-v2 | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T18:48 | 6Jhr6rW8 | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T18:50 | 3frQ2p16 | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T18:56 | wBYWfnSU | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T18:58 | CZ8KWywf | pumpswap | 15.3 | 88.8 | no | CONFIRMED_DRAIN |
| 2026-12-06T19:00 | Gueqiric | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T19:03 | DDKKUY2M | pumpswap | 10.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T19:05 | 4bApNyf4 | meteora-damm-v2 | 12.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T19:12 | 3m5QWcxn | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T19:13 | A7qZXxK4 | pumpswap | 12.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T19:23 | AC7jAHnk | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T19:23 | 8h7gtrse | meteora-dbc | 12.4 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-06T19:28 | 8eAbuWUW | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T19:34 | 3GTFGtko | pumpswap | 15.1 | 74.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T19:34 | 12BfYYuB | meteora-damm-v2 | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T19:35 | C6UE2uSv | pumpswap | 15.2 | 41.8 | no | CONFIRMED_DRAIN |
| 2026-12-06T19:45 | AVjEFQbi | pumpswap | 15.3 | 92.5 | no | CONFIRMED_DRAIN |
| 2026-12-06T20:00 | 743N4DMG | pump-fun | 10.3 | 34.6 | no | UNCONFIRMED_BONDING |
| 2026-12-06T20:04 | 3UieEL8S | pumpswap | 13.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T20:09 | FPNKbYKy | pumpswap | 15.1 | 90.5 | no | CONFIRMED_DRAIN |
| 2026-12-06T20:15 | 2dm5pfXE | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T20:17 | E36Lty2q | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T20:18 | B5EkmmaS | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T20:26 | 3ZiTNv8c | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T20:33 | 5ve1r6bJ | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T20:34 | 4eJD9EMH | meteora-damm-v2 | 11.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T20:39 | ETVH1wS9 | meteora-damm-v2 | 11.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T20:50 | H4GxnTdz | meteora-damm-v2 | 10.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T20:53 | AQvVKs1K | meteora-damm-v2 | 11.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T20:57 | 2tJqZcso | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T20:57 | HCb1T7Pn | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T20:59 | 8xyp3CiP | pumpswap | 11.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T21:00 | XBTZwzW1 | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T21:01 | CD1SQo8b | meteora-dbc | 15.4 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-06T21:02 | A517jdH8 | pumpswap | 15.4 | 31.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T21:14 | H1rbg6tV | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T21:16 | 2BoLZXkF | meteora-damm-v2 | 12.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T21:23 | 89UwPmxF | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T21:26 | CfgnRmXa | pumpswap | 10.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T21:34 | 82eZJUwT | meteora-damm-v2 | 14.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T21:40 | AKUmEd9G | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T21:42 | EowyskHN | pumpswap | 12.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T21:45 | FEDocd6n | meteora-dbc | 15.2 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-06T21:50 | 6dyw661a | meteora-damm-v2 | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T22:00 | CH2SvAco | meteora-damm-v2 | 11.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T22:01 | 5fQaMNMb | pumpswap | 15.7 | 35.2 | no | CONFIRMED_DRAIN |
| 2026-12-06T22:04 | 5KrHTgmq | pumpswap | 14.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T22:06 | B7aJ99Zk | pumpswap | 11.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T22:10 | EjcdANE9 | meteora-damm-v2 | 14.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T22:10 | 3xnY1S28 | pumpswap | 14.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T22:18 | 9gADZV1x | pumpswap | 10.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T22:26 | EPLJRMsz | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T22:30 | 3vaNzvwt | pumpswap | 11.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T22:31 | CZDAUT5c | meteora-dbc | 15.3 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-06T22:31 | 5sNLLWRw | meteora-dbc | 10.5 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-06T22:44 | 62vwRChY | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T22:44 | 97H4A4eN | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T22:52 | DPZE4nCe | pumpswap | 14.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T22:52 | CF8RMkNe | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T22:54 | 96TfR3V7 | pumpswap | 14.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T22:56 | CRZnQ2KE | pump-fun | 10.6 | 69.2 | no | UNCONFIRMED_BONDING |
| 2026-12-06T22:56 | BHyBVZAt | pump-fun | 10.6 | 69.2 | no | UNCONFIRMED_BONDING |
| 2026-12-06T22:57 | 38NVJfqo | pumpswap | 12.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T23:01 | 4Z7fkiev | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T23:03 | 7rkFENU9 | pumpswap | 17.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T23:17 | BxkCh7QH | pumpswap | 14.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T23:25 | EEU37ymN | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T23:29 | 2vNTcvYP | pump-fun | 15.1 | 44.3 | no | UNCONFIRMED_BONDING |
| 2026-12-06T23:36 | H6RaFDWR | raydium | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T23:36 | 4STYFgAD | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T23:38 | DxPNdhCk | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T23:51 | 64gdT47x | meteora-dbc | 14.9 | 100.0 | yes | MIGRATION_FALSE |
| 2026-12-06T23:57 | F4RbpVr1 | pumpswap | 14.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T00:01 | DqCjKM9J | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T00:09 | Hpmg4Z4b | pumpswap | 10.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T00:19 | 9LJBZWVN | pumpswap | 14.7 | 87.1 | no | CONFIRMED_DRAIN |
| 2026-12-07T00:31 | MM52PwP3 | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T00:54 | 819HXoF6 | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T01:00 | FJCiUstD | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T01:02 | 4UgNzptu | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T01:09 | B3grFadp | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T01:10 | 7sq23aTE | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T01:10 | 83SDMNe8 | pumpswap | 10.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T01:11 | 9xCXtPje | pumpswap | 15.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T01:12 | FiFMWCdo | pumpswap | 17.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T01:27 | isyjiB2W | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T01:45 | 2e3u1RMU | meteora-damm-v2 | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T01:55 | 3ZTJivYi | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T02:01 | QmpywicR | pumpswap | 14.5 | 93.1 | no | CONFIRMED_DRAIN |
| 2026-12-07T02:01 | J1icSZ7T | pumpswap | 10.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T02:05 | 9kGKYwhq | pumpswap | 15.0 | 41.8 | no | CONFIRMED_DRAIN |
| 2026-12-07T02:17 | HT2Tya4w | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T02:25 | FMc9Eztf | meteora-damm-v2 | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T02:27 | CaYqYEMt | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T02:30 | CMLRhBRy | pumpswap | 15.4 | 34.1 | no | CONFIRMED_DRAIN |
| 2026-12-07T02:32 | 6aS39teK | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T02:43 | HrDrn5ux | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T02:45 | 4vvTL94e | pumpswap | 14.7 | 50.1 | no | CONFIRMED_DRAIN |
| 2026-12-07T02:49 | GZ6FeAGm | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T02:55 | 5m7ai762 | pumpswap | 10.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T03:00 | 36vBGSKR | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |

- Drain classifications: {'STALE_BASELINE': 386, 'CONFIRMED_DRAIN': 556, 'UNCONFIRMED_BONDING': 67, 'MIGRATION_FALSE': 10}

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
| 2026-12-04T18:56 | DKiz4SEN | pumpswap | 61 | 12.1 |
| 2026-12-04T18:57 | GuUQRdFR | pump-fun | 52 | 49.1 |
| 2026-12-04T18:59 | 9zyMAdDy | pump-fun | 51 | 49.5 |
| 2026-12-04T19:11 | Ge5x6Lve | pump-fun | 58 | 49.7 |
| 2026-12-04T19:11 | 4uAMysvx | pump-fun | 60 | 47.9 |
| 2026-12-04T19:29 | 49NmYFoY | pumpswap | 59 | 12.0 |
| 2026-12-04T19:57 | DQ68bGZ8 | pumpswap | 60 | 18.1 |
| 2026-12-04T20:03 | GK5FXsRS | pump-fun | 58 | 45.5 |
| 2026-12-04T20:10 | uWAUoGW8 | pumpswap | 58 | 19.9 |
| 2026-12-04T20:25 | H6dEjpGF | pump-fun | 64 | 47.7 |
| 2026-12-04T20:35 | CfsoRbqw | pump-fun | 52 | 41.1 |
| 2026-12-04T20:37 | HspMFLHh | pumpswap | 54 | 8.7 |
| 2026-12-04T20:38 | 8y26eFFH | pumpswap | 37 | 0.8 |
| 2026-12-04T20:44 | 3fWLkeu7 | pump-fun | 51 | 48.5 |
| 2026-12-04T21:04 | Az43XdSF | pump-fun | 52 | 49.2 |
| 2026-12-04T21:08 | HyjRZAaa | pumpswap | 50 | 7.8 |
| 2026-12-04T21:22 | 7qXsmbHJ | pump-fun | 52 | 49.3 |
| 2026-12-04T21:39 | GXsDPjFg | pumpswap | 37 | 7.9 |
| 2026-12-04T21:50 | Dw4d1QAC | pump-fun | 51 | 49.8 |
| 2026-12-04T21:56 | CafbP1HY | pump-fun | 51 | 49.1 |
| 2026-12-04T21:58 | 91gJmNCC | pump-fun | 60 | 49.2 |
| 2026-12-04T22:06 | 7Lhy5CaM | pump-fun | 52 | 48.9 |
| 2026-12-04T22:13 | DzxsX9m1 | pumpswap | 59 | 12.7 |
| 2026-12-04T22:28 | 6tm92ZfA | pump-fun | 65 | 48.0 |
| 2026-12-04T22:29 | AUWsi14w | pumpswap | 68 | 6.1 |
| 2026-12-04T22:38 | FWcXmDkn | pumpswap | 68 | 1.4 |
| 2026-12-04T22:48 | 96C7uiFY | pumpswap | 62 | 8.4 |
| 2026-12-04T22:49 | CDkgHqwn | pumpswap | 58 | 8.6 |
| 2026-12-04T23:00 | 8uGsewSk | pump-fun | 58 | 49.6 |
| 2026-12-04T23:16 | E2JW6ACq | pump-fun | 56 | 47.9 |
| 2026-12-04T23:30 | CveA7CwX | pumpswap | 58 | 10.1 |
| 2026-12-05T00:07 | 22oVwKz4 | pump-fun | 66 | 49.8 |
| 2026-12-05T00:12 | 5g2E5t75 | pumpswap | 34 | 7.1 |
| 2026-12-05T00:15 | 816f29Z4 | meteora-dbc | 45 | 0.0 |
| 2026-12-05T00:19 | 8feJ1Set | pump-fun | 58 | 46.9 |
| 2026-12-05T00:39 | AdG9sJsD | pump-fun | 55 | 49.1 |
| 2026-12-05T00:59 | 739hDoYU | pumpswap | 61 | 7.0 |
| 2026-12-05T01:05 | BsztqeTN | pump-fun | 51 | 46.1 |
| 2026-12-05T01:11 | 4nxYkE8H | pumpswap | 64 | 4.7 |
| 2026-12-05T01:15 | 39ajpDwL | pump-fun | 56 | 49.4 |
| 2026-12-05T01:17 | DXQBo8dj | pumpswap | 61 | 2.7 |
| 2026-12-05T01:18 | 4K9TkrBw | pumpswap | 68 | 8.5 |
| 2026-12-05T01:21 | 9wj5iXuT | pumpswap | 59 | 3.3 |
| 2026-12-05T01:24 | ESKJFEHv | pump-fun | 59 | 46.7 |
| 2026-12-05T01:30 | DUH3L8rh | pump-fun | 53 | 47.6 |
| 2026-12-05T01:32 | 7HBrg2VK | pump-fun | 50 | 43.6 |
| 2026-12-05T01:58 | 6F1qfeSH | pumpswap | 58 | 15.0 |
| 2026-12-05T02:05 | Hs7H9q7Y | pumpswap | 55 | 12.1 |
| 2026-12-05T02:16 | 2CbqMNvb | pump-fun | 53 | 47.3 |
| 2026-12-05T02:26 | Gsv3Gjii | pump-fun | 51 | 46.2 |
| 2026-12-05T02:37 | AoRCXZfV | pumpswap | 63 | 20.1 |
| 2026-12-05T02:45 | 3nvYiK9m | raydium | 35 | 22.7 |
| 2026-12-05T03:00 | HYdnXdaH | pumpswap | 59 | 12.7 |
| 2026-12-05T03:06 | 4xyY6m96 | pumpswap | 37 | 5.6 |
| 2026-12-05T03:36 | 6FCdyXeo | pumpswap | 57 | 8.4 |
| 2026-12-05T03:40 | Uf5wxeuf | pumpswap | 70 | 15.7 |
| 2026-12-05T03:57 | A6krqhJ5 | pumpswap | 61 | 12.1 |
| 2026-12-05T03:58 | 5pmFnrMs | pumpswap | 61 | 8.1 |
| 2026-12-05T04:26 | E3Ej4Arj | pumpswap | 60 | 8.4 |
| 2026-12-05T04:42 | 87kAkTww | pump-fun | 50 | 49.7 |
| 2026-12-05T04:48 | ByULCyf6 | pumpswap | 60 | 19.1 |
| 2026-12-05T04:49 | FdW2Sfzt | pumpswap | 67 | 8.2 |
| 2026-12-05T04:56 | 6t3iqQNG | pump-fun | 55 | 48.9 |
| 2026-12-05T05:01 | HshYY4pK | raydium-clmm | 90 | 3.1 |
| 2026-12-05T05:02 | Dd3iYpGd | pumpswap | 64 | 6.4 |
| 2026-12-05T05:04 | vad9TUk1 | pump-fun | 62 | 47.7 |
| 2026-12-05T05:21 | 2hg4TESL | pumpswap | 58 | 8.2 |
| 2026-12-05T05:39 | GhdSC4Zs | pumpswap | 54 | 20.2 |
| 2026-12-05T05:42 | 3RD24ej3 | pumpswap | 56 | 3.4 |
| 2026-12-05T05:56 | 8KNTQ6QT | pump-fun | 51 | 49.6 |
| 2026-12-05T06:02 | 7zPEoq8h | pump-fun | 50 | 50.0 |
| 2026-12-05T06:03 | vh8WquFH | pumpswap | 59 | 11.6 |
| 2026-12-05T06:28 | G1szVq4L | pumpswap | 59 | 12.6 |
| 2026-12-05T07:07 | JrYojvse | pumpswap | 35 | 17.7 |
| 2026-12-05T07:12 | BMiuYTLG | pump-fun | 53 | 48.6 |
| 2026-12-05T07:14 | 7Jsr7zWr | pump-fun | 55 | 47.6 |
| 2026-12-05T07:26 | DpxDqpMy | pumpswap | 70 | 2.2 |
| 2026-12-05T07:29 | BH5m7uJY | pumpswap | 37 | 5.9 |
| 2026-12-05T07:30 | aza7DVVr | pump-fun | 58 | 48.5 |
| 2026-12-05T07:37 | FWvHazr3 | pumpswap | 56 | 30.1 |
| 2026-12-05T07:47 | Grw8qD1Z | pump-fun | 53 | 49.1 |
| 2026-12-05T07:56 | JE3rPxHG | meteora-dbc | 64 | 50.0 |
| 2026-12-05T07:56 | Aq1HmCZj | pumpswap | 60 | 12.0 |
| 2026-12-05T08:04 | 5WDnCT9q | pumpswap | 74 | 29.4 |
| 2026-12-05T08:05 | GhtEunuU | pumpswap | 33 | 13.0 |
| 2026-12-05T08:12 | FZdcKAQ3 | pumpswap | 58 | 3.7 |
| 2026-12-05T08:14 | 3KPY7Dd7 | pump-fun | 63 | 49.3 |
| 2026-12-05T08:22 | 7uAvGxVc | pumpswap | 57 | 11.7 |
| 2026-12-05T08:54 | AkAKxkV9 | pump-fun | 64 | 49.5 |
| 2026-12-05T09:41 | 2Lf1qBYY | pumpswap | 54 | 45.4 |
| 2026-12-05T09:41 | 3vChRXvd | pumpswap | 36 | 5.6 |
| 2026-12-05T09:44 | Hmx8njed | pump-fun | 57 | 40.8 |
| 2026-12-05T10:15 | 3tWy64ex | pumpswap | 54 | 14.7 |
| 2026-12-05T10:26 | AzBGboUJ | pump-fun | 53 | 49.8 |
| 2026-12-05T10:27 | HkS2U1U8 | pumpswap | 69 | 3.5 |
| 2026-12-05T10:30 | 4ZiaJQjE | pumpswap | 69 | 2.0 |
| 2026-12-05T10:48 | 8jwSspDG | pump-fun | 56 | 48.6 |
| 2026-12-05T10:50 | C2rq6r6B | raydium-clmm | 62 | 50.0 |
| 2026-12-05T10:56 | AdcyR6ZA | pumpswap | 59 | 7.3 |
| 2026-12-05T10:57 | 8G9zPMhf | pumpswap | 35 | 24.1 |
| 2026-12-05T11:04 | 4j8CSKbz | pumpswap | 51 | 6.1 |
| 2026-12-05T11:07 | 2m2edoDY | pumpswap | 64 | 10.2 |
| 2026-12-05T11:09 | B9fQ5RNL | pumpswap | 32 | 11.6 |
| 2026-12-05T11:14 | 2esuETry | pump-fun | 57 | 47.4 |
| 2026-12-05T11:15 | FyBLbxR2 | pumpswap | 74 | 29.1 |
| 2026-12-05T11:33 | J7PbpRgn | pumpswap | 51 | 8.4 |
| 2026-12-05T11:46 | 4ddx8r1W | pump-fun | 69 | 47.7 |
| 2026-12-05T11:47 | 9Ygn5kRp | pumpswap | 63 | 14.0 |
| 2026-12-05T11:54 | BJM3e2Tp | pump-fun | 57 | 49.3 |
| 2026-12-05T11:54 | FtUAWUEV | pumpswap | 32 | 41.2 |
| 2026-12-05T11:55 | Cxscn87K | pumpswap | 70 | 13.1 |
| 2026-12-05T12:02 | BTDs8Mp7 | pump-fun | 61 | 48.2 |
| 2026-12-05T12:06 | D5wxhtmz | pumpswap | 59 | 14.8 |
| 2026-12-05T12:08 | 2qLASpJE | pump-fun | 52 | 49.6 |
| 2026-12-05T12:12 | 9uk53h54 | pumpswap | 60 | 10.6 |
| 2026-12-05T12:41 | 7offh2rP | pumpswap | 60 | 11.9 |
| 2026-12-05T12:42 | 2P3Rh9YZ | pumpswap | 50 | 0.6 |
| 2026-12-05T12:44 | ApZbghAS | pump-fun | 56 | 48.2 |
| 2026-12-05T12:59 | 2VNbz9Qt | pumpswap | 74 | 24.1 |
| 2026-12-05T13:34 | 4yygV3uw | pumpswap | 34 | 8.9 |
| 2026-12-05T13:38 | AqxaDyDG | pump-fun | 67 | 46.5 |
| 2026-12-05T13:42 | 9qrZkqne | pumpswap | 29 | 50.0 |
| 2026-12-05T14:10 | GEqG1UgU | pump-fun | 53 | 47.3 |
| 2026-12-05T14:22 | GqJVt7Pw | pump-fun | 50 | 48.4 |
| 2026-12-05T14:44 | FjbkbAfd | pump-fun | 62 | 49.5 |
| 2026-12-05T14:46 | DtGUPcBw | pumpswap | 36 | 1.2 |
| 2026-12-05T14:54 | 4JQhz3Fz | pump-fun | 50 | 49.6 |
| 2026-12-05T15:04 | 5s1njbFq | pump-fun | 61 | 48.9 |
| 2026-12-05T15:07 | HK9ff8Ht | pumpswap | 70 | 8.1 |
| 2026-12-05T15:44 | GSt6whq4 | pumpswap | 56 | 21.7 |
| 2026-12-05T16:03 | Cgo9HYGZ | pump-fun | 60 | 49.5 |
| 2026-12-05T16:05 | DnkB5njj | pump-fun | 51 | 44.0 |
| 2026-12-05T16:13 | Cwx3JxNH | pumpswap | 31 | 20.8 |
| 2026-12-05T16:13 | 4234BKkB | pump-fun | 61 | 48.5 |
| 2026-12-05T16:27 | GNN3gzGx | pump-fun | 62 | 48.9 |
| 2026-12-05T16:37 | Eq3gV1vU | pumpswap | 69 | 5.9 |
| 2026-12-05T16:37 | 9nkbz8cX | pumpswap | 56 | 35.6 |
| 2026-12-05T16:45 | FfCaZUrz | pumpswap | 59 | 17.2 |
| 2026-12-05T16:57 | 4VMVzhzZ | pump-fun | 54 | 49.0 |
| 2026-12-05T16:59 | 7Ye7BWht | pump-fun | 55 | 47.8 |
| 2026-12-05T17:03 | 4sXNwqDb | pump-fun | 57 | 47.5 |
| 2026-12-05T17:06 | ADw8ZEar | pumpswap | 58 | 13.7 |
| 2026-12-05T17:18 | 4Yz6NEPk | pumpswap | 60 | 9.2 |
| 2026-12-05T17:24 | 6qm97ekC | pumpswap | 69 | 9.9 |
| 2026-12-05T17:25 | Fj2EDG4x | pump-fun | 62 | 48.5 |
| 2026-12-05T17:28 | EMgN5VAu | pumpswap | 59 | 12.0 |
| 2026-12-05T17:29 | E8xBNB1G | pump-fun | 52 | 47.9 |
| 2026-12-05T17:31 | AhhTbgWu | pumpswap | 63 | 9.6 |
| 2026-12-05T17:31 | 4Xjjk9T3 | pump-fun | 56 | 49.0 |
| 2026-12-05T17:37 | 7uBHvYmR | pumpswap | 69 | 8.4 |
| 2026-12-05T17:48 | 9yVyut9M | pump-fun | 52 | 49.7 |
| 2026-12-05T17:52 | H7FWYWJH | pumpswap | 68 | 5.9 |
| 2026-12-05T18:00 | DfHVM2XJ | pump-fun | 50 | 48.1 |
| 2026-12-05T18:46 | 9G3M3qBh | stonkfun | 56 | 3.1 |
| 2026-12-05T18:48 | 2QLu1Yn8 | pump-fun | 53 | 49.5 |
| 2026-12-05T18:48 | 6NSzNCPY | pump-fun | 55 | 49.2 |
| 2026-12-05T19:25 | FX3gaXY5 | pumpswap | 68 | 5.6 |
| 2026-12-05T19:36 | 2vUE3VcT | pumpswap | 34 | 11.2 |
| 2026-12-05T19:39 | JBe74C8P | pumpswap | 57 | 18.6 |
| 2026-12-05T19:55 | 7u5XKP5f | pump-fun | 52 | 49.8 |
| 2026-12-05T20:14 | Du1LPGnb | pumpswap | 60 | 14.5 |
| 2026-12-05T20:17 | 9ob15N9F | pumpswap | 37 | 7.9 |
| 2026-12-05T20:17 | 5j3hCeoz | pump-fun | 53 | 45.9 |
| 2026-12-05T20:19 | 3uk6S8wR | pumpswap | 70 | 1.9 |
| 2026-12-05T20:21 | FVfkKddJ | pumpswap | 69 | 1.4 |
| 2026-12-05T20:23 | FgpYUFZV | pumpswap | 34 | 14.0 |
| 2026-12-05T20:23 | FqciZner | pumpswap | 59 | 9.1 |
| 2026-12-05T20:33 | BS5z6GcL | pump-fun | 57 | 48.4 |
| 2026-12-05T20:35 | AR5sF15i | pump-fun | 51 | 48.2 |
| 2026-12-05T20:36 | HZY8Hk4g | pumpswap | 69 | 6.0 |
| 2026-12-05T20:40 | FxpwNmYe | pumpswap | 31 | 22.1 |
| 2026-12-05T21:21 | GH32F8dc | pumpswap | 59 | 13.1 |
| 2026-12-05T21:32 | DeeVPTou | pump-fun | 52 | 49.3 |
| 2026-12-05T21:35 | 4oTyGEUK | pumpswap | 58 | 7.2 |
| 2026-12-05T22:35 | gV6QNfRP | pump-fun | 54 | 49.1 |
| 2026-12-05T22:44 | 4Hay7LYQ | pump-fun | 53 | 48.9 |
| 2026-12-05T22:57 | C6nJE5at | pumpswap | 29 | 50.0 |
| 2026-12-05T23:01 | 3Hvg4tBk | pump-fun | 53 | 48.5 |
| 2026-12-05T23:03 | FqUwcJ6H | pumpswap | 61 | 8.4 |
| 2026-12-05T23:05 | 6omgM8RP | pumpswap | 54 | 19.4 |
| 2026-12-05T23:22 | ENsHxx2i | pumpswap | 60 | 12.4 |
| 2026-12-05T23:31 | BLdimHFd | pumpswap | 33 | 21.2 |
| 2026-12-06T00:12 | 452XC2Z1 | pumpswap | 57 | 5.1 |
| 2026-12-06T00:13 | Ds7QzDx2 | pumpswap | 37 | 12.3 |
| 2026-12-06T00:16 | DKHMqAYb | pump-fun | 52 | 49.5 |
| 2026-12-06T00:16 | CLqvNKQh | pumpswap | 69 | 4.2 |
| 2026-12-06T00:22 | DKQ4bhyw | pump-fun | 50 | 49.3 |
| 2026-12-06T00:30 | Ant3X3c4 | pumpswap | 58 | 9.7 |
| 2026-12-06T00:55 | 42gsss2d | pump-fun | 62 | 49.9 |
| 2026-12-06T01:04 | H2Ssd6vx | pumpswap | 60 | 2.4 |
| 2026-12-06T01:22 | 57BExYyT | pumpswap | 58 | 10.9 |
| 2026-12-06T01:26 | 28tV7Ge6 | pump-fun | 57 | 49.3 |
| 2026-12-06T01:34 | 9ieocAxy | pumpswap | 50 | 7.6 |
| 2026-12-06T01:55 | CVQoWkHj | pumpswap | 54 | 18.2 |
| 2026-12-06T01:57 | 3ncGPvdX | pumpswap | 35 | 5.2 |
| 2026-12-06T02:20 | 7uPwj9eS | pumpswap | 70 | 2.8 |
| 2026-12-06T02:29 | D5LUasC7 | pump-fun | 55 | 46.0 |
| 2026-12-06T02:31 | 8AEEC5fp | pump-fun | 51 | 49.7 |
| 2026-12-06T02:33 | DcfzMN6n | pump-fun | 60 | 49.0 |
| 2026-12-06T02:34 | BtQ7rbi8 | pumpswap | 37 | 12.1 |
| 2026-12-06T02:42 | 5MCM8z2N | raydium-launchlab | 50 | 0.2 |
| 2026-12-06T02:46 | AxbSqzYV | pumpswap | 72 | 18.7 |
| 2026-12-06T02:49 | D6u7WX8j | pump-fun | 53 | 48.5 |
| 2026-12-06T02:57 | 328k4Ydm | pumpswap | 55 | 10.2 |
| 2026-12-06T02:58 | EDE8fpDW | pumpswap | 52 | 42.4 |
| 2026-12-06T02:59 | G3QHKMEz | pumpswap | 33 | 0.0 |
| 2026-12-06T03:28 | J3Z87Jy3 | pumpswap | 70 | 8.2 |
| 2026-12-06T03:51 | 49mknaJE | pump-fun | 62 | 47.1 |
| 2026-12-06T03:53 | GrKfcfY9 | pumpswap | 59 | 5.6 |
| 2026-12-06T04:08 | K6QjJsQu | pump-fun | 55 | 49.0 |
| 2026-12-06T04:27 | 9R4empFu | pumpswap | 33 | 25.9 |
| 2026-12-06T04:29 | 5ELLRY3h | pumpswap | 54 | 11.1 |
| 2026-12-06T04:32 | CWRyGiez | pump-fun | 53 | 49.6 |
| 2026-12-06T04:32 | DFuJZkoz | pumpswap | 50 | 5.7 |
| 2026-12-06T04:34 | E5G5bUQk | pump-fun | 56 | 49.7 |
| 2026-12-06T04:40 | HJENV698 | pump-fun | 53 | 49.1 |
| 2026-12-06T04:42 | DnMuuKAZ | pumpswap | 56 | 15.7 |
| 2026-12-06T04:54 | 47JXNrCm | pump-fun | 57 | 48.7 |
| 2026-12-06T04:57 | Gk8KsJ73 | pumpswap | 58 | 21.9 |
| 2026-12-06T05:04 | GvWuHPAF | pump-fun | 54 | 49.5 |
| 2026-12-06T05:06 | GKNby9NV | pumpswap | 53 | 21.4 |
| 2026-12-06T05:11 | BYybjxtr | pumpswap | 33 | 8.7 |
| 2026-12-06T05:16 | 8ZxTdrq8 | pump-fun | 59 | 48.6 |
| 2026-12-06T05:19 | 61eB8fRH | pumpswap | 78 | 1.2 |
| 2026-12-06T05:22 | AufAuSxL | pump-fun | 52 | 49.6 |
| 2026-12-06T05:22 | 6UjCxnxk | pump-fun | 55 | 49.5 |
| 2026-12-06T05:25 | BeJeLtJH | pumpswap | 62 | 17.3 |
| 2026-12-06T05:26 | DMjgZZCQ | pumpswap | 37 | 9.4 |
| 2026-12-06T05:30 | 2KqrijeR | pumpswap | 70 | 1.1 |
| 2026-12-06T05:31 | 3m42M6hC | pumpswap | 33 | 21.8 |
| 2026-12-06T05:34 | EH6i8GVA | pumpswap | 69 | 9.8 |
| 2026-12-06T05:45 | 71KRCtCg | pumpswap | 50 | 6.6 |
| 2026-12-06T06:00 | EV1YFyuM | pumpswap | 69 | 3.6 |
| 2026-12-06T06:02 | 8a74hUPn | pump-fun | 54 | 49.6 |
| 2026-12-06T06:06 | CG9kN4kw | pump-fun | 52 | 48.1 |
| 2026-12-06T06:16 | CFwciABH | pump-fun | 53 | 49.2 |
| 2026-12-06T06:26 | Hm4LNjQr | pump-fun | 58 | 48.9 |
| 2026-12-06T06:28 | A42PEJSn | pumpswap | 55 | 11.2 |
| 2026-12-06T06:31 | 2HX3EzTZ | pumpswap | 70 | 8.9 |
| 2026-12-06T06:36 | A4raFP22 | pumpswap | 32 | 8.6 |
| 2026-12-06T06:36 | jP9buA8E | pump-fun | 52 | 45.8 |
| 2026-12-06T06:37 | GygsYwF5 | pumpswap | 35 | 11.0 |
| 2026-12-06T06:49 | 92cGwS4A | pumpswap | 32 | 13.3 |
| 2026-12-06T07:10 | JBS6sLhG | pumpswap | 52 | 11.4 |
| 2026-12-06T07:17 | EXjkMq5A | pumpswap | 70 | 5.5 |
| 2026-12-06T07:19 | CvA8jKtA | pumpswap | 53 | 17.3 |
| 2026-12-06T07:21 | EK8EQCWJ | pumpswap | 50 | 24.1 |
| 2026-12-06T07:30 | Gf1nepbE | pumpswap | 35 | 10.3 |
| 2026-12-06T07:33 | 7NndjHjj | pump-fun | 51 | 48.1 |
| 2026-12-06T07:59 | JCAyh8Vy | pumpswap | 37 | 9.0 |
| 2026-12-06T07:59 | 5or2uzp6 | pumpswap | 58 | 9.5 |
| 2026-12-06T08:18 | 4Na34JpW | pump-fun | 52 | 49.6 |
| 2026-12-06T08:49 | FA2RY9CY | pumpswap | 63 | 6.4 |
| 2026-12-06T08:54 | 4TkmuBer | meteora-damm-v2 | 62 | 6.5 |
| 2026-12-06T08:55 | 56crhc9M | pumpswap | 64 | 4.5 |
| 2026-12-06T08:58 | HNcbbgnE | pumpswap | 58 | 7.4 |
| 2026-12-06T08:59 | 5n25ufR6 | pumpswap | 64 | 22.3 |
| 2026-12-06T09:11 | nVWHd9j1 | pump-fun | 51 | 48.3 |
| 2026-12-06T09:11 | 8Sc6juxD | pump-fun | 54 | 49.5 |
| 2026-12-06T09:14 | 6jGiJKey | pumpswap | 70 | 2.7 |
| 2026-12-06T09:16 | 29ZudAJm | pump-fun | 55 | 49.8 |
| 2026-12-06T09:36 | 5qgW1i9L | pumpswap | 70 | 3.2 |
| 2026-12-06T09:40 | 5Cj2DQnX | pumpswap | 32 | 32.4 |
| 2026-12-06T09:44 | AZvomHSG | pump-fun | 52 | 48.0 |
| 2026-12-06T10:01 | 9focskjs | pumpswap | 57 | 4.2 |
| 2026-12-06T10:03 | BLZszmu6 | pumpswap | 59 | 14.3 |
| 2026-12-06T10:09 | 3Q24KXy7 | pumpswap | 35 | 11.1 |
| 2026-12-06T10:17 | Fcp4Q27z | pumpswap | 71 | 13.7 |
| 2026-12-06T10:37 | DPkPjSzY | pump-fun | 52 | 48.3 |
| 2026-12-06T10:39 | Bu9k8wyR | pumpswap | 35 | 22.1 |
| 2026-12-06T10:41 | 3GTU9oQm | pumpswap | 34 | 23.8 |
| 2026-12-06T10:44 | 2AmNoWEh | pumpswap | 35 | 1.7 |
| 2026-12-06T10:53 | G7tF1bwg | pumpswap | 64 | 3.5 |
| 2026-12-06T11:05 | ASLcXV5c | pumpswap | 63 | 3.6 |
| 2026-12-06T11:09 | DTjcJq7S | pump-fun | 56 | 49.0 |
| 2026-12-06T11:10 | A2MZsoxN | pumpswap | 68 | 4.4 |
| 2026-12-06T11:11 | 3i3gsJi5 | pumpswap | 64 | 6.4 |
| 2026-12-06T11:13 | 2jwc4nJP | pump-fun | 52 | 49.8 |
| 2026-12-06T11:24 | 4QxcR7Gq | pumpswap | 70 | 10.4 |
| 2026-12-06T11:29 | 97AQpnEd | pumpswap | 33 | 30.1 |
| 2026-12-06T11:41 | GSq8x23D | pumpswap | 59 | 13.5 |
| 2026-12-06T11:43 | 5XsAW3r1 | pump-fun | 51 | 47.0 |
| 2026-12-06T11:47 | DYGpUXow | pumpswap | 76 | 6.5 |
| 2026-12-06T11:55 | DrboN43c | pump-fun | 51 | 49.2 |
| 2026-12-06T11:57 | GLj441U4 | pump-fun | 62 | 48.3 |
| 2026-12-06T12:01 | 3evVEa14 | pump-fun | 51 | 47.9 |
| 2026-12-06T12:01 | DSRYa4N2 | pumpswap | 60 | 10.8 |
| 2026-12-06T12:02 | CmjFpXUf | pumpswap | 55 | 35.7 |
| 2026-12-06T12:35 | At52kFfJ | pumpswap | 60 | 11.6 |
| 2026-12-06T12:49 | Bqnv9YGM | pumpswap | 60 | 15.8 |
| 2026-12-06T12:55 | Hmfy3yp5 | pump-fun | 59 | 49.7 |
| 2026-12-06T13:03 | 8kzvukAU | pump-fun | 51 | 49.5 |
| 2026-12-06T13:06 | 2utjaXqq | pumpswap | 63 | 14.9 |
| 2026-12-06T13:26 | 6Au38WdF | pumpswap | 53 | 11.1 |
| 2026-12-06T13:33 | 5ciZQovq | pump-fun | 51 | 49.6 |
| 2026-12-06T14:05 | A64kPR54 | pumpswap | 53 | 10.5 |
| 2026-12-06T14:28 | FUtGixAf | pumpswap | 37 | 7.2 |
| 2026-12-06T14:48 | 9g86ugFr | pumpswap | 35 | 12.9 |
| 2026-12-06T15:03 | 6oegMUWB | pumpswap | 58 | 8.9 |
| 2026-12-06T15:16 | 5CtCVZG3 | pumpswap | 61 | 15.4 |
| 2026-12-06T15:26 | Aqy79X6U | pumpswap | 61 | 5.1 |
| 2026-12-06T15:54 | J2W9862v | pump-fun | 51 | 49.6 |
| 2026-12-06T15:55 | 9bj4nhGj | pumpswap | 60 | 11.1 |
| 2026-12-06T16:15 | 8vuHkqtc | pump-fun | 57 | 47.6 |
| 2026-12-06T16:18 | F5Ekzter | pump-fun | 72 | 48.8 |
| 2026-12-06T16:19 | HTKBMSb6 | pumpswap | 59 | 8.3 |
| 2026-12-06T16:21 | Fqix1Z5M | pumpswap | 73 | 14.6 |
| 2026-12-06T16:41 | DdBFPbfc | meteora-dbc | 56 | 0.0 |
| 2026-12-06T16:57 | 9V5V5fWT | pump-fun | 56 | 50.3 |
| 2026-12-06T17:06 | Br8zUBxb | pumpswap | 35 | 10.5 |
| 2026-12-06T17:08 | BgccnQ7T | pumpswap | 59 | 9.1 |
| 2026-12-06T17:20 | 3fUcjPiA | pump-fun | 51 | 49.5 |
| 2026-12-06T17:24 | Hf5xzhLU | pumpswap | 68 | 9.3 |
| 2026-12-06T17:49 | 9TRji8MM | pump-fun | 54 | 49.6 |
| 2026-12-06T17:57 | 5puZYEFA | pump-fun | 60 | 49.5 |
| 2026-12-06T18:09 | AC8QTEgQ | pump-fun | 53 | 49.4 |
| 2026-12-06T18:11 | 2Stbr4eM | pump-fun | 62 | 48.3 |
| 2026-12-06T18:14 | AUehrmuC | pumpswap | 57 | 42.1 |
| 2026-12-06T18:50 | 3frQ2p16 | pumpswap | 37 | 4.2 |
| 2026-12-06T18:55 | H9QbneeN | pump-fun | 51 | 49.0 |
| 2026-12-06T19:07 | BiHwTbF6 | pumpswap | 60 | 8.9 |
| 2026-12-06T19:22 | GQkrX94P | pumpswap | 70 | 1.9 |
| 2026-12-06T19:22 | FJDtAddG | pumpswap | 60 | 13.4 |
| 2026-12-06T19:31 | CZgz67Ly | pump-fun | 54 | 49.7 |
| 2026-12-06T19:34 | JD9P1RYX | pumpswap | 51 | 10.4 |
| 2026-12-06T19:49 | CLBmm8MW | pump-fun | 60 | 48.0 |
| 2026-12-06T19:51 | GAhP9ExQ | pump-fun | 50 | 49.6 |
| 2026-12-06T20:00 | 743N4DMG | pump-fun | 55 | 37.7 |
| 2026-12-06T20:17 | 26nmTrcF | pump-fun | 59 | 48.4 |
| 2026-12-06T20:19 | 2YHSC7Qz | pump-fun | 56 | 47.1 |
| 2026-12-06T20:35 | Hjiv1rD4 | pump-fun | 57 | 49.8 |
| 2026-12-06T20:35 | DBHEu9kV | pump-fun | 50 | 49.8 |
| 2026-12-06T20:38 | 6hYaJLZy | pumpswap | 71 | 7.3 |
| 2026-12-06T20:52 | Dc87Wg3e | pump-fun | 50 | 49.6 |
| 2026-12-06T21:14 | H1rbg6tV | pumpswap | 29 | 21.5 |
| 2026-12-06T21:27 | DLMghqoX | pumpswap | 60 | 10.6 |
| 2026-12-06T21:28 | 9LaY9bia | pump-fun | 51 | 49.3 |
| 2026-12-06T21:32 | 7sgF7d9T | pump-fun | 62 | 45.7 |
| 2026-12-06T21:32 | 7UR7rMpX | pump-fun | 60 | 49.6 |
| 2026-12-06T21:44 | 8JBaSxhr | pumpswap | 60 | 9.1 |
| 2026-12-06T21:52 | C8oWUqwm | pumpswap | 58 | 9.1 |
| 2026-12-06T21:57 | 7jBDCdhY | pump-fun | 58 | 48.1 |
| 2026-12-06T22:15 | CPpm3BsW | pump-fun | 51 | 49.7 |
| 2026-12-06T22:20 | 9PPB2K7U | pumpswap | 66 | 2.2 |
| 2026-12-06T22:29 | 31wwvcjs | pumpswap | 71 | 6.6 |
| 2026-12-06T22:52 | DPZE4nCe | pumpswap | 36 | 15.0 |
| 2026-12-06T23:37 | FMWtE6yV | pumpswap | 54 | 42.2 |
| 2026-12-07T00:28 | 5AzUmesn | raydium-clmm | 77 | 18.1 |
| 2026-12-07T00:46 | DSDa8E2f | pumpswap | 58 | 9.7 |
| 2026-12-07T00:52 | FX17yLCS | pumpswap | 64 | 6.9 |
| 2026-12-07T01:00 | EW1REwea | pump-fun | 52 | 48.0 |
| 2026-12-07T01:00 | FJCiUstD | pumpswap | 35 | 10.0 |
| 2026-12-07T01:18 | E32a67NH | pump-fun | 54 | 45.3 |
| 2026-12-07T01:18 | 3hRzsbfd | pump-fun | 56 | 49.7 |
| 2026-12-07T01:45 | CVra1Rco | pumpswap | 60 | 1.0 |
| 2026-12-07T02:00 | H6FSrN5Q | pump-fun | 62 | 49.5 |
| 2026-12-07T02:26 | 6g31Epe1 | pump-fun | 52 | 49.4 |
| 2026-12-07T02:32 | 6aS39teK | pumpswap | 36 | 11.9 |
| 2026-12-07T02:36 | J39c93ic | pump-fun | 54 | 47.6 |
| 2026-12-07T02:48 | 2P677KmP | pump-fun | 59 | 48.3 |
| 2026-12-07T02:51 | AqkieM2x | pumpswap | 59 | 21.5 |

## CoinGecko call budget

- Snapshots stored (one per CoinGecko fetch): 108021
- Active hours: 48.1; fetch rate: 2243.5/hour
- Projected fetches by 15 Dec 18:00 WIB at current rate: 556,349 of 500,000 Analyst calls

## Watchlist health (current)

- Tracked by kind: {'nursery': 30, 'opp': 7, 'watch': 21}
- Tracked pools whose latest reserve is under $500: 0

## Gate criteria

| Criterion | Result | Measured |
|---|---|---|
| Censored opportunity share under 30% | FAIL | 69.5% |
| At least 10 labelled opportunity pools | PASS | 65 |
| Opportunity precision at least 50% | PASS | 63.1% |
| Zero stale-baseline drain alerts | FAIL | 386 |
| Migration-false drains under 50% of drain pools | PASS | 1.0% |

**Gate verdict: FAIL** (3/5 criteria). A FAIL names the specific defect to fix before the next gate; it is not a verdict on the hackathon entry itself.
