# `p9_deribit_vrp_v1` — **FAIL** (trial-log run seq 1202)

Non-overlapping 30-day cycles of a variance swap sold at DVOL, in volatility points per unit of vega; cost 2 points a cycle. Mean implied 62.3, mean realised 52.0.

| series | cycles | mean (points) | t | winning cycles | worst cycle |
|---|---|---|---|---|---|
| BTC whole history, net (bar) | 66 | 5.24 | 2.36 | 70% | -74.5 |
| BTC from 2024-01-01, net (bar) | 32 | 0.87 | 0.29 | 66% | -74.5 |
| BTC whole history, gross | 66 | 7.24 | 3.26 | 74% | -72.5 |
| BTC from 2024-01-01, gross | 32 | 2.87 | 0.97 | 75% | -72.5 |
| BTC whole, net, range-based realised | 66 | 2.67 | 1.19 | 70% | -67.9 |
| BTC from 2024-01-01, net, range-based | 32 | -1.35 | -0.51 | 66% | -61.0 |
| ETH whole history, net | 66 | 0.17 | 0.05 | 67% | -122.3 |
| ETH from 2024-01-01, net | 32 | -4.99 | -1.34 | 53% | -78.8 |

The other phases' t on the whole history: median 1.89, range 1.2 to 2.84.

Net by year of the cycle's start (points a cycle): 2021 18.91, 2022 8.42, 2023 2.29, 2024 3.9, 2025 3.27, 2026 -8.77

Worst cycles: 2026-01-27 implied 38.2 realised 83.7 → -74.5; 2021-04-23 implied 89.3 realised 112.9 → -28.7; 2024-02-07 implied 43.8 realised 63.2 → -25.7

| check | result |
|---|---|
| whole history: net mean positive, t >= 3 | FAIL |
| cycles from 2024-01-01: net mean positive, t >= 2 | FAIL |
