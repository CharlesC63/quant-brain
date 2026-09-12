# Program audit — 2026-09-04 · Are we headed in the right direction?

*Four independent adversarial audits of the whole plan — methodology (A), direction and feasibility (B), the discretionary system (C), internal consistency (D) — run over the complete evidence base: the 35 verified textbook notes and the doctrine, the 25 Simpler course distillations and 31 specs, the ORATS skill, University and Otto material, the operator's own horizon research, the OptionsRR SESSION-31 audit, and every measured result in `research/`. Lens reports: `sources/AUDIT_2026-09-04_{A,B,C,D}_*.md`. This document supersedes `docs/PROGRAM_REVIEW_2026-09-04.md` §§3–5.*

## Verdict

**The destination is right. The vehicle and the order are wrong, and the plan written yesterday repeats the error it was written to fix.** Retiring the squeeze fire as a directional trigger is fully earned — it was measured on the taught event, under the operator's tier ruling, with spec band math, three clustering units and a chart-conformance check, and it is dead three ways. Moving the desk from a trigger to a regime is right. The five-day horizon floor is right. But the replacement — "System 1 = gamma-regime premium selling, PCS at the Put Wall, 30–45 DTE, exit on regime flip" — rests on four rules that are post-hoc, single-test, undeflated, computed on the whole sample with no holdout left, one of them on the non-spec band math template (o) now forbids; its exit contradicts the regime's own persistence; the structure it names is the one ORATS' own engine priced for the operator as reward-to-risk 0.11 ("structurally losing"); its proof gate cannot be passed at its own target Sharpe; and the operator's own research names a different core — cross-sectional single-name options anomalies at monthly rebalance — that the plan does not contain at all. **The squeeze died under the strictest standard the repository has; its replacement was promoted under the weakest.**

## The asymmetry, in one table

| Standard | Applied to the squeeze fire (S1b-v2) | Applied to the four regime rules (S4) |
|---|---|---|
| Pre-registered claim | Yes; hurdle fixed before outcomes | The registered claim (the router) *failed*; the rules were read off ~40 cells afterward |
| Event conforms to the spec | Spec-verbatim band math, unit test with a negative case, chart check on 44 dates | Row 4a computed on S1b's L = 20 SMA bands — the encoding class (o) forbids; no (o) pass on S2 or S4 |
| Clustering | Day, ISO-week, month side by side | Day-block only |
| Multiplicity | Deflated against a family count (now 26) | No family count; no DSR, CPCV or BHY ever computed for a surviving claim |
| Holdout | 2025 → 2026-06 untouched | 2016-07 → 2026-06 whole-sample conditional means — the holdout is already spent |
| Sample | 32,000 / 17,894 events | Row 4a n = 63 (≈ 6 independent bets); crisis-fade t ≈ 2.7, below the HLZ 3.0 floor |

## Decisive findings (ranked)

**1. System 1's foundation is post-hoc and its holdout is spent** *(A, C, D)*. S4's pre-registered claim was the 13-row router; it failed. The "four measured rules" are per-row conditional means read off the whole 2016–2026 sample after S2's exploratory run had already shown them on the same data. Nothing deflates them, and the 2025→2026-06 block the plan calls System 1's "opened once" holdout was inside that sample. The only virgin data is 2007–2015 — and the plan spends it on S4-ext *before* registering System 1. **Change:** register the gamma-family claim first, with a trial count, then open 2007–2015 once as its holdout; or fold S4-ext into that registration. Run the template-(o) pass on S2 and S4 and recompute row 4a on spec band math before it is quoted again.

