# Template item (o) conformance pass — S2 and S4 · 2026-09-05

*Ordered by `docs/PROGRAM_AUDIT_2026-09-04.md` decisive finding 1 ("Run the template-(o) pass on S2 and S4 and recompute row 4a on spec band math before it is quoted again") and by the corrected-direction table, weeks 1–2. Item (o) is `templates/HYPOTHESIS_TEMPLATE.md`; the reference implementation of a passing gate is `research/S1b-v2-squeeze-fire-taught/code/s1b2_fire.py test-spec`; the failure mode is `research/S1b-squeeze-fire/HYPOTHESIS.md` Amendment 2.*

**Scope.** Read-only on every result. Two `test-spec` commands were added (`s2_gex.py`, and a new `s4_row4a_recompute.py`); no measurement code was changed, no RESULTS number was rewritten, no holdout was opened. The S4 row-4a recompute is a **correction of an existing measurement**, pre-registered as such by `S4/HYPOTHESIS.md` run-2 amendment (2026-09-04) — *"if only the `sqz` column changes, the re-read of run 1's row 4a is disclosed as a correction, not charged as a trial."* It takes no ledger row.

**Verdict in one line.** S4's row 4a is confirmed non-conformant and the correction removes the claim that rested on it: **+0.22 SD (n = 63) → +0.14 SD (n = 105), CI now spanning zero under run 1's own recipe, and no longer distinguishable from row 1.** S2 passes on sign convention, interpolation and look-ahead, and fails on two code defects — the documented ORATS overflow filter is absent, and a gamma tangency is counted as a crossing — but the more serious S2 finding is structural: **the code that produced the operative regime label is not in the repository at all**, so item (o)(1) cannot be evaluated for the artifact every downstream claim uses.

Artifacts and hashes at the time of this pass:

| file | sha256[:16] | note |
|---|---|---|
| `research/S2-gex-proxy-regime/code/s2_gex.py` | `17cb665ce51a4abb` | was `d0091c4e054f2b3f` before the `test-spec` command was appended; the old hash is the one in `data/s2_gamma_daily.parquet.meta.json` |
| `research/S4-regime-classifier/code/s4_classifier.py` | `02c5d1444d0bf474` | unchanged; matches `s4_daily.parquet.meta.json` |
| `research/S4-regime-classifier/code/s4_row4a_recompute.py` | `0dd1fac3b9b2e8db` | new |
| `research/S1b-v2-squeeze-fire-taught/code/s1b2_fire.py` | `19f8396a08364b30` | unchanged; the tier classifier is **imported** from it, not re-derived |
| `lake/s2/gex_strikes.parquet` | `3b1e8a6141721086` | matches `s2_gamma_daily.parquet.meta.json` |
| `research/S2-gex-proxy-regime/data/s2_gamma_regime.parquet` | — | **no `.meta.json`, no code hash, no input hash** |

---

## Task A — S2

Commands: `python s2_gex.py test-spec` → **14 of 18 checks pass**; 4 failures, all real.

### A1. FAIL (structural) — the operative regime label has no code in the repository

`RESULTS.md` Run 1 says the shipped construction was wrong and retired:

> *"A first version using the static cumulative-OI crossing **was wrong** … and is retired; only the re-priced profile is used."*
> *"Code `code/s2_gex.py` **+ the inline profile script**; table `data/s2_gamma_regime.parquet`."*

The inline profile script is not in `code/`, and it is the one that matters. Confirmed by hash: `s2_gex.py` as shipped (pre-edit `d0091c4e054f2b3f`) is exactly the `code_sha256` recorded in `data/s2_gamma_daily.parquet.meta.json`, i.e. the shipped file is the producer of the **retired** table. `data/s2_gamma_regime.parquet` — the operative one — carries no meta file at all.

Everything downstream consumes the operative table: `s2_partB_v2.py --regime data/s2_gamma_regime.parquet` (S2 Run 4), `s4_classifier.py --gamma s2_gamma_regime.parquet` (S4 run 1, hence rows 1/4a/6/7/8/13 and playbook §11 rules (i)–(iv)), `REGIME_PLAYBOOK.md` §9 and §11, `ZERO_DTE_PLAYBOOK.md` §7, `courses/fly-notes-and-hg-sg-webinar-2024.md`.

