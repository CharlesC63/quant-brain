# S13 — The directional assembly line: fourteen library-taught directional rules over the universe, one pipeline, one counted batch
Status: **RUN 2026-09-07 — A1 on train: no rule passes H1 with the batch deflation (best: the early entry's short side, stop-only, +29.9 bp, p 0.132 vs the best-of-batch null, DSR 0.16); CEMETERY; A2 not run; provisional pending the chart check of the S12 fills — see RESULTS.md** · Registered: 2026-09-07 · Owner: operator · Trial budget: **14 rules × train = 14 trials, + validation for survivors** · Family: **directional batch** (new; N = 14 at registration); the six squeeze-conditioned rules also increment the **squeeze-fire** family (30 → 36) under DG-9 (iii) · Plain name: **the directional assembly line**

## 0. Why this study exists
The operator (2026-09-07): *"determine an optimal directional strategy for the universe we have … we should run it like OptionsRR, an automated assembly line."* OptionsRR's assembly line ran 28 trials and none passed (`docs/PROGRAM_AUDIT_2026-09-04.md`); the doctrine's diagnosis is not that it automated but that it did not count: "it typically takes about 20 such iterations to discover a (false) investment strategy" [A1 p.140], and the best of N noise rules centres well above zero [Aronson p.286–294]. This line automates the *same* pipeline for every candidate and **counts every candidate**: one entry table per rule, one exit battery, one cost ladder, one set of cluster intervals, BHY across the batch, the best-of-batch null, DSR at the batch's N. The candidates come from the library's taught rules and from the two descriptive leads S12 exposed — not from staring at outcomes. Choosing a rule by eye from the replay and then testing it would be the S1b/OptionsRR pattern and is not done.

**What the record already says.** Every daily squeeze object is dead on this lake (S1, S1b-v2, S10, S12); the any-day momentum-direction base rate at the +1.5 / −1 ATR barrier is 0.35 / 0.57 in every regime examined; the dealer-gamma label is a realized-vol regime. The prior for this batch is therefore "most cells will be near zero"; the value is the count, and the two leads get their honest test.

## 1. Claim
At least one of the fourteen pre-declared directional rules below, applied over the per-date universe on daily bars with next-open (or the taught limit) fills and the declared exit battery, earns a positive market-adjusted return per bet on the training block with the 95% interval excluding zero under all three clustering units at the 5 bp rung, survives BHY across the batch and the best-of-batch null, deflates to DSR ≥ 0.95 at N = 14, and keeps its sign on the validation block.

## 2. Event definitions — `code/s13_assembly.py` (rule registry; each rule cites its spec; `test-spec` with a negative case per rule family)
All rules read `lake/features/features_daily.parquet` (the S9 ports c2–c7 + the S12 per-bar columns + ADX/DMI(14), 10x, MACD 12/26/9 and Big 3 momentum, on split-adjusted bars; built by `docs/dashboard/build_features.py`), the per-date universe (raw close ≥ $10, 21-day dollar volume ≥ $10M, ATM IV present, not in a gap exclusion), the earnings exclusion (kink ≤ 15 bars with implied move ≥ 3%), and a 20-bar lockout per name per rule. Signal on bar t from completed bars; **fill at the next bar's open** unless the rule's taught fill is a limit (R1, R2). Sides: both unless declared.

| # | Rule (plain) | Signal on bar t | Side | Source |
|---|---|---|---|---|
| R1 | **21-EMA pullback outside a squeeze** | tier = 0 ∧ hist ≠ 0 ∧ close on the histogram's side of EMA21 → resting order at EMA21 for t+1, fills through the level (S12 fill model) | both | S12 control (i); Carter "buy the 21 EMA" [LT s16]; Horton's dark-green "buying the dip" label [SL p80] |
| R2 | **Early squeeze entry, short side** | the S12 fill with side −1 | short only | S12 RESULTS Run 1 (descriptive lead) |
| R3 | **Big 3 daily signal** | tier ≥ 1 ∧ 10x green ∧ EMA5 > 8 > 21 > 34 ∧ ADX > 20 ∧ +DI > −DI (bear: mirror with ADX > 20 — the cheat sheet's "ADX below 20" is the register's contradiction, resolved to the slides' "strong trend either way") ; first bar the conjunction turns true; the weekly leg is **not** implemented (declared) | both | `courses/big3-signals-and-squeeze-masterclass.md` §2a [SL p26–62; CHEAT p1, p3] |
| R4 | **Big 3 buy the dip in the zone** | B3Score > 14 ∧ tier ≥ 1 ∧ (close − EMA21)/ATR ≤ 1.25 (bear: < −14, ≥ −1.25) | both | `indicators/big3-squeeze.md` §3 BUYZONE / SELLZONE |
| R5 | **Big 3 slingshot** | tier ≥ 1 ∧ BullScore = 14 ∧ Diff < 0 ∧ Diff > Diff[1] (bear mirror) | both | `indicators/big3-slingshot-signals.md` §3 |
| R6 | **10x transition** | 10x green on t and yellow on at least one of t−1…t−3 (bear: red after yellow) | both | `courses/10x-formula.md` §2a, CHK p2–4 |
| R7 | **21-bar reclaim (HOLB / LOHB)** | ReversalBuy / ReversalSell | both | `indicators/momentum-continuation-reversal.md` §3.4 |
| R8 | **Momentum continuation** | MC buy / sell | both | same §3.3 |
| R9 | **True Momentum new cross** | newBull / newBear (weekly-honest) | both | `indicators/true-momentum.md` §3.2 |
| R10 | **HiLo Elite thrust flip** | thrust turns +1 / −1 | both | `indicators/hilo-elite.md` §3.5 |
| R11 | **RAF Pro scan signal** | RAFBuy / RAFSell with the defaults (fire from beyond ±1.2 with an Aim count) | both | `indicators/ready-aim-fire.md` §4 |
| R12 | **Top / Bottom Hat fade** | Top Hat (daily) → short; Bottom Hat → long | both (contrarian) | `indicators/top-hat.md` §8.1 |
| R13 | **Weekly ideal + daily fire** | fire ∧ weekly ideal bull → long; weekly ideal bear → short | both | `courses/multi-squeeze-pro-class.md` §2f; `indicators/multi-squeeze-ultra.md` §8.1 |
| R14 | **Fade the fire in negative gamma** | fire ∧ SPY dealer gamma < 0 → the side opposite the histogram | both (contrarian) | S2(B)-v2 (reversed effect); `docs/REGIME_PLAYBOOK.md` §11 rule 3 |

**Exit battery (declared, reported whole per rule; not a grid to search):** E1 the triple barrier +1.5 / −1.0 ATR14 from the entry price, 10 bars (S1b-v2's label, the common currency; its time-out counted by sign); E2 stop 2 ATR beyond the 21 EMA on a close, no target, 40 bars; E3 the same stop with a target at EMA21 ± 2.5 ATR; E4 the same stop with the histogram-inflection exit. E2–E4 are the S12 engine's cells (2.0, none/T2.5/INFL, 40), unchanged. Worst-case bar rule as S12.

## 3. Features frozen at the entry
None tested here (this is a rule batch, not an importance study); the S12/S9 clusters are available for a later meta-labelling study on any survivor.

## 4. Outcomes
As S12 §4: adjusted return per bet (side × log(exit/fill) minus the same-day universe median cumulative log return), at 0 / **5** / 10 bp per side + $0.01/share; ATR units; hit rate; holding period; entry-date / ISO-week / month cluster bootstraps; per side; years positive; PROM − biggest win; bets per year; HHI; for E1 also P(target first) against the 0.35 / 0.57 base rate. Regime splits (VIX bucket, SPY gamma sign, term sign) descriptive.

## 5. Method, arms and hurdle
- **A1 — the batch on train (14 trials, one per rule):** every rule × every battery exit; the 56 rule-exit tests; per-rule verdict.
- **H1 (a rule has an edge):** on at least one battery exit, mean adjusted return > 0 with the interval excluding zero under all three units at 5 bp; ≥ 70% of years positive; both sides positive in their own direction (single-sided rules as declared); month-clustered t ≥ 3 as the floor [HLZ]; **BHY q 0.05 across the 56 tests**; the best rule's statistic against the **best-of-batch null** (shared sign flips across all rule-exit series, 500 draws, p ≤ 0.05); **DSR ≥ 0.95 at N = 14** with the trial-SR variance taken from the batch (AFML 14: SR* = √V·[(1−γ)Z⁻¹(1−1/N) + γZ⁻¹(1−1/(Ne))]; PSR with the bet series' skew and kurtosis).
- **A2 — validation, frozen (one trial per survivor):** the surviving rule-exit pairs on 2022-01 → 2024-12; **H2:** sign kept with the month interval excluding zero at 5 bp; DSR recomputed at the family N in force.
- **Trial accounting:** directional batch 14 at A1 (+ survivors at A2); the squeeze-conditioned R2, R3, R4, R5, R13, R14 also count on the squeeze-fire family (30 → 36). **Reachability (j):** at N = 14, E[max] ≈ 1.77 trial-SDs → MinBTL ≈ 3.1 years at SR 1; the 5.5-year train clears.
- **Stopping rule:** the batch is final. No rule is added, re-parameterised or re-cut after the run; a new candidate is a new registration with its own count. This is the difference from OptionsRR's line.

## 6. Data & code
`lake/features/features_daily.parquet` (hash in the ledger row), entries `f82e9396ac53dcb5`, macro `lake/macro/macro_daily.parquet`, panel `5093886e8c141c09`; `code/s13_assembly.py` (rule registry + battery runner; imports the S12 engine `s12_exits.py` for E2–E4 and the statistics; `test-spec` on synthetic feature rows with a negative case per rule family; refuses without `--i-have-a-ledger-row`; validation needs the frozen survivor list; holdout refused). Hashes in the ledger row at run time; the 3.11 venv only.

## 7. What would kill it
1. No rule passes H1 → the library's daily directional rules have no edge on this universe at the desk's cost rung; the batch goes to the CEMETERY with the count (the likely outcome given the record).
2. A rule passes H1 but fails the best-of-batch null or DSR → the best of fourteen, not a discovery.
3. A survivor fails validation → a train artefact.
4. A survivor is single-block or single-regime (reported by year and regime) → fragile, stated.
5. R1 / R2 pass but only at mid → not a strategy.
6. The chart check of the S12 fills fails (R1/R2 share the fill model) → provisional until then.

## 8. Blocks and holdout
Train 2016-07 → 2021-12; validation 2022-01 → 2024-12 (20-bar embargo); *(Correction, data audit 2026-09-12: the recorded runs took the validation window from the bare block dates — no embargo was applied in `entries()`; S15 Run 3 holds 68 bets from 2022-01-05 → 01-31 — and their paths read up to 41 bars past the block end, into the next block or the holdout. The code now applies the 20-bar embargo through `s12_exits.block_calendar` and freezes paths at the block's hard end; the recorded results stand as run. `docs/DATA_AUDIT_2026-09-12.md` F3; S15 RESULTS, audit correction (2).)* holdout 2025-01 → 2026-06, opened once by the operator with its own ledger row. Re-cuts after opening are new trials.

## 9. Checklist (a)–(o)
**(a)** detrended per bet; base rate 0.35 / 0.57 for E1. **(b)** 14 rows before the run. **(c)** BHY across 56; t ≥ 3; DSR at N = 14. **(d)** no learner; no folds needed. **(e)** no re-fit cadence. **(f)** no parameter grid: every rule at its taught parameters; the battery is four declared exits. **(g)** per-date universe; ≥ 30 bets per rule-year reported; 5.5 years with bull, bear, sideways. **(h)** best-of-batch null in the WRC form. **(i)** three clustered intervals. **(j)** §5. **(k)** next-open fills; limits through the level; stops worst case; three rungs. **(l)** the feature table's truncation test inherited from S12 (`truncate-test` PASS) and S9 (`truncate-test` PASS). **(m)** zero free parameters per rule. **(n)** momentum rules: stop / reversal / time; R12 and R14 are fades (contrarian, reported as such; the stop is kept because the fade's mechanism is not an O-U fit). **(o)** each rule names its spec; `test-spec` with negatives; event rates per rule reported before outcomes in the ledger row's companion `rates` output.
