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

## 2. The carry rule's holdout — read once, consistent (11 December 2026)

On the owner's "ok do both". Amendment 1 (`docs/prereg/p7_carry_bill_switch_v1_amendment1.md`, seq 1186) fixed how the
holdout is read before it was opened: state carried over the boundary; consistent if the rule is no more than 0.25 of
a point behind the bill. Run seq 1187, 2025-09-15 → 2026-08-31 (`reports/p7/p7_carry_switch_holdout_2026-12-11.md`):
**0 of 351 days in the carry, no switch; rule 3.53%, bill 3.53%, always-in 1.56%.** Consistent. The rule kept the
sleeve in the bill through a year in which the always-held carry paid two points less than the bill — it did no harm
and avoided the shortfall; it earned nothing over the bill, because it was never on. The rule stands as a holding rule
that is **out** today; whether it is ever acted on when it turns on is the owner's decision (`docs/34`; the ladder's
tier-3 exclusion would have to change first).

## 3. `p7_trend_sleeve_v1` — ran once, FAILED its bar; the direction is positive (11 December 2026)

Memo `docs/prereg/p7_trend_sleeve_v1.md` (seq 1188): the `trend` control of Programme 6's ETF arm (twelve ETFs, above
a rising 200-day average, five slots), chosen because it looked good on 2007–2022, read once on the years it had never
seen, **2023-01-01 → 2026-08-31**, and judged as a diversifier beside SPY. `qr gates` run (log
`reports/p7/p7_trend_sleeve_gates_2026-12-11.log`), then `scripts/p7_trend_sleeve.py`
(`reports/p7/p7_trend_sleeve_2026-12-11.md`).

| | 2023 → Aug 2026 (the test) | 2007–2022 (chosen on; no bar) |
|---|---|---|
| a year: sleeve / SPY / bill | 15.0% / 21.5% / 4.5% | 6.8% / 10.3% / 0.9% |
| alpha against SPY, points a year (t) | **+3.0 (0.89)** | +4.6 (2.36) |
| beta to SPY | 0.44 | 0.15 |
| Sharpe: 70/30 with the sleeve / SPY alone / 70/30 with the bill | 1.18 / 1.13 / 1.13 | 0.54 / 0.46 / 0.46 |
| maximum drawdown: 70/30 with the sleeve / SPY / the sleeve alone | −14.7% / −18.8% / −8.7% | −41.3% / −55.2% / −11.6% |

Registered checks: alpha positive with t ≥ 2 — **FAIL** (t 0.89); the 70/30 book's Sharpe above SPY and above 70/30
with the bill — pass; its drawdown no deeper than SPY's — pass. **Verdict: FAIL**, as predicted, on the alpha's
significance. The gates beside it: gate 3 t 3.22 (the sleeve made money), gate 6 fails (bar permutation p 0.74, random
entry p 0.14) and gate 8 reads alpha t 1.18 against the equal-weight basket — in these years the sleeve was mostly the
basket's own rise.

**What it says.** Every number points the way the premium's literature says — a positive alpha, a higher Sharpe for
the mixed book, a shallower drawdown, in both periods — and 3.7 years of a bull market cannot tell a 3-point alpha
from zero (it would take about twenty years at this noise to reach a t of 2). So the sleeve is **not shown**, and not
contradicted. It is not a discovery of this project and it is not registered for anything further. Nothing forward.

A loading fix was made after the gates run and before the statistics were computed (`read_klines` needed
`source="tiingo"`; the first call stopped with a file-not-found before any number was read). No statistic changed.

## 4. Where Programme 7 stands

Two registered, two run: the switched carry passed in-sample and its holdout is consistent (a holding rule, out
today, small since 2022); the trend sleeve failed its significance bar with every sign positive. Neither is an income
at this account size today. Nothing is dated.

## 5. The rule on the desk sheet (11 December, on the owner's "ok add it")

The daily sheet (`scripts/desk_sheet.py`, deployed to `/root/desk/desk_sheet.py`; the old script kept as
`/root/desk/desk_sheet.py.bak-2026-12-11`) carries one line for the registered rule, unchanged: bitcoin's 30-day
realised funding, annualised, against 2 × the bill + 4 points to turn IN and 2 × the bill to turn OUT. Between the
two levels the state stays as it was, so it is kept in `/root/desk/carry_rule.state`; a morning with no funding
read or no bill leaves it alone. On the morning the state changes, one push goes out ahead of the sheet (high
priority for IN, normal for OUT); a push that fails is sent the next morning. The sheet reads at 06:40 UTC rather
than at the daily close the memo uses, which moves a flip by hours, not days. The line reports; nothing is placed,
and a position is the owner's decision.

First reading: **OUT**, 3.73% against 12.50%, 8.8 points short. Tests in `tests/qr_platform/test_desk_sheet.py`
(the levels, the state held between them, one alert per flip, no reading). Dry-run on the box into a scratch
folder, then one labelled drill through the live push path (HTTP 200).

**Found while deploying:** the sheet's cron line sourced `/root/stage1/env` without exporting it, so
`QR_NTFY_TOPIC` never reached Python and the 06:40 sheet has been written to the box each day but not pushed since
the cron entry was made (the pushes seen on 11 November were manual runs). The line now reads
`set -a; . /root/stage1/env; set +a; …` (old crontab kept as `/root/desk/crontab.bak-2026-12-11`), so the sheet is
pushed daily at low priority from 12 December, and the flip alert can arrive. The health check was never affected
(it sources the file in its own shell). The sheet's stale notes and its Programme 3 header were brought up to date
in the same change.