**2. The measured object is a vol ratio, not a trade, and the lift mostly disappears under the plan's own filters** *(B, C)*. S4's PREMIUM is `1 − realized₁₀/implied` on SPY at ten days — no strike, no structure, no cost, no path. On the S4 table its mean is +0.069 unconditional, +0.114 in positive gamma, and **+0.084 under the plan's full entry conjunction** (adding IV/RV > 1.1 selects into the thinnest-premium buckets). The twelve worst positive-gamma days are Feb 2018 and Feb 2020 — Volmageddon passes every System 1 filter, because the label flips after the move. Arithmetic from the files: PUT Sharpe 0.46–0.52 × ≤ 1.5 label lift × ≈ 1.15 after the filter × a 0.5–0.6 haircut → **net ≈ 0.3–0.45**, below the plan's own 0.5–0.9 target, i.e. ballast. "VRP survives inside every IV quintile" misreads S2: the separation is absent in the *lowest* quintile — where the desk is now. **Change:** measure the trade in dollars before anything else — a two-day / weekly SPX put-spread benchmark, unconditional vs gamma-gated vs full conjunction, at mid / 50% / touch fills. If the gated series does not beat the unconditional one by a margin that survives the touch rung, there is no System 1.

**3. The exit contradicts the regime** *(A, B, C)*. Median positive-gamma run is 3–4 days; P(a negative-gamma day within 20 trading days | positive today) = 0.71; only 10% of entries survive 21 days without a flip. A "regime-flip exit" on a 30–45 DTE spread is a stop in disguise that lands on down days and collapses the hold toward a week — below the desk's own five-day cost floor — and S4 measured a ten-day hold only, never a held-through-flips one. **Change:** type the exit honestly. Either hold to a rule (50% of credit / time / structural max loss) *through* flips and measure that, or accept a sub-week system and re-run the cost math for it.

**4. The named structure is the one the desk's own tools call losing** *(B, C)*. "PCS at/below the Put Wall, 30–45 DTE" is a ≈ Δ15–25 trade; in the operator's own Otto session ORATS priced it at reward:risk 0.111 with POP 88.5% — "a structurally losing bet." The iron-condor leg violates the operator's own gate (k ≥ 0.40 or dropped; SPY IC h* ≈ 169 days, net SR never above ≈ 0.18). No instructor teaches that strike/tenor; the one taught, level-and-trend-filtered PCS is Weekly Wires' ATM put at 15–30 DTE, never backtested. **Change:** strike selection is System 1's *primary arm* (ATM vs Δ30 vs at-the-wall), each with its loss distribution at three rungs; drop the IC arm until k ≥ 0.40 is shown; register reward:risk and breakeven win rate with the hurdle.

**5. The proof gate cannot be passed — the OptionsRR F09 error, repeated** *(A, B)*. QDP §7(1) demands DSR ≥ 0.95 on a 1.5-year holdout. At the plan's own target Sharpe of 0.5–0.9, the horizon doc's own verification math (5.1 years at SR 1 under normality, 9.8 with option-selling skew and kurtosis, scaling 1/SR²) needs 10–39 years. And the WFA + CPCV + DSR stack the template demands needs ≥ 30 bets per window and ≥ 10 rolls — about 40 years of test data — for a system producing 5–11 non-overlapping bets a year. Weeks 3–6 would produce a "fail" that means "underpowered." **Change:** a fixed, ≤ 5-parameter rule that owes no walk-forward; DSR at the gamma-family N with T counted in *bets*, not daily marks; the holdout used as refutation only; promotion to small-live on reconciliation, fill-slippage and label-agreement gates plus a structural max loss; the Bailey minimum reserved for *scaling*. This is Chan's own ladder (CQ p.61, 104) — the original step (3) was stricter than Chan.

**6. The operator's own core is missing from the plan** *(B)*. The horizon research the operator commissioned recommends, in its own words, cross-sectional single-name options anomalies at monthly rebalance as the core and index premium as ballast. The plan's family table has no such study, while the frozen lake supports it cheaply: 1,975 names, `iv_rv_gap_30d`, `term_slope_30_90`, `idio_vol_21d`, strikes with bid/ask from 2007, ≈ 115 monthly rebalances 2016-07→2025-12 giving ≈ 115 month-clusters — a far better inference shape than S4's 13 half-year windows. **Change:** register it as the parallel line to the index benchmark in weeks 3–6, three or four predictors, delta-hedged straddles or verticals at the rollover, three fill rungs.

