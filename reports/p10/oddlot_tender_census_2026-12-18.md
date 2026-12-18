# Odd-lot priority in issuer self-tenders — a census, 18 December 2026

Counts only, on the owner's "ok count the buyback offers". No price was read, no return computed, nothing bought,
nothing registered or written to the trial log. Source: EDGAR's public full-text search, form SC TO-I (the first
filing of an offer, not its amendments) whose documents mention "odd lot(s)". Script `scripts/oddlot_tender_census.py`;
every offer in `oddlot_tender_census_2026-12-18.json`. "Listed" = the filer has a ticker and is not coded as a fund.

| Year | Offers mentioning odd lots | Of which listed companies |
|---|---|---|
| 2015 | 44 | 30 |
| 2016 | 38 | 14 |
| 2017 | 43 | 10 |
| 2018 | 44 | 17 |
| 2019 | 43 | 13 |
| 2020 | 49 | 19 |
| 2021 | 52 | 23 |
| 2022 | 44 | 20 |
| 2023 | 36 | 12 |
| 2024 | 45 | 11 |
| 2025 | 32 | 8 |
| 2026 (to 18 Dec) | 48 | 17 |

The rest are non-traded REITs, business-development companies and interval funds: no market price to buy at.

**Spot-check of 2026's 17 listed offers** (each offer's own sentences read, `oddlot_spotcheck_2026.json`): 14 give
holders of fewer than 100 shares priority over proration (one of them on preferred shares); 3 do not (a closed-end
fund, and two that mention odd lots only in passing). So about **a dozen usable offers a year**, 8 to 25 across the
decade. The 2026 offers' prices ran from about $1 to $90 a share, so 99 shares cost about $100 to $9,000; roughly ten
of the fourteen were under $1,100 for the full 99.

**What the count does not say.** The gain is the price paid by the issuer less the market price after the
announcement, on at most 99 shares, less the broker's costs — not measured here. An offer that is not oversubscribed
buys everyone in full, so the priority then adds nothing; an offer can be withdrawn. Not known: whether a UAE-resident
IBKR account may tender in each offer, and what IBKR charges for a voluntary tender. As an order of magnitude only,
99 shares of a $5 stock at a few per cent is about $10 to $25 an offer before costs.

**Reading.** Real, contractual, about a dozen a year, and small: tens of dollars a year, perhaps low hundreds, at this
account size, with hands-on work each time. Not a test for the gates. Whether it is worth the owner's time is the
owner's call; the first step would be the owner asking IBKR the two open questions, not more code.
