# TailProof Video Demo Framework

Production target: **12 Dec 2026**. Final runtime target: **2:55**, hard limit
**3:00**. Audience: Superteam and CoinGecko judges. The demo must show the
running product, real data, and clickable proof. It must not use staged
alerts, fabricated figures, API keys, tokens, private chats, or terminal
screens that could expose `.env` content.

Live evidence captured while preparing this framework, 6 Dec 2026 03:00 UTC:

- Dashboard statistics: **82,698 decisions**, **1,773 alerts sent**,
  **1,773 Devnet memos**, **52 tracked pools**.
- Risk case: **HOT! / SOL** on pump-fun, pool
  `D6u7WX8jTM2MNnqQSMYV5Xo9W6QgVKoJEdtwKNVkTdzT`, `ALERT_RISK` at
  2026-12-06T02:49:48Z, score 53.4, flags `HOLDER_CONCENTRATION_HIGH` and
  `NO_SELL_ROUTE`, Devnet memo
  `3WgBmQd2b9iFQiWzLhMSZTCpXvTb2Tfj5JRDDnq7jdARBYRrhYXNLofcPcu2wi7hnC2nYecK7Exfon25yPmU5VHn`.
- Opportunity case: **MOGMAS / SOL** on pumpswap, pool
  `BYybjxtreQLagUBXeMkdrDan77A8R2d3cPZjKW7sEyAz`, `ALERT_OPPORTUNITY`,
  score 78.8, Devnet memo
  `3b2KYK7BWQsTyJFzmrMJ4ZF2Nq2NDbXzzjn79fRnVdX8qHDTgLtdcDjaruWCDajqibHG67fxx5gdQCmc8EMK1sCb`.
- Frenzy-gate era: **44 unique opportunity pools** since
  2026-12-04T18:50:30Z at framework preparation time.

Refresh every number from the live dashboard and database immediately before
recording. If a number changes, update the voiceover and on-screen text, then
re-check the total voiceover word count and runtime.

## Segment plan

### 0:00–0:10 — Hook: the agent is live

**Visual / shot**

1. Open on the dashboard overview at 100% browser zoom.
2. Slow push-in from the full header to the four statistic cards.
3. Cut to a real TailProof Telegram alert for the final 3 seconds. Use a
   fresh alert if one arrives during recording; otherwise use the latest real
   alert capture and keep its timestamp visible.
4. Do not show private chats, chat IDs, phone notifications, or account
   details. Crop to the bot message only.

**Voiceover**

> This is TailProof, running live. A new Solana pool appears, the agent scores it, and a sourced Telegram alert lands with an on-chain receipt.

**On-screen text**

- `TailProof — live agent`
- `Data by Coingecko API`

**Assets**

- `docs/screenshots/dashboard-overview.png` as the framing reference.
- Fresh 1080p dashboard screen recording.
- Telegram alert capture from the user's phone or a cropped desktop capture.
  **User step:** provide or approve the phone capture if desktop capture is
  unavailable.

### 0:10–0:30 — Problem: long-tail pools move faster than manual review

**Visual / shot**

1. Scroll the dashboard watchlist slowly enough for pool addresses, kinds,
   reserves, and checked times to remain readable.
2. Highlight one nursery pool, one watch pool, and one opportunity pool with
   a subtle editor outline.
3. Overlay the drain-timing figures from the 4 Dec evaluation.

**Voiceover**

> Solana's long tail creates thousands of young pools, and the dangerous ones do not wait. In our measured sample, the median opportunity pool that drained did so thirty-five minutes after its alert, and seventy-seven percent drained within an hour. Manual screening cannot keep up, and a score without evidence is not enough.

**On-screen text**

- `Median time to drain: 34.7 min`
- `77% drained within 60 min`
- `Measured from live alerts`

**Assets**

- `docs/screenshots/dashboard-watchlist.png`.
- Fresh watchlist scroll recording.
- Evaluation figures from `docs/evaluation-2026-12-04.md`.

