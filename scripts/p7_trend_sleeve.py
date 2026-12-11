#!/usr/bin/env python3
"""`p7_trend_sleeve_v1`: the registered statistics of the trend sleeve beside the index. Runs nothing.

Reads the sleeve's daily net returns that `qr gates` wrote (`<lake>/reports/<id>_variant_returns.parquet`), SPY's
adjusted close from `trend-etf` and FRED's bill; the memo is `docs/prereg/p7_trend_sleeve_v1.md`.

    QR_ROOT=~/qr/lake python scripts/p7_trend_sleeve.py
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

import numpy as np
import pandas as pd

HYP = "p7_trend_sleeve_v1"
PRIOR = "p6_trend_reset_v1_etf_trend"
PERIODS, LAGS, W = 252, 21, 0.30


def alpha_beta(y: np.ndarray, x: np.ndarray, lags: int = LAGS) -> dict:
    """OLS of y on x with a constant; the intercept's Newey–West t."""
    n = len(y)
    X = np.column_stack([np.ones(n), x])
    xtx_inv = np.linalg.inv(X.T @ X)
    coef = xtx_inv @ X.T @ y
    u = (y - X @ coef)[:, None] * X
    S = u.T @ u
    for k in range(1, lags + 1):
        g = u[k:].T @ u[:-k]
        S += (1 - k / (lags + 1)) * (g + g.T)
    cov = xtx_inv @ S @ xtx_inv
    return {"alpha_pct_yr": float(coef[0] * PERIODS * 100), "alpha_t": float(coef[0] / np.sqrt(cov[0, 0])), "beta": float(coef[1])}


def sharpe(excess: pd.Series) -> float:
    sd = excess.std(ddof=1)
    return float(excess.mean() / sd * np.sqrt(PERIODS)) if sd > 0 else float("nan")


def max_drawdown(r: pd.Series) -> float:
    curve = (1 + r).cumprod()
    return float((curve / curve.cummax() - 1).min())


def statistics(sleeve: pd.Series, spy: pd.Series, bill: pd.Series) -> dict:
    """All three daily series on the same index: the sleeve's net return, SPY's return, the bill's daily rate."""
    f = pd.concat([sleeve, spy, bill], axis=1, keys=["s", "m", "b"]).dropna()
    s, m, b = f["s"], f["m"], f["b"]
    ab = alpha_beta((s - b).to_numpy(), (m - b).to_numpy())
    mix, cashmix = (1 - W) * m + W * s, (1 - W) * m + W * b
    out = {"bars": int(len(f)), **{k: round(v, 3) for k, v in ab.items()},
           "sleeve_sharpe": round(sharpe(s - b), 3), "sleeve_ann_pct": round(float(s.mean() * PERIODS * 100), 2),
           "spy_ann_pct": round(float(m.mean() * PERIODS * 100), 2), "bill_ann_pct": round(float(b.mean() * PERIODS * 100), 2),
           "sleeve_days_flat_share": round(float((s == 0).mean()), 3),
           "sharpe_70_30_sleeve": round(sharpe(mix - b), 3), "sharpe_spy": round(sharpe(m - b), 3), "sharpe_70_30_bill": round(sharpe(cashmix - b), 3),
           "maxdd_70_30_sleeve_pct": round(100 * max_drawdown(mix), 2), "maxdd_spy_pct": round(100 * max_drawdown(m), 2),
           "maxdd_70_30_bill_pct": round(100 * max_drawdown(cashmix), 2), "maxdd_sleeve_pct": round(100 * max_drawdown(s), 2)}
    checks = {"alpha positive with t >= 2": out["alpha_pct_yr"] > 0 and out["alpha_t"] >= 2,
              "70/30 Sharpe above SPY and above 70/30 with the bill": out["sharpe_70_30_sleeve"] > out["sharpe_spy"] and out["sharpe_70_30_sleeve"] > out["sharpe_70_30_bill"],
              "70/30 drawdown no deeper than SPY's": out["maxdd_70_30_sleeve_pct"] >= out["maxdd_spy_pct"]}
    return {"stats": out, "checks": checks, "verdict": "PASS" if all(checks.values()) else "FAIL"}


def table(res: dict) -> list[str]:
    s = res["stats"]
    return [f"- bars {s['bars']}; a year: sleeve {s['sleeve_ann_pct']}%, SPY {s['spy_ann_pct']}%, bill {s['bill_ann_pct']}%; sleeve flat on {100 * s['sleeve_days_flat_share']:.0f}% of days",
            f"- alpha {s['alpha_pct_yr']} points a year, t {s['alpha_t']}; beta {s['beta']}; sleeve Sharpe {s['sleeve_sharpe']}",
            f"- Sharpe: 70/30 with the sleeve {s['sharpe_70_30_sleeve']}, SPY alone {s['sharpe_spy']}, 70/30 with the bill {s['sharpe_70_30_bill']}",
            f"- maximum drawdown: 70/30 with the sleeve {s['maxdd_70_30_sleeve_pct']}%, SPY {s['maxdd_spy_pct']}%, 70/30 with the bill {s['maxdd_70_30_bill_pct']}%, the sleeve alone {s['maxdd_sleeve_pct']}%"]


def load(lake_root: Path, hyp: str) -> tuple[pd.Series, pd.Series, pd.Series]:
    from qr.config import paths
    from qr.data.lake import Lake

    p = paths(lake_root)
    r = pd.read_parquet(p.root / "reports" / f"{hyp}_variant_returns.parquet")
    if r.shape[1] != 1:
        raise SystemExit(f"{hyp}: expected one variant, found {r.shape[1]}")
    sleeve = r.iloc[:, 0]
    px = Lake(p).read_klines("SPY", "1d", source="tiingo", market="trend-etf")
    if "open_time" in px.columns:
        px = px.set_index("open_time")
    spy = px.sort_index()["close"].pct_change().reindex(sleeve.index)
    rf = pd.read_parquet(p.root / "reference" / "risk_free_dtb3.parquet")
    rf = rf.assign(date=pd.to_datetime(rf["date"], utc=True)).set_index("date")["rate"].sort_index()
    bill = (rf.reindex(rf.index.union(sleeve.index)).ffill().shift(1).reindex(sleeve.index) / PERIODS)
    return sleeve, spy, bill


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--lake", type=Path, default=Path(os.environ.get("QR_ROOT", Path.home() / "qr" / "lake")))
    ap.add_argument("--date", default=str(pd.Timestamp.now("UTC").date()))
    ap.add_argument("--out", type=Path, default=Path("reports") / "p7")
    a = ap.parse_args(argv)
    test = statistics(*load(a.lake, HYP))
    prior = statistics(*load(a.lake, PRIOR))
    lines = [f"# `{HYP}` — the sleeve beside the index, 2023-01-01 → 2026-08-31: **{test['verdict']}**", "", *table(test), "", "| check | result |", "|---|---|"]
    lines += [f"| {k} | {'pass' if v else 'FAIL'} |" for k, v in test["checks"].items()]
    lines += ["", "## 2007–2022, the years the sleeve was chosen on (reported, no bar)", "", *table(prior)]
    md = "\n".join(lines) + "\n"
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / f"p7_trend_sleeve_{a.date}.md").write_text(md)
    (a.out / f"p7_trend_sleeve_{a.date}.json").write_text(json.dumps({"test": test, "prior_2007_2022": prior}, indent=1))
    print(md)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
