#!/usr/bin/env python3
"""`p8_rebalance_frontrun_v1`: trading ahead of 60/40 rebalancing in SPY and IEF (Harvey, Mazzoleni, Melone).

The rule, the costs, the two samples and the bar are in `docs/prereg/p8_rebalance_frontrun_v1.md`. One counted run in
the trial log per invocation; `--dry-run` counts days only.

    QR_ROOT=~/qr/lake python scripts/p8_rebalance_frontrun.py
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

import numpy as np
import pandas as pd

HYP = "p8_rebalance_frontrun_v1"
TARGET = 0.60
BANDS = tuple(round(0.001 * k, 3) for k in range(26))
THRESHOLD_SCALE = 0.015
COST_BPS, COST_BPS_SMALL, BORROW = 2.0, 5.0, 0.005
PERIODS, LAGS = 252, 10
REPL = ("2002-09-03", "2023-03-17")
AFTER = ("2023-03-20", "2026-08-31")


def drift(w: float, rs: float, rb: float) -> float:
    a = w * (1 + rs)
    return a / (a + (1 - w) * (1 + rb))


def threshold_signal(rs: np.ndarray, rb: np.ndarray, bands=BANDS) -> np.ndarray:
    out = np.zeros(len(rs))
    for d in bands:
        w = TARGET
        for t in range(len(rs)):
            wd = drift(w, rs[t], rb[t])
            out[t] += wd - TARGET
            w = TARGET if abs(w - TARGET) >= d else wd
    return out / len(bands)


def month_flags(index: pd.DatetimeIndex, last_n: int = 5, shift: int = 0) -> tuple[np.ndarray, np.ndarray]:
    """(in the last `last_n` business days of its month, first business day of its month); `shift` moves both earlier."""
    ym = index.year * 12 + index.month
    s = pd.Series(np.arange(len(index)), index=index)
    from_end = s.groupby(ym).transform(lambda g: g.max() - g).to_numpy()
    from_start = s.groupby(ym).transform(lambda g: g - g.min()).to_numpy()
    last = (from_end >= shift) & (from_end < shift + last_n)
    first = from_start == 0
    if shift:
        first = np.roll(last & ~np.roll(last, -1), 1)      # the day after the shifted window ends
        first[0] = False
    return last, first


def calendar_signal(rs: np.ndarray, rb: np.ndarray, first_of_month: np.ndarray) -> np.ndarray:
    out, w = np.zeros(len(rs)), TARGET
    for t in range(len(rs)):
        wd = drift(w, rs[t], rb[t])
        out[t] = wd - TARGET
        w = TARGET if first_of_month[t] else wd
    return out


def modified_calendar(cal: np.ndarray, last: np.ndarray, first: np.ndarray) -> np.ndarray:
    m = np.where(last, np.sign(-cal), 0.0)
    back = np.concatenate([np.zeros(4), cal[:-4]])
    return np.where(first, np.sign(back), m)


def weights(rs: pd.Series, rb: pd.Series, shift: int = 0) -> pd.DataFrame:
    """The legs' weights known at each close. `shift` > 0 builds the mid-month placebo's calendar leg."""
    last, first = month_flags(rs.index, shift=shift)
    _, first_true = month_flags(rs.index)
    thr = threshold_signal(rs.to_numpy(), rb.to_numpy())
    cal = calendar_signal(rs.to_numpy(), rb.to_numpy(), first_true)
    f = pd.DataFrame({"threshold": -thr / THRESHOLD_SCALE / 2, "calendar": modified_calendar(cal, last, first) / 2}, index=rs.index)
    f["w"] = f["threshold"] + f["calendar"]
    return f


def net(w: pd.Series, xa: pd.Series, cost_bps: float, lag: int = 1) -> pd.Series:
    """The return on day t of the weight known `lag` days earlier, less trading costs and the short leg's borrow."""
    held = w.shift(lag).fillna(0.0)
    turnover = held.diff().abs().fillna(held.abs())
    return held * xa - turnover * 2 * cost_bps / 1e4 - (held.abs() * BORROW / PERIODS if cost_bps else 0.0)


def hac_t(x: np.ndarray, lags: int = LAGS) -> float:
    x = np.asarray(x, dtype=float)
    n, e = len(x), x - x.mean()
    v = e @ e / n
    for k in range(1, lags + 1):
        v += 2 * (1 - k / (lags + 1)) * (e[k:] @ e[:-k]) / n
    return float(x.mean() / np.sqrt(v / n)) if v > 0 else float("nan")


def summary(r: pd.Series) -> dict:
    sd = r.std(ddof=1)
    return {"days": int(len(r)), "ann_pct": round(float(r.mean() * PERIODS * 100), 2), "vol_pct": round(float(sd * np.sqrt(PERIODS) * 100), 2),
            "sharpe": round(float(r.mean() / sd * np.sqrt(PERIODS)), 3) if sd > 0 else float("nan"), "t": round(hac_t(r.to_numpy()), 2)}


def cut(r: pd.Series, window: tuple[str, str]) -> pd.Series:
    return r[(r.index >= pd.Timestamp(window[0], tz="UTC")) & (r.index <= pd.Timestamp(window[1], tz="UTC"))]


