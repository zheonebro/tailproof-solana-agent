"""SQLite storage for snapshots, watchlist, and decisions.

Raw CoinGecko JSON is stored before scoring so every decision can be
replayed and audited. Snapshots older than 48 hours are pruned to keep the
VM footprint small.
"""
from __future__ import annotations

import json
import sqlite3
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
        self._db = sqlite3.connect(path, check_same_thread=False)
        self._db.executescript(SCHEMA)
        # Migration for databases created before the watchlist kind column.
        cols = {r[1] for r in self._db.execute("PRAGMA table_info(watchlist)")}
        if "kind" not in cols:
            self._db.execute("ALTER TABLE watchlist ADD COLUMN kind TEXT NOT NULL DEFAULT 'watch'")
        self._db.commit()

    def close(self) -> None:
        self._db.close()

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

    def watch_all(self) -> list[dict]:
        rows = self._db.execute(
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

    def recent_decisions(self, limit: int = 50) -> list[dict]:
        rows = self._db.execute(
            """
            SELECT decided_at, pool_address, score, decision, flags_json, memo_signature
            FROM decisions ORDER BY id DESC LIMIT ?
            """,
            (limit,),
        ).fetchall()
        return [
            {
                "decided_at": r[0], "pool_address": r[1], "score": r[2],
                "decision": r[3], "flags": json.loads(r[4]), "memo_signature": r[5],
            }
            for r in rows
        ]

    def prune_snapshots(self, keep_hours: int = 48) -> int:
        cutoff = (datetime.now(timezone.utc) - timedelta(hours=keep_hours)).isoformat()
        cur = self._db.execute("DELETE FROM snapshots WHERE fetched_at < ?", (cutoff,))
        self._db.execute("DELETE FROM reserve_samples WHERE sampled_at < ?", (cutoff,))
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
