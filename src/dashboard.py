"""Live audit dashboard: every decision the agent made, with the score
breakdown and the Devnet proof link. Data shown here comes from the
CoinGecko API and is attributed as such."""
from __future__ import annotations

import html

from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse

from .storage import Store

SOLSCAN_DEVNET_TX = "https://solscan.io/tx/{sig}?cluster=devnet"


def create_app(store: Store | None = None) -> FastAPI:
    app = FastAPI(title="TailProof — Solana Long-Tail Pool & Risk Sentinel")
    db = store or Store()

    @app.get("/api/decisions")
    def decisions(limit: int = 50):
        return JSONResponse(db.recent_decisions(limit=limit))

    @app.get("/api/watchlist")
    def watchlist():
        return JSONResponse(db.watch_all())

    @app.get("/", response_class=HTMLResponse)
    def index():
        rows = []
        for d in db.recent_decisions(limit=50):
            memo = (
                f'<a href="{SOLSCAN_DEVNET_TX.format(sig=d["memo_signature"])}">proof</a>'
                if d["memo_signature"] else "—"
            )
            rows.append(
                "<tr>"
                f"<td>{html.escape(d['decided_at'])}</td>"
                f"<td>{html.escape(d['pool_address'])}</td>"
                f"<td>{d['score']:.1f}</td>"
                f"<td>{html.escape(d['decision'])}</td>"
                f"<td>{html.escape(', '.join(d['flags']))}</td>"
                f"<td>{memo}</td>"
                "</tr>"
            )
        watch_rows = "".join(
            f"<tr><td>{html.escape(w['pool_address'])}</td>"
            f"<td>${(w['last_reserve_usd'] or 0):,.0f}</td>"
            f"<td>{html.escape(w['last_checked_at'] or '')}</td></tr>"
            for w in db.watch_all()
        )
        return f"""<!doctype html>
<html><head><meta charset="utf-8"><meta http-equiv="refresh" content="30">
<title>TailProof — Live Audit</title>
<style>body{{font-family:system-ui,sans-serif;margin:2rem;background:#0b0e14;color:#e6e6e6}}
table{{border-collapse:collapse;width:100%;margin-bottom:2rem}}
td,th{{border:1px solid #333;padding:6px 8px;font-size:13px;text-align:left}}
.badge{{display:inline-block;background:#1f6feb;color:#fff;padding:4px 10px;border-radius:6px;font-size:13px}}
a{{color:#58a6ff}}</style></head><body>
<h1>TailProof — Solana Long-Tail Pool &amp; Risk Sentinel</h1>
<p><span class="badge">Data by Coingecko API</span></p>
<p>Autonomous agent: discovers new Solana pools via CoinGecko, verifies token
safety on Solana mainnet, tests swap feasibility via Jupiter, and records a
verifiable decision receipt on Solana Devnet. Every score below traces to a
stored CoinGecko snapshot.</p>
<h2>Recent decisions</h2>
<table><tr><th>Time (UTC)</th><th>Pool</th><th>Score</th><th>Decision</th><th>Flags</th><th>Devnet proof</th></tr>
{''.join(rows) or '<tr><td colspan="6">No decisions yet</td></tr>'}</table>
<h2>Watchlist</h2>
<table><tr><th>Pool</th><th>Last reserve (USD)</th><th>Last checked (UTC)</th></tr>
{watch_rows or '<tr><td colspan="3">Empty</td></tr>'}</table>
</body></html>"""

    return app


app = create_app()

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
