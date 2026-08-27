# Multi-Squeeze Ultra — clean-room spec
Source: `ST_MultiSqueezeUltraSTUDY.ts` and `ST_MultiSqueezeUltraSTUDY(1).ts` (Simpler Trading, © 2025 — source NOT reproduced; this is a functional specification) · Header: "By Lorna St. George · Last Revision 7/20/2026 - added bearish ideal split + direction icon on label" · Spec date 2026-08-26

**Revision check:** the two files are byte-identical (same md5); there is nothing to diff. Both carry the 7/20/2026 revision. The only other version history is the header note itself: before 7/20/2026 the label had a single "ideal" state (no long/short split, no icon).

## 1. Purpose
Upper-pane label strip that evaluates the Squeeze Ultra compression tier and "ideal" condition on up to six user-chosen higher timeframes and prints one colored label per timeframe (e.g. "SQ: D 🔼"). It answers "which higher timeframes are in a squeeze right now, how tight, and are any of them ideal long/short" without opening those charts. Timeframes lower than the chart's own aggregation are suppressed.

## 2. Inputs
| name | default | meaning | affects |
|---|---|---|---|
| `size` | SMALL | label font | cosmetics |
| `location` | TOP_LEFT | label position | cosmetics |
| `enableLabels` | yes | master on/off | all labels |
| `LabelTextPrefix` | "SQ: " | text prefix (note: slot 4's sub-hour branch hard-codes "SQ: " and ignores the prefix — a copy-paste inconsistency) | label text |
| `squeezeType` | Both (Long, Short) | which ideal direction may be reported; internal 2/1/0 | ideal states only |
| `higherTimeFrame0..5` | 15 min, 1 h, 4 h, Day, 2 Days, Week | the six timeframes evaluated | one label each |
| Global colors | Low DARK_GRAY, Mid RED, High ORANGE, No-squeeze DARK_GREEN, Ideal WHITE | label colors | |

Per-timeframe gate: slot N is evaluated and labeled only if `chart aggregation ≤ higherTimeFrameN`.

## 3. Computation
For each enabled slot, with `aP` = that slot's aggregation and `L` = 13 if `aP < DAY` else 21, all series built from the HTF OHLC (`close/high/low` at period `aP`):

- `BB_up = EMA_L(C_H) + 2.0 · StDev_L(C_H)`
- `shift = EMA_L(TrueRange_H)`; `KC_up(k) = SMA_L(C_H) + k · shift`, k ∈ {2.0 Low, 1.5 Mid, 1.0 High}
- `Δ_k = BB_up − KC_up(k)`
- EMA8, EMA13, EMA21 and SMA50 of `C_H`
- `isBullish` = EMA8 > EMA13 > EMA21; `isSlopingUp` = EMA13 and EMA21 both above their previous value
- `isBearish` = EMA8 < EMA13 < EMA21 and `C_H ≤ SMA50`; `isSlopingDown` = both falling
- `idealBull` = isBullish and isSlopingUp and `Δ_1.0 ≥ 0` and `Δ_1.5 ≤ 0` and `showType ≠ 0`
- `idealBear` = isBearish and isSlopingDown and `Δ_1.0 ≥ 0` and `Δ_1.5 ≤ 0` and `showType ≠ 1`

State code per slot (priority order): 4 = ideal long, 5 = ideal short, 3 = High tier (`Δ_1.0 ≤ 0`), 2 = Mid (`Δ_1.5 ≤ 0`), 1 = Low (`Δ_2.0 ≤ 0`), 0 = none. Slots that fail the timeframe gate are forced to 0 (and not drawn).

Boundary note vs. the single-TF study: here ideal uses `Δ_1.0 ≥ 0` (so Δ_1.0 exactly 0 is still ideal) whereas the single-TF file requires tier code == 2 (Δ_1.0 exactly 0 would be tier 3, not ideal). Measure-zero difference; otherwise the ideal definition is identical. The type filter (`showType`) is applied *inside* the state, so with "Long" selected a bear-ideal bar reports its raw compression tier (2, or 3 in the Δ_1.0 == 0 edge case) rather than 5.

**MTF aggregation semantics (thinkorswim):** a series built purely from `close(period = aP)` is computed on the HTF bars; `[1]` offsets on it mean "previous HTF bar", and EMA/SMA/StDev lengths count HTF bars. On the chart, the value is stepwise: constant across all chart bars inside one HTF bar. There is no averaging or voting across slots — each label is independent.

## 4. Signals / plots / labels / alerts / scan conditions
No plots, no alerts, no scan outputs. Six labels, one per enabled slot, ordered slot 5 (highest default = Week) first, slot 0 last.

Label text = prefix + timeframe token + optional icon. Token: "M" month, "W" week, "4D", "3D", "2D", "D", "4H", "2H", else if `aP ≤ HOUR` the minute count + "m" (e.g. "15m", "60m"), else empty. Icon: " 🔼" appended when state 4, " 🔽" when state 5, none otherwise.

Label color: WHITE if state 4 or 5; ORANGE if 3; RED if 2; DARK_GRAY if 1; DARK_GREEN if 0.

Author's embedded implementation note (paraphrased): the whole text expression must be inline in the label call because of the platform's string/number type checking, and only the astral-plane triangle emoji compiled — the arrow glyphs did not.

## 5. Repaint & look-ahead audit
- **Historical look-ahead (structural):** on any chart bar inside a completed HTF period, the label reflects the HTF bar's *final* values (e.g. on a 5-minute chart, the 10:00 bar of a past day shows the Daily state computed with that day's 16:00 close). Replaying history bar-by-bar on the lower chart therefore overstates what was knowable; only the current (forming) HTF bar is honest.
- **Intrabar repaint:** the forming HTF bar's state changes continuously until that HTF bar closes (an ideal 🔼 on the Daily can appear at 10:30 and vanish by 15:00).
- `[1]` offsets refer to previous HTF bars (correct, no future data).
- No `HighestAll`, no negative offsets, no recursive latches. Labels are stateless.
- Timeframe gate is evaluated once per chart (constant).

