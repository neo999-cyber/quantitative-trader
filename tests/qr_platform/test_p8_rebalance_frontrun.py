"""`scripts/p8_rebalance_frontrun.py` on hand-made series: the two signals, the month flags, the book and no look-ahead."""
import importlib.util
from pathlib import Path

import numpy as np
import pandas as pd

spec = importlib.util.spec_from_file_location("p8", Path(__file__).resolve().parents[2] / "scripts" / "p8_rebalance_frontrun.py")
p8 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p8)


def test_drift_matches_the_papers_arithmetic():
    assert abs(p8.drift(0.6, 0.10, 0.0) - 0.6 - 0.6 * 0.4 * 0.10 / 1.06) < 1e-12        # about 2.3 points on a 10% day


def test_a_zero_band_is_the_one_day_drift_and_a_wide_band_accumulates_until_breached():
    rs, rb = np.array([0.05, 0.05, 0.05]), np.zeros(3)
    one_day = p8.drift(0.6, 0.05, 0.0) - 0.6
    assert np.allclose(p8.threshold_signal(rs, rb, bands=(0.0,)), one_day)
    wide = p8.threshold_signal(rs, rb, bands=(0.02,))                     # 1.2, 2.3 points: breached after day two
    w1 = p8.drift(0.6, 0.05, 0.0); w2 = p8.drift(w1, 0.05, 0.0); w3 = p8.drift(w2, 0.05, 0.0)
    assert np.allclose(wide, [w1 - 0.6, w2 - 0.6, w3 - 0.6])               # day three still shows the breached weight's drift
    after = p8.threshold_signal(np.array([0.05, 0.05, 0.05, 0.0]), np.zeros(4), bands=(0.02,))
    assert abs(after[3]) < 1e-12                                           # and the weight was reset behind it


def test_month_flags_mark_the_last_five_and_the_first_business_day():
    i = pd.bdate_range("2024-01-01", "2024-02-29", tz="UTC")
    last, first = p8.month_flags(i)
    assert [d.day for d in i[last] if d.month == 1] == [25, 26, 29, 30, 31]
    assert [str(d.date()) for d in i[first]] == ["2024-01-01", "2024-02-01"]
    mid, after_mid = p8.month_flags(i, shift=10)
    assert [d.day for d in i[mid] if d.month == 1] == [11, 12, 15, 16, 17] and i[after_mid][0].day == 18


def test_the_calendar_leg_sells_what_rose_into_month_end_and_reverses_on_the_first_day():
    i = pd.bdate_range("2024-01-01", "2024-02-09", tz="UTC")
    rs, rb = pd.Series(0.004, index=i), pd.Series(0.0, index=i)           # stocks rise all month
    f = p8.weights(rs, rb)
    jan_last5 = f.loc["2024-01-25":"2024-01-31", "calendar"]
    assert (jan_last5 == -0.5).all() and f.loc["2024-02-01", "calendar"] == 0.5 and f.loc["2024-01-15", "calendar"] == 0.0
    assert (f["threshold"] < 0).all() and np.allclose(f["w"], f["threshold"] + f["calendar"])


def test_net_applies_yesterdays_weight_and_charges_turnover_and_borrow():
    i = pd.bdate_range("2024-01-01", periods=3, tz="UTC")
    w, xa = pd.Series([1.0, 1.0, -1.0], index=i), pd.Series([0.01, 0.02, 0.03], index=i)
    r = p8.net(w, xa, 2.0)
    b = 0.005 / 252
    assert np.allclose(r.to_numpy(), [0.0, 0.02 - 4e-4 - b, 0.03 - b])
    assert np.allclose(p8.net(w, xa, 0.0).to_numpy(), [0.0, 0.02, 0.03])


def test_weights_use_nothing_after_their_day_inside_a_month():
    i = pd.bdate_range("2023-01-02", "2023-12-29", tz="UTC")
    rng = np.random.default_rng(5)
    rs, rb = pd.Series(rng.normal(0, 0.01, len(i)), index=i), pd.Series(rng.normal(0, 0.004, len(i)), index=i)
    full = p8.weights(rs, rb)
    cut_at = i.get_loc(pd.Timestamp("2023-06-30", tz="UTC")) + 1          # a whole month, so the calendar is the same
    part = p8.weights(rs.iloc[:cut_at], rb.iloc[:cut_at])
    assert np.allclose(full.iloc[:cut_at].to_numpy(), part.to_numpy())


def test_a_planted_rebalancing_effect_passes_and_noise_fails():
    i = pd.bdate_range("2002-08-01", "2026-08-31", tz="UTC")
    rng = np.random.default_rng(7)
    rb = pd.Series(rng.normal(0.0001, 0.004, len(i)), index=i)
    noise = pd.Series(rng.normal(0.0003, 0.011, len(i)), index=i)
    assert p8.evaluate(noise, rb)["verdict"] == "FAIL"
    rs = noise.copy()
    for _ in range(3):                                                    # tomorrow's stock return leans against today's weight
        w = p8.weights(rs, rb)["w"].shift(1).fillna(0.0)
        rs = noise + 0.004 * w
    assert p8.evaluate(rs, rb)["verdict"] == "PASS"
