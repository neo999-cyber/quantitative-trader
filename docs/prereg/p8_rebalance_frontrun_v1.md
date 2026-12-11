# Pre-registration: `p8_rebalance_frontrun_v1` — trading ahead of 60/40 rebalancing, in ETFs, at this account's costs

*Written 11 December 2026, before any run, on the owner's word ("ok test the pension rebalancing one too"). One
candidate, one variant. It opens Programme 8 with a counter of one.*

## Source and mechanism

Harvey, Mazzoleni and Melone, "The Unintended Consequences of Rebalancing" (working paper; sample 1997-09-10 →
2023-03-17; `docs/research/15` item 5). Funds that hold a fixed stock/bond mix must sell what has risen and buy what
has fallen, either when the mix drifts past a band or at month-end. The trades are predictable and price-insensitive;
the paper finds the stock-minus-bond return is lower the day after stocks have become overweight, and builds a
strategy with a gross Sharpe ratio of 1.11 ("close to 1" net, by its authors' estimate). The rule below is the paper's
Section 4 and Appendix B, read from the paper itself; nothing is tuned here.

## Rule (fixed)

`rs`, `rb`: daily total returns of SPY and IEF (the lake's `trend-etf` adjusted closes) — ETFs in place of the paper's
S&P 500 and 10-year note futures, because this account cannot size a futures contract.
`drift(w) = w(1+rs) / (w(1+rs) + (1−w)(1+rb))`.

- **Threshold signal.** For each band δ = 0%, 0.1%, …, 2.5% a 60/40 weight `w` starts at 60%. Each day the signal is
  `drift(w) − 60%`; then `w` becomes 60% if `|w − 60%| ≥ δ` (the band was breached at the previous close) and
  `drift(w)` otherwise. The Threshold signal is the average over the 26 bands.
- **Calendar signal.** The same with one weight that becomes 60% on the first business day of each month (the day
  after the last business day) and drifts otherwise.
- **Modified calendar leg `m`**: `sign(−Calendar)` on each of the last five business days of a month; on the first
  business day of a month, `sign(Calendar four business days earlier)` (the paper's reversal term, read literally);
  zero on other days.
- **Weight** `w_t = ½ (−Threshold_t / 1.5% + m_t)`, known at the close of day *t*.
- **Return** on day *t*+1: `w_t × (rs − rb)` — long SPY and short IEF in equal dollars when `w` is positive, the
  reverse when negative.

**Costs (this account, not the paper's).** 2 bps of traded notional on each leg (IBKR's minimum commission on a
$5,000 leg is 0.7 bp; the rest is half the spread and closing-auction slippage), so a change Δ in `w` costs
`4 bps × |Δ|`; plus 0.5% a year on `|w|` for borrowing the short leg. Reported beside it and not the bar: 5 bps a leg
(a $1,000 leg, where the minimum commission alone is 3.5 bps), and gross.

## Samples

- **Replication**: 2002-09-03 → 2023-03-17, inside the paper's sample (IEF begins July 2002; one month to warm up).
- **After the sample**: 2023-03-20 → 2026-08-31. The paper's data ends before it; the strategy was first circulated in
  January 2025. This is the out-of-sample read, taken once in the same run.

## What passes

Both:

1. Replication, net at 2 bps: annualised Sharpe ratio **≥ 0.5** and Newey–West t (10 lags) of the mean **≥ 3**. If
   this fails the ETF version at these costs is not the paper's strategy and the family stops.
2. After the sample, net at 2 bps: Sharpe ratio **≥ 0.5** with a positive mean. (About 870 days: a true Sharpe of 1
   gives a t near 1.9, so the bar is on the size of the estimate, and the t is printed.)

Printed beside them, no bar: the threshold leg and the calendar leg alone; the **late** control (the weight applied
one day later); the **mid-month placebo** (the calendar leg moved ten business days earlier — if it earns as much, the
month-end story is not what pays); by-year net returns; the share of the replication's profit made in September 2008 –
March 2009 and March 2020; turnover.

A pass leads to a forward paper record, not to a position. A fail closes the rule.

## Disclosed

This borders `turn-of-month` (Programme 1: 4.8 bps a round trip, 0.6× its costs), though that was long-only equity
around the month's turn and this is a signed stock-against-bond position. The survey's summary of the paper has been
read; no return of this rule has been computed on any data here. Shorting an ETF needs a margin account; the rule is
tested, not held.

## Prediction

Replication **passes** (the paper says most of it is 2008–09 and 2020, and the ETFs track the futures). After the
sample: **fail** — a net Sharpe below 0.5. The paper's own Table 6 gives 4–5% a year in calm, liquid periods against
15–18% in stressed ones, 2023–26 was calm, published predictors lose about half their return, and the late control
will show how much depends on trading at the very close.

## Invocation

    QR_ROOT=~/qr/lake python scripts/p8_rebalance_frontrun.py
