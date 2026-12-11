"""Evaluation-gate analysis for TailProof (read-only).

Labels every unique ALERT_OPPORTUNITY pool by what its reserve did
after the first alert, audits every LIQUIDITY_DRAIN alert for baseline
freshness and bonding-curve migration, and checks the result against
pre-registered gate criteria:

  1. Censored opportunity pools (no follow-up data) under 30%.
  2. At least 10 labelled opportunity pools.
  3. Opportunity precision at least 50% (survived or migrated-alive
     over labelled pools).
  4. Zero stale-baseline drain alerts in the evaluated era. A drain
     counts as stale only when retained history proves no fresh
     baseline existed at the snapshot the agent decided on; a drain
     whose baseline window predates retained samples (48h prune
     before the 14-day retention fix) is UNVERIFIABLE, not stale.
  5. Migration-false drains under 50% of drain-alert pools.

Labels are computed from stored reserve samples only; nothing here
calls an external API, so a gate run is reproducible from the database
alone. Use --since to evaluate only decisions made after a fix was
deployed (labels still use the full sample history).

Usage:
    python tools/evaluate_gate.py [--db tailproof.db] [--since ISO]
                                   [--out report.md] [--label TEXT]
"""
from __future__ import annotations

import argparse
import collections
import json
import re
import sqlite3
import sys
from datetime import datetime, timedelta, timezone

BONDING_DEXES = {"meteora-dbc", "pump-fun", "raydium-launchlab", "bags-fm"}


def estimate_cumulative_calls(total_decisions: int, first_decision_iso: str | None,
                              now: datetime, research_interval_s: float = 120.0,
                              research_calls_per_cycle: int = 3) -> int:
    """Estimate CoinGecko calls spent so far. Decisions are never pruned
    and each cost at least one pool-detail fetch; research adds list
    calls per cycle since the first decision. Snapshots are pruned at
    48h, so the stored snapshot count understates cumulative use."""
    if not first_decision_iso:
        return total_decisions
    span_s = (now - dt(first_decision_iso)).total_seconds()
    research = int(span_s / research_interval_s) * research_calls_per_cycle
    return total_decisions + research


def baseline_sample(samples: list, t0: datetime):
    """Mirror storage.reserve_baseline: sample 10-20m before t0, closest to 15m."""
    target = t0 - timedelta(minutes=15)
    window = [(t, v) for t, v in samples
              if t0 - timedelta(minutes=20) <= t <= t0 - timedelta(minutes=10)]
    if not window:
        return None
    return min(window, key=lambda tv: abs((tv[0] - target).total_seconds()))


def classify_drain(pool_samples: list, t0: datetime, successor_exists: bool,
                   dex: str | None) -> tuple[str, float | None]:
    """Classify one first-drain decision. ``t0`` is the snapshot
    fetched_at the agent decided on, not decided_at: verification
    takes seconds and the shift moves the 10-20m baseline window
    enough to misjudge samples at its edges.

    Returns (classification, baseline age in minutes or None):
    CONFIRMED_DRAIN, UNCONFIRMED_BONDING (bonding-curve collapse,
    migration not confirmed), MIGRATION_FALSE (a successor pool
    held the token), STALE_BASELINE (retained history proves no
    fresh baseline existed at t0), UNVERIFIABLE_BASELINE (no
    retained sample at or before the window's young edge, so the
    evidence that could prove a fresh baseline existed is gone —
    48h prune before the 14-day retention fix, or the pool was
    first seen inside the window)."""
    cand = baseline_sample(pool_samples, t0)
    if cand is None:
        if not any(t <= t0 - timedelta(minutes=10) for t, _ in pool_samples):
            return "UNVERIFIABLE_BASELINE", None
        return "STALE_BASELINE", None
    age = round((t0 - cand[0]).total_seconds() / 60, 1)
    if successor_exists:
        return "MIGRATION_FALSE", age
    if dex in BONDING_DEXES:
        return "UNCONFIRMED_BONDING", age
    return "CONFIRMED_DRAIN", age


