# Pre-registration: `p7_carry_bill_switch_v1` — the bitcoin carry held only when its funding clears twice the T-bill

*Written 11 December 2026, before any run of this rule, on the owner's word ("ok do 1 and see if any concrete").
One candidate, **one variant**, no sweep. It would open Programme 7 with a counter of one.*

## What is asked

The always-held carry is a real yield and both timers tried on it added nothing (`p2_funding_carry_v2`: a
funding-threshold entry on a 40-coin book, gate 6; `p4_cot_crowding_v1`: CME positioning, behind the holding in every
year). Neither asked the owner's actual question: with the sleeve sitting in the T-bill, is there a mechanical rule
that moves it into the BTC carry when the carry pays more **on the capital parked** and back when it does not, and
does that beat staying in the bill?

## The arithmetic that fixes the rule

At 1× (the programme's reading in `docs/34`: 1× or nothing) the holding parks two dollars for each dollar of notional
— the coin, and the perp's margin in USDT earning nothing. Its return on capital is therefore half the unit's return,
and it beats a bill at rate *b* only when funding exceeds **2 b** plus its costs. The hurdle comes from the capital
structure, not from a search.

## Rule (fixed)

Unit: the lake's `carry-um` BTCUSDT daily bars. The unit's daily return per dollar of notional is
`close.pct_change() + perp_funding_rate` (the basis move plus the day's settlements). `s_t` is the mean of
`perp_funding_rate` over the 30 days ending at day *t*, times 365. `b_t` is FRED's DTB3 as last published on or before
day *t* − 1.

- Out of the carry: go in at the close of day *t* if `s_t ≥ 2 b_t + 0.04`.
- In the carry: come out at the close of day *t* if `s_t < 2 b_t`.
- A decision at the close of day *t* takes effect from day *t* + 1. The book starts out.

Return on capital: in the carry, half the unit's return; out, `b/365` a day. Each switch costs 10.75 bps of notional
(half the measured 21.5 bps round trip: spot 7.5 a side, perp 3.23 a side), that is 5.375 bps of capital.

Lookback 30 days and margin 4 points are fixed here and nothing else is tried. The 4 points is roughly what a
quarter's stay must earn over the hurdle to pay for its round trip several times over; it was not fitted.

## Sample

In-sample **2020-01-31 → 2025-09-14** (the first decision needs 30 days of funding). The carry family's holdout,
2025-09-15 → 2026-08-31, stays shut and is opened once, on the owner's word, only after an in-sample pass.

## Controls, computed in the same run

1. **The bill**: `b/365` every day. The benchmark.
2. **Always in**: half the unit's return every day, one entry cost.
3. **Shifted calendar** (the placebo): the rule's own in/out sequence rotated circularly by every whole number of
   days from 30 to N − 30, with the same switch costs. It keeps the number and length of the stays and moves them to
   the wrong dates. The p-value is the share of rotations whose total return is at least the rule's.

## What passes

All four, in-sample:

- the rule's daily return minus the bill's has a Newey–West t (30 lags) of **at least 3** and a mean of at least
  **2 points a year**;
- the rule is **not behind always-in** over the sample (total return);
- the shifted-calendar p-value is **at most 0.05**;
- the rule is ahead of the bill in **at least four of the six calendar years** 2020–2025, counting a year spent wholly
  in the bill as a tie, not a win.

Anything else is a fail and closes the rule. The report prints, by calendar year, the rule, the bill, always-in, the
days in the carry and the switches.

## Disclosed before the run

The by-year funding table to August 2026, **including the holdout months**, has been read (`docs/34`, note seq 983):
funding was far above the bill in 2020–21, 7 points above in 2024, 1–3 above in 2023 and 2025, below it in 2026. So
the direction of the result against the bill is largely known: a pass would rest on 2020–21, when the bill paid
nothing. That is why the year count and the shifted calendar are in the bar. No return of this rule has been computed.

## Prediction

**Fail**, on the year count or the shifted calendar: ahead of the bill in 2020, 2021 and perhaps 2024, tied or behind
elsewhere. If it passes it is a holding rule, not an edge: the sleeve rule (`docs/35` §6) applies, the exchange is the
counterparty for the whole amount, and nothing is opened without the owner. The rule's reading on the latest data is
reported either way (expected: out).

## Invocation

    QR_ROOT=~/qr/lake python scripts/p7_carry_switch.py --start 2020-01-31 --end 2025-09-14

`scripts/p7_carry_switch.py` was built and tested on hand-made fixtures only (`tests/qr_platform/test_p7_carry_switch.py`).