For backtesting: evaluate each slot on its own timeframe's completed bars and forward-fill to the chart only from the HTF bar close onward (i.e., shift the HTF signal by one HTF bar when mapping down).

## 6. Portability notes
- Python: resample OHLC to each HTF, compute the band/tier/ideal logic there (EMA span L, SMA L, std L, true range EMA L), then `reindex(..., method='ffill')` onto the chart index **after** shifting by one HTF bar to avoid look-ahead. Same open question as the single-TF study on population vs sample σ.
- TrendSpider: multi-timeframe indicator references are supported natively (specify the timeframe per condition), so this is a direct port — Bollinger (EMA basis, 2σ) vs Keltner (SMA basis, EMA-smoothed ATR, 1.0/1.5/2.0) plus EMA 8/13/21 stack and slope tests, per timeframe. The emoji/labels are cosmetic.
- thinkorswim-only: `close(period = ...)` secondary aggregation, `AddLabel`, `GetAggregationPeriod()`.

## 7. Relationship to other Simpler studies
- Same band/tier/ideal block as `squeeze-ultra.md` (single TF), copied into a per-timeframe script. Companion to `multi-histogram-ultra.md` (same six-slot skeleton, histogram state instead of tier). The course pairs the two strips as a dashboard.
- Not shared with `squeeze-stats-ultra.md`, which uses the platform's built-in TTM squeeze alert and SMA-smoothed Keltner (different squeeze boundaries).
- Distinct from `big3-squeeze-mtf.md` (length 20, SMA basis, 1.75× Keltner, different trend gates).

## 8. Testable hypotheses
1. **HTF-ideal alignment improves LTF fires.** Event: single-TF Squeeze Ultra fire (tier → 0) on the chart TF while at least one higher slot shows state 4 (5). Compare 10-bar forward return in ATR units vs fires with no HTF ideal. Use only HTF states as of the last completed HTF bar.
2. **Stacked compression precedes larger ranges.** Event: ≥ 3 of the six slots in tier ≥ 2 simultaneously (completed-bar basis). Hypothesis: realized range over the next 5 chart-TF ATR(14) periods is ≥ 1.3× the unconditional median.
3. **Intrabar ideal flicker.** Measure, on Daily-slot ideal states observed intrabar on a 15-minute chart, the fraction that survive to the Daily close. If < 60%, intrabar 🔼 readings should not be acted on.
4. **Tier ladder direction.** After a slot enters tier 3, the probability it next transitions to 2 (loosening) vs directly to 0 (release) — informs whether "High Squeeze Fired" is meaningful on higher timeframes.

## 9. Open questions / undisclosed
- Whether the label is meant to be read intrabar (as the class videos do) or only at HTF close; the code allows both.
- The hard-coded "SQ: " in slot 4's minute branch ignores `LabelTextPrefix` (cosmetic bug).
- The `Δ_1.0 ≥ 0` vs `== 2` boundary difference relative to the single-TF study.
- No numeric output or scan plot: the strip cannot be used in a scan or watchlist column as written.
