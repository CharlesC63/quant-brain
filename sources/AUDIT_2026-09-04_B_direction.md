# Program audit 2026-09-04 — Lens B: direction and feasibility

*Adversarial. Question: is "System 1 = gamma-regime-conditioned index premium selling on daily bars, then Family D pre-earnings term structure" the right direction for this retail desk? Every number is from a cited file. Where I computed a number myself it is from `research/S4-regime-classifier/s4_daily_labels.csv` (the S4 daily table, 2,372 labelled days 2016-07-11 → 2026-06-24), the formula is stated, and it carries no clustered SE. Nothing here sets a gate value.*

---

## 1. Verdict

The plan takes the one sleeve its own feasibility document calls **"ballast, not a profit centre"** (`docs/HORIZON_AND_FEASIBILITY.md` §2, `[RQT]`), assigns it the target the operator's document reserves for a *core* sleeve (net Sharpe 0.5–0.9), makes it the only system, and writes a proof gate (DSR ≥ 0.95, then a clean paper reconciliation on a label the backtest never used) that cannot be passed at the Sharpe the plan itself expects. Meanwhile the class the operator's own research names as **"the core"** — cross-sectional single-name options anomalies at monthly rebalance — is absent from the plan's family table, although the frozen lake (1,975 names, `iv_surface` and strikes 2007→, bars 2016→) is the desk's best-suited asset for exactly that study. The gamma label is real and worth keeping as a *gate*; but on the desk's own S4 table its lift to premium selling is measured in a scale-free ratio, not P&L, the plan's full entry conjunction erases most of it, and the label gave no warning of the two worst premium-selling windows in the sample (Jan 2018, Feb 2020 — both positive-gamma entries). Direction is wrong in emphasis, not in kind: demote System 1 to a two-day benchmark and a ballast allocation, promote the cross-sectional single-name line to System 1, and keep Family D only once an earnings calendar exists inside the freeze.

---

## 2. Ranked findings

### F1 — DECISIVE. The proof gate is unreachable at the plan's own expected Sharpe (sister audit F09, repeated).

**Plan.** `PROGRAM_REVIEW` §3: "honest target … net Sharpe of 0.5–0.9 at the 50% fill rung." QDP §7: "proves it works" = (1) holdout cleared "with WFE ≥ 0.5 and DSR ≥ 0.95 at the ledger's trial count", (2) clean paper reconciliation, (3) small-live to the Bailey minimum. The review flags (3) as unpassable and proposes an amendment; it does not examine (1).

**Evidence.** `HORIZON` §2: a true Sharpe of 1.0 needs "~5.1 years … under normality, and ~9.8 years with skew −1 and kurtosis 6 — which describes most option-selling." Required length scales with 1/SR²: at SR 0.7, ≈ 10 / ≈ 20 years; at SR 0.5, ≈ 20 / ≈ 39 years. The lake is ≈ 19.5 years; the once-opened holdout (2025-01 → 2026-06, QDP §7(a)) is 1.5 years, where t ≈ 0.7·√1.5 ≈ 0.86 at N = 1 — DSR 0.95 is arithmetically out of reach before any trial deflation. Template (j): such a study "cannot pass and says so up front"; `HORIZON` §4.3: "an underpowered read is reported UNDERPOWERED, never folded into a FAIL."

**Why it matters / change.** Weeks 3–6 produce a number that, if it lands inside the plan's own band, fails the gate by construction and will be read as evidence against the strategy — the F09 mis-adjudication. Write the reachability line at registration (n and N needed for DSR ≥ 0.95 at SR 0.7 with the S4-measured skew/kurtosis); if unavailable, restate (1) as a profile test (WFE ≥ 0.5, three-rung sign survival, Pardo bands) with DSR reported as a running number with its power.

### F2 — DECISIVE. The gamma lift is a scale-free ratio, not a P&L; the plan's full conjunction erases most of it; the label does not see the tail.

