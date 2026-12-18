"""Counts only: issuer self-tender offers (SC TO-I) on EDGAR whose documents mention odd lots, by year.

Reads EDGAR's public full-text search (2001 onwards, no key). No price is read, nothing is bought, nothing is tested.

    python scripts/oddlot_tender_census.py --start 2015 --end 2026 --json reports/p10/oddlot_tender_census.json
"""
from __future__ import annotations

import argparse
import json
import re
import time
import urllib.parse
import urllib.request
from collections import defaultdict
from datetime import date
from pathlib import Path

UA = "research-script/1.0 (generic client)"
URL = "https://efts.sec.gov/LATEST/search-index"
TICKER = re.compile(r"\(([A-Z][A-Z0-9.\-]{0,6}(?:, [A-Z][A-Z0-9.\-]{0,7})*)\)\s+\(CIK")
FUND_SICS = {"6726", ""}                                          # investment offices / no code: mostly funds and non-traded vehicles


def fetch(params: dict) -> dict:
    req = urllib.request.Request(URL + "?" + urllib.parse.urlencode(params), headers={"User-Agent": UA})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.loads(r.read())
        except Exception:  # noqa: BLE001
            time.sleep(2 + 3 * attempt)
    raise RuntimeError(f"EDGAR search failed: {params}")


def filings(query: str, start: str, end: str, pause: float = 0.25) -> dict[str, dict]:
    """Distinct filings (by accession number) matching `query` among SC TO-I filings filed in [start, end]."""
    out: dict[str, dict] = {}
    frm = 0
    while True:
        d = fetch({"q": query, "forms": "SC TO-I", "dateRange": "custom", "startdt": start, "enddt": end, "from": frm})
        hits = d["hits"]["hits"]
        for h in hits:
            s = h["_source"]
            if s.get("form") != "SC TO-I":                         # amendments (SC TO-I/A) are the same offer again
                continue
            out.setdefault(s["adsh"], {"adsh": s["adsh"], "date": s["file_date"], "cik": (s.get("ciks") or [""])[0],
                                       "name": (s.get("display_names") or [""])[0], "sic": (s.get("sics") or [""])[0]})
        frm += len(hits)
        if not hits or frm >= d["hits"]["total"]["value"] or frm >= 10000:
            break
        time.sleep(pause)
    return out


def classify(f: dict) -> dict:
    m = TICKER.search(f["name"])
    f["ticker"] = m[1].split(", ")[0] if m else ""
    f["listed"] = bool(m) and f["sic"] not in FUND_SICS
    return f


def offers(fs: list[dict], gap_days: int = 60) -> list[dict]:
    """One offer per company per burst of filings: a second SC TO-I inside `gap_days` of the last is the same offer."""
    by: dict[str, list[dict]] = defaultdict(list)
    for f in sorted(fs, key=lambda x: x["date"]):
        prev = by[f["cik"]]
        if prev and (date.fromisoformat(f["date"]) - date.fromisoformat(prev[-1]["last"])).days <= gap_days:
            prev[-1]["last"] = f["date"]
        else:
            prev.append({**f, "last": f["date"]})
    return sorted((o for v in by.values() for o in v), key=lambda x: x["date"])


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", type=int, default=2015)
    ap.add_argument("--end", type=int, default=date.today().year)
    ap.add_argument("--json", type=Path)
    a = ap.parse_args(argv)
    rows, allo = [], []
    for y in range(a.start, a.end + 1):
        fs = [classify(f) for f in filings('"odd lot" OR "odd lots"', f"{y}-01-01", f"{y}-12-31").values()]
        os_ = offers(fs)
        listed = [o for o in os_ if o["listed"]]
        rows.append({"year": y, "filings": len(fs), "offers": len(os_), "listed_offers": len(listed)})
        allo += os_
        print(rows[-1], flush=True)
    if a.json:
        a.json.parent.mkdir(parents=True, exist_ok=True)
        a.json.write_text(json.dumps({"by_year": rows, "offers": allo}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
