# Squeeze Ultra (single-timeframe) — clean-room spec
Source: `ST_SqueezeUltraSTUDY(1).ts` (Simpler Trading, © 2026 — source NOT reproduced; this is a functional specification) · Header: "Revision 06/06/26 - added bearsh ideal" (no author line; John Carter's Squeeze Ultra class tool) · Spec date 2026-08-26

## 1. Purpose
Lower-pane study that (a) classifies every bar into one of four volatility-compression tiers by comparing a 2σ Bollinger upper band (EMA basis) against three Keltner upper bands of increasing width (1.0×, 1.5×, 2.0× average true range), (b) draws the classic TTM momentum histogram, (c) flags an "ideal" squeeze — mid-tier compression coinciding with a stacked and rising (bull) or stacked and falling (bear) 8/13/21 EMA structure — as an arrow, a label, and hidden scan plots, and (d) fires enter/exit alerts per tier. The marketing claim is that the "ideal" filter isolates the small subset of squeezes that precede clean directional expansions; the "adaptive" element is simply that the lookback switches between 13 (intraday) and 21 (daily and above).

## 2. Inputs
| name | default | meaning | affects |
|---|---|---|---|
| `enableAllAlerts` | NO | master switch for the six tier enter/exit alerts | alerts only |
| `ShowLabel` | YES | show the single status label | label only |
| `idealSqueezeType` | Both (Long, Short) | which ideal direction to draw/label; internal code 2/1/0 | arrows and label; NOT the scan plots |
| (hard-wired) `nBB` | 2.0 | Bollinger std-dev multiplier | all tiers |
| (hard-wired) `Length` | 13 if chart aggregation < DAY, else 21 | lookback for BB, Keltner, ATR smoothing, histogram | everything |
| (hard-wired) Keltner factors | High 1.0, Mid 1.5, Low 2.0 | tier widths | tiers |
| (hard-wired) price | close | basis for all bands | everything |
| Global colors | Ideal arrow WHITE; labels: Ideal GREEN, Squeeze-over CYAN, No-ideal GRAY | cosmetics | |

There is no user control over lengths or multipliers.

## 3. Computation
Let `L` = 13 (intraday) or 21 (daily+). All series on the chart's own aggregation.

**Bollinger upper band (EMA basis):** `BB_up = EMA_L(close) + 2.0 · StDev_L(close)`.

**Keltner upper bands (SMA basis, EMA-smoothed true range — note the hybrid):**
`shift = EMA_L(TrueRange)` where TrueRange = max(high, close[1]) − min(low, close[1]).
`KC_up(k) = SMA_L(close) + k · shift` for k ∈ {1.0 (High), 1.5 (Mid), 2.0 (Low)}.

**Deltas:** `Δ_k = BB_up − KC_up(k)`.

**Compression tier (`squeezeType`)**, evaluated in this priority order:
- 3 = "High" (tightest) if `Δ_1.0 ≤ 0` (Bollinger inside even the 1.0-ATR Keltner) — orange dot
- 2 = "Mid" if `Δ_1.5 ≤ 0` — red dot
- 1 = "Low" if `Δ_2.0 ≤ 0` — black dot
- 0 = no squeeze otherwise — green dot
Because the Keltner bands are nested (1.0 < 1.5 < 2.0), the tiers are monotone: tier 3 ⇒ Δ_1.5 ≤ 0 ⇒ Δ_2.0 ≤ 0. Tier value is the tightest tier satisfied.

**Momentum histogram:** the platform's built-in TTM Squeeze histogram with `length = L`, `nK = 1.5`, `nBB = 2.0`. Functionally (see `multi-histogram-ultra.md` where Simpler re-implements it explicitly): `hist = LinReg_L( close − ½·[ ½·(Highest_L(high) + Lowest_L(low)) + EMA_L(close) ] )`, i.e. the end-point of a least-squares line fitted over the last L bars to (close minus the average of the Donchian midline and the EMA). The Keltner multiplier passed in does not affect the histogram value.

Histogram colors: rising & ≥ 0 → cyan (0,255,255); falling & ≥ 0 → blue (0,0,255); rising & < 0 → yellow (255,255,0); falling & < 0 → red (255,0,0). "Rising" means `hist > hist[1]` (strict); equal counts as falling.

**Trend structure (chart aggregation):** EMA8, EMA13, EMA21 of close; SMA50 of close.
- `isBullish` = EMA8 > EMA13 > EMA21
- `isSlopingUp` = EMA13 > EMA13[1] and EMA21 > EMA21[1]
- `isBearish` = EMA8 < EMA13 < EMA21 **and close ≤ SMA50** (asymmetric: the bull side has no SMA50 test)
- `isSlopingDown` = EMA13 < EMA13[1] and EMA21 < EMA21[1]

**Ideal states (the core of the product):**
- `idealBull` = isBullish and isSlopingUp and `squeezeType == 2`
- `idealBear` = isBearish and isSlopingDown and `squeezeType == 2`
- `isIdeal` = idealBull or idealBear

Important: ideal requires **exactly the Mid tier** — `Δ_1.5 ≤ 0` AND `Δ_1.0 > 0`. A tier-3 (tightest, orange) bar is NOT ideal, and neither is tier 1. Whether excluding the tightest tier is intentional is undisclosed (see §9).

**Tier transition events** (for alerts):
- entered tier k: `squeezeType == k and squeezeType[1] ≠ k` for k = 3, 2, 1
- "High Squeeze Fired": `squeezeType ≠ 3 and squeezeType[1] == 3` — note this also fires when compression merely loosens from tier 3 to tier 2 or 1, not only on a true release to tier 0
- "Mid Squeeze Fired": `squeezeType ≠ 2 and squeezeType[1] == 2` — fires both on release (→0/1) and on tightening (→3)
- "Low Squeeze Fired": `squeezeType == 0 and squeezeType[1] == 1` — the only one that is a strict release to no-squeeze
- `isSqueezeOver` = `squeezeType == 0` (a level, not an event)

**Display-type filtering:** `showType` = 2 (Both) / 1 (Long) / 0 (Short). Bull arrow requires `showType ≠ 0`; bear arrow requires `showType ≠ 1`. `idealMismatch` = isIdeal but the matching direction is filtered out; `showAsIdeal` = isIdeal and not mismatched.

## 4. Signals / plots / labels / alerts / scan conditions
Plots (lower pane):
- `oscillator` — histogram, weight 5, four-color scheme above.
- `squeeze` — dot at 0 colored by tier (orange 3 / red 2 / black 1 / green 0); NaN when close is NaN.
- `idealSqueeze` — white up-arrow at 0 when `idealBull and showType ≠ 0`.
- `idealSqueezeBear` — white down-arrow at 0 when `idealBear and showType ≠ 1`.
- Hidden boolean scan plots: `BullIdealScan` = isIdeal and isBullish; `BearIdealScan` = isIdeal and isBearish; `AnyIdealScan` = isIdeal. **These ignore `idealSqueezeType`.**

Label (one, when `ShowLabel`): "Ideal squeeze" (green) if showAsIdeal; else "Squeeze over" (cyan) if `squeezeType == 0`; else "No Ideal Squeeze" (gray) — the gray label therefore covers both "in a non-ideal squeeze" and "ideal but filtered out by type".

Alerts (bar-close, silent, only when `enableAllAlerts`): "Entered High/Mid/Low Squeeze", "High/Mid/Low Squeeze Fired" per the transition definitions above. There is **no alert for the ideal state**.

## 5. Repaint & look-ahead audit
- No higher-timeframe references, no `[-n]` future offsets, no `HighestAll`/`LowestAll`. Nothing looks ahead.
- All comparisons use `[1]` (previous bar) offsets; historical bars are stable once closed.
- The current bar's tier, histogram, arrow and label all recompute intrabar (close, high, low of the forming bar) and can flip until the bar closes. The `Alert.BAR` alerts evaluate at bar close.
- The histogram is a linear-regression end-point; its last value can move materially intrabar, and the color (rising/falling) with it.
- Label and scan plots are pure functions of the current bar's state — no `rec`-style latches, so no path dependence beyond the EMA/StDev warm-up.
- Warm-up: at least 50 bars for SMA50 (bear ideal), otherwise `L` bars; the EMA seed convention (first value = first close) affects early-history values only.

## 6. Portability notes
- Python: `ewm(span=L, adjust=False)` for EMA (seed with first value), `rolling(L).std(ddof=?)` for σ — verify whether thinkorswim's `StDev` is population or sample against a platform plot before trusting tier boundaries at the margin; `rolling(L).mean()` for SMA; true range as above; linear regression end-point via `np.polyfit(range(L), window, 1)` evaluated at the last index (or closed form). The built-in TTM histogram is reproduced by the explicit formula in `multi-histogram-ultra.md`.
- TrendSpider: Bollinger (EMA basis, 2σ) and Keltner (SMA basis) are available but TrendSpider's Keltner ATR smoothing must be set to EMA to match `shift`; the tier logic is three band comparisons; the histogram needs a linear-regression primitive (available as "Linear Regression" indicator or scripted).
- thinkorswim-only: `TTM_Squeeze` built-in reference (replace with the explicit formula), `GetAggregationPeriod()` (replace with a config flag intraday/daily), `Alert()`.

## 7. Relationship to other Simpler studies
- `multi-squeeze-ultra.md` embeds the identical band/tier/ideal logic per higher timeframe (with `≥ 0`/`≤ 0` boundary form instead of the tier code), adds label icons; `multi-histogram-ultra.md` provides the histogram state per HTF; `squeeze-stats-ultra.md` measures squeeze/fire/run statistics but uses a *different* squeeze definition (built-in TTM squeeze alert and SMA-smoothed Keltner) — the three "Ultra" files do not share one band definition.
- Differs from Squeeze Pro / `triple-squeeze-pro.md` (length 20, SMA-basis Bollinger, SMA-smoothed true range) in basis MA type, TR smoothing and length.
- Course notes (`../../simpler-spotgamma-course-notes.md` §A) document the taught entry/exit rules around the arrow (buy pullbacks into the 8/13/21 EMA zone; 1.5/2.5 ATR targets).
- Consumes nothing custom; consumed by the trader's scans via the three hidden boolean plots.

## 8. Testable hypotheses
1. **Ideal-bull bars precede expansion.** Event: first bar where `idealBull` becomes true (was false on prior bar). Measure: max(close) − entry close over the next 10 bars in ATR(14) units. H0: distribution equals that of first-bar Mid-tier (`squeezeType == 2`) non-ideal events on the same symbol/timeframe.
2. **Tier-3 exclusion costs nothing.** Event: bars satisfying isBullish/isSlopingUp with `squeezeType == 3` (which the study rejects). If their forward 10-bar return is ≥ that of ideal bars, the Mid-only restriction is a code quirk, not edge.
3. **Fire direction follows the histogram sign at release.** Event: `squeezeType[1] ≥ 1 and squeezeType == 0`. Hypothesis: sign(close[+5] − close) agrees with sign(hist) at the fire bar > 60% of the time, higher when the prior squeeze was ideal.
4. **"High Squeeze Fired" alerts are mostly false releases.** Count the fraction of `exitedHighSqueeze` events where the next tier is 2 or 1 rather than 0; if > 50%, the alert wording is misleading for trading.
5. **Ideal scarcity.** Ideal bars occur on ≤ 2% of daily bars for large-cap US equities (course claim: roughly 1–2 per year per name).

## 9. Open questions / undisclosed
- Why "ideal" excludes the tightest tier (Δ_1.0 ≤ 0). Deliberate ("too tight = too early") or side effect of `== 2`?
- The built-in TTM_Squeeze internal band definitions (basis MA, TR smoothing) are not disclosed by the platform; the histogram formula is inferred from Simpler's own explicit re-implementation in the Multi-Histogram file.
- Whether `StDev` is population or sample.
- The bear ideal adds `close ≤ SMA50`; the bull ideal has no SMA50 test — intended asymmetry or oversight from the June-2026 "added bearsh ideal" revision.
- No alert for ideal onset/loss; no exit rule is coded — exits come from the course (ATR multiples, histogram color change), not this file.

## 10. Conformance notes (dated)
- **2026-09-06 — Keltner midline basis checked against the operator's chart.** The operator, reviewing a replay, held that the Keltner bands should be EMA-based. Test (no outcome read): tiers recomputed with an EMA_L midline in place of `SMA_L(close)` in §3, everything else unchanged, on SPY/QQQ/AAPL/NVDA/TSLA. Tier agreement with the §3 form 77.3% of bars; of the 44 fire dates of 2025 that the operator's thinkorswim `ST_SqueezeUltra` chart confirmed 44/44 (`research/S1b-v2-squeeze-fire-taught/gate/GATE_2025_CHART_COUNT.md`) only 16 survive under the EMA midline and 28 new ones appear where the chart shows none. **§3 as written (SMA midline, EMA-smoothed true range) is the form that reproduces the platform's dots.** The EMA Keltner the course teaches is a different object: the price-pane `KeltnerChannels(1.5, 21, EMA)` used for the "normal range" and the 1.5 / 2.5 ATR target ladder (`../../simpler-spotgamma-course-notes.md` §A) — an exit tool, not the compression test.
- **2026-09-06 — Splits.** On unadjusted bars the split bar's true range inflates `shift` for 50–80 bars and manufactures a squeeze after the σ window has cleared (`sources/data-lake/LAKE_ACCESS.md` "Splits"). Any implementation of §3 on raw bars must adjust for splits first.
