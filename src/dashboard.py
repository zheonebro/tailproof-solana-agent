"""Live audit dashboard: every decision the agent made, with the score
breakdown and the Devnet proof link. Data shown here comes from the
CoinGecko API and is attributed as such."""
from __future__ import annotations

import html
import threading
import time

from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse

from .storage import Store

SOLSCAN_DEVNET_TX = "https://solscan.io/tx/{sig}?cluster=devnet"

DECISION_BADGE_CLASSES = {
    "ALERT_OPPORTUNITY": "decision-opportunity",
    "ALERT_RISK": "decision-risk",
    "WATCHLIST": "decision-watchlist",
    "IGNORE": "decision-ignore",
}


def _decision_badge(decision: str) -> str:
    css_class = DECISION_BADGE_CLASSES.get(decision, "decision-ignore")
    return f'<span class="decision-badge {css_class}">{html.escape(decision)}</span>'


def create_app(store: Store | None = None) -> FastAPI:
    app = FastAPI(title="TailProof — Solana Long-Tail Pool & Risk Sentinel")
    db = store or Store()

    # Header stats are cached for 60s, stale-while-revalidate: an
    # expired cache is served instantly while a background thread
    # refreshes it, so no request ever queues behind a stats scan.
    # The memo count is maintained incrementally (memo_signature is
    # fixed at insert), making refreshes O(new decisions); only the
    # startup pre-warm pays the one full count. The decisions table
    # below stays live on every request.
    _stats_state: dict = {"value": None, "at": 0.0, "memo_base": 0, "memo_last_id": 0}
    _stats_lock = threading.Lock()

    def _refresh_stats() -> None:
        if not _stats_lock.acquire(blocking=False):
            return
        try:
            with db.readonly() as conn:
                max_id = conn.execute(
                    "SELECT COALESCE(MAX(id), 0) FROM decisions"
                ).fetchone()[0]
                added = conn.execute(
                    "SELECT COUNT(*) FROM decisions "
                    "WHERE memo_signature IS NOT NULL AND id > ? AND id <= ?",
                    (_stats_state["memo_last_id"], max_id),
                ).fetchone()[0]
                memos = _stats_state["memo_base"] + int(added)
                value = db.dashboard_stats(conn=conn, memo_count=memos)
            _stats_state.update(
                value=value, at=time.monotonic(),
                memo_base=memos, memo_last_id=int(max_id),
            )
        except Exception as exc:  # keep serving stale; next request retries
            print(f"[dashboard] stats refresh failed: {exc}", flush=True)
        finally:
            _stats_lock.release()

    def cached_stats() -> dict:
        if _stats_state["value"] is None:
            _refresh_stats()
            for _ in range(300):  # pre-warm thread may still be counting
                if _stats_state["value"] is not None:
                    break
                time.sleep(0.1)
            if _stats_state["value"] is None:
                return db.dashboard_stats()
            return _stats_state["value"]
        if time.monotonic() - _stats_state["at"] >= 60:
            threading.Thread(target=_refresh_stats, daemon=True).start()
        return _stats_state["value"]

    threading.Thread(target=_refresh_stats, daemon=True).start()

    @app.get("/api/decisions")
    def decisions(limit: int = 50):
        with db.readonly() as conn:
            return JSONResponse(db.recent_decisions(limit=limit, conn=conn))

    @app.get("/api/watchlist")
    def watchlist():
        with db.readonly() as conn:
            return JSONResponse(db.watch_all(conn=conn))

    @app.get("/", response_class=HTMLResponse)
    def index():
        stats = cached_stats()
        tracked = stats["tracked_by_kind"]
        tracked_detail = " · ".join(
            f"{tracked.get(kind, 0):,} {label}"
            for kind, label in (("opp", "opportunity"), ("watch", "watch"), ("nursery", "nursery"))
        )
        with db.readonly() as conn:
            recent = db.recent_decisions(limit=50, conn=conn)
            watch = db.watch_all(conn=conn)
        rows = []
        for d in recent:
            memo = (
                f'<a class="proof-link" href="{SOLSCAN_DEVNET_TX.format(sig=d["memo_signature"])}">Solscan proof</a>'
                if d["memo_signature"] else '<span class="muted">—</span>'
            )
            rows.append(
                "<tr>"
                f"<td class=\"time\">{html.escape(d['decided_at'])}</td>"
                f"<td class=\"address\">{html.escape(d['pool_address'])}</td>"
                f"<td class=\"score\">{d['score']:.1f}</td>"
                f"<td>{_decision_badge(d['decision'])}</td>"
                f"<td class=\"flags\">{html.escape(', '.join(d['flags']) or '—')}</td>"
                f"<td>{memo}</td>"
                "</tr>"
            )
        watch_rows = "".join(
            "<tr>"
            f"<td class=\"address\">{html.escape(w['pool_address'])}</td>"
            f"<td><span class=\"kind-badge\">{html.escape(w['kind'])}</span></td>"
            f"<td>${(w['last_reserve_usd'] or 0):,.0f}</td>"
            f"<td class=\"time\">{html.escape(w['last_checked_at'] or '')}</td>"
            "</tr>"
            for w in watch
        )
        return f"""<!doctype html>
<html><head><meta charset="utf-8"><meta http-equiv="refresh" content="30">
<title>TailProof — Live Audit</title>
<style>
*{{box-sizing:border-box}}
body{{font-family:system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;margin:0;background:#0b0e14;color:#e6edf3}}
main{{max-width:1320px;margin:0 auto;padding:32px 28px 44px}}
h1{{font-size:32px;line-height:1.15;margin:0 0 12px}}
h2{{font-size:22px;margin:0 0 14px}}
p{{line-height:1.55}}
.lede{{max-width:940px;color:#c9d1d9;font-size:16px}}
.badge{{display:inline-block;background:#1f6feb;color:#fff;padding:5px 11px;border-radius:999px;font-size:13px;font-weight:650}}
.stats{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin:24px 0 14px}}
.stat-card{{background:#111827;border:1px solid #263244;border-radius:14px;padding:18px 18px 16px;min-height:116px}}
.stat-label{{color:#9fb0c3;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase}}
.stat-value{{font-size:34px;font-weight:800;line-height:1.1;margin:8px 0 5px}}
.stat-detail{{color:#9fb0c3;font-size:13px;line-height:1.4}}
.evaluation{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;background:#101722;border:1px solid #2b3a4f;border-radius:14px;padding:16px;margin:14px 0 28px}}
.evaluation h2{{grid-column:1/-1;font-size:16px;margin:0}}
.eval-item{{background:#0b1220;border:1px solid #22314a;border-radius:10px;padding:12px}}
.eval-item strong{{display:block;font-size:20px;margin-bottom:4px}}
.eval-item span{{color:#aebdd0;font-size:13px;line-height:1.4}}
section{{margin-top:30px}}
.table-wrap{{overflow-x:auto;border:1px solid #263244;border-radius:12px}}
table{{border-collapse:collapse;width:100%;min-width:980px;background:#0d1420}}
td,th{{border-bottom:1px solid #22314a;padding:8px 10px;font-size:13px;text-align:left;vertical-align:top}}
th{{background:#131d2c;color:#c9d1d9;font-size:12px;letter-spacing:.04em;text-transform:uppercase}}
tr:last-child td{{border-bottom:0}}
.address{{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:12px;word-break:break-all;min-width:230px}}
.time{{white-space:nowrap;color:#c9d1d9}}
.score{{font-weight:750;text-align:right}}
.flags{{min-width:210px;color:#d6deeb}}
.muted{{color:#8b98a9}}
.decision-badge{{display:inline-block;border-radius:999px;padding:4px 9px;font-size:11px;font-weight:800;letter-spacing:.03em;white-space:nowrap}}
.decision-opportunity{{background:#123d25;color:#7ee787;border:1px solid #238636}}
.decision-risk{{background:#4a1616;color:#ff9b94;border:1px solid #da3633}}
.decision-watchlist{{background:#4a3a08;color:#ffd866;border:1px solid #d29922}}
.decision-ignore{{background:#2d333b;color:#c9d1d9;border:1px solid #6e7681}}
.kind-badge{{display:inline-block;background:#1c2b3f;color:#a5d6ff;border:1px solid #31567d;border-radius:999px;padding:3px 8px;font-size:11px;font-weight:700;text-transform:uppercase}}
a{{color:#58a6ff}}
.proof-link{{font-weight:700;white-space:nowrap}}
@media (max-width:900px){{.stats,.evaluation{{grid-template-columns:repeat(2,minmax(0,1fr))}}main{{padding:24px 16px}}h1{{font-size:26px}}}}
</style></head><body><main>
<section id="overview">
<h1>TailProof — Solana Long-Tail Pool &amp; Risk Sentinel</h1>
<p><span class="badge">Data by Coingecko API</span></p>
<p class="lede">Autonomous agent: discovers new Solana pools via CoinGecko, verifies token
safety on Solana mainnet, tests swap feasibility via Jupiter, and records a
verifiable decision receipt on Solana Devnet. Every score below traces to a
stored CoinGecko snapshot.</p>
<div class="stats" aria-label="Live TailProof statistics">
  <div class="stat-card"><div class="stat-label">Total decisions</div><div class="stat-value">{stats['decisions']:,}</div><div class="stat-detail">Latest decision: {html.escape(stats['latest_decision_at'] or '—')}</div></div>
  <div class="stat-card"><div class="stat-label">Alerts sent</div><div class="stat-value">{stats['alerts_sent']:,}</div><div class="stat-detail">Structured Telegram alerts with sourced figures</div></div>
  <div class="stat-card"><div class="stat-label">Devnet memos</div><div class="stat-value">{stats['devnet_memos']:,}</div><div class="stat-detail">Clickable Solana Devnet decision receipts</div></div>
  <div class="stat-card"><div class="stat-label">Tracked pools</div><div class="stat-value">{stats['tracked_pools']:,}</div><div class="stat-detail">{html.escape(tracked_detail)}</div></div>
</div>
<div class="evaluation" aria-label="Evaluation summary">
  <h2>Evaluation, measured in public</h2>
  <div class="eval-item"><strong>40.0%</strong><span>4 Dec gate precision: FAIL on 130 labelled pools</span></div>
  <div class="eval-item"><strong>FRENZY_FLOW</strong><span>Flow ≥ 20 now blocks launch-frenzy alerts</span></div>
  <div class="eval-item"><strong>58.6%</strong><span>Eventual-alert backtest after FRENZY_FLOW + LAUNCH_DISTRIBUTION</span></div>
  <div class="eval-item"><strong>7.2 sec</strong><span>Median monitor cycle, down from 32.4 sec with parallel segments</span></div>
</div>
</section>
<section id="decisions">
<h2>Recent decisions</h2>
<div class="table-wrap"><table><tr><th>Time (UTC)</th><th>Pool</th><th>Score</th><th>Decision</th><th>Flags</th><th>Devnet proof</th></tr>
{''.join(rows) or '<tr><td colspan="6">No decisions yet</td></tr>'}</table></div>
</section>
<section id="watchlist">
<h2>Watchlist</h2>
<div class="table-wrap"><table><tr><th>Pool</th><th>Kind</th><th>Last reserve (USD)</th><th>Last checked (UTC)</th></tr>
{watch_rows or '<tr><td colspan="4">Empty</td></tr>'}</table></div>
</section>
</main></body></html>"""

    return app


app = create_app()

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
