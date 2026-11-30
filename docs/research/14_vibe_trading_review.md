# 14 — Vibe-Trading (HKUDS): what it is and what it offers this project

**26 November 2026.** The owner's input: `github.com/HKUDS/Vibe-Trading` — "this looks promising … study it well."
Read from the repository's API (metadata, the file tree, the README and 31 source files); nothing cloned,
installed or executed; nothing registered; no engine run.

## 1. What it is

An open-source (MIT) chat agent from the University of Hong Kong's data-science lab, first commit 1 April 2026,
release v0.1.19, 38,977 stars and 6,344 forks as the API reports them, commits on the day of reading. It turns a
plain-language request into a backtest, a report or a paper portfolio. Its size: 3,484 files, 22 MB of Python.

| Part | What is in it |
|---|---|
| Data | 28 market-data loaders with automatic fallback (US equities: Yahoo, then Stooq, then Sina; crypto: OKX, Binance, CCXT) |
| Backtest engines | per-market rules (A-share limits, crypto funding, futures margin, options portfolios) |
| Alpha Zoo | about 460 formula factors: GTJA 191, Qlib 158, Alpha 101, a few academic and fundamental ones |
| Quant library | deflated Sharpe, PBO by CSCV, Benjamini–Hochberg, purged and embargoed cross-validation, event studies, VaR backtests |
| Research Lab | cost sensitivity, walk-forward with a sealed plan and a reserved holdout, replay on a frozen input snapshot |
| Skills | 89 prompt documents (funding basis, ETF flows, token unlocks, liquidation heatmaps, Elliott wave, harmonic patterns, …) |
| Swarm | 30 preset agent teams (a bull–bear investment committee, a quant desk, a risk committee, …) |
| Brokers | 20 connectors, 8 with live orders under a mandate and a kill switch (Binance among them; IBKR is read-only) |
| Governance | a hash-chained, locked, fsynced ledger of live actions; a run manifest that fingerprints prompt, skills, tools and package versions |

## 2. What it is not

It is not a strategy and it claims no performance. It is a workbench. The one empirical result its authors publish
is their own test of the 191 GTJA factors on the CSI 300 over 2018–2025:

- 8 of 190 testable factors "alive" (mean IC > 0.02, t > 2, IC positive on ≥ 55% of days), 14 reversed, 168 dead.
- At t > 2 with no multiple-testing correction, about 4.3 of 190 pass by chance on each side. Eight alive is close
  to that; the fourteen reversed are the larger excess.
- No transaction costs, no turnover measured, daily rebalancing. The authors say so.
- The first version of the study (May) used prices not adjusted for splits and dividends and today's index roster
  for the whole window. Both were corrected in August–September and the post says so.

Their strict benchmark runner's own docstring states that the raw IC gate "is the dominant source of
false-positive alphas" and cites an audit in which 1 of 12 factors survived a same-universe random control.
So the repository's own evidence points the same way as this project's record of failed candidates.

## 3. Its process against ours

| Step | Vibe-Trading | This project |
|---|---|---|
| Stating the hypothesis before the test | an editable JSON record; thesis and signal definition can be replaced after a backtest; "validated" is a status the caller sets | a memo hashed into the trial log before any run; the file may never be edited |
| Counting trials | none across runs; the deflated Sharpe inside one alpha bench counts that bench's factors only | every run counted in one hash chain; gate 4 deflates by the hypothesis's whole count |
| Overfitting checks | written well, but PBO and purged cross-validation are called nowhere outside the tests; permutation, bootstrap and walk-forward run only when a config asks | gates 3–8 run on every candidate; none can be skipped |
| Holdout | reserved from training inside one walk-forward call; nothing stops a second call | opened once, on the owner's word, after an in-sample pass |
| Controls | a random control in the opt-in strict bench | mirror, placebo and random-entry controls registered with each memo |
| Data of record | Yahoo first for US equities; silent fallback between sources (the run card names the source used) | yfinance is never a record; one source per instrument, QA'd |
| Who trades | the agent may place live orders inside a mandate | Claude never places, closes or starts an order |

The 89 skills are prompt text, not tested findings. Several state as fact what this project measured and found
absent: token unlocks "consistently create short-term selling pressure" (C6, failed), liquidation clusters as
price magnets (C3, failed), ETF creations as a tradable signal (`p4_etf_flow_pressure_v1`, failed), positioning extremes
as a timing signal (`p4_cot_crowding_v1`, failed). The bull–bear committee is the agent workflow of the
12 November video (`docs/research/12`): it cannot be tested on history because the model knows what followed.

What the tool makes cheap is writing and running a backtest. That was never the constraint here — the constraint
is that honest tests fail — and cheap backtests without a trial counter are the mechanism its own
multiple-testing module warns about.

## 4. What is worth taking

Two small items for the engine, both $0 and neither touching a verdict:

1. **Lock the trial log's append.** `TrialLog.append` reads the head and then writes with no lock, which is why
   the standing rule says never to register or run while another session's `qr gates` is writing. Their ledger
   holds an exclusive file lock across the read-and-append and refuses to extend a chain that does not verify.
   Adopting both turns a rule people must remember into something the code enforces.
2. **Put the code version in each run record.** A run record carries the lake's `manifest_hash` (the data version)
   and nothing for the code. Adding the git commit and a dirty flag would have made the 12 November episode — a
   registered run on a branch without the QA fix — readable from the record itself.

*Both built on 30 November 2026, after the v3 read: `docs/20`, dated entry.*

Patterns to keep in mind, no action now:

- Their scheduled briefs end in a strictly parsed `## Verdict` block, one line per symbol, and a malformed line is
  recorded as a contract violation, not guessed at. If the weekly agent diary starts, its scored reading should
  be written the same way.
- Break-even cost reported as a measured sign-change bracket rather than an interpolated figure — a presentation
  idea for a Hypothesis Report's cost row.
- A decay state machine for a strategy already in production. Nothing is in production.

Not recommended:

- **Installing it as this project's engine or agent.** It adds no data source the lake lacks, its default sources
  break the record rule, and it has broker write paths. If the owner wants to try it as a chat toy, that is a
  separate machine or environment with no broker key in it.
- **Running the Alpha Zoo through the gates.** About 460 daily price–volume formulas built for Chinese equities;
  their authors' own test leaves 4% alive before costs; each one run here is a counted trial that raises the
  deflation bar; and the cross-sectional price families already failed gate 5 on two asset classes. There is no
  forced-party mechanism behind any of them, which is what `docs/31` §15 says a new candidate needs.

## 5. Verdict

Good software and an honest codebase, built by people who know the overfitting literature. As a source of edge
for this account it offers nothing new: no result, no data, and no idea that has not already been tested here or
that would not fail for the reasons the others did. Two of its engineering details are worth copying into the
trial log. Nothing is registered, nothing run; the 30 November read is unaffected.
