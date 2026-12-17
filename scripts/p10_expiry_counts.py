"""Counts only: how many Deribit option expiries the hourly surface recording covers well enough to study.

No price move, return or settlement outcome is computed. The underlying price is used inside one snapshot, the last one before
an expiry, to say which strikes are near the price at that moment. Writes nothing to the trial log.

    python scripts/p10_expiry_counts.py --data ~/qr/lake/mirror/surface_live/deribit [--json out.json]
"""
from __future__ import annotations

import argparse
import gzip
import json
import re
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

NAME = re.compile(r"^(BTC|ETH)-(\d{1,2}[A-Z]{3}\d{2})-(\d+(?:d\d+)?)-([CP])$")
MIN_SNAPSHOTS = 20                                                # of the 24 hourly snapshots before 08:00 UTC
BANDS = (0.02, 0.05)


def expiry_of(code: str) -> datetime:
    return datetime.strptime(code.title(), "%d%b%y").replace(hour=8, tzinfo=timezone.utc)


def kind(d: date) -> str:
    if d.weekday() != 4:
        return "daily"
    if (d + timedelta(days=7)).month == d.month:
        return "weekly"
    return "quarterly" if d.month in (3, 6, 9, 12) else "monthly"


def count(data: Path) -> dict:
    """One row per asset x expiry that settled inside the recording, each snapshot filed under the hour it was recorded."""
    hours: dict[tuple, set] = defaultdict(set)                     # (asset, expiry) -> hours with at least one row
    last: dict[tuple, tuple] = {}                                  # (asset, expiry) -> (recorded_at, rows)
    snaps, unreadable = [], []
    for f in sorted(data.glob("*/*.json.gz")):
        try:
            d = json.loads(gzip.open(f, "rt").read())
            at = datetime.fromtimestamp(float(d["recorded_at"]), timezone.utc)
            body = d["body"]
        except (OSError, EOFError, ValueError, KeyError, TypeError):
            unreadable.append(str(f))
            continue
        snaps.append(at)
        for asset in ("BTC", "ETH"):
            by: dict[datetime, list] = defaultdict(list)
            for r in body.get(asset) or []:
                m = NAME.match(r.get("instrument_name", ""))
                if m:
                    by[expiry_of(m[2])].append((float(m[3].replace("d", ".")), float(r.get("open_interest") or 0), r.get("underlying_price")))
            for e, rows in by.items():
                if at < e:
                    hours[asset, e].add(at.replace(minute=0, second=0, microsecond=0))
                    if (asset, e) not in last or at > last[asset, e][0]:
                        last[asset, e] = (at, rows)
    if not snaps:
        return {"snapshots": 0, "rows": [], "unreadable": unreadable, "gaps": []}
    rows = []
    for (asset, e), seen in sorted(hours.items()):
        if e > max(snaps):
            continue
        at, book = last[asset, e]
        oi = sum(x[1] for x in book)
        n24, n72 = (sum(h >= e - timedelta(hours=w) for h in seen) for w in (24, 72))
        row = {"asset": asset, "expiry": e.date().isoformat(), "kind": kind(e.date()), "n24": n24, "n72": n72, "usable": n24 >= MIN_SNAPSHOTS,
               "last_h_before": round((e - at).total_seconds() / 3600, 1), "oi": round(oi, 1)}
        for b in BANDS:
            near = sum(o for k, o, u in book if u and abs(k / float(u) - 1) <= b)
            row[f"near_{int(b * 100)}pct"] = round(near / oi, 3) if oi else None
        rows.append(row)
    gaps = [(a.isoformat()[:16], b.isoformat()[:16], round((b - a).total_seconds() / 3600, 1)) for a, b in zip(snaps, snaps[1:]) if (b - a) > timedelta(minutes=90)]
    return {"snapshots": len(snaps), "first": min(snaps).isoformat()[:16], "last": max(snaps).isoformat()[:16], "unreadable": unreadable, "gaps": gaps, "rows": rows}


def dates_for_share(oi: dict[str, float], share: float) -> int:
    """How few dates hold `share` of the open interest."""
    total, run = sum(oi.values()), 0.0
    for i, v in enumerate(sorted(oi.values(), reverse=True), 1):
        run += v
        if run >= share * total:
            return i
    return len(oi)


def summary(c: dict) -> dict:
    ok = [r for r in c["rows"] if r["usable"]]
    out: dict = {"settled": len(c["rows"]), "usable": len(ok), "by": {f"{a} {k}": n for (a, k), n in sorted(Counter((r["asset"], r["kind"]) for r in ok).items())},
                 "dates": len({r["expiry"] for r in ok}), "dates_by_kind": dict(Counter(kind(date.fromisoformat(d)) for d in {r["expiry"] for r in ok})),
                 "not_usable": [(r["asset"], r["expiry"], r["n24"]) for r in c["rows"] if not r["usable"]]}
    for a in ("BTC", "ETH"):
        oi = {r["expiry"]: r["oi"] for r in ok if r["asset"] == a}
        if oi:
            out[a] = {"oi_total": round(sum(oi.values())), "dates_half_oi": dates_for_share(oi, .5), "dates_80_oi": dates_for_share(oi, .8),
                      "top": sorted(oi.items(), key=lambda x: -x[1])[:5]}
            for k in ("daily", "weekly", "monthly", "quarterly"):
                rs = sorted((r["oi"], r["near_2pct"] or 0, r["near_5pct"] or 0) for r in ok if r["asset"] == a and r["kind"] == k)
                if rs:
                    mid = lambda i: sorted(x[i] for x in rs)[len(rs) // 2]   # noqa: E731
                    out[a][k] = {"n": len(rs), "median_oi": mid(0), "median_near_2pct": mid(1), "median_near_5pct": mid(2)}
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", type=Path, required=True)
    ap.add_argument("--json", type=Path)
    a = ap.parse_args(argv)
    c = count(a.data.expanduser())
    s = summary(c)
    print(json.dumps({**{k: c.get(k) for k in ("snapshots", "first", "last", "unreadable", "gaps")}, **s}, indent=1))
    if a.json:
        a.json.parent.mkdir(parents=True, exist_ok=True)
        a.json.write_text(json.dumps({"count": c, "summary": s}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
