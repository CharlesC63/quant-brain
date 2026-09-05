# S2 — Dealer-gamma regime proxy from ORATS open interest, and its effect on squeeze fires
Status: **RUN 2026-09-03 — proxy built 2007→2026 (A′ internal validity strong); (A) PARKED - no post-2026-06-24 chain data will be bought until the system proves out (QDP s7, 2026-09-03); the 26-issue Squeeze Intel archive (2026-07-27 -> 09-02) is retained as the ground truth for the day it is; (B) run 2 WITHDRAWN as untested (Amendment 2 — wrong event); (B)-v2 run 4 on the taught fire falsified/reversed → CEMETERY; see RESULTS.md** · Registered: 2026-08-27 · Owner: operator · Trial budget: ≤ 8 variants (placeholder)

## 1. Claim
(A) A net-gamma-by-strike series rebuilt from ORATS EOD open interest under the index convention (calls → dealers long, puts → dealers short) reproduces the sign of SpotGamma's published regime (spot above/below Zero Gamma) on ≥ 80% of days and its Call/Put Wall within one strike on ≥ 60% of days, measured forward from 2026-08-25 on SPX/SPY/QQQ and the Squeeze Intel names. (B) Conditional on (A) passing, ideal-squeeze fires (Ultra definition) that occur with the underlying below its proxy Zero Gamma show larger 10-bar MFE and lower reversal frequency than fires above it.

## 2. Event definition
Proxy: for each (name, day) sum over strikes and expiries of `gamma × OI × 100 × spot² × 0.01 × sign` using `hist-eod-strikes` (call-side gamma; put gamma by parity; put sign −). Zero Gamma = spot where cumulative signed gamma crosses zero (interpolated); Call Wall = strike with max positive; Put Wall = strike with max negative. Squeeze fire event from `quant-research/indicators/squeeze_ultra.py` (ideal bull, daily). Universe as S1; no earnings within 10 bars.

## 3. Features frozen at event
regime = sign(spot − ZeroGamma_proxy) (−), distance to nearest wall in ATR (+ for continuation room), `net_gex / max_gex` (−), `iv30d/orFcst20d` (−), weekly squeeze tier (+), `contango` (−), day-of-week (no prior), OPEX week flag (−).

## 4. Outcomes
(A) daily agreement rates vs the SpotGamma Equity Hub export archived by the desk loop (`data/spotgamma/YYYY-MM-DD.csv`), by name and by month. (B) 10-bar MFE/MAE in ATR-14, P(+1.5 ATR before −1 ATR), bars-to-first-histogram-inflection; positive- vs negative-gamma buckets.

## 5. Hurdle
(A) 80% / 60% thresholds above (placeholders); if unmet, stop — the proxy is not a substitute and part (B) runs only on the true-export window when it reaches ≥ 120 trading days. (B) difference in P(+1.5 ATR first) ≥ 8 percentage points with bootstrap 95% CI excluding 0; holds in ≥ 4 of 6 three-year blocks.

## 6. Data & code
`hist-eod-strikes` 2007→ (large pull — batch by name; Data API token required); SpotGamma daily export from the desk loop; OHLCV from Massive. Scripts in `quant-research/research/S2/`.

## 7. What would kill it
(A) fails — OI-based proxy diverges from SpotGamma's inventory model (then the regime label needs their data and history starts 2026-08); (B) effect only in index ETFs, not single names; effect explained entirely by VIX level (control: regress out `contango`, `ivPct1y`); fires below Zero Gamma are rarer and mostly in drawdowns (survivorship of the regime).