**Plan.** §3: "evidence behind every component: the regime (S2), the trade family (S4 rows 1, 4a, BullVol), the pricing filter (VRP inside every IV quintile)"; entry = positive gamma ∧ `contango > 0` ∧ IV/RV₂₀ > 1.1 ∧ not OPEX.

**Evidence.** (i) S4's PREMIUM outcome is `1 − fwd_rv10 / atm_iv_30d` (`code/s4_classifier.py:91`): dimensionless, blind to the IV level. (ii) From the S4 table: mean out_PREMIUM all days **+0.069** (SD 0.448); positive gamma **+0.114** (SD 0.418); negative **−0.009**. Positive ∧ IV/RV > 1.1: **+0.087**; the plan's full conjunction: **+0.084** (SD 0.468, n = 676), tail P(realized > 1.5× implied) **0.099 vs 0.065** for positive gamma alone. Within positive gamma, mean by IV/RV bucket (<0.9 … >1.5) = 0.125 / 0.134 / 0.145 / 0.140 / 0.092 / **0.024** — the pricing filter selects into the buckets where the premium is thinnest. By year the conjunction is negative in 2018 (**−0.303** vs −0.160 unconditional), 2022, 2024, 2026. (iii) The twelve worst positive-gamma days are **2020-02-14 → 02-21** (VIX 13.7–17.1, IV/RV 0.82–1.07) and **2018-01-23 → 02-01** (VIX 11.1–14.8, IV/RV 1.30–1.52): Volmageddon passes every System 1 filter. The label flips *after* the move (S2 A′: Feb 2018 91% negative, Feb–Apr 2020 92%) — the gate removes the aftermath, not the event. (iv) A P&L-shaped check, (VIX² − RV₁₀²)·10/252 exposure-weighted with zeros outside the state: annualized mean/SD ≈ **−0.3 to −0.4** unconditional (2018/2020 dominate), **+0.3 to +0.46** positive-gamma-only, **−0.18 to +0.27** for the plan's conjunction (calendar-month +0.02). Limits: 30-day index implied vs 10-day SPY realized, unlimited-loss variance not a defined-risk spread — but the sign pattern is the point. (v) "VRP inside every IV quintile" misreads S2 A′, which says the *gamma separation* holds "within every SPY implied-vol quintile **but the lowest**" — evidence for the label, not the IV/RV filter, and absent in the low-IV state the desk is in now (`[OTTO]` 2026-08-25: SPY ex-earnings IV 12.83 vs forecast 13.41, 19th percentile, "not a big premium-selling regime").

**Arithmetic (probe 1).** PUT Sharpe 0.46 since 2007 / 0.52 over 2006–2015; traded SPX puts' IR +0.09 after May 2012 (`HORIZON` §2). Largest defensible lift from the label alone on the S4 table: ×1.4–1.5 (every-10th-day subsamples 0.59–0.90 → 1.03–1.23; calendar-month exposure-weighted 0.84 → 1.26) → 0.65–0.78 gross. With the plan's pricing filter the lift falls to ≈ ×1.15 → 0.53–0.60 gross. The operator's 40–50% haircut (`[RQT §"Recommendations"]`) → **0.3–0.45 net**: below the target band, at the level the horizon doc calls ballast — and optimistic, because the ratio measure flatters the label (iv). **Change.** Before a four-week study, run a two-day benchmark: 30–45 DTE SPX put spread ladder 2007→2026 at three rungs, unconditional vs gated vs full conjunction, in dollars. If the gated 50%-rung Sharpe is not ≥ 1.3× unconditional, System 1 is ballast, sized as such.

### F3 — DECISIVE. The operator's own "core" — cross-sectional single-name anomalies, monthly — is missing, and the frozen lake supports it best.

**Plan.** §2 families A–F contain no cross-sectional single-name study; Family A (IV vs HV) was tested only as a squeeze direction/expansion signal (S1) and closed; weeks 3–6 go to the index sleeve.

