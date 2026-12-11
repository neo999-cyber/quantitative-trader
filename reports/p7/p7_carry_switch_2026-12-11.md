# `p7_carry_bill_switch_v1` — in-sample 2020-01-31 → 2025-09-14: **PASS** (trial-log run seq 1185)

Return on capital at 1×, percent, summed over the period. Rule: in the BTC carry when 30-day funding ≥ 2 × bill + 4 points, out below 2 × bill.

| year | days | days in carry | switches | rule | bill | always in | rule vs bill |
|---|---|---|---|---|---|---|---|
| 2020 | 336 | 296 | 3 | 7.62 | 0.24 | 7.76 | ahead |
| 2021 | 365 | 324 | 2 | 15.11 | 0.05 | 15.36 | ahead |
| 2022 | 365 | 132 | 1 | 2.62 | 2.02 | 2.09 | ahead |
| 2023 | 365 | 5 | 1 | 5.22 | 5.06 | 3.88 | ahead |
| 2024 | 366 | 145 | 4 | 6.57 | 4.98 | 6.03 | ahead |
| 2025 | 257 | 32 | 1 | 2.91 | 2.95 | 1.88 | behind |

Whole sample: rule 40.05%, bill 15.3%, always in 37.01%; 934 of 2054 days in the carry, 12 switches.
Rule minus bill: 4.4 points a year, Newey–West t 4.16; shifted-calendar p 0.003 over 1995 rotations; ahead of the bill in 5 of 6 years.

| check | result |
|---|---|
| t>=3 and >=2 pts a year over the bill | pass |
| not behind always-in | pass |
| shifted-calendar p<=0.05 | pass |
| ahead of the bill in >=4 of 6 years | pass |
