#!/usr/bin/env python3
"""`p7_carry_bill_switch_v1`: the BTC carry held only when trailing funding clears twice the T-bill.

The rule, the controls and the bar are in `docs/prereg/p7_carry_bill_switch_v1.md`; nothing here is tunable beyond the
window. One counted run in the trial log per invocation (`--dry-run` counts days only and logs nothing).

    QR_ROOT=~/qr/lake python scripts/p7_carry_switch.py --start 2020-01-31 --end 2025-09-14
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

import numpy as np
import pandas as pd

HYP = "p7_carry_bill_switch_v1"
SYMBOL, MARKET = "BTCUSDT", "carry-um"
LOOKBACK, MARGIN = 30, 0.04
SWITCH_COST = 0.5 * 10.75e-4       # 10.75 bps of notional a switch; capital is twice the notional at 1×
NW_LAGS = 30


def positions(signal: pd.Series, bill: pd.Series, margin: float = MARGIN) -> pd.Series:
    """1 on the days the book is in the carry. `signal` and `bill` are what is known at each day's close; the decision
    made at the close of day t applies from day t + 1, and the book starts out."""
    decided = np.zeros(len(signal), dtype=int)
    state = 0
    for i, (s, b) in enumerate(zip(signal.to_numpy(), bill.to_numpy())):
        if np.isnan(s) or np.isnan(b):
            state = 0
        elif state == 0 and s >= 2 * b + margin:
            state = 1
        elif state == 1 and s < 2 * b:
            state = 0
        decided[i] = state
    return pd.Series(decided, index=signal.index).shift(1).fillna(0).astype(int)


def book(pos: pd.Series, unit_ret: pd.Series, bill: pd.Series) -> pd.Series:
    """Daily return on capital: half the unit's return in the carry, the bill out of it, less a cost on each switch."""
    switches = pos.diff().abs().fillna(pos.iloc[0])
    return pos * unit_ret / 2 + (1 - pos) * bill / 365 - switches * SWITCH_COST


def hac_t(x: np.ndarray, lags: int = NW_LAGS) -> float:
    x = np.asarray(x, dtype=float)
    n, e = len(x), x - x.mean()
    v = e @ e / n
    for k in range(1, lags + 1):
        v += 2 * (1 - k / (lags + 1)) * (e[k:] @ e[:-k]) / n
    return float(x.mean() / np.sqrt(v / n)) if v > 0 else float("nan")


def shifted_p(pos: pd.Series, unit_ret: pd.Series, bill: pd.Series, gap: int = 30) -> tuple[float, int]:
    real = float(book(pos, unit_ret, bill).sum())
    n = len(pos)
    totals = [float(book(pd.Series(np.roll(pos.to_numpy(), k), index=pos.index), unit_ret, bill).sum()) for k in range(gap, n - gap + 1)]
    return (float(np.mean(np.array(totals) >= real)) if totals else float("nan")), len(totals)


