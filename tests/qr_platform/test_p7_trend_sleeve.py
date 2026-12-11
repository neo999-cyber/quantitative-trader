"""`scripts/p7_trend_sleeve.py` on synthetic series: the alpha regression, the books and the drawdown."""
import importlib.util
from pathlib import Path

import numpy as np
import pandas as pd

spec = importlib.util.spec_from_file_location("p7s", Path(__file__).resolve().parents[2] / "scripts" / "p7_trend_sleeve.py")
p7s = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p7s)


def series(n=2000, seed=1):
    i = pd.date_range("2015-01-01", periods=n, freq="B", tz="UTC")
    rng = np.random.default_rng(seed)
    return i, pd.Series(rng.normal(0.0004, 0.01, n), index=i), pd.Series(0.03 / 252, index=i), rng


def test_the_regression_recovers_a_planted_alpha_and_beta():
    i, m, b, rng = series()
    s = b + 0.5 * (m - b) + 0.0004 + pd.Series(rng.normal(0, 0.002, len(i)), index=i)
    st = p7s.statistics(s, m, b)["stats"]
    assert abs(st["beta"] - 0.5) < 0.02 and abs(st["alpha_pct_yr"] - 10.08) < 1.5 and st["alpha_t"] > 5


def test_a_sleeve_that_is_only_half_the_index_has_no_alpha_and_fails():
    i, m, b, _ = series()
    res = p7s.statistics(b + 0.5 * (m - b), m, b)
    assert abs(res["stats"]["alpha_pct_yr"]) < 1e-6 and res["verdict"] == "FAIL"


def test_an_uncorrelated_paying_sleeve_passes_all_three():
    i, m, b, rng = series()
    s = b + pd.Series(rng.normal(0.0006, 0.004, len(i)), index=i)
    res = p7s.statistics(s, m, b)
    assert res["verdict"] == "PASS", res


def test_max_drawdown_by_hand():
    r = pd.Series([0.10, -0.50, 0.20])
    assert abs(p7s.max_drawdown(r) + 0.5) < 1e-12
