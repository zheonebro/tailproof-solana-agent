# TailProof frenzy-era

- Generated: 2026-12-11T05:00:46.921477+00:00 (UTC) by `tools/evaluate_gate.py` (read-only, local data only)
- Database: `tailproof.db`; decisions evaluated: 197920 of 225050 stored; era filter: decisions at/after 2026-12-04T18:50:30+00:00
- Snapshot span: 2026-12-09T04:35:03.655980+00:00 to 2026-12-11T04:59:24.625749+00:00 (63328 snapshots)
- Active segments (gap > 30m splits): 1; active hours: 48.4
  - 2026-12-09T04:35:03.655980+00:00 .. 2026-12-11T04:59:24.625749+00:00

## Decision distribution

| Decision | Decisions | Unique pools | Alerts sent | With memo receipt |
|---|---:|---:|---:|---:|
| ALERT_OPPORTUNITY | 21874 | 194 | 1015 | 1006 |
| ALERT_RISK | 2264 | 2193 | 2207 | 2207 |
| WATCHLIST | 168822 | 5996 | 0 | 0 |
| IGNORE | 4960 | 4355 | 0 | 0 |

## ALERT_OPPORTUNITY outcomes (first alert per pool)

Labels from reserve samples after the first alert: SURVIVED60/30 = reserve at the 60/30-minute horizon at least 50% of alert reserve; DRAINED = reserve fell under 10% of alert reserve within 3 hours with no successor pool; MIGRATED = reserve collapsed but a same-token successor pool held at least $500; DECLINED = last sample inside 3 hours between 10% and 50%; CENSORED = no sample at least 30 minutes after the alert.

| First alert (UTC) | Pool | DEX | Score | Age m | Tx | Top10 % | Buy/Sell impact % | Reserve $ | Label |
|---|---|---|---:|---:|---:|---:|---|---:|---|
| 2026-12-04T18:50 | 3XmVEeNA QI / SOL | raydium-clmm | 83 | 1109.0 | 1109 | 15.2 | 0.35/0.23 | 44674.0 | CENSORED |
| 2026-12-04T18:50 | BW6QDjTJ QI / SOL | pumpswap | 89 | 976.9 | 10185 | 25.1 | 0.1/0.79 | 116823.0 | SURVIVED60 |
| 2026-12-04T18:50 | Bk9SuH2q CLAUDIA / SOL | pumpswap | 77 | 98.1 | 744 | 16.2 | 0.06/1.32 | 32060.0 | CENSORED |
| 2026-12-04T18:51 | uWAUoGW8 G0TF / SOL | pumpswap | 80 | 35.6 | 7020 | 17.8 | 0.0/1.56 | 103287.0 | CENSORED |
| 2026-12-04T19:02 | 6QBZTrQj Jesus / SOL | pumpswap | 76 | 809.5 | 9279 | 21.9 | 0.0/2.38 | 76525.0 | SURVIVED60 |
| 2026-12-04T19:52 | 8J8PNi7n Suzy / SOL | pumpswap | 75 | 441.3 | 828 | 21.8 | 0.51/1.64 | 38471.0 | SURVIVED60 |
| 2026-12-04T20:18 | 8P3j8nWH OPCAT / WBTC | pumpswap | 75 | 1377.9 | 360 | 39.9 | 0.44/1.57 | 24395.0 | DECLINED |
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
| 2026-12-07T01:52 | BWHNdMnd CATE / SOL | pumpswap | 75 | 137.3 | 1337 | 28.4 | 0.55/0.62 | 41504.0 | DRAINED |
| 2026-12-07T02:11 | 4vvTL94e QRL / SOL | pumpswap | 79 | 47.4 | 13536 | 16.1 | 0.3/0.43 | 174988.0 | SURVIVED30 |
| 2026-12-07T02:30 | AqkieM2x ACR / SOL | pumpswap | 78 | 30.0 | 7240 | 24.0 | 0.0/1.52 | 108907.0 | CENSORED |
| 2026-12-07T02:31 | APdpFarT GOTF / SOL | pumpswap | 89 | 30.3 | 23 | 20.7 | 0.95/0.0 | 203310.0 | SURVIVED60 |
| 2026-12-07T02:33 | 36vBGSKR VIND / SOL | pumpswap | 78 | 87.0 | 1325 | 34.5 | 0.27/0.83 | 49069.0 | DRAINED |
| 2026-12-07T02:43 | 4jMyuPXz PumpFrog / SOL | pumpswap | 75 | 31.9 | 12546 | 23.2 | 0.78/1.33 | 73021.0 | SURVIVED60 |
| 2026-12-07T02:48 | bFFhKc4d LAURA / SOL | pumpswap | 86 | 122.8 | 6894 | 21.0 | 1.34/0.0 | 149535.0 | SURVIVED60 |
| 2026-12-07T03:02 | GjEKrkpq BITCOINER / WBTC | pumpswap | 77 | 118.3 | 9413 | 25.4 | 0.28/2.64 | 58953.0 | SURVIVED60 |
| 2026-12-07T03:17 | HwtnRBbh UNMASK / SOL | pumpswap | 80 | 33.5 | 2541 | 15.2 | 0.65/0.9 | 45877.0 | SURVIVED30 |
| 2026-12-07T03:24 | GT4Bsdpa ACR / SOL | pumpswap | 78 | 30.4 | 7051 | 23.7 | 0.0/1.64 | 107700.0 | CENSORED |
| 2026-12-07T06:00 | 44tiCNZf Gold / SOL | pumpswap | 77 | 174.6 | 764 | 30.1 | 0.28/0.81 | 49014.0 | SURVIVED60 |
| 2026-12-07T07:37 | EqPDoXhY SATINU / SOL | pumpswap | 88 | 169.4 | 15624 | 18.6 | 0.94/1.52 | 52433.0 | SURVIVED60 |
| 2026-12-07T08:14 | CDFhz6eK SNOWMOON / SOL | pumpswap | 75 | 41.9 | 3405 | 32.9 | 0.92/0.34 | 37026.0 | CENSORED |
| 2026-12-07T09:36 | jHANpdyX MEME / SOL | pumpswap | 89 | 305.5 | 25515 | 22.0 | 0.9/1.38 | 60755.0 | SURVIVED60 |
| 2026-12-07T09:42 | HQSLPTep X AI / SOL | pumpswap | 78 | 31.1 | 4717 | 21.2 | 0.0/1.52 | 112869.0 | SURVIVED60 |
| 2026-12-07T09:49 | 9ZQcDS6z BROWN / SOL | meteora-damm-v2 | 76 | 33.3 | 3781 | 16.4 | 0.0/0.88 | 25704.0 | DRAINED |
| 2026-12-07T10:10 | Gkvm6oiY FMUSK / SOL | pumpswap | 75 | 76.3 | 2675 | 30.3 | 0.49/0.67 | 51035.0 | CENSORED |
| 2026-12-07T10:33 | D1VoJtv7 Roth / SOL | pumpswap | 75 | 33.2 | 3192 | 20.9 | 0.3/1.13 | 29374.0 | DRAINED |
| 2026-12-07T13:56 | BBasfz46 QRL / SOL | pumpswap | 79 | 30.6 | 7284 | 18.2 | 0.0/1.61 | 95031.0 | SURVIVED60 |
| 2026-12-07T14:51 | 8q8kHa81 BackPay / SOL | pumpswap | 78 | 30.6 | 7516 | 29.3 | 0.26/0.52 | 138413.0 | DRAINED |
| 2026-12-07T16:06 | Cm497qCQ POPPY / SOL | pumpswap | 79 | 30.8 | 6423 | 27.5 | 0.0/1.5 | 101632.0 | DRAINED |
| 2026-12-07T17:47 | F4si9zTb PQC / SOL | pumpswap | 81 | 30.9 | 6649 | 16.9 | 0.0/1.33 | 102675.0 | DRAINED |
| 2026-12-07T18:45 | AtMHeV3H ACR / SOL | pumpswap | 79 | 43.5 | 9148 | 15.2 | 0.0/1.36 | 125315.0 | CENSORED |
| 2026-12-07T19:06 | 3hL9pAMW LMAO / SOL | meteora-damm-v2 | 75 | 35.3 | 1364 | 16.0 | 0.05/0.59 | 36136.0 | DRAINED |
| 2026-12-07T19:16 | GR2Fb1RP Poppy / SOL | pumpswap | 76 | 231.1 | 2502 | 28.3 | 0.6/2.11 | 34342.0 | SURVIVED60 |
| 2026-12-07T19:39 | 9ryeW8o8 Blip / SOL | pumpswap | 75 | 180.2 | 1414 | 25.7 | 0.73/0.42 | 42403.0 | SURVIVED60 |
| 2026-12-07T19:54 | H6LrpLTB 蚁巢 / SOL | pumpswap | 75 | 30.0 | 3103 | 17.0 | 0.33/1.3 | 22808.0 | DRAINED |
| 2026-12-07T22:29 | F5qQM92S Xmas Cat / SOL | pumpswap | 76 | 42.5 | 2826 | 15.5 | 1.2/0.0 | 45324.0 | DRAINED |
| 2026-12-08T01:35 | BGmfYw2V UBF / SOL | pumpswap | 78 | 36.1 | 8786 | 22.3 | 0.18/0.63 | 107818.0 | DRAINED |
| 2026-12-08T02:34 | AYzvYWV6 SANTAHAT / SOL | pumpswap | 77 | 557.9 | 775 | 28.3 | 0.89/2.24 | 26671.0 | SURVIVED60 |
| 2026-12-08T02:36 | FADrPURY QRL / SOL | pumpswap | 80 | 31.2 | 7236 | 15.2 | 0.0/1.41 | 104096.0 | DRAINED |
| 2026-12-08T02:49 | 3P5HyiyU Poppy / SOL | pumpswap | 80 | 34.1 | 8392 | 19.0 | 0.0/1.36 | 112857.0 | SURVIVED60 |
| 2026-12-08T03:59 | 8ryhjMAh ACR / SOL | pumpswap | 78 | 30.3 | 7517 | 23.0 | 0.0/1.44 | 105861.0 | DRAINED |
| 2026-12-08T05:22 | 79dMtnWc FYRO / SOL | pumpswap | 77 | 63.3 | 11893 | 26.9 | 0.0/0.84 | 120907.0 | CENSORED |
| 2026-12-08T05:27 | 4MDTqV6N ZAP / SOL | pumpswap | 76 | 448.6 | 519 | 29.9 | 0.49/2.5 | 27390.0 | SURVIVED60 |
| 2026-12-08T06:03 | ENvGx8fw GRINDOOR / SOL | pumpswap | 84 | 97.2 | 10521 | 29.2 | 1.07/1.42 | 46334.0 | SURVIVED60 |
| 2026-12-08T06:11 | 53MceE73 ACR / SOL | pumpswap | 80 | 30.7 | 7724 | 18.4 | 0.0/1.57 | 116701.0 | DRAINED |
| 2026-12-08T06:34 | 82HZNdke FYRO / SOL | pumpswap | 76 | 132.7 | 9186 | 27.0 | 0.16/0.94 | 149627.0 | SURVIVED60 |
| 2026-12-08T07:15 | Di7aTseB BitJesus / SOL | pumpswap | 76 | 374.6 | 15959 | 22.7 | 0.8/2.21 | 26718.0 | DRAINED |
| 2026-12-08T07:18 | 8wDips5d Buffett / SOL | pumpswap | 75 | 140.2 | 735 | 30.5 | 0.28/0.9 | 40298.0 | DRAINED |
| 2026-12-08T07:47 | CqmfH5VK QRL / SOL | pumpswap | 80 | 30.2 | 7317 | 15.3 | 0.0/1.49 | 103657.0 | DRAINED |
| 2026-12-08T08:41 | Bj4qHFS3 UBF / SOL | pumpswap | 78 | 31.2 | 7870 | 27.9 | 0.0/1.4 | 112103.0 | DRAINED |
| 2026-12-08T09:07 | D5E5HDh4 GTA 7 VII / SOL | pumpswap | 76 | 189.6 | 8930 | 43.3 | 0.0/0.85 | 168119.0 | SURVIVED60 |
| 2026-12-08T10:00 | 6acEsFYS Washington / SOL | pumpswap | 75 | 664.9 | 391 | 35.2 | 0.42/2.82 | 23383.0 | SURVIVED60 |
| 2026-12-08T11:01 | DAiBsomM Pois / SOL | pumpswap | 77 | 94.0 | 1677 | 33.5 | 0.84/0.56 | 29676.0 | DRAINED |
| 2026-12-08T11:12 | EPhEes3q FMUSK / SOL | pumpswap | 88 | 73.4 | 1679 | 18.1 | 0.42/0.59 | 58187.0 | CENSORED |
| 2026-12-08T11:16 | 5AahMXzk XEF / SOL | pumpswap | 76 | 53.6 | 14291 | 25.8 | 0.32/0.47 | 126957.0 | SURVIVED60 |
| 2026-12-08T12:29 | BMSFHzek Coin / SOL | pumpswap | 77 | 111.9 | 735 | 15.0 | 0.98/0.36 | 32237.0 | DRAINED |
| 2026-12-08T12:37 | 2zxdJf35 MIM / SOL | pumpswap | 80 | 451.6 | 2706 | 27.9 | 2.55/0.38 | 30152.0 | SURVIVED60 |
| 2026-12-08T13:24 | 5G7ZkgVR QRL / SOL | pumpswap | 78 | 203.5 | 11570 | 23.9 | 0.0/1.1 | 150718.0 | DRAINED |
| 2026-12-08T14:38 | 2wzvVMzm PENGUINS / SOL | pumpswap | 79 | 54.5 | 8490 | 15.1 | 0.0/1.24 | 132779.0 | SURVIVED60 |
| 2026-12-08T15:06 | 9eam9g6P Shitcoin / SOL | pumpswap | 80 | 31.6 | 5447 | 15.3 | 0.33/0.53 | 90561.0 | CENSORED |
| 2026-12-08T16:44 | BRLbbLhq 梁杰财 / SOL | pumpswap | 83 | 44.2 | 3575 | 15.9 | 0.8/0.2 | 57955.0 | DRAINED |
| 2026-12-08T17:27 | GpePL6B6 [invalid] / SOL | pumpswap | 76 | 216.7 | 716 | 30.8 | 0.77/0.41 | 40389.0 | DRAINED |
| 2026-12-08T17:38 | HENCY1zQ OTF / SOL | meteora-dbc | 76 | 30.4 | 15 | 50.0 | 0.87/0.0 | 1216924.0 | SURVIVED60 |
| 2026-12-08T22:02 | DFPjJ4pK QRL / SOL | pumpswap | 75 | 440.8 | 9812 | 47.7 | 0.0/1.19 | 151433.0 | DRAINED |
| 2026-12-08T22:02 | 2qfzg5rA Buffett / SOL | pumpswap | 75 | 167.1 | 708 | 30.9 | 0.2/0.95 | 42738.0 | SURVIVED30 |
| 2026-12-09T01:17 | EKAwacdx AMEP / SOL | pumpswap | 76 | 54.3 | 22708 | 22.5 | 0.95/1.19 | 66434.0 | SURVIVED60 |
| 2026-12-09T02:11 | 3oedye48 NEW / SOL | pumpswap | 80 | 72.3 | 9752 | 15.1 | 0.0/1.05 | 159858.0 | CENSORED |
| 2026-12-09T02:32 | BZ6CJrDd Speed / SOL | pumpswap | 81 | 35.7 | 6000 | 15.4 | 0.0/0.97 | 112103.0 | DRAINED |
| 2026-12-09T03:06 | k4APcjJy jim / SOL | raydium | 76 | 511.1 | 90 | 49.2 | 0.31/None | 37822.0 | SURVIVED60 |
| 2026-12-09T03:31 | AW7C6gMS CATE / SOL | pumpswap | 75 | 78.3 | 2095 | 31.4 | 0.54/0.56 | 46919.0 | DRAINED |
| 2026-12-09T03:33 | FktzPPXe RUMORS / SOL | pumpswap | 75 | 346.2 | 2739 | 26.5 | 0.03/0.0 | 36814.0 | SURVIVED60 |
| 2026-12-09T04:42 | DJw3TYAo AU79 / SOL | pumpswap | 78 | 203.9 | 10882 | 23.7 | 0.0/1.03 | 149395.0 | DRAINED |
| 2026-12-09T05:30 | 2srrayxS QRL / SOL | pumpswap | 78 | 37.7 | 3336 | 18.0 | 0.21/1.14 | 32491.0 | DRAINED |
| 2026-12-09T05:52 | y2S1WpKL GTA 7 VII / SOL | pumpswap | 78 | 30.3 | 5350 | 22.5 | 0.0/1.08 | 151989.0 | SURVIVED30 |
| 2026-12-09T06:46 | 7pMV3vs7 ACR / SOL | pumpswap | 87 | 30.7 | 30 | 20.7 | 0.46/0.73 | 123798.0 | SURVIVED60 |
| 2026-12-09T07:11 | F3gmBo1c ForeFork / SOL | pumpswap | 76 | 88.8 | 6578 | 16.0 | 2.03/0.73 | 35982.0 | SURVIVED60 |
| 2026-12-09T07:15 | A25Q1nbX ETCHY / SOL | pumpswap | 77 | 310.8 | 2544 | 21.5 | 0.04/0.68 | 192713.0 | SURVIVED60 |
| 2026-12-09T07:47 | onPHLq52 UBF / SOL | pumpswap | 77 | 30.9 | 7490 | 27.4 | 0.07/0.74 | 113569.0 | SURVIVED30 |
| 2026-12-09T08:23 | DQcxLWmo der / SOL | pumpswap | 80 | 31.4 | 7563 | 16.0 | 0.0/1.51 | 106649.0 | DRAINED |
| 2026-12-09T09:24 | HCJQeigN ALM / SOL | pumpswap | 77 | 710.6 | 7601 | 32.2 | 0.87/0.44 | 44584.0 | SURVIVED60 |
| 2026-12-09T09:33 | 2DkULYUR Speed / SOL | pumpswap | 77 | 103.5 | 3393 | 15.2 | 0.0/0.87 | 126669.0 | DRAINED |
| 2026-12-09T09:51 | 79UtJisy COSTB / SOL | pumpswap | 79 | 31.3 | 7123 | 16.3 | 0.0/1.5 | 106482.0 | CENSORED |
| 2026-12-09T10:22 | ChnkwCm9 UEI / SOL | pumpswap | 89 | 749.8 | 2087 | 17.3 | 1.53/0.63 | 69314.0 | SURVIVED60 |
| 2026-12-09T11:24 | J7Hr4QFq UBF / SOL | meteora-dbc | 82 | 41.4 | 16 | 50.0 | 0.25/0.26 | 1214415.0 | SURVIVED60 |
| 2026-12-09T11:45 | HPs2VBsN JOSE / SOL | pumpswap | 78 | 36.3 | 3267 | 19.4 | 0.0/2.77 | 30419.0 | DRAINED |
| 2026-12-09T14:31 | DkRGxzA6 ACR / SOL | pumpswap | 80 | 30.8 | 7109 | 16.6 | 0.0/1.35 | 108831.0 | SURVIVED60 |
| 2026-12-09T16:21 | GrCbScnS Minis / SOL | pumpswap | 80 | 30.5 | 7351 | 32.7 | 0.0/0.67 | 133351.0 | SURVIVED30 |
| 2026-12-09T17:12 | F9goWvdA Patchup / SOL | meteora-damm-v2 | 76 | 32.5 | 1469 | 15.0 | 0.16/0.47 | 40707.0 | SURVIVED60 |
| 2026-12-09T17:12 | BwmG7qfC LDR / SOL | pumpswap | 75 | 687.1 | 408 | 27.3 | 0.45/2.69 | 27104.0 | SURVIVED60 |
| 2026-12-09T17:50 | 6uJS6V5U LDR / SOL | pumpswap | 75 | 164.2 | 716 | 31.3 | 0.68/0.47 | 43559.0 | DRAINED |
| 2026-12-09T19:35 | HdngvFTY TWO / SOL | pumpswap | 75 | 445.1 | 5970 | 23.7 | 0.1/2.18 | 60625.0 | SURVIVED60 |
| 2026-12-09T22:52 | A83AHeYa TOGI / SOL | pumpswap | 78 | 31.1 | 7899 | 28.5 | 0.4/0.0 | 142299.0 | DRAINED |
| 2026-12-09T23:09 | 6Vu44AUT REVBTC / SOL | pumpswap | 82 | 160.1 | 13038 | 21.7 | 0.92/1.28 | 64735.0 | SURVIVED60 |
| 2026-12-09T23:44 | FMWzgP4K $1 / SOL | pumpswap | 80 | 68.8 | 8718 | 15.2 | 0.2/0.62 | 107548.0 | DRAINED |
| 2026-12-10T00:09 | GtdLqCa8 QNTS / SOL | pumpswap | 80 | 185.0 | 812 | 15.4 | 0.84/0.47 | 58864.0 | SURVIVED60 |
| 2026-12-10T00:55 | DfSgsP9S Cupsey / SOL | pumpswap | 82 | 274.3 | 5932 | 24.0 | 1.93/0.2 | 69216.0 | SURVIVED60 |
| 2026-12-10T01:28 | B8zYe881 AU79 / SOL | pumpswap | 78 | 30.7 | 7528 | 27.4 | 0.0/1.57 | 113197.0 | DRAINED |
| 2026-12-10T01:57 | BHcB69k8 TripleT / SOL | raydium-clmm | 87 | 45.3 | 781 | 15.5 | 0.52/0.1 | 40187.0 | SURVIVED60 |
| 2026-12-10T02:20 | HpHVgYFG HOLD / SOL | pumpswap | 87 | 262.0 | 11736 | 21.6 | 2.11/0.03 | 94163.0 | SURVIVED60 |
| 2026-12-10T02:21 | sqn2fNEi Optimus / SOL | pumpswap | 78 | 53.8 | 10732 | 15.3 | 0.0/1.26 | 130858.0 | DRAINED |
| 2026-12-10T02:47 | ctAdHpqL QEPE / WBTC | pumpswap | 76 | 206.5 | 5358 | 27.4 | 0.78/0.7 | 69526.0 | SURVIVED60 |
| 2026-12-10T03:11 | C8gwF1or STRN / SOL | pumpswap | 80 | 46.3 | 7513 | 15.2 | 0.0/1.63 | 99996.0 | CENSORED |
| 2026-12-10T04:13 | 3KrCeBcb QBTC / SOL | pumpswap | 80 | 42.4 | 7204 | 15.2 | 0.0/1.46 | 98038.0 | DRAINED |
| 2026-12-10T04:19 | 8qSJajES AMC / SOL | pumpswap | 80 | 31.3 | 7317 | 16.8 | 0.0/0.81 | 107735.0 | CENSORED |
| 2026-12-10T04:37 | CoJCXp8S PQC / SOL | pumpswap | 77 | 32.3 | 4299 | 15.2 | 0.88/0.55 | 29828.0 | DRAINED |
| 2026-12-10T05:48 | 5KgcZKZh DEADFRESH / SOL | pumpswap | 75 | 277.2 | 1468 | 40.2 | 0.71/2.78 | 24912.0 | SURVIVED60 |
| 2026-12-10T06:08 | FV7dYygZ SHRINCS / WBTC | pumpswap | 75 | 306.1 | 1657 | 30.2 | 0.25/2.79 | 46528.0 | SURVIVED60 |
| 2026-12-10T06:40 | 9rLm9WA4 Muse / SOL | pumpswap | 81 | 44.3 | 5453 | 16.0 | 0.0/0.95 | 108405.0 | SURVIVED60 |
| 2026-12-10T07:20 | 59JqfPJp AU79 / SOL | pumpswap | 78 | 30.5 | 7712 | 27.5 | 0.0/1.48 | 114004.0 | DRAINED |
| 2026-12-10T07:58 | BRj9BgJZ PENGU / SOL | pumpswap | 88 | 31.2 | 3418 | 17.1 | 0.0/1.06 | 106374.0 | SURVIVED60 |
| 2026-12-10T09:38 | 74diNemf MemeCoin / SOL | pumpswap | 76 | 54.0 | 3309 | 18.4 | 0.0/2.38 | 24413.0 | DRAINED |
| 2026-12-10T09:58 | 4EW8gReN QTC / SOL | pumpswap | 78 | 31.2 | 5655 | 17.0 | 0.0/1.49 | 103940.0 | DRAINED |
| 2026-12-10T10:56 | Gwg9awfh AU79 / SOL | pumpswap | 78 | 30.3 | 7622 | 27.5 | 0.0/1.32 | 112321.0 | SURVIVED60 |
| 2026-12-10T11:14 | 81gYNwWP TWO / SOL | pumpswap | 75 | 56.8 | 3387 | 19.5 | 0.62/1.04 | 22321.0 | SURVIVED60 |
| 2026-12-10T11:17 | HmjorPFE Gifts / SOL | pumpswap | 76 | 44.5 | 2949 | 15.2 | 0.31/0.98 | 33850.0 | CENSORED |
| 2026-12-10T11:20 | CGS2nqN5 AU79 / SOL | pumpswap | 79 | 32.2 | 5635 | 15.1 | 0.0/1.14 | 89804.0 | DRAINED |
| 2026-12-10T12:04 | DjZhjWRw SC / SPCXx | raydium | 78 | 259.0 | 2103 | 26.2 | 1.73/0.37 | 34490.0 | SURVIVED60 |
| 2026-12-10T12:41 | 6y9aF9XS HYPNOTOAD / SOL | pumpswap | 80 | 37.1 | 6322 | 15.9 | 0.0/1.39 | 93222.0 | DRAINED |
| 2026-12-10T13:30 | 58XkvW5b QNTS / SOL | pumpswap | 79 | 46.1 | 9301 | 15.1 | 0.31/1.87 | 124594.0 | DRAINED |
| 2026-12-10T15:48 | HLFVwGeb Factories / SOL | pumpswap | 76 | 30.6 | 7683 | 18.6 | 1.25/0.0 | 96612.0 | DRAINED |
| 2026-12-10T16:57 | FsSMr16w Jesus / SOL | pumpswap | 75 | 124.1 | 676 | 19.2 | 0.74/0.65 | 28896.0 | DRAINED |
| 2026-12-10T17:42 | 8UuCLg7G ICK / SOL | pumpswap | 79 | 48.4 | 10423 | 15.9 | 0.0/0.95 | 151719.0 | DRAINED |
| 2026-12-10T17:50 | EkHMmM1V SUKI / SOL | pumpswap | 87 | 78.6 | 1946 | 24.2 | 0.35/1.22 | 61339.0 | DRAINED |
| 2026-12-10T17:51 | CgAqestX bob / SOL | pumpswap | 75 | 55.6 | 3388 | 16.9 | 0.81/0.26 | 31842.0 | CENSORED |
| 2026-12-10T19:06 | 6JQ1Nzcy STONK / STONKE | raydium | 77 | 164.7 | 21 | 21.1 | 0.15/0.12 | 18806.0 | SURVIVED60 |
| 2026-12-10T19:36 | AhmnZve8 bob / SOL | pumpswap | 77 | 188.3 | 3017 | 27.3 | 0.29/2.44 | 41115.0 | SURVIVED60 |
| 2026-12-10T22:23 | 8Thwo1ia CATE / SOL | pumpswap | 76 | 122.9 | 701 | 34.5 | 0.53/0.63 | 41591.0 | SURVIVED30 |
| 2026-12-10T22:40 | CZteCfBN PUMPCHAN / PUMP | pumpswap | 75 | 317.9 | 430 | 42.1 | 0.59/1.58 | 28298.0 | SURVIVED60 |
| 2026-12-11T01:04 | 3k7SaJDe サンペ / SOL | pumpswap | 76 | 32.6 | 2093 | 15.1 | 0.42/0.85 | 34000.0 | CENSORED |
| 2026-12-11T03:33 | 5jYcdiaC MOONCAT / SOL | pumpswap | 75 | 34.0 | 434 | 16.8 | 0.0/1.87 | 18509.0 | SURVIVED60 |
| 2026-12-11T03:50 | 1EZ9JtLT MOONCAT / WBTC | pumpswap | 75 | 168.7 | 9140 | 22.3 | 2.49/0.18 | 86083.0 | SURVIVED60 |