Consequences:
- **(o)(1) cannot be evaluated for the operative label.** There is no code to read against §2. §6's *"scripts; hashes filled at run time"* is unmet for the artifact that carries the whole gamma family.
- The audit's finding 1 was *"no (o) pass on S2 or S4"*. It is stronger than that: **the operative S2 artifact is not reproducible from the repository.**
- Partial mitigation: the ±10% re-pricing grid it was interpolated from survives as `lake/s2/gamma_profile.parquet` (602,112 rows; `j ∈ [−10, +10]`, `s_hyp`, `net_gamma`, `call_gamma`, `put_gamma`). Only the Black–Scholes re-pricing step that produced the grid is missing. Re-deriving the label from the grid is a small job; re-deriving the grid is not.
- Second-order hazard: the shipped `s2_gex.py build` still runs, still writes a table with the same column names, and produces a regime that agrees with the operative one on only **17.1%** of the 33,464 shared ticker-days (the static cumulative-strike crossing is anti-correlated with the re-priced spot crossing). Nothing in the file says it is retired. Anyone re-running it would silently rebuild the wrong regime.

### A2. PASS — sign convention per option type

Spec: `skills/spotgamma/SKILL.md` §1, *"Index convention: calls → dealer long gamma (+), puts → dealer short gamma (−)"*; HYPOTHESIS §2, *"call-side gamma; put gamma by parity; put sign −"*.

*Shipped code.* `net = call_goi − put_goi`; the per-strike inputs are non-negative magnitudes (negative share 4.4e-5 / 8.2e-5, and every negative sits inside the overflow garbage of A4). `test-spec` (1a)–(1e) all PASS: a calls-only book gives net > 0, a puts-only book net < 0, `put_gex_usd` carries the minus sign, `net` is exactly Σcall − Σput, and `net_gex_usd = γOI × 100 × spot² × 0.01` — SpotGamma's "$ per 1% move".

*Operative table* (behavioural, since there is no code): net gamma is monotone increasing in hypothetical spot on **99.8%** of SPX_CPLX days (`gamma_dn5 < gamma_up5`; means −4,568 vs +2,760), which is the signature of calls-long/puts-short. `regime` equals `sign(gamma_at_spot)` on 99.97% of rows and agrees with `sign(spot − zero_gamma)` on 99.4% of rows that have a crossing. Published A′ reproduces exactly from it: next-day |move| 82 bp negative-gamma vs 36 bp positive, n = 889 / 1,545 — RESULTS' figures to the basis point.

*Unstated assumption to record.* `skills/spotgamma/SKILL.md` §4 gotcha 2: SpotGamma's **Equity Hub** (single-stock) model uses a *different* sign convention (the GEO panel showed Call Gamma and Put Gamma both negative). S2's proxy is index-convention throughout. Harmless today — all seven roots are index/ETF and part (A) is parked — but part (A)'s single-name comparison against the 117-name Squeeze Intel archive **must not** be run against Equity Hub signs without conversion. This belongs in §2 and is not there.

### A3. PASS — Zero Gamma is an interpolated crossing, not a nearest-strike snap

*Shipped code.* `zero_gamma()` interpolates linearly between the bracketing points. `test-spec` (2a) PASS on a ladder whose exact crossing is 103.0 between strikes 100 and 105 — the function returns 103.0; (2b) PASS — it is neither bracketing strike; (2c) PASS — with several crossings the one nearest spot is returned.

*Operative table.* Also interpolated, and not snapped to the 1%-step re-pricing grid: `zero_gamma/spot − 1` lies off the grid nodes on **100%** of rows (median offset 0.253 of a cell, quartiles 0.125 / 0.379 — the uniform-within-cell distribution interpolation produces; 0 rows within 1e-6 of a node).

*But the two are different objects.* The shipped function cumulates gamma over ascending **strikes** at today's spot; the operative one re-prices the book across hypothetical **spot** levels and finds where net gamma crosses zero. Only the second is SpotGamma's Zero Gamma and HYPOTHESIS §2's intent (*"spot where cumulative signed gamma crosses zero"* — §2's wording is ambiguous between them, and the shipped code took the wrong reading). RESULTS already caught this; item (o) would have caught it before the first run.

### A4. FAIL — the documented `|x| > 1e6` overflow filter is not applied anywhere in S2

`sources/data-lake/LAKE_ACCESS.md`: *"⚠ `net_gamma_oi` contains overflow garbage (−1.29e36 on SPY 2025-06-04) — **filter |x| > 1e6 before use**."* `s2_gex.py` contains no such filter, in `daily_levels`, in `zero_gamma`, or in `build`.

