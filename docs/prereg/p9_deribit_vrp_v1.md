# Pre-registration: `p9_deribit_vrp_v1` — selling 30-day bitcoin variance at DVOL

*Written 11 December 2026, before any run, on the owner's word ("ok test the deribit one too"). One candidate, one
variant. It opens Programme 9 with a counter of one.*

## What is asked

Buyers of option protection are said to overpay: implied variance sits above what is later realised, and the seller
keeps the gap (`docs/research/15` item 4). Is that gap, on bitcoin, large and steady enough after costs to be worth
this account's attention — over the whole DVOL history, and in the years since 2024, where an outside write-up says it
shrank to about cost?

## The proxy, and what it is not

No option prices are used: the lake holds Deribit's DVOL (the exchange's 30-day implied volatility index, daily closes
from 2021-03-24) and Binance spot daily bars. The test sells a 30-day **variance swap struck at DVOL** and settles it
on realised variance. A real seller of straddles or strangles, hedged once a day, earns roughly this before costs and
less after; a strike at the index is the best case. So a **fail here is a fail for the real trade**; a pass would only
justify the finer test on the recorded option surface (`qr-surface`, hourly since 13 October 2026), never a position.
Whether Deribit takes a UAE account is unverified and not needed for the test.

## Rule (fixed)

At the close of day *t* (00:00 UTC of the next day): `K = DVOL_t / 100`. Over the next 30 days,
`RV² = (365/30) × Σ ln(C_i / C_{i−1})²` on BTCUSDT daily closes. The cycle's result per unit of vega, in volatility
points: `(K² − RV²) / (2K) − cost`, with **cost = 2 points** a cycle (the option strip's spreads and the daily hedge;
the figure the outside write-up uses). A new cycle starts when the last ends: non-overlapping 30-day cycles from the
first DVOL day (**phase 0**, the registered series). Cycles start 2021-03-24 → the last start with 30 days of prices on
or before 2026-08-31.

## What passes

Both, on phase 0, net of cost:

1. the whole history: mean positive with a t of **at least 3** (mean over standard error across cycles);
2. cycles starting on or after **2024-01-01**: mean positive with a t of **at least 2**.

Printed beside them, no bar: gross; the 29 other phases (their median and range of t — if phase 0 is an outlier it is
said so); by-year means; the share of winning cycles; the three worst cycles; the same with realised variance from
each day's range (Parkinson), which catches moves a daily close hides; ETH on its own DVOL.

A fail closes it. Position sizing is not part of the test: one bad cycle of a variance seller can cost many times an
average month's gain, which is why the worst cycles are printed.

## Disclosed

- `p3_forecastability_v1` and `p5` compared DVOL with later realised variance as a *forecast* (DVOL was the best
  forecaster); the desk sheet prints DVOL against trailing realised volatility daily, and on 11 December it showed
  realised far above implied after a 36% fall in the price. The 30 November read saw the wedge's DVOL arm; that arm is
  a control of another rule and nothing here comes from it. The mean of implied-minus-realised over the history has
  not been computed.
- An unreviewed write-up read today reports a BTC Sharpe of 2.8 in 2021–23 and 0.27 in 2024–26 net of 2 points. The
  2024 split in the bar comes from it.
- The 11 November note stands: five years of monthly cycles reach a t of 3 only if the yearly Sharpe ratio is about 1.3.

## Prediction

**Fail on (2)**, and probably on (1): a positive gross gap of a few points, about cost since 2024, with two or three
cycles that lose 15 points or more.

## Invocation

    QR_ROOT=~/qr/lake python scripts/p9_deribit_vrp.py
