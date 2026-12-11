# `p8_rebalance_frontrun_v1` — **FAIL** (trial-log run seq 1200)

Replication 2002-09-03 → 2023-03-17; after the sample 2023-03-20 → 2026-08-31. Percent a year; t is Newey–West, 10 lags.

| line | replication: a year | vol | Sharpe | t | after: a year | vol | Sharpe | t |
|---|---|---|---|---|---|---|---|---|
| net_2bps | 5.8 | 10.36 | 0.56 | 2.72 | -0.97 | 5.7 | -0.171 | -0.35 |
| net_5bps | 3.18 | 10.34 | 0.307 | 1.51 | -3.25 | 5.72 | -0.568 | -1.16 |
| gross | 7.69 | 10.37 | 0.741 | 3.58 | 0.68 | 5.7 | 0.12 | 0.24 |
| threshold_leg_net | 4.88 | 7.81 | 0.624 | 3.1 | -1.4 | 3.51 | -0.4 | -1.02 |
| calendar_leg_net | 0.78 | 5.99 | 0.131 | 0.64 | 0.34 | 3.93 | 0.087 | 0.16 |
| late_net | -1.73 | 10.11 | -0.171 | -0.86 | -0.2 | 5.32 | -0.038 | -0.08 |
| midmonth_placebo_calendar_leg_net | -1.73 | 5.96 | -0.29 | -1.56 | -4.46 | 3.72 | -1.201 | -2.43 |

Turnover 42.9× a year in the weight, mean absolute weight 0.28; September 2008 – March 2009 and March 2020 made 64% of the replication's net profit.

Net at 2 bps, by year (percent): 2002 5.59, 2003 2.94, 2004 3.6, 2005 -2.58, 2006 3.5, 2007 6.14, 2008 54.81, 2009 5.42, 2010 -0.27, 2011 10.14, 2012 1.96, 2013 -9.84, 2014 -1.17, 2015 6.19, 2016 4.88, 2017 -3.62, 2018 5.41, 2019 -3.64, 2020 21.81, 2021 2.45, 2022 4.23, 2023 5.95, 2024 -1.61, 2025 -2.63, 2026 -3.97

| check | result |
|---|---|
| replication net Sharpe >= 0.5 and t >= 3 | FAIL |
| after the sample net Sharpe >= 0.5, mean positive | FAIL |
