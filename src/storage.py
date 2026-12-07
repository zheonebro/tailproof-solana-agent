"""SQLite storage for snapshots, watchlist, and decisions.

Raw CoinGecko JSON is stored before scoring so every decision can be
replayed and audited. Snapshots older than 48 hours are pruned to keep the
VM footprint small.
"""
from __future__ import annotations

import json
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone

SCHEMA = """
CREATE TABLE IF NOT EXISTS snapshots (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fetched_at TEXT NOT NULL,
    endpoint TEXT NOT NULL,
    pool_address TEXT,
    raw_json TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS pools (
    address TEXT PRIMARY KEY,
    first_seen TEXT NOT NULL,
    last_seen TEXT NOT NULL,
    name TEXT,
    dex_id TEXT,
    base_mint TEXT,
    quote_mint TEXT,
    pool_created_at TEXT
);
CREATE TABLE IF NOT EXISTS watchlist (
    pool_address TEXT PRIMARY KEY,
    added_at TEXT NOT NULL,
    last_reserve_usd REAL,
    last_checked_at TEXT,
    kind TEXT NOT NULL DEFAULT 'watch'
);
CREATE TABLE IF NOT EXISTS decisions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    decided_at TEXT NOT NULL,
    pool_address TEXT NOT NULL,
    score REAL NOT NULL,
    decision TEXT NOT NULL,
    components_json TEXT NOT NULL,
    flags_json TEXT NOT NULL,
    reasons_json TEXT NOT NULL,
    snapshot_id INTEGER,
    memo_signature TEXT
);
CREATE TABLE IF NOT EXISTS alerts_sent (
    pool_address TEXT NOT NULL,
    decision TEXT NOT NULL,
    sent_at TEXT NOT NULL,
    PRIMARY KEY (pool_address, decision, sent_at)
);
CREATE TABLE IF NOT EXISTS reserve_samples (
    pool_address TEXT NOT NULL,
    sampled_at TEXT NOT NULL,
    reserve_usd REAL NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_reserve_samples_pool_time
    ON reserve_samples (pool_address, sampled_at);
"""