**Evidence.** `[RQT §"Recommendations"]`, the operator's words: "**The core should be cross-sectional single-name anomalies (IV−HV, term-structure slope, idiosyncratic volatility, profitability) traded as delta-hedged or spread structures at monthly rebalance** … Index premium selling at 30–60 DTE serves as ballast … not as the profit center." `HORIZON` §2: HV−IV straddles 22.5%/mo gross → 7.5%/mo at full spread (Goyal & Saretto); delta-hedged predictor spreads, 9 of 10 survive full spread (Cao et al.); ML ensemble 1.28 → 0.50 at 50% spread (Bali et al.). Lake: `iv_surface` carries `atm_iv_30d/60d/90d`, `term_slope_30_90`, `skew_30d`, `iv_rv_gap_30d`; `underlying_features` carries `hv_20d/60d`, `idio_vol_21d`, `dollar_vol_pctile_21d`; strikes with `{call,put}{Bid,Ask}Price` 2007→ (`LAKE_ACCESS.md`; `skills/orats/references/fields.md`). S1 already built the panel: 4.53M ticker-days, 1,975 names, universe VRP 0.835 / 0.882 by block. Chan's capacity niche (`[RQT]` Ch. 8) — the only *structural* retail edge the doc identifies — lives in the cross-section, not in SPX.

**Cost.** One registration; 3–4 predictor trials; delta-hedged ATM straddles or verticals at the rollover, three rungs; ≈115 monthly rebalances 2016-07 → 2025-12 give ≈115 month-clusters — a far better inference shape than S4's 13 half-year windows. Compute ≈ S1's (≈ $0.10 Athena). Honest expectation: 35% post-publication decay on a window that is out-of-sample for every paper cited; 0.3–0.6 net per sleeve — System 1's band, but uncorrelated and diversifiable across names. Caveats to carry: c = 16–17% of premium makes the 50%-rung sign the whole result; a 20-name book needs more margin than one SPX spread and the KB does not hold the account size (QDP §7). **Change.** Register this as System 1 in weeks 3–6; the index sleeve becomes the F2 benchmark.

### F4 — MATERIAL. The paper rung runs on a label the backtest never used; the first kill switch cannot be clean.

**Plan.** §3: paper runs on "SpotGamma's live Zero Gamma"; proxy agreement "accumulated for free from the Squeeze Intel archive's `gamma_flip` field … a weaker test." QDP §5: reconciliation is "the first kill switch … any unexplained difference halts promotion."

**Evidence.** `S2/HYPOTHESIS.md` §5, pre-registered: "(A) 80% / 60% … **if unmet, stop — the proxy is not a substitute**." (A) never ran; the only ground truth is 274 ticker-days for **117 single names** plus "the SPX levels of 2026-08-25" (`S2/RESULTS.md`). `gamma_flip` is a single-name field (`squeeze-intel/SCHEMA.md`, `[UNVERIFIED]`); it accumulates nothing about the SPX label System 1 trades on. Every proxy/SpotGamma disagreement day is a trade mismatch the rule cannot attribute to "modeled costs and expected delay" — step (2) is unreachable as written, F09 in a second form. **Change.** Say so, and choose: a free daily OI source that lets the proxy run live (§4 Q2), or restate the paper reconciliation as "label-agreement days only" with the disagreement rate as its own kill switch.

### F5 — MATERIAL. Family D cannot be built inside the freeze, and the plan conflates two opposite trades.

**Plan.** §2: "the panel already carries `implied_event_move` and `event_kink_days` on 1,975 names since 2016 … literature-backed; cheap."