def evaluate(rs: pd.Series, rb: pd.Series, repl=REPL, after=AFTER) -> dict:
    xa = rs - rb
    f, placebo = weights(rs, rb), weights(rs, rb, shift=10)
    lines = {
        "net_2bps": net(f["w"], xa, COST_BPS), "net_5bps": net(f["w"], xa, COST_BPS_SMALL), "gross": net(f["w"], xa, 0.0),
        "threshold_leg_net": net(f["threshold"], xa, COST_BPS), "calendar_leg_net": net(f["calendar"], xa, COST_BPS),
        "late_net": net(f["w"], xa, COST_BPS, lag=2), "midmonth_placebo_calendar_leg_net": net(placebo["calendar"], xa, COST_BPS),
    }
    out = {name: {k: summary(cut(r, w)) for k, w in (("replication", repl), ("after", after))} for name, r in lines.items()}
    main_r = cut(lines["net_2bps"], repl)
    crisis = main_r[((main_r.index >= pd.Timestamp("2008-09-01", tz="UTC")) & (main_r.index <= pd.Timestamp("2009-03-31", tz="UTC")))
                    | ((main_r.index >= pd.Timestamp("2020-03-01", tz="UTC")) & (main_r.index <= pd.Timestamp("2020-03-31", tz="UTC")))]
    both = pd.concat([main_r, cut(lines["net_2bps"], after)])
    held = f["w"].shift(1).fillna(0.0)
    extra = {"crisis_share_of_replication_profit": round(float(crisis.sum() / main_r.sum()), 3) if main_r.sum() else float("nan"),
             "by_year_net_pct": {int(y): round(float(100 * v), 2) for y, v in both.groupby(both.index.year).sum().items()},
             "turnover_a_year": round(float(cut(held.diff().abs(), (repl[0], after[1])).mean() * PERIODS), 1),
             "mean_abs_weight": round(float(cut(held.abs(), (repl[0], after[1])).mean()), 2)}
    a, b = out["net_2bps"]["replication"], out["net_2bps"]["after"]
    checks = {"replication net Sharpe >= 0.5 and t >= 3": a["sharpe"] >= 0.5 and a["t"] >= 3,
              "after the sample net Sharpe >= 0.5, mean positive": b["sharpe"] >= 0.5 and b["ann_pct"] > 0}
    return {"lines": out, "extra": extra, "checks": checks, "verdict": "PASS" if all(checks.values()) else "FAIL"}


def render(res: dict, seq: int | None) -> str:
    md = [f"# `{HYP}` — **{res['verdict']}**" + (f" (trial-log run seq {seq})" if seq is not None else ""), "",
          f"Replication {REPL[0]} → {REPL[1]}; after the sample {AFTER[0]} → {AFTER[1]}. Percent a year; t is Newey–West, {LAGS} lags.", "",
          "| line | replication: a year | vol | Sharpe | t | after: a year | vol | Sharpe | t |", "|---|---|---|---|---|---|---|---|---|"]
    for name, o in res["lines"].items():
        a, b = o["replication"], o["after"]
        md.append(f"| {name} | {a['ann_pct']} | {a['vol_pct']} | {a['sharpe']} | {a['t']} | {b['ann_pct']} | {b['vol_pct']} | {b['sharpe']} | {b['t']} |")
    e = res["extra"]
    md += ["", f"Turnover {e['turnover_a_year']}× a year in the weight, mean absolute weight {e['mean_abs_weight']}; "
           f"September 2008 – March 2009 and March 2020 made {100 * e['crisis_share_of_replication_profit']:.0f}% of the replication's net profit.", "",
           "Net at 2 bps, by year (percent): " + ", ".join(f"{y} {v}" for y, v in e["by_year_net_pct"].items()), "", "| check | result |", "|---|---|"]
    md += [f"| {k} | {'pass' if v else 'FAIL'} |" for k, v in res["checks"].items()]
    return "\n".join(md) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--lake", type=Path, default=Path(os.environ.get("QR_ROOT", Path.home() / "qr" / "lake")))
    ap.add_argument("--date", default=str(pd.Timestamp.now("UTC").date()))
    ap.add_argument("--out", type=Path, default=Path("reports") / "p8")
    ap.add_argument("--dry-run", action="store_true", dest="dry_run")
    a = ap.parse_args(argv)
    from qr.config import paths
    from qr.data.lake import Lake
    from qr.validate.trial_log import TrialLog

    p = paths(a.lake)
    lake = Lake(p)
    px = {}
    for sym in ("SPY", "IEF"):
        d = lake.read_klines(sym, "1d", source="tiingo", market="trend-etf")
        if "open_time" in d.columns:
            d = d.set_index("open_time")
        px[sym] = d.sort_index()["close"]
    f = pd.concat(px, axis=1).dropna()
    f = f[f.index <= pd.Timestamp("2026-08-31", tz="UTC")]
    print(f"{len(f)} common daily bars {f.index.min().date()} → {f.index.max().date()}; "
          f"{len(cut(f['SPY'], REPL))} in the replication window, {len(cut(f['SPY'], AFTER))} after the sample")
    if a.dry_run:
        return 0
    rec = TrialLog(p.ensure().trial_log).run(HYP, "rebalance_frontrun", {"bands": [BANDS[0], BANDS[-1], len(BANDS)], "scale": THRESHOLD_SCALE, "cost_bps": COST_BPS,
                                                                         "windows": [list(REPL), list(AFTER)], "engine": "scripts/p8_rebalance_frontrun.py"},
                                             "trend-etf SPY-IEF", variants=1, manifest_hash=lake.manifest_hash())
    r = f.pct_change().dropna()
    res = evaluate(r["SPY"], r["IEF"])
    a.out.mkdir(parents=True, exist_ok=True)
    md = render(res, rec.seq)
    (a.out / f"p8_rebalance_frontrun_{a.date}.md").write_text(md)
    (a.out / f"p8_rebalance_frontrun_{a.date}.json").write_text(json.dumps({"seq": rec.seq, **res}, indent=1, default=str))
    print(md)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
