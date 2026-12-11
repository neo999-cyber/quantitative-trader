#!/usr/bin/env python3
"""`p9_deribit_vrp_v1`: selling 30-day bitcoin variance at DVOL, settled on realised variance.

The rule, the cost and the bar are in `docs/prereg/p9_deribit_vrp_v1.md`. One counted run in the trial log per
invocation; `--dry-run` counts cycles only.

    QR_ROOT=~/qr/lake python scripts/p9_deribit_vrp.py
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

import numpy as np
import pandas as pd

HYP = "p9_deribit_vrp_v1"
DAYS, COST = 30, 0.02
END = "2026-08-31"
RECENT = "2024-01-01"


def daily_variance(bars: pd.DataFrame, kind: str = "close") -> pd.Series:
    """Each day's contribution to realised variance: the squared log close-to-close return, or Parkinson's range form."""
    if kind == "close":
        return np.log(bars["close"]).diff() ** 2
    return np.log(bars["high"] / bars["low"]) ** 2 / (4 * np.log(2))


def cycles(dvol: pd.Series, var_d: pd.Series, phase: int = 0, days: int = DAYS, cost: float = COST) -> pd.DataFrame:
    """Non-overlapping cycles: struck at the DVOL close of the start day, settled on the next `days` days' variance."""
    idx = dvol.index.intersection(var_d.index)
    dvol, var_d = dvol.reindex(idx), var_d.reindex(idx)
    rows = []
    for i in range(phase, len(idx) - days, days):
        k = float(dvol.iloc[i]) / 100
        window = var_d.iloc[i + 1:i + 1 + days]
        if len(window) < days or window.isna().any() or not np.isfinite(k) or k <= 0:
            continue
        rv2 = float(window.sum()) * 365 / days
        rows.append({"start": idx[i], "implied": 100 * k, "realised": 100 * np.sqrt(rv2),
                     "gross": 100 * (k * k - rv2) / (2 * k), "net": 100 * ((k * k - rv2) / (2 * k) - cost)})
    return pd.DataFrame(rows).set_index("start") if rows else pd.DataFrame(columns=["implied", "realised", "gross", "net"])


def tstat(x: pd.Series) -> float:
    return float(x.mean() / (x.std(ddof=1) / np.sqrt(len(x)))) if len(x) > 1 and x.std(ddof=1) > 0 else float("nan")


def describe(c: pd.DataFrame, col: str = "net") -> dict:
    x = c[col]
    return {"cycles": int(len(x)), "mean_pts": round(float(x.mean()), 2), "t": round(tstat(x), 2), "win_share": round(float((x > 0).mean()), 2),
            "worst_pts": round(float(x.min()), 1)}


def evaluate(dvol: pd.Series, bars: pd.DataFrame, end: str = END, recent: str = RECENT) -> dict:
    bars = bars[bars.index <= pd.Timestamp(end, tz="UTC")]
    vc, vp = daily_variance(bars, "close"), daily_variance(bars, "range")
    c0 = cycles(dvol, vc, 0)
    rec = c0[c0.index >= pd.Timestamp(recent, tz="UTC")]
    phases = [tstat(cycles(dvol, vc, p)["net"]) for p in range(DAYS)]
    worst = c0.nsmallest(3, "net")
    out = {"whole": describe(c0), "recent": describe(rec), "whole_gross": describe(c0, "gross"), "recent_gross": describe(rec, "gross"),
           "mean_implied": round(float(c0["implied"].mean()), 1), "mean_realised": round(float(c0["realised"].mean()), 1),
           "phases_t": {"median": round(float(np.median(phases)), 2), "min": round(float(np.min(phases)), 2), "max": round(float(np.max(phases)), 2)},
           "by_year_net_pts": {int(y): round(float(v), 2) for y, v in c0["net"].groupby(c0.index.year).mean().items()},
           "worst_cycles": [{"start": str(i.date()), "implied": round(r["implied"], 1), "realised": round(r["realised"], 1), "net_pts": round(r["net"], 1)} for i, r in worst.iterrows()],
           "range_based": {"whole": describe(cycles(dvol, vp, 0)), "recent": describe(cycles(dvol, vp, 0).loc[lambda d: d.index >= pd.Timestamp(recent, tz="UTC")])}}
    checks = {"whole history: net mean positive, t >= 3": out["whole"]["mean_pts"] > 0 and out["whole"]["t"] >= 3,
              f"cycles from {recent}: net mean positive, t >= 2": out["recent"]["mean_pts"] > 0 and out["recent"]["t"] >= 2}
    return {**out, "checks": checks, "verdict": "PASS" if all(checks.values()) else "FAIL"}