### 0:30–1:10 — Pipeline: Research → Monitor → Decide → Act

**Visual / shot**

1. Start on the dashboard header and statistic cards.
2. Scroll to Recent decisions. Pause on one red `ALERT_RISK`, one yellow
   `WATCHLIST`, and one green `ALERT_OPPORTUNITY` row.
3. Zoom to the flags column while the voiceover names the checks.
4. Cut to the watchlist kind badges to show nursery, watch, and opportunity
   tracking.
5. End on the Solscan proof link in a decision row, but do not click it yet.

**Voiceover**

> TailProof runs four stages. Research polls CoinGecko new, trending, and megafilter pools every two minutes and stores the raw snapshot before scoring. Monitor rechecks tracked pools every minute, so reserve drops and bonding-curve migrations are measured from stored history. Decide applies a deterministic hundred-point score: liquidity, flow, Solana safety, and Jupiter tradability. Act sends the Telegram alert, publishes the dashboard decision, and writes the receipt to Solana Devnet. Opportunity pools stay tracked after the alert, while nursery pools are promoted only when liquidity crosses the gate. A reserve collapse triggers a migration check before the agent calls it a drain.

**On-screen text**

- `Research → Monitor → Decide → Act`
- `Liquidity 25 · Flow 25 · Safety 30 · Tradability 20`
- `Raw snapshot stored before scoring`

**Assets**

- `docs/screenshots/dashboard-decisions.png`.
- `docs/screenshots/dashboard-watchlist.png`.
- Fresh dashboard scroll recording at 1920×1080.

### 1:10–1:35 — Proof: two real decisions on Solscan

**Visual / shot**

1. Click the Solscan proof link for the HOT! / SOL risk decision.
2. Show the Devnet transaction page, successful status, Memo program, and
   memo payload area. Zoom only enough to keep the signature and memo readable.
3. Cut to the MOGMAS / SOL opportunity memo.
4. Return to the dashboard row so judges see the decision-to-proof chain.

**Voiceover**

> Every high-priority decision leaves proof. This HOT pool was flagged for holder concentration and no sell route. Its receipt is on Solana Devnet. This MOGMAS opportunity scored seventy-eight point eight and has its own receipt. The memo binds the pool, score, decision, and a SHA-256 hash of the exact CoinGecko snapshot used. Anyone can open the link and verify the receipt against the alert timestamp.

**On-screen text**

- `HOT! / SOL — ALERT_RISK`
- `MOGMAS / SOL — ALERT_OPPORTUNITY`
- `pool | score | decision | sha256(snapshot)`

**Assets**

- HOT! / SOL Solscan Devnet transaction:
  https://solscan.io/tx/3WgBmQd2b9iFQiWzLhMSZTCpXvTb2Tfj5JRDDnq7jdARBYRrhYXNLofcPcu2wi7hnC2nYecK7Exfon25yPmU5VHn?cluster=devnet
- MOGMAS / SOL Solscan Devnet transaction:
  https://solscan.io/tx/3b2KYK7BWQsTyJFzmrMJ4ZF2Nq2NDbXzzjn79fRnVdX8qHDTgLtdcDjaruWCDajqibHG67fxx5gdQCmc8EMK1sCb?cluster=devnet
- Verified memo payloads to locate on the transaction pages:
  - `tailproof|D6u7WX8jTM2MNnqQSMYV5Xo9W6QgVKoJEdtwKNVkTdzT|53.4|ALERT_RISK|707d573c60f942843d2cbb45125a435f244a3c015d3dacfbf27bdcb6ab4b22f1`
  - `tailproof|BYybjxtreQLagUBXeMkdrDan77A8R2d3cPZjKW7sEyAz|78.8|ALERT_OPPORTUNITY|ad78991adc461462e6e6aebe9d34ee195356b3e35e65c68b8667844faac3fe18`