**7. The squeeze prohibitions miss the error the operator named** *(C)*. The flicker is documented in the repository's own spec: the current bar's tier, histogram, arrow and label all recompute intrabar and can flip until the bar closes, and higher-timeframe labels leak forward. The cure is **closed bars only, HTF labels at HTF close** — which none of the four prohibitions says. Of the four, "three dots" is the event's definition, "no naked directional structure" duplicates an existing rule, and only "no momentum fire in negative gamma" is measured — on daily bars, while the desk trades 4H/78m fires where the intraday literature runs the other way. **Change:** replace the block with rule (0) closed bars only / HTF at HTF close, then the state-is-a-premium-filter rule with its in-sample caveat, then the negative-gamma rule with its daily-only scope.

**8. The record overstated itself** *(D)* — now corrected in place. The squeeze-family trial count was 14, 19 or 26 depending on the file (ruled: arm × block, = 26, applied everywhere). The chart gate that ran was a precision check of the code's 44 dates (38 exact, 2 within a bar, 4 by eye from images without files), with recall checked only inside screenshot windows — not the registered operator count at ±15%; INDEX and CEMETERY said "0 missed" (rewritten to what ran, PASS-with-scope). `INVENTORY.md` still said Amendment 1 "cleared S1b"; S1b's RESULTS still said "falsified"; the review said the lake covers 2007→ "in full" (bars start 2016-07) and that "SPY needs no new source" (S4 says it does). Thirty-seven corrections applied across 18 files; the standing rules (three cluster units, three fill rungs, family count) are now in the template, not only in the review.

## Material findings (compressed)

