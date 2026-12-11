# What credibly earns money for a small account, 2024–2026 — a literature and practitioner survey

*11 December 2026, on the owner's word ("we need to research more into the market and people doing it and find another
set of rules and methods"). Web research by a delegated agent, condensed here; nothing run, nothing registered. A
source marked "seller" or "blog" is an interested or unreviewed party. The brief excluded everything this project has
already tested (`docs/23`, `docs/35`–`39`).*

## 1. Ranked shortlist

| # | Method | Who pays and why | Best evidence, and what happened since | Fits this account? | Why it may still fail a strict test |
|---|---|---|---|---|---|
| 1 | Cross-asset trend or multi-premia sleeve via ETFs | Hedgers and slow capital pay trend followers for crisis convexity | Paid in 2002, 2008, 2022 (Man Group); SG CTA about +2.4% in 2024 (CFM), 2025 "very difficult" (Morningstar); AQR Style Premia roughly +13% 2023, +21% 2024 after a deep 2018–20 drawdown | Yes: ETFs at IBKR, data held. The one thing this project's own tests left standing (12-ETF trend control, alpha t 2.4–2.9, `docs/38` §1) | A diversifier: it lifts a portfolio's Sharpe and rarely beats equities on return, so "against holding the index" can fail while it does its job |
| 2 | Basis carry held only while it beats the bill | Leveraged longs pay a convenience yield | BIS WP 1087: ~7% a year 2019–24, and high carry predicts crashes; CME basis ~25% Feb 2024, negative Feb 2025, ~10% May 2025 (CME) | Yes. **Tested the same day: `p7_carry_bill_switch_v1`, in-sample pass, `docs/39`** | A yield that is switched off most of the time since 2022 |
| 3 | Defined-risk index put-writing (XSP spreads, cash-secured puts) | Buyers of crash insurance overpay (Carr–Wu, RFS 2009) | Cboe PUT 9.40% a year vs S&P 9.91% to Aug 2023 at two-thirds the volatility (Cboe, seller); 2024 PUT 17.9% vs 24.0%; a blog finds writing indices 4–6 points a year behind buy-and-hold 2020–26 | Yes: one XSP spread needs ~$2–5k | Equity beta at lower volatility; alpha near zero against a matched holding |
| 4 | Selling BTC/ETH option variance on Deribit, delta-hedged | The same insurance premium, larger in crypto | Variance premium ~0.14 over 2017–22 (Almeida et al.); a blog net of 2 vol points: BTC Sharpe 2.8 in 2021–23, 0.27 in 2024–26, ETH negative | The recorded surface allows a $0 test; whether Deribit takes a UAE account was not verified | The premium looks to have shrunk to about cost since 2024 |
| 5 | Front-running month-end pension rebalancing in index futures | Pensions rebalance by calendar, price-insensitive | Harvey et al., working paper Dec 2025, futures 1997–2023: ~17 bps next day | Yes: MES and micro Treasuries at IBKR | Newly published, no out-of-sample record, thin after micro-futures costs, and it borders on the failed turn-of-month test |
| 6 | Merger arbitrage | Arbitrageurs carry deal-break risk | HFRI Merger Arb +8.2% to Sep 2025 after a weak 2024 (AllianceBernstein, LPL) | Partly: too small to hold 30 deals; ETFs charge 0.75–1% | No point-in-time data at $0; the ETF after fees has been close to the bill |

Sources: man.com/insights/deep-dive-trend-following; cfm.com/steady-trends-the-reality-of-cta-return-dispersion;
funds.aqr.com/funds/aqr-style-premia-alternative-fund; bis.org/publ/work1087.htm;
cmegroup.com/openmarkets/equity-index/2025/Spot-ETFs-Give-Rise-to-Crypto-Basis-Trading.html;
cboe.com/insights/posts/generating-income-and-managing-risk-cash-secured-put-writing-in-a-low-equity-return-environment;
arxiv.org/html/2508.16598v1; arxiv.org/html/2410.15195v2; bryanvine.github.io/alpha-research/paper1.html (blog);
rpc.cfainstitute.org/blogs/enterprising-investor/2025/rebalancings-hidden-cost-how-predictable-trades-cost-pension-funds-billions;
alliancebernstein.com (merger arbitrage, riding the wave into 2026).

## 2. Looked at and rejected

- Pre-FOMC drift: gone after 2015 (Kurov, Wolfe, Gilbert, FRL 2021).
- Index inclusion: down to ~0.8% in the last decade (Greenwood and Sammon, JF 2025).
- Overnight vs intraday returns: costs and financing remove it (Lou, Polk, Skouras, JFE 2019).
- Volatility-managed portfolios: fail in real time in about half of strategies, lose after costs (Cederburg et al., JFE 2020).
- Covered-call ETFs: JEPI about 10/13/8% in 2023–25 against SPY's 26/25/18%.
- Selling 0DTE options: daily returns near zero with fat tails (secondary summary only).
- Hyperliquid's HLP vault: opaque, depends on the venue stepping in (JELLY, March 2025); return claims unverified.
- Ethena USDe and other DeFi basis products: the funding carry repackaged with depeg risk (USDe $0.65 on Binance, 10–11 Oct 2025).
- Polymarket liquidity rewards: no measured profitability found.
- Treasury auction concession: real, small, hours to days (NY Fed SR 1188); no net figure found.
- Closed-end-fund discounts: the gain comes from activists, not small holders.
- Crypto cross-sectional factors: size-dependent, close to the failed momentum test.
- Audited small-account track records: none found; what exists is promotional.

Decay base rate: published equity predictors lose about half their return after publication (McLean and Pontiff;
Chen and Zimmermann). No direct study of crypto-anomaly decay was found.

## 3. Judgement

Nothing found has better-than-even odds of beating "index plus T-bills" as *alpha* at this account size. What survives
publication are **risk premia** — trend, the variance premium, carry, deal-break risk — each paid for bearing a crash
or a long dry spell. The realistic category is "risk premium or yield", and the question changes from "which rule beats
the market" to "which premia are worth holding beside the index, and in what size".

## 4. This project's notes on it

- Item 1 was measured here already: the plain trend filter on the twelve ETFs passed gate 6 with alpha t 2.4–2.9 as a
  *control* of `p6_trend_reset_v1`. A control is not a registered candidate; using it would need its own memo with the
  right bar (does a trend sleeve beside the index improve the book's Sharpe and drawdown, not "does it beat the index" —
  `etf_tsmom_v1` already failed that second question).
- Item 4: the DVOL arm of the 30 November read is a control and must not be registered from that read. A variance-premium
  memo on the recorded surface would be a new question; the note of 11 November stands (five years of DVOL cannot reach
  a t of 3) and the decay evidence above makes the prior a fail.
- Item 5 is the only forced-party idea new to this project; data for it (index and Treasury futures dailies) is free.