The garbage is present in S2's actual input, `lake/s2/gex_strikes.parquet`:

| | count |
|---|---|
| strike-rows with \|γOI\| > 1e6 (max 1.28e43) | 1,660 of 6,779,635 |
| **contaminated ticker-days** | **364 of 28,918 (1.26%)** |
| by root | SPX 204 · SPXW 88 · NDX 22 · XSP 21 · SPY 16 · QQQ 12 · IWM 1 |
| by year | concentrated 2020 (51), 2021 (105), 2022 (143) |

It propagated straight into the artifact the shipped code produced, `s2_gamma_daily.parquet`: **611 of 33,754 rows (1.8%)** have |net_gamma_oi| > 1e6, and **386 of those lose Zero Gamma entirely** (NaN → `regime = 0`, i.e. the label is destroyed, not merely distorted). 250 contaminated rows are `SPX_CPLX`, and **all 250 fall inside the 2016-07 → 2026-06 window S4 uses** — 10.2% of that ticker's days in that window.

`test-spec` reproduces the mechanism on synthetic bars. Injecting one 2.3e42 strike — the magnitude actually observed on SPY 2020-08-07 — at a strike that is not otherwise the Put Wall:

- (6a) FAIL — Zero Gamma 103.0 → **NaN**
- (6b) FAIL — net gamma +3 → **−2.3e42**
- (6c) FAIL — Put Wall 90 → **105** (the garbage strike becomes the level)

**Effect on the numbers the desk is quoting: none — by luck, not by design.** The re-priced profile is built from the integer OI columns (`call_oi` / `put_oi`) and a Black–Scholes gamma, never from the vendor's γOI, so the garbage could not reach it: max |gamma_at_spot| = 6.47e5, zero rows above 1e6. The defect is latent in the shipped code and realised only in the retired artifact. It becomes live the moment anyone re-runs `s2_gex.py build` or reuses `daily_levels` — which is what A1 makes likely, since the shipped file is the only S2 build code that exists.

*Adjacent, observed, not acted on:* `research/S1-surface-compression/HYPOTHESIS.md` states `net_gamma_oi` is *"nulled where |x| ≥ 1e6"*; `code/s1_pipeline.py` carries no such null. In S1's case it is harmless — the panel's `net_gamma_oi` is clean (0 of 4,528,291 rows exceed 1e6, the filter having been applied upstream at export) — but the stated filter is missing from the code there too. Same class of gap; flagged for the S1 owner, not changed here.

### A5. FAIL (latent) — a gamma tangency is counted as a Zero Gamma crossing

`test-spec` (4) FAIL. Cumulative gamma `[+2, 0, +3]` — touching zero and returning to the **same** sign — is reported as `n_zero_cross = 1` with a Zero Gamma at the touching strike. The detector tests `sign(cum[i]) != sign(cum[i+1])` and treats `sign = 0` as its own state; the guard `s[:-1] != 0` catches a zero on the *left* of a pair but not on the right. A zero-touch is not a regime change.

Severity low in practice (exact zeros are rare on float γOI data, and `n_zero_cross > 1` is already reported as a diagnostic), but it is a definition error, and it is precisely the "adjacent state change that must **not** be an event" that item (o)(2) exists to catch.

### A6. PASS — no future information enters the daily label

Four independent checks, all clean:

1. **Truncation test** (template item (l), run at S2 level): `test-spec` (8) PASS — rebuilding after dropping every later day leaves day *t*'s `spot`, `net_gamma_oi`, `zero_gamma`, `regime`, `call_wall`, `put_wall` bit-identical. Structural: `build` is per-(ticker, day) with no cross-day operation.
2. **Spot is contemporaneous, not forward.** corr(Δlog spot_t, Δlog SPY close_t) = **0.952**, against −0.053 at t−1 and −0.100 at t+1. Median spot/close − 1 = +0.032% (5–95%: −0.265% / +0.355%) — carry, matching RESULTS.
3. **The `_5d` columns are a near-expiry sub-aggregate, not a forward window.** `call_goi_5d ≤ call_goi` on 99.998% of rows and is zero on 79% of them.
4. **Open-interest timing runs the safe way.** |ΔOI_t| correlates +0.082 with total option volume at *t−1* and −0.004 at *t* — the OI stamped on date *t* reflects the prior session's settlement, so the label is stale/conservative, never forward-looking. Downstream, S4 and S2(B)-v2 join the day-*t* label to outcomes from *t+1*'s open, so the label leads its outcome by a full session with a further session of OI lag behind it.