- **Sizing** *(A)*: six-month trailing Kelly holds 3–5 bets; "worst one-day loss" is Tsay's lower bound; multi-day tails concentrate as ℓ^0.335. The doctrine supports: width − credit as the hard cap, Kelly on the full loss distribution with a 40–50% haircut, ruin-with-sample-size for scaling, CPPI for the drawdown cap.
- **Paper rung** *(B)*: the backtest is proxy-labelled, the paper rung would run on SpotGamma's live label, S2(A)'s "if unmet, stop" never ran, and the Squeeze Intel `gamma_flip` field is single-name — nothing accumulates for SPX. The reconciliation kill switch cannot be clean as planned. Needs a free daily OI source or an explicit label-agreement gate measured forward on SPX.
- **Family D** *(B, D)*: no earnings calendar in the lake; `event_kink_days` flags any term-structure kink (S1 Amd 1a); the plan conflates the long pre-announcement straddle (the literature's survivor) with the short event straddle. Check whether Massive fundamentals carry earnings dates; pick one claim.
- **Craft** *(C)*: the library contradicts itself on every element of the premium trade (target 80/70/50/40% of credit; stop none / 50% max loss / 2× credit; rolling forbidden by Natenberg and un-backtestable in ORATS; the IV gate never scored). All measurable now on the existing ORATS login with the S2 regime as a CSV signal — that study *is* S3 for the new system.
- **Cards** *(C)*: "taught, unmeasured" is wrong for ≈ 8 cards now contradicted (10.1, 10.2-daily, 10.3, 10.4 fire, 10.6, 10.12, 10.19, 10.23). Use three labels — contradicted / measurable now / unmeasurable in the freeze — and retire the daily-fire cards as system candidates.
- **Sequence** *(C, A)*: the desk switch is scheduled in the same fortnight as S4-ext; it should follow it.
- **Weekly-prep record** *(C)*: the instructors' live regime calls agree with the measured rules only by omission; their cycle-dated fades are the losing family and the checkable calls failed. The instructors themselves use the squeeze as a permission filter on 3D/4H charts — closer to the corrected direction than the review admitted.
- **F02 / F06 / F10 still live** *(B)*: zero-bid-leg convention unset; the strict entry conjunction never scored as a checklist; zero SPX parity days for the label.

## What stands — do not disturb

Registration before outcomes; the withdrawals as "untested" rather than quiet edits; template item (o) and the 44-date conformance check as a method; the untouched holdouts on every dead claim; three clustering units; the pre-stated Sharpe expectation; the five-day floor; the gamma label *as a gate* rather than a signal; S4-ext before trusting any bear-side sign; the journal as the only forward evidence the freeze allows; the five operator decisions; and every measured number — they agree across RESULTS, CEMETERY, the playbook and the review to the basis point.

## Corrected direction (replaces PROGRAM_REVIEW §5)

| Weeks | Deliverable |
|---|---|
| 1–2 | Template-(o) pass on S2 and S4; row 4a recomputed on spec bands; the gamma family given a trial count and its rules deflated; the discretionary block rewritten around closed bars / HTF-at-close; the card labels changed to contradicted / measurable / unmeasurable |
| 2–4 | **The dollar benchmark**: weekly SPX put-spread series 2016→2024 — unconditional vs gamma-gated vs full conjunction — strike as the primary arm (ATM / Δ30 / at-the-wall), three fill rungs, hold-to-rule exit. Registered with reward:risk, breakeven win rate and a structural max loss. This decides whether System 1 exists |
| 3–6 | **The core line**: cross-sectional single-name options anomalies at monthly rebalance on the frozen lake (IV−HV, term slope, idio vol; three or four predictors), ≈ 115 month-clusters, three rungs — the operator's own recommendation |
| 3–5 | **S5 arm (D) — the inversion test.** Does the gamma effect flip sign intraday? Cheap, and it decides whether the new regime rules are safe on a 78m chart. Runs before the desk switches anything |
| 4–6 | S4-ext 2007–2015, registered as the gamma family's once-opened holdout, with strikes-implied SPY spot |
| 5–8 | **S5 arms (A) and (B) — the timeframe ladder.** Operator-run extraction of the index minute bars; ToS bar-grid conformance first (the S1b lesson), then the ladder and the lower-timeframe-trigger arm |
| 6–8 | If the benchmark passes: the premium-craft study on the ORATS backtester (target / stop / roll arms) as S3 for the new system; the amended §7 gate written into QDP |
| 8–12 | Read-only ATS brief; label-agreement gate defined and measured forward on SPX; paper rung only for whatever cleared its dollar benchmark; the desk switches its default trade after S4-ext, not before |

Not on the list: any further squeeze registration beyond the one-arm vol question; S6 except as the narrowed last item; new ingestion; the retired indicator ports.

## Addendum — 2026-09-05: what the conformance pass found

The audit's decisive finding 1 required a template-(o) pass on S2 and S4 and a recompute of row 4a on spec band math. Both ran (`research/CONFORMANCE_2026-09-05_S2_S4.md`). Two results change the audit's own conclusions:

**Row 4a does not survive.** The S4 squeeze flag was not an approximation of the spec — it was a different object (in-squeeze share 9.6% → 35.7%, Jaccard 0.270 against the spec tier). Recomputed on the Squeeze Ultra spec, identical window and statistic:

| | n | LONG | PREMIUM |
|---|---|---|---|
| Before (L = 20 ratio) | 63 | +0.22 [−0.04, +0.46] | **+0.22 [+0.11, +0.31]** |
| After (spec L = 21) | 105 | +0.02 [−0.30, +0.28] | **+0.14 [−0.02, +0.27]** |

Row 1 is untouched at +0.110, so the *content* of playbook rule (ii) — the increment a squeeze adds over plain positive gamma — is **+0.03 SD with a CI many times its width.** Rule (ii) has no measured increment and is demoted, not re-quoted at +0.14. The "long is borderline" reading is gone. Because the flag changed, rows 3/6/7/14/15 also moved membership (68 days) and are provisional; their outcomes were deliberately **not** re-read, since that would be new measurement on a spent holdout. **The desk's four measured rules are now three.**

**S2's regime label has no reproducible producer.** The label that S2(B)-v2, S4, both playbooks and System 1 all consume was built by "`s2_gex.py` + the inline profile script" — and that script **is not in the repository**. `s2_gamma_regime.parquet` carries no code hash and no input hash, so item (o)(1) cannot be evaluated for it at all, and §6's "scripts; hashes" is unmet. The shipped `build` path in `s2_gex.py` agrees with the operative label on **17.1% of days** and is not marked as retired. Separately, the `|x| > 1e6` overflow filter documented in `LAKE_ACCESS.md` is absent from S2 everywhere: 611 of 33,754 rows are contaminated in the artifact the shipped code produces, 386 of them losing Zero Gamma entirely. **Mitigating:** the overflow never reached the operative label (it is built from integer OI × Black-Scholes gamma, not vendor γOI), so no published number is wrong — the defect is latent until someone re-runs `build`. But the label cannot be reproduced from the repository as it stands, and every claim resting on it inherits that. **Reconstructing the producer is now a blocking prerequisite for S7 and for anything that promotes the gamma label.**

## Addendum — 2026-09-05: the timeframe gap (operator-raised)

The operator asked why every measurement is daily when the desk trades 195m, 78m, 30m and below. The audit's lens C flagged this and the synthesis under-weighted it. Three corrections:

1. **The repo has been over-claiming.** "The squeeze is dead" is true of the **daily** fire only. The 195m/78m fire is a different event on a literally different indicator (`L = 13` intraday vs `L = 21` daily) and is untested. Corrected wherever it appeared.
2. **S5 was parked on 2026-09-04 for two wrong reasons** — that the minute lake "isn't funded" (it is already mirrored: index 1-minute bars 2023 → 2026-07, verified by listing) and that a zero at the daily rung makes the ladder pointless (it is one point on the curve, and the rungs below it are what the desk trades). Unparked and rewritten around the distinction below.
3. **The measured regime rules are daily-horizon rules and may invert intraday** — S2's own results say so — which makes applying them to a 78m decision a live risk. A scope warning is now at the head of `REGIME_PLAYBOOK.md` §11, and S5 arm (D) tests the inversion.

**The distinction that reconciles this with the horizon evidence: signal timeframe is not holding period.** The Carver floor `h* = 9c²/(k²σ_d²)` constrains how long a position is *held*. A 78m fire timing entry into a ten-day hold pays one spread and sits entirely outside the five-day objection — and is exactly what the instructors teach (Layup "D + 78m"; Squeeze Intel's 195m rows; the entry-timing rung in `docs/discretionary/MEAN_AND_TIMEFRAME.md`). What the floor forbids is *holding* for 78 minutes. The rewritten S5 separates the two: arm (B) tests lower-timeframe triggers into daily-horizon holds (unconstrained, untested, probably where the value is); arm (A) prices the intraday-hold ladder honestly at three fill rungs.

**Binding data constraint, verified 2026-09-05.** Index 1-minute bars exist in the lake for 2023 → 2026-07 (≈ 141 MB gz/day, ≈ 106 GB total — an operator-run extraction on the Mac, not a sandbox pull). `massive-stocks/by-ticker/` is **daily only**, so there is **no single-name or ETF intraday history**. *(Corrected 2026-09-12 late: wrong — `massive/us_stocks_sip/minute_aggs_v1/` holds every name's 1-minute bars 2016-07-05 → 2026-07-02, 45.5 GB, unlisted until then; `LAKE_ACCESS.md` "Single-name and ETF minute bars". S5's single-name arms are runnable on the mirror.)* S5 therefore runs on indices, its results transfer to single names only as a prior, and its 3.5-year intraday sample cannot clear MinBTL at the family's trial count — all stated in the file rather than discovered later.

## Implementation — accepted 2026-09-05, applied

| Audit finding | What was done |
|---|---|
| 1 · post-hoc rules, spent holdout | Template-(o) pass run on S2 and S4 (`research/CONFORMANCE_2026-09-05_S2_S4.md`). Row 4a recomputed on spec bands and **demoted** — increment over row 1 is +0.03 SD. S2's missing producer script found and made a blocking prerequisite. The four measured rules are now three |
| 2 · vol ratio, not a trade | **`research/S7-index-premium-benchmark/` registered and RUN** — the dollar benchmark. **It failed, and with the wrong sign**: gating on positive gamma cost −0.044 per unit of risk per trade on the ATM spread in 2016–2021 (CI excluding zero under all three cluster units) and did nothing in 2022–2024; the edge sat on the negative-gamma weeks the gate excludes; the full `conj` entry was the worst series (Sharpe −0.49). Unconditional index premium ≈ 0 at realistic fills in 2022–2024. **System 1 as gamma-regime premium does not exist.** The playbook's default trade is withdrawn; rule (i) re-scoped to a realized-vol statement |
| 3 · exit contradicts the regime | S7 exits **hold-to-rule through flips** (50% of credit / 7 DTE / structural max loss), typed mean-reversion, no price stop |
| 4 · the structure is the losing one | Strike is S7's **primary arm**: ATM (Weekly Wires, the one taught structure) / Δ30 / at-the-wall. Iron condor dropped until k ≥ 0.40. Reward:risk and breakeven win rate registered per arm |
| 5 · unreachable proof gate | **QDP §7 amended**: refutation-only holdout, DSR with T in bets, promotion to small-live on four structural gates (reconciliation, fill slippage, ≥ 95% label agreement, no breach of structural max loss), Bailey minimum moved to *scaling*. Pardo's bands become a diagnostic, not a gate |
| 6 · the operator's core is missing | **`research/S8-cross-sectional-options/` registered** — IV−HV gap, term slope, idiosyncratic vol; 102 inference months; new family at zero trials; blocking gate is a Goyal–Saretto replication |
| 7 · prohibitions miss the flicker | Playbook §11.0 rewritten: **rule 0 is closed bars only, HTF labels at HTF close**, cause cited to the spec's own intrabar-recompute and HTF-leakage sections |
| 8 · the record overstated itself | 37 corrections applied across 18 files; trial convention ruled (arm × block, family 26); chart-gate scope rewritten to what ran |
| Material · sizing | Playbook §8a added: width − credit as the hard cap, Kelly on the full loss distribution with the 40–50% haircut, ruin-with-N for scaling, CPPI fraction D. Supersedes the Kelly rows for premium systems only |
| Material · system cards | All 23 relabelled **CONTRADICTED** (8) / **MEASURABLE NOW** (8) / **UNMEASURABLE IN FREEZE** (7), each contradicted card citing the result that killed it |
| Timeframe addendum | S5 unparked and rewritten around signal-vs-hold; daily-scope warning at the head of playbook §11 |

Done since: the S2 producer reconstruction (S2 Amendment 3) and S7 itself. Not yet done, and deliberately: the operator's own one-name-year chart count; the risk multipliers, account size and SPX-vs-SPY, which remain the operator's.

## Decisions for the operator

1. Accept the trial-count ruling (arm × block; squeeze family 26) and the chart-gate scope as now written. *(Applied; confirm.)*
2. Replace "System 1 = gamma-regime premium" with "System 1 = whatever clears the dollar benchmark," and add the single-name cross-sectional line as the parallel core. *(Recommended: yes.)*
3. Amend QDP §7: promotion on reconciliation + structural gates; Bailey minimum for scaling only; DSR with T in bets. *(Recommended: yes.)*
4. Strike arm for the benchmark — include Weekly Wires' ATM 15–30 DTE as one of the three. *(Recommended: yes.)*
5. Perform the registered operator count on one name-year at ±15% at some point, so the gate has run as written. *(Operator action; low priority.)*
6. SPX vs SPY; account size; risk numbers — still yours, still unset.
