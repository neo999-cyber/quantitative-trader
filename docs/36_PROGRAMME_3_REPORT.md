# Programme 3 — the report (the 31 October deliverable, delivered 1 November 2026)

*1 November 2026. Every figure below is re-derived from the trial log (`qr trial verify`: 1,050 records, 2,591
trials, chain verified, every registered document matching its stamp), the reports under `$QR_ROOT/reports/p3/`
and `reports/p3/`, and the dated log in `docs/31` §7–§22. This is the report `docs/31` §4 set for 31 October:
"P3-A verdict, P3-B measurement, the ladder with its number, Launchpool's first measured events, and the
maker-fill result". It arrives a day late because the registered read waited for the owner's word.*

**Addendum, 30 November 2026 — §9: the deferred v3 read ran on 50 clusters and FAILED in-sample. The wedge
family is closed; every programme is now closed.**

## 1. The answer

Programme 3 asked for four things by 31 October (`docs/31` §4): a registered verdict on the one
prediction-market mechanism with a named forced party; a measured maker-cost model for this account or a
documented reason it cannot be measured; a yield ladder with a number and a risk tier chosen by the owner; and
one measured structural, small-size-advantaged income or its refutation. What it has:

1. **The prediction-market wedge (P3-A) has no verdict yet, and the verdict it is heading for is a fail.**
   Three registrations: v1 (weekly ladders, daily data) **failed** in-sample on 21 September — 2.6 points a
   share against a 3-point bar, t 2.0, the placebo below it, the finding being that whatever is there comes
   from DVOL. v2 (monthly markets, the intraday recording) was **deferred by construction** on 27 October: the
   recording holds 17 settlement ladders against a minimum of 30 and cannot reach it before 2027. v3 (the daily
   ladders, the tenor-matched Deribit surface as σ) was **read once on 1 November** (run seq 1047, the window
   13–30 October as registered): **23 asset × settlement-date clusters with a fill at k = 5 against the memo's
   minimum of 30**, so by its own rule it is **deferred to 30 November with the window extended to 29 November**
   (notes 1046, 1048, 1049). What the run showed is in §2; it is disclosed because it was seen, and it is not a
   verdict. **30 November: the deferred read ran on 50 clusters and FAILED (§9).**
2. **The maker cost is measured, and it is the programme's one unambiguous positive deliverable.** Stage 0 on
   the mirrored tape (Binance 15-minute fill 96.3%, median mark 0.92 bps; 1 October) and stage 1 live on the
   owner's account (`docs/33`: 1,169 post-only orders over ten sessions, 94.2% filled within 15 minutes,
   60-second mark +1.06 bps, fee 2.00 bps a side, −$6.37 of the $25 budget). `CostModel.maker_measured()`
   is 3.2 bps a side, about 6.5 a round trip, fill rate 0.942. Every later test (C2 v2, Programme 4) ran on it.
3. **The yield ladder has its number and its tier.** The owner chose tiers 1–2 only on 21 September
   (`docs/31` §7). The stress simulator (§13 B, `reports/p3/ladder_stress.md`) says the **T-bill at 4.0% beats
   every stablecoin tier in expectation** on $1,300: the stated yields above it are smaller than the expected
   cost of the tails that pay them. The one tier-3 instrument the project can run itself, the funding-carry
   holding, was put to the owner with its numbers on 28 October (`docs/34`): 1.6% a year on the capital at 1×
   over the last year against a 4.0% bill, −2.4 points, with the exchange as counterparty for the whole amount;
   the CME timer that was to say *when* failed in Programme 4, so the holding is untimed. The decision is open
   and the owner's; the sleeve stays in the bill until it is taken.
4. **The small-size income is refuted at this size, three ways.** Launchpool, measured from Binance's own
   pool numbers (§11): 2.0% for 2025 on a stablecoin stake, 0.07% in 2026, the per-user cap binding only above
   $30 million — no small-size advantage; the claim withdrawn. HODLer Airdrops, the replacement: the
   announcement recorder has run 41 days and caught 22 announcements, every one an Alpha trading competition;
   **no HODLer airdrop and no Launchpool was announced in the window**, so there was nothing to measure and
   nothing to join. Polymarket liquidity rewards (P3-B, §12): $200 resting in the median market earns 3¢ a day
   against a $1-a-day payout floor; it clears the floor only alone in the thinnest markets, where adverse
   selection is the whole question. Not re-sized on 27 October because the v2 read that was to carry it did not
   happen.

