# Programme 7 — the carry as a switched holding

*Opened 11 December 2026 on the owner's word ("ok do 1 and see if any concrete"). Counter: one registered, one run.*

## 1. `p7_carry_bill_switch_v1` — in-sample PASS (11 December 2026)

Memo `docs/prereg/p7_carry_bill_switch_v1.md` (registered seq 1184, written and committed before the run; one variant,
no sweep). Run once, seq 1185, `scripts/p7_carry_switch.py --start 2020-01-31 --end 2025-09-14`; report
`reports/p7/p7_carry_switch_2026-12-11.md`.

The rule: hold the BTC carry (long spot, short perp, 1×) when the last 30 days' funding, annualised, is at least twice
the T-bill plus 4 points; go back to the bill when it falls below twice the bill. Twice, because at 1× the holding
parks two dollars a dollar of notional.

Return on capital, percent, by year:

| year | days in carry | switches | rule | bill | always in | rule vs bill |
|---|---|---|---|---|---|---|
| 2020 (from 31 Jan) | 296 | 3 | 7.62 | 0.24 | 7.76 | ahead |
| 2021 | 324 | 2 | 15.11 | 0.05 | 15.36 | ahead |
| 2022 | 132 | 1 | 2.62 | 2.02 | 2.09 | ahead |
| 2023 | 5 | 1 | 5.22 | 5.06 | 3.88 | ahead |
| 2024 | 145 | 4 | 6.57 | 4.98 | 6.03 | ahead |
| 2025 (to 14 Sep) | 32 | 1 | 2.91 | 2.95 | 1.88 | behind |

Whole sample: rule 40.05%, bill 15.30%, always-in 37.01%; in the carry 934 of 2,054 days, 12 switches. Rule minus bill
4.4 points a year at a Newey–West t of 4.16; shifted-calendar p 0.003 (1,995 rotations); ahead in 5 of 6 years. All
four registered checks pass. The memo predicted a fail on the year count or the placebo; the prediction was wrong.

**What it is and is not.**

- It is the first registered rule in this project to pass its in-sample bar, and the first carry timer that is ahead
  of both the bill and the always-held carry (the rule keeps the bill in the years the carry pays less than it).
- The excess is concentrated: 22.4 of the 24.75 points over the bill were made in 2020–21, when the bill paid
  nothing. **From 2022 on the rule made 17.32% against the bill's 15.01% over 1,353 days — 0.6 of a point a year.**
  2023's "ahead" is 0.16 of a point on five days in the carry; 2022's is 0.6.
- It is a yield with the exchange as counterparty for the whole amount (tier 3 of the ladder, which the owner's
  standing decision excludes, `docs/31` §7), not an edge on price. On a $1,300 sleeve 0.6 of a point is about $8 a year
  and 4.4 points about $57.
- It was designed after the by-year funding table had been read (disclosed in the memo), and it is the third timer
  tried on the carry.
- **It says OUT today.** At the lake's end (31 August 2026): 30-day funding 7.4%, bill 3.7%, hurdle 11.5%. On the
  desk sheet of 11 December: 30-day funding 3.87%, bill 4.25%, hurdle 12.5%.

**Next, the owner's.** The holdout (2025-09-15 → 2026-08-31) may be opened once on the owner's word. Funding in those
months was below the hurdle on most days, so the rule will have sat mostly in the bill and the holdout will mostly be a
tie: it can show the rule does no harm, not that it earns. Opening a position stays a separate decision (amount, the
ladder's tier-3 exclusion, the key's futures permission; `docs/34`). Claude places nothing.
