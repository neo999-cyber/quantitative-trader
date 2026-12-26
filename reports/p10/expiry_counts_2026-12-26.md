# Option expiries in the Deribit recording — count, 26 December 2026

**No price outcome was looked at and nothing was registered.** Counts only (`scripts/p10_expiry_counts.py`, the 17 December script, unchanged; an independent scratch recount agreed on every count). The underlying price was used only inside one snapshot, to say which strikes sit near it.

## Recording
- Mirrored `/root/surface/data/` to `~/qr/lake/mirror/surface_live/`: 3,553 files, 110,213,057 bytes, equal to the box; every file passes `gzip -t`. Deribit: 1,774 hourly files, 13 Oct → 26 Dec (07 UTC), 75 day folders.
- Gaps: five single missing hours (13 Oct start 19 files; 10 Nov, 20 Nov 20:00, 27 Nov, 15 Dec each one hour missing). Nothing longer than two hours between snapshots.
- Layout checked: `{venue, recorded_at, body:{BTC,ETH}}`, rows with `instrument_name`, `open_interest`, `underlying_price`.

## Expiries (08:00 UTC, usable = at least 20 of the 24 hourly snapshots before it)
| type | BTC usable | ETH usable |
|---|---|---|
| daily | 62 | 62 |
| weekly (other Fridays) | 8 | 8 |
| monthly (last Friday) | 2 (30 Oct, 27 Nov) | 2 |
| quarterly | 1 (25 Dec) | 1 |

- **Distinct usable dates: 73** (14 Oct → 25 Dec, none missing). 13 Oct is not usable (4 snapshots). BTC and ETH on one date are one sample.
- **The quarterly expiry is 25 December 2026** (instrument names say 25DEC26), a Friday, not the 26th.
- Before 18 November: 35 usable dates; from 18 November: 38 (by date only).

## Open interest (last snapshot before expiry, USD notional, BTC+ETH)
- Share within 2% / 5% of the underlying: daily BTC median 28% / 62%, ETH 20% / 47%; the big expiries are less concentrated near the price (quarterly 25 Dec: BTC 4% / 8%, ETH 5% / 10%).
- Concentration: 5 dates carry half of all open interest (30 Oct, 25 Dec, 27 Nov, 6 Nov, 13 Nov), 26 carry 80%; only 13 dates hold 1% or more each. So the large-expiry sample is closer to 13 than 73.

## Is it enough?
- t = 3 needs d ≈ 3/√n standard deviations per event: with 73 dates, **d ≈ 0.35**; 36 dates would find 0.5, 100 find 0.3, 225 find 0.2. Today's count can only see a large effect (~0.35 sd per expiry).
- Dates arrive at one a day (dailies). **100 usable dates on 21 January 2027**; 225 around 28 May 2027.
- Dailies carry little hedging weight, so the useful sample is smaller than the count; the large-expiry subset (13 dates) cannot detect anything under about 0.8 sd.

**Result: not enough yet.** Recommendation: wait; reconsider after 21 January, and do not draft now.