- Label counts: {'CENSORED': 30, 'SURVIVED60': 81, 'DECLINED': 1, 'SURVIVED30': 13, 'DRAINED': 69}
- Labelled pools: 164; precision (survived or migrated-alive / labelled): 57.3%
- Censored share: 15.5% of 194 opportunity pools

### Score calibration (first-alert score vs label)

| Score bucket | Pools | Survived | Migrated | Drained | Declined | Censored |
|---|---:|---:|---:|---:|---:|---:|
| 75-79 | 160 | 75 | 0 | 60 | 1 | 24 |
| 80-84 | 19 | 8 | 0 | 6 | 0 | 5 |
| 85-89 | 15 | 11 | 0 | 3 | 0 | 1 |
| 90-100 | 0 | 0 | 0 | 0 | 0 | 0 |

### Eras (first alert: age gate 10m / age gate 30m / frenzy gates)

| Era | Pools | Labelled | Survived | Migrated alive | Drained | Declined | Censored | Precision |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| age gate 10m (< 2026-12-03T14:56:30Z) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | n/a |
| age gate 30m (2026-12-03T14:56:30Z .. 2026-12-04T18:50:30Z) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | n/a |
| frenzy gates (>= 2026-12-04T18:50:30Z) | 194 | 164 | 94 | 0 | 69 | 1 | 30 | 57.3% |

## ALERT_RISK drain audit

