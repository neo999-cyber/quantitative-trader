# Programme 8 — trading ahead of 60/40 rebalancing

*Opened 11 December 2026 on the owner's word ("ok test the pension rebalancing one too"). Counter: one registered, one run.*

## 1. `p8_rebalance_frontrun_v1` — ran once, FAILED (11 December 2026)

Memo `docs/prereg/p8_rebalance_frontrun_v1.md` (seq 1199), the rule taken from the paper's own text (Harvey, Mazzoleni,
Melone, Section 4 and Appendix B), in SPY and IEF at this account's costs. Run seq 1200,
`scripts/p8_rebalance_frontrun.py`; report `reports/p8/p8_rebalance_frontrun_2026-12-11.md`.

| line | replication 2002-09 → 2023-03: a year / Sharpe / t | after the sample 2023-03 → 2026-08: a year / Sharpe / t |
|---|---|---|
| **net at 2 bps a leg (the bar)** | 5.8% / 0.56 / **2.72** | **−1.0% / −0.17** / −0.35 |
| net at 5 bps a leg (a $1,000 leg) | 3.2% / 0.31 / 1.51 | −3.3% / −0.57 / −1.16 |
| gross | 7.7% / 0.74 / 3.58 | 0.7% / 0.12 / 0.24 |
| threshold leg, net | 4.9% / 0.62 / 3.10 | −1.4% / −0.40 / −1.02 |
| calendar leg, net | 0.8% / 0.13 / 0.64 | 0.3% / 0.09 / 0.16 |
| late (the weight applied a day later), net | −1.7% / −0.17 / −0.86 | −0.2% / −0.04 / −0.08 |
| mid-month placebo of the calendar leg, net | −1.7% / −0.29 / −1.56 | −4.5% / −1.20 / −2.43 |

Checks: replication net Sharpe ≥ 0.5 with t ≥ 3 — **FAIL** (Sharpe 0.56, t 2.72); after the sample net Sharpe ≥ 0.5 —
**FAIL** (−0.17). The memo predicted the replication would pass and the after-sample read would fail; the first half
was wrong, narrowly.

**What it says.**

- The effect the paper reports is there in its own years, gross (t 3.58), smaller in ETFs from 2002 than in futures
  from 1997 (gross Sharpe 0.74 against the paper's 1.11), and it is the **threshold** leg; the month-end leg earns
  nothing net here.
- **64% of the replication's net profit is September 2008 – March 2009 and March 2020** (2008 alone +54.8%, 2020
  +21.8%). Outside crises it is a few points a year with losing years (2013 −9.8%).
- **It is a one-day effect**: applied a day late it loses. It needs the trade at the very close on the signal's own
  day, every day; the weight turns over 43 times a year, which costs 1.9 points at 2 bps a leg and 4.5 at 5.
- **After the paper's sample it is gone**: +0.7% a year gross, −1.0% net, negative in 2024, 2025 and 2026. Calm
  markets, publication, or both; the data cannot say which, and it does not matter for this account.

Closed. Nothing forward. It pays, when it pays, for standing against forced sellers in a crisis — a tail-event
strategy that needs daily closing-auction trades in a margin account, not an income for this account.
