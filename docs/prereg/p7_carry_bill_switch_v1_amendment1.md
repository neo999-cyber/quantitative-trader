# `p7_carry_bill_switch_v1` — amendment 1: how the holdout is read

*Written 11 December 2026, after the in-sample pass (run seq 1185) and before the holdout is opened, on the owner's
word ("ok do both"). The memo names the holdout (2025-09-15 → 2026-08-31) and says it is opened once; it does not say
what the reading means. This fixes that before any holdout return is computed. Nothing in the rule changes.*

- **Continuity.** The book's state is carried over the boundary: the in/out sequence is computed from 2020-01-31 and
  the holdout days are cut from it, so a position open on 14 September 2025 is still open on the 15th. (In-sample the
  book started out; here it starts where the rule had it.)
- **The reading.** The in-sample bars (a t of 3, four of six years) cannot be met on eleven and a half months and are
  not applied. The holdout is read as **consistent** if the rule's total return on capital is no more than 0.25 of a
  point below the bill's over the window (about two round trips of cost), and as **contradicting** otherwise; a
  contradiction closes the rule. Days in the carry, switches, the bill and always-in are printed beside it.
- **What it can show.** The disclosed funding table says the rule will have sat mostly in the bill. A "consistent"
  reading therefore shows the rule did no harm in a year the carry paid less than the bill; it is not further evidence
  that it earns.

Invocation, once:

    QR_ROOT=~/qr/lake python scripts/p7_carry_switch.py --holdout --start 2025-09-15 --end 2026-08-31