def evaluate(funding: pd.Series, close: pd.Series, bill_daily: pd.Series, start: str, end: str) -> dict:
    """`bill_daily` is the bill on the unit's calendar, already forward-filled from publication days."""
    signal = funding.rolling(LOOKBACK).mean() * 365
    known_bill = bill_daily.shift(1)
    unit_ret = close.pct_change() + funding
    win = (funding.index >= pd.Timestamp(start, tz="UTC")) & (funding.index <= pd.Timestamp(end, tz="UTC"))
    pos = positions(signal[win], known_bill[win])
    u, b = unit_ret[win], bill_daily[win]
    rule, bills = book(pos, u, b), b / 365
    always = book(pd.Series(1, index=pos.index), u, b)
    excess = (rule - bills).to_numpy()
    p, n_shift = shifted_p(pos, u, b)
    years = []
    for yr, idx in pos.groupby(pos.index.year).groups.items():
        days_in = int(pos[idx].sum())
        r, bl, al = float(rule[idx].sum()), float(bills[idx].sum()), float(always[idx].sum())
        years.append({"year": int(yr), "days": int(len(idx)), "days_in_carry": days_in, "switches": int(pos[idx].diff().abs().fillna(0).sum()),
                      "rule_pct": round(100 * r, 2), "bill_pct": round(100 * bl, 2), "always_in_pct": round(100 * al, 2),
                      "verdict": "tie" if days_in == 0 else ("ahead" if r > bl else "behind")})
    full = [y for y in years if 2020 <= y["year"] <= 2025]
    stats = {
        "days": int(len(pos)), "days_in_carry": int(pos.sum()), "switches": int(pos.diff().abs().fillna(pos.iloc[0]).sum()),
        "rule_total_pct": round(100 * float(rule.sum()), 2), "bill_total_pct": round(100 * float(bills.sum()), 2),
        "always_in_total_pct": round(100 * float(always.sum()), 2),
        "excess_over_bill_pts_a_year": round(100 * 365 * float(excess.mean()), 2), "excess_t_nw30": round(hac_t(excess), 2),
        "shifted_calendar_p": round(p, 4), "shifts": n_shift, "years_ahead": sum(y["verdict"] == "ahead" for y in full),
    }
    checks = {
        "t>=3 and >=2 pts a year over the bill": stats["excess_t_nw30"] >= 3 and stats["excess_over_bill_pts_a_year"] >= 2,
        "not behind always-in": stats["rule_total_pct"] >= stats["always_in_total_pct"],
        "shifted-calendar p<=0.05": stats["shifted_calendar_p"] <= 0.05,
        "ahead of the bill in >=4 of 6 years": stats["years_ahead"] >= 4,
    }
    return {"stats": stats, "years": years, "checks": checks, "verdict": "PASS" if all(checks.values()) else "FAIL",
            "latest": {"date": str(signal.index[-1].date()), "funding_30d_annualised_pct": round(100 * float(signal.iloc[-1]), 2),
                       "bill_pct": round(100 * float(known_bill.iloc[-1]), 2), "hurdle_in_pct": round(100 * (2 * float(known_bill.iloc[-1]) + MARGIN), 2)}}


def evaluate_holdout(funding: pd.Series, close: pd.Series, bill_daily: pd.Series, start: str, end: str, first: str = "2020-01-31") -> dict:
    """The holdout as amendment 1 reads it: the in/out sequence runs from `first` and the window is cut from it."""
    signal = funding.rolling(LOOKBACK).mean() * 365
    known_bill = bill_daily.shift(1)
    unit_ret = close.pct_change() + funding
    live = funding.index >= pd.Timestamp(first, tz="UTC")
    pos_all = positions(signal[live], known_bill[live])
    rule_all = book(pos_all, unit_ret[live], bill_daily[live])
    win = (pos_all.index >= pd.Timestamp(start, tz="UTC")) & (pos_all.index <= pd.Timestamp(end, tz="UTC"))
    pos, rule = pos_all[win], rule_all[win]
    bills = bill_daily.reindex(pos.index) / 365
    always = unit_ret.reindex(pos.index) / 2
    stats = {"days": int(len(pos)), "days_in_carry": int(pos.sum()), "in_carry_on_first_day": bool(pos.iloc[0]),
             "switches": int(pos_all.diff().abs().fillna(0)[win].sum()),
             "rule_total_pct": round(100 * float(rule.sum()), 2), "bill_total_pct": round(100 * float(bills.sum()), 2),
             "always_in_total_pct": round(100 * float(always.sum()), 2)}
    stats["rule_minus_bill_pts"] = round(stats["rule_total_pct"] - stats["bill_total_pct"], 2)
    return {"stats": stats, "verdict": "CONSISTENT" if stats["rule_minus_bill_pts"] >= -0.25 else "CONTRADICTS"}