**Programme 3's counter is four of four:** one fail (v1), one fail (P3-C, below), one deferred by construction
(v2), one deferred by sample (v3, decided 30 November — **failed**, §9). Nothing passed, nothing is sized, no money moved, no
live order was placed outside stage 1's $25 mandate. Programme 2 stands at twelve for twelve; Programme 4 at
two fails and one parked.

## 2. The v3 read as seen on 1 November — recorded, not judged

Seventeen sessions on one pass of the stream, decisions on the hour, the price-through fill with a 4-hour
TTL, one market per asset × settlement date, $25 a market. 858 daily-ladder markets in the window, 627
resolved at read time, no surface fallback (the tenor σ was always within two hours).

| session | attempts | filled | fill rate | edge / share | t (clustered) | win | hold (d) | settled / exited early | book Sharpe |
|---|---|---|---|---|---|---|---|---|---|
| **family k5** (T = 1 and to resolution coincide) | 55 | 23 | 0.42 | **−6.5 pt** | −0.86 | 0.43 | 0.33 | −8.3 / −5.9 | −0.34 |
| family k8 T1 | 25 | 19 | 0.76 | −15.6 | −1.48 | 0.37 | 0.27 | −32.4 / −5.8 | −3.8 |
| family k8 resolution | 25 | 19 | 0.76 | −16.2 | −1.53 | 0.37 | 0.28 | −32.4 / −6.7 | −4.3 |
| mirror k5 | 26 | 13 | 0.50 | −12.2 | −1.80 | 0.31 | 0.12 | −32.0 / −8.6 | −4.1 |
| mirror k8 | 7 | 3 | 0.43 | −17.4 | −0.53 | — | — | — | — |
| placebo k5 (realised vol) | 61 | 17 | 0.28 | −1.4 | −0.24 | 0.35 | 0.48 | −58.0 / +2.2 | −3.1 |
| placebo k8 | 45 | 23 | 0.51 | +8.0 | 1.11 | 0.52 | 0.79 | +28.6 / +5.0 | +4.5 |
| DVOL arm k5 T1 | 64 | 10 | 0.16 | +3.2 | 0.46 | 0.60 | 0.70 | +19.9 / +1.3 | +1.6 |
| DVOL arm k5 resolution | 64 | 10 | 0.16 | +9.7 | 1.36 | 0.60 | 1.00 | +19.9 / +8.6 | +4.6 |
| DVOL arm k8 T1 | 50 | 15 | 0.30 | +14.2 | 1.62 | 0.67 | 0.49 | +8.4 / +16.3 | +6.4 |
| DVOL arm k8 resolution | 50 | 15 | 0.30 | +13.3 | 1.51 | 0.67 | 0.56 | +8.4 / +15.0 | +5.5 |
| naive short ≤ 20¢ | 75 | 5 | 0.07 | +0.8 | 3.00 | 1.00 | 1.22 | — | — |

Family k5 by asset: BTC +5.6 points on 13 fills, ETH −18.5 on 9, SOL one fill at −56. Exits: 11 by the
wedge rule, 6 crossed at the TTL, 6 at settlement; mean hold eight hours.

**What it looks like, with 23 fills and no test applied.** The fill rule binds far less than on the monthly
markets, as the memo's prior said: 42% at k = 5, 76% at k = 8, fills in minutes. The edge is the wrong sign:
a maker who sells the "overpriced" YES at the ask loses about six points a share at k = 5 and sixteen at k = 8,
and the mirror, which buys the under-priced side, loses too. When both sides of the same model lose, the
spread and the adverse selection are larger than any mispricing the model sees. The placebo sits at zero at
k = 5 and at plus eight, inside noise, at k = 8. The DVOL arm, the term-structure control, is positive at every
setting on fewer fills, inside noise. That is the pattern the memo named in advance as the failure mode: if a
30-day vol prices these one-to-seven-day contracts at least as well as the tenor-matched one, the wedge is a
volatility-term-structure artefact and not retail overpricing. The 30 November read decides on the extended
window, as registered, with no variant added and no parameter moved; a second shortfall is reported as
underpowered and closes the family (note 1049). Engine observation, no ticket: positions open at the window's
end in markets settling after it were exited inside the window by the rule or at the known settlement; the
same boundary applies on 29 November.

