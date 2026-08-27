# Multi-Histogram Ultra — clean-room spec
Source: `ST_MultiHistogramUltraSTUDY.ts` and `ST_MultiHistogramUltraSTUDY(1).ts` (Simpler Trading, © 2025 — source NOT reproduced; this is a functional specification) · Header: "By Lorna St. George · Last Revision 11/1/25" · Spec date 2026-08-26

**Revision check:** the two files are byte-identical; nothing to diff. (The file's own hint text still says "Squeeze Pro", inherited from the Multi-Squeeze template.)

## 1. Purpose
Upper-pane label strip printing the *state* of the Squeeze momentum histogram (sign and slope) on up to six higher timeframes, colored with the standard four squeeze-histogram colors (cyan / blue / red / yellow). It is the momentum half of the Multi-Squeeze dashboard: Multi-Squeeze tells you which timeframes are compressed, this tells you which way and whether momentum is accelerating or fading on each.

## 2. Inputs
| name | default | meaning | affects |
|---|---|---|---|
| `size` | SMALL | label font | cosmetics |
| `location` | TOP_LEFT | label position | cosmetics |
| `enableLabels` | yes | master switch | all labels |
| `higherTimeFrame0..5` | 15 min, 1 h, 4 h, Day, 2 Days, Week | timeframes evaluated | one label each |
| Global colors | Above-zero-rising CYAN, Above-zero-falling BLUE, Below-zero-falling RED, Below-zero-rising YELLOW | label colors | |

Slot gate: evaluated only if chart aggregation ≤ that slot's aggregation. No length, multiplier, or price inputs.

## 3. Computation
Per enabled slot, with HTF series `C_H, H_H, L_H` at period `aP` and `L` = 13 if `aP < DAY` else 21:

**Histogram (explicit TTM-squeeze momentum formula — this file is the only place in the family where the formula is written out rather than referenced):**
- Donchian midline `DM = ½ (Highest_L(H_H) + Lowest_L(L_H))`
- Reference `R = ½ (DM + EMA_L(C_H))`
- `hist = LinReg_L(C_H − R)` — the value at the current bar of a least-squares straight line fitted to the last L values of `(C_H − R)` (thinkorswim `Inertia`).

This is the standard TTM Squeeze histogram; it depends on no Keltner/Bollinger parameter.

**State code per slot:**
- 3 if `hist > 0 and hist > hist[1]` (above zero, rising) → CYAN
- 2 if `hist > 0 and hist < hist[1]` (above zero, falling) → BLUE
- 1 if `hist < 0 and hist < hist[1]` (below zero, falling) → RED
- 0 otherwise → YELLOW. Note "otherwise" includes below-zero-rising (the intended yellow case) **and** the degenerate cases `hist == 0`, `hist == hist[1]`, or NaN warm-up, which therefore also show yellow.

`[1]` refers to the previous HTF bar (secondary-aggregation semantics).

## 4. Signals / plots / labels / alerts / scan conditions
No plots, alerts, or scan outputs. Six labels (slot 5 first): text = timeframe token only ("W", "D", "4H", "15m", …; no prefix), color per state above. Slot 1's minute branch contains a stray unary plus before the number (harmless).

## 5. Repaint & look-ahead audit
- Same structural look-ahead as every `close(period = HTF)` label: historical chart bars inside a completed HTF bar show that HTF bar's final histogram state; the forming HTF bar's state repaints intrabar until it closes.
- The histogram is a regression end-point over L HTF bars: its last value — and hence the rising/falling color — is especially sensitive to the developing HTF bar's close. Expect frequent cyan↔blue flicker on the highest slots intraday.
- No negative offsets, no `HighestAll`, no latches.

## 6. Portability notes
- Python: resample to each HTF; `hist = linreg_endpoint(close − 0.5·(0.5·(rolling_max(high,L)+rolling_min(low,L)) + ewm(close,L)), L)` where `linreg_endpoint` fits `y = a + b·x` on the last L points and returns `a + b·(L−1)`; then state = sign/slope classification; forward-fill to the chart index after a one-HTF-bar shift.
- TrendSpider: "TTM Squeeze"-style histogram is available as a built-in (verify its length/EMA definition matches: Donchian-EMA midpoint, linear regression L); otherwise script the regression. Multi-timeframe reference per condition.
- thinkorswim-only: `Inertia`, `close(period=…)`, `AddLabel`.

## 7. Relationship to other Simpler studies
- Provides the explicit formula that `squeeze-ultra.md` obtains from the built-in TTM_Squeeze reference (`length = L`).
- Shares the six-slot skeleton, timeframe gate and token logic with `multi-squeeze-ultra.md`; intended to be stacked with it.
- The same histogram (with length 20) underlies Squeeze Pro / TTM; `squeeze-stats-ultra.md` measures rising/falling "cycles" of this histogram (via the built-in) to produce its statistics.

## 8. Testable hypotheses
1. **Slope, not sign, leads price.** Event: HTF slot transitions from state 1 (below, falling) to 0 (below, rising) on a completed HTF bar. Hypothesis: forward 5-HTF-bar return is positive more often than after 0 → 3 (zero-line cross), i.e. the first yellow bar beats the first cyan bar (the classic TTM "buy the yellow" claim).
2. **Cross-timeframe agreement filter.** When the Daily and Weekly slots are both in state 3, a chart-TF squeeze fire with positive histogram has a higher 10-bar hit rate than when Daily is 3 and Weekly is 2.
3. **Regression-endpoint noise.** Fraction of state-3 readings on the Weekly slot observed mid-week that are still state 3 at the weekly close; if < 65%, mid-week weekly readings are not actionable.

## 9. Open questions / undisclosed
- Whether the "otherwise = yellow" bucketing of flat/zero cases is intended.
- Why the hint text and structure still reference Squeeze Pro while lengths are Ultra's 13/21.
- No thresholds or filters beyond sign/slope; Simpler's taught rules about "two bars of color change = exit" live in the course, not here.
