# Quant Desk Program — from Simpler indicators to an autonomous options system

*2026-08-26. Companion to `PLATFORM_MAP.md` (what the tools are) and `domains/technical-systems/simpler/ATLAS.md` (what the systems are). This document is the build plan. Every gate value, sizing number, and go-live decision in it is a placeholder for the operator to set — the knowledge base proposes, it never decides.*

## 0. Where you are now (what exists as of this document)

| Asset | State |
|---|---|
| Knowledge base (`quant-brain/`) | 27 clean-room indicator specs (0 verification errors), 18 course distillations, the Atlas, SpotGamma/ORATS/TrendSpider skills, ORATS 752-field catalog, Squeeze Intel schema + 21-issue analysis, 9 textbooks inventoried (not yet distilled) |
| Data you can reach today | thinkorswim (charts, no API); TrendSpider (charts, scripts, backtester, ICE data); SpotGamma (daily 5,020-symbol Export, Copy-All levels, ToS study file, HIRO/TRACE screens); ORATS Dashboard Basic (Custom Backtester EOD+intraday with CSV signal upload, Otto 30 msgs, Stock/Option Scanner) — **no Data API token on this login**; Massive API (OHLCV, options chains, fundamentals — skill synced); OptionsRR lake (ORATS SMV history, AWS token) |
| Existing discipline | OptionsRR charter: pre-registration, trial ledger, DSR/BH-FDR, embargoed OOS, cemetery, LOCK-029 broker allowlist, LLM boundary (LLM never sets gates/sizing) |
| Your trading | Discretionary on ToS: Squeeze Ultra + Simpler tools; Squeeze Intel nightly |

## 1. The four layers

```
Layer 4  AUTONOMOUS SYSTEM   scheduled agent → signals → risk gates → broker (paper first) → journal
Layer 3  SYSTEM DESIGN       hypotheses → pre-registered experiments → validated rules → deployable spec
Layer 2  RESEARCH ENGINE     data lake (OHLCV + ORATS + SpotGamma + SI) → indicator library → backtester → evals
Layer 1  THE DESK            ToS + SpotGamma + ORATS daily loop for discretionary trading (today)
Layer 0  KNOWLEDGE BASE      quant-brain: specs, atlas, skills, textbooks, evals (done / ongoing)
```
Each layer only consumes what the layer below has *verified*. The desk uses base rates the research engine measured; the system design only promotes rules that survived the engine; the autonomous system only runs specs the design layer ratified. Nothing goes up a layer on a vendor's claim.

## 2. Layer 1 — The desk (start Monday)

**Screen layout (ToS):** (a) daily + 195m + 78m of the name with Squeeze Ultra, 8/13/21 EMAs, ATR(14), SpotGamma levels study (re-pasted daily) and the Hedge Wall / Call Wall / Put Wall drawn; (b) SPX/ES with the SpotGamma index ladder (Vol Trigger, Zero Gamma, Combos); (c) internals panel ($TICK 5-SMA of 5-min, $ADD, VIX/VX) with Key Time Markers at 8:45/9:20/9:40/10:30/2:20/2:40 CT; (d) browser: SpotGamma HIRO + TRACE, ORATS Ticker Analysis, Squeeze Intel JSON viewer.