class Store:
    def __init__(self, path: str = "tailproof.db"):
        # check_same_thread=False: the dashboard serves from worker threads.
        # WAL + busy_timeout: the agent writes while the dashboard reads the
        # same DB; rollback-journal mode made readers/writers lock each
        # other out ("database is locked" -> dashboard HTTP 500).
        self._path = path
        self._db = sqlite3.connect(path, check_same_thread=False, timeout=30)
        self._db.execute("PRAGMA journal_mode=WAL")
        self._db.execute("PRAGMA busy_timeout=30000")
        self._db.execute("PRAGMA synchronous=NORMAL")
        self._db.executescript(SCHEMA)
        # Migration for databases created before the watchlist kind column.
        cols = {r[1] for r in self._db.execute("PRAGMA table_info(watchlist)")}
        if "kind" not in cols:
            self._db.execute("ALTER TABLE watchlist ADD COLUMN kind TEXT NOT NULL DEFAULT 'watch'")
        self._db.commit()

    def close(self) -> None:
        self._db.close()

    @contextmanager
    def readonly(self):
        """Yield a short-lived read-only connection for dashboard reads.

        The dashboard serves from a thread pool; sharing the writer
        connection across those threads serialised every request behind
        whichever query was stuck reading pages from disk, and the long
        read snapshot blocked WAL checkpointing. A fresh read-only
        connection per request keeps reads independent, fails fast
        (5s instead of 30s), and never holds the writer connection.
        """
        if self._path == ":memory:":
            yield self._db
            return
        try:
            conn = sqlite3.connect(
                f"file:{self._path}?mode=ro", uri=True, timeout=5,
                check_same_thread=False,
            )
        except sqlite3.Error:
            conn = sqlite3.connect(self._path, timeout=5, check_same_thread=False)
        try:
            conn.execute("PRAGMA busy_timeout=5000")
            conn.execute("PRAGMA query_only=ON")
            yield conn
        finally:
            conn.close()

    def save_snapshot(self, fetched_at: str, endpoint: str, pool_address: str | None, raw: dict) -> int:
        cur = self._db.execute(
            "INSERT INTO snapshots (fetched_at, endpoint, pool_address, raw_json) VALUES (?, ?, ?, ?)",
            (fetched_at, endpoint, pool_address, json.dumps(raw)),
        )
        self._db.commit()
        return int(cur.lastrowid)

    def upsert_pool(self, pool: dict, seen_at: str) -> None:
        self._db.execute(
            """
            INSERT INTO pools (address, first_seen, last_seen, name, dex_id, base_mint, quote_mint, pool_created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(address) DO UPDATE SET last_seen = excluded.last_seen
            """,
            (
                pool["address"], seen_at, seen_at, pool.get("name", ""), pool.get("dex_id", ""),
                pool.get("base_mint", ""), pool.get("quote_mint", ""), pool.get("pool_created_at", ""),
            ),
        )
        self._db.commit()

    def watch_add(self, pool_address: str, reserve_usd: float, at: str, kind: str = "watch") -> None:
        self._db.execute(
            """
            INSERT INTO watchlist (pool_address, added_at, last_reserve_usd, last_checked_at, kind)
            VALUES (?, ?, ?, ?, ?)
            ON CONFLICT(pool_address) DO UPDATE SET last_reserve_usd = excluded.last_reserve_usd,
                last_checked_at = excluded.last_checked_at, kind = excluded.kind
            """,
            (pool_address, at, reserve_usd, at, kind),
        )
        self._db.commit()

    def watch_all(self, conn=None) -> list[dict]:
        rows = (conn or self._db).execute(
            "SELECT pool_address, last_reserve_usd, last_checked_at, kind FROM watchlist"
        ).fetchall()
        return [
            {"pool_address": r[0], "last_reserve_usd": r[1], "last_checked_at": r[2], "kind": r[3]}
            for r in rows
        ]

    def save_decision(self, decided_at: str, pool_address: str, result, snapshot_id: int | None,
                      memo_signature: str | None) -> int:
        cur = self._db.execute(
            """
            INSERT INTO decisions (decided_at, pool_address, score, decision, components_json,
                                   flags_json, reasons_json, snapshot_id, memo_signature)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                decided_at, pool_address, result.total, result.decision.value,
                json.dumps(result.components), json.dumps(result.flags),
                json.dumps(result.reasons), snapshot_id, memo_signature,
            ),
        )
        self._db.commit()
        return int(cur.lastrowid)

    def last_alert_at(self, pool_address: str, decision: str) -> str | None:
        row = self._db.execute(
            "SELECT MAX(sent_at) FROM alerts_sent WHERE pool_address = ? AND decision = ?",
            (pool_address, decision),
        ).fetchone()
        return row[0] if row else None

    def record_alert(self, pool_address: str, decision: str, sent_at: str) -> None:
        self._db.execute(
            "INSERT OR IGNORE INTO alerts_sent (pool_address, decision, sent_at) VALUES (?, ?, ?)",
            (pool_address, decision, sent_at),
        )
        self._db.commit()

    def dashboard_stats(self, conn=None, memo_count: int | None = None) -> dict:
        """Aggregate counters for the live audit dashboard header.

        Decisions are append-only (AUTOINCREMENT, never deleted), so
        MAX(id) equals COUNT(*) without scanning the wide decisions
        table; the latest timestamp comes from the newest row by id.
        The memo count is the one remaining scan: HTTP callers pass a
        memo_count maintained incrementally (memo_signature is set at
        insert and never updated, so counting only newer ids is exact).
        """
        db = conn or self._db
        decisions = db.execute(
            "SELECT COALESCE(MAX(id), 0) FROM decisions"
        ).fetchone()[0]
        latest = db.execute(
            "SELECT decided_at FROM decisions ORDER BY id DESC LIMIT 1"
        ).fetchone()
        alerts_sent = db.execute("SELECT COUNT(*) FROM alerts_sent").fetchone()[0]
        devnet_memos = memo_count
        if devnet_memos is None:
            devnet_memos = db.execute(
                "SELECT COUNT(*) FROM decisions WHERE memo_signature IS NOT NULL"
            ).fetchone()[0]
        tracked_pools = db.execute("SELECT COUNT(*) FROM watchlist").fetchone()[0]
        tracked_by_kind = {
            kind: int(count)
            for kind, count in db.execute(
                "SELECT kind, COUNT(*) FROM watchlist GROUP BY kind"
            ).fetchall()
        }
        return {
            "decisions": int(decisions),
            "alerts_sent": int(alerts_sent),
            "devnet_memos": int(devnet_memos),
            "tracked_pools": int(tracked_pools),
            "tracked_by_kind": tracked_by_kind,
            "latest_decision_at": latest[0] if latest else None,
        }

    def recent_decisions(self, limit: int = 50, conn=None) -> list[dict]:
        rows = (conn or self._db).execute(
            """
            SELECT decided_at, pool_address, score, decision, flags_json, memo_signature
            FROM decisions ORDER BY id DESC LIMIT ?
            """,
            (limit,),
        ).fetchall()
        return [
            {
                "decided_at": r[0], "pool_address": r[1], "score": r[2],
                # Legacy rows can carry NULL flags_json; treat as no flags.
                "decision": r[3], "flags": json.loads(r[4] or "[]"),
                "memo_signature": r[5],
            }
            for r in rows
        ]

    def decision_by_memo(self, memo_signature: str, conn=None) -> dict | None:
        """Look up the decision a Devnet receipt was written for."""
        row = (conn or self._db).execute(
            """
            SELECT decided_at, pool_address, score, decision, flags_json, reasons_json
            FROM decisions WHERE memo_signature = ?
            """,
            (memo_signature,),
        ).fetchone()
        if not row:
            return None
        return {
            "decided_at": row[0], "pool_address": row[1], "score": row[2],
            "decision": row[3], "flags": json.loads(row[4] or "[]"),
            "reasons": json.loads(row[5] or "[]"), "memo_signature": memo_signature,
        }

    def pool_decisions(self, pool_address: str, limit: int = 5, conn=None) -> list[dict]:
        rows = (conn or self._db).execute(
            """
            SELECT decided_at, score, decision, flags_json, memo_signature
            FROM decisions WHERE pool_address = ? ORDER BY id DESC LIMIT ?
            """,
            (pool_address, limit),
        ).fetchall()
        return [
            {
                "decided_at": r[0], "score": r[1], "decision": r[2],
                "flags": json.loads(r[3] or "[]"), "memo_signature": r[4],
            }
            for r in rows
        ]

    def prune_snapshots(self, keep_hours: int = 48, alerted_keep_hours: int = 24 * 14) -> int:
        """Prune snapshots and reserve samples older than keep_hours.

        Reserve samples of pools that ever received an alert decision
        (ALERT_OPPORTUNITY / ALERT_RISK) are kept alerted_keep_hours
        instead. The 7 Dec 2026 gate showed the 48-hour prune deleting
        the evidence the gate audits: the 4 Dec gate labelled 130
        opportunity pools over the same window, the 7 Dec gate only 65,
        and all 386 stale-baseline drains sat before the prune cutoff,
        so gates over a longer window could no longer be measured.
        Snapshots (raw JSON) still prune at keep_hours; the gate audits
        reserve samples, not snapshots.
        """
        cutoff = (datetime.now(timezone.utc) - timedelta(hours=keep_hours)).isoformat()
        alerted_cutoff = (
            datetime.now(timezone.utc) - timedelta(hours=alerted_keep_hours)
        ).isoformat()
        cur = self._db.execute("DELETE FROM snapshots WHERE fetched_at < ?", (cutoff,))
        alerted = (
            "SELECT DISTINCT pool_address FROM decisions "
            "WHERE decision IN ('ALERT_OPPORTUNITY', 'ALERT_RISK')"
        )
        self._db.execute(
            f"""DELETE FROM reserve_samples WHERE sampled_at < ?
                AND pool_address NOT IN ({alerted})""",
            (cutoff,),
        )
        self._db.execute(
            f"""DELETE FROM reserve_samples WHERE sampled_at < ?
                AND pool_address IN ({alerted})""",
            (alerted_cutoff,),
        )
        self._db.commit()
        return cur.rowcount

    def add_reserve_sample(self, pool_address: str, sampled_at: str, reserve_usd: float) -> None:
        self._db.execute(
            "INSERT INTO reserve_samples (pool_address, sampled_at, reserve_usd) VALUES (?, ?, ?)",
            (pool_address, sampled_at, reserve_usd),
        )
        self._db.commit()

    def reserve_near(self, pool_address: str, target_iso: str) -> float | None:
        """Reserve sample closest to (and not after) the target time."""
        row = self._db.execute(
            """
            SELECT reserve_usd FROM reserve_samples
            WHERE pool_address = ? AND sampled_at <= ?
            ORDER BY sampled_at DESC LIMIT 1
            """,
            (pool_address, target_iso),
        ).fetchone()
        return float(row[0]) if row else None

    def reserve_baseline(self, pool_address: str, now_iso: str,
                         window_minutes: float = 15.0, tolerance_minutes: float = 5.0) -> float | None:
        """Reserve sample for drain detection: the sample closest to
        ``window_minutes`` ago, but only when it was actually taken
        within ``tolerance_minutes`` of that target.

        Without the freshness window, a pool last sampled hours ago
        (for example across an agent outage) would produce a
        "dropped in 15m" verdict from a stale baseline. Returning None
        means "insufficient history", never "no drain".
        """
        now = datetime.fromisoformat(now_iso)
        target = now - timedelta(minutes=window_minutes)
        lo = (target - timedelta(minutes=tolerance_minutes)).isoformat()
        hi = (target + timedelta(minutes=tolerance_minutes)).isoformat()
        rows = self._db.execute(
            """
            SELECT sampled_at, reserve_usd FROM reserve_samples
            WHERE pool_address = ? AND sampled_at >= ? AND sampled_at <= ?
            """,
            (pool_address, lo, hi),
        ).fetchall()
        if not rows:
            return None
        best = min(rows, key=lambda r: abs((datetime.fromisoformat(r[0]) - target).total_seconds()))
        return float(best[1])

    def latest_reserve(self, pool_address: str) -> tuple[str, float] | None:
        row = self._db.execute(
            """
            SELECT sampled_at, reserve_usd FROM reserve_samples
            WHERE pool_address = ? ORDER BY sampled_at DESC LIMIT 1
            """,
            (pool_address,),
        ).fetchone()
        return (row[0], float(row[1])) if row else None

    def sibling_pools(self, base_mint: str, exclude_address: str) -> list[dict]:
        """Other known pools for the same token (migration successors)."""
        rows = self._db.execute(
            """
            SELECT address, name, dex_id, pool_created_at FROM pools
            WHERE base_mint = ? AND address != ?
            """,
            (base_mint, exclude_address),
        ).fetchall()
        return [
            {"address": r[0], "name": r[1], "dex_id": r[2], "pool_created_at": r[3]}
            for r in rows
        ]

    def watch_evict_oldest(self, kind: str) -> str | None:
        """Remove the longest-tracked entry of a kind; returns its address."""
        row = self._db.execute(
            "SELECT pool_address FROM watchlist WHERE kind = ? ORDER BY added_at ASC LIMIT 1",
            (kind,),
        ).fetchone()
        if not row:
            return None
        self.watch_remove(row[0])
        return row[0]

    def watch_remove(self, pool_address: str) -> None:
        self._db.execute("DELETE FROM watchlist WHERE pool_address = ?", (pool_address,))
        self._db.commit()

    def watch_count(self, kind: str | None = None) -> int:
        if kind is None:
            row = self._db.execute("SELECT COUNT(*) FROM watchlist").fetchone()
        else:
            row = self._db.execute(
                "SELECT COUNT(*) FROM watchlist WHERE kind = ?", (kind,)
            ).fetchone()
        return int(row[0]) if row else 0