### A7. PARTIAL — the (o)(3) event-rate gate

S2's "event" is a daily *state*, not a rare event, so the S1b-style per-name-year count does not transfer. The state rate is reported and reproduces the published figure: P(positive gamma) = **0.635** on SPX_CPLX 2016-07 → 2026-06 (n = 2,442) against RESULTS' 0.63.

The **external** half of (o)(3) — comparison against a count the operator makes outside the code — is S2's own part (A), the agreement test against SpotGamma's published Zero Gamma and walls. It is parked (RESULTS, 2026-09-03: the ground-truth archive starts 2026-07-27, the strikes end 2026-06-24) and cannot run inside the data freeze. **S2 therefore has no external conformance check and will not have one until post-June-2026 strikes exist.** That is a scope limit on every gamma claim, and it should be stated wherever the label is quoted rather than left in the (A) deferral note.

---

## Task B — S4, and the row-4a recompute

Commands: `python s4_row4a_recompute.py test-spec` → **8 of 8 pass** (four negative cases); `python s4_row4a_recompute.py run --panel … --gamma … --cboe …`.

### B1. FAIL, confirmed — row 4a's squeeze flag is not the Squeeze Ultra spec

`s4_classifier.py` lines 57–60:

```python
sd20 = c.rolling(20).std(ddof=0); atr20 = tr.rolling(20).mean()
s["bbkc15"]    = (2 * 2.0 * sd20) / (2 * 1.5 * atr20)
s["sqz_on"]    = (s["bbkc15"] < 1.0).astype(int)
s["sqz_tier2"] = ((s["bbkc15"] < 1.0) & (s["bbkc15"] >= 2.0 / 3.0)).astype(int)
```

Against `domains/technical-systems/simpler/indicators/squeeze-ultra.md` §3 there are **four** departures, exactly as the audit (decisive finding 1) and lens D F7 stated:

1. **L = 20, not 21.**
2. **No Bollinger basis at all.** The ratio compares band *widths*. That is equivalent to the spec's `Δ_k = BB_up − KC_up(k)` only if both bands share a basis — and the spec's deliberately do not (*"Keltner upper bands (SMA basis, EMA-smoothed true range — note the hybrid)"*). The spec's Δ_k carries an (EMA_L − SMA_L) term that this encoding discards entirely.
3. **Keltner shift is `SMA_20(TR)`, not `EMA_21(TR)`.**
4. **"In squeeze" is `tier ≥ 2`**, not the spec / operator ruling `tier ≥ 1` (BB inside the 2.0×Keltner — the black dot; `S1b/HYPOTHESIS.md` Amendment 2).

This is the *second* gap S1b Amendment 2 recorded ("S1b's band math was also not Squeeze Ultra's"), inherited by S4 and landing on a state variable rather than an event. It is **not** the S1b tier-boundary failure mode (an event firing at ~2% of the taught rate); the rate is the same order of magnitude, but the membership is not — see B2.

### B2. The flag is a different object, not a nearby approximation

SPY daily, 2016-07-11 → 2026-07-09, 2,513 days:

| | run 1 (L = 20 SMA ratio) | Squeeze Ultra spec (L = 21) |
|---|---|---|
| "in squeeze" share | 9.6% | **35.7%** |
| tier-2 flag share | 8.4% (212 days) | 13.4% (333 days) |

Spec tier shares: 0 → 64.3% · 1 → 18.8% · 2 → 13.4% · 3 → 3.6%.

Overlap of the two tier-2 flags: both **116**, run-1 only **96**, spec only **217** → **Jaccard 0.270**. The two columns agree on barely a quarter of the days either one calls a mid-tier squeeze. The "in squeeze" share is out by **3.7×**, entirely because run 1 does not count the black dot.

This is the (o)(3) rate report for S4, and the gap *is* the finding.

### B3. Row-4a membership moved by more than half

| | days |
|---|---|
| row 4a under run 1 | 83 |
| row 4a under spec | 127 |
| in both | 57 |

Rows that moved (run-1 row → spec row): `1→4a: 64` · `4a→1: 26` · `3→4a: 6` · `3→1: 11` · `6→15: 35` · `7→15: 33` · `9→14: 1` · `15→6: 1`.