**Evidence.** `S1/HYPOTHESIS.md` Amendment 1a: "`event_kink_days` is non-null on 25% of ticker-days with a median implied move of 4% — **it flags any term-structure kink, not earnings** … The OptionsRR earnings table is not in the lake." The ORATS `cores` fields the family was designed on (`impliedEarningsMove`, `ernMv1–12`, `fcstErnEffct/impliedIee`) are "not in the lake (lost with the old bucket)." No announcement dates or times exist in the frozen data; a field non-null on 25% of ticker-days is roughly six times an earnings-window frequency and cannot substitute. On direction: the survivor in `HORIZON` §2 is Gao, Xing & Zhang's **long** straddle, 4–10 DTE, held 3–5 days pre-announcement (21–50 DTE negative); the desk's own ORATS stub H-U6 (`UNIVERSITY_100_200.md` §7) is a **short** straddle T−1 → T+1. ORATS supplies the measurement, not a direction: LULU history 11.698% *above* implied 10.93% (straddle looked cheap), the payoff logic "a tautology stated as a finding; no hit-rate given" (`[univ-202]`), Otto's template "earnings this week → straddle/iron condor" — either side. `[RQT]`: retail earnings losses 5–14% of position value; single-name c = 16%, h* ≈ 64 days at k = 0.20 — a 3–5-day hold survives only if k is several times that. **Change.** Family D needs a free earnings-date history (§4 Q3), one named trade with its sign, and its own Carver line at c = 16%. Until then it is blocked, not cheap.

### F6 — MATERIAL. The iron condor is in System 1 against the operator's own gate; the PCS has no payout algebra.

`[RQT §"Recommendations"]`: "Iron condors should be gated behind a demonstrated per-trade edge of k ≥ 0.40 or dropped"; `HORIZON` §1b: SPY IC c = 13%, h* ≈ 169 days, net SR "never above ≈ 0.18." The plan's structure list includes "an IC inside the wall analogues." For the PCS, `[OTTO]`'s rank-1 SPY put spread (POP 88.5%) needed a 90.0% win rate to break even; `HORIZON` §3b's rule is EV arithmetic "*before* the structure is considered"; `TEXTBOOK_DOCTRINE` §2b: "a 2-SD credit spread … carries the least edge per unit of tail risk whatever its win rate [N2 Ch. 10]." A short strike "at or below the Put Wall" is that spread. **Change.** Drop the IC unless k ≥ 0.40 is measured; state reward:risk and breakeven win rate in the registration against the state's hit rate (P(out_PREMIUM > 0) in positive gamma = 0.71 on the S4 table).

### F7 — MATERIAL. The label lives ≈ 9 days; the structure lives 30–45; the flip exit is a stop in all but name.

S2 A′: P(pos→pos) 0.89, median positive run 4 days. From the S4 table: given positive gamma today, **P(at least one negative-gamma day inside the next 20) = 0.71** (0.51 at 10, 0.82 at 30); mean share of the next 20 days positive 0.75. Most positions exit on a flip, a flip is caused by a selloff, and the plan's "no price stop" (mean-reversion typing, template (n)) is contradicted by its own third exit. Median hold collapses toward a week: the SPX $50-wide vertical still clears Carver (h* ≈ 4.3 d), the IC does not, and turnover rises several-fold. There is no Vol Trigger in the proxy (S2 defines Zero Gamma and max-gamma strikes only). **Change.** Register the exit surface (flip / 50% credit / time) as ledger cells with realized hold and cost per cell; define the VT proxy or drop it.

### F8 — MATERIAL. F02, F06 and F10 are still live in named places.

- **F02.** `HORIZON` §7 Q8: the zero-bid-leg mark convention "must be answered before it prices one." System 1's long leg sits far below the Put Wall — the leg `[AUDIT-F02]` found unmarkable in expiry week (79% of |Δ| < 0.1 puts at DTE ≤ 2 at $0.00 bid), biasing magnitudes 0.4×–2.1×. Unset in the registration.
- **F06.** The entry is a conjunction — good — but never *scored* as one: S4 reports row 1 and row 7 separately; the strict slice (F2) is weaker than either. Template (p) requires it as the verdict cell.
- **F10.** Row 4a (+0.22, the confirming filter the plan promotes into the playbook spine and System 1) is computed in S4 with `BB(20,2)/KC(20,1.5)`, tier 2 ≈ bbkc ∈ [0.667, 1) (`S4/HYPOTHESIS.md` run-1 amendment); the spec-conformed S1b-v2 uses "L = 21, EMA-basis BB, SMA-basis KC with EMA-smoothed TR." The plan admits "S2 and S4 have not yet had that pass" yet §1 point 5 moves 4a into the spine ahead of it. The regime label's parity record against SpotGamma on SPX is zero days.