def render(res: dict, eth: dict, seq: int | None) -> str:
    def row(name, d):
        return f"| {name} | {d['cycles']} | {d['mean_pts']} | {d['t']} | {100 * d['win_share']:.0f}% | {d['worst_pts']} |"
    md = [f"# `{HYP}` — **{res['verdict']}**" + (f" (trial-log run seq {seq})" if seq is not None else ""), "",
          f"Non-overlapping 30-day cycles of a variance swap sold at DVOL, in volatility points per unit of vega; cost {100 * COST:.0f} points a cycle. "
          f"Mean implied {res['mean_implied']}, mean realised {res['mean_realised']}.", "",
          "| series | cycles | mean (points) | t | winning cycles | worst cycle |", "|---|---|---|---|---|---|",
          row("BTC whole history, net (bar)", res["whole"]), row(f"BTC from {RECENT}, net (bar)", res["recent"]),
          row("BTC whole history, gross", res["whole_gross"]), row(f"BTC from {RECENT}, gross", res["recent_gross"]),
          row("BTC whole, net, range-based realised", res["range_based"]["whole"]), row(f"BTC from {RECENT}, net, range-based", res["range_based"]["recent"]),
          row("ETH whole history, net", eth["whole"]), row(f"ETH from {RECENT}, net", eth["recent"]), "",
          f"The other phases' t on the whole history: median {res['phases_t']['median']}, range {res['phases_t']['min']} to {res['phases_t']['max']}.", "",
          "Net by year of the cycle's start (points a cycle): " + ", ".join(f"{y} {v}" for y, v in res["by_year_net_pts"].items()), "",
          "Worst cycles: " + "; ".join(f"{w['start']} implied {w['implied']} realised {w['realised']} → {w['net_pts']}" for w in res["worst_cycles"]), "",
          "| check | result |", "|---|---|"]
    md += [f"| {k} | {'pass' if v else 'FAIL'} |" for k, v in res["checks"].items()]
    return "\n".join(md) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--lake", type=Path, default=Path(os.environ.get("QR_ROOT", Path.home() / "qr" / "lake")))
    ap.add_argument("--date", default=str(pd.Timestamp.now("UTC").date()))
    ap.add_argument("--out", type=Path, default=Path("reports") / "p9")
    ap.add_argument("--dry-run", action="store_true", dest="dry_run")
    a = ap.parse_args(argv)
    from qr.config import paths
    from qr.data.deribit import load_dvol
    from qr.data.lake import Lake
    from qr.validate.trial_log import TrialLog

    p = paths(a.lake)
    lake = Lake(p)
    data = {}
    for ccy in ("BTC", "ETH"):
        bars = lake.read_klines(f"{ccy}USDT", "1d")
        if "open_time" in bars.columns:
            bars = bars.set_index("open_time")
        data[ccy] = (load_dvol(lake, ccy), bars.sort_index())
    dv, bars = data["BTC"]
    n = (len(dv.index.intersection(bars[bars.index <= pd.Timestamp(END, tz="UTC")].index)) - 1) // DAYS
    print(f"DVOL {dv.index.min().date()} → {dv.index.max().date()}; spot bars to {bars.index.max().date()}; about {n} cycles in phase 0")
    if a.dry_run:
        return 0
    rec = TrialLog(p.ensure().trial_log).run(HYP, "variance_swap_at_dvol", {"days": DAYS, "cost_pts": 100 * COST, "end": END, "recent": RECENT, "engine": "scripts/p9_deribit_vrp.py"},
                                             "dvol_BTC × spot BTCUSDT 1d", variants=1, manifest_hash=lake.manifest_hash())
    res, eth = evaluate(*data["BTC"]), evaluate(*data["ETH"])
    a.out.mkdir(parents=True, exist_ok=True)
    md = render(res, eth, rec.seq)
    (a.out / f"p9_deribit_vrp_{a.date}.md").write_text(md)
    (a.out / f"p9_deribit_vrp_{a.date}.json").write_text(json.dumps({"seq": rec.seq, "btc": res, "eth": eth}, indent=1, default=str))
    print(md)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