Baseline age recomputed from stored samples with the same rule the agent uses (storage.reserve_baseline): a sample 10-20 minutes old, closest to 15 minutes, measured from the snapshot fetched_at the agent decided on (not decided_at: verification takes seconds and the shift misjudges samples at the window's edges). A drain with no sample in that window counts as stale only when retained history proves it; when no retained sample predates the window at all, the drain is UNVERIFIABLE (evidence pruned), not stale. A successor pool for the same token reclassifies a bonding-curve reserve collapse as migration.

| First drain (UTC) | Pool | DEX | Baseline age m | Drop % | Successor | Classification |
|---|---|---|---:|---:|---|---|
| 2026-12-04T19:15 | Bk9SuH2q | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T19:15 | 4mPFGtoQ | pumpswap | None | 34.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T19:15 | 7oWUfS5H | meteora-damm-v2 | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T19:21 | FBcqhCec | pumpswap | None | 99.8 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T19:21 | B19gPdhv | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T19:25 | FkPAJitv | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T19:28 | BnuATSgP | meteora-damm-v2 | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T19:33 | 7MWf4bfZ | meteora-damm-v2 | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T19:33 | 76ZE8XrJ | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T19:52 | H1GgcgCx | pumpswap | None | 40.6 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T19:59 | 5FWMQFo4 | pumpswap | None | 99.8 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T19:59 | AVzyRher | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T20:02 | 6MpEoc3B | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T20:03 | 29bWW5qR | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T20:14 | 3CW8eYkh | meteora-damm-v2 | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T20:28 | 8N3BDk83 | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T20:32 | 4W9YtUxQ | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T20:38 | 8y26eFFH | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T20:45 | Ev2vqAGF | meteora-damm-v2 | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T20:50 | 7T69EUYp | pumpswap | None | 99.8 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T21:02 | Hpnhqv3c | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T21:12 | C3hgrSoo | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T21:19 | 7F35Q5co | raydium | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T21:34 | 8sWWufM9 | meteora-dbc | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T21:36 | EbBMPJUK | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T21:36 | EdbfvHrP | meteora-damm-v2 | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T21:39 | GXsDPjFg | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T21:47 | B4P5sA26 | meteora-damm-v2 | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T21:51 | FpCtnqxR | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T21:52 | DAFKzE7c | pumpswap | None | 34.7 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T21:54 | AsmT9e6M | pumpswap | None | 99.9 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T21:56 | kEPUQx4m | meteora-damm-v2 | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T21:57 | 8uKsvNpG | meteora-dbc | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T22:01 | 8DJxR11S | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T22:02 | 7girqprq | meteora-damm-v2 | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T22:15 | 76qwaMcm | meteora-damm-v2 | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T22:19 | 2Rh6BAmN | meteora-damm-v2 | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T22:26 | DF98gFjG | meteora-dbc | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T22:27 | DhALnAYC | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T22:28 | AasoimE1 | pumpswap | None | 99.9 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T22:30 | 3MUiwoio | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T22:43 | 887GzGRZ | pumpswap | None | 43.3 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T22:53 | 9FW1umZC | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T22:56 | FNifiHXS | pumpswap | None | 68.2 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T23:01 | ATe1gtv4 | pump-fun | None | 49.5 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T23:20 | 2UqiWUH9 | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T23:35 | 6xKtkPN6 | meteora-dbc | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T23:40 | DjxFUdtz | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T23:48 | 7Kwrg3H9 | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T23:55 | 44gCNPQr | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T23:56 | FBcSVaKS | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-04T23:59 | J4S9kYZW | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T00:08 | 4iGpmtcJ | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T00:12 | 5g2E5t75 | pumpswap | None | 98.6 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T00:15 | 816f29Z4 | meteora-dbc | None | 99.7 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T00:18 | AN3mumJn | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T00:26 | 2WeBq9vA | meteora-dbc | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T00:28 | AjRNVDga | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T00:42 | C6SPHu95 | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T00:44 | 49WkfviA | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T00:55 | 8uj8TTJ1 | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T01:03 | 8U3uBEX7 | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T01:18 | HfdVrfvV | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T01:25 | Aur66Ewg | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T01:25 | CVWgJX7q | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T01:25 | 7skY54zY | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T01:26 | 4uDH6Xbv | meteora-dbc | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T01:31 | CqT4DK2Z | meteora-dbc | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T01:35 | 4BZnngwj | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T01:44 | BYJ61VEn | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T01:47 | 7QW17Px9 | meteora-damm-v2 | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T01:47 | 4zAPocFk | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T01:49 | EXLFGGep | meteora-dbc | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T01:52 | 6rxgFZVo | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T01:58 | CkubELcS | meteora-dbc | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T02:02 | DNfsL6sk | meteora-dbc | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T02:05 | Hs7H9q7Y | pumpswap | None | 30.2 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T02:14 | G6aiHHHS | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T02:23 | 9hrPx1UE | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T02:24 | FGsUYQeP | meteora-dbc | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T02:31 | CJcejj3d | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T02:32 | 2Yc9drms | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T02:40 | 2o25ST7b | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T02:43 | 92yENaX2 | meteora-dbc | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T02:44 | Huqk62WD | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T02:44 | F7K7dmvC | meteora-dbc | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T02:45 | 3nvYiK9m | raydium | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T02:51 | AcrD5xvN | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T02:51 | 5E95LYhZ | meteora-damm-v2 | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T02:54 | J31HYJsj | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T02:59 | 8CDzfTPx | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T03:02 | 3Wx1HVCL | pumpswap | None | 30.3 | no | UNVERIFIABLE_BASELINE |
| 2026-12-05T03:02 | APFbgTCB | pumpswap | None | 100.0 | no | UNVERIFIABLE_BASELINE |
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
| 2026-12-05T05:27 | Hw1eTuVV | meteora-dbc | 15.2 | 100.0 | no | UNCONFIRMED_BONDING |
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
| 2026-12-05T15:51 | GbsZS7Mu | meteora-dbc | 11.2 | 100.0 | no | UNCONFIRMED_BONDING |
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
| 2026-12-05T17:33 | 9Lvkn8HQ | meteora-dbc | 11.2 | 100.0 | no | UNCONFIRMED_BONDING |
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
| 2026-12-06T01:23 | 9nGAfSXS | meteora-dbc | 11.3 | 100.0 | no | UNCONFIRMED_BONDING |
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
| 2026-12-06T02:48 | GJMXCYrW | meteora-dbc | 11.1 | 100.0 | no | UNCONFIRMED_BONDING |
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
| 2026-12-06T05:27 | 3q3j9Naw | meteora-dbc | 11.2 | 100.0 | no | UNCONFIRMED_BONDING |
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
| 2026-12-06T13:24 | 9AYNrSqX | meteora-dbc | 11.6 | 100.0 | no | UNCONFIRMED_BONDING |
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
| 2026-12-06T16:18 | Be5GQWBo | meteora-damm-v2 | 14.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-06T16:26 | 8S87FDn8 | pumpswap | 15.5 | 53.3 | no | CONFIRMED_DRAIN |
| 2026-12-06T16:28 | HqdqFr5F | meteora-dbc | 11.3 | 100.0 | no | UNCONFIRMED_BONDING |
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
| 2026-12-06T23:51 | 64gdT47x | meteora-dbc | 14.9 | 100.0 | no | UNCONFIRMED_BONDING |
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
| 2026-12-07T03:06 | BWHNdMnd | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T03:06 | Bu5LYJzs | pumpswap | 15.0 | 99.9 | no | CONFIRMED_DRAIN |
| 2026-12-07T03:09 | Eah4strg | pumpswap | 14.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T03:14 | CgqD5HGg | pumpswap | 14.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T03:17 | FV7TeS8S | meteora-damm-v2 | 11.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T03:19 | DE9Q7pcs | pumpswap | 11.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T03:19 | DWrt6Bju | pumpswap | 13.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T03:26 | 3ePKoyBn | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T03:26 | EN55w9G1 | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T03:31 | HBHFpJin | pumpswap | 13.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T03:31 | GiBMaGMQ | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T03:34 | HFC5ygUu | pumpswap | 12.6 | 99.9 | no | CONFIRMED_DRAIN |
| 2026-12-07T03:36 | 6Mfd3npk | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T03:40 | 9NkhuMWh | meteora-damm-v2 | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T03:49 | 8y5Et1ea | pumpswap | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T03:49 | Gequn2Zz | pumpswap | 12.8 | 87.2 | no | CONFIRMED_DRAIN |
| 2026-12-07T03:54 | HwtnRBbh | pumpswap | 15.4 | 46.7 | no | CONFIRMED_DRAIN |
| 2026-12-07T06:16 | 4nqxkBBb | pumpswap | 15.0 | 36.9 | no | CONFIRMED_DRAIN |
| 2026-12-07T06:19 | 7Rj6cQJS | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T06:54 | HD2WUQGQ | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T07:02 | qbqW1Q8X | pumpswap | 14.7 | 89.8 | no | CONFIRMED_DRAIN |
| 2026-12-07T07:04 | 5eRvHqvb | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T07:10 | 8HxGUtdf | pumpswap | 11.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T07:14 | 8kpvJcSu | pumpswap | 16.1 | 87.4 | no | CONFIRMED_DRAIN |
| 2026-12-07T07:16 | EkHgU29m | pumpswap | 15.2 | 49.7 | no | CONFIRMED_DRAIN |
| 2026-12-07T07:20 | ACHrP7JA | pumpswap | 11.0 | 58.8 | no | CONFIRMED_DRAIN |
| 2026-12-07T07:22 | F3XPmWSK | meteora-damm-v2 | 12.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T07:22 | 5xEWr7h5 | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T07:22 | J8X9xVck | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T07:25 | 8K1rNP7J | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T07:26 | Aj61Ve1E | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T07:37 | 4cJCCeU4 | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T07:43 | B5jU1xxL | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T07:56 | DQPhrCbL | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T07:56 | A1kbLQEi | pumpswap | 13.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T07:57 | 7oB4AWTS | pumpswap | 12.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T08:04 | 6suAjWVH | meteora-damm-v2 | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T08:14 | DjVkfMap | pumpswap | 15.5 | 30.3 | no | CONFIRMED_DRAIN |
| 2026-12-07T08:21 | H6aD2i3X | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T08:31 | 2CxN1SY9 | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T08:31 | 64ZwN4je | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T08:31 | 3qzPNxv1 | meteora-damm-v2 | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T08:35 | BVo72phN | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T08:41 | CDFhz6eK | pumpswap | 15.2 | 37.1 | no | CONFIRMED_DRAIN |
| 2026-12-07T08:44 | EZ91TsHT | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T08:47 | BWbe63ha | meteora-damm-v2 | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T08:50 | 9oonVKdg | bags-fm | 15.1 | 40.3 | no | UNCONFIRMED_BONDING |
| 2026-12-07T08:54 | 7xqMyy3L | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T08:58 | 3S6PNNBm | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T09:10 | Ekji4Grr | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T09:13 | 2CX1P84X | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T09:18 | 4BoG3Qri | pumpswap | 12.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T09:21 | 5ySZg4iG | meteora-damm-v2 | 12.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T09:33 | 9vU17YyX | meteora-damm-v2 | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T09:37 | GqGzadCB | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T09:37 | 4rXYZ8mq | pumpswap | 15.2 | 83.6 | no | CONFIRMED_DRAIN |
| 2026-12-07T09:48 | HG1PeSwj | meteora-damm-v2 | 15.2 | 30.1 | no | CONFIRMED_DRAIN |
| 2026-12-07T09:49 | AzRW7ksp | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T09:51 | 9ZQcDS6z | meteora-damm-v2 | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T09:55 | A1d5DamF | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T09:58 | A28v6keU | meteora-dbc | 14.8 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-07T09:58 | 2FvBNZ3r | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T09:58 | 4zXaannZ | pumpswap | 10.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T09:58 | 9HnUJLZa | meteora-damm-v2 | 13.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T10:12 | Gkvm6oiY | pumpswap | 14.2 | 37.5 | no | CONFIRMED_DRAIN |
| 2026-12-07T10:13 | 7YNTHbZw | pumpswap | 12.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T10:15 | 5gaDZDBx | meteora-damm-v2 | 15.6 | 38.2 | no | CONFIRMED_DRAIN |
| 2026-12-07T10:20 | 8iyoqpLd | meteora-damm-v2 | 12.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T10:44 | iK8P9Cbr | pumpswap | 12.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T10:46 | 7mMDvzbZ | meteora-damm-v2 | 12.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T10:48 | D1VoJtv7 | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T10:49 | Hfmv4cVz | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T10:51 | DgKURpP7 | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T10:52 | 5Fh8ewsc | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T10:55 | C8ZLsbUF | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T10:57 | Eubk6JwL | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T10:58 | 2ZidE7mJ | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T11:03 | 2hp5B4ud | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T11:10 | 8XgeQcPu | meteora-damm-v2 | 11.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T11:22 | EMtcPMCC | pumpswap | 17.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T11:25 | mqacA2vv | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T11:30 | CQkcmc2f | pumpswap | 14.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T11:38 | 4HFR2VxF | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T11:51 | 5o1x8s7L | meteora-damm-v2 | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T11:53 | 69rJHysQ | pumpswap | 15.0 | 89.9 | no | CONFIRMED_DRAIN |
| 2026-12-07T11:55 | 7jt4CEFp | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T12:31 | BpyTaCwT | pumpswap | 15.4 | 94.1 | no | CONFIRMED_DRAIN |
| 2026-12-07T12:33 | GPfNLGsq | pumpswap | 12.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T12:36 | 8v2ozC4o | pumpswap | 12.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T12:37 | 8Tfa21oc | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T12:55 | 4xxqaMcu | meteora-dbc | 15.5 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-07T12:55 | G9RdopnX | meteora-damm-v2 | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T12:55 | 8ygUQEut | meteora-damm-v2 | 11.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T12:55 | AAhJL9my | pumpswap | 15.4 | 92.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T12:55 | KTuZPoQy | meteora-damm-v2 | 15.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T12:58 | HXHYZ24n | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T13:01 | ApYA85nb | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T13:05 | 9oyJvMH7 | pumpswap | 18.1 | 84.1 | no | CONFIRMED_DRAIN |
| 2026-12-07T13:05 | 6yiuWjFS | pumpswap | 18.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T13:08 | AdkaVzQX | pumpswap | 10.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T13:17 | 4S1AuNhH | pumpswap | 12.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T13:25 | 5fM9JoHi | meteora-dbc | 12.6 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-07T13:28 | E3rCbsHp | pumpswap | 15.0 | 90.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T13:29 | 9erc9cyN | pumpswap | 13.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T13:34 | 6tTwdLU4 | pumpswap | 12.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T13:43 | 4roS8f5Q | meteora-damm-v2 | 12.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T13:47 | 8USYHwU8 | pumpswap | 15.0 | 31.1 | no | CONFIRMED_DRAIN |
| 2026-12-07T13:55 | DT9M8YX8 | meteora-damm-v2 | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T13:55 | 5jK9aDXj | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T14:01 | GVL4CERB | pumpswap | 14.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T14:07 | 3epshgLC | pumpswap | 12.3 | 31.3 | no | CONFIRMED_DRAIN |
| 2026-12-07T14:22 | 6ysRyq4E | meteora-damm-v2 | 12.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T14:23 | 7Zzd65xX | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T14:36 | CXPznxZ2 | pumpswap | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T14:38 | 6XAo3G3k | meteora-damm-v2 | 13.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T14:40 | DUL7HXvd | meteora-dbc | 12.1 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-07T14:40 | YYb2A13K | meteora-dbc | 15.0 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-07T14:41 | D8eLW4vD | pumpswap | 13.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T14:53 | 8q8kHa81 | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T15:01 | 94GnaAJq | meteora-damm-v2 | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T15:10 | DWiKfJDe | pumpswap | 15.0 | 46.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T15:19 | GDAYUp66 | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T15:20 | t5GQ95xB | pumpswap | 15.1 | 91.1 | no | CONFIRMED_DRAIN |
| 2026-12-07T15:26 | CcKkrhW1 | pumpswap | 15.2 | 37.7 | no | CONFIRMED_DRAIN |
| 2026-12-07T15:31 | ExGZjkzm | pumpswap | 12.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T15:40 | DryvXoA1 | meteora-dbc | 12.4 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-07T15:41 | 3Jy6Zxuy | pumpswap | 10.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T15:41 | Gn2vHyF7 | pumpswap | 10.9 | 43.9 | no | CONFIRMED_DRAIN |
| 2026-12-07T15:41 | DBeYJWTh | meteora-damm-v2 | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T15:59 | EDpyXStp | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T16:03 | 31uMiw19 | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T16:14 | BvARNcT6 | meteora-damm-v2 | 14.9 | 99.9 | no | CONFIRMED_DRAIN |
| 2026-12-07T16:18 | 7GQY6vgJ | meteora-damm-v2 | 12.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T16:19 | B9MGxGaR | meteora-damm-v2 | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T16:19 | 6JMELAUT | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T16:19 | 7jzgpgrb | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T16:27 | 95WZHsZm | pumpswap | 15.1 | 49.9 | no | CONFIRMED_DRAIN |
| 2026-12-07T16:28 | 3GbpANcF | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T16:33 | 5gP4mW1z | pumpswap | 15.0 | 99.8 | no | CONFIRMED_DRAIN |
| 2026-12-07T16:36 | 5FTkxLtu | pumpswap | 15.1 | 91.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T16:43 | HB1ywx41 | meteora-damm-v2 | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T16:54 | DUNKQeZJ | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T17:18 | 75muyT5J | pumpswap | 13.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T17:20 | HiddNcM2 | meteora-damm-v2 | 12.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T17:26 | p1f2zWvi | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T17:30 | 64oEzDtB | pumpswap | 15.2 | 43.5 | no | CONFIRMED_DRAIN |
| 2026-12-07T17:35 | 6xJbeQq3 | pumpswap | 15.2 | 37.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T17:41 | 5rqm483n | meteora-dbc | 15.4 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-07T18:02 | A1ZVe11e | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T18:06 | Cm497qCQ | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T18:26 | F4si9zTb | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T18:57 | 6pMoDAc9 | pumpswap | 13.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T18:59 | HCinKJg9 | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T19:17 | 4ZbfR59B | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T19:17 | k7r2MjQt | meteora-damm-v2 | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T19:21 | 2eqdC6yf | pumpswap | 10.9 | 33.6 | no | CONFIRMED_DRAIN |
| 2026-12-07T19:35 | 4J34F8Jf | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T19:35 | 4moCWEv9 | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T19:39 | 4C1RJARd | pumpswap | 13.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T19:54 | 8o9Qq7Sf | pumpswap | 10.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T19:59 | 7fQxZPe2 | meteora-damm-v2 | 12.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T19:59 | p4RDtzw1 | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T20:00 | 5ktR1hVx | pumpswap | 10.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T20:18 | 5c2yGg9o | pumpswap | 14.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T20:21 | 6YPjvmKw | meteora-damm-v2 | 13.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T20:31 | 7pAj5ecV | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T20:32 | H6LrpLTB | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T20:40 | 4FBJ6BNo | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T20:44 | 3hL9pAMW | meteora-damm-v2 | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T20:47 | 9RpYTU8f | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T21:10 | 4jMyuPXz | pumpswap | 15.0 | 59.5 | no | CONFIRMED_DRAIN |
| 2026-12-07T21:11 | 5M3mTDKi | pumpswap | 13.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T21:11 | 9Q63TXg7 | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T21:11 | 8Zqgf2Yi | meteora-damm-v2 | 10.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T21:16 | 34jhH3n4 | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T21:29 | HavLWq1M | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T21:34 | 5ogJPctL | pumpswap | 15.2 | 87.5 | no | CONFIRMED_DRAIN |
| 2026-12-07T21:48 | B9J51v1W | pumpswap | 15.7 | 91.8 | no | CONFIRMED_DRAIN |
| 2026-12-07T21:54 | 5s7JWAnv | pumpswap | 15.4 | 30.7 | no | CONFIRMED_DRAIN |
| 2026-12-07T21:59 | Fs2JZy98 | meteora-damm-v2 | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T22:12 | DVuFK8rL | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T22:16 | 6No3vjGd | meteora-damm-v2 | 11.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T22:19 | 6YgKiSid | meteora-damm-v2 | 11.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T22:21 | Cj9YnRwb | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T22:36 | ESHXW1CQ | meteora-dbc | 15.4 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-07T23:07 | F5qQM92S | pumpswap | 11.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T23:07 | G3SJYnRT | meteora-damm-v2 | 11.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T23:19 | FR6wzqFa | meteora-damm-v2 | 12.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T23:37 | 7YJCUsck | pumpswap | 15.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T23:37 | AyWV5XpY | pumpswap | 15.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-07T23:37 | GdtLixpN | pumpswap | 12.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T00:21 | bFFhKc4d | pumpswap | 11.0 | 31.7 | no | CONFIRMED_DRAIN |
| 2026-12-08T00:39 | 7ztSuqzX | pumpswap | 15.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T00:42 | 5dxjq45Z | pumpswap | 18.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T01:10 | ByihdpMK | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T01:15 | 26cXzLon | meteora-dbc | 12.3 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-08T01:22 | 3DqfEtaw | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T01:25 | JB3KY8KH | meteora-dbc | 13.7 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-08T01:35 | BYqTtY4m | pump-fun | 14.4 | 63.3 | no | UNCONFIRMED_BONDING |
| 2026-12-08T01:35 | CH8kVLgi | pumpswap | 14.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T01:35 | HwsMiAQV | pumpswap | 11.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T01:36 | 8Zv6Pido | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T02:18 | 9tBLHEhC | pumpswap | 10.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T02:18 | 2n9avU1H | pumpswap | 10.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T02:30 | EMJrwGRj | meteora-dbc | 11.2 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-08T02:49 | BGmfYw2V | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T02:49 | E1sL9G1j | meteora-damm-v2 | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T02:49 | FhuZQ7Yp | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T03:01 | C2XFhdN3 | pumpswap | 12.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T03:02 | 3LWkJUVs | pumpswap | 13.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T03:18 | Eicfa4NW | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T03:24 | FADrPURY | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T03:25 | FU9KY2wG | pumpswap | 15.4 | 30.5 | no | CONFIRMED_DRAIN |
| 2026-12-08T03:31 | 4GbQPMxQ | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T03:34 | FdMUmMm3 | pumpswap | 12.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T03:39 | 4uaEimbj | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T03:40 | kTPf4cku | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T03:44 | 7ZGh2VPn | meteora-damm-v2 | 15.1 | 32.6 | no | CONFIRMED_DRAIN |
| 2026-12-08T03:44 | EWcftuJL | pumpswap | 10.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T03:55 | 3fBEc6zD | pumpswap | 14.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T04:16 | 4G71c99B | pumpswap | 11.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T04:19 | qTZk85XQ | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T04:31 | 8TvqJBBu | pumpswap | 11.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T04:31 | 35o8QZfp | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T04:36 | EQzpq6og | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T04:42 | FbZ7Z96k | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T04:51 | 8ryhjMAh | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T04:51 | S1cqejWj | pumpswap | 13.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T04:54 | AZVqrT4F | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T05:01 | 3P5HyiyU | pumpswap | 10.6 | 35.2 | no | CONFIRMED_DRAIN |
| 2026-12-08T05:13 | 1YzWMbcH | meteora-damm-v2 | 11.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T05:16 | 5kJ61DQZ | pumpswap | 11.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T05:36 | 8vJjQu48 | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T05:39 | 3YNqtccY | meteora-dbc | 14.4 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-08T05:39 | BMGhMwX6 | pumpswap | 14.4 | 33.9 | no | CONFIRMED_DRAIN |
| 2026-12-08T05:51 | 4UEJzw6L | pumpswap | 12.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T05:51 | 79dMtnWc | pumpswap | 15.5 | 32.6 | no | CONFIRMED_DRAIN |
| 2026-12-08T05:51 | BQwVXTpF | meteora-damm-v2 | 12.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T06:21 | CYn4RHzf | pumpswap | 12.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T06:21 | DaHvfxWW | pumpswap | 12.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T06:21 | AEdUp8st | pumpswap | 12.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T06:21 | CuhnNzqa | pumpswap | 12.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T06:33 | 4Ev3xAdt | pumpswap | 15.1 | 89.5 | no | CONFIRMED_DRAIN |
| 2026-12-08T06:41 | 9iic6DmS | meteora-dbc | 15.3 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-08T06:41 | FkDtxcC1 | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T06:51 | ENE2t43j | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T06:59 | Dz2DbRpn | pumpswap | 15.2 | 38.4 | no | CONFIRMED_DRAIN |
| 2026-12-08T07:08 | 8W4u4zyz | pumpswap | 13.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T07:14 | ADMoWDdA | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T07:18 | 3PCzT78f | meteora-damm-v2 | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T07:23 | 2BE8rbc8 | meteora-damm-v2 | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T07:24 | GpELv1kD | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T07:26 | EqudTeYP | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T07:29 | 6N8ToETv | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T07:30 | 6WLywba8 | pumpswap | 12.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T07:42 | CpBrBGar | meteora-damm-v2 | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T07:44 | 8wDips5d | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T07:47 | 8NDdTnqF | pumpswap | 13.9 | 64.5 | no | CONFIRMED_DRAIN |
| 2026-12-08T07:51 | AL8uQesn | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T07:59 | 4yoaxDDW | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T08:00 | 5MGGqz68 | pumpswap | 12.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T08:11 | 7wDaHUJD | pumpswap | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T08:11 | 9C6ixPSC | pumpswap | 15.7 | 31.9 | no | CONFIRMED_DRAIN |
| 2026-12-08T08:14 | AmG5mrf8 | pumpswap | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T08:15 | 3dudLSC1 | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T08:18 | AVg5mJAg | meteora-damm-v2 | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T08:18 | HAaWR4a3 | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T08:20 | 9Q8D4zD7 | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T08:32 | 53MceE73 | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T08:39 | FgiQ2waf | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T08:41 | 4f5RNkLw | meteora-damm-v2 | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T08:47 | FAid7usS | meteora-damm-v2 | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T08:47 | D4gNBhz5 | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T08:50 | Av8iBr45 | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T08:50 | vfxDFB56 | meteora-damm-v2 | 12.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T08:59 | J8qqCwow | pumpswap | 14.5 | 47.1 | no | CONFIRMED_DRAIN |
| 2026-12-08T08:59 | 9vEZMK9n | pumpswap | 10.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T08:59 | 68MozvFL | pumpswap | 13.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T08:59 | 6cdPciY2 | pumpswap | 14.6 | 30.1 | no | CONFIRMED_DRAIN |
| 2026-12-08T08:59 | 6WQFGrcF | pumpswap | 14.6 | 45.1 | no | CONFIRMED_DRAIN |
| 2026-12-08T09:02 | 2BnDrNyS | meteora-damm-v2 | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T09:08 | 2zxdJf35 | pumpswap | 18.8 | 30.9 | no | CONFIRMED_DRAIN |
| 2026-12-08T09:09 | BFtHcnVm | pumpswap | 19.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T09:14 | 8nu9kixn | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T09:15 | 3qGUrd6r | meteora-damm-v2 | 11.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T09:16 | G188gBii | pumpswap | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T09:16 | 2Fgz5VqK | pumpswap | 14.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T09:17 | Bj4qHFS3 | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T09:17 | 2cNeMb5g | meteora-dbc | 15.3 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-08T09:26 | CqmfH5VK | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T09:41 | 2iKfjHMr | meteora-dbc | 15.0 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-08T09:42 | Fr57Jkdv | meteora-dbc | 14.5 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-08T09:42 | DT8r5YKp | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T09:44 | 8yxXJUw4 | pumpswap | 11.7 | 98.6 | no | CONFIRMED_DRAIN |
| 2026-12-08T09:54 | 9zbGRoCm | meteora-dbc | 11.2 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-08T10:10 | 5m8YDoqu | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T10:18 | Hhm9GEm4 | meteora-damm-v2 | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T10:22 | Bx6yJo9y | meteora-damm-v2 | 10.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T10:23 | BVqzYfai | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T10:26 | 6aisBWtf | pumpswap | 14.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T10:27 | 6oXkY6yV | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T10:37 | 4K7Jkrae | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T10:37 | 14eY1oyK | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T10:45 | DWsqu4dX | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T10:48 | HRLgchJ9 | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T10:49 | 4x6SXBQb | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T10:53 | BVGCSTpX | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T10:53 | DceTk8ZC | meteora-damm-v2 | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T10:54 | 3WqYko1q | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T10:54 | 8zgXNZX3 | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T10:55 | 9ZhP6SFN | meteora-damm-v2 | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T10:57 | A6bxz2zm | pumpswap | 12.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T11:03 | 8wCJRZZt | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T11:10 | 2RrVnjsQ | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T11:15 | HdAW3bqX | meteora-damm-v2 | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T11:18 | 6PorYgAP | meteora-dbc | 15.2 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-08T11:18 | J1ceYBeq | meteora-damm-v2 | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T11:19 | DAiBsomM | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T11:34 | 6Fda6voE | pumpswap | 15.0 | 32.1 | no | CONFIRMED_DRAIN |
| 2026-12-08T11:37 | CeFPNC9a | meteora-damm-v2 | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T11:52 | 5JMJp19F | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T12:04 | 6aieywox | pumpswap | 14.8 | 72.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T12:10 | Gy1AsjrW | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T12:13 | 6qVyXnzG | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T12:16 | 6yZtP7cT | pumpswap | 12.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T12:16 | 4QjuAS7e | meteora-damm-v2 | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T12:20 | 4f4AwYBL | pumpswap | 14.9 | 49.9 | no | CONFIRMED_DRAIN |
| 2026-12-08T12:23 | 8U1jE9eN | meteora-damm-v2 | 14.7 | 42.4 | no | CONFIRMED_DRAIN |
| 2026-12-08T12:25 | D5E5HDh4 | pumpswap | 15.0 | 32.5 | no | CONFIRMED_DRAIN |
| 2026-12-08T12:34 | 7FiJk7Nt | pumpswap | 15.2 | 32.3 | no | CONFIRMED_DRAIN |
| 2026-12-08T12:34 | HsWzqpUm | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T12:37 | 2iuovAcN | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T13:13 | 4AKnxLE1 | pumpswap | 15.2 | 34.4 | no | CONFIRMED_DRAIN |
| 2026-12-08T13:17 | C73GpL9T | pumpswap | 14.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T13:21 | BMSFHzek | pumpswap | 14.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T13:27 | DPZVPMyf | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T14:08 | CitJEnhr | pumpswap | 13.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T14:14 | CMkc5dCz | meteora-damm-v2 | 11.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T14:27 | 5G7ZkgVR | pumpswap | 14.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T14:36 | 9idmrvzd | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T14:37 | H4CNtk2K | pumpswap | 13.6 | 30.5 | no | CONFIRMED_DRAIN |
| 2026-12-08T14:51 | 6hot9Z7k | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T14:57 | FVPvYDTr | pumpswap | 14.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T14:58 | 9ZR1iREh | pumpswap | 15.5 | 61.9 | no | CONFIRMED_DRAIN |
| 2026-12-08T15:01 | 5uMLzqjs | meteora-dbc | 11.2 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-08T15:09 | 6PNJUj1Y | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T15:13 | ENvGx8fw | pumpswap | 15.5 | 40.1 | no | CONFIRMED_DRAIN |
| 2026-12-08T15:28 | ECcoMKd9 | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T15:28 | 4wa2UEN8 | pumpswap | 14.9 | 81.8 | no | CONFIRMED_DRAIN |
| 2026-12-08T15:46 | 57nfAu3Q | pumpswap | 15.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T15:57 | 6dm2rRFr | pumpswap | 12.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T15:58 | 8bA4Mjzw | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T15:58 | ynebHUyM | meteora-damm-v2 | 12.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T15:58 | 3g9Zv6Fe | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T15:58 | HVccBGzT | meteora-damm-v2 | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T16:03 | Dckv2rFP | meteora-damm-v2 | 12.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T16:18 | G8KPHCXr | pumpswap | 15.5 | 99.9 | no | CONFIRMED_DRAIN |
| 2026-12-08T16:29 | 6gUJcxpM | pumpswap | 11.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T16:31 | 8YbWMN1X | pumpswap | 10.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T16:31 | DuWSJu1t | pumpswap | 14.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T16:43 | 3imXjyoi | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T16:44 | 3ZZqeeCt | meteora-damm-v2 | 12.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T16:44 | 3SEQgNxR | meteora-damm-v2 | 12.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T16:49 | G8uoxN3H | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T16:53 | G1VkdrZB | pumpswap | 12.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T16:58 | AYxxaBfm | pumpswap | 13.8 | 52.9 | no | CONFIRMED_DRAIN |
| 2026-12-08T17:07 | BRLbbLhq | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T17:08 | CZd9GFAj | meteora-damm-v2 | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T17:26 | 4fJMpe31 | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T17:27 | 76KwSAt8 | pumpswap | 14.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T17:38 | 8z2btUta | fluxbeam | 13.8 | 99.9 | no | CONFIRMED_DRAIN |
| 2026-12-08T17:42 | 4zPPGfCi | meteora-damm-v2 | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T17:43 | GpePL6B6 | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T17:46 | 4UYBhLBJ | pumpswap | 15.2 | 33.3 | no | CONFIRMED_DRAIN |
| 2026-12-08T18:00 | H48wvQhz | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T18:06 | aYbg4KoZ | meteora-damm-v2 | 12.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T18:06 | DmZyBfD8 | meteora-damm-v2 | 12.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T18:10 | GpEpcRML | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T18:10 | 6f5kxWw6 | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T18:19 | 41WMrNwP | meteora-dbc | 10.4 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-08T18:24 | Be1neGS2 | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T18:27 | GZEpiS6H | pumpswap | 14.7 | 91.6 | no | CONFIRMED_DRAIN |
| 2026-12-08T18:30 | HChDgzFk | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T18:30 | BzYf2nue | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T18:42 | HM789XbX | meteora-damm-v2 | 10.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T18:42 | 6vtzLiC5 | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T18:55 | 4MRWEkr7 | pumpswap | 15.2 | 30.3 | no | CONFIRMED_DRAIN |
| 2026-12-08T18:57 | ADzPddqq | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T18:58 | BVBHBmbz | pumpswap | 15.3 | 38.7 | no | CONFIRMED_DRAIN |
| 2026-12-08T19:03 | DnKp25HR | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T19:03 | Ft73DatD | pumpswap | 10.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T19:21 | 6Ednh5H7 | pumpswap | 15.1 | 87.5 | no | CONFIRMED_DRAIN |
| 2026-12-08T19:25 | FRNgtTu9 | pumpswap | 12.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T19:37 | Giavy4Bu | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T19:39 | DtooF56a | meteora-dbc | 12.3 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-08T19:48 | 7yQ4LxVK | meteora-damm-v2 | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T20:10 | GzXL14Zb | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T20:15 | FtKBPhSn | pumpswap | 14.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T20:17 | 5L3Z8GXa | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T20:25 | H2qNkYi4 | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T20:28 | EVXYGpS1 | pumpswap | 11.8 | 87.4 | no | CONFIRMED_DRAIN |
| 2026-12-08T20:38 | HYCqCvMp | meteora-damm-v2 | 11.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T20:47 | FQ82jHsa | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T20:47 | 9hK1PnYR | meteora-damm-v2 | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T20:59 | CwtBG25a | meteora-damm-v2 | 10.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T21:02 | ANP4U1WP | meteora-damm-v2 | 10.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T21:04 | 7Up2XoFT | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T21:05 | BNm7cTfg | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T21:41 | 6hmRo89G | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T22:05 | 4aeRht2P | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T22:10 | GzRFSxtw | pumpswap | 13.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T22:10 | A4xFPZx2 | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T22:13 | 4fjvEgeX | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T22:24 | E5gWtUst | pumpswap | 14.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T22:27 | 2y8gCKbN | pumpswap | 15.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T22:51 | 41p2ozwB | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T22:57 | A1kVx8F5 | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T23:00 | G57VQW8q | pumpswap | 14.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T23:01 | 3baLEtM2 | meteora-damm-v2 | 12.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T23:21 | 9bwvvuXE | pumpswap | 15.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T23:36 | 6M7xsu29 | pumpswap | 14.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T23:36 | ArFoGqXV | pumpswap | 15.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T23:36 | DrVGpWPb | pumpswap | 14.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T23:36 | JDstsHiN | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T23:48 | 64uNZSJ9 | pumpswap | 11.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T23:51 | 5n7KjGT8 | pumpswap | 15.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T23:53 | FkAJYt6o | pumpswap | 15.4 | 89.9 | no | CONFIRMED_DRAIN |
| 2026-12-08T23:58 | 4kfa1Sh7 | meteora-damm-v2 | 14.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-08T23:58 | CstDX9BF | pumpswap | 15.8 | 88.2 | no | CONFIRMED_DRAIN |
| 2026-12-09T00:04 | HaXTUk9K | pumpswap | 14.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T00:33 | 9gsDXYUu | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T00:33 | HkrqFFeL | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T00:33 | 8hEpSESu | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T00:33 | 3sXocKRR | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T00:33 | 6sFWZzCr | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T00:43 | 4myCL5BD | pumpswap | 16.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T00:48 | 9NUdmVvi | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T00:49 | 5oqyFBu2 | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T00:57 | Hqqdkfy4 | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T01:01 | J6gFFXdL | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T01:13 | DVeAroDs | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T01:13 | HPsuGrCq | pumpswap | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T01:19 | DihNfkKX | pumpswap | 13.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T01:21 | CHdVZNni | pumpswap | 13.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T01:23 | GA8uU3NC | pumpswap | 14.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T01:23 | CnBDZWXK | pumpswap | 11.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T01:26 | F6bgqaus | pumpswap | 13.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T01:44 | 2CFfFXpv | meteora-damm-v2 | 14.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T01:44 | Aa1mYoFF | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T01:44 | 3jYCVn5w | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T01:44 | D7nPVc68 | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T01:44 | Bh5o3btf | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T01:54 | E7sqvKQ3 | pumpswap | 11.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T02:01 | FUt6aMFU | meteora-damm-v2 | 11.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T02:27 | 3qAizFzW | pumpswap | 10.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T02:30 | 2H7R4ggv | pumpswap | 15.2 | 86.1 | no | CONFIRMED_DRAIN |
| 2026-12-09T02:58 | 4iV39ajK | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T03:05 | 2xRdTKn9 | meteora-damm-v2 | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T03:08 | 735XMRZu | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T03:16 | EVeeqHFo | pumpswap | 14.6 | 93.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T03:25 | ExxzhGe1 | pumpswap | 12.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T03:49 | DYdSCWaP | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T04:07 | 7gozikHF | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T04:09 | EKAwacdx | pumpswap | 15.7 | 69.9 | no | CONFIRMED_DRAIN |
| 2026-12-09T04:11 | 4xVybGUj | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T04:15 | AW7C6gMS | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T04:17 | 2e8v375g | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T04:33 | BdPg54JB | pumpswap | 14.5 | 94.1 | no | CONFIRMED_DRAIN |
| 2026-12-09T04:33 | 56LXC6aD | meteora-damm-v2 | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T04:35 | 2DUg4Lyy | pumpswap | 14.9 | 34.5 | no | CONFIRMED_DRAIN |
| 2026-12-09T04:39 | BBMMKfgq | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T04:44 | BZ6CJrDd | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T04:45 | HmZ14Wte | pumpswap | 10.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T04:47 | 7rECwoYM | meteora-dbc | 15.1 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-09T05:10 | AcvqKNfP | pumpswap | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T05:10 | 3ZGdYNX1 | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T05:10 | 6nTZypfM | pumpswap | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T05:25 | 89GndSwb | pumpswap | 10.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T05:38 | DJw3TYAo | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T05:41 | 2srrayxS | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T05:42 | 8pD3hFnL | pumpswap | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T05:49 | FQ8UTX5m | meteora-dbc | 10.6 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-09T05:49 | 2upK2rLB | pumpswap | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T05:52 | AXikmr91 | meteora-damm-v2 | 14.9 | 31.1 | no | CONFIRMED_DRAIN |
| 2026-12-09T05:53 | 94PNuxKt | pumpswap | 14.6 | 54.9 | no | CONFIRMED_DRAIN |
| 2026-12-09T05:59 | Fo3KuoWs | meteora-damm-v2 | 12.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T06:01 | 884pkmPj | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T06:10 | 9xYBx6hV | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T06:11 | ETzWbRxB | pumpswap | 10.6 | 38.7 | no | CONFIRMED_DRAIN |
| 2026-12-09T06:14 | 2mgRPDiw | pumpswap | 15.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T06:17 | H2VFeYEV | pumpswap | 10.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T06:20 | 3mNZVg8w | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T06:22 | BjokXXeo | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T06:22 | ByqcJQh1 | meteora-damm-v2 | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T06:24 | y2S1WpKL | pumpswap | 15.0 | 32.7 | no | CONFIRMED_DRAIN |
| 2026-12-09T06:26 | CT2Av4F3 | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T06:30 | HWYJRdFo | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T06:30 | 9Z3hB1QY | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T06:31 | 7YVyXp1P | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T06:34 | 6wsp3o4s | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T06:41 | HZdqkkWb | meteora-damm-v2 | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T06:47 | HVNghX5e | pumpswap | 14.9 | 34.4 | no | CONFIRMED_DRAIN |
| 2026-12-09T06:49 | 3u61NdyG | meteora-damm-v2 | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T06:50 | 2Vdrfii8 | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T07:03 | GPkp6HJY | meteora-damm-v2 | 14.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T07:03 | 7t8J27Cj | meteora-damm-v2 | 10.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T07:04 | 4DZQKArD | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T07:04 | GGNdehcH | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T07:04 | 7oNeRU4a | pumpswap | 14.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T07:04 | aUWezpSJ | bags-fm | 15.0 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-09T07:26 | EEgVqVim | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T07:29 | 7FkTcNcT | meteora-damm-v2 | 12.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T07:30 | 9jXLCP89 | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T07:37 | 7kdCTmbW | pumpswap | 10.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T07:46 | 4xBgnDGb | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T07:47 | A25Q1nbX | pumpswap | 15.1 | 35.7 | no | CONFIRMED_DRAIN |
| 2026-12-09T07:51 | 97BqVigj | pumpswap | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T08:03 | FxYicBhi | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T08:19 | PBxgTqJD | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T08:29 | 6RYKpEpz | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T08:36 | 3EdZNVnm | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T08:40 | DNahZhcn | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T08:44 | EUBudiqs | meteora-damm-v2 | 13.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T08:45 | 3Qta1jjy | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T08:48 | 7puLhDCg | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T08:49 | 7iCiXetr | pumpswap | 15.1 | 41.6 | no | CONFIRMED_DRAIN |
| 2026-12-09T08:49 | AE429x4g | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T09:10 | Hgq3kFa1 | meteora-damm-v2 | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T09:21 | DQcxLWmo | pumpswap | 14.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T09:21 | 5M1YhoQK | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T09:24 | 7Kbjbn8o | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T09:36 | 7ZF49HK5 | pumpswap | 14.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T09:51 | EG2PRX2C | pumpswap | 14.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T09:56 | kvrEd5CJ | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T09:57 | ABtWCeGg | meteora-dbc | 15.7 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-09T09:58 | 2CR9B3dJ | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T10:12 | 6ceT7w4X | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T10:13 | AAaLXVp2 | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T10:18 | BuLZ8UxF | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T10:18 | 9wCq4D69 | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T10:18 | 7C3FF2U2 | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T10:37 | 2DkULYUR | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T10:44 | 61KTCcFi | meteora-damm-v2 | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T10:51 | CSREbhNT | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T11:00 | HGKoD2D6 | meteora-damm-v2 | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T11:03 | EC2TGc3T | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T11:09 | 6k11T2Vv | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T11:24 | BGYJFkDn | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T11:24 | EC46PYah | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T11:24 | 8cFW3rWC | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T11:38 | AJyH1sDY | pumpswap | 14.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T11:43 | 4AGiUvD6 | pumpswap | 15.0 | 43.7 | no | CONFIRMED_DRAIN |
| 2026-12-09T11:45 | H7JKpFYi | pumpswap | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T12:00 | BBBj4SLj | pumpswap | 14.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T12:19 | C6Q3n567 | pumpswap | 13.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T12:27 | HPs2VBsN | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T12:51 | 2ppLFwgN | meteora-dbc | 14.7 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-09T12:54 | ExfXjrsn | pumpswap | 14.8 | 33.7 | no | CONFIRMED_DRAIN |
| 2026-12-09T12:55 | GitBfLUe | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T13:02 | 37MnGnf5 | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T13:06 | ALZ9uvaY | pumpswap | 14.5 | 74.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T13:10 | BqwJmcxn | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T13:14 | 9mEGEQhN | pumpswap | 14.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T13:14 | AFXTTWGX | meteora-damm-v2 | 11.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T13:14 | 6BSecGHA | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T13:17 | 55ZsgfQf | pumpswap | 11.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T13:17 | 4fSfpvhF | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T13:35 | 5NpR8nuS | meteora-damm-v2 | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T13:47 | F3gmBo1c | pumpswap | 15.0 | 89.8 | no | CONFIRMED_DRAIN |
| 2026-12-09T13:59 | GdRdDWXz | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T14:01 | FdNv4sAR | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T14:11 | DXTLz2MG | meteora-damm-v2 | 13.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T14:15 | DvCefMoP | pumpswap | 15.1 | 93.2 | no | CONFIRMED_DRAIN |
| 2026-12-09T14:25 | 9m5nURXM | meteora-damm-v2 | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T14:25 | H8EASdSq | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T14:29 | 9Hza234W | pumpswap | 14.8 | 65.2 | no | CONFIRMED_DRAIN |
| 2026-12-09T14:40 | BJ1nykFB | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T14:43 | J3S9wa3j | meteora-damm-v2 | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T14:46 | Gt1juxmS | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T14:47 | CTtMUmCF | pumpswap | 13.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T14:53 | Gs85YZJm | meteora-dbc | 10.6 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-09T14:57 | 7UsnC73e | pumpswap | 14.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T14:59 | SwXRqtT7 | pumpswap | 16.1 | 93.6 | no | CONFIRMED_DRAIN |
| 2026-12-09T15:07 | Fh9yMiKD | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T15:13 | 5gN1TTN1 | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T15:18 | 9tF8biT2 | meteora-damm-v2 | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T15:18 | 4pdA2Suk | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T15:22 | J8Jy9hXa | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T15:26 | Aw2mEmM7 | meteora-dbc | 15.2 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-09T15:35 | 3eSuu98t | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T15:44 | Tk4Q2QYB | meteora-damm-v2 | 10.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T15:49 | 6TdWqi3X | meteora-damm-v2 | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T15:55 | 9LUNix5K | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T16:01 | B34cJpnc | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T16:05 | 7bAh6krb | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T16:08 | 5KkkaMyV | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T16:08 | 47RBzA9h | meteora-damm-v2 | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T16:31 | 4esyqANv | pumpswap | 15.2 | 46.5 | no | CONFIRMED_DRAIN |
| 2026-12-09T16:45 | ECNa2EtH | meteora-dbc | 10.7 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-09T16:52 | 7DA7uEgP | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T17:00 | J6rJxGHS | pumpswap | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T17:12 | GrCbScnS | pumpswap | 15.5 | 42.8 | no | CONFIRMED_DRAIN |
| 2026-12-09T17:16 | EhMbY9mD | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T17:36 | H3fQQV6b | pumpswap | 17.4 | 38.6 | no | CONFIRMED_DRAIN |
| 2026-12-09T17:36 | H1UhQXQq | pumpswap | 18.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T17:36 | Ave7guRB | meteora-dbc | 19.4 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-09T17:53 | ChnkwCm9 | pumpswap | 14.6 | 34.1 | no | CONFIRMED_DRAIN |
| 2026-12-09T17:53 | DeHdVp9h | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T17:53 | 4tRjVo5d | meteora-dbc | 14.9 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-09T18:33 | 8KDjVFsj | pumpswap | 10.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T18:46 | FgpJMser | pumpswap | 15.0 | 35.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T18:51 | bg987rRk | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T19:06 | A3byWy78 | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T19:06 | 5E9SHQVe | pumpswap | 15.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T19:06 | Evrp2YZq | pumpswap | 11.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T19:09 | AVPVGFP6 | meteora-dbc | 15.5 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-09T19:18 | 5gLmdCA4 | pumpswap | 13.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T19:22 | CL6Zt91w | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T19:25 | 95vH4MKo | pumpswap | 10.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T19:26 | BSYXsVsE | meteora-dbc | 11.5 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-09T19:38 | 4UAsPwke | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T19:58 | 6uJS6V5U | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T20:07 | Eyp6vpgE | meteora-dbc | 15.1 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-09T21:06 | F9goWvdA | meteora-damm-v2 | 15.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T21:06 | 4RCVebGg | fluxbeam | 14.7 | 99.8 | no | CONFIRMED_DRAIN |
| 2026-12-09T21:06 | DLHk1Yga | fluxbeam | 14.7 | 99.6 | no | CONFIRMED_DRAIN |
| 2026-12-09T21:17 | 3L5b9TtW | pumpswap | 11.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T21:17 | EeavfPRh | pumpswap | 10.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T23:10 | Amz3q5eT | meteora-damm-v2 | 11.6 | 99.9 | yes | MIGRATION_FALSE |
| 2026-12-09T23:11 | CPbpBxna | meteora-damm-v2 | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T23:11 | CRc6hD1y | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T23:19 | 9BJ7toBg | meteora-damm-v2 | 19.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T23:30 | 8iZRABdk | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T23:43 | FvtKkHZp | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T23:52 | FMWzgP4K | pumpswap | 14.8 | 91.6 | no | CONFIRMED_DRAIN |
| 2026-12-09T23:52 | 2xEF1ZAW | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-09T23:56 | A83AHeYa | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T00:10 | 5GS4Teps | meteora-dbc | 14.5 | 100.0 | no | UNCONFIRMED_BONDING |
| 2026-12-10T01:30 | 2rL51cFw | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T01:54 | AJBFaCFp | pumpswap | 10.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T01:56 | CYBTVYdB | pumpswap | 14.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T02:11 | 2fNuWfrC | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T02:11 | AXJqMnzQ | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T02:11 | DtkbeAW8 | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T02:24 | GBwt5Qco | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T02:39 | sqn2fNEi | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T02:41 | DfSgsP9S | pumpswap | 15.0 | 34.3 | no | CONFIRMED_DRAIN |
| 2026-12-10T02:57 | B8zYe881 | pumpswap | 14.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T03:10 | BiszTEFa | pumpswap | 16.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T03:30 | BWMoGuPg | pumpswap | 15.0 | 32.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T03:31 | 9x7i12PW | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T03:34 | ET9sy9f1 | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T03:39 | 45zMWdgB | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T03:43 | 92q1xZw4 | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T03:45 | 2FPbsyNT | pumpswap | 10.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T04:03 | 2yiugkDu | pumpswap | 10.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T04:03 | HdXDXEFa | pumpswap | 13.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T04:10 | 9KgRkXEu | pumpswap | 14.9 | 32.3 | no | CONFIRMED_DRAIN |
| 2026-12-10T04:16 | Dp2cTW1E | pumpswap | 10.6 | 37.6 | no | CONFIRMED_DRAIN |
| 2026-12-10T04:31 | 3KrCeBcb | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T04:34 | 4SSo4UHU | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T04:40 | DzgiM5P5 | meteora-damm-v2 | 10.6 | 84.5 | no | CONFIRMED_DRAIN |
| 2026-12-10T04:46 | CoJCXp8S | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T04:52 | 6Vu44AUT | pumpswap | 15.0 | 38.1 | no | CONFIRMED_DRAIN |
| 2026-12-10T05:07 | HHzoLT9o | pumpswap | 14.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T05:46 | DUrYu4gf | pumpswap | 13.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T05:48 | B4QHfUL2 | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T05:49 | BijBbJgu | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T05:51 | 34L6EFK4 | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T06:04 | oFL4fqUR | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T06:10 | 5Fmijuf3 | pumpswap | 10.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T06:29 | 4VLVy9FP | pumpswap | 16.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T06:40 | 4fMj1Bo8 | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T06:43 | FVh6xJK3 | pumpswap | 15.0 | 89.7 | no | CONFIRMED_DRAIN |
| 2026-12-10T06:44 | 7J8ZZbKs | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T06:52 | DyNBN3g9 | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T06:59 | 8kihRF2u | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T07:02 | 3PY2pyYN | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T07:05 | 6q6oJtxG | pumpswap | 10.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T07:10 | FUfhfwRH | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T07:13 | 8eERDsfa | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T07:14 | DNX42Vud | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T07:18 | F1jkH1RF | pumpswap | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T07:21 | 8WctwiMW | pumpswap | 15.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T07:24 | i7PEnP2R | pumpswap | 14.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T07:25 | 5cxaf5hS | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T07:36 | DmsmnAaL | pumpswap | 15.0 | 77.9 | no | CONFIRMED_DRAIN |
| 2026-12-10T07:45 | 7hxty74z | pumpswap | 10.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T07:49 | 5fHCDcCA | pumpswap | 15.0 | 88.9 | no | CONFIRMED_DRAIN |
| 2026-12-10T07:49 | 6KDuq3Xv | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T07:49 | 2NH8aegZ | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T07:51 | 59JqfPJp | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T07:51 | Du3FTxa7 | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T07:55 | E4mTPvii | pumpswap | 14.9 | 93.2 | no | CONFIRMED_DRAIN |
| 2026-12-10T08:04 | V4vBZKUu | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T08:13 | CMoaxybV | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T08:21 | KvLm9F8P | pumpswap | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T08:21 | 8DzqFsrY | pumpswap | 14.2 | 45.9 | no | CONFIRMED_DRAIN |
| 2026-12-10T08:37 | 9QhESxVV | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T08:40 | GyT1buDr | pumpswap | 11.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T08:43 | CUepkBUX | meteora-damm-v2 | 11.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T08:56 | 5SbAWWnH | pumpswap | 10.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T08:58 | DydnNYhH | meteora-damm-v2 | 12.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T09:06 | 3HkoKNVQ | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T09:10 | 95PeD4cW | pumpswap | 15.0 | 89.3 | no | CONFIRMED_DRAIN |
| 2026-12-10T09:23 | 95mLXWc5 | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T09:23 | DFacpNp9 | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T09:30 | AFT4Qsi2 | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T09:30 | FwVmPQBx | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T09:33 | 65Urj6js | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T09:33 | HUYTVetY | pumpswap | 10.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T09:36 | CQzx5LuP | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T09:36 | EF4rAQgF | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T09:40 | Ee2Tyqt8 | pumpswap | 12.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T09:43 | 7ko2QgSU | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T09:43 | ph3WHfUj | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T09:47 | Hx3WH6oJ | pumpswap | 14.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T09:58 | 74diNemf | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T10:11 | AXMMnFkH | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T10:13 | 3wTR1YAh | pumpswap | 13.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T10:16 | 9tLhgcqJ | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T10:16 | E7YCMR29 | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T10:16 | 8Sx3JmRt | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T10:19 | 6vFyZu9n | meteora-damm-v2 | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T10:28 | GwUs6fBK | pumpswap | 10.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T10:39 | iFMNKF3m | meteora-damm-v2 | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T10:49 | 2ycHpYEa | pumpswap | 14.9 | 31.9 | no | CONFIRMED_DRAIN |
| 2026-12-10T10:49 | FXPkTZDk | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T10:51 | H9QkVtsU | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T11:20 | 4EW8gReN | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T11:23 | CGS2nqN5 | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T11:24 | c8TLK4NL | pumpswap | 10.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T11:31 | 2kEEWghm | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T11:41 | 2knvxgN6 | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T11:41 | AVZXoQMV | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T11:41 | Bq8HfE14 | pumpswap | 14.6 | 33.4 | no | CONFIRMED_DRAIN |
| 2026-12-10T11:45 | By5XkjEx | pumpswap | 14.6 | 83.8 | no | CONFIRMED_DRAIN |
| 2026-12-10T12:00 | E8iJvXur | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T12:02 | Cng6YBDK | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T12:02 | 4zenewKr | pumpswap | 13.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T12:08 | 39Ms3q7L | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T12:09 | 6ipmiBm9 | pumpswap | 15.1 | 31.2 | no | CONFIRMED_DRAIN |
| 2026-12-10T12:24 | DoHMfecb | pumpswap | 10.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T12:24 | 6AjUZ2Fx | pumpswap | 15.6 | 89.4 | no | CONFIRMED_DRAIN |
| 2026-12-10T12:30 | 7yR4vxTb | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T12:34 | 8hZkdjnt | pumpswap | 15.1 | 34.9 | no | CONFIRMED_DRAIN |
| 2026-12-10T12:41 | 2VzRnu2v | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T12:42 | 2RKgYYr3 | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T12:55 | 6y9aF9XS | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T12:55 | 54TfWL4M | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T13:11 | FJaV6idd | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T13:16 | 7mKf9KVz | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T13:23 | 4yDXCbnE | pumpswap | 14.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T13:23 | 7wmZWwHf | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T13:26 | BBmHKt1B | pumpswap | 13.9 | 87.3 | no | CONFIRMED_DRAIN |
| 2026-12-10T13:31 | 2Ct4Javp | pumpswap | 12.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T13:35 | DVJjBEQG | pumpswap | 15.1 | 32.6 | no | CONFIRMED_DRAIN |
| 2026-12-10T13:44 | 4myzhALp | pumpswap | 15.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T13:56 | 6mZyV1h8 | meteora-damm-v2 | 12.2 | 30.5 | no | CONFIRMED_DRAIN |
| 2026-12-10T13:57 | ADsZWKmX | pumpswap | 13.2 | 91.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T13:59 | DpAQNktA | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T14:09 | 58XkvW5b | pumpswap | 15.0 | 99.8 | no | CONFIRMED_DRAIN |
| 2026-12-10T14:21 | myrRRfHg | pumpswap | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T14:21 | 3hR4vTJE | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T14:27 | 2JaVHc9o | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T14:35 | FTCTeFdu | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T14:43 | GDujYWHM | pumpswap | 11.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T14:55 | FbxrxBZv | meteora-damm-v2 | 12.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T15:18 | 9ZtngLzW | pumpswap | 15.0 | 98.8 | no | CONFIRMED_DRAIN |
| 2026-12-10T15:19 | HpHVgYFG | pumpswap | 15.1 | 52.8 | no | CONFIRMED_DRAIN |
| 2026-12-10T15:19 | CtW2XdVf | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T15:21 | QMzb1EwE | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T15:50 | 81gYNwWP | pumpswap | 15.0 | 52.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T16:20 | ENAwgSFP | pumpswap | 12.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T16:20 | FCvyc8mh | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T16:30 | HLFVwGeb | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T16:31 | 27ihfUXt | pumpswap | 15.0 | 98.9 | no | CONFIRMED_DRAIN |
| 2026-12-10T16:35 | 9Rd4Rm9L | meteora-damm-v2 | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T16:45 | YoeHRSYU | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T16:45 | FJoti8Wt | pumpswap | 14.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T16:51 | 8uGLppMf | meteora-damm-v2 | 10.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T17:01 | HoS3obru | pumpswap | 13.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T17:08 | 4x4j32h9 | meteora-damm-v2 | 10.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T17:09 | FwjpRrrv | pumpswap | 12.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T17:09 | CPFzMEFy | meteora-damm-v2 | 14.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T17:09 | GbRYshhs | pumpswap | 14.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T17:23 | BkNTbqtk | meteora-damm-v2 | 10.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T17:29 | 8CYxemuM | pumpswap | 15.0 | 31.1 | no | CONFIRMED_DRAIN |
| 2026-12-10T18:06 | EkHMmM1V | pumpswap | 14.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T18:06 | 8UuCLg7G | pumpswap | 15.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T18:31 | Be4uk22b | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T18:33 | 5GrJECw7 | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T18:37 | 4Bsx65Gd | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T18:55 | 4XzvZb3J | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T18:55 | 8W4qFcg1 | pumpswap | 12.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T19:10 | FsSMr16w | pumpswap | 15.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T19:41 | Biz5dYKz | pumpswap | 15.0 | 88.7 | no | CONFIRMED_DRAIN |
| 2026-12-10T20:10 | CPAmYr9Y | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T20:10 | DXBPf1wp | pumpswap | 15.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T20:16 | 9oTmkTnW | pumpswap | 16.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T20:47 | EksishwP | pumpswap | 10.6 | 36.7 | no | CONFIRMED_DRAIN |
| 2026-12-10T20:59 | Ffw9m4uk | meteora-damm-v2 | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T21:25 | 7S1zGoKZ | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T21:25 | vPPHqdhq | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T21:28 | GzJsJhij | meteora-dbc | 11.8 | 79.5 | no | UNCONFIRMED_BONDING |
| 2026-12-10T21:28 | E3RkdjaW | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T21:37 | HFiuvvNu | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T21:40 | 9mFNExEe | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T21:48 | D24pZAdr | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T21:51 | AmqyYA5c | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T21:58 | 6HAbNye6 | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T22:09 | 32MfrDLo | pumpswap | 15.3 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T22:16 | 5JgBid16 | pumpswap | 10.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T22:27 | 7p1mgs2r | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T22:36 | 91sYHjMw | pumpswap | 10.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T22:40 | 2go7rins | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T23:01 | 6Nh3RnvR | pumpswap | 12.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T23:15 | 76yucHbP | meteora-damm-v2 | 13.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T23:24 | Ghcff4xQ | pumpswap | 10.6 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-10T23:27 | DgJKDquW | pumpswap | 15.0 | 34.2 | no | CONFIRMED_DRAIN |
| 2026-12-10T23:43 | EaGQ6mB1 | pumpswap | 15.0 | 47.2 | no | CONFIRMED_DRAIN |
| 2026-12-11T00:22 | XZQ9Lo3b | meteora-damm-v2 | 10.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-11T00:45 | CkqXgY17 | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-11T00:45 | Edx6EeVU | pumpswap | 12.1 | 40.2 | no | CONFIRMED_DRAIN |
| 2026-12-11T01:03 | 4xBZE56v | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-11T01:11 | 27z9HrQg | pumpswap | 15.4 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-11T01:15 | Fr9xr5as | pumpswap | 12.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-11T01:19 | 8LozkY6P | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-11T01:30 | 3k7SaJDe | pumpswap | 14.7 | 34.4 | no | CONFIRMED_DRAIN |
| 2026-12-11T01:33 | EqMxy5Ww | pumpswap | 16.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-11T01:48 | 12jJHfqF | pumpswap | 15.1 | 91.8 | no | CONFIRMED_DRAIN |
| 2026-12-11T02:01 | BQeCjveh | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-11T02:07 | CMWC3UbF | pumpswap | 14.9 | 89.5 | no | CONFIRMED_DRAIN |
| 2026-12-11T02:07 | 2ivuCyCH | pumpswap | 15.2 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-11T02:31 | oYy5LzJ5 | pumpswap | 14.7 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-11T02:43 | 2Sn9a3eq | pumpswap | 15.0 | 88.0 | no | CONFIRMED_DRAIN |
| 2026-12-11T02:51 | FhBmqwon | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-11T03:10 | 2AwaoV78 | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-11T03:15 | CigCiM9S | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-11T03:16 | 36FSRyNg | raydium | 10.6 | 47.6 | no | CONFIRMED_DRAIN |
| 2026-12-11T03:19 | 3jhHewZ8 | meteora-damm-v2 | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-11T03:35 | HfKD7QEW | pumpswap | 16.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-11T03:50 | J3Ppdbud | pumpswap | 12.1 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-11T03:52 | BUiZHkL9 | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-11T03:56 | 4S9DkjS4 | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-11T04:13 | 8pWUooqL | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-11T04:19 | HXcXjYs8 | pumpswap | 15.0 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-11T04:22 | BiaGCMc2 | pumpswap | 10.5 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-11T04:41 | GWqYMVUP | pumpswap | 14.9 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-11T04:44 | AtY8jZio | pumpswap | 14.8 | 90.1 | no | CONFIRMED_DRAIN |
| 2026-12-11T04:49 | GGmx5sPx | pumpswap | 14.8 | 100.0 | no | CONFIRMED_DRAIN |
| 2026-12-11T04:53 | 5BX1rbyb | pumpswap | 15.1 | 100.0 | no | CONFIRMED_DRAIN |

- Drain classifications: {'UNVERIFIABLE_BASELINE': 93, 'CONFIRMED_DRAIN': 1370, 'UNCONFIRMED_BONDING': 114, 'MIGRATION_FALSE': 1}

## NO_SELL_ROUTE risk audit

| Alert (UTC) | Pool | DEX | Score | Top10 % |
|---|---|---|---:|---:|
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
| 2026-12-07T03:10 | gccDVggC | pumpswap | 61 | 12.5 |
| 2026-12-07T03:23 | 7JvjHJaW | pumpswap | 66 | 46.9 |
| 2026-12-07T03:31 | HBHFpJin | pumpswap | 37 | 12.7 |
| 2026-12-07T03:36 | LtuK2BqY | pumpswap | 52 | 7.0 |
| 2026-12-07T03:48 | GT4Bsdpa | pumpswap | 59 | 20.9 |
| 2026-12-07T06:01 | EBLmq54J | pump-fun | 53 | 43.1 |
| 2026-12-07T06:01 | 64MKtKgR | pump-fun | 55 | 49.4 |
| 2026-12-07T06:04 | 9HJqoKMK | pump-fun | 57 | 45.7 |
| 2026-12-07T06:07 | 7s5j2zmq | pump-fun | 54 | 41.9 |
| 2026-12-07T06:19 | GJhitTHs | pump-fun | 51 | 47.5 |
| 2026-12-07T06:19 | 7Rj6cQJS | pumpswap | 32 | 13.0 |
| 2026-12-07T06:25 | GwrbkiZg | pump-fun | 55 | 48.3 |
| 2026-12-07T06:25 | BonZ2hgs | pumpswap | 51 | 6.1 |
| 2026-12-07T06:34 | GMtwFobH | pumpswap | 74 | 22.2 |
| 2026-12-07T06:40 | 9gWp5qy2 | pump-fun | 59 | 49.4 |
| 2026-12-07T06:40 | 4Bt444Gx | pumpswap | 69 | 3.4 |
| 2026-12-07T06:41 | 6FpqztZh | pumpswap | 72 | 8.7 |
| 2026-12-07T06:46 | GhQrPFWe | pumpswap | 69 | 4.8 |
| 2026-12-07T07:02 | qbqW1Q8X | pumpswap | 26 | 62.2 |
| 2026-12-07T07:04 | 5eRvHqvb | pumpswap | 34 | 10.9 |
| 2026-12-07T07:16 | 2UDei3Xb | pumpswap | 60 | 8.8 |
| 2026-12-07T07:19 | 2UDei3Xb | pumpswap | 60 | 8.8 |
| 2026-12-07T07:22 | 2UDei3Xb | pumpswap | 60 | 8.8 |
| 2026-12-07T07:25 | 2UDei3Xb | pumpswap | 63 | 8.8 |
| 2026-12-07T07:25 | 8K1rNP7J | pumpswap | 33 | 14.7 |
| 2026-12-07T07:28 | 2UDei3Xb | pumpswap | 63 | 8.8 |
| 2026-12-07T07:31 | 2UDei3Xb | pumpswap | 63 | 8.8 |
| 2026-12-07T07:34 | 2UDei3Xb | pumpswap | 63 | 8.8 |
| 2026-12-07T07:37 | 2UDei3Xb | pumpswap | 63 | 8.8 |
| 2026-12-07T07:40 | 2UDei3Xb | pumpswap | 63 | 8.8 |
| 2026-12-07T07:43 | 2UDei3Xb | pumpswap | 63 | 8.8 |
| 2026-12-07T07:46 | 2UDei3Xb | pumpswap | 63 | 8.8 |
| 2026-12-07T07:49 | 2UDei3Xb | pumpswap | 63 | 8.8 |
| 2026-12-07T07:54 | 2UDei3Xb | pumpswap | 63 | 8.8 |
| 2026-12-07T07:56 | DQPhrCbL | pumpswap | 34 | 11.6 |
| 2026-12-07T07:56 | A1kbLQEi | pumpswap | 31 | 9.1 |
| 2026-12-07T07:59 | 2nBrPmcb | pumpswap | 60 | 11.2 |
| 2026-12-07T08:33 | DmTVFDPh | pumpswap | 77 | 22.2 |
| 2026-12-07T08:35 | BVo72phN | pumpswap | 35 | 20.1 |
| 2026-12-07T08:36 | 2UDei3Xb | pumpswap | 56 | 8.8 |
| 2026-12-07T08:39 | 2UDei3Xb | pumpswap | 56 | 8.8 |
| 2026-12-07T08:42 | 2UDei3Xb | pumpswap | 56 | 8.8 |
| 2026-12-07T08:42 | 8jyVRvWq | pump-fun | 55 | 48.7 |
| 2026-12-07T08:45 | 2UDei3Xb | pumpswap | 56 | 8.8 |
| 2026-12-07T08:48 | 2UDei3Xb | pumpswap | 56 | 8.8 |
| 2026-12-07T08:48 | BLZ46ow2 | pumpswap | 60 | 5.7 |
| 2026-12-07T08:51 | 2UDei3Xb | pumpswap | 56 | 8.8 |
| 2026-12-07T08:54 | 2UDei3Xb | pumpswap | 56 | 8.8 |
| 2026-12-07T08:57 | 2UDei3Xb | pumpswap | 56 | 8.8 |
| 2026-12-07T09:00 | 2UDei3Xb | pumpswap | 56 | 8.8 |
| 2026-12-07T09:06 | QczEma9p | pump-fun | 63 | 45.6 |
| 2026-12-07T09:06 | GYqB8JGN | pump-fun | 58 | 48.4 |
| 2026-12-07T09:09 | J18SCa8T | pumpswap | 63 | 6.1 |
| 2026-12-07T09:13 | 2CX1P84X | pumpswap | 31 | 12.4 |
| 2026-12-07T09:15 | CDxuy6A8 | pumpswap | 53 | 5.2 |
| 2026-12-07T09:55 | A1d5DamF | pumpswap | 34 | 11.5 |
| 2026-12-07T09:58 | 4zXaannZ | pumpswap | 37 | 4.1 |
| 2026-12-07T10:04 | ARL9Sg4T | pumpswap | 59 | 7.9 |
| 2026-12-07T10:37 | 3k1vmubi | pump-fun | 65 | 49.4 |
| 2026-12-07T10:49 | Hfmv4cVz | pumpswap | 31 | 11.7 |
| 2026-12-07T10:52 | GVASaFw8 | pump-fun | 56 | 45.1 |
| 2026-12-07T10:54 | 8JqD2sGK | pumpswap | 70 | 6.0 |
| 2026-12-07T10:57 | Eubk6JwL | pumpswap | 37 | 7.1 |
| 2026-12-07T10:58 | 3pdUmNVK | pump-fun | 51 | 49.3 |
| 2026-12-07T10:58 | 9jqQD4XK | pumpswap | 59 | 6.1 |
| 2026-12-07T11:00 | EnQoC6mR | pumpswap | 79 | 24.7 |
| 2026-12-07T11:00 | L3cayyQu | pumpswap | 73 | 27.0 |
| 2026-12-07T11:01 | 8voyW9Pe | pump-fun | 51 | 47.1 |
| 2026-12-07T11:10 | HQSLPTep | pumpswap | 54 | 35.9 |
| 2026-12-07T11:17 | 71ETTVTG | pumpswap | 58 | 26.1 |
| 2026-12-07T11:28 | FuwZEAay | pumpswap | 59 | 11.1 |
| 2026-12-07T11:30 | CQkcmc2f | pumpswap | 32 | 12.1 |
| 2026-12-07T11:31 | 5gzo3ybk | pump-fun | 51 | 49.5 |
| 2026-12-07T11:36 | 7nmu4nQS | pumpswap | 70 | 2.4 |
| 2026-12-07T11:37 | 6ofXKh6w | pump-fun | 52 | 49.9 |
| 2026-12-07T11:37 | Ggq4fApt | pumpswap | 61 | 10.3 |
| 2026-12-07T12:02 | HeUTukJY | pumpswap | 63 | 9.2 |
| 2026-12-07T12:26 | 5TsAknWE | pump-fun | 59 | 46.0 |
| 2026-12-07T12:41 | 3xogruSQ | pump-fun | 62 | 47.9 |
| 2026-12-07T12:56 | 752qSqM8 | pumpswap | 69 | 11.1 |
| 2026-12-07T12:56 | 6KxrRDuL | pumpswap | 57 | 8.8 |
| 2026-12-07T13:02 | 4XLAeW8N | meteora-damm-v2 | 59 | 3.1 |
| 2026-12-07T13:34 | 6tTwdLU4 | pumpswap | 32 | 18.5 |
| 2026-12-07T13:46 | GKSQQfY4 | pump-fun | 53 | 47.8 |
| 2026-12-07T14:01 | GVL4CERB | pumpswap | 35 | 11.2 |
| 2026-12-07T14:19 | B9AnmfBm | pumpswap | 59 | 11.2 |
| 2026-12-07T14:26 | 7Zo8KXpp | pumpswap | 59 | 6.0 |
| 2026-12-07T14:29 | 3PP42zNX | pumpswap | 62 | 25.4 |
| 2026-12-07T14:49 | GxqsMd4J | pumpswap | 70 | 5.9 |
| 2026-12-07T14:53 | 8q8kHa81 | pumpswap | 36 | 0.6 |
| 2026-12-07T15:13 | 6YuTQErj | pump-fun | 51 | 48.7 |
| 2026-12-07T15:22 | 3S6Lpsb4 | pump-fun | 54 | 49.1 |
| 2026-12-07T15:26 | FebrPuBn | pump-fun | 58 | 45.4 |
| 2026-12-07T15:38 | GUe4wWVC | pumpswap | 63 | 10.6 |
| 2026-12-07T15:43 | 8amQxJEj | pump-fun | 54 | 49.2 |
| 2026-12-07T16:03 | AfwiBf4M | pump-fun | 58 | 49.3 |
| 2026-12-07T16:11 | BBasfz46 | pumpswap | 61 | 8.2 |
| 2026-12-07T16:42 | FCBexCZs | pump-fun | 52 | 49.4 |
| 2026-12-07T16:45 | 879EdnG2 | pump-fun | 63 | 48.8 |
| 2026-12-07T18:06 | Cm497qCQ | pumpswap | 29 | 38.3 |
| 2026-12-07T18:14 | 7AAUXg9V | pump-fun | 53 | 49.8 |
| 2026-12-07T18:57 | 6pMoDAc9 | pumpswap | 37 | 11.4 |
| 2026-12-07T19:12 | AtMHeV3H | pumpswap | 59 | 16.9 |
| 2026-12-07T20:05 | 51sVHZHg | pumpswap | 60 | 0.7 |
| 2026-12-07T20:23 | 61JSd4Ar | pumpswap | 68 | 8.3 |
| 2026-12-07T20:34 | 9NqpbVMg | pump-fun | 55 | 49.6 |
| 2026-12-07T21:04 | FaVJhuTA | pumpswap | 61 | 16.1 |
| 2026-12-07T21:19 | BcQC4wyf | pump-fun | 59 | 45.8 |
| 2026-12-07T21:20 | 9LvL7cLT | meteora-damm-v2 | 60 | 4.7 |
| 2026-12-07T21:43 | 6crJDV2o | pump-fun | 56 | 49.4 |
| 2026-12-07T21:56 | AwesAvdg | pump-fun | 62 | 48.0 |
| 2026-12-07T22:26 | 3ReapdHe | pump-fun | 60 | 49.3 |
| 2026-12-07T22:28 | F1VUcSGr | pumpswap | 60 | 4.3 |
| 2026-12-07T22:44 | Gz5KkVLr | pump-fun | 53 | 49.4 |
| 2026-12-07T23:12 | 5vc5B5Qb | pump-fun | 54 | 49.8 |
| 2026-12-08T00:22 | CbzdBHn3 | pump-fun | 56 | 40.5 |
| 2026-12-08T00:57 | 7BhLVTTx | pump-fun | 67 | 47.5 |
| 2026-12-08T02:13 | EW6HkRxL | pumpswap | 58 | 22.1 |
| 2026-12-08T02:28 | 6fruj74c | pump-fun | 57 | 40.7 |
| 2026-12-08T02:49 | 7dU38CfF | pump-fun | 62 | 46.5 |
| 2026-12-08T02:49 | BGmfYw2V | pumpswap | 36 | 4.8 |
| 2026-12-08T02:49 | FhuZQ7Yp | pumpswap | 37 | 10.3 |
| 2026-12-08T02:53 | DCLJoPmk | pumpswap | 68 | 3.4 |
| 2026-12-08T03:01 | C2XFhdN3 | pumpswap | 31 | 12.6 |
| 2026-12-08T03:24 | FADrPURY | pumpswap | 36 | 9.2 |
| 2026-12-08T03:34 | 8VySQjCf | pump-fun | 62 | 47.7 |
| 2026-12-08T03:44 | EWcftuJL | pumpswap | 31 | 6.6 |
| 2026-12-08T04:23 | v6L6fiPu | pump-fun | 71 | 45.6 |
| 2026-12-08T04:26 | Bqb3MMqF | pump-fun | 50 | 46.9 |
| 2026-12-08T04:26 | 5fsPPiUu | pump-fun | 69 | 48.6 |
| 2026-12-08T04:41 | 8CrdzJfa | pump-fun | 54 | 50.3 |
| 2026-12-08T04:51 | 8ryhjMAh | pumpswap | 36 | 4.0 |
| 2026-12-08T05:02 | 4mxJunpJ | pump-fun | 53 | 49.7 |
| 2026-12-08T05:02 | H7v8YNLc | pump-fun | 60 | 49.2 |
| 2026-12-08T05:51 | EQSGJeDE | pumpswap | 67 | 10.9 |
| 2026-12-08T06:18 | J29hAFGd | pump-fun | 55 | 49.3 |
| 2026-12-08T06:51 | CixQSam8 | pump-fun | 53 | 47.1 |
| 2026-12-08T07:29 | 6N8ToETv | pumpswap | 36 | 5.3 |
| 2026-12-08T07:42 | 82HZNdke | pumpswap | 56 | 26.6 |
| 2026-12-08T07:45 | 636jWbJY | pump-fun | 66 | 46.9 |
| 2026-12-08T07:55 | DrMtPJAb | pumpswap | 60 | 47.8 |
| 2026-12-08T08:32 | 53MceE73 | pumpswap | 34 | 12.1 |
| 2026-12-08T08:47 | D4gNBhz5 | pumpswap | 32 | 18.7 |
| 2026-12-08T09:09 | BFtHcnVm | pumpswap | 31 | 13.5 |
| 2026-12-08T09:17 | Bj4qHFS3 | pumpswap | 34 | 24.7 |
| 2026-12-08T09:22 | BDJPzA9Y | pumpswap | 64 | 46.7 |
| 2026-12-08T09:26 | CA88Xupc | pump-fun | 62 | 47.8 |
| 2026-12-08T09:26 | CqmfH5VK | pumpswap | 36 | 6.6 |
| 2026-12-08T09:40 | HG2YMDaz | pump-fun | 59 | 49.9 |
| 2026-12-08T09:44 | EY5wMDAU | pumpswap | 60 | 4.6 |
| 2026-12-08T09:44 | 8yxXJUw4 | pumpswap | 37 | 9.7 |
| 2026-12-08T10:10 | 5m8YDoqu | pumpswap | 31 | 12.3 |
| 2026-12-08T10:33 | 3H79y8f1 | pumpswap | 73 | 18.9 |
| 2026-12-08T10:36 | 74eekcpm | pumpswap | 63 | 4.3 |
| 2026-12-08T10:37 | HReDfXW9 | pumpswap | 52 | 7.3 |
| 2026-12-08T10:52 | 9fzt8vFn | pump-fun | 50 | 49.6 |
| 2026-12-08T10:53 | BVGCSTpX | pumpswap | 34 | 8.0 |
| 2026-12-08T11:24 | CE2Q2nDc | pumpswap | 55 | 2.7 |
| 2026-12-08T11:28 | 8wnec7qZ | pumpswap | 62 | 8.1 |
| 2026-12-08T11:36 | EPhEes3q | pumpswap | 70 | 19.1 |
| 2026-12-08T11:42 | Ef9j1j6y | pumpswap | 59 | 6.6 |
| 2026-12-08T11:52 | 5JMJp19F | pumpswap | 35 | 9.4 |
| 2026-12-08T12:44 | 6QRoJADA | pumpswap | 58 | 9.9 |
| 2026-12-08T13:01 | 5AahMXzk | pumpswap | 58 | 4.9 |
| 2026-12-08T13:21 | C4su5VSD | pump-fun | 63 | 49.4 |
| 2026-12-08T13:59 | 666NzurB | pumpswap | 60 | 1.1 |
| 2026-12-08T14:00 | Ay6jjS7g | pump-fun | 53 | 44.9 |
| 2026-12-08T14:15 | Cbb3fGW9 | pump-fun | 55 | 49.2 |
| 2026-12-08T15:09 | 4gS2Yb29 | pumpswap | 65 | 41.6 |
| 2026-12-08T15:27 | GrVT7Nvc | pump-fun | 53 | 48.5 |
| 2026-12-08T15:32 | 9eam9g6P | pumpswap | 61 | 16.4 |
| 2026-12-08T15:38 | 6imDV2VP | pumpswap | 71 | 8.1 |
| 2026-12-08T15:50 | Fxs7iNHS | pump-fun | 55 | 49.3 |
| 2026-12-08T16:01 | D5E5HDh4 | pumpswap | 61 | 4.0 |
| 2026-12-08T16:09 | 979y5wte | pump-fun | 55 | 48.0 |
| 2026-12-08T16:41 | BERbPsCe | pump-fun | 54 | 49.2 |
| 2026-12-08T17:10 | 2wzvVMzm | pumpswap | 58 | 15.1 |
| 2026-12-08T17:25 | 42D24sFm | pumpswap | 52 | 9.3 |
| 2026-12-08T17:57 | 8Q8TLGqY | pump-fun | 64 | 48.4 |
| 2026-12-08T18:28 | 6pmtQMgU | pump-fun | 58 | 49.0 |
| 2026-12-08T18:34 | A2tTjuSb | pump-fun | 60 | 49.8 |
| 2026-12-08T18:42 | 6vtzLiC5 | pumpswap | 36 | 14.2 |
| 2026-12-08T19:01 | 3UNBGWfa | pump-fun | 56 | 49.5 |
| 2026-12-08T19:01 | CsihhjEN | pump-fun | 52 | 49.0 |
| 2026-12-08T19:40 | 71ot5Kpr | pumpswap | 68 | 6.0 |
| 2026-12-08T19:45 | B5bSDmF5 | pump-fun | 51 | 49.6 |
| 2026-12-08T19:48 | GbgfHp4K | pumpswap | 63 | 6.1 |
| 2026-12-08T20:02 | 8qtP15PD | pumpswap | 57 | 7.0 |
| 2026-12-08T20:13 | 95tuNFcm | pumpswap | 52 | 30.2 |
| 2026-12-08T20:17 | 5L3Z8GXa | pumpswap | 33 | 8.0 |
| 2026-12-08T20:25 | H2qNkYi4 | pumpswap | 34 | 6.7 |
| 2026-12-08T21:15 | 4n2WFZ3M | pump-fun | 52 | 49.8 |
| 2026-12-08T21:41 | 6hmRo89G | pumpswap | 33 | 5.2 |
| 2026-12-08T21:46 | CGw1dfb3 | pumpswap | 69 | 3.8 |
| 2026-12-08T21:53 | HnCSsEXK | pumpswap | 76 | 8.8 |
| 2026-12-08T22:10 | GzRFSxtw | pumpswap | 32 | 16.9 |
| 2026-12-08T22:24 | E5gWtUst | pumpswap | 32 | 18.5 |
| 2026-12-08T22:46 | DFPjJ4pK | pumpswap | 56 | 47.8 |
| 2026-12-08T22:49 | DFPjJ4pK | pumpswap | 60 | 13.0 |
| 2026-12-08T22:50 | 2qfzg5rA | pumpswap | 61 | 26.4 |
| 2026-12-08T22:52 | DFPjJ4pK | pumpswap | 60 | 13.0 |
| 2026-12-08T22:55 | DFPjJ4pK | pumpswap | 60 | 13.0 |
| 2026-12-08T23:00 | G57VQW8q | pumpswap | 36 | 13.2 |
| 2026-12-08T23:36 | ArFoGqXV | pumpswap | 29 | 50.0 |
| 2026-12-08T23:55 | HQuHFGAE | pumpswap | 56 | 5.9 |
| 2026-12-09T00:04 | HaXTUk9K | pumpswap | 37 | 7.4 |
| 2026-12-09T00:23 | 8MsKCdtL | pump-fun | 53 | 45.2 |
| 2026-12-09T00:33 | 9gsDXYUu | pumpswap | 36 | 1.3 |
| 2026-12-09T00:35 | 4WS43tSw | pump-fun | 55 | 49.4 |
| 2026-12-09T00:43 | 4myCL5BD | pumpswap | 35 | 4.9 |
| 2026-12-09T00:56 | J8X8rMCp | pump-fun | 63 | 48.2 |
| 2026-12-09T01:02 | DaDxsPcs | raydium-clmm | 79 | 15.5 |
| 2026-12-09T01:18 | F1qNcVWH | pumpswap | 58 | 8.4 |
| 2026-12-09T01:44 | Bh5o3btf | pumpswap | 28 | 51.5 |
| 2026-12-09T01:46 | BS5eWrzE | pumpswap | 75 | 0.1 |
| 2026-12-09T02:20 | 3oedye48 | pumpswap | 61 | 15.1 |
| 2026-12-09T02:35 | H8eebFHM | pump-fun | 57 | 49.1 |
| 2026-12-09T02:47 | BVAvXbiW | pump-fun | 53 | 49.3 |
| 2026-12-09T02:57 | ArsSEdX1 | pumpswap | 54 | 43.3 |
| 2026-12-09T03:02 | HENCY1zQ | meteora-dbc | 61 | 50.0 |
| 2026-12-09T03:19 | APKUSQrR | pumpswap | 70 | 3.8 |
| 2026-12-09T03:24 | CGdqWyis | meteora-damm-v2 | 60 | 5.3 |
| 2026-12-09T03:34 | t73tPUW5 | pump-fun | 54 | 47.7 |
| 2026-12-09T03:40 | 8h5k3fA2 | pump-fun | 55 | 49.3 |
| 2026-12-09T03:59 | 7JRAfvJA | pumpswap | 60 | 0.9 |
| 2026-12-09T04:11 | 4xVybGUj | pumpswap | 34 | 12.7 |
| 2026-12-09T04:26 | 5ghVSUjh | pump-fun | 54 | 49.4 |
| 2026-12-09T04:29 | 8gtcFqLQ | pump-fun | 52 | 48.7 |
| 2026-12-09T04:35 | BBvK8iAq | pump-fun | 56 | 49.6 |
| 2026-12-09T04:41 | 43KEPQf7 | pump-fun | 60 | 46.6 |
| 2026-12-09T04:44 | 89bb5h6g | pumpswap | 70 | 6.8 |
| 2026-12-09T04:45 | HmZ14Wte | pumpswap | 33 | 15.9 |
| 2026-12-09T04:47 | FtgEzQc7 | pump-fun | 51 | 49.2 |
| 2026-12-09T04:56 | BgZ7bVQU | pump-fun | 76 | 46.4 |
| 2026-12-09T04:56 | BkXYDJMV | pump-fun | 64 | 46.2 |
| 2026-12-09T05:08 | FgHMCHXn | pump-fun | 59 | 44.0 |
| 2026-12-09T05:20 | HBB5Ey2z | pump-fun | 59 | 45.6 |
| 2026-12-09T05:32 | 3gw4iNVs | pump-fun | 59 | 43.3 |
| 2026-12-09T05:38 | DJw3TYAo | pumpswap | 34 | 24.6 |
| 2026-12-09T06:03 | Cry5Wqjf | pump-fun | 53 | 43.1 |
| 2026-12-09T06:03 | 2bBzxecG | pump-fun | 55 | 47.2 |
| 2026-12-09T06:17 | H2VFeYEV | pumpswap | 37 | 5.3 |
| 2026-12-09T06:26 | CT2Av4F3 | pumpswap | 34 | 10.0 |
| 2026-12-09T06:43 | 2WGp2hSL | pumpswap | 51 | 10.6 |
| 2026-12-09T06:51 | AQGEitBB | pumpswap | 54 | 16.8 |
| 2026-12-09T07:21 | GuGcGqba | pumpswap | 61 | 6.3 |
| 2026-12-09T07:41 | AVzzuYPe | pump-fun | 54 | 48.6 |
| 2026-12-09T07:50 | F6FfvtSC | pumpswap | 56 | 11.4 |
| 2026-12-09T08:03 | FxYicBhi | pumpswap | 33 | 5.5 |
| 2026-12-09T08:09 | 4cZjTjVh | pump-fun | 52 | 48.1 |
| 2026-12-09T08:17 | onPHLq52 | pumpswap | 58 | 24.2 |
| 2026-12-09T08:23 | DLkDQKsc | pumpswap | 65 | 6.0 |
| 2026-12-09T08:44 | 7NEQ4k18 | pumpswap | 60 | 3.7 |
| 2026-12-09T08:50 | GSLXSCNa | pump-fun | 62 | 49.2 |
| 2026-12-09T09:21 | DQcxLWmo | pumpswap | 36 | 4.1 |
| 2026-12-09T09:54 | 31jTJTBq | pumpswap | 61 | 0.6 |
| 2026-12-09T10:05 | J1PvZNce | pumpswap | 58 | 7.1 |
| 2026-12-09T10:09 | 79UtJisy | pumpswap | 60 | 14.3 |
| 2026-12-09T10:13 | AAaLXVp2 | pumpswap | 33 | 18.3 |
| 2026-12-09T10:22 | GyVwymmQ | pumpswap | 60 | 11.7 |
| 2026-12-09T10:29 | EXqsArF4 | pumpswap | 73 | 4.0 |
| 2026-12-09T10:37 | 2DkULYUR | pumpswap | 33 | 18.8 |
| 2026-12-09T10:50 | 8tbs88SF | pump-fun | 55 | 49.3 |
| 2026-12-09T10:51 | CSREbhNT | pumpswap | 36 | 1.6 |
| 2026-12-09T11:01 | Gf7eoqZw | pumpswap | 59 | 3.8 |
| 2026-12-09T11:24 | A25Q1nbX | pumpswap | 31 | 22.2 |
| 2026-12-09T11:24 | BGYJFkDn | pumpswap | 36 | 0.4 |
| 2026-12-09T11:32 | 4P3YeXQv | pump-fun | 56 | 47.7 |
| 2026-12-09T11:35 | DycgfwvA | pumpswap | 55 | 3.0 |
| 2026-12-09T12:02 | CK6WK5vr | pump-fun | 56 | 48.3 |
| 2026-12-09T12:05 | 3gojZriT | pump-fun | 51 | 45.8 |
| 2026-12-09T12:09 | EVyrXtK1 | pump-fun | 50 | 49.0 |
| 2026-12-09T12:09 | KNKeb8Un | pump-fun | 56 | 48.2 |
| 2026-12-09T12:19 | D4AFr9j7 | pumpswap | 78 | 18.2 |
| 2026-12-09T12:27 | 69rqN1Nv | pump-fun | 57 | 49.7 |
| 2026-12-09T12:39 | DVdg7G1r | pump-fun | 56 | 49.8 |
| 2026-12-09T12:54 | 4jSGpDHj | pump-fun | 50 | 48.5 |
| 2026-12-09T13:10 | 61Tg5Pmi | pumpswap | 60 | 13.5 |
| 2026-12-09T13:14 | 9Y16pWMW | pump-fun | 54 | 49.8 |
| 2026-12-09T13:21 | ANFQQ9LU | pumpswap | 68 | 11.2 |
| 2026-12-09T13:26 | 2xLLCBDH | pumpswap | 70 | 1.0 |
| 2026-12-09T13:45 | 4EwsMuvm | pumpswap | 74 | 0.1 |
| 2026-12-09T14:10 | 8i7bjFsY | pump-fun | 61 | 49.1 |
| 2026-12-09T14:16 | 9M9cMWJG | pump-fun | 57 | 49.8 |
| 2026-12-09T14:17 | Bo9HSsnS | pumpswap | 72 | 14.7 |
| 2026-12-09T14:17 | DCqQWEvg | pumpswap | 68 | 2.1 |
| 2026-12-09T14:29 | 9Hza234W | pumpswap | 43 | 8.0 |
| 2026-12-09T14:34 | C96vjuzd | pump-fun | 50 | 49.8 |
| 2026-12-09T14:40 | BJ1nykFB | pumpswap | 35 | 12.2 |
| 2026-12-09T15:36 | 96u4UiLy | pump-fun | 56 | 49.3 |
| 2026-12-09T15:37 | DM7y4umU | pump-fun | 54 | 48.8 |
| 2026-12-09T15:46 | 4bg1VVSv | pumpswap | 59 | 13.2 |
| 2026-12-09T16:01 | B34cJpnc | pumpswap | 35 | 14.9 |
| 2026-12-09T16:03 | 6CUG7p88 | pump-fun | 60 | 44.3 |
| 2026-12-09T16:25 | rzTsZxrj | pump-fun | 65 | 49.4 |
| 2026-12-09T16:28 | 7u6U3XSZ | pump-fun | 67 | 48.9 |
| 2026-12-09T16:32 | Fguo1Par | pumpswap | 78 | 19.8 |
| 2026-12-09T16:53 | 9YQok7kz | pump-fun | 66 | 46.8 |
| 2026-12-09T17:00 | J6rJxGHS | pumpswap | 33 | 8.0 |
| 2026-12-09T17:36 | H1UhQXQq | pumpswap | 34 | 3.6 |
| 2026-12-09T18:22 | DjcaNVwz | pumpswap | 59 | 2.6 |
| 2026-12-09T18:34 | HKdz2s8L | pump-fun | 65 | 49.3 |
| 2026-12-09T18:34 | H6ns3qUi | meteora-dbc | 64 | 50.0 |
| 2026-12-09T18:43 | 8dkgvUcf | pumpswap | 62 | None |
| 2026-12-09T19:06 | Eub4i1qz | pump-fun | 63 | 49.2 |
| 2026-12-09T19:06 | A3byWy78 | pumpswap | 32 | 19.4 |
| 2026-12-09T19:45 | 7i8bQEjP | pump-fun | 59 | 48.9 |
| 2026-12-09T20:05 | CRsM2Vtd | pumpswap | 59 | 11.3 |
| 2026-12-09T21:15 | 8yoCCTXX | pumpswap | 60 | 9.0 |
| 2026-12-09T22:13 | 7MmAo9mj | pump-fun | 54 | 47.3 |
| 2026-12-09T23:15 | BTx5uFyQ | pump-fun | 51 | 49.7 |
| 2026-12-09T23:25 | E2zZ3nD9 | pumpswap | 62 | 2.4 |
| 2026-12-09T23:56 | A83AHeYa | pumpswap | 34 | 24.7 |
| 2026-12-10T01:25 | 7VrNFM4i | pump-fun | 52 | 49.8 |
| 2026-12-10T01:28 | HdtHmTpg | pump-fun | 62 | 49.0 |
| 2026-12-10T01:28 | H7itkkwH | pumpswap | 61 | 8.2 |
| 2026-12-10T01:30 | 2rL51cFw | pumpswap | 29 | 42.0 |
| 2026-12-10T01:59 | HthTa4h9 | pump-fun | 52 | 46.1 |
| 2026-12-10T02:14 | 9M2KKNmv | pump-fun | 62 | 48.1 |
| 2026-12-10T02:35 | 4fsE7vNy | raydium-clmm | 79 | 13.9 |
| 2026-12-10T02:39 | sqn2fNEi | pumpswap | 33 | 16.1 |
| 2026-12-10T02:57 | GdcuBsBL | pump-fun | 55 | 49.7 |
| 2026-12-10T02:57 | E49BSsG5 | pump-fun | 54 | 49.3 |
| 2026-12-10T03:16 | FbyY7WpV | pumpswap | 58 | 9.0 |
| 2026-12-10T03:19 | DywErUmy | pump-fun | 58 | 49.3 |
| 2026-12-10T03:19 | BXNYpCYU | pump-fun | 51 | 49.1 |
| 2026-12-10T03:28 | 6AQywWhz | pump-fun | 57 | 45.8 |
| 2026-12-10T03:29 | C8gwF1or | pumpswap | 60 | 16.1 |
| 2026-12-10T03:34 | Biw4GJGi | pump-fun | 50 | 49.0 |
| 2026-12-10T03:49 | F2CExJyp | pump-fun | 57 | 49.4 |
| 2026-12-10T04:17 | 3adeDzf7 | pump-fun | 63 | 47.6 |
| 2026-12-10T04:23 | 13rJhNn7 | pump-fun | 61 | 43.5 |
| 2026-12-10T04:31 | 3KrCeBcb | pumpswap | 35 | 15.5 |
| 2026-12-10T04:34 | 8qSJajES | pumpswap | 61 | 14.4 |
| 2026-12-10T04:34 | 4SSo4UHU | pumpswap | 34 | 11.7 |
| 2026-12-10T04:49 | DcUz3XPK | pumpswap | 51 | 4.5 |
| 2026-12-10T05:10 | CRcNomFB | pump-fun | 53 | 49.6 |
| 2026-12-10T06:18 | 2EzCPTLN | pumpswap | 63 | 5.7 |
| 2026-12-10T06:33 | HNgds8MK | pumpswap | 59 | 0.7 |
| 2026-12-10T06:57 | 2csinho1 | pump-fun | 55 | 46.0 |
| 2026-12-10T07:06 | DBB4aeEj | pump-fun | 57 | 49.7 |
| 2026-12-10T07:10 | FUfhfwRH | pumpswap | 34 | 6.5 |
| 2026-12-10T07:14 | DNX42Vud | pumpswap | 37 | 8.2 |
| 2026-12-10T07:25 | 2HRXe9UB | pump-fun | 60 | 49.2 |
| 2026-12-10T07:28 | A2q711as | pump-fun | 55 | 49.6 |
| 2026-12-10T07:34 | 3ZAyiapN | pump-fun | 51 | 47.8 |
| 2026-12-10T07:40 | 35ACJEd3 | pump-fun | 54 | 49.3 |
| 2026-12-10T07:43 | 2hNgk9ug | pump-fun | 55 | 47.6 |
| 2026-12-10T07:51 | 59JqfPJp | pumpswap | 34 | 24.7 |
| 2026-12-10T07:58 | E4SMbg7g | pump-fun | 52 | 49.5 |
| 2026-12-10T08:10 | G2uKgpdk | pump-fun | 60 | 49.9 |
| 2026-12-10T08:23 | JCK12nhU | pump-fun | 64 | 48.8 |
| 2026-12-10T08:26 | DwNbGysG | pump-fun | 53 | 49.6 |
| 2026-12-10T08:43 | 2xE8zd2P | pump-fun | 51 | 50.0 |
| 2026-12-10T08:52 | 5CJVC9zG | pump-fun | 52 | 49.4 |
| 2026-12-10T08:56 | 5SbAWWnH | pumpswap | 37 | 6.5 |
| 2026-12-10T09:23 | 4hNG2KyB | pumpswap | 61 | 12.6 |
| 2026-12-10T09:25 | 9rLm9WA4 | pumpswap | 56 | 25.4 |
| 2026-12-10T09:32 | BRj9BgJZ | pumpswap | 56 | 39.9 |
| 2026-12-10T09:33 | 65Urj6js | pumpswap | 35 | 11.7 |
| 2026-12-10T09:36 | CQzx5LuP | pumpswap | 31 | 12.2 |
| 2026-12-10T10:51 | H9QkVtsU | pumpswap | 29 | 45.2 |
| 2026-12-10T10:55 | A7F3svRw | pump-fun | 60 | 49.8 |
| 2026-12-10T11:01 | 24xaGMLd | pump-fun | 55 | 46.1 |
| 2026-12-10T11:06 | ER2uL9BJ | pumpswap | 63 | 26.9 |
| 2026-12-10T11:20 | 4EW8gReN | pumpswap | 34 | 10.5 |
| 2026-12-10T11:31 | HmjorPFE | pumpswap | 52 | 15.7 |
| 2026-12-10T11:31 | 82HD9LZE | pumpswap | 53 | 28.6 |
| 2026-12-10T11:41 | GuJFpXCD | pumpswap | 64 | 14.6 |
| 2026-12-10T11:41 | 2knvxgN6 | pumpswap | 31 | 39.5 |
| 2026-12-10T11:46 | GSDAn2WL | pumpswap | 59 | 8.6 |
| 2026-12-10T11:58 | AoaivdYG | pumpswap | 54 | 11.7 |
| 2026-12-10T12:01 | 48Zm1kmp | pump-fun | 52 | 49.4 |
| 2026-12-10T12:04 | AB8XSVRQ | pumpswap | 72 | 8.5 |
| 2026-12-10T12:16 | Gwg9awfh | pumpswap | 58 | 21.8 |
| 2026-12-10T13:03 | DuczjQwV | pumpswap | 60 | 10.8 |
| 2026-12-10T13:26 | BBmHKt1B | pumpswap | 25 | 55.2 |
| 2026-12-10T13:26 | HMEiELb3 | pump-fun | 50 | 49.8 |
| 2026-12-10T13:31 | 2Ct4Javp | pumpswap | 37 | 8.7 |
| 2026-12-10T14:09 | 58XkvW5b | pumpswap | 33 | 19.4 |
| 2026-12-10T14:13 | 3fW82G6K | pump-fun | 57 | 49.6 |
| 2026-12-10T14:13 | 4HCL3M62 | pumpswap | 71 | 6.1 |
| 2026-12-10T14:55 | AHRMbGWD | pumpswap | 59 | 8.1 |
| 2026-12-10T14:57 | 4ZycrZhH | pump-fun | 54 | 49.7 |
| 2026-12-10T15:04 | DYwkk4CM | pumpswap | 58 | 12.5 |
| 2026-12-10T16:31 | 27ihfUXt | pumpswap | 37 | 13.8 |
| 2026-12-10T17:03 | 8TJoorZ5 | pumpswap | 57 | 38.5 |
| 2026-12-10T17:09 | 9XYKDccJ | pump-fun | 70 | 49.0 |
| 2026-12-10T17:09 | GbRYshhs | pumpswap | 33 | 14.3 |
| 2026-12-10T17:54 | 3ZYypENN | pumpswap | 61 | 35.0 |
| 2026-12-10T17:58 | CgAqestX | pumpswap | 53 | 16.9 |
| 2026-12-10T18:00 | 7oDU2dfF | meteora-damm-v2 | 69 | 5.0 |
| 2026-12-10T18:30 | Hm3UJS8F | pumpswap | 61 | 1.5 |
| 2026-12-10T18:33 | En3Drg3B | pump-fun | 60 | 48.0 |
| 2026-12-10T19:51 | 64zojhnA | raydium-clmm | 66 | 3.0 |
| 2026-12-10T20:29 | 5Eyhe3Vd | pumpswap | 58 | 9.6 |
| 2026-12-10T20:36 | AVagKV6R | pump-fun | 54 | 48.8 |
| 2026-12-10T20:51 | Dn3bKt6s | pumpswap | 65 | 12.2 |
| 2026-12-10T21:57 | 8ga76xG3 | pump-fun | 54 | 48.5 |
| 2026-12-10T22:36 | 91sYHjMw | pumpswap | 37 | 7.8 |
| 2026-12-10T22:37 | B3Wpr623 | pumpswap | 54 | 6.8 |
| 2026-12-10T22:43 | AmUfNfbJ | pump-fun | 57 | 48.4 |
| 2026-12-10T22:46 | 4fF1cabU | pump-fun | 55 | 49.5 |
| 2026-12-10T23:02 | 8Thwo1ia | pumpswap | 57 | 31.4 |
| 2026-12-11T00:04 | AbDMWmv8 | pump-fun | 53 | 49.4 |
| 2026-12-11T00:42 | HN6CYM9c | pump-fun | 50 | 49.3 |
| 2026-12-11T00:46 | H22ueLCN | pumpswap | 58 | 1.1 |
| 2026-12-11T00:51 | 9kZrK4JG | pump-fun | 50 | 49.4 |
| 2026-12-11T01:31 | 9kkJroqt | pump-fun | 57 | 42.6 |
| 2026-12-11T01:37 | 6fCRC5mH | pump-fun | 52 | 49.3 |
| 2026-12-11T01:52 | GRQagwdm | pump-fun | 56 | 49.9 |
| 2026-12-11T01:55 | 7B7U6kUe | pump-fun | 52 | 49.0 |
| 2026-12-11T01:58 | 8XuqpqsN | pump-fun | 58 | 48.3 |
| 2026-12-11T01:58 | CNwVCjuZ | pumpswap | 55 | 12.8 |
| 2026-12-11T02:10 | BUQiLkGo | pump-fun | 52 | 49.1 |
| 2026-12-11T02:13 | 2Mhc2rTW | pump-fun | 54 | 48.4 |
| 2026-12-11T02:52 | FaDiN9zC | pumpswap | 71 | 8.3 |
| 2026-12-11T03:15 | GFni2UCL | pumpswap | 59 | 10.2 |
| 2026-12-11T03:41 | DMkcZCS2 | pump-fun | 50 | 49.6 |
| 2026-12-11T03:44 | 6sdovpQD | pumpswap | 54 | 7.8 |
| 2026-12-11T03:59 | 9FAZnYTe | pumpswap | 64 | 23.8 |
| 2026-12-11T04:13 | GUZDHJc2 | pumpswap | 59 | 12.1 |
| 2026-12-11T04:49 | GGmx5sPx | pumpswap | 34 | 26.2 |

## CoinGecko call budget

- Snapshots stored (one per CoinGecko fetch): 63328
- Active hours: 48.4; fetch rate: 1308.3/hour
- Projected fetches by 15 Dec 18:00 WIB at current rate (stored-snapshot basis; understates: snapshots prune at 48h): 196,755 of 500,000 Analyst calls
- Estimated CoinGecko calls spent (decisions + research cycles, first decision 2026-12-02T13:58): 243,683
- Projected cumulative calls by 15 Dec 18:00 WIB at current rate: 377,110 of 500,000 Analyst calls

## Watchlist health (current)

- Tracked by kind: {'nursery': 30, 'opp': 6, 'watch': 23}
- Tracked pools whose latest reserve is under $500: 0

## Gate criteria

| Criterion | Result | Measured |
|---|---|---|
| Censored opportunity share under 30% | PASS | 15.5% |
| At least 10 labelled opportunity pools | PASS | 164 |
| Opportunity precision at least 50% | PASS | 57.3% |
| Zero stale-baseline drain alerts | PASS | 0 |
| Migration-false drains under 50% of drain pools | PASS | 0.1% |
- Unverifiable-baseline drains: 93 (baseline window predates retained samples — 48h prune before the 14-day retention fix; excluded from the stale count, counted as neither passing nor failing).

**Gate verdict: PASS** (5/5 criteria). A FAIL names the specific defect to fix before the next gate; it is not a verdict on the hackathon entry itself.