## 3. P3-C, the "virtual world" question — FAIL

`p3_forecastability_v1` (seq 938, 1 October; a first run voided for a look-ahead the memo's leak rule caught):
nine target × model pairs over January 2023 → May 2026, 43 features from price, funding, open interest,
options, sentiment, stablecoin supply, the chain and the dollar. Direction and the 7-day return at the base
rate for ridge, gradient boosting and a zero-shot foundation model; the money test loses 20–35% a year after
costs. Variance is forecastable: gradient boosting beats GARCH (t 3.4) and does not beat DVOL (t 2.0 against a
bar of 3). For the third time in the project the market's own number is the best forecast available, and v3
above says the same thing from the other side: DVOL prices the daily ladders at least as well as the
tenor-matched surface.

## 4. Per family

| Family | Registered | Run | Verdict | Why |
|---|---|---|---|---|
| P3-A v1 `p3_threshold_wedge_v1` | 21 Sep | seq 933 | **FAIL** | 2.6 pt vs 3; t 2.0 vs 3; DSR 0.28; book Sharpe negative; the placebo below (DVOL is the content) |
| P3-A v2 `p3_threshold_wedge_v2_intraday` | 21 Sep (934) | none | **deferred by construction** (note 982) | 17 settlement ladders vs 30; the daily ladders fail the recorder's 7-day rule; cannot reach the minimum before 2027 |
| P3-A v3 `p3_threshold_wedge_v3_daily` | 13 Oct (951) | seq 1047, 1 Nov; seq 1181, 30 Nov | **FAIL** (30 Nov, §9) | 1 Nov: 23 clusters vs 30, deferred (§2). 30 Nov: 50 clusters; −3.8 pt vs +3, t −0.91 vs 3; placebo matches; naive short not beaten; DVOL arm above the family |
| P3-C `p3_forecastability_v1` | 1 Oct (935) | seq 938 | **FAIL** | base rate on direction and return; variance beats GARCH, not DVOL |
| Maker-fill study, stages 0–1 | `docs/24`, `docs/27` | 1–11 Oct | **PASSED** (a measurement) | 94.2% filled, +1.06 bps mark, 3.2 bps a side |
| P3-B liquidity rewards | not a candidate | sized 21 Sep | **refuted at $200** | 3¢ a day vs a $1 floor |
| Launchpool / HODLer Airdrops | not a candidate | measured 21 Sep; recorded since | **refuted / nothing to measure** | 2.0% in 2025, no small-size advantage; zero airdrops announced in 41 days |
| Yield ladder | owner's decision 21 Sep | simulator 1 Oct | **tiers 1–2; the bill wins** | T-bill +4.0% expected against every tier |
| Carry holding (tier 3) | not registered | decision pack 27–28 Oct | **open, the owner's** | 1.6% at 1× vs 4.0%; untimed after the CME timer's fail |

## 5. What the programme bought for its money

Cost: $0 in data and compute beyond the Hetzner box already running, and $25 at risk in stage 1, of which
$6.37 was spent. For that:

- **A measured maker cost on the owner's own account**, the quantity Programmes 1 and 2 had to assume.
- **The only private dataset the project owns:** two months of Polymarket top-of-book and prints for every
  BTC/ETH/SOL threshold market, the daily ladders from 13 October (5.9 GB, mirrored), the Deribit hourly
  surface from the same day, DVOL and the price indices, and the Binance tape (13.9 GB, the only copy, on the
  laptop). The 30 November read runs on it at $0.
- **The ladder stress simulator, the carry execution leg rehearsed end to end on the testnets, and a
  dead-man's switch** on the perp leg.
- **Three findings worth keeping:** (i) the market's own volatility number beats every model built here and
  prices the daily ladders at least as well as a tenor-matched surface; (ii) on the daily ladders the paper's
  wedge is inside the spread and the adverse selection at this fill model — both sides of the model lose;
  (iii) at $1,300 the T-bill beats every stablecoin tier in expectation, and the one carry the project can run
  itself trails the bill today on parked capital.

## 6. What a serious attempt would require

- **For the wedge:** the 30 November read on thirty or more clusters. If it fails, the mechanism is closed for
  this account: the honest remaining variants are the taker side (which the naive short already proxies at
  +0.8 points on five fills) or two-sided quoting for rewards, which is P3-B and sits below the payout floor at
  $200. A serious attempt is $5,000 or more on Polymarket so that rewards clear the floor, a σ implied from
  the market's own prints rather than borrowed from Deribit, and weeks of prints per market.
- **For forecasting:** nothing. The question is answered for this account; the next input would be a dataset
  the market does not already price.
- **For the ladder:** nothing. It is parking, and the bill is the number.
- **For the carry:** the owner's decision; its three values and what fixes them are in `docs/34`.

## 7. What keeps running, and what does not

Running on the box at $0: `qr-pm-polymarket` and `qr-pm-deribit` (the daily ladders admitted since 13 October
04:53 UTC), `qr-surface.timer` (hourly), `qr-yield.timer` (the ladder snapshot and the announcement recorder,
daily), the ETF-flow collectors, the recorder health check with its push, and the desk sheet at 06:40 UTC.
Stopped: the tape and liquidation recorders, the stage-1 timers (mandate ended 11 October). Dated: **30
November** — mirror the recording and the surface, run `scripts/p3a_wedge_v3.py --start 2026-10-13 --end
2026-11-29` once, write the addendum to this report. **Done 30 November (§9).** Nothing else is dated. No new candidate is registered
without a new input and the owner's yes.

## 8. Reproducibility

`qr trial verify` walks the chain and checks every registered memo against its stamp. The v3 run: record
1047; its summary and trade table under `$QR_ROOT/reports/p3/p3_threshold_wedge_v3_daily_2026-10-13_2026-10-30_*`;
its console log `reports/p3/p3a_v3_run_2026-11-01.log`; notes 1046 (the read date), 1048 (the deferral and
the disclosure), 1049 (the second-shortfall rule). v1: `docs/31` §9 and seq 933. v2's deferral: note 982 and
`reports/p3/p3a_v2_dryrun_2026-10-13.md`. P3-C: seq 938 and `reports/p3/p3c_insample_*`. Stage 1: `docs/33`
and the journal mirrored at `~/qr/lake/study/box/stage1.sqlite`. The ladder: `reports/p3/ladder_stress.md`. The
carry: `reports/carry/funding_history_2026-10-27.md` and `docs/34`. The recorders' code and units: `deploy/`,
`scripts/record_yields.py`, `scripts/desk_sheet.py`.

## 9. Addendum, 30 November 2026 — the deferred v3 read: FAIL

*Run seq 1181, 30 November 09:32–12:36 UTC, on the owner's "run the v3 read". Bracketed by note 1180 (before:
the window, the code at `f6dab10`, the mirror, note 1049's rule) and note 1182 (after: the verdict). Chain
verified after the run: 1,183 records, 2,668 trials.*

**What ran.** Both recordings were mirrored from the box at 09:31 UTC (`rsync -a`). Every day folder from 13
October to 29 November holds 24 of 24 hourly files, and the surface holds 49 daily files from 13 October to 30
November. The light 26–27 November folders are US Thanksgiving, not gaps. `scripts/p3a_wedge_v3.py --start
2026-10-13 --end 2026-11-29` ran once on the engine of run 1047, with no variant added and no parameter moved.
The window had 1,815 daily-ladder markets, 1,584 resolved at read time (the rest settle after 30 November) and
**no surface fallback**. Console log: `reports/p3/p3a_v3_run_2026-11-30.log`. Summary and trade table:
`$QR_ROOT/reports/p3/p3_threshold_wedge_v3_daily_2026-10-13_2026-11-29_*`.

**The sample.** The family has **50 asset × settlement-date clusters with a fill at k = 5, T = 1**, against
the memo's minimum of 30. The read is made, not deferred, so note 1049's second-shortfall rule is not needed.

| session | attempts | filled | fill rate | edge / share | t (clustered) | win | hold (d) | settled / exited early | book Sharpe |
|---|---|---|---|---|---|---|---|---|---|
| **family k5** (T = 1 and to resolution coincide) | 126 | 50 | 0.40 | **−3.8 pt** | **−0.91** | 0.40 | 0.30 | +8.0 / −6.4 | −1.41 |
| family k8 T1 | 70 | 50 | 0.71 | −0.1 | −0.02 | 0.62 | 0.23 | +4.0 / −3.6 | +1.64 |
| family k8 resolution | 70 | 50 | 0.71 | −0.3 | −0.05 | 0.62 | 0.23 | +4.0 / −4.0 | +1.39 |
| mirror k5 | 77 | 41 | 0.53 | −15.9 | −3.28 | 0.37 | 0.14 | −13.0 / −16.2 | −7.07 |
| mirror k8 | 25 | 15 | 0.60 | −13.9 | −1.69 | 0.40 | 0.16 | −83 / −8.9 | −3.45 |
| placebo k5 T1 (realised vol) | 148 | 46 | 0.31 | −4.7 | −1.70 | 0.33 | 0.55 | −58 / −3.5 | −4.44 |
| placebo k5 resolution | 148 | 46 | 0.31 | −1.5 | −0.49 | 0.41 | 0.81 | −58 / −0.2 | −1.33 |
| placebo k8 T1 | 115 | 62 | 0.54 | +2.7 | 0.75 | 0.55 | 0.59 | +7.3 / +1.9 | +2.98 |
| placebo k8 resolution | 115 | 62 | 0.54 | +2.4 | 0.64 | 0.52 | 0.82 | +3.3 / +2.2 | +2.63 |
| DVOL arm k5 T1 | 145 | 34 | 0.23 | +6.4 | 1.55 | 0.56 | 0.59 | +32.7 / +3.9 | +4.30 |
| DVOL arm k5 resolution | 145 | 34 | 0.23 | +10.7 | 2.52 | 0.65 | 0.78 | +32.7 / +8.5 | +6.18 |
| DVOL arm k8 T1 | 106 | 55 | 0.52 | +4.3 | 0.89 | 0.56 | 0.44 | +6.3 / +3.5 | +4.07 |
| DVOL arm k8 resolution | 106 | 55 | 0.52 | +5.2 | 1.04 | 0.58 | 0.51 | +6.3 / +4.8 | +3.67 |
| naive short ≤ 20¢ | 165 | 7 | 0.04 | +1.5 | 3.14 | 1.00 | 2.85 | — | — |

Family k5 by asset: BTC +2.5 points on 26 fills, ETH −8.0 on 21, SOL −29 on 3. Exits: 26 by the wedge rule, 15
crossed at the TTL, 9 at settlement. Settlement dates in October gave −6.7 on 22 fills; November gave −1.5 on
28. Both halves are negative.

**Against the memo's falsification list** (`docs/prereg/p3_threshold_wedge_v3_daily.md`, "What would falsify
this"):

| criterion | bar | read | |
|---|---|---|---|
| edge at k = 5 | ≥ +3 points | −3.8 | **fails** |
| clustered t | ≥ 3 | −0.91 | **fails** |
| placebo clearly below the family | below | −4.7 (T1), −1.5 (resolution): level with it | **fails** |
| naive short beaten per share | beaten | +1.5 on 7 fills vs −3.8 | **fails** |
| DVOL arm not above the family | not above | +6.4 to +10.7 at k = 5, +4.3 to +5.2 at k = 8 | **fails** |
| book net Sharpe | > 1.0 | −1.41 | **fails** |
| mirror under half the family | < half | −15.9: both sides lose | moot |
| fill rate | ≥ 30% | 40% | holds |
| surface fallbacks | ≤ 10% | 0 | holds |
| leak flags | edge < 15 pt, fill < 90% | −3.8, 40% | none |
| DSR over 4 | ≥ 0.90 | not computed by the engine; with a negative mean it cannot pass | moot |

**FAIL in-sample.** What the first eighteen days suggested on 1 November held on the full window, with the
edge shrinking towards zero rather than turning positive. A maker selling the model's "overpriced" YES at the
ask loses about four points a share at k = 5 and breaks even at k = 8. The mirror, which buys the side the
same model calls cheap, loses sixteen. When both sides of one model lose, the spread and the adverse
selection are larger than any mispricing the model sees.

The memo named one result in advance as the failure mode: a 30-day vol pricing these one-to-seven-day
contracts at least as well as the tenor-matched surface. The DVOL arm does exactly that, at every setting.
The wedge v1 saw on 21 September, and the family's best case here, is a volatility-term-structure artefact,
not retail overpricing.

The DVOL arm is a control and is **not** promoted to a candidate. Its best cell, +10.7 at t 2.52, is the
best of seventeen sessions on one pass and is below t 3 even before that selection is counted. Registering
it now would be a post-hoc pick from a run whose answer is already known.

**Consequences.** The holdout that note 1048 moved to 1–29 December stays shut and is never read. The
`p3_threshold_wedge` family is closed: v1 failed, v2 is deferred by construction until 2027, and v3 has now
failed. Programme 3's final count is three fails (v1, P3-C, v3) and one deferred by construction (v2). With
Programmes 2, 4, 5 and 6 already closed, **every programme is closed and the project moves to maintenance**,
as set in advance:

- the sleeve stays in the bill;
- the desk sheet runs daily;
- the surface recorder stays on.

Nothing forward, nothing sized, no money moved.

**For the owner.** The Polymarket recorder (`qr-pm-polymarket`) now serves no registered read except v2,
which cannot reach its sample before 2027. It grows about 0.7 GB a day on the box, which had 13 GB free at
12:37 UTC today. Untrimmed, the 5 GB alert fires around 11 December and the disk fills around 18 December.
Stopping it, or trimming it on a schedule, is the owner's decision. The carry holding stays open and is also
the owner's decision. The two trial-log changes approved on 26 November (the append lock, and the git commit
in each run record) were held until this read had run; they can now be built in a fresh session.

