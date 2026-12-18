"""The odd-lot tender census (`scripts/oddlot_tender_census.py`): classification and grouping, no network."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("olt", Path(__file__).resolve().parents[2] / "scripts" / "oddlot_tender_census.py")
olt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(olt)


def _f(cik, day, name, sic="2834"):
    return olt.classify({"adsh": f"{cik}-{day}", "date": day, "cik": cik, "name": name, "sic": sic})


def test_listed_means_a_ticker_and_not_a_fund():
    assert _f("1", "2025-01-02", "WEX Inc.  (WEX)  (CIK 0001309108)")["listed"]
    assert _f("1", "2025-01-02", "Presidio Property Trust, Inc.  (SQFT, SQFTP, SQFTW)  (CIK 0001080657)")["ticker"] == "SQFT"
    assert not _f("2", "2025-01-02", "Hancock Park Corporate Income, Inc.  (CIK 0001661306)")["listed"]
    assert not _f("3", "2025-01-02", "Some Fund  (XYZ)  (CIK 0000000003)", sic="6726")["listed"]


def test_a_second_filing_inside_the_gap_is_the_same_offer():
    fs = [_f("1", "2025-01-02", "A  (AA)  (CIK 1)"), _f("1", "2025-02-10", "A  (AA)  (CIK 1)"), _f("1", "2025-09-01", "A  (AA)  (CIK 1)"), _f("2", "2025-01-05", "B  (BB)  (CIK 2)")]
    o = olt.offers(fs)
    assert len(o) == 3 and [x["cik"] for x in o] == ["1", "2", "1"] and o[0]["last"] == "2025-02-10"
