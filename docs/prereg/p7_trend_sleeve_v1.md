# Pre-registration: `p7_trend_sleeve_v1` — a trend sleeve beside the index, read on years it has never seen

*Written 11 December 2026, before any run on the test window, on the owner's word ("ok do both"). One candidate, one
variant. Programme 7's counter: two.*

## What is asked

Not "does trend following beat the index" — `etf_tsmom_v1` and `p6_trend_reset_v1` answered that (no). The question a
risk premium has to answer is the diversifier's: **does a trend sleeve earn something the index does not already
give, so that holding some of it beside the index makes a better book than the index alone or the index with T-bills?**

## Where the candidate comes from, disclosed

The sleeve is the `trend` control of `p6_trend_reset_v1`'s ETF arm exactly as it ran on 12 November (seq 1062's
sweep): the twelve ETFs of `etf12` (DBC, EEM, EFA, GLD, HYG, IEF, IWM, LQD, QQQ, SPY, TLT, VNQ) on `trend-etf`; a name
qualifies while its close is above its 200-day average and that average is above its level 21 bars ago; five slots of
a fifth of the book each, the strongest 63-bar run first, held 63 bars or to the first close at or below the average,
the rest in cash earning nothing; costs `alpaca_frac` at $1,000. On **2007-01-01 → 2022-12-31** it read gate 3 t
3.08, gate 6 p 0.020, alpha t 2.43 (`docs/38` §1). It is chosen here *because* that control looked good, so those
sixteen years are spent: they are reported beside the test and count for nothing.

**The test window is 2023-01-01 → 2026-08-31**, which this book has never been run on (the ETF arm's sample ended in
2022; the instrument's bars carry their own warm-up). It is the out-of-sample read, taken once. There is no further
holdout: a pass leads to a forward paper record, not to a position.

## The run

    qr gates --family trend_reset --hypothesis p7_trend_sleeve_v1 --market trend-etf --basket etf12 \
      --costs alpaca_frac --equity 1000 --benchmark exposure --risk-free fred --start 2023-01-01 --end 2026-08-31 \
      --param roc=63 --param was_high=1.0 --param near_zero=0.25 --param hold=63 --param control=trend --all-gates --upto 8

then `python scripts/p7_trend_sleeve.py`, which runs nothing: it reads the sleeve's daily net returns the line above
wrote, SPY's adjusted close from the same instrument and FRED's bill, and computes the registered statistics. The
gates' own verdicts are printed beside them and are not the bar (gate 5 asks the question already answered).

## The registered statistics (daily, 2023-01-01 → 2026-08-31)

`s` the sleeve's net return, `m` SPY's return, `b` the bill's daily rate (DTB3 / 252, as last published before the day).

1. **Alpha**: the intercept of `s − b` on `m − b`, annualised, with a Newey–West t (21 lags). Bar: **positive with
   t ≥ 2**. (A t of 2, not 3: one pre-specified test of a published premium on unseen years.)
2. **The book**: 70% SPY + 30% sleeve, rebalanced daily, against 100% SPY and against 70% SPY + 30% bill. Bar: its
   Sharpe ratio (excess of the bill) **above both**.
3. **Drawdown**: the 70/30 book's maximum drawdown **no deeper than SPY's**.

All three, or it fails. Also printed, no bar: the sleeve's beta, its Sharpe, its share of days in cash, and the same
statistics on 2007–2022 from the stored returns of the 12 November run.

## Prediction

**Fail on (1).** 2023–2026 was a strong run for equities and gold: a long-only trend book over these twelve funds will
have held mostly what the index held, at a lower exposure, with its cash idle while the bill paid 4–5%. Expect beta
0.4–0.6, alpha within one standard error of zero, the 70/30 book's Sharpe close to the index's. The survey
(`docs/research/15`) says the same of the industry's trend funds in 2024–25. A fail closes the sleeve as tested; it
does not say trend following has no place in a portfolio over decades, which 3.7 years cannot say either way.