## 10. 1 December 2026 — the Polymarket recorder stopped; v2 closed unread

On the owner's "ok stop it". Nothing run through the engine, nothing registered.

- `qr-pm-polymarket` was stopped and disabled on the box at 15:32 UTC. No recorder process remains for that venue;
  `qr-pm-deribit`, `qr-surface.timer` and `qr-yield.timer` are active and untouched.
- The final copy was taken after the stop. The laptop holds the whole recording at
  `~/qr/lake/mirror/polymarket_live/`: 72 day folders, 21 September → 1 December (16 hours of the last day), 21 GB.
- The twelve day folders still on the box (20 November → 1 December, 8.5 GB) were each checked against the laptop
  copy by file count, exact bytes and `gzip -t` — twelve of twelve — and then deleted on the box. `catalogue.json`
  and `catalogue.jsonl` stay there (282 MB) and match the laptop's. Disk: 12 → 21 GB free.
- The health check (`deploy/surface/recorder_health.sh`, deployed the same minute, old script kept as
  `/root/pm/recorder_health.sh.bak-2026-12-01`) no longer treats a *disabled* Polymarket unit as an outage: its unit
  check and its catalogue-freshness check are skipped while the unit is disabled and return if it is enabled again.
  Dry-run on the box before and after the stop: no alert either time.
