# S4 — Regime classifier validation: does the morning environment label predict which system's base rate is highest that day?
Status: **RUN 1 2026-09-03 — v0 and v10.2 routers fail the hurdle; four CI-supported conditional rules recorded; see RESULTS.md** · Registered: 2026-08-27 · Owner: operator · Trial budget: classifier v0 is ONE trial; each rule change is another

## 1. Claim
The deterministic classifier in `docs/REGIME_PLAYBOOK.md §11` assigns each trading day one of 13 environments such that the system it routes to (§11.3) has a higher next-10-bar expectancy on that day's fires than the systems it did not route to, by more than bootstrap noise.

## 2. Event definition
Daily label from the morning card (SpotGamma export archived by the desk loop; ORATS cores; ToS/derived indicator readings from `quant-research/indicators/`). For history before 2026-08-25 use the S2 GEX proxy for the gamma axis and flag those days. Fires from every ported system on the same day and universe.
Added 2026-08-27: the label set must include an explicit **"congested"** class (no trend, no volatility — Pardo's "black hole for profits", where good systems show their largest losing streaks) alongside trend-direction × volatility, so that the router can route to *nothing*; and the training window must contain at least one bull, one bear and one sideways market, restated per Pardo's six market types (bull, roaring bull, bear, panic bear, cyclic, congested) [Pardo p.67–69 (57–59), p.103 (93) → domains/backtesting-and-validation/books/pardo-evaluation-optimization.md]. Aronson's argument for tri-state (long/short/neutral) rules is the same point from the inference side [Aronson p.466–467 (450–451) → domains/backtesting-and-validation/books/aronson-part3-ch07-09.md].

## 3. Features frozen
The 25 morning-card inputs (§11.1), the assigned label, and each system's fire flag.
Added 2026-08-27 — two feature families with null distributions, frozen as v0 inputs (each later rule change that uses them is a new trial):
- **Change-point layer (structural-break tests).** (i) Chu–Stinchcombe–White CUSUM on daily log close: S_{n,t} = (y_t − y_n)/(σ̂_t√(t−n)) ~ N[0,1] under H₀, taken as the supremum over backward windows n, flagged when S_t > c_α = √(b_α + log(t−n)) with b₀.₀₅ = 4.6; (ii) SADF_t on log prices (minimum window ≈ 20–60 bars, lags 0–2), read as the three-state sign of β̂: < 0 steady/mean-reverting, ≈ 0 unit-root, > 0 explosive, with QADF/CADF as the outlier-robust versions; (iii) SMT_t at φ ∈ {0, 0.5, 1} as the holding-period-matched trend strength; sampled by the symmetric CUSUM event filter (h in daily-vol units) so a hovering threshold cannot fire twice — these replace the ADX 20/25 and tier-count phase readings, which have no critical values [AFML Ch.17 p.277–288 (250–261), Ch.2 CUSUM filter p.65–67 (38–40) → domains/backtesting-and-validation/books/afml-part2-ch11-22.md]. b₀.₀₅ = 4.6 is a Monte Carlo constant from another series; simulate the critical value on our daily equity data before trusting it (AFML open questions).
- **Chop-vs-trend axis (Chan's MR-vs-momentum tests).** Rolling ADF λ and its t-stat on (close − EMA21), Hurst H and the variance-ratio p-value on log price, the O-U half-life −log 2/λ, and the non-overlapping (look-back, hold) lag-correlation grid cells (e.g. (25,1), (60,10), (250,25)) — because the same series is mean-reverting at one horizon and trending at another, a single H or ADX cannot route a system but a grid can [Chan 2013 p.60–66 (42–48), p.152–155 (134–137) → domains/strategy-design/books/chan-2013-algorithmic-trading.md]. Candidate regime rule to test, not assume: **prior-day VIX > 35 flips sign by system** (it raised a stock buy-on-gap strategy to APR 17.2% and cut an index gap-momentum strategy to 2.6%/Sharpe 0.16), so any VIX threshold in the router must be estimated per system, which is exactly the routing-accuracy test; add "months since the last VIX peak" as a memory conditioner (multi-year MR regimes follow vol shocks) [Chan 2013 p.202 (184), p.169–171 (151–153)].

## 4. Outcomes
Per (day-label, system): 10-bar MFE/MAE and expectancy in ATR; "routing accuracy" = share of days on which the routed system's expectancy ranks first among firing systems; confusion-style table label × system.

## 5. Hurdle
Routing accuracy ≥ 1.3 × the no-information baseline (always picking the overall-best system), bootstrap CI excluding baseline; must hold in both halves of the sample. Placeholders — operator sets.
Added 2026-08-27: (1) the routing table is a parameter set with a shelf life — **re-fit it at the end of every WFA test window** and report **WFE on routing accuracy** = OOS routing accuracy ÷ IS routing accuracy, pass at ≥ 0.5 with ≥ 50% of test windows above baseline; "must hold in both halves" becomes "must hold in each of Pardo's market types present in the sample" [Pardo p.120–124 (110–114), p.156 (146) → domains/backtesting-and-validation/books/pardo-evaluation-optimization.md]. (2) Score routing as a classification with F1 (rarer environment as the positive class) and return-weighted log-loss beside accuracy [AFML p.233–234 (206–207) → domains/backtesting-and-validation/books/afml-part2-ch11-22.md]. (3) **Any regime-conditional return claim** ("system X earns more in environment Y") is computed on detrended returns or against a same-position-bias random rule inside that environment — a long-biased system "wins" in bull-labelled days by drift alone [Aronson p.39–44 (23–28) → domains/backtesting-and-validation/books/aronson-part1-ch01-04.md]. (4) Before attributing a system's failure to a regime flip, rank the explanations Aronson's way: data-mining bias first, "the market changed" last [Aronson p.278–280 (262–264) → domains/backtesting-and-validation/books/aronson-part2-ch04-06.md].

## 6. Data & code
Depends on S2 (proxy) and on ≥ 4 ported indicators; SpotGamma true labels accumulate from the desk loop.

## 7. What would kill it
Labels dominated by one environment (> 60% of days); routed system wins only because it fires most often (control: equal-N sampling); classifier rules re-tuned after seeing results (charge trials).

## 8. Holdout
Proxy era 2010–2022 train / 2023–2024 validate; true-label era opened once when ≥ 120 days exist.
Added 2026-08-27: the proxy era is run as a WFA — E = 4 years, T = 6 months, S = T, ≥ 10 rolls, routing table re-fit per roll, purged by the 10-bar outcome span and embargoed ≥ 10 bars at each edge; the 2023–2024 block is a CV-style *scenario* split, not history, and is labelled as such [AFML p.190 (163) → domains/backtesting-and-validation/books/afml-part2-ch11-22.md; Pardo p.120–124 (110–114) → domains/backtesting-and-validation/books/pardo-evaluation-optimization.md]. Each re-fit inside the WFA is a trial on the ledger [Aronson p.337–339 (321–323) → domains/backtesting-and-validation/books/aronson-part2-ch04-06.md].

---
## Run-1 scope amendment — 2026-09-03 (pre-data; written before any label→outcome table was computed)
The full registration needs ≥ 4 ported Simpler systems firing per day; none is ported yet. Run 1 tests the **index-level environment label** — the part of the morning card that decides *which family of trade* — on the SPX complex, using the S2 dealer-gamma proxy, the CBOE VIX family (VIX, VIX3M, VVIX, SKEW; 1990→), SPY bars (Massive, 2016-07→) and SPY's IV surface. Window with clean bars: **2016-07 → 2026-06** (2,500 days; the proxy exists from 2007 but bars do not — extension noted as a to-do).

**Inputs (all known at the prior close):** `gamma` = S2 regime sign and `dist_zg` (%); `vix`, `vix_ratio` = VIX/VIX3M (backwardation if > 1.0; the playbook's `contango = −1`), `vvix`, `skew`; `stack_d` = EMA8 > EMA13 > EMA21 with 13/21 rising (+1) / mirrored (−1) / else 0 on SPY; `above50` = close > SMA50; `ext_atr` = (close − EMA21)/ATR14; `zone` = EMA8 ≥ close ≥ EMA21 (or reverse); `sqz` = BB(20,2)/KC(20,1.5) < 1 on SPY, with tier 2 ≈ bbkc in [0.667, 1) (BB inside 1.5×KC but outside 1.0×KC ≡ 2σ/1.5ATR ratio in [KC1.0/KC1.5, 1)); `adx14`; `iv_pct` = `iv_pctile_1y`; `iv_rv` = `atm_iv_30d / hv_20d` (VRP proxy; `orFcst` not available); `opex_week` = week containing the third Friday; FOMC/CPI calendar not available offline (skipped; disclosed).

**Classifier v0 (index rows only, §11.2 precedence):** row 13 if `vix > 30` or `vix_ratio > 1.0`; else gamma branch: negative gamma → {row 2 if `stack_d = +1`; row 8 if `stack_d = −1`; row 7 if `stack_d = 0` and `iv_rv > 1.15`; else row 13}; positive gamma → {row 4a if `stack_d = +1` ∧ `ext_atr ≤ 2` ∧ tier-2 squeeze; row 3 if `stack_d = +1` ∧ zone ∧ no squeeze; row 1 if `stack_d = +1` ∧ `ext_atr ≤ 2`; row 9 if `stack_d = −1` (row 4b if tier-2 squeeze); row 4c if `stack_d = 0` ∧ squeeze; row 6 if `stack_d = 0` ∧ `adx14 < 20` ∧ `vix < 20`; row 7 if `stack_d = 0` ∧ (`vix` 20–30 or `iv_rv > 1.15`); else row 1/9 by stack sign with ext > 2 flagged}. Row 12 (OPEX) is an overlay, reported separately. Two comparison classifiers: **Regime Detector v10.2** rules (1 BullQuiet / 3 BullVol / 2 Neutral / 4 Bear / 5 Crisis with `crisis = vix_ratio > 1.05 or (vix ≥ 27 and vix_pctile ≥ 0.90)`, per `sources/tos-suite/README.md`) and a **learned routing table** (per walk-forward window: empirical best family per v0 row).

**Families (what a row routes to) and their measurable outcomes over the next 10 trading days, SPY, entry next open, market-adjusted where directional:** LONG-CONT (rows 1, 2, 3, 4a, 5): +1 × 10-day return; SHORT (4b, 8, 9): −1 × 10-day return; PREMIUM (4c, 6, 7, 12): 1 − realized₁₀/implied (positive when realized < implied; the short-premium P&L proxy); FADE (6, 7 alternative reading; 13's TICK-fade): −sign(prior 5-day move) × 5-day return; FLAT (13, or "congested" per Pardo): 0. Row → family map is fixed above; the "best family" on a day is the argmax of the four realized outcomes expressed in daily-SD units (each divided by `atm_iv_30d·√(h/252)` so they are comparable).

**Hurdle (fixed now, replaces §5 placeholders for run 1):** routing accuracy = share of days on which the routed family's realized outcome is the best of the four. Baseline = the family that was best most often in the in-sample window ("always pick the overall best"). v0 must beat the baseline by ≥ 5 percentage points OOS with day-block bootstrap CI excluding 0, in ≥ 60% of walk-forward test windows, and the learned table must show WFE ≥ 0.5. Label distribution kill: any single row > 60% of days. Every regime-conditional return is reported detrended (universe/SPY drift removed) or in SD units. v0 = one trial; each learned-table roll = one trial; v10.2 = one trial.

**Walk-forward:** E = 3 years, T = 6 months, S = T, from 2016-07 → 2026-06 (≈ 14 rolls); purge 10 days at each edge. 2025-01→2026-06 is inside the walk-forward (no separate holdout for run 1 — the fitted object is a 13-cell table, and the walk-forward *is* the out-of-sample discipline; disclosed).

Added 2026-09-03 — **run-2 method registered: Conditional Parameter Optimization (Chan QT Ex. 7.1), not a second rule table.** Run 1 showed neither the v0 rules nor v10.2 beats "sell premium every day" (RESULTS.md). The next attempt is Chan's CPO in the form that stays inside the QDP §5 ML boundary: label = a *ported system's own* next-period return for each candidate parameter set (never the index return); features = the S4 daily state table (S2 regime and distance to Zero Gamma, VIX, VIX/VIX3M, VVIX, SKEW, stack/slope, extension, squeeze tier, ADX, IV/RV, OPEX) plus the parameter values; model = gradient-boosted trees, regression; decision = the parameter set with the highest predicted return for the next day; trained on E, scored frozen on T inside the same WFA geometry as run 1. Prerequisites: ≥ 1 ported system with a parameter grid (S3's exit grid on the squeeze fire is the candidate), and the run-1 baseline (PREMIUM-always, +0.051 SD/day) as the hurdle. Chan's reported edge (73 % → 83 % over three OOS years on one GLD strategy) is vendor evidence and sets no expectation here [Chan QT p.138–146 → domains/strategy-design/books/chan-quantitative-trading.md]. Each CPO variant (feature set, grid, model) is a ledger trial.

**Run-2 amendment — 2026-09-04 (pre-data; audit lens D).** The CPO run registered above is **deferred**: its prerequisite (≥ 1 ported system with a parameter grid — S3's exit grid) no longer exists after `docs/PROGRAM_REVIEW_2026-09-04.md` §5 retired the indicator ports and folded S3 into System 1. **Run 2 = the 2007–2016 extension**, one trial: same v0 rows, same four families, same detrending and SD units; SPY spot before 2016-07 from the strikes-implied delta-0.5 forward (S2 Run 1; 5–95% error −0.27%/+0.36%, carried into every reported return); realized vol before 2016-07 from that spot series, disclosed as derived. Before any outcome is read: a template-(o) pass on the `sqz` column — run 1 used BB(20,2)/KC(20,1.5) SMA band math with tier 2 approximated as `bbkc ∈ [0.667, 1)`, not the Squeeze Ultra spec (L = 21, EMA-basis BB, EMA-smoothed TR; `indicators/squeeze-ultra.md` §3) — re-labelled with the `s1b2_fire.py` tier classifier; if only the `sqz` column changes, the re-read of run 1's row 4a is disclosed as a correction, not charged as a trial. Three clustered SEs (day, ISO-week, month) beside the day-block bootstrap.

---

## Amendment — 2026-09-05 · Template item (o) pass on the `sqz` column, and the row-4a correction

This executes the pre-condition the run-2 amendment (2026-09-04) set: *"Before any outcome is read: a
template-(o) pass on the `sqz` column … re-labelled with the `s1b2_fire.py` tier classifier; if only the
`sqz` column changes, the re-read of run 1's row 4a is disclosed as a correction, not charged as a trial."*
Only the `sqz` column changed. **This is a correction, not a trial; no ledger row.** No holdout was opened,
no RESULTS number was rewritten, `s4_classifier.py` is unmodified (sha `02c5d1444d0bf474`). Code:
`code/s4_row4a_recompute.py` (sha `0dd1fac3b9b2e8db`) — it imports `build_features` / `v0_row` from
`s4_classifier.py` and the tier from `s1b2_fire.per_ticker` rather than re-deriving either. Full report:
`research/CONFORMANCE_2026-09-05_S2_S4.md`.

**(o)(1) — FAIL, confirmed on all four counts.** Run 1's `bbkc15 = (2·2σ₂₀)/(2·1.5·ATR₂₀)` departs from
`indicators/squeeze-ultra.md` §3 in (a) length 20 vs 21; (b) *no Bollinger basis at all* — a width ratio is
equivalent to the spec's `Δ_k = BB_up − KC_up(k)` only if both bands share a basis, and the spec's
deliberately do not (EMA-basis BB against SMA-basis Keltner), so the discarded (EMA₂₁ − SMA₂₁) term is a
real part of the definition; (c) Keltner shift `SMA₂₀(TR)` vs `EMA₂₁(TR)`; (d) "in squeeze" as tier ≥ 2
rather than the operator ruling's tier ≥ 1 (the black dot). This is the second gap `S1b/HYPOTHESIS.md`
Amendment 2 recorded, inherited by S4 on a state variable.

**(o)(2) — PASS.** `python s4_row4a_recompute.py test-spec` → 8/8, with four negative cases: a tier-3
(orange) bar is not a tier-2 event; a tier-1 (black) bar is in squeeze but not a tier-2 event; warm-up bars
never fire; and the run-1 ratio flag *must disagree* with the spec mid tier.

**(o)(3) — rate reported; the gap is the finding.** SPY daily, 2016-07-11 → 2026-07-09 (2,513 days):
"in squeeze" **9.6% (run 1) vs 35.7% (spec)** — out by 3.7×, entirely the uncounted black dot; tier-2 flag
8.4% (212 days) vs 13.4% (333 days). Spec tier shares 0/1/2/3 = 64.3 / 18.8 / 13.4 / 3.6%. Overlap of the
two tier-2 flags: both 116, run-1 only 96, spec only 217 — **Jaccard 0.270**. Row-4a membership: 83 days
(run 1) → 127 (spec), only 57 shared.

**Row 4a, before and after.** Identical window, inputs, family definitions, subset rule and CI recipe on
both sides; only the squeeze columns differ. Statistic = conditional mean in daily-SD units over days with
all four family outcomes defined; CI = day-block bootstrap (block 10, 1,000 draws, seed 7). The BEFORE
column reproduces RESULTS run 1 on the point estimates exactly and the CIs within bootstrap noise.

| row 4a | n | LONG | PREMIUM | FADE |
|---|---|---|---|---|
| BEFORE — run 1, L = 20 SMA ratio | 63 | +0.22 [−0.04, +0.46] | **+0.22 [+0.11, +0.31]** | −0.12 |
| AFTER — Squeeze Ultra spec, L = 21 | **105** | **+0.02 [−0.30, +0.28]** | **+0.14 [−0.02, +0.27]** | −0.03 |

Three clustering units on the corrected PREMIUM cell (standing rule, item (i)): day [+0.05, +0.21] (105
clusters), week [+0.03, +0.24] (55), month [+0.02, +0.25] (36). Reported without cherry-picking: run 1's own
day-block recipe now spans zero, the cluster bootstraps do not; the "day" cluster is one observation per
cluster and so is an iid diagnostic only. **No construction restores +0.22.**

Row 1 is essentially untouched (PREMIUM +0.108 → +0.110, n 1,096 → 1,070), so playbook §11 rule (i) stands.

**What this does to the claims.** Playbook §11 rule (ii) rested on row 4a's *increment over row 1*. On spec
band math that increment is **+0.03 SD** (row 1 +0.110 vs row 4a +0.140) with a CI many times its own width.
**Rule (ii) has no measured increment over rule (i)** and should be demoted to "the coil state is not
distinguishable from the default positive-gamma bull state" rather than re-quoted at +0.14 — the days in
question already sit inside row 1's population. The "long is borderline" reading (+0.22 [−0.01, +0.45]) is
gone at +0.02 [−0.30, +0.28].

**Not repaired, inherited unchanged:** the whole-sample window and spent holdout (audit finding 1); no
family trial count, DSR, CPCV or BHY; and n = 105 is 105 *overlapping* 10-day windows over 36 months
(≈ 10–36 independent bets) — the larger n is the same decade re-partitioned, not more evidence.

**Also affected, deliberately not re-read.** Because `sqz_on` changed too, rows 3, 6, 7, 14 and 15 change
membership (68 days leave rows 6 and 7 for row 15). Re-reading their outcomes would be new measurement, not
a correction, so it is not done here — but **their published numbers are now provisional**, computed on the
same non-conformant column, pending a registered re-read.