### F9 — MINOR. Stand-alone status and sequencing.

Chan QT p.23 (`HORIZON` §6): "Sharpe < 1 is not a stand-alone strategy." At its own 0.5–0.9 target System 1 is not stand-alone, and it is the only system. `[RQT]`'s "pair fragile short-premium with antifragile long-gamma → add a long-vol or momentum sleeve" is the reason Family D exists; the plan sequences the hedge (weeks 5–8) behind the thing it hedges. Two lines at equal priority — F3, and Family D once unblocked — is what the evidence supports.

### F10 — MINOR. What the freeze permits (probe 4), plainly.

Can: S4-ext 2007–2016 (strikes-derived SPY spot, median +0.03% vs close — but no OHLC, so ATR/ADX/extension features must be re-derived close-only and disclosed); the System 1 backtest end-to-end (SPX/SPXW strikes with bid/ask 2007→); the F3 study; a vol-only S1 extension. Cannot: S2(A); Family D as an earnings study (F5); any live proxy label (needs daily OI); the weeklies-at-7–14-DTE question forward (`HORIZON` §5 note (b)). The plan is honest on the first two and silent on the last two.

---

## 3. What the plan gets right — do not disturb

- **S4-ext 2007–2016 first, sequential** (§2 item 1; §4 decision 4): the only positive cells were measured on 2016–2024, and S4's own reading requires the extension "before trusting either sign."
- **Retiring the squeeze as a directional system** on S1b-v2 / S2(B)-v2 (0.352 / 0.350 vs control 0.352 / 0.349; bear ideal fires in negative gamma −104 bp raw) and charging the family 19 trials. The discipline that produced it — template (o), the 44/44 chart gate — is the model for the regime label.
- **Three fill rungs, three clustered SEs, expectations stated before the run** (§2 standing rules; §3) — the operator's own recommendations adopted verbatim.
- **Flagging QDP §7 step (3) as unpassable** and the (b)/(a) amendment. The same honesty is needed one step earlier (F1).
- **The gamma label as the desk's default reading.** S2 A′ (next-day |move| 82 vs 36 bp; P(|r| > 1%) 42% vs 13%; every crash episode ≥ 86% negative) and S4 row 13 (FADE +0.14 to +0.25) support "in negative gamma fade or stand aside." As a gate on *when not to sell premium* it survives this audit; as a profit centre it does not.
- **Candidate 3 as a free paper log; the journal as forward evidence under the freeze.**

---

## 4. Open questions this lens cannot settle

1. **Dollar lift of the gamma gate.** Settled by the F2 benchmark: 30–45 DTE SPX put spread ladder 2007→2026, three rungs, unconditional vs gated vs full conjunction, in dollars, with skew/kurtosis reported.
2. **A free daily OI source** (exchange or OCC series-level) for a live proxy under the freeze. Yes dissolves F4; no forces the restated reconciliation.
3. **Whether the already-synced Massive fundamentals carry historical earnings dates and times.** Yes unblocks Family D at zero cost; no parks it until data is bought.
4. **Account size and margin** (QDP §7): decides SPX vs SPY and whether a 20-name cross-sectional book is fundable.
5. **A measured k.** `HORIZON` §7 Q3: k = 0.20 is calibrated. The dollar benchmark of Q1 would be the desk's first measured k and would turn every h* in §1b into a number.
6. **Which earnings trade Family D is** — long pre-announcement straddle or short event straddle. Opposite vega; the operator names one before registration.
7. **Whether 2007–2016 reverses row 1.** 2008 was positive gamma on 7% of days (S2 A′), so the gate would mostly have been off; the target rests on "a decade with one crash and a V-bottom after every dip" (§2). Only S4-ext answers this.

---

*Ends. F2 and F7 arithmetic is reproducible from `s4_daily_labels.csv` with the formulas inline; it is an auditor's computation on the desk's own table, not a registered study.*