**The correction is not confined to row 4a.** Because `sqz_on` also changed, rows 1, 3, 6, 7, 14 and 15 all change membership — 68 days leave rows 6 and 7 for row 15 (= 4c). Only rows **1 and 4a** are re-read below, because both are cells `RESULTS.md` already reported and re-reading them is a correction. Rows 6, 7 and 15 are deliberately **not** re-read: that would be new measurement, and the brief and the run-2 amendment both confine this pass to row 4a. **Their published numbers should now be treated as computed on a non-conformant `sqz` column and marked provisional until someone registers that work.**

### B4. Row 4a — before and after

Identical on both sides: window, inputs (`panel.parquet`, `s2_gamma_regime.parquet`, `cboe_wide.parquet`), family outcome definitions, subset rule and CI recipe. Only the two squeeze columns differ. The tier classifier is **imported** from `s1b2_fire.per_ticker`, not re-derived.

Statistic (S4 run 1's own, identified by reproduction): conditional **mean** of the family outcome in daily-SD units, over days where all four family outcomes are defined; CI = day-block bootstrap, block 10 (the outcome horizon), 1,000 draws, seed 7, 2.5/97.5 percentiles.

*Baseline fidelity.* The BEFORE column reproduces `RESULTS.md` run 1 exactly on the point estimates — +0.219 / −0.219 / +0.218 / −0.120 against the published +0.22 / −0.22 / +0.22 / −0.12 at n = 63 — and the CIs to within bootstrap noise (PREMIUM [+0.11, +0.31] identical; LONG [−0.04, +0.46] against the published [−0.01, +0.45]). Row 1 also reproduces (−0.098 / +0.108 / −0.080 → published −0.10 / +0.11 / −0.08). The recipe is therefore correctly identified and the before/after comparison is internally exact.

| row 4a · +gamma, bull stack, tier-2 squeeze | n | LONG | SHORT | PREMIUM | FADE |
|---|---|---|---|---|---|
| **BEFORE** — run 1, L = 20 SMA ratio | 63 | +0.22 [−0.04, +0.46] | −0.22 | **+0.22 [+0.11, +0.31]** | −0.12 [−0.31, +0.15] |
| **AFTER** — Squeeze Ultra spec, L = 21 | **105** | **+0.02 [−0.30, +0.28]** | −0.02 | **+0.14 [−0.02, +0.27]** | −0.03 [−0.20, +0.09] |

The corrected cell under the three clustering units the standing rule (template item (i)) requires:

| | day | ISO-week | month |
|---|---|---|---|
| PREMIUM, BEFORE | [+0.14, +0.29] (63) | [+0.11, +0.31] (32) | [+0.10, +0.32] (22) |
| **PREMIUM, AFTER** | [+0.05, +0.21] (105) | [+0.03, +0.24] (55) | [+0.02, +0.25] (36) |
| **LONG, AFTER** | [−0.17, +0.20] (105) | [−0.27, +0.26] (55) | [−0.32, +0.27] (36) |

**Honest note on the two CI constructions, because they disagree.** Run 1's own recipe — a contiguous *block* bootstrap of 10 within the subset — now puts zero inside the PREMIUM interval. The *cluster* bootstraps, which resample whole date-clusters, do not. On a single-name index series the "day" cluster holds one observation, so that column is an iid bootstrap, which item (i) admits as a **diagnostic only**; the week (55) and month (36) clusters are the meaningful ones and they keep +0.14 off zero, with a lower bound of +0.02–0.03. Neither construction is cherry-picked here: the like-for-like comparison against the published claim is the day-block one, and it fails; under cluster resampling the effect survives in badly weakened form. **No CI construction restores +0.22.**

Row 1, for context — essentially untouched, so playbook rule (i) stands:

| row 1 | n | LONG | SHORT | PREMIUM | FADE |
|---|---|---|---|---|---|
| BEFORE | 1,096 | −0.098 [−0.22, +0.01] | +0.098 | +0.108 [+0.05, +0.16] | −0.080 [−0.15, −0.01] |
| AFTER | 1,070 | −0.091 [−0.22, +0.03] | +0.091 | +0.110 [+0.05, +0.17] | −0.082 [−0.15, −0.01] |

### B5. What the correction does to the claims that rest on it

**Playbook §11 rule (ii)** — *"positive gamma + tier-2 squeeze: short premium (+0.22, n = 63) — the coil is a premium-selling state"* — becomes **+0.14, n = 105**, with the CI as run 1 constructed it spanning zero.

The substance of rule (ii) was never the level; it was the *increment over row 1*, the parent state. On spec band math:

- row 1 PREMIUM = **+0.110** [+0.05, +0.17]
- row 4a PREMIUM = **+0.140** [−0.02, +0.27]

an increment of **+0.03 SD** with a confidence interval many times its own width. **Rule (ii) has no measured increment over rule (i).** It should be demoted to "the coil state is not distinguishable from the default positive-gamma bull state" rather than re-quoted with a new number — quoting "+0.14" as a standalone premium-selling edge would repeat the original error at a smaller magnitude, because the days in question are already inside row 1's own population.

**The "long is borderline" reading of row 4a is gone.** +0.22 [−0.01, +0.45] → **+0.02 [−0.30, +0.28]**. Nothing in the corrected cell supports a directional lean, and the S1/S1b/S1b-v2 conclusion that the squeeze carries no direction is now consistent at the index level too.

**Unrepaired by this correction, and inherited unchanged:**
- The whole-sample / spent-holdout objection (audit finding 1). The corrected cell still spans 2016-07 → 2026-07 and still contains the block the plan called System 1's holdout.
- No deflation. No family trial count, no DSR, no CPCV, no BHY for this cell.
- Sample shape. n = 105 is 105 *overlapping* 10-day windows across 36 months — roughly 10–36 independent bets, not 105. The larger n is not more evidence; it is the same decade re-partitioned.
- Rows 6, 7, 15 (B3) were also computed on the non-conformant column and are now provisional.

---

## Item (o) scorecard

| | (o)(1) code implements the named spec verbatim | (o)(2) `test-spec` with a negative case | (o)(3) measured rate, compared externally |
|---|---|---|---|
| **S2** | **FAIL** — the operative label has no code (A1); the shipped code implements the retired reading of an ambiguous §2 (A3) | **FAIL** — gate now exists (14/18) and reports 4 real defects: A4 ×3, A5 ×1 | **PARTIAL** — internal state rate reported and reproduces (0.635 vs 0.63); the external check *is* part (A), parked and unrunnable inside the freeze |
| **S4** | **FAIL** — confirmed on all four departures (B1); corrected out-of-place, not silently | **PASS** — 8/8, four negative cases (tier-3 is not tier-2; tier-1 is in-squeeze but not tier-2; warm-up never fires; the run-1 ratio flag must *disagree* with the spec tier) | **PASS as a report** — 9.6% vs 35.7% in-squeeze, Jaccard 0.270; the gap is the finding |

## Recommended follow-ups (none applied here)

1. **S2, blocking:** recover or rewrite the re-pricing script, hash it, and write a `.meta.json` beside `s2_gamma_regime.parquet`. Until then every gamma-family claim rests on an unreproducible artifact. `lake/s2/gamma_profile.parquet` makes the last step cheap; the BS re-pricing step is the real work.
2. **S2:** apply the `|x| > 1e6` filter in `daily_levels`/`build` and fix the tangency guard, then re-run `test-spec` to 18/18. Mark `s2_gex.py`'s static-crossing path as retired in the file itself, or delete it — its regime disagrees with the operative label on 83% of days and nothing in the code says so.
3. **S2 §2:** record the index-vs-Equity-Hub sign-convention split as a stated assumption, so part (A)'s single-name comparison cannot be run against the wrong signs.
4. **S4:** correct playbook §11 rule (ii) to "no measured increment over rule (i)" and carry the n = 105 / +0.14 / CI-spans-zero line beside it; mark rows 6, 7 and 15 provisional pending a registered re-read.
5. **Program:** the corrected row 4a does not change the audit's direction. It removes one of the four rules the audit already called post-hoc and undeflated, which strengthens rather than weakens decisive finding 1.

---

## Status update — 2026-09-05 (later the same day)
A1 (S2 producer) **closed** by `research/S2-gex-proxy-regime/HYPOTHESIS.md` Amendment 3: step 2 reconstructed and verified to 33,461/33,464 rows (the 3 misses are operative-table NaN defects); step 1 recorded as lost; v2 producer written, spec-tested, hashed, and adopted — 95.1% SPX-complex regime agreement with the frozen v1, disagreement confined to the knife-edge (median 0.22% from Zero Gamma). A4 overflow filter: applied in v2. `s2_gex.py build` marked retired. S7 prerequisite 1 satisfied.
