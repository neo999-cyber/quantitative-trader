# Option expiry count — preview, 17 December 2026

Counts only, on the owner's "ok run the preview count today". No price move, return or settlement outcome was looked at;
nothing was registered, run or written to the trial log. The dated count is 26 December, after the quarterly expiry of
25 December (the instrument names say 25DEC26; older notes say the 26th).

Script `scripts/p10_expiry_counts.py`; every row in `expiry_counts_preview_2026-12-17.json`. Recording: 1,570 hourly
Deribit snapshots, 13 October 04:49 → 17 December 18:02 UTC; mirror equal to the box by file count and bytes (3,145 files
with Hyperliquid's), every file passes `gzip -t`. Five single hours are missing (13 Oct, 10, 20 and 27 Nov, 15 Dec).

**Usable expiry dates: 65** (14 October → 17 December), at least 20 of the 24 hourly snapshots before 08:00 UTC each.
Only 13 October, the first day, fails. BTC and ETH have the same 65 dates, which count once.

| Type | Dates | BTC median open interest | within 2% / 5% of the price | ETH median open interest | within 2% / 5% |
|---|---|---|---|---|---|
| daily | 56 | 3,767 | 28% / 62% | 38,702 | 20% / 47% |
| weekly | 7 | 33,375 | 10% / 19% | 130,894 | 7% / 29% |
| monthly | 2 | 133,847 | 7% / 15% | 372,228 | 5% / 18% |
| quarterly | 0 | — | — | — | — |

(With two monthly dates the "median" is the larger of the two. Open interest in contracts of the coin, at the last
snapshot before expiry.) 35 dates fall before 18 November and 30 from then on.

**Concentration:** half of BTC's open interest sits in 5 of the 65 dates and 80% in 26; for ETH 13 and 39. The large
expiries, where hedging should matter most, are 9 dates.

**Is it enough?** The bar is t = 3, so 65 dates reach it only for an effect of about 0.37 standard deviations an event,
and even then about half the time. 0.3 needs 100 dates (21 January 2027), 0.2 needs 225 (26 May 2027). On the nine large
dates alone the effect would have to be a full standard deviation. **Not enough yet for a fair test.** The 26 December
count adds nine dates and the first quarterly expiry, and does not change that.
