# Program audit 2026-09-04 — Lens D: internal consistency of the repository

*Auditor stance: adversarial. Scope: does the knowledge base agree with itself after the S1b withdrawal, the S2(B) withdrawal and re-run, the Tier-2/3 verification, doctrine §6, template item (o) and the program review? Every number below is quoted from a file in the repo; where two files disagree both are quoted. Nothing outside this file was modified.*

## 1. Verdict on direction

The repository's *measured* layer is consistent — the S1b-v2, S2 Run 4 and S4 Run 1 numbers agree with their CEMETERY rows, with `REGIME_PLAYBOOK.md` §9/§11 and with `PROGRAM_REVIEW_2026-09-04.md` §0 to the basis point. The *plan* layer is not. The program review re-sequences the desk around one asset, but the files it supersedes still carry the old plan as live text (QDP §2 step 2, §3 build order and "pre-registered" H-list, §4's three candidates; S3/S4/S5/S6 status lines; `SIGNAL_RESEARCH.md` §6; `INDEX.md`'s "S2–S6 not yet run" and its research queue), and two dependencies the review leans on are contradicted by the research files it cites: the squeeze-family trial count is not 19 under any single convention the repo uses, and the "44/44, 0 missed" chart gate did not run the test that was registered. None of this changes the direction — the gamma regime is still the only measured asset and the squeeze is still dead — but the review's own standing rules (three clustered SEs, three fill rungs, family count in §5) exist only in the review, not in the template that governs registrations, so the next study can be registered under the old rules while the plan claims the new ones. Direction right; the paper trail is one revision behind, in about thirty places, several of them load-bearing.

## 2. Ranked findings

### F1 — DECISIVE. The squeeze-family trial count is "19" by mixing two counting conventions and omitting one charged trial; the same files say 18, and the repo's own rule implies 26.

What the plan says: `PROGRAM_REVIEW` §0 "the squeeze-fire family has spent 19 trials"; `research/S2-gex-proxy-regime/TRIAL_LEDGER.md` #4 "Squeeze-family trial count → 19"; `CEMETERY.md` S2(B)-v2 row "1 (squeeze family 19)".