## 8. Holdout
Proxy validation is inherently forward (no holdout). Part (B): train 2007–2021, validate 2022–2024, final 2025→ once.
Added 2026-08-27: part (B) folds are purged by date (drop training fires whose 10-bar outcome span overlaps any test fire — all names share the day's index return, so ticker grouping alone does not remove the leak) and embargoed ≥ 10 bars; the positive- vs negative-gamma MFE/hit-rate contrast is computed on detrended returns (or against a same-position-bias random rule), because fires below Zero Gamma cluster in drawdowns and a long-biased comparison across the two buckets otherwise inherits the drift difference [AFML p.131–136 (104–109) → domains/backtesting-and-validation/books/afml-part1-ch01-10.md; Aronson p.39–44 (23–28) → domains/backtesting-and-validation/books/aronson-part1-ch01-04.md]. Part (A)'s forward-only design is a walk-forward by construction — say so in RESULTS.md [AFML p.188–189 (161–162) → afml-part2-ch11-22.md].

---

## Amendment 2 — 2026-09-04 · Part (B) was run on the wrong event; withdrawn and re-registered as (B)-v2 **before any outcome is computed**

**Why.** Run 2 (ledger #2) used "S1b fires (F1, F2)". S1b Amendment 2 (2026-09-04) established that S1b's fire column was the red→black tier *downgrade* (97.3% of its events), not the fire; the operator's ruling and `indicators/squeeze-ultra.md` §3 define the fire as tier → 0 (green dot). The (B) CEMETERY row of 2026-09-03 therefore adjudicated the wrong event and is withdrawn as **untested**. The gamma label (A′) is unaffected — it was built from OI and never touched the fire column.

**(B)-v2 — registered now.** Same claim, same hurdle, correct event:
- **Event**: S1b-v2 fires (`research/S1b-v2-squeeze-fire-taught/`, events `19f8396a08364b30`, gate 2b-2 passed as a precision check of the code's 44 fire dates with scope — see that study's gate file), after the S1b-v2 universe/earnings/direction filters and 20-bar lockout. **Primary arm = F3 (`ideal_in_run`)** — the claim as written says "ideal-squeeze fires (Ultra definition)"; F1 (all fires) and F2 (stack agrees) are reported as secondary. Regime = `SPX_CPLX` label on the fire date (−1 below Zero Gamma, +1 above; the 9 zero days dropped).
- **Outcomes** (as v1): P(+1.5 ATR first) negative vs positive gamma, difference in pp with a day-block bootstrap 95% CI; adjusted 10-day return; MFE in ATR. Bull and bear separately and pooled.
- **Hurdle** (as v1 §17): difference ≥ +8 pp with the CI excluding 0; holds in ≥ 4 of 6 three-year blocks — with only 8½ years of fires the block test is run per calendar year and requires the sign in ≥ 6 of 9 years.
- **Blocks**: train 2016-07→2021-12 and valid 2022-01→2024-12 reported separately and pooled, as v1 did. Holdout untouched.
- **Multiplicity**: charged as one trial on the S2 ledger (#4) and one on the squeeze-fire family (now **26** under the arm × block convention — S1b 12 + S2(B) v1 1 + S1b-v2 12 + this 1; ruling 2026-09-04).
- **Conformance** (template (o)): inherits S1b-v2's three passed gates; the regime label is joined on `trade_date` only — no recomputation.

---

## Amendment 3 — 2026-09-05 · Template item (o) conformance pass (no outcome recomputed)

Ordered by `docs/PROGRAM_AUDIT_2026-09-04.md` decisive finding 1. Full report:
`research/CONFORMANCE_2026-09-05_S2_S4.md`. A `test-spec` command was added to `code/s2_gex.py`
(sha `17cb665ce51a4abb`; was `d0091c4e054f2b3f`, the hash recorded in
`data/s2_gamma_daily.parquet.meta.json`). No measurement code was changed, no RESULTS number rewritten,
no holdout opened. Not a trial.

**Result: 14 of 18 checks pass.**

**Passed.** (i) *Sign convention* — calls → dealers long, puts → dealers short, `net = Σcall_γOI − Σput_γOI`,
`$GEX = γOI × 100 × spot² × 0.01`; the operative table behaves the same way (net gamma monotone increasing
in hypothetical spot on 99.8% of SPX_CPLX days). (ii) *Zero Gamma is an interpolated crossing, not a
nearest-strike snap* — exact on synthetic ladders, and the operative table's Zero Gamma lies off the 1%
re-pricing grid on 100% of rows. (iii) *No future information* — an S2-level truncation test (template item
(l)) is bit-identical; spot is contemporaneous (corr 0.952 at lag 0, ≈ 0 at ±1); the `_5d` columns are a
near-expiry sub-aggregate, not a forward window; OI is stamped one session late, so the label is
conservative. (iv) State rate reproduces: P(positive gamma) = 0.635 on SPX_CPLX 2016-07→2026-06 vs
RESULTS' 0.63.

**Failed — four defects, none of which touches a published number, all of which would the moment
`s2_gex.py build` is re-run.**
1. **The `|x| > 1e6` overflow filter required by `sources/data-lake/LAKE_ACCESS.md` is absent.** The garbage
   is in the input (1,660 strike-rows, 364 of 28,918 ticker-days) and reached the artifact the shipped code
   produced, `s2_gamma_daily.parquet`: 611 of 33,754 rows contaminated, **386 of them lose Zero Gamma
   entirely** (regime → 0). 250 are SPX_CPLX, all inside the S4 window. One injected 2.3e42 strike turns
   Zero Gamma 103.0 → NaN, net gamma +3 → −2.3e42, and moves the Put Wall.
2. **A gamma tangency is counted as a crossing** — cumulative gamma touching zero and returning to the same
   sign reports `n_zero_cross = 1`. Latent on float data; a definition error nonetheless.
3–4. Consequences of (1) on `net_gamma_oi` and the Put Wall.

**The structural finding, larger than any of the four.** RESULTS Run 1 retired the static cumulative-OI
crossing and named the operative producer as *"`code/s2_gex.py` + the inline profile script"*. **The inline
profile script is not in the repository**, and `data/s2_gamma_regime.parquet` — the table consumed by
S2 (B)-v2, S4 run 1, `REGIME_PLAYBOOK.md` §9/§11 and `ZERO_DTE_PLAYBOOK.md` §7 — carries no `.meta.json`,
no code hash and no input hash. **Item (o)(1) cannot be evaluated for the operative label, and §6's
"scripts; hashes" is unmet for it.** The ±10% re-pricing grid survives as `lake/s2/gamma_profile.parquet`,
so the label is recoverable, but the gamma family currently rests on an artifact that cannot be reproduced
from this repository. The shipped `s2_gex.py build` path is worse than useless as a substitute: its regime
agrees with the operative one on **17.1%** of shared ticker-days, and nothing in the file says it is retired.

**(o)(3), external half: cannot run.** S2's external conformance check *is* part (A), the agreement test
against SpotGamma's published levels, parked since 2026-09-03 because the ground truth starts 2026-07-27
and the strikes end 2026-06-24. **S2 has no external conformance check inside the data freeze**, and that
limit should be stated wherever the label is quoted rather than left in the (A) deferral note.

**Assumption now recorded in §2 by reference** (`skills/spotgamma/SKILL.md` §4 gotcha 2): SpotGamma's
Equity Hub single-stock model uses a *different* sign convention from the index model this proxy
implements. Harmless today (all seven roots are index/ETF); part (A)'s single-name comparison against the
Squeeze Intel archive must convert before comparing.

**Disposition.** No result changes. (A′), Run 4 and every downstream gamma claim stand as written, with
the reproducibility caveat above attached. Recommended, not applied: recover/rewrite and hash the
re-pricing script; apply the overflow filter and fix the tangency guard to reach 18/18; mark or delete the
static-crossing path in `s2_gex.py`.

---

## Amendment 3 — 2026-09-05 · Producer reconstruction (closes CONFORMANCE A1; unblocks S7 §0 prerequisite 1)

**Step 2 — profile → Zero Gamma → regime — is reconstructed and verified.** `code/s2_regime_from_profile.py` (`test-spec` 6 checks, 2 negative) rebuilds the operative `s2_gamma_regime.parquet` from the surviving re-pricing grid `gamma_profile.parquet` and reproduces **33,461 of 33,464 rows exactly** (spot, gamma at spot, Zero Gamma, ±5% gammas, distance, regime). Two rules of the lost script were recovered from the data rather than assumed: **regime = sign(net gamma at spot)** — not "spot above Zero Gamma", which differs on the 0.2% of days where the profile is non-monotone and on days with no crossing inside the ±10% grid — and **SPX_CPLX = SPX + SPXW** (XSP is *not* in the complex — consistent with RESULTS Run 1's "SPX+SPXW complex"; my first reconstruction assumed XSP was included and matched only 4% of rows, which is how the rule was pinned down). The three rows that do not reproduce are **defects in the operative table** (a NaN on the grid produced `n_cross = 20`, Zero Gamma NaN and regime 0 on 2024-11-14, 2025-11-12 and 2026-06-08, where the profile has a clean crossing); the reconstruction is correct there and the operative table is not.

**Step 1 — strikes → re-pricing grid — is lost and was not recoverable.** No single-σ Black–Scholes construction reproduces the v1 grid (relative RMSE 4–17% across test days at the best-fit σ√T; neither VIX-based σ nor front-expiry T nor dollar-gamma scaling closes it), so the original either re-priced per expiry from Athena or used a per-strike vol the strikes table does not carry. It is recorded as **lost**. `s2_gamma_regime.parquet` is **frozen** with a `.meta.json` (artifact hash, profile hash, step-2 code, step-1 = lost) so it is at least a hashed input; every published S2/S4 number and every playbook rule is on this v1 label.

**v2 — a new, fully reproducible producer — is the label from here on.** `code/s2_profile_v2.py` (`test-spec` 6 checks, 3 negative; hashes in `data/gamma_profile_v2.parquet.meta.json` and `data/s2_gamma_regime_v2.parquet.meta.json`) rebuilds the grid from `gex_strikes.parquet` with a documented construction: spot from the front-expiry 0.5-delta pair (reproduces v1 spot exactly); a per-strike Black–Scholes total volatility `w_K` backed out from the vendor's own gamma-per-contract at spot, taking the descending-branch root of the two that exist for far strikes; re-pricing along the spot axis; the `|x| > 1e6` overflow filter applied first. Its invariant — at j = 0 the re-priced sums equal the vendor's sums — is a unit test. **Agreement with v1 on the SPX-complex regime sign: 95.1% of 4,792 days** (median |ZG₂/ZG₁ − 1| = 2.3%, p90 5.0%; per-day profile correlation median 0.93); positive-gamma share 56.7% (v2) vs 58.2% (v1). Disagreement is concentrated in 2009 (11%) and 2011 (11%) and sits on the knife-edge: the 235 SPX_CPLX days where the two disagree have a median distance to Zero Gamma of **0.22%**, against 1.24% for all days — **and 18% of all days lie within 0.5% of Zero Gamma under either construction.** That is a property of the label, not of the reconstruction: on roughly one day in five the regime sign is not well determined.

**Consequences.** (i) S7 §0 prerequisite 1 is satisfied by v2; S7 conditions on **v2** and reports, as a registered sensitivity, its results with the ambiguous days (|dist_zg_pct| < 0.5%) excluded. (ii) The S4 rules and S2(B)-v2 stand on v1; a 5% label change could move S4's conditional means, but per the spent-holdout rule their outcomes are **not** re-read — the playbook carries the note "v1-labelled; v2 agrees 95%". (iii) `s2_gex.py`'s `build` path (the retired static-crossing reading, 17.1% agreement) is marked retired in its docstring; it must not be run for a label. (iv) The `.meta.json` obligation in §6 is now met for every S2 artifact.
