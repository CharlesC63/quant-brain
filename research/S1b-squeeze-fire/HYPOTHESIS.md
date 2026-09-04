# S1b — The squeeze *fire*: does the first bar out of a TTM squeeze carry a directional edge?
Status: **SUPERSEDED — Amendment 2 (2026-09-04): the encoded event was the red→black tier downgrade, not the fire; claim §1 withdrawn from CEMETERY as UNTESTED; successor `research/S1b-v2-squeeze-fire-taught/`.** ~~Amendment 1 (2026-09-04) concluded the OptionsRR F01 defect was absent — that conclusion was wrong; see Amendment 2.~~ · Registered: 2026-09-03 (before any outcome was computed) · Owner: operator · Trial budget: ≤ 6 arms · Sibling of S1 (same panel, same universe, same blocks); S1 tested the squeeze *state* in vol units and died — this tests the *fire* in signed price units, which is what the desk trades.

## 1. Claim
On the daily chart, the first bar on which Bollinger(20, 2σ) re-exits Keltner(20, 1.5 × ATR) after a squeeze of ≥ 3 bars ("fire"), taken in the direction of the TTM momentum histogram, is followed by a positive market-adjusted return over the next 10 and 20 trading days, and the effect is larger when the 8/13/21 EMA stack agrees with the fire direction (Squeeze Ultra's "ideal" filter).

## 2. Event definition (daily bars, `bars_c` panel, 1,975 names, 2016-07 → 2026-07)
- `bbkc` = (2·2σ₂₀) / (2·1.5·ATR₂₀); squeeze on ⇔ `bbkc < 1` (BB inside the 1.5× Keltner — the classic TTM squeeze; Squeeze Ultra's mid tier). `sqz_len` = consecutive bars with squeeze on.
- **Fire** = first bar with `bbkc ≥ 1` after `sqz_len ≥ 3` (JC: "3 to 5 red dots before I start taking a position", Quick Hits deck p.159).
- **Direction** = sign of TTM momentum at the fire bar: `mom` = 20-bar linear-regression value of `close − ((Donchian₂₀ mid + SMA₂₀)/2)`; bull if > 0, bear if < 0; zero → no event.
- Arms: **F1** = every fire (bull and bear reported separately and pooled as "in fire direction"); **F2** = F1 ∧ EMA stack agrees (bull: EMA8 > EMA13 > EMA21 with EMA13, EMA21 rising over the last bar; bear: mirrored — the Squeeze Ultra ideal filter without the tier condition); **F3** = F1 ∧ `sqz_len ≥ 6` (the "long squeeze" variant JC and Taylor both prefer). Six arms = 3 filters × 2 horizons (10, 20 days); the 5-day horizon and per-direction splits are reported, not counted.
- Universe = `liquid_chain` per day (top-1,500 chain-bearing, close ≥ $10, 21-day mean dollar volume ≥ $10M). Earnings proxy exclusion as S1 Amendment 1a (kink ≤ H+5 days ∧ implied move ≥ 3%). One event per name per 20 days (lockout).
- Entry at the next bar's open (SIGNAL_RESEARCH §5; Aronson next-open fills).

## 3. Features frozen at the fire (priors for the 10-day directional return)
`sqz_len` (+), `mom` in ATR units (+), `bbkc` at fire (no prior), EMA-stack agreement (+), `atm_iv_30d` percentile `iv_pctile_1y` (−: expensive vol → moves already priced), `term_slope_30_90` (no prior), `hv_20d/hv_60d` (−), same-day universe breadth = share of universe names firing that day (+: triple-squeeze / index-squeeze days). ≤ 8.

## 4. Outcomes
(a) **Directional market-adjusted return**: `dir × (log(close_{t+h}/open_{t+1}) − median over the universe that day of the same quantity)` for h = 5, 10, 20 — the cross-sectional median is the detrending benchmark (Aronson: a rule's return = skill + position bias × drift; subtracting the same-day universe median removes the drift and the position bias in one step). Raw returns reported beside it.
(b) **Expected-move units**: directional raw return ÷ (`atm_iv_30d`·√(h/252)).
(c) **Triple barrier in ATR-14 from the entry open**: upper +1.5 ATR, lower −1.0 ATR, vertical 10 bars; report P(upper first), P(lower first), P(time), and the expectancy of the (+1.5, −1, time-exit-at-close) payoff.
(d) MFE/MAE in ATR over 10 bars in the fire direction.
Controls: all universe-days (random entry); squeeze-on days that did *not* fire; fires with momentum sign *against* the stack (for F2).

## 5. Hurdle (fixed now)
For an arm to survive: median of (a) at h = 10 > 0 with the day-block bootstrap 95% CI excluding 0; ≥ 70% of years with positive median; both bull and bear fires positive in their own direction (no one-sided drift story); triple-barrier P(upper first) ≥ 0.45 (breakeven for +1.5/−1 with time exits ignored is 0.40; 0.45 leaves room for costs); BH-FDR across the six arms at q = 0.10. Effect-size floor: median (a) at 10 days ≥ 0.10 × the expected move (b) — a fire that moves less than a tenth of the implied 10-day move is not tradeable after spreads.

## 6. Data & code
Panel `panel.parquet` (sha `c6cc09a0330afd5a`, Athena export `quant-brain/exports/s1_panel_v1/`), `code/s1b_fire.py` (build + analyze; hashes written to `.meta.json`). Blocks: train 2016-07 → 2021-12; validation 2022-01 → 2024-12 (20-day embargo); holdout 2025-01 → 2026-06 opened once.

## 7. What would kill it
(a) median at 10 days indistinguishable from the random-entry control after detrending; bull fires positive only because of the 2016–2021 drift (bear fires ≤ 0 in their direction); effect present only in 2020; P(upper first) < 0.40; the F2 stack filter adding nothing over F1 (then "ideal" is decoration); effect gone when `sqz_len` threshold is raised (then it is a mean-reversion-after-quiet artifact, not a coil).

## 8. Validation
Per `templates/HYPOTHESIS_TEMPLATE.md §8`: day-level block bootstrap (block = horizon); purged, ticker-grouped folds for any fitted feature model (none planned in this run); each arm a ledger trial; DSR reported on any strategy Sharpe derived downstream; holdout untouched until variants are frozen.

---

## Amendment 1 — 2026-09-04 · Fire-encoding fidelity audit (no outcomes touched)

**Why.** `docs/HORIZON_AND_FEASIBILITY.md` §5 left one question for the operator rather than assuming an answer: the sister project (OptionsRR) audit artifact of SESSION-31 records as its DECISIVE finding **F01** that its encoded squeeze-release term fired **469 times against 24,470 for the ThinkScript's own semantics (≈ 2%, a ~52× undercount)** — so the buried FAIL in that project adjudicated a different trade from the one that is taught. Their encoding was a *one-day multi-tier `squeeze_type` collapse*; ours (§2) is a *single-tier `bbkc` release*. Before S1b's CEMETERY entry can be trusted, S1b has to show it does not carry the same class of defect. This amendment is a **measurement of the event stream only** — no return, hit-rate or hurdle quantity was recomputed, and the holdout was not opened. It is therefore not a trial and takes no ledger row.

**Method.** The stored `bbkc` column is `(2·σ₂₀)/(1.5·ATR₂₀)`, so the other Squeeze-Ultra / TTM-Pro compression tiers are recoverable from it exactly, with no re-read of the panel: BB inside k·KC ⇔ `bbkc·(1.5/k) < 1`. Tiers, in the nested convention (type 3 ⊂ type 2 ⊂ type 1):

| type | name | condition | share of panel bars |
|---|---|---|---|
| 3 | high compression (k = 1.0) | `bbkc < 0.667` | 1.7% |
| 2 | classic TTM (k = 1.5) — **what S1b encodes** | `bbkc < 1.0` | 15.5% |
| 1 | low compression (k = 2.0) | `bbkc < 1.333` | 24.6% |
| 0 | no squeeze | `bbkc ≥ 1.333` | 58.1% |

Reconstructed the ThinkScript multi-tier rule — `squeeze_type` **drops** from ≥ 2 after ≥ 3 bars at type ≥ 2, which is the semantics the audit benchmarks against — and compared it bar-for-bar with the `fire` column already in `s1b_events.parquet` (sha `c6cc09a0330afd5a` / code `3f95b887d2bd3c23`). Exposure is measured as observed name-days ÷ 252, not names × calendar span, because the universe is unbalanced (1,975 tickers, 17,969 name-years of panel, 11,363 of them in `liquid_chain`).

**Result — S1b's fires are a strict subset of the taught semantics, not a decimated sample of them.**

| encoding | events | per name-year | containment |
|---|---|---|---|
| S1b `fire` (single-tier, k = 1.5) | 77,143 | 4.29 | — |
| ThinkScript multi-tier drop from type ≥ 2 | 96,653 | 5.38 | contains **100.0%** of S1b fires |
| — of which type 3 → 2 downgrades | 19,510 | 1.09 | the entire difference |
| — of which → type 1 | 75,065 | 4.18 | |
| — of which → type 0 | 2,078 | 0.12 | |
| type-3-only release (k = 1.0) | 9,752 | 0.54 | |
| type-1 release (k = 2.0) | 124,222 | 6.91 | not a fire under the taught rule |

**Every one of the 77,143 S1b fires is also a multi-tier fire (100.0% containment; 79.8% of multi-tier fires are S1b fires).** The 20.2% difference is entirely the 3 → 2 tier *downgrade* — bars on which the ThinkScript's dot changes colour while the instrument is still inside the 1.5× Keltner, i.e. still squeezing. Those are not releases in the taught sense and their exclusion is a defensible reading, not an undercount. The OptionsRR F01 defect (2% of the taught event count) is **absent here**; the ratio in the same units is 100%.

**Rate check against the audit's benchmark.** The audit's taught-semantics rate is **2.7 fires per name-year**. S1b measures:

| stream | events | per name-year |
|---|---|---|
| raw fires, whole panel | 77,143 | 4.29 |
| F1 candidates (universe ∧ ¬earnings ∧ dir ≠ 0), pre-lockout | 45,364 | 3.99 (in-universe exposure) |
| F1 after the 20-bar lockout — train / valid / holdout | 21,913 / 11,243 / — | 3.64 / 3.21 / 3.55 |

3.2–4.3 per name-year against a 2.7 benchmark is the same order of magnitude and on the high side, consistent with a `MIN_SQZ = 3` threshold (the audit's reference uses the same 3-dot minimum but on a differently screened universe, and our `liquid_chain` names are the most-traded 1,500, which squeeze and release more often than a broad tape). It is not the 50× discrepancy that invalidated the sister project's adjudication.

**Genuine residual fidelity gaps, recorded and not fixed:**
1. **Tier granularity is collapsed.** S1b treats type 3 and type 2 as one state. A hypothesis that the *high-compression* squeeze specifically is what carries the move cannot be answered by this run — 9,752 type-3 releases (0.54/name-yr) exist as their own stream and are only partly disjoint from the tested fires. This is what §"Not tested" in RESULTS.md called "exact tier-2 nesting"; it now has a measured size.
2. **Type-1 (k = 2.0) compression is invisible to the encoding.** 124,222 releases from the loosest tier are not events here. Under the stated ThinkScript semantics ("exit from type 2 or 3") they should not be, so this is agreement rather than a gap — but if the desk's own chart is running a variant that treats the wide tier as a squeeze, S1b did not test that variant and its result does not transfer to it. **Operator ruling required:** confirm which tiers the desk's live ThinkScript counts as "in squeeze".
3. **`sqz_len` is measured on the mid tier.** The "≥ 3 red dots" count in S1b counts type-2-or-tighter bars; a chart counting type-1 bars as dots would show longer squeezes for the same event, so `MIN_SQZ = 3` is not the same threshold on both.

**Effect on the S1b disposition: none.** The tested event stream is a 100%-contained subset of the taught one at a plausible rate, so the CEMETERY entry for Claim §1 stands as written. What this amendment does buy is that the null is now about the squeeze fire *as taught*, not about an encoding artifact — which is exactly the distinction the sister project's F01 failed to establish before burying its own FAIL.

**Reproduction.** Derivable from `s1b_events.parquet` alone (columns `ticker, trade_date, bbkc, fire, in_universe, ern_excl, dir`); tier reconstruction `bbkc·(1.5/k) < 1`; no new data pull, no vendor API call.

---

## Amendment 2 — 2026-09-04 · **Amendment 1 was wrong. S1b tested the wrong event. Claim §1 is withdrawn from the CEMETERY as untested.**

**The operator's ruling (2026-09-04):** "the low compression is in squeeze. the black dot is low squeeze, red dot is mid compression and orange dot is high compression." This is what `domains/technical-systems/simpler/indicators/squeeze-ultra.md` §3 had specified since 2026-08-26 — tier 1 (black, Δ₂.₀ ≤ 0) is a squeeze state; **0 = no squeeze, green dot**; `multi-squeeze-ultra.md` §11 defines the fire as "tier → 0". Amendment 1 adopted the OptionsRR audit's phrasing ("exit from type 2 or 3") instead of our own spec, and reached the wrong conclusion. This amendment corrects it.

**What S1b encoded.** `bbkc = (2σ₂₀)/(1.5·ATR₂₀)`; squeeze on ⇔ `bbkc < 1` ⇔ tier ≥ 2; fire ⇔ `bbkc ≥ 1` after ≥ 3 on-bars — i.e. **the tier dropping below 2**, landing on tier 1 *or* tier 0. Under the ruling, landing on tier 1 is a red→black dot change with the squeeze still on.

**Measured on the same event table (`s1b_events.parquet`, tiers reconstructed from the stored `bbkc` by `bbkc·(1.5/k) < 1`):**

| stream | events | per name-year |
|---|---|---|
| **True fires** — tier → 0 after ≥ 3 in-squeeze bars of any tier | **124,222** | 6.91 |
| S1b's tested events | 77,143 | 4.29 |
| — of which land on tier 0 (true fires) | **2,078 (2.7%)** | |
| — of which land on tier 1 (red→black downgrade, still squeezing) | **75,065 (97.3%)** | |
| True fires S1b captured | **2,078 / 124,222 = 1.67%** | |
| OptionsRR SESSION-31 F01, same ratio | 469 / 24,470 = 1.92% | |

**Reading.** S1b adjudicated the bar on which the squeeze *loosens but stays on*. That is not the taught trade, and its null says nothing about the taught trade. The defect is the same one the sister project's audit found in itself — an encoded term firing at ≈ 2% of the taught event — at the same magnitude, reached independently. Both projects wrote the correct definition down and then coded a different one without checking; so the fix is a template rule, not more care (`templates/HYPOTHESIS_TEMPLATE.md` item (o), added today).

**A second conformance gap, recorded.** S1b's band math was also not Squeeze Ultra's: length 20 with an SMA basis and SMA-smoothed ATR everywhere, against the spec's L = 21, EMA-basis Bollinger, SMA-basis Keltner with EMA-smoothed true range, and an EMA-basis momentum delta. The tier-boundary error dominates, but the successor implements the spec verbatim so this gap closes too.

**Disposition.**
- Claim §1: **withdrawn from CEMETERY — status UNTESTED.** The 2026-09-03 CEMETERY row stands as history; a withdrawal row is appended there today.
- The 12 trials S1b charged (6 arms × train, valid) are **not refunded**: they were spent on the squeeze-fire family on this data and count toward deflation of the successor (S1b-v2 §5).
- What S1b *did* establish, relabelled: the red→black downgrade bar — the squeeze loosening from mid/high to low compression — has no directional edge over unconditional momentum-direction entry. That is a real base rate and stays in RESULTS.md under its correct name.
- Successor: `research/S1b-v2-squeeze-fire-taught/` — registered 2026-09-04 before any outcome was computed; event = spec §3 verbatim under the ruling; three conformance gates, one of which needs the operator's chart count.
- Amendment 1's containment argument was arithmetically correct and semantically irrelevant: 100% of S1b's events sit inside the *multi-tier drop* stream, but that stream includes tier downgrades, which are not fires.
