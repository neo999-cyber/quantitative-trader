"""The expiry count (`scripts/p10_expiry_counts.py`) on fixtures; no network, no outcome."""
import gzip
import importlib.util
import json
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

spec = importlib.util.spec_from_file_location("p10", Path(__file__).resolve().parents[2] / "scripts" / "p10_expiry_counts.py")
p10 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p10)


def _snap(root, at, names, price=100.0):
    f = root / at.strftime("%Y-%m-%d") / f"{at.hour:02d}.json.gz"
    f.parent.mkdir(parents=True, exist_ok=True)
    rows = [{"instrument_name": n, "open_interest": oi, "underlying_price": price} for n, oi in names]
    f.write_bytes(gzip.compress(json.dumps({"recorded_at": at.timestamp(), "body": {"BTC": rows, "ETH": []}}).encode()))


def test_kinds():
    assert [p10.kind(date(2026, 12, d)) for d in (17, 18, 25)] == ["daily", "weekly", "quarterly"]
    assert p10.kind(date(2026, 11, 27)) == "monthly" and p10.expiry_of("1JAN27") == datetime(2027, 1, 1, 8, tzinfo=timezone.utc)


def test_count_usable_unsettled_and_open_interest_near_the_price(tmp_path):
    start = datetime(2026, 12, 16, 8, 2, tzinfo=timezone.utc)
    for h in range(30):                                            # 08:02 on the 16th to 13:02 on the 17th
        names = [("BTC-17DEC26-101-C", 3.0), ("BTC-17DEC26-104-P", 1.0), ("BTC-17DEC26-150-C", 4.0)] if h < 24 else []
        _snap(tmp_path, start + timedelta(hours=h), names + [("BTC-25DEC26-100-C", 9.0)])
    c = p10.count(tmp_path)
    assert c["snapshots"] == 30 and c["gaps"] == [] and len(c["rows"]) == 1      # the 25th has not settled
    r = c["rows"][0]
    assert r["n24"] == 24 and r["usable"] and r["oi"] == 8.0 and r["near_2pct"] == 0.375 and r["near_5pct"] == 0.5
    assert p10.summary(c)["dates"] == 1


def test_a_gap_makes_an_expiry_unusable_and_a_torn_file_is_listed(tmp_path):
    start = datetime(2026, 12, 16, 8, 2, tzinfo=timezone.utc)
    for h in list(range(10)) + list(range(15, 26)):
        _snap(tmp_path, start + timedelta(hours=h), [("BTC-17DEC26-100-C", 1.0)] if h < 24 else [])
    (tmp_path / "2026-12-17" / "23.json.gz").write_bytes(b"torn")
    c = p10.count(tmp_path)
    assert c["rows"][0]["n24"] == 19 and not c["rows"][0]["usable"] and len(c["gaps"]) == 1 and len(c["unreadable"]) == 1
    assert p10.dates_for_share({"a": 8.0, "b": 1.0, "c": 1.0}, .8) == 1