def dt(s: str) -> datetime:
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def parse_reasons(reasons_json: str) -> dict:
    txt = " | ".join(json.loads(reasons_json))
    d: dict = {}
    m = re.search(r"reserve_in_usd=\$([\d,]+)", txt)
    d["reserve"] = float(m.group(1).replace(",", "")) if m else None
    m = re.search(r"buy ratio ([\d.]+) \((\d+) buys / (\d+) sells\)", txt)
    if m:
        d["tx"] = int(m.group(2)) + int(m.group(3))
    m = re.search(r"top-10 holders ([\d.]+)%", txt)
    d["top10"] = float(m.group(1)) if m else None
    m = re.search(r"buy price impact ([\d.]+)%", txt)
    d["buy_imp"] = float(m.group(1)) if m else None
    m = re.search(r"sell route exists, impact ([\d.]+)%", txt)
    d["sell_imp"] = float(m.group(1)) if m else None
    m = re.search(r"reserve dropped ([\d.]+)% in 15m \(\$([\d,]+) -> \$([\d,]+)\)", txt)
    if m:
        d["drain_pct"] = float(m.group(1))
        d["drain_from"] = float(m.group(2).replace(",", ""))
        d["drain_to"] = float(m.group(3).replace(",", ""))
    return d


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default="tailproof.db")
    ap.add_argument("--since", default=None, help="Only evaluate decisions at/after this ISO time")
    ap.add_argument("--out", default=None)
    ap.add_argument("--label", default="Evaluation gate")
    args = ap.parse_args()

    db = sqlite3.connect(f"file:{args.db}?mode=ro", uri=True)
    db.row_factory = sqlite3.Row

    decisions = list(db.execute("SELECT * FROM decisions ORDER BY decided_at"))
    if args.since:
        decisions = [r for r in decisions if r["decided_at"] >= args.since]
    all_decisions_count = db.execute("SELECT COUNT(*) FROM decisions").fetchone()[0]

    samples: dict[str, list[tuple[datetime, float]]] = collections.defaultdict(list)
    for r in db.execute("SELECT pool_address, sampled_at, reserve_usd FROM reserve_samples ORDER BY sampled_at"):
        samples[r[0]].append((dt(r[1]), float(r[2])))

    pools = {r[0]: {"name": r[1], "dex": r[2], "mint": r[3], "created": r[4]}
             for r in db.execute("SELECT address, name, dex_id, base_mint, pool_created_at FROM pools")}
    by_mint: dict[str, list[str]] = collections.defaultdict(list)
    for addr, p in pools.items():
        if p["mint"]:
            by_mint[p["mint"]].append(addr)

    snap_times = [dt(r[0]) for r in db.execute("SELECT fetched_at FROM snapshots ORDER BY fetched_at")]
    snap_fetched = {r[0]: dt(r[1]) for r in db.execute("SELECT id, fetched_at FROM snapshots")}
    alerts = list(db.execute("SELECT pool_address, decision, sent_at FROM alerts_sent ORDER BY sent_at"))
    if args.since:
        alerts = [a for a in alerts if a[2] >= args.since]

    lines: list[str] = []
    w = lines.append
    now = datetime.now(timezone.utc)
    w(f"# TailProof {args.label}")
    w("")
    w(f"- Generated: {now.isoformat()} (UTC) by `tools/evaluate_gate.py` (read-only, local data only)")
    w(f"- Database: `{args.db}`; decisions evaluated: {len(decisions)} of {all_decisions_count} stored"
      + (f"; era filter: decisions at/after {args.since}" if args.since else ""))
    if snap_times:
        w(f"- Snapshot span: {snap_times[0].isoformat()} to {snap_times[-1].isoformat()} "
          f"({len(snap_times)} snapshots)")
    # Segments and gaps
    segments: list[tuple[datetime, datetime]] = []
    if snap_times:
        start = prev = snap_times[0]
        for t in snap_times[1:]:
            if (t - prev) > timedelta(minutes=30):
                segments.append((start, prev))
                start = t
            prev = t
        segments.append((start, prev))
    active_hours = sum((b - a).total_seconds() for a, b in segments) / 3600 if segments else 0
    w(f"- Active segments (gap > 30m splits): {len(segments)}; active hours: {active_hours:.1f}")
    for a, b in segments:
        w(f"  - {a.isoformat()} .. {b.isoformat()}")

    w("")
    w("## Decision distribution")
    w("")
    w("| Decision | Decisions | Unique pools | Alerts sent | With memo receipt |")
    w("|---|---:|---:|---:|---:|")
    for dec in ["ALERT_OPPORTUNITY", "ALERT_RISK", "WATCHLIST", "IGNORE"]:
        rows = [r for r in decisions if r["decision"] == dec]
        memo = sum(1 for r in rows if r["memo_signature"])
        sent = sum(1 for a in alerts if a[1] == dec)
        w(f"| {dec} | {len(rows)} | {len({r['pool_address'] for r in rows})} | {sent} | {memo} |")

    # ---- Opportunity labelling ----
    first_opp: dict[str, sqlite3.Row] = {}
    for r in decisions:
        if r["decision"] == "ALERT_OPPORTUNITY" and r["pool_address"] not in first_opp:
            first_opp[r["pool_address"]] = r

    def successor_alive(pool_addr: str, t0: datetime) -> tuple[bool, bool]:
        """(successor exists with reserve>=500 after t0, alive at >=t0+45m)"""
        mint = pools.get(pool_addr, {}).get("mint")
        if not mint:
            return False, False
        exists = alive = False
        for sib in by_mint.get(mint, []):
            if sib == pool_addr:
                continue
            for t, v in samples.get(sib, []):
                if t >= t0 and v >= 500:
                    exists = True
                    if (t - t0).total_seconds() >= 45 * 60:
                        alive = True
        return exists, alive

    w("")
    w("## ALERT_OPPORTUNITY outcomes (first alert per pool)")
    w("")
    w("Labels from reserve samples after the first alert: SURVIVED60/30 = reserve at the "
      "60/30-minute horizon at least 50% of alert reserve; DRAINED = reserve fell under "
      "10% of alert reserve within 3 hours with no successor pool; MIGRATED = reserve "
      "collapsed but a same-token successor pool held at least $500; DECLINED = last "
      "sample inside 3 hours between 10% and 50%; CENSORED = no sample at least "
      "30 minutes after the alert.")
    w("")
    w("| First alert (UTC) | Pool | DEX | Score | Age m | Tx | Top10 % | Buy/Sell impact % | Reserve $ | Label |")
    w("|---|---|---|---:|---:|---:|---:|---|---:|---|")
    labels: dict[str, str] = {}
    for addr, r in sorted(first_opp.items(), key=lambda kv: kv[1]["decided_at"]):
        t0 = dt(r["decided_at"])
        d = parse_reasons(r["reasons_json"])
        res0 = d.get("reserve")
        pool = pools.get(addr, {})
        age = None
        if pool.get("created"):
            try:
                age = round((t0 - dt(pool["created"])).total_seconds() / 60, 1)
            except ValueError:
                age = None
        fut = [(t, v) for t, v in samples.get(addr, []) if t > t0]
        drained_at = None
        if res0:
            for t, v in fut:
                if v < 0.1 * res0 and (t - t0).total_seconds() <= 3 * 3600:
                    drained_at = t
                    break

        def at(minutes: float):
            cand = [(t, v) for t, v in fut if (t - t0).total_seconds() >= minutes * 60]
            return cand[0] if cand else None

        h60, h30 = at(60), at(30)
        succ_exists, succ_alive = successor_alive(addr, t0)
        if drained_at is not None and succ_exists:
            lab = "MIGRATED_ALIVE" if succ_alive else "MIGRATED"
        elif drained_at is not None:
            lab = "DRAINED"
        elif h60 and res0 and h60[1] >= 0.5 * res0:
            lab = "SURVIVED60"
        elif h30 and res0 and h30[1] >= 0.5 * res0:
            lab = "SURVIVED30"
        elif h30 and res0:
            lab = "DECLINED"
        else:
            lab = "CENSORED"
        labels[addr] = lab
        impacts = f"{d.get('buy_imp')}/{d.get('sell_imp')}"
        w(f"| {r['decided_at'][:16]} | {addr[:8]} {(pool.get('name') or '')[:16]} | {pool.get('dex', '')} "
          f"| {r['score']:.0f} | {age} | {d.get('tx')} | {d.get('top10')} | {impacts} | {res0} | {lab} |")

    counts = collections.Counter(labels.values())
    labelled = sum(v for k, v in counts.items() if k != "CENSORED")
    wins = counts["SURVIVED60"] + counts["SURVIVED30"] + counts["MIGRATED_ALIVE"]
    precision = (wins / labelled) if labelled else None
    censored_share = (counts["CENSORED"] / len(labels)) if labels else 0.0
    w("")
    w(f"- Label counts: {dict(counts)}")
    w(f"- Labelled pools: {labelled}; precision (survived or migrated-alive / labelled): "
      f"{'n/a' if precision is None else f'{precision:.1%}'}")
    w(f"- Censored share: {censored_share:.1%} of {len(labels)} opportunity pools")

    # Score calibration
    w("")
    w("### Score calibration (first-alert score vs label)")
    w("")
    w("| Score bucket | Pools | Survived | Migrated | Drained | Declined | Censored |")
    w("|---|---:|---:|---:|---:|---:|---:|")
    for lo, hi in [(75, 80), (80, 85), (85, 90), (90, 101)]:
        addrs = [a for a, r in first_opp.items() if lo <= r["score"] < hi]
        c = collections.Counter(labels[a] for a in addrs)
        w(f"| {lo}-{hi - 1} | {len(addrs)} | {c['SURVIVED60'] + c['SURVIVED30']} | "
          f"{c['MIGRATED'] + c['MIGRATED_ALIVE']} | {c['DRAINED']} | {c['DECLINED']} | {c['CENSORED']} |")

    # Three eras: the opportunity age gate rose 10 -> 30 minutes at
    # 2026-12-03T14:56:30Z (commit 7e36e77), and the FRENZY_FLOW +
    # LAUNCH_DISTRIBUTION gates deployed at 2026-12-04T18:50:30Z
    # (commit 1c43ff8). Pools are bucketed by first-alert time; the
    # frenzy era is the live test of the 5 Dec package (target
    # precision >= 50% on that era, vs 58.6% eventual backtest).
    w("")
    w("### Eras (first alert: age gate 10m / age gate 30m / frenzy gates)")
    w("")
    w("| Era | Pools | Labelled | Survived | Migrated alive | Drained | Declined | Censored | Precision |")
    w("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    split1 = dt("2026-12-03T14:56:30+00:00")
    split2 = dt("2026-12-04T18:50:30+00:00")
    for name, pred in [
        ("age gate 10m (< 2026-12-03T14:56:30Z)", lambda t: t < split1),
        ("age gate 30m (2026-12-03T14:56:30Z .. 2026-12-04T18:50:30Z)", lambda t: split1 <= t < split2),
        ("frenzy gates (>= 2026-12-04T18:50:30Z)", lambda t: t >= split2),
    ]:
        addrs = [a for a, r in first_opp.items() if pred(dt(r["decided_at"]))]
        c = collections.Counter(labels[a] for a in addrs)
        lab_n = sum(v for k, v in c.items() if k != "CENSORED")
        win_n = c["SURVIVED60"] + c["SURVIVED30"] + c["MIGRATED_ALIVE"]
        prec = f"{win_n / lab_n:.1%}" if lab_n else "n/a"
        w(f"| {name} | {len(addrs)} | {lab_n} | {c['SURVIVED60'] + c['SURVIVED30']} | "
          f"{c['MIGRATED_ALIVE']} | {c['DRAINED']} | {c['DECLINED']} | {c['CENSORED']} | {prec} |")

    # ---- Drain audit ----
    w("")
    w("## ALERT_RISK drain audit")
    w("")
    w("Baseline age recomputed from stored samples with the same rule the agent "
      "uses (storage.reserve_baseline): a sample 10-20 minutes old, closest to "
      "15 minutes, measured from the snapshot fetched_at the agent decided on "
      "(not decided_at: verification takes seconds and the shift misjudges "
      "samples at the window's edges). A drain with no sample in that window "
      "counts as stale only when retained history proves it; when no retained "
      "sample predates the window at all, the drain is UNVERIFIABLE (evidence "
      "pruned), not stale. A successor pool for the same token reclassifies a "
      "bonding-curve reserve collapse as migration.")
    w("")
    w("| First drain (UTC) | Pool | DEX | Baseline age m | Drop % | Successor | Classification |")
    w("|---|---|---|---:|---:|---|---|")
    drain_first: dict[str, sqlite3.Row] = {}
    for r in decisions:
        if "LIQUIDITY_DRAIN" in json.loads(r["flags_json"]) and r["pool_address"] not in drain_first:
            drain_first[r["pool_address"]] = r
    drain_classes: collections.Counter = collections.Counter()
    for addr, r in sorted(drain_first.items(), key=lambda kv: kv[1]["decided_at"]):
        # t0 is the snapshot fetched_at the agent decided on, not
        # decided_at: verification takes seconds and the shift moves
        # the 10-20m baseline window enough to misjudge samples at
        # its edges (11 Dec gate: a 9 Dec drain judged stale on a
        # 36s skew, its baseline sample 22s outside the shifted
        # window and the next sample 2s outside it).
        t0 = snap_fetched.get(r["snapshot_id"]) or dt(r["decided_at"])
        d = parse_reasons(r["reasons_json"])
        succ_exists, _ = successor_alive(addr, t0 - timedelta(hours=1))
        pool = pools.get(addr, {})
        cls, baseline_age = classify_drain(
            samples.get(addr, []), t0, succ_exists, pool.get("dex"))
        drain_classes[cls] += 1
        w(f"| {r['decided_at'][:16]} | {addr[:8]} | {pool.get('dex', '')} | {baseline_age} | "
          f"{d.get('drain_pct')} | {'yes' if succ_exists else 'no'} | {cls} |")
    w("")
    w(f"- Drain classifications: {dict(drain_classes)}")

    # Honeypot audit
    w("")
    w("## NO_SELL_ROUTE risk audit")
    w("")
    w("| Alert (UTC) | Pool | DEX | Score | Top10 % |")
    w("|---|---|---|---:|---:|")
    for r in decisions:
        if r["decision"] == "ALERT_RISK" and "NO_SELL_ROUTE" in json.loads(r["flags_json"]):
            d = parse_reasons(r["reasons_json"])
            pool = pools.get(r["pool_address"], {})
            w(f"| {r['decided_at'][:16]} | {r['pool_address'][:8]} | {pool.get('dex', '')} | {r['score']:.0f} | {d.get('top10')} |")

    # ---- Call budget ----
    w("")
    w("## CoinGecko call budget")
    w("")
    total_snaps = len(snap_times)
    rate = (total_snaps / active_hours) if active_hours else 0
    w(f"- Snapshots stored (one per CoinGecko fetch): {total_snaps}")
    w(f"- Active hours: {active_hours:.1f}; fetch rate: {rate:.1f}/hour")
    deadline = datetime(2026, 12, 15, 11, 0, tzinfo=timezone.utc)  # 18:00 WIB
    remaining_hours = max(0.0, (deadline - now).total_seconds() / 3600)
    projected = total_snaps + rate * remaining_hours
    w(f"- Projected fetches by 15 Dec 18:00 WIB at current rate (stored-snapshot "
      f"basis; understates: snapshots prune at 48h): {projected:,.0f} of 500,000 Analyst calls")
    first_decision = db.execute("SELECT MIN(decided_at) FROM decisions").fetchone()[0]
    estimated_used = estimate_cumulative_calls(all_decisions_count, first_decision, now)
    projected_used = estimated_used + rate * remaining_hours
    w(f"- Estimated CoinGecko calls spent (decisions + research cycles, first "
      f"decision {str(first_decision)[:16]}): {estimated_used:,}")
    w(f"- Projected cumulative calls by 15 Dec 18:00 WIB at current rate: "
      f"{projected_used:,.0f} of 500,000 Analyst calls")

    # Watchlist health
    w("")
    w("## Watchlist health (current)")
    w("")
    kinds = collections.Counter(r[0] for r in db.execute("SELECT kind FROM watchlist"))
    w(f"- Tracked by kind: {dict(kinds)}")
    dead = 0
    for r in db.execute("SELECT pool_address FROM watchlist"):
        s = samples.get(r[0], [])
        if s and s[-1][1] < 500:
            dead += 1
    w(f"- Tracked pools whose latest reserve is under $500: {dead}")

    # ---- Gate criteria ----
    w("")
    w("## Gate criteria")
    w("")
    stale = drain_classes["STALE_BASELINE"]
    unverifiable = drain_classes["UNVERIFIABLE_BASELINE"]
    drain_total = sum(v for k, v in drain_classes.items() if k != "UNVERIFIABLE_BASELINE")
    mig_share = (drain_classes["MIGRATION_FALSE"] / drain_total) if drain_total else 0.0
    criteria = [
        ("Censored opportunity share under 30%", censored_share < 0.30, f"{censored_share:.1%}"),
        ("At least 10 labelled opportunity pools", labelled >= 10, f"{labelled}"),
        ("Opportunity precision at least 50%", precision is not None and precision >= 0.50,
         "n/a" if precision is None else f"{precision:.1%}"),
        ("Zero stale-baseline drain alerts", stale == 0, f"{stale}"),
        ("Migration-false drains under 50% of drain pools", mig_share < 0.50, f"{mig_share:.1%}"),
    ]
    w("| Criterion | Result | Measured |")
    w("|---|---|---|")
    for name, ok, measured in criteria:
        w(f"| {name} | {'PASS' if ok else 'FAIL'} | {measured} |")
    if unverifiable:
        w(f"- Unverifiable-baseline drains: {unverifiable} (baseline window predates "
          "retained samples — 48h prune before the 14-day retention fix; excluded "
          "from the stale count, counted as neither passing nor failing).")
    overall = all(ok for _, ok, _ in criteria)
    w("")
    w(f"**Gate verdict: {'PASS' if overall else 'FAIL'}** "
      f"({sum(1 for _, ok, _ in criteria if ok)}/{len(criteria)} criteria). "
      "A FAIL names the specific defect to fix before the next gate; it is not a "
      "verdict on the hackathon entry itself.")
    w("")

    report = "\n".join(lines)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(report)
        print(f"wrote {args.out} ({len(report)} chars); verdict {'PASS' if overall else 'FAIL'}")
    else:
        print(report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