- **`p3_threshold_wedge_v2_intraday` is closed unread** (note seq 1183): never run, holdout never read, no result
  implied. Restarting the recorder would not reopen it; a new read needs a new registration.

Programme 3's final count: three fails (v1, P3-C, v3) and one closed unread (v2).

## 11. 11 December 2026 — the Deribit companion recorder stopped

On the owner's word ("ok stop the deribit recorder too") `qr-pm-deribit` was stopped and disabled on the box at
08:27 UTC. It was the wedge's Deribit companion and fed nothing after the family closed (§9, §10). The whole
recording is on the laptop (`~/qr/lake/mirror/polymarket_live/deribit/`, 82 day folders, 21 September → 11 December,
1,948 files, 494,660,178 bytes — the same count and bytes as the box, every gzip file tested). The box copy
(`/root/pm/data/deribit`, 484 MB) was left in place at first and deleted later the same day on the owner's word
("ok delete the box copy too"), after the count and bytes were checked against the laptop copy once more; the
empty folder stays. The health check skips a disabled
`qr-pm-deribit` as it does a disabled Polymarket unit (`deploy/surface/recorder_health.sh`, old script kept as
`/root/pm/recorder_health.sh.bak-2026-12-11`; a dry run after the stop showed no alert). Still running: the hourly
surface recorder (`qr-surface.timer`), `qr-yield.timer`, the ETF/flow collectors, the desk sheet, the disk and health
checks. Nothing run through the engine, nothing registered.
