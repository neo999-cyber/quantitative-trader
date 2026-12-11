"""`scripts/p9_deribit_vrp.py` on hand-made series: the cycle's arithmetic, its timing and the verdict."""
import importlib.util
from pathlib import Path

import numpy as np
import pandas as pd

spec = importlib.util.spec_from_file_location("p9", Path(__file__).resolve().parents[2] / "scripts" / "p9_deribit_vrp.py")
p9 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p9)


def bars_with_daily_move(n, move, start="2021-03-24"):
    i = pd.date_range(start, periods=n, freq="D", tz="UTC")
    steps = np.where(np.arange(n) % 2 == 0, move, -move)
    close = 100 * np.exp(np.cumsum(steps))
    return pd.DataFrame({"close": close, "high": close * np.exp(abs(move) / 2), "low": close * np.exp(-abs(move) / 2)}, index=i)


def test_a_cycle_is_struck_at_the_start_days_dvol_and_settled_on_the_next_thirty_days():
    b = bars_with_daily_move(100, 0.02)                                   # realised vol = 0.02 × √365 = 38.2 points
    dvol = pd.Series(50.0, index=b.index)
    c = p9.cycles(dvol, p9.daily_variance(b))
    rv = 0.02 * np.sqrt(365)
    assert len(c) == 3 and list(c.index) == [b.index[0], b.index[30], b.index[60]]
    assert np.allclose(c["realised"], 100 * rv) and np.allclose(c["gross"], 100 * (0.25 - rv * rv) / 1.0) and np.allclose(c["net"], c["gross"] - 2)


def test_the_strike_ignores_everything_after_the_start_day_and_the_settlement_everything_before_it():
    b = bars_with_daily_move(70, 0.02)
    dvol = pd.Series(50.0, index=b.index)
    base = p9.cycles(dvol, p9.daily_variance(b)).iloc[0]
    later = dvol.copy(); later.iloc[1:30] = 500.0                          # DVOL after the strike day does not matter
    assert np.allclose(p9.cycles(later, p9.daily_variance(b)).iloc[0], base)
    b2 = b.copy(); b2.iloc[31:, :] *= 3.0                                   # a jump on day 31 lands in the next cycle
    assert np.isclose(p9.cycles(dvol, p9.daily_variance(b2))["realised"].iloc[0], base["realised"])


def test_a_phase_moves_the_start_and_a_short_tail_is_dropped():
    b = bars_with_daily_move(65, 0.01)
    dvol = pd.Series(40.0, index=b.index)
    assert list(p9.cycles(dvol, p9.daily_variance(b), phase=5).index) == [b.index[5]]


def test_a_variance_seller_loses_more_than_the_gap_in_points_when_volatility_doubles():
    b = bars_with_daily_move(40, 0.06)                                    # realised 114.6 against 50 implied
    c = p9.cycles(pd.Series(50.0, index=b.index), p9.daily_variance(b))
    assert c["gross"].iloc[0] < -(c["realised"].iloc[0] - 50)


def test_evaluate_passes_a_steady_premium_and_fails_none():
    n = 2000
    rng = np.random.default_rng(11)
    i = pd.date_range("2021-03-24", periods=n, freq="D", tz="UTC")
    r = rng.normal(0, 0.5 / np.sqrt(365), n)
    close = 100 * np.exp(np.cumsum(r))
    b = pd.DataFrame({"close": close, "high": close * 1.01, "low": close * 0.99}, index=i)
    rich = p9.evaluate(pd.Series(62.0, index=i), b, end=str(i[-1].date()))
    fair = p9.evaluate(pd.Series(50.0, index=i), b, end=str(i[-1].date()))
    assert rich["verdict"] == "PASS" and fair["verdict"] == "FAIL" and fair["whole"]["mean_pts"] < 0
