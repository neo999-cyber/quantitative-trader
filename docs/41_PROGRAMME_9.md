# Programme 9 — selling bitcoin variance at DVOL

*Opened 11 December 2026 on the owner's word ("ok test the deribit one too"). Counter: one registered, one run.*

## 1. `p9_deribit_vrp_v1` — ran once, FAILED (11 December 2026)

Memo `docs/prereg/p9_deribit_vrp_v1.md` (seq 1201); run seq 1202, `scripts/p9_deribit_vrp.py`; report
`reports/p9/p9_deribit_vrp_2026-12-11.md`. A 30-day variance swap sold at Deribit's DVOL and settled on realised
variance from Binance daily closes, in non-overlapping cycles from 24 March 2021; 2 volatility points of cost a cycle.
A strike at the index is the best case for a seller, so a fail here is a fail for the real trade.

| series | cycles | mean (points a cycle) | t | winning cycles | worst cycle |
|---|---|---|---|---|---|
| **BTC whole history, net (bar: t ≥ 3)** | 66 | +5.2 | **2.36** | 70% | −74.5 |
| **BTC from 2024, net (bar: t ≥ 2)** | 32 | +0.9 | **0.29** | 66% | −74.5 |
| BTC whole history, gross | 66 | +7.2 | 3.26 | 74% | −72.5 |
| BTC from 2024, gross | 32 | +2.9 | 0.97 | 75% | −72.5 |
| BTC whole, net, realised from each day's range | 66 | +2.7 | 1.19 | 70% | −67.9 |
| ETH whole history, net | 66 | +0.2 | 0.05 | 67% | −122.3 |
| ETH from 2024, net | 32 | −5.0 | −1.34 | 53% | −78.8 |

Mean implied 62.3, mean realised 52.0. Net by year of the cycle's start: 2021 +18.9, 2022 +8.4, 2023 +2.3, 2024 +3.9,
2025 +3.3, 2026 −8.8. The other 29 phases' t on the whole history: median 1.89, range 1.2 to 2.84 — phase 0 is on the
high side of them. Both checks fail, as predicted.

**What it says.**

- The premium is real over the whole history before costs (gross t 3.26): implied ran ten points over realised.
- **It has shrunk**: +19 points a cycle in 2021, +8 in 2022, 2–4 in 2023–25 after cost, negative in 2026. From 2024 it
  is +0.9 net at a t of 0.3 — about its cost, as the outside write-up said.
- **One cycle takes back a year**: the cycle sold on 27 January 2026 at 38 implied settled at 84 realised and lost
  74.5 points, against an average winning cycle of about 10. Seven cycles in ten win; the losers are several times the
  winners. (The desk sheet of 11 December shows the same shape again: implied 72, realised 153 over the week.)
- Measured on each day's range instead of its close the whole-history premium halves (t 1.19), and ETH has none.

Closed. Nothing forward; the recorded surface is not needed for a finer test, since the best case already fails.