**Daily loop** (full checklist: `skills/spotgamma/references/workflow-daily.md`):
1. 6:00–8:00 CT — SpotGamma Founder's AM note; Copy-All index levels; note overnight *shifts*; classify regime (spot vs Zero Gamma / VT; stock vs Hedge Wall); paste ToS study. Export Equity Hub table (one click) into `data/spotgamma/YYYY-MM-DD.csv`.
2. Candidates — Squeeze Intel picks (A/B+ only, `er_days > 14`, `pc_vol < 1`) ∪ Simpler scanner ideal squeezes ∪ TrendSpider scan of your own Ultra port. Keep names whose daily squeeze is mid-tier with the ideal EMA stack — the code definition, not the chart's colour.
3. Pricing — ORATS Ticker Analysis (or Otto): `iv30d/orFcst20d`, `exErnIv30d`, `contango`, `slopepctile`, `impliedEarningsMove` vs `ernMv1..4`. Cheap IV (ratio < 0.9) → long call / call debit spread; rich (> 1.15) → put credit spread or wait. Expected move = `exErnIv × √(DTE/252) × price` sets target/stop distances.
4. Entry — only on a level *and* a HIRO reversal (never the level alone); ignore MID-side flow; 0DTE-driven HIRO is unstable. Ladder GTC limits into the 8/13/21 zone; Squeeze Intel's own limits sit 3.8% below the close on average — that discount is worth copying.
5. Management — ⅓ at 1.5 ATR, ⅓ at 2.5 ATR or 1.618 extension, rest on momentum warning; 2-minute ATR(9, ×2.9, EMA-modified) trail for intraday; hard invalidation = wall break or Hedge Wall rolling lower; exit before any earnings binary (Squeeze Intel forces F at `er_days ≤ 2`).
6. 3:40 CT — `/debrief` style journal: plan vs reality per trade, grade plan adherence not P&L, one thing for tomorrow. Append to `journal/YYYY-MM-DD.md`. This journal is Layer 2 data.

**Rules imported from the courses that the evidence supports (revised 2026-09-04 — see `PROGRAM_REVIEW_2026-09-04.md` §1):** ~~trade only ideal squeezes~~ — the ideal squeeze has no directional edge (S1b-v2, S2(B)-v2); the desk's default trade is short defined-risk premium in positive gamma, the squeeze state a confirming filter only; don't chase a fire you weren't positioned for (Squeeze Intel removes `squeeze_fired_unfilled` names); size ≤ 2% risk per trade (MTTU) — the 5%/trade in some decks is a contradiction flagged in the Atlas; take partials.

## 3. Layer 2 — Research engine (weeks 1–6)

**Repository:** `quant-research/` (Python 3.12, uv, pandas/polars, numpy, statsmodels, vectorbt or a small custom event backtester, pytest). Separate from `optionsrr/` (whose charter forbids LLM-authored research on its path) and from `quant-brain/` (knowledge only). Layout:
```
data/      raw/{massive,orats,spotgamma,squeeze_intel,trendspider_exports}  curated/  (parquet, immutable, dated)
indicators/  one module per Simpler spec: squeeze_ultra.py, big3.py, true_momentum.py, hilo_elite.py, rotation.py, quantpivots.py, vscore.py ... each with tests against hand-computed fixtures
events/    signal → event table (symbol, ts, tf, features at ts, no future columns)
backtest/  event-study (MFE/MAE/hit-rate by ATR), price strategies, options overlay via ORATS marks
research/  one folder per pre-registered experiment: HYPOTHESIS.md → RESULTS.md (never edited, only appended)
evals/     question bank for the knowledge base + regression tests for indicators
```
**Data plan.** (1) OHLCV: Massive API daily + 1-min for the 550 Simpler-scanner names + index ETFs, 2010→. (2) Options: until the ORATS token question is settled, use ORATS Dashboard exports and the OptionsRR lake for EOD cores/strikes; when the Data API is on this login, `orats` CLI pulls `hist-eod-cores`, `hist-eod-strikes`, `hist-eod-hvs`, `hist-eod-earnings`. (3) SpotGamma: daily Equity Hub CSV from the desk loop (history starts the day you start; no backfill exists). (4) Squeeze Intel: `sources/squeeze-intel/raw/` nightly. (5) TrendSpider: scan exports and Strategy Tester trade logs as CSV.

**Indicator library build order** (from the Atlas reproducibility matrix): Squeeze Ultra (spec decoded; ideal = tier 2 + EMA stack) → Squeeze Stats (the measurement tool) → Big 3 (KC 1.75, MACD 24/52/9, score ±15) → True Momentum Score (full ladders in spec) → HiLo Elite (90-constant ladder) → Rotation (histogram slots; note repaint) → QuantPivots (H1/L1/H2/L2, averaging period 10) → VScore/VWAP → Top Hat/RAF/Darvas. Each port ships with: fixture test vs thinkorswim screenshots on 3 symbols, a repaint audit (Atlas §6), and the TrendSpider port (`skills/trendspider`).