- Pre-record both pages before the main edit in case the explorer is slow.

### 1:35–2:15 — Evaluation honesty: fail, diagnose, fix, re-measure

**Visual / shot**

1. Close-up on the dashboard evaluation strip: 40.0%, FRENZY_FLOW, 58.6%,
   and 7.2 sec.
2. Overlay a simple two-bar chart: `40.0% live gate precision` and
   `58.6% eventual-alert backtest`. Label the second bar `backtest`, never
   present it as live precision.
3. Show decision rows carrying `FRENZY_FLOW` and `LAUNCH_DISTRIBUTION`.
4. Overlay the cycle-time change: `32.4 sec → 7.2 sec`.

**Voiceover**

> We also publish the failures. The December fourth gate failed precision at forty percent. The drained pools shared a launch-frenzy signature: very high buy flow and very low top-ten holder share. We added FRENZY_FLOW and LAUNCH_DISTRIBUTION gates. In an eventual-alert backtest, precision rose to fifty-eight point six percent. Parallel download-manager cycles also cut the median monitor cycle from thirty-two point four seconds to seven point two. The same report separates confirmed drains from migrations and stale-baseline mistakes, so the fix targets the measured failure instead of hiding it. The next gate reruns the same criteria on post-fix decisions.

**On-screen text**

- `4 Dec gate: FAIL — 40.0% precision`
- `Fix: FRENZY_FLOW + LAUNCH_DISTRIBUTION`
- `Backtest: 58.6% eventual-alert precision`
- `Cycle: 32.4 sec → 7.2 sec`

**Assets**

- Dashboard evaluation strip from `docs/screenshots/dashboard-overview.png`.
- Decision rows from `docs/screenshots/dashboard-decisions.png`.
- `docs/evaluation-2026-12-04.md` for the chart source values.

### 2:15–2:45 — Architecture: CoinGecko data, Solana verification

**Visual / shot**

1. Show a clean editor-built architecture diagram:
   `CoinGecko API → raw snapshot → Solana RPC + Jupiter → score → Telegram + dashboard + Devnet memo`.
2. Highlight each block as the voiceover names it.
3. Briefly show the README headings for CoinGecko and Solana usage.
4. Show one MCP tool call (`tailproof_pool_check`) returning a live score, proving other agents can consume TailProof directly.
5. Keep the CoinGecko attribution visible on the diagram and dashboard shots.

**Voiceover**

> CoinGecko is the only market-data source: new pools, trending pools, megafilter, pool details, and token pools for migration checks. Solana mainnet verifies mint and freeze authority plus holder concentration. Jupiter tests both buy and sell routes, including the reversed quote that exposes unsellable tokens. SQLite keeps the raw evidence replayable. The scoring engine is deterministic, so the same snapshot and checks always produce the same decision. Other agents can query all of it through the MCP server. That makes every alert replayable during evaluation.

**On-screen text**

- `CoinGecko: discovery + pool history`
- `Solana RPC: authority + holders`
- `Jupiter: buy route + sell route`
- `Data by Coingecko API`

**Assets**

- Architecture diagram built during editing from the pipeline above.
- README sections `Role of the CoinGecko API` and `Role of Solana`.
- Dashboard overview for the attribution badge.

### 2:45–3:00 — Close: live, auditable, and ready to inspect

**Visual / shot**

1. Return to the dashboard overview with refreshed live statistics.
2. End card for the final 5 seconds: TailProof name, GitHub repository,
   dashboard/demo link used for submission, and CoinGecko attribution.
3. Keep the end card still long enough for judges to read the repository URL.

**Voiceover**

> TailProof is live, measured in public, and built to be audited. Explore the dashboard, verify the receipts, and inspect the open-source agent on GitHub. The evaluation reports and screenshots are in the repository too.

**On-screen text**