What the evidence says, ledger by ledger:
- S1b: two ledger rows, six arms each; `S1b/HYPOTHESIS.md` Amendment 2: "The 12 trials S1b charged (6 arms × train, valid) are not refunded." The CEMETERY S1b row, however, charges "2 (train, valid; 6 arms each)" while the withdrawal row two lines below says "the 12 stay charged" — the same file gives 2 and 12 for the same study.
- S1b-v2: identical design (two rows, six arms each), charged **6** (`S1b-v2/TRIAL_LEDGER.md` #1 "12 (S1b) + 6 = 18"; RESULTS Disposition "Family trial count: 18 … deflates against 18"; HYPOTHESIS §5 "S1b's 12 + this study's 6 = 18"). Under S1b's own convention this is 12, not 6.
- S2 part (B) v1 (ledger #2): CEMETERY charges "1"; the withdrawal row says "0 new" and, unlike the S1b withdrawal, never says the original 1 stays charged. It is then absent from every family total.
- S2 part (B)-v2: 1.

Arithmetic: arm×block convention (S1b's) = 12 + 12 + 1 + 1 = **26**; arms-only convention (S1b-v2's) = 6 + 6 + 1 + 1 = **14**; the stated 19 = 12 + 6 + 1 is neither. And "18" still stands as the deflation count in three S1b-v2 files after S2 #4 moved it to 19.

Why it matters: DSR and MinBTL (`HYPOTHESIS_TEMPLATE.md` §8 (b), (j)) are functions of N; S1b-v2 §5 computes MinBTL at N = 18 (≈ 3.4 years). The review's rule "any further squeeze registration deflates against that count" cannot be applied when the count is 14, 18, 19 or 26 depending on which file is opened. The S1b withdrawal established the principle that voided trials stay charged; the S2(B) withdrawal silently violates it.

What should change: one convention, written into the template (b) and applied retroactively in a dated note — recommended arm×block, since that is what S1b charged and what the S1b withdrawal defended; the family count becomes 26 (or 25 if the operator rules S2(B) v1 refunded, which must be said in the CEMETERY). Corrections C1–C6.

### F2 — DECISIVE. The chart-conformance gate did not run the test registered in S1b-v2 §2b-2 and template (o)(3); its "0 missed" is a claim about ≈ 88–85% of two name-years, and six of the 44 confirmations are not machine-readable.

What the plan says: `INDEX.md` line 49 "the operator's chart shows a green dot at 44/44 of the code's 2025 fires … and no fire the code lacks — the code implements the chart"; `CEMETERY.md` S1b-v2 row "operator chart count PASS (44/44 …, 0 missed)"; `S1b-v2/HYPOTHESIS.md` status "all three conformance gates passed"; `PROGRAM_REVIEW` §0 "chart-conformed 44/44".

What was registered: `S1b-v2/HYPOTHESIS.md` §2b-2 "**the operator counts green-dot fires on 5 named tickers over one calendar year on the live ToS chart** and the code's count on those name-years must match within ±15%"; `HYPOTHESIS_TEMPLATE.md` (o)(3) "compared with a count the operator makes on the live chart".

What was done (`gate/GATE_2025_CHART_COUNT.md`): the *code* printed 44 fire dates (`code/s1b2_fire.py:316–317`), the operator screenshotted those dates, and a pixel classifier (`gate/read_dots.py`, hard-coded coordinates for one screen layout, pitch snapped to 16.9/33.8 px) read the dots. That is a precision test selected by the code, not an operator count; no independent count and no ±15% comparison exist. Recall was inferred from the screenshot windows: "Coverage … SPY 88%, NVDA ≈ 85% (44% with file paths + four inline images)". Of the 44: "NVDA 6 by classifier + 4 by eye (inline images, no file)", "TSLA … 2 within ±1 bar (crosshair sits between two dots)", two windows "the classifier garbled … re-read visually", and the two candidate misses ("SPY 03-10", "04-02") were adjudicated as reader artifacts by the same reader. The file opens "How it was read. Not by eye." and then records four by eye.

Judgement: the evidence supports "every code fire that was checked is a chart fire" (38 exact, 2 ±1 bar, 4 unrecorded) and supports recall only inside the windows; it does not support "no fire the code lacks" for 2025 SPY/NVDA, and it does not support the registered event-rate gate at all. PASS is defensible for the purpose (the code implements the chart's tier transition); the wording in INDEX, CEMETERY and the HYPOTHESIS status is stronger than the record. Separately, the 44 dates lie inside the 2025 holdout block; RESULTS says "Holdout 2025-01→2026-06 untouched" — outcomes were not computed, but the operator inspected post-fire price action on 44 holdout events, which should be disclosed.

What should change: restate the gate as executed (precision 44/44, 6 not machine-verifiable; recall 0 missed within windows covering 100/100/100/88/85%; registered ±15% count not performed); either run the registered count on one name-year (an hour of operator time) or amend §2b-2 and (o)(3) to the test actually run; disclose the holdout-date inspection. Corrections C7–C11.

### F3 — MATERIAL. The program review's "standing rules for every registration" do not exist in the template that governs registrations.

`PROGRAM_REVIEW` §2: "Standing rules added to every registration from here: three clustered standard errors side by side …; template item (o); results at three fill rungs (mid, 50% of spread, touch); the family trial count named in §5 of the file." `HYPOTHESIS_TEMPLATE.md` contains (o) only; (i) still says "block bootstrap", (k) still says "costs reported at both bounds". `HORIZON_AND_FEASIBILITY.md` §5 (template row) lists (o), (p), (q), (r) and the (k) upgrade as "No — all five new"; one of five has been done. The same §5 table's rows for `ZERO_DTE_PLAYBOOK.md` §0 (cost-attribution contradiction "record, do not silently resolve" — not recorded; §0 row still reads "The loss is not a bid-ask story" with no ⚠), QDP §5/§7 (reachability clause — absent; `grep reachab` returns nothing) and `REGIME_PLAYBOOK.md` §8 (cost / Carver / haircut row — absent) are all still open while `INDEX.md` line 23 presents the horizon doc as settled doctrine. Correction C12–C15.

### F4 — MATERIAL. Two files still say S1b tested the fire, and one says Amendment 1 cleared it.

- `sources/INVENTORY.md` line 121: the audit's F01 "drove `research/S1b-squeeze-fire/HYPOTHESIS.md` **Amendment 1 (2026-09-04)**, which cleared S1b of the same defect." False since Amendment 2 the same day ("Amendment 1 was wrong … captured 1.67% of true fires").
- `research/S1b-squeeze-fire/RESULTS.md` Disposition (lines 153, 155): "Claim §1: falsified on training, confirmed on validation → CEMETERY" and "The audit's F01 defect … is **not present here**, so this null adjudicates the squeeze fire *as taught*." Only a header note contradicts them; the Disposition itself was never struck. Reading 1 still opens "The daily TTM squeeze fire … has no directional edge" — the relabel says it is the downgrade bar.
- `S1b-v2/RESULTS.md` Reading 2 and 5(c) cite "S2 part (B)" as having tested the ideal fire in the gamma split — that run was withdrawn as untested the same day; the citation should be Run 4 / (B)-v2.
- `REGIME_PLAYBOOK.md` §9 S2 bullet (dated 2026-09-03): "the squeeze fire is edgeless in both regimes (S1b)". Corrections C16–C19.

### F5 — MATERIAL. "VRP survives inside every IV quintile" is stated three times; S2 says "every quintile but the lowest".

`S2/RESULTS.md` Part (A′): "within every SPY implied-vol quintile **but the lowest**, negative-gamma days realize more per unit of implied (q3 0.68 vs 0.51, q4 0.79 vs 0.51, q5 0.78 vs 0.57)". `PROGRAM_REVIEW` §0 row 12 "survives inside every IV quintile"; §3 "the pricing filter (VRP inside every IV quintile)"; `REGIME_PLAYBOOK.md` §9 "the gap survives inside every IV quintile, so it is not the VIX level". System 1's entry is positive gamma ∧ IV/RV > 1.1 — the low-IV quintile is exactly where a low-VIX positive-gamma day sits. Correction C20.

### F6 — MATERIAL. The review's data claims for System 1 and S4-ext contradict the research files.

- `PROGRAM_REVIEW` §3: "the frozen lake covers 2007-01 → 2026-06-24 **in full**, so the entire backtest — train 2007→2018 …". `LAKE_ACCESS.md`: strikes/IV 2007→; `underlying_features` 2016-07→; `S1/HYPOTHESIS.md` Amendment 1: bars 2016→, hv from `uf_c` 2016-07→. System 1's IV/RV₂₀ and its P&L benchmark have no lake source before 2016-07 unless derived from strikes-implied spot.
- `PROGRAM_REVIEW` §2 item 1: "the strikes table carries the underlying's price, so SPY needs no new source" vs `S4/RESULTS.md` Reading 2: "A 2007–2016 extension (**needs a SPY price source before Massive's 2016 start**)". S2 Run 1 derived spot as the delta-0.5 forward with a 5–95% error of −0.27%/+0.36% — usable, but the two files must say the same thing and the error band must be carried into S4-ext.
- `PROGRAM_REVIEW` §2 family D: "the panel already carries `implied_event_move` and `event_kink_days`" as earnings markers; `S1/HYPOTHESIS.md` Amendment 1a: "`event_kink_days` is non-null on 25% of ticker-days … it flags any term-structure kink, **not earnings** … The OptionsRR earnings table is not in the lake." Family D's "cheap" depends on an earnings date the lake does not hold.
- `S4/HYPOTHESIS.md` "Added 2026-09-03 — run-2 method registered: Conditional Parameter Optimization", prerequisite "≥ 1 ported system with a parameter grid (S3's exit grid …)". The review retires the ports and folds S3 into System 1, and names S4 run 2 as the 2007–2016 extension. S4's registered run 2 is now unreachable and its actual next run is unregistered. Corrections C21–C24.

### F7 — MATERIAL. Rule (ii) "tier-2 squeeze in positive gamma → short premium (+0.22)" is labelled measured while its encoding is the class template (o) forbids, and the review says so without consequence.

`S4/HYPOTHESIS.md` run-1 amendment: "`sqz` = BB(20,2)/KC(20,1.5) < 1 on SPY, with tier 2 ≈ bbkc in [0.667, 1)" — S1b's L = 20 SMA band math, which `S1b/HYPOTHESIS.md` Amendment 2 records as "not Squeeze Ultra's" (spec: L = 21, EMA-basis BB, EMA-smoothed TR). `PROGRAM_REVIEW` §0: "S2 and S4 have not yet had that pass." Yet `REGIME_PLAYBOOK.md` §11 header lists (ii) as "What the data supports, with CIs" (n = 63) and the review's System 1 uses it as the confirming filter. Either the rule is provisional until the (o) pass, and says so in §11, or the pass is done before the rule is quoted. Correction C25.

### F8 — MATERIAL. Superseded plan text is still live in QDP, INDEX and SIGNAL_RESEARCH.

- `QUANT_DESK_PROGRAM.md` §2 step 2 "Keep names whose daily squeeze is mid-tier with the ideal EMA stack"; §3 "Indicator library build order … Big 3 … HiLo … Rotation … RAF" and "First experiments (the Atlas §8 tier-1 list, **pre-registered**): H1 … H12" — none of H1–H12 has a HYPOTHESIS file; §4 "Three candidate systems … 1. Ideal-Squeeze Momentum … Everything here has a base rate in the tier-1 experiments." The brief says "§6 superseded, the rest live"; §3 and §4 are also superseded by the review (§3 "Candidate 1 … is retired"; §5 "indicator ports the desk no longer needs").
- `INDEX.md` line 49 ends "S2–S6 not yet run" (S2 and S4 ran 2026-09-03); line 51 "the research queue — S3 exit ladder, S4 extension to 2007–2016, S5, and S6" vs the review's queue (S4-ext → (o) pass → System 1 → family D → squeeze-as-vol → S6 narrowed); line 29 "three pre-registered experiments" vs eight HYPOTHESIS files.
- `SIGNAL_RESEARCH.md` §6 lists S1–S3 only, no statuses, and describes S1 as predicting "directional continuation" — `S1/HYPOTHESIS.md` §1: "direction is not claimed here."
- `S3`, `S5`, `S6` status lines all read "PRE-REGISTERED" with no note that S3 is folded into System 1, S5 waits on a minute lake, S6 is narrowed and last. `S4/RESULTS.md` Disposition "Next: … (iii) S6 intraday". `ZERO_DTE_PLAYBOOK.md` §7 "the operator wants the tests run here" unchanged.
- `TEXTBOOK_DOCTRINE.md` §6.4 row 1 status "**open** … S1b-v2 decides" — S1b-v2 has decided (sqz_len_at_fire ρ +0.004; red-dot count P(target) 0.345–0.355 throughout). `REGIME_PLAYBOOK.md` §11.5 still says Tsay "ingest 'vol chapters first'", Kaufman "verify on ingest", "*Machine Trading* not yet" — all ingested 2026-09-04. Corrections C26–C36.

### F9 — MINOR. Numbers that differ between files for the same quantity.

| Quantity | File A | File B |
|---|---|---|
| Squeeze Intel issues | `PROGRAM_REVIEW` §2 "27+ issues" | `INVENTORY.md` 125/129, `S2/RESULTS.md`, `raw/` listing: **26** |
| Tier-2/3 verification items | `INDEX.md` 17, `INVENTORY.md` 61 "≈ 1,900 items" | `TEXTBOOK_DOCTRINE.md` §5 per-report counts 172 + 532 + 347 (+279) + 342 + 600 + ≈570 = **≈ 2,560** (2,840 with re-mapped tags) |
| Eval questions | `INDEX.md` 16 "≈ 515 Q" | `INDEX.md` 47, `INVENTORY.md` 61 "32 eval banks (≈ 700 Q)" |
| Specs / courses | `QDP` §0 "27 clean-room indicator specs, 18 course distillations, 9 textbooks … not yet distilled" (dated 2026-08-26, undated in the table) | `INDEX.md` 32–33: **31** specs, **25** courses, 35 notes |
| Book-notes domains | `INDEX.md` table lists 4 + 10 + 7 + 9 = 30 notes | `domains/technical-systems/books/` holds 5 more (Kaufman ×3, Carter, Miner) — total 35 as stated in line 47, but the fifth folder is not in the table |
| Row (iv) premium | `REGIME_PLAYBOOK` §11 "(iv) negative gamma with a bear stack … premium −0.08" | `S4/RESULTS.md` row 8 PREMIUM **0.00**; −0.08 is the "−gamma × any stack" first entry |
| Base rate "in every regime" | `PROGRAM_REVIEW` §0 row 17 "≈ 0.35 / 0.57 in every regime and squeeze state" | `S2/RESULTS.md` Run 4: F3 negative gamma **0.317**, bear 0.295; S1b-v2 bull 0.370–0.374 — range 0.30–0.39 |
| S4 learned-table trials | `S4/TRIAL_LEDGER.md` "1 trial per roll (≈14)" | `S4/RESULTS.md` "13 test windows"; the ≈13 are charged nowhere in CEMETERY or in any total |
| Pooled n for feature priors | `S1b-v2/RESULTS.md` 32,000 + 17,894 = 49,894 F1 events | same file "pooled … n = 49,344" (550 missing, unexplained); S1b 33,156 vs 33,125 |
| S2 × S1b-v2 join | `S2/RESULTS.md` Run 4 F1 16,022 + 32,624 = 48,646 | S1b-v2 F1 49,894 — 1,248 events dropped, only "the 9 zero days" disclosed |

Correction C37 (one reconciliation line each).

### F10 — MINOR. CEMETERY: both withdrawal rows and both original rows are present (good); the append-only rule was not physically kept.

Row order is 09-03, 09-03, 09-03, 09-03, 09-04, 09-04, 09-04, 09-04, **09-02**. Under append-only the S1 row (2026-09-02) would be first; it is last, so later rows were inserted above it. The S2(B)-v2 row also precedes the S1b-v2 row whose events it consumes. The two original rows and their withdrawals are intact and cross-referenced. Fix by a dated note, not by re-ordering (C5).

## 3. What the plan gets right (do not disturb)

- The measured numbers are consistent everywhere they appear: S1b-v2 (+1.0/−4.2 bp; 0.352/0.350 vs 0.352/0.349; F3 0.357/0.335), S2 Run 4 (0.317 vs 0.365, −4.8 pp, CI [−5.4, +0.5], 8/9 years, −104 bp), S4 (−0.05/−0.07 vs +0.05; +1.8/+4.6 pp; rows 1/4a/6/8/13 CIs) match `CEMETERY.md`, `REGIME_PLAYBOOK.md` §9/§11 and `PROGRAM_REVIEW` §0 exactly.
- The S1b withdrawal is exemplary: Amendment 1 struck but retained, Amendment 2 explains the error and the same defect in the sister project, the CEMETERY keeps the original row and appends the withdrawal, trials are explicitly not refunded, and RESULTS carries a relabel header. That is the pattern the S2(B) withdrawal should have copied.
- Doctrine counts check out: §4 has 21 rows, §3 six tensions, §6.3 seven, §6.4 ten; playbook has 23 cards and 11 structure references; 31 specs, 25 courses, 35 notes, 32 eval files are all on disk.
- `REGIME_PLAYBOOK.md` §11's header note and `QDP` §2's struck rule are exactly the kind of in-place supersession the rest of the repo lacks.
- MinBTL at N = 18 (≈ 3.4 yr) and the 681 → ≈ 1,400 observations at Sharpe 0.7 (5.5 yr) are arithmetically right.

## 4. Open questions this lens cannot settle

1. **Which trial convention the operator adopts** (arm×block = 26, arms-only = 14). Settled by one ruling written into template (b); everything downstream (DSR, MinBTL for the next squeeze study) follows.
2. **Whether the registered chart-count gate (operator's independent count on one name-year, ±15%) is run or the registration is amended to the precision test actually performed.** An hour of operator time settles it; a git history (the repo is not one) would settle whether CEMETERY rows were edited, which this audit cannot.
3. **Whether rule (ii) survives the template-(o) pass on S4's band math** (L = 20 SMA vs spec L = 21 EMA; tier-2 approximated from `bbkc`). A re-run of S4 Run 1 with `s1b2_fire.py`'s tier classifier settles it at zero new trials if only the `sqz` column changes.
4. **Where the 550 / 713 / 1,248 dropped events went** (F9) — a one-line reconciliation from the existing parquet files.

---

## 5. Corrections list (file · quote · replacement)

| # | File · location | Now reads | Replace with |
|---|---|---|---|
| C1 | `research/CEMETERY.md` S1b row (2026-09-03), "Trials charged" | `2 (train, valid; 6 arms each)` | `12 (6 arms × train, valid)` — append a dated note rather than editing the cell; see C5 |
| C2 | `research/CEMETERY.md` S2 part (B) — WITHDRAWN row | `0 new` | `0 new; the 1 charged on 2026-09-03 stays charged to the squeeze-fire family (same principle as the S1b withdrawal)` |
| C3 | `research/CEMETERY.md` S1b-v2 row; S2(B)-v2 row | `6 (family total 18)`; `1 (squeeze family 19)` | under the arm×block convention: `12 (family total 25 incl. S2(B) v1)`; `1 (squeeze family 26)` — or state the arms-only convention and write 13 / 14 |
| C4 | `research/S1b-v2-squeeze-fire-taught/` HYPOTHESIS §5, RESULTS Disposition, TRIAL_LEDGER #1 | `12 + 6 = 18`; `deflates against 18`; `now 12 (S1b) + 6 = 18` | append a dated line: `Superseded by S2 ledger #4 and the convention ruling of 2026-09-04: family count = 26 (arm×block) — MinBTL at N = 26, SR 1 ≈ 4.1 yr (E[max] ≈ 2.01)` |
| C5 | `research/CEMETERY.md` below the first table | — | add: `Note <date>: rows dated 2026-09-03/04 were inserted above the 2026-09-02 S1 row; from this note on, rows are appended at the bottom only. The S1b row's "2" is 12 under the convention stated in C3.` |
| C6 | `templates/HYPOTHESIS_TEMPLATE.md` (b) | `Every variant is logged when its code runs` | add: `…; a pre-registered confirmation block re-running the same arms is charged as [operator ruling: one trial per arm per block / not charged]; the family count for deflation is named in §5 of every registration` |
| C7 | `research/S1b-v2-squeeze-fire-taught/gate/GATE_2025_CHART_COUNT.md` title/verdict | `**PASS**`; `44/44 precision, 0 misses in ≈ 95% coverage` | `PASS (precision) — 38 exact, 2 within ±1 bar (TSLA), 4 by eye with no stored image (NVDA); recall: 0 misses inside windows covering 100/100/100/88/85% of the five 2025 name-years; the registered operator count (§2b-2, ±15%) was not performed` |
| C8 | same file, line 5 | `How it was read. Not by eye.` | `How it was read. By pixel classifier for 38 of 44; 4 NVDA fires and 2 garbled SPY windows by eye.` |
| C9 | `INDEX.md` line 49 | `shows a green dot at 44/44 of the code's 2025 fires on SPY/QQQ/NVDA/AAPL/TSLA and no fire the code lacks` | `shows a green dot at 44/44 of the code's 2025 fires (38 exact, 2 ±1 bar, 4 by eye) and no missed fire inside windows covering ≈ 95% of those name-years; the registered operator count is still to be run` |
| C10 | `research/CEMETERY.md` S1b-v2 row; `S1b-v2/HYPOTHESIS.md` status; `PROGRAM_REVIEW` §0 row 10 | `operator chart count PASS (44/44 …, 0 missed)`; `all three conformance gates passed`; `chart-conformed 44/44` | `chart-precision gate PASS 44/44 (recall within ≈ 95% coverage; operator count pending)` — same phrase in all three |
| C11 | `S1b-v2/RESULTS.md` Disposition | `Holdout 2025-01→2026-06 untouched.` | `Holdout outcomes untouched; 44 holdout-block fire dates were inspected on the chart for gate 2b-2 (no outcome computed).` |
| C12 | `templates/HYPOTHESIS_TEMPLATE.md` (i), (k) | `Block bootstrap …`; `costs reported at both bounds` | (i) add `report entry-date, ISO-week and month cluster CIs side by side; iid diagnostic only`; (k) `three rungs — mid, 50% of quoted spread, touch — with the sign required to survive all three` (this is what `PROGRAM_REVIEW` §2 and `HORIZON` §5 already require) |
| C13 | `docs/HORIZON_AND_FEASIBILITY.md` §5 template row, "Already satisfied?" | `No — all five new.` | `(o) added 2026-09-04; (p), (q), (r) and the (k) upgrade still open` |
| C14 | `docs/ZERO_DTE_PLAYBOOK.md` §0 row "The loss is not a bid-ask story" | (no flag) | prefix `⚠` and add the second reading: `[RQT] reads Beckmeyer et al. as ≈ 60% of the loss being transaction costs — unresolved, see HORIZON §7 Q1` |
| C15 | `docs/QUANT_DESK_PROGRAM.md` §7 condition (1); `docs/REGIME_PLAYBOOK.md` §8 | `clears its hurdle on the untouched holdout with WFE >= 0.5 and DSR >= 0.95`; (no cost row) | add `and its pass branch was reachable on the span used (MinBTL at the ledger N)`; add the Carver one-third / h* / 40–50% haircut row `HORIZON` §5 specifies — or mark both as open in HORIZON §5 |
| C16 | `sources/INVENTORY.md` line 121 | `Amendment 1 (2026-09-04), which cleared S1b of the same defect.` | `Amendment 1 (2026-09-04), which wrongly cleared S1b; Amendment 2 the same day found the same defect at the same magnitude (1.67% vs 1.92%) and withdrew the claim as untested — successor S1b-v2.` |
| C17 | `research/S1b-squeeze-fire/RESULTS.md` Disposition lines 153, 155 and Reading 1 | `Claim §1: falsified …`; `is not present here, so this null adjudicates the squeeze fire as taught`; `The daily TTM squeeze fire … has no directional edge` | strike-through each and append `(Amendment 2: the event was the red→black downgrade; claim withdrawn as untested; these numbers are the downgrade bar's base rate)` |
| C18 | `research/S1b-v2-squeeze-fire-taught/RESULTS.md` Reading 2, Reading 5(c) | `S2 part (B) is the first, in the gamma split`; `which S2 part (B) already tested … and found reversed` | `S2 part (B)-v2 (Run 4, on these events)` in both places |
| C19 | `docs/REGIME_PLAYBOOK.md` §9 S2 bullet | `the squeeze fire is edgeless in both regimes (S1b)` | `(S1b-v2, S2 Run 4)` |
| C20 | `docs/PROGRAM_REVIEW_2026-09-04.md` §0 row 12 and §3; `docs/REGIME_PLAYBOOK.md` §9 S2 bullet | `survives inside every IV quintile` / `VRP inside every IV quintile` | `survives inside every IV quintile but the lowest (q1 not separated; S2 A′)` — and System 1's IV/RV > 1.1 filter should state that q1 days are excluded or untested |
| C21 | `docs/PROGRAM_REVIEW_2026-09-04.md` §3 | `the frozen lake covers 2007-01 → 2026-06-24 in full` | `strikes and IV surface 2007-01 →; underlying features, HV and bars 2016-07 →; pre-2016 spot and realized vol must be derived from strikes (S2 Run 1 method, 5–95% spot error −0.27%/+0.36%)` |
| C22 | `research/S4-regime-classifier/RESULTS.md` Reading 2 vs `PROGRAM_REVIEW` §2 item 1 | `needs a SPY price source before Massive's 2016 start` vs `SPY needs no new source` | append to S4 RESULTS: `Source for 2007–2016: strikes-implied delta-0.5 forward (S2 Run 1); error band carried into S4-ext` |
| C23 | `docs/PROGRAM_REVIEW_2026-09-04.md` §2 family D | `the panel already carries implied_event_move and event_kink_days on 1,975 names since 2016` | add `— event_kink_days flags any kink, not earnings (S1 Amendment 1a: 25% of ticker-days, median 4%); family D needs an earnings-date source the lake does not hold, or the kink ∧ ≥ 3% proxy declared as such` |
| C24 | `research/S4-regime-classifier/HYPOTHESIS.md` after the CPO paragraph | — | append: `Run-2 amendment <date>: CPO deferred (no ported system after PROGRAM_REVIEW §5); run 2 = 2007–2016 extension, one trial, spot from strikes (C22), with a template-(o) pass on the sqz column first` |
| C25 | `docs/REGIME_PLAYBOOK.md` §11 header, rule (ii) | `(ii) positive gamma + tier-2 squeeze: short premium (+0.22)` | `(ii) … (+0.22, n = 63; measured on S1b's L = 20 SMA band math, tier 2 approximated — provisional until the template-(o) pass on S4)` |
| C26 | `docs/QUANT_DESK_PROGRAM.md` §2 step 2 | `Keep names whose daily squeeze is mid-tier with the ideal EMA stack — the code definition` | strike; `Candidates are regime-first (positive gamma, contango > 0, IV/RV > 1.1); squeeze state is a confirming filter only (PROGRAM_REVIEW §1)` |
| C27 | `docs/QUANT_DESK_PROGRAM.md` §3 "Indicator library build order" and "First experiments … pre-registered" | as is | prefix `**Superseded 2026-09-04 (PROGRAM_REVIEW §5): ports retired; H1–H12 were never pre-registered — H1/H2 answered by S1b-v2, the rest open (ATLAS §8 status column)**` |
| C28 | `docs/QUANT_DESK_PROGRAM.md` §4 "Three candidate systems" | `1. Ideal-Squeeze Momentum … Everything here has a base rate in the tier-1 experiments.` | strike candidate 1 with `retired 2026-09-04 — signal dead three ways (S1, S1b-v2, S2(B)-v2)`; mark 2 as `System 1` and 3 as `paper log only` |
| C29 | `docs/QUANT_DESK_PROGRAM.md` §0 table | `27 clean-room indicator specs … 18 course distillations … 9 textbooks inventoried (not yet distilled)` | `as of 2026-08-26 — now 31 / 25 / 35 notes (INDEX.md)` |
| C30 | `INDEX.md` line 49 last sentence | `S2–S6 not yet run.` | `S3, S5, S6 not yet run (S3 folded into System 1; S6 narrowed and last — PROGRAM_REVIEW §2).` |
| C31 | `INDEX.md` line 51 | `then the research queue — S3 exit ladder, S4 extension to 2007–2016, S5, and S6` | `then the PROGRAM_REVIEW §2 queue: S4-ext 2007–2016 → template-(o) pass on S2/S4 → System 1 → family D → squeeze-as-vol (one arm) → S6 narrowed` |
| C32 | `INDEX.md` line 29 | `three pre-registered experiments` | `eight HYPOTHESIS files (S1, S1b, S1b-v2, S2, S3, S4, S5, S6); S1, S1b-v2, S2, S4 run` |
| C33 | `INDEX.md` line 16 vs 47 | `≈ 515 Q` / `≈ 700 Q` | one number, from `grep -c` of the 32 files |
| C34 | `docs/SIGNAL_RESEARCH.md` §6 | S1–S3 only; `predicts forward realized-vol expansion and directional continuation` | add status per study (S1 dead; S1b withdrawn; S1b-v2 dead; S2 A′ alive/(A) parked/(B)-v2 dead; S4 routers dead, four rules; S3 folded into System 1; S5 parked; S6 narrowed) and drop `and directional continuation` |
| C35 | `research/S3-exit-ladder/HYPOTHESIS.md`, `S5-…`, `S6-…` status lines | `PRE-REGISTERED` | S3: `PRE-REGISTERED — redirected 2026-09-04: no squeeze premium to harvest; exit question moves to System 1 (PROGRAM_REVIEW §2 item 3)`; S5: `… parked — no minute lake under the freeze`; S6: `… narrowed per HORIZON §5a to credit-side arms + (d), run last, against an external "closed" verdict` |
| C36 | `research/S4-regime-classifier/RESULTS.md` Disposition "Next (iii) S6 intraday"; `docs/TEXTBOOK_DOCTRINE.md` §6.4 row 1; `docs/REGIME_PLAYBOOK.md` §11.5 Tsay/Kaufman/Machine Trading rows; `docs/HORIZON_AND_FEASIBILITY.md` §7 Q5 | `(iii) S6 intraday`; `open — S1b-v2 decides`; `ingest … first`, `verify on ingest`, `not yet`; `defaults to a day-block bootstrap (S1b §5)` | append `(S6 narrowed and last — PROGRAM_REVIEW)`; `closed 2026-09-04 — S1b-v2: no sqz_len or red-dot-count effect (ρ ≤ 0.004; P(target) 0.345–0.355)`; `ingested 2026-09-04 — see TEXTBOOK_DOCTRINE §6`; `S1b-v2 §5 reports day/week/month clusters; the unit is still an operator setting` |
| C37 | `PROGRAM_REVIEW` §2 (27+ → 26 issues); `INDEX.md` 17 / `INVENTORY.md` 61 (≈ 1,900 → per-report counts); `REGIME_PLAYBOOK` §11 (iv) (premium −0.08 → 0.00 for row 8); `PROGRAM_REVIEW` §0 row 17 (`≈ 0.35 / 0.57 in every regime` → `0.30–0.39 / 0.55–0.59 across regimes and arms; 0.317 in negative gamma`); `S4/TRIAL_LEDGER.md` (≈14 → 13 rolls, and add the 13 to an S4 total); `S1b-v2/RESULTS.md` and `S2/RESULTS.md` Run 4 (one line each reconciling 49,894 → 49,344 and → 48,646); `INDEX.md` table (add the `domains/technical-systems/books/` row, 5 notes) | as quoted | as bracketed |

## 6. ATLAS §8 and QDP §3 — status against the results

| ATLAS # | Status | Evidence |
|---|---|---|
| 1 ideal vs non-ideal | **Answered — no** (daily, direction) | S1b-v2 F3 0.357/0.335 vs F1 0.352/0.350; MFE by arm computed (outcome d) but not published — publish from the event table, zero trials |
| 2 tier-3 with stack ≥ ideal | **Answered — no effect** | S1b-v2: tier_max black −0.2 bp / red −6.1 / orange +5.3 bp; P(target) 0.349–0.355 |
| 3 bars-to-inflection ∈ [8,10] | Open | not measured (Stats-tool numbers only) |
| 4 histogram sign ≥ 65% on index ETFs | Mostly answered (universe: no edge over control); ETF slice not reported on the correct event | S1b ETF slice (507 fires, P 0.34) is on the downgrade bar; re-cut from `s1b2_events`, zero trials |
| 5, 6, 7 Big 3 | Open — ports retired; void as build items | PROGRAM_REVIEW §5 |
| 8, 9 Squeeze Intel | Open; archive n = 26 (< 60 threshold) | PROGRAM_REVIEW §2 family C |
| 10, 11 QuantPivots / IC at H2/L2 | Open; S4 row 6 (quiet range, +gamma) IC edge nil is adjacent evidence | S4 RESULTS row 6 |
| 12 rotation repaint | Void — Rotation port retired | PROGRAM_REVIEW §5 |
| 13 triple squeeze | Partially answered — same-day breadth of fires adds nothing (ρ −0.003; S1b "index-squeeze days" +2 vs +4 bp); sector-level untested | S1b-v2 §3 priors |
| 14, 21, 25 intraday | Open; run against the horizon "closed" verdict, S6 last | HORIZON §5a |
| 15 Sushi zone / 52-wk range | Open | — |
| 16, 17 HiLo / TM score | Void as build items (ports retired); open as questions | — |
| 18 ideal fires by IV pctile → realized/implied | Partially: IV-pctile has no *directional* effect (ρ −0.023); the vol-event version is queue item 5 | S1b-v2; PROGRAM_REVIEW §2 |
| 19, 20 Voodoo | Open | — |
| 22 Momo proxy | Partially: momentum-following +6/−7 bp by gamma regime (S2 exploratory), not the Momo bar itself | S2 RESULTS exploratory |
| 23, 24 Top Hat / VScore | Open, low priority | — |

QDP §3's H1, H3, H4, H6, H8, H9, H12 map to the same rows: H1 answered (no), H4 mostly answered, H3/H6/H8/H9 open, H12 void. QDP §3's word "pre-registered" is false for all seven.

*Ends. Ten-line summary: F1 (trial count 14/18/19/26) and F2 (chart gate ran a different test than registered; six of 44 unverifiable; recall only within 85–88% of two name-years) are DECISIVE for the deflation and conformance claims the review rests on. F3–F8 are MATERIAL: the review's standing rules are not in the template; INVENTORY and S1b RESULTS still say S1b was cleared/adjudicated the fire; "every IV quintile" overstates S2; System 1's data coverage, the S4-ext spot source, family D's earnings field and S4's registered run 2 contradict the research files; rule (ii) is labelled measured on a non-spec encoding; QDP §§2–4, INDEX, SIGNAL_RESEARCH and the S3/S5/S6 status lines still carry the superseded plan. F9–F10 are MINOR count and ordering defects. Measured numbers are consistent everywhere; the S1b withdrawal is the model to copy. 37 corrections listed with replacement text.*

---

## 7. Application record — 2026-09-04 (coordinator instruction; two rulings from the operator's assistant)

**Rulings applied everywhere the quantities appear.** (1) Trial convention = **arm × block** (template (b)): S1b 12, S1b-v2 12, S2(B) v1 1, S2(B)-v2 1 → **squeeze-fire family = 26**; every "18"/"19" family count replaced; convention sentence added to `S1b-v2/HYPOTHESIS.md` §5, `S1b-v2/TRIAL_LEDGER.md` and template (b); CEMETERY S1b row "2" → 12. MinBTL at N = 26, SR 1 = 4.06 years (E[max] 2.014) — the 5.5-year training block still clears it. (2) Chart-gate wording rewritten to what ran (precision check of the code's 44 dates: 38 exact, 2 within one bar, 4 by eye from inline images; recall only inside screenshot windows SPY 88% / NVDA ≈ 85% / others 100%; registered operator count ±15% NOT performed as written; verdict PASS-with-scope, not "0 missed"; holdout-date inspection disclosed in RESULTS).

**Files changed (18):** `research/CEMETERY.md` (C1, C2, C3, C5, C10 + dated note); `research/S1b-v2-squeeze-fire-taught/{HYPOTHESIS,RESULTS,TRIAL_LEDGER}.md` and `gate/GATE_2025_CHART_COUNT.md` (C4, C7, C8, C10, C11, C18, C37 pooled-n); `research/S1b-squeeze-fire/RESULTS.md` (C17, strike-through + amendment notes, append-only respected); `research/S2-gex-proxy-regime/{HYPOTHESIS,RESULTS,TRIAL_LEDGER}.md` (family 26, gate wording, status line, Disposition strike-through, Run 4 reconciliation line); `research/S4-regime-classifier/{HYPOTHESIS,RESULTS,TRIAL_LEDGER}.md` (C22, C24 run-2 amendment, C36, C37 13-roll total); `research/S3-exit-ladder/HYPOTHESIS.md`, `S5-timeframe-velocity/HYPOTHESIS.md`, `S6-zero-dte/HYPOTHESIS.md` (C35 status lines); `templates/HYPOTHESIS_TEMPLATE.md` (C6, C12: convention in (b), three cluster units in (i), three fill rungs in (k)); `docs/HORIZON_AND_FEASIBILITY.md` (C13 §5 status column re-checked, S1b row and §7 Q2/Q5 gate and cluster wording); `docs/ZERO_DTE_PLAYBOOK.md` (C14 ⚠ contradiction in §0; §7 status note); `docs/QUANT_DESK_PROGRAM.md` (C15 reachability clause in §7; C26 §2 step 2; C27 §3 build order and H-list; C28 §4 candidates; C29 §0 dated counts); `docs/REGIME_PLAYBOOK.md` (C15 open cost-admissibility row in §8; C19; C20; C25; C36 §11.5; C37 row (iv); §9 gate wording); `INDEX.md` (C9, C30–C33, C37: evals count, technical-systems/books row, verification-item count, family count, queue); `docs/SIGNAL_RESEARCH.md` (C34); `docs/TEXTBOOK_DOCTRINE.md` (C36 §6.4 row 1 closed); `domains/technical-systems/simpler/ATLAS.md` (§8a status table appended; §5 "ideal scarcity" row annotated).

**Not applied, with reason.**
- `docs/PROGRAM_REVIEW_2026-09-04.md` — excluded by the coordinator (being superseded). It still reads "19 trials" (§0), "27+ issues" (§2), "every IV quintile" (§0 row 12, §3), "in full" (§3), "SPY needs no new source" (§2), "chart-conformed 44/44" (§0), "≈ 0.35 / 0.57 in every regime" (§0 row 17). The synthesis that replaces it should carry C10, C20, C21, C23 and C37.
- Template items (p) composite-vs-conjunction and (r) censoring disclosure, and Carver's one-third budget / 40–50% haircut (HORIZON §5): not added — they need operator numbers (c, k) and were outside the corrections table; recorded as open in HORIZON §5 and in the new PLAYBOOK §8 row.
- The registered chart count (C7's "run it on one name-year") — operator action, not a file edit.
- The 550 / 713 / 1,248 dropped-event reconciliations (C37) — need the parquet files, which are not in the repo; the RESULTS lines now say the gaps are unreconciled rather than implying a cause.
- `research/S1b-squeeze-fire/RESULTS.md` pooled n (33,125 vs 33,156) — left as is; the study is withdrawn and the gap is the same feature-missingness class as S1b-v2's 550.
- CEMETERY row order — not re-ordered (append-only); the dated note records the insertion defect and the rule going forward.
