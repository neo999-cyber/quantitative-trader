# `p7_trend_sleeve_v1` — the sleeve beside the index, 2023-01-01 → 2026-08-31: **FAIL**

- bars 918; a year: sleeve 14.98%, SPY 21.47%, bill 4.51%; sleeve flat on 3% of days
- alpha 2.974 points a year, t 0.885; beta 0.442; sleeve Sharpe 1.039
- Sharpe: 70/30 with the sleeve 1.181, SPY alone 1.13, 70/30 with the bill 1.13
- maximum drawdown: 70/30 with the sleeve -14.72%, SPY -18.76%, 70/30 with the bill -13.28%, the sleeve alone -8.7%

| check | result |
|---|---|
| alpha positive with t >= 2 | FAIL |
| 70/30 Sharpe above SPY and above 70/30 with the bill | pass |
| 70/30 drawdown no deeper than SPY's | pass |

## 2007–2022, the years the sleeve was chosen on (reported, no bar)

- bars 4028; a year: sleeve 6.83%, SPY 10.28%, bill 0.87%; sleeve flat on 2% of days
- alpha 4.573 points a year, t 2.36; beta 0.147; sleeve Sharpe 0.63
- Sharpe: 70/30 with the sleeve 0.541, SPY alone 0.459, 70/30 with the bill 0.459
- maximum drawdown: 70/30 with the sleeve -41.34%, SPY -55.2%, 70/30 with the bill -41.37%, the sleeve alone -11.6%