**First experiments (the Atlas §8 tier-1 list, pre-registered):** H1 ideal vs non-ideal squeeze forward MFE in ATR; H3 bars-to-histogram-inflection distribution vs "8–10 bars"; H4 fire-direction base rate vs histogram sign; H6 A+ score 14 vs 15; H8 Squeeze Intel grade → 5/10/20-day return and whether `pc_vol` alone matches it; H9 fill rate of SI limits; H12 rotation repaint cost. Each is an event study, not a P&L backtest — base rates first. Statistics: block bootstrap CIs, Deflated Sharpe where a Sharpe is reported, BH-FDR across the batch, ticker-grouped CV for anything fitted (the Squeeze Intel report already showed grouped-CV R² dropping 0.74 → 0.53 — that pattern will recur).

**ORATS as the options oracle:** for every price event with a validated base rate, upload the event CSV to the ORATS Custom Backtester (intraday engine, 30-DTE Δ40/Δ20 call debit spread and 30-DTE PCS as the two taught structures) and download the trade log. Same signals, independent implementation, their slippage model (75%→53% of width) — a cross-engine check, never statistical confirmation (same SMV data).

**Signal research from scratch** — the method, the six signal families ranked by data uniqueness, and entries/exits as research objects — is its own chapter: `docs/SIGNAL_RESEARCH.md`, with pre-registered experiments S1–S3 in `research/`.

## 4. Layer 3 — System design as a professional (weeks 4–12)