- `github.com/zheonebro/tailproof-solana-agent`
- `Live dashboard · Telegram alerts · Devnet receipts`
- `Data by Coingecko API`

**Assets**

- Fresh dashboard overview recording with production-day statistics.
- End-card graphic made during editing.
- Public repository URL: https://github.com/zheonebro/tailproof-solana-agent

## Voiceover timing check

The seven voiceover blocks above total **448 words**. At a clear demo pace of
about 155 words per minute, the spoken track is approximately **2:53**
before editing pauses. Record segment by segment, trim silence, and keep the
exported file at or below **3:00**. If production-day statistics require new
numbers, preserve the word count or re-time the full track before editing.

## Production checklist for 12 Dec 2026

### Before recording

- [ ] Confirm `tailproof-agent` and `tailproof-dashboard` are active and the
      dashboard returns HTTP 200.
- [ ] Read the four dashboard counters and update every spoken and on-screen
      number from live data.
- [ ] Re-run the evaluation summary check; replace the 58.6% backtest claim
      with the 7 Dec gate result if the newer gate supersedes it.
- [ ] Verify both Solscan Devnet links open the intended transactions.
- [ ] Choose one fresh real Telegram alert. If none arrives during the
      recording window, use the latest real alert and keep its timestamp.
- [ ] Hide bookmarks, unrelated tabs, desktop notifications, private chats,
      and any terminal window. Never open `.env`, key files, or token pages.
- [ ] Set the browser to 100% zoom and record at 1920×1080, 30 fps.

### Recording

- [ ] Record the dashboard overview, decisions scroll, watchlist scroll, and
      evaluation-strip close-up as separate clips.
- [ ] Record both Solscan pages as separate clips.
- [ ] Capture the Telegram alert from the user's phone or desktop with only
      the bot message visible. **User step:** supply the phone capture if the
      desktop route is unavailable.
- [ ] Record 3 seconds of still footage at the start and end of every clip
      for clean cuts.
- [ ] Keep cursor movement slow and deliberate; pause on every proof link and
      decision badge named in the voiceover.

### Voiceover and edit

- [ ] Generate the voiceover with Gemini TTS or record the user's voice.
      Produce one WAV per segment.
- [ ] Check pronunciation of CoinGecko, Solana, Jupiter, Solscan, MOGMAS,
      FRENZY_FLOW, and LAUNCH_DISTRIBUTION.
- [ ] Edit with ffmpeg: concatenate clips, add the architecture diagram and
      evaluation chart, burn in captions, and normalize loudness.
- [ ] Export H.264 MP4 at 1920×1080 with AAC audio. Target 2:55; reject any
      export longer than 3:00.
- [ ] Create an SRT caption file matching the final voiceover exactly.
- [ ] Make a thumbnail from the dashboard overview with the text
      `TailProof — Live Solana Risk Sentinel`.

### Quality gate before upload

- [ ] Watch the full video muted: the story must remain understandable from
      visuals and captions.
- [ ] Watch again with sound: every number must match the dashboard,
      evaluation report, or Solscan page shown.
- [ ] Inspect frames for API keys, bot tokens, chat IDs, private messages,
      wallet secrets, and unrelated browser content.
- [ ] Confirm `Data by Coingecko API` appears on dashboard footage, the
      architecture diagram, and the end card.
- [ ] Confirm the backtest is labeled as a backtest, not live precision.
- [ ] Confirm the repository URL is readable and correct.
- [ ] Run the repository secret scan before any related commit or push.

### Upload and submission handoff

- [ ] Upload the approved final cut to YouTube as a public video only after
      the user approves the final video. Uploading is not part of framework
      preparation.
- [ ] Put the repository, dashboard/demo, and video links in the YouTube
      description.
- [ ] On 15 Dec, after final user approval, place the public video link in
      the Superteam Earn submission with the repository and live demo links.
- [ ] Keep the final MP4, SRT, thumbnail, and production-day statistics with
      the submission evidence.