def render(out: dict, start: str, end: str, seq: int | None) -> str:
    s = out["stats"]
    lines = [f"# `{HYP}` — in-sample {start} → {end}: **{out['verdict']}**" + (f" (trial-log run seq {seq})" if seq is not None else ""), "",
             "Return on capital at 1×, percent, summed over the period. Rule: in the BTC carry when 30-day funding ≥ 2 × bill + 4 points, out below 2 × bill.", "",
             "| year | days | days in carry | switches | rule | bill | always in | rule vs bill |", "|---|---|---|---|---|---|---|---|"]
    for y in out["years"]:
        lines.append(f"| {y['year']} | {y['days']} | {y['days_in_carry']} | {y['switches']} | {y['rule_pct']} | {y['bill_pct']} | {y['always_in_pct']} | {y['verdict']} |")
    lines += ["", f"Whole sample: rule {s['rule_total_pct']}%, bill {s['bill_total_pct']}%, always in {s['always_in_total_pct']}%; "
              f"{s['days_in_carry']} of {s['days']} days in the carry, {s['switches']} switches.",
              f"Rule minus bill: {s['excess_over_bill_pts_a_year']} points a year, Newey–West t {s['excess_t_nw30']}; "
              f"shifted-calendar p {s['shifted_calendar_p']} over {s['shifts']} rotations; ahead of the bill in {s['years_ahead']} of 6 years.", "", "| check | result |", "|---|---|"]
    lines += [f"| {k} | {'pass' if v else 'FAIL'} |" for k, v in out["checks"].items()]
    return "\n".join(lines) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--lake", type=Path, default=Path(os.environ.get("QR_ROOT", Path.home() / "qr" / "lake")))
    ap.add_argument("--start", default="2020-01-31")
    ap.add_argument("--end", default="2025-09-14")
    ap.add_argument("--date", default=str(pd.Timestamp.now("UTC").date()))
    ap.add_argument("--out", type=Path, default=Path("reports") / "p7")
    ap.add_argument("--holdout", action="store_true", help="read the window as the holdout (amendment 1): state carried over, one reading")
    ap.add_argument("--dry-run", action="store_true", dest="dry_run", help="count the days only; no return read, nothing logged")
    a = ap.parse_args(argv)
    from qr.config import paths
    from qr.data.lake import Lake
    from qr.validate.trial_log import TrialLog

    p = paths(a.lake)
    lake = Lake(p)
    df = lake.read_klines(SYMBOL, "1d", market=MARKET)
    if "open_time" in df.columns:
        df = df.set_index("open_time")
    df = df.sort_index()
    rf = pd.read_parquet(p.root / "reference" / "risk_free_dtb3.parquet")
    rf = rf.assign(date=pd.to_datetime(rf["date"], utc=True)).set_index("date")["rate"].sort_index()
    bill_daily = rf.reindex(rf.index.union(df.index)).ffill().reindex(df.index)
    inside = df.index[(df.index >= pd.Timestamp(a.start, tz="UTC")) & (df.index <= pd.Timestamp(a.end, tz="UTC"))]
    print(f"{len(inside)} daily bars inside {a.start} → {a.end}; unit bars {df.index.min().date()} → {df.index.max().date()}")
    if a.dry_run:
        return 0
    rec = TrialLog(p.ensure().trial_log).run(HYP, "carry_bill_switch", {"lookback": LOOKBACK, "margin": MARGIN, "window": [a.start, a.end], "holdout": bool(a.holdout), "engine": "scripts/p7_carry_switch.py"},
                                             f"{MARKET} {SYMBOL}", variants=1, manifest_hash=lake.manifest_hash())
    if a.holdout:
        out = evaluate_holdout(df["perp_funding_rate"], df["close"], bill_daily, a.start, a.end)
        s = out["stats"]
        md = (f"# `{HYP}` — holdout {a.start} → {a.end}: **{out['verdict']}** (trial-log run seq {rec.seq})\n\n"
              f"Return on capital at 1×, percent, over the window: rule {s['rule_total_pct']}, bill {s['bill_total_pct']}, always in {s['always_in_total_pct']}; "
              f"rule minus bill {s['rule_minus_bill_pts']} points (consistent if at least −0.25).\n"
              f"{s['days_in_carry']} of {s['days']} days in the carry, {s['switches']} switches; in the carry on the first day: {s['in_carry_on_first_day']}.\n")
        a.out.mkdir(parents=True, exist_ok=True)
        (a.out / f"p7_carry_switch_holdout_{a.date}.md").write_text(md)
        (a.out / f"p7_carry_switch_holdout_{a.date}.json").write_text(json.dumps({"seq": rec.seq, **out}, indent=1, default=str))
        print(md)
        return 0
    out = evaluate(df["perp_funding_rate"], df["close"], bill_daily, a.start, a.end)
    a.out.mkdir(parents=True, exist_ok=True)
    md = render(out, a.start, a.end, rec.seq)
    (a.out / f"p7_carry_switch_{a.date}.md").write_text(md)
    (a.out / f"p7_carry_switch_{a.date}.json").write_text(json.dumps({"seq": rec.seq, **out}, indent=1, default=str))
    print(md)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
