"""`scripts/p7_carry_switch.py` on hand-made series: the switch, its one-day lag, its costs and the placebo."""
import importlib.util
from pathlib import Path

import numpy as np
import pandas as pd

spec = importlib.util.spec_from_file_location("p7", Path(__file__).resolve().parents[2] / "scripts" / "p7_carry_switch.py")
p7 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p7)


def idx(n):
    return pd.date_range("2021-01-01", periods=n, freq="D", tz="UTC")


def test_enters_above_twice_the_bill_plus_margin_and_leaves_below_twice_the_bill_one_day_late():
    i = idx(8)
    bill = pd.Series(0.03, index=i)
    signal = pd.Series([0.09, 0.10, 0.11, 0.07, 0.065, 0.059, 0.20, np.nan], index=i)   # in at 0.10, held at 0.07/0.065, out at 0.059
    assert p7.positions(signal, bill).tolist() == [0, 0, 1, 1, 1, 1, 0, 1]


def test_an_unknown_bill_or_signal_keeps_the_book_out():
    i = idx(3)
    assert p7.positions(pd.Series([0.5, np.nan, 0.5], index=i), pd.Series([np.nan, 0.0, 0.0], index=i)).tolist() == [0, 0, 0]


def test_the_book_pays_half_the_unit_in_the_carry_the_bill_out_and_a_cost_on_each_switch():
    i = idx(4)
    pos = pd.Series([0, 1, 1, 0], index=i)
    r = p7.book(pos, pd.Series(0.002, index=i), pd.Series(0.0365, index=i))
    c = p7.SWITCH_COST
    assert np.allclose(r.to_numpy(), [0.0001, 0.001 - c, 0.001, 0.0001 - c])


def test_a_book_already_in_on_the_first_day_pays_its_entry():
    i = idx(2)
    r = p7.book(pd.Series([1, 1], index=i), pd.Series(0.0, index=i), pd.Series(0.0, index=i))
    assert np.allclose(r.to_numpy(), [-p7.SWITCH_COST, 0.0])


def test_evaluate_passes_a_planted_regime_and_fails_flat_funding():
    n = 2000
    i = idx(n)
    bill = pd.Series(0.02, index=i)
    close = pd.Series(1.0, index=i)
    f = np.full(n, 0.01 / 365)
    for a in range(100, n, 400):
        f[a:a + 150] = 0.30 / 365                    # funding far over the hurdle in five separated stretches
    out = p7.evaluate(pd.Series(f, index=i), close, bill, "2021-02-01", "2026-06-01")
    assert out["stats"]["switches"] >= 8 and out["stats"]["rule_total_pct"] > out["stats"]["bill_total_pct"]
    assert out["checks"]["not behind always-in"] and out["checks"]["shifted-calendar p<=0.05"]
    flat = p7.evaluate(pd.Series(0.03 / 365, index=i), close, bill, "2021-02-01", "2026-06-01")
    assert flat["stats"]["days_in_carry"] == 0 and flat["verdict"] == "FAIL"


def test_the_signal_uses_nothing_after_the_decision_day():
    n = 400
    i = idx(n)
    rng = np.random.default_rng(3)
    f = pd.Series(rng.normal(0.15 / 365, 0.3 / 365, n), index=i)
    bill = pd.Series(0.02, index=i)
    full = p7.positions(f.rolling(p7.LOOKBACK).mean() * 365, bill.shift(1))
    cut = p7.positions(f.iloc[:300].rolling(p7.LOOKBACK).mean() * 365, bill.shift(1).iloc[:300])
    assert full.iloc[:300].tolist() == cut.tolist()