A "complete trading system" here means a written spec with: universe and data; signal definition (code-level, look-ahead-free); regime filter (SpotGamma gamma sign / VT, VIX term structure); pricing filter (ORATS `iv30d/orFcst20d`, `exErnIv`, earnings exclusion); structure and strike rules; sizing (fractional Kelly on the measured edge, capped — Chan: f = m/s² from the system's own return series is an *upper bound*, trade ≤ half-Kelly because estimation error is asymmetric, compute it per system so losers "wither and die quickly", and confirm the leverage by Monte Carlo on moment-matched returns because max drawdown is not linear in f [Chan 2013 p.190–196 (172–178), p.206 (188) → domains/strategy-design/books/chan-2013-algorithmic-trading.md]); exits (ATR partials, time stop, invalidation); portfolio rules (slot cap, correlation cap, sector cap — Squeeze Intel's 10-slot / 5-day-TTL rules are a reasonable starting shape); monitoring (drift tests — concretely Pardo's written **test profile**: the 15 statistics in §5 below, computed on the walk-forward OOS windows, with the live trade profile compared against it [Pardo p.162–163 (152–153) → domains/backtesting-and-validation/books/pardo-evaluation-optimization.md]); and the pre-registered numbers it must beat out of sample.

Three candidate systems, in order of evidence available:
1. **Ideal-Squeeze Momentum (equity + call debit spread).** Signal: Ultra ideal bull on daily with weekly ≥ tier 1; regime: stock above Hedge Wall and index above VT; pricing: `iv30d/orFcst20d < 1.0`, `er_days > 21`; structure: 30–45 DTE Δ40/Δ20 CDS or shares; exits: 1.5/2.5 ATR partials, 2-close-below-EMA21 stop. Everything here has a base rate in the tier-1 experiments.
2. **Gamma-Regime Premium (SPX PCS / iron condor).** Signal: none — it is a regime-and-pricing system: positive gamma (spot above Zero Gamma and VT), `contango > 0`, VRP positive (`iv30d/orHv20d > 1.1`); structure: PCS short strike at/below Put Wall, IC inside Call/Put Walls, 30–45 DTE; exits: 50% of credit or Vol Trigger breach; skip OPEX week. Textbook grounding: Sinclair/Natenberg on VRP; academic on gamma regimes.
3. **Squeeze-Intel-Follower (paper only, evaluation system).** Trade the A/B+ picks with their published limits and stops; purpose is to measure the vendor's real base rate at your fills — the Squeeze Intel ledger says 75% stock / 53% options win rate on small n; your log becomes the audit.

**Textbook program feeding this layer** (ingest order): AFML ch. 3–4 (labeling, sample weights), ch. 7–8 (purged CV, feature importance), ch. 10–11 (bet sizing, backtest dangers), ch. 14 (DSR); Chan 2013 ch. 2–4 (backtesting pitfalls, mean reversion vs momentum); Pardo (walk-forward); Aronson ch. 6 (data-mining bias); Natenberg ch. 7–9, 11–12 (vol, spreads, greeks); MLAM §4 (ONC), §6 (feature importance), §8 (backtest overfitting). Each chapter → `domains/*/NOTES.md` with provenance, plus 5 eval questions.

## 5. Layer 4 — Autonomous system (weeks 8+, gated)

The autonomy ladder from the AI workshops is the right one and matches OptionsRR's charter: **read-only → notify → journal → paper-execute → live with hard gates.** Never skip a rung; each rung is graded on plan adherence, not P&L. **Rung length (textbook check 2026-09-03):** the paper-execute rung ends when (i) the ATS's paper trades reconcile line-by-line with the backtest's theoretical trades on the same dates, differences explained only by modeled costs and expected delay, and (ii) the operational timing (data pull, order transmission) is proven; it does *not* end on a P&L test, because the out-of-sample length needed to confirm a Sharpe is the Bailey–López de Prado minimum — 174 daily observations at backtest Sharpe ≥ 2, 681 at Sharpe 1 — and "data-snooping bias can usually be discovered only when you have actually started trading the system with a small amount of capital" [Chan QT p.61, 103–104 → domains/strategy-design/books/chan-quantitative-trading.md]. So the ladder is paper (bugs, timing) → **small live** (snooping, at a size whose worst historical day is tolerable) → Kelly-scaled size; the old "≥ 4 weeks" is retired as a floor, not a gate.

**Architecture (all deterministic code; the LLM is out of the trade loop):**
```
06:30  ingest      SpotGamma export (browser task you approve) · ORATS cores (API) · SI JSON · Massive bars
07:00  compute     indicators → events → regime → pricing filters → candidate list with per-name base rate
07:30  risk gates  slot cap, sector cap, correlation cap, earnings exclusion, VIX/VT regime switch, daily loss limit, max notional — YAML config, operator-set numbers only
07:45  orders      paper broker first (ORATS autotrade paper / TrendSpider bot webhook → paper), then a real broker API under LOCK-029 allowlist (Schwab Trader API for the ToS account; IBKR as alternative) — never a browser-driven ToS click
15:40  manage      ATR partials, stops, time stops from the spec; no discretionary override without a journal entry
16:30  journal     fills, plan-vs-reality, drift metrics; append-only; weekly DSR/rolling-window monitoring vs pre-registered bands
                   (bands = Pardo's 50–150% tolerance on each of the 15 profile statistics, see Kill switches below)
```
The LLM's roles: morning brief (full analysis, zero verdicts), anomaly explanation, journal synthesis, research assistant. Not: gate values, sizing, order placement.

**Kill switches (operator-set):** daily loss, consecutive-loss count, drawdown from peak, data-staleness (ORATS `updatedAt`, SpotGamma export age), regime flip mid-day (VT breach), any fill outside the expected-slippage band.

*Definitions filled 2026-08-27 from Pardo Ch. 9–10 (the numbers are his; the operator sets the multiplier and confirms each):*
- **System stop-loss (drawdown from peak)** = 2–3 × the *walk-forward OOS* maximum equity drawdown (2 typical, 3 "many professional traders"), **scaled by volatility**: tested DD × (current average daily range ÷ tested average daily range), so a doubling of ATR doubles the allowed drawdown before the system is judged broken. Required capital = margin + system stop-loss; never the in-sample drawdown, which is biased low because large-drawdown candidates were rejected during optimization [Pardo p.123–124 (113–114), p.159–161 (149–151) → domains/backtesting-and-validation/books/pardo-evaluation-optimization.md]. Worked: test DD $5,000 → stop $10,000–$15,000; at 6-point daily range vs 4 tested, a $4,000 test DD becomes $6,000.
- **Consecutive-loss suspend** = suspend when the live losing run exceeds the test maximum losing run + 1 SD *in dollars* **and** the test run length + 1 SD *in trade count*, volatility-adjusted (7 straight losses for $8,000 against a test profile of $4,000 in 3 trades, SD $2,000 and 2 trades → suspend; 3 losses for $8,000 at double volatility → "may be all right", wins and losses should both scale) [Pardo p.163–164 (153–154)].
- **Profile-drift alert** = the live trade profile is compared with the written test profile on **15 statistics** — annualized profit; trades/yr; % wins; largest win; average win; length of average win; largest loss; average loss; length of average loss; average winning run; largest winning run; average losing run; largest losing run; maximum equity drawdown; maximum equity run-up (runs described by P&L, count and duration) — and any statistic **below 50% or above 150%** of its test value, win or loss column, must be explained in the journal or the system is stopped; windfall profits are a volatility warning, not a validation ("larger than expected profits are usually a result of growing volatility, and the flip side of rising volatility is often larger losses") [Pardo p.36–38 (26–28), p.162–167 (152–157)]. Track live P&L ÷ latest in-sample annualized P&L against the WFA's WFE as the running efficiency [Pardo p.147 (137)].
- **"Falling apart" is defined before the first trade** — the test profile and the system stop-loss are written into the spec at pre-registration, never inferred from the live run [Pardo p.162 (152)]; and "standing aside" in a contracted, low-volatility market is legitimate even when the system is on-profile [Pardo p.158–159 (148–149)].
- **Paper-vs-backtest reconciliation** is the first kill switch and runs every day at every rung: the ATS's trades are diffed against the backtest program's theoretical trades for the same dates; any unexplained difference halts promotion and is logged as software risk, ahead of any P&L judgement [Chan QT p.103–105, 125 → domains/strategy-design/books/chan-quantitative-trading.md]. Live-vs-backtest divergence is then diagnosed in Chan's order — bugs, trade mismatch, costs, illiquid names, data-snooping (strip rules; if the backtest collapses, retire), regime shift — before "bad luck" is allowed as an explanation.
- **Per-system leverage** = min(half-Kelly on the trailing six-month return series, tolerable one-day equity drawdown ÷ the system's worst historical one-day loss, the capital rule in REGIME_PLAYBOOK §8), re-applied daily so a losing day shrinks the book the same day and a decaying system's leverage falls to zero without a discrete abandon decision [Chan QT p.111, 119–124 → domains/strategy-design/books/chan-quantitative-trading.md].
- **Portfolio-level drawdown limit** is implemented as **CPPI**, not as a scaled-down Kelly: trade a fraction D of equity at the system's Kelly leverage, keep 1 − D in cash, reset the sub-account only at new high-water marks; drawdown is capped below D by construction and the wind-down of a losing system is "graceful, principled"; single-strategy sub-accounts, and it cannot protect through gaps (buy OTM options ahead of expected closures) [Chan 2013 p.198–200 (180–182) → domains/strategy-design/books/chan-2013-algorithmic-trading.md]. Per-trade stops on mean-reversion systems sit *outside* the backtest's worst intraday drawdown (they only earn their keep in a regime change); on momentum systems the reversed signal is the stop [Chan 2013 p.200–202 (182–184)].

**Allocation across systems (autonomous layer):** capital across the system cards is split by **HRP** (tree-cluster the systems' bet-frequency P&L correlation with d = √(½(1 − ρ)), quasi-diagonalize, recursive bisection by inverse cluster variance — no covariance inversion, which needs ≥ ½N(N+1) IID observations we will not have) or by **NCO** (denoise the covariance, ONC-cluster, optimize within clusters then across the near-diagonal reduced covariance); Markowitz/CLA is excluded because its instability is structural when systems are correlated — "precisely the case when we don't need it". The same ONC clustering says how many genuinely different systems the card list holds (likely far fewer than 23), and "at most one position per cluster" replaces the sector/theme heuristics [AFML Ch.16 p.248–272 (221–245) → domains/backtesting-and-validation/books/afml-part2-ch11-22.md; MLAM Ch.4 p.58–70 (52–64), Ch.7 p.98–110 (92–104) → domains/portfolio-and-ml/books/mlam-2020.md]. Within a system, size from the meta-label probability (m = 2Z[z] − 1, averaged over concurrently active bets, discretised) with the 2% rule as the m = 1 cap [AFML p.168–174 (141–147) → domains/backtesting-and-validation/books/afml-part1-ch01-10.md].

## 6. Ninety-day sequence — **superseded 2026-09-04 by `docs/PROGRAM_REVIEW_2026-09-04.md` §5**; kept as the original plan

| Weeks | Deliverable |
|---|---|
| 1 | Desk running with the daily loop; SpotGamma export + SI JSON archived daily; `quant-research` repo scaffolded; Squeeze Ultra + Stats ported to Python with fixture tests |
| 2–3 | Massive OHLCV lake for the scanner universe; event tables for Ultra/Big3; experiments H1, H3, H4, H6 run and written up |
| 4–5 | ORATS token resolved; H8/H9 on Squeeze Intel with 40+ issues; first CSV-signal run in the ORATS backtester; AFML ch. 3–4, 7–8 distilled |
| 6–8 | System 1 spec pre-registered; walk-forward + purged-CV results; TrendSpider port live as your own scan; System 2 regime study with your SpotGamma history (≈40 days by then) |
| 9–10 | Read-only autonomous brief running on a schedule; risk-gate YAML drafted by you; paper broker connected |
| 11–12 | Paper-execute System 1 with full journal; review against pre-registered bands; decide on live (or not) |

## 7. Decisions only you can make
1. Which ORATS login carries the Data API (or buy Delayed on this one).
2. Broker for Layer 4 (Schwab Trader API vs IBKR) and whether ToS stays display-only.
3. Risk numbers: per-trade risk %, slot cap, daily loss, drawdown kill — all placeholders until you set them (the §5 kill-switch definitions give the *form* — 2–3× OOS max DD vol-scaled, losing run > test + 1 SD, 50–150% profile band, CPPI fraction D, ≤ half-Kelly — the multipliers and D are yours).
4. Universe: Simpler's 550 names vs S&P 500 + liquid ETFs.
5. How much of the textbook program precedes system design (recommend AFML + Chan before pre-registering System 1).

**Decided 2026-09-03 — data freeze.** No further vendor data purchases (ORATS strikes/SMV, and by extension the lake's currency) until the system proves it works; the lake edge stays at **2026-06-24** for strikes/IV and 2026-07-03 for Massive bars. Consequences: (a) every S-file's final holdout is the block 2025-01 -> 2026-06, opened once; (b) S2 part (A) and any forward test that needs post-June chain data are parked (`sources/data-lake/ORATS_MIRROR_TOPUP.md` stays as the runbook for the day data is bought); (c) forward evidence after the freeze comes from things that cost nothing - thinkorswim paper trading on live quotes, the nightly Squeeze Intel archive (its `spot` field is a free price series for the SI names), and free daily bars if a rule needs them (never a vendor API). "**Proves it works**" is defined here so it is a gate and not a feeling: a pre-registered S-file whose rule (1) clears its hurdle on the untouched holdout with WFE >= 0.5 and DSR >= 0.95 at the ledger's trial count, (2) then runs on the paper rung with the ATS-vs-backtest reconciliation clean, and (3) then shows a small-live record long enough for the Bailey minimum at its observed Sharpe (174 daily observations at Sharpe >= 2; 681 at Sharpe 1) [Chan QT p.61, 103-104 -> domains/strategy-design/books/chan-quantitative-trading.md]. Data is bought at step (3), when a current lake is needed to keep the rule's inputs fresh - not before.
