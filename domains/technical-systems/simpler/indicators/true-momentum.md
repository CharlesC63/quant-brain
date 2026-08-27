# True Momentum (chart study) — clean-room spec
Source: `ST_TrueMomentumSTUDY.ts` (Simpler Trading, © 2026 — source NOT reproduced; this is a functional specification) · Header: "Created by Sam Shames · Last update 7/15/26" · Spec date 2026-08-26

## 1. Purpose
Lower-pane 0–100 momentum oscillator computed on the *next-higher* timeframe's closes (an EMA-smoothed RSI variant), with a signal EMA, first-cross arrows, and a dashboard of labels: Momo regime (Neutral / Momo / Momo Elevated), Caution (signal line extreme while the oscillator is not), Extreme (both lines beyond 69/31), an ATR trailing-stop direction light, price/oscillator divergence, and bull/bear trap detection. It claims to show whether higher-timeframe momentum is engaged, fresh, or exhausted, from one pane on the trading timeframe.

## 2. Inputs
No user inputs. Everything is keyed off the chart aggregation via a 16-row lookup:

| chart TF | HTF used for close | L1 (momentum EMA) | L2 (signal EMA) |
|---|---|---|---|
| ≥ Quarter | Quarter | 20 | 30 |
| Month | Quarter | 20 | 23 |
| Week | Month | 15 | 18 |
| 3 Day | Week | 30 | 80 |
| 2 Day | Week | 30 | 60 |
| Day | Week | 21 | 21 |
| 4 h | 3 Day | 30 | 26 |
| 2 h | 3 Day | 30 | 21 |
| 1 h | Day | 30 | 21 |
| 30 m | 4 h | 33 | 45 |
| 15 m | 1 h | 30 | 35 |
| 10 m | 1 h | 30 | 40 |
| 5 m | 30 m | 50 | 40 |
| 3 m | 15 m | 50 | 50 |
| 2 m | 10 m | 50 | 50 |
| 1 m | 10 m | 50 | 35 |
| anything else (tick/range) | Day | 50 | 40 |

Rows are matched with "≥" tests from the top, so a non-listed aggregation (e.g. 20 m) falls to the next lower row (15 m → 1 h, 30/35).

Hard-wired constants: strong-cross gap 8; extreme band 69/31 (plotted lines 70/30/50); ATR stop (period 10, factor 3.1, EMA, "modified" trail); divergence (pivot strength 5, bars between pivots 10–100, oscillator difference ≥ 1, label 10 bars, price buffer 2 ticks, oscillator buffer 0.5); trap parameters (daily+: lookback 21, max age 8, min confirm 3, label 5 bars, buffer 1 tick; intraday: 34, 10, 5, 8, 3 ticks).

## 3. Computation
### 3.1 Oscillator
Let `C_H` be the HTF close series and `Δ = C_H − C_H[1]` (previous HTF bar — see §5 for aggregation semantics).
- `A1 = EMA_L1(Δ)`, `A2 = EMA_L1(|Δ|)`, `A3 = A1/A2` (0 if A2 ≤ 0)
- `TM = 50 · (1 + A3)` ∈ [0, 100]
- `Sig = EMA_L2(TM)`

Identity: since EMA is linear, `TM = 100 · EMA_L1(up) / (EMA_L1(up) + EMA_L1(down))` with up = max(Δ,0), down = max(−Δ,0): an RSI with Wilder smoothing (α = 1/n) replaced by a standard EMA (α = 2/(L1+1)) on the HTF close. Equivalently the Chande Momentum Oscillator rescaled to 0–100 with EMA smoothing.

### 3.2 Cross / trend state
- `crossUp` = TM crosses above Sig; `crossDown` = below.
- `strongBull` = crossUp and TM − Sig ≥ 8; `strongBear` = crossDown and Sig − TM ≥ 8.
- `confirmedBull` = crossUp[1] and TM > Sig (cross last bar, still above now); `confirmedBear` mirrored.
- `bullSig` = strongBull or confirmedBull; `bearSig` mirrored.
- Warm-up gate `startBar = max(L1, L2) + 25` chart bars.
- `trendDir` latch: 0 before startBar; +1 on bullSig; −1 on bearSig; else carry previous nonzero; if previous is 0, sign(TM − Sig).
- `newBull` = bullSig and trendDir[1] ≠ +1 and bar ≥ startBar (first bull signal after a bear state); `newBear` mirrored.
Net: a normal cross prints an arrow on the second bar (one-bar confirmation); a cross with ≥ 8-point separation prints the same bar.

### 3.3 Regime booleans (all on TM and Sig)
- `OscHigh` = TM ≥ 69, `EmaHigh` = Sig ≥ 69, `OscLow` = TM ≤ 31, `EmaLow` = Sig ≤ 31
- `BullDouble` = OscHigh and EmaHigh and TM > Sig; `BearDouble` = OscLow and EmaLow and TM < Sig
- `BullEmaOnly` = not OscHigh and EmaHigh; `BullOscOnly` = OscHigh and not EmaHigh; Bear mirrored with the low band
- `PosSpread1` = TM ≥ 66 and Sig ≥ 66 and TM − Sig ≥ 0.1; `NegSpread1` = TM ≤ 40 and Sig ≤ 40 and TM − Sig ≤ −0.1
- `PosSpread2` = both ≥ 60 and gap ≥ 1; `NegSpread2` = both ≤ 45 and gap ≤ −1
- `BullTrend` = both ≥ 55 and gap ≥ 3.9; `BullTrend2` = both ≥ 50 and gap ≥ 5
- `BearTrend` = `BearTrend2` = both ≤ 50 and gap ≤ −2 (duplicated definition)
- `BullOverride` = gap ≥ 8; `BearOverride` = gap ≤ −8
- `TrendActive` = any of the above spread/trend/override/double booleans.

### 3.4 ATR light
`atrTrail` = platform ATR trailing stop (period 10, factor 3.1, EMA average, modified trail); up if close > stop, down if close < stop.

### 3.5 Divergence
Pivot detection with strength 5: a bar is a pivot low if the low 5 bars ago equals the lowest low of the 11-bar window centered on it (so the pivot is confirmed 5 bars late); pivot high mirrored. For each pivot the study latches bar number, price, and an oscillator reading = min (max) of TM over the 5 bars centered on the pivot bar; the previous pivot's values are shifted into "prev" slots.
- `bullDiv` on the confirmation bar (bar == pivot bar + 5): two pivot lows 10–100 bars apart, price lower low, oscillator higher low by ≥ 1.
- `bearDiv` mirrored (higher high in price, lower high in TM by ≥ 1).
- A counter latch holds the label for up to 10 bars and cancels early if close breaks the divergence pivot price by more than 2 ticks or TM breaks the *previous* pivot's oscillator level by more than 0.5.

### 3.6 Bull / bear trap
Parameters by daily-or-higher vs intraday: lookback 21/34, max age 8/10, min confirm 3/5, label bars 5/8, buffer 1/3 ticks.
- `swingHigh` = highest high of the prior `lookback` bars (excluding the current bar). `newHigh` = high > swingHigh[1] and high[1] ≤ swingHigh[1] (first bar to exceed the prior swing high).
- On `newHigh`: latch breakout high (`bullLevel`), the broken level (`brokenRes` = swingHigh[1]), bar number; `bullInvalid` latches 1 if close later exceeds bullLevel + buffer (continuation, not a trap).
- `bullTrapTrigger` = brokenRes exists, age within [min confirm, max age], close < brokenRes − buffer, and not invalidated as of the previous bar. `bullArmed` allows only the first trigger per breakout.
- Bear trap mirrored on `newLow`/`brokenSup`.
- Label countdown (label bars) and an "activeDir"/clearance latch: the label is cleared early if price makes a new swing high/low in the trap direction or closes beyond the breakout extreme by the buffer.

### 3.7 Extreme
`bothBullExtreme` = TM ≥ 69 and Sig ≥ 69; `bothBearExtreme` = TM ≤ 31 and Sig ≤ 31.

## 4. Signals / plots / labels / alerts / scan conditions
Plots: `TrueMomentum` (weight 4) and `EMA` (weight 4), both colored green (0,191,0) when trendDir == +1 (or trendDir == 0 and TM > Sig), else red. `UpArrow` (white, at Sig) on newBull; `DownArrow` on newBear. Reference lines 30/50/70 (white).

Labels:
- "Caution": shown when BullEmaOnly (red — signal still high, oscillator has dropped) or BearEmaOnly (green).
- Momo label (always shown): text "Momo Elevated" if BullDouble/BearDouble, or OscOnly (either side), or an Override with TM beyond 69/31; "Momo" if any other TrendActive condition; "Neutral" otherwise. Color green if any bullish boolean (spreads, override, trends, double), red if any bearish, else gray.
- "ATR": green above stop, red below, gray otherwise.
- "Pos Div" / "Neg Div" (gray) while the divergence latch is positive/negative.
- "Bull Trap" / "Bear Trap" (gray) while the trap countdown is active and not cleared.
- "Extreme" (blue 0,115,255) when both lines ≥ 69 or both ≤ 31.

No alerts. No scan plots (see `true-momentum-scan.md`).

## 5. Repaint & look-ahead audit
- **HTF aggregation semantics.** `C_H[1]` and the EMAs over `C_H` operate on HTF bars (secondary-aggregation semantics: the platform evaluates functions applied purely to a `period = HTF` series on that aggregation; the Scan companion, which instructs the user to run it *on* the HTF aggregation with chart close, relies on exactly this). Consequences: (a) on historical chart bars inside a completed HTF period, TM/Sig show that HTF bar's final value — a structural look-ahead when reading history on the trading timeframe; (b) the current HTF bar's TM/Sig move intrabar until the HTF bar closes, so a daily-chart arrow (weekly HTF) can appear on Tuesday and vanish by Friday. A sibling note in `domains/simpler-systems/indicators/TrueMomentum.md` reads the differencing as consecutive *chart* bars; this spec disagrees — verify empirically by comparing the chart study on a daily chart with the Scan run on the weekly aggregation (they should match if HTF semantics hold).
- Cross/trend logic mixes the HTF-derived series with chart bar numbers, so arrows are placed on chart bars; the "one-bar confirmation" is one *chart* bar when the cross is detected on the chart (but the cross itself can only occur when the HTF series changes).
- Divergence: pivots are confirmed 5 bars after the fact (`high[5]`, `low[5]` compared with a centered window); the label appears on the confirmation bar, not the pivot bar — not look-ahead, but 5 bars late. The oscillator reading uses `TM[3..7]`; if TM is an HTF series those offsets are HTF bars while the price pivot is chart bars — a units mismatch on intraday charts.
- Trap: uses the current bar's high/low against a lagged swing, and `close` for triggers — no look-ahead; all latches are `[1]`-based.
- Recursive latches (`trendDir`, pivots, trap state, divergence counter) make outputs path-dependent on chart history length; `startBar` gate depends on bar count, so the first arrow shifts if more history is loaded.
- No `HighestAll`/negative offsets anywhere.

## 6. Portability notes
- Python: resample to the HTF; `delta = c.diff()`; `A1 = delta.ewm(span=L1, adjust=False).mean()`, `A2 = delta.abs().ewm(...)`; `TM = 50*(1 + A1/A2)`; `Sig = TM.ewm(span=L2)`; map to the chart index with a one-HTF-bar shift for honest backtests. Cross/arrow logic is a small state machine. Divergence and traps need explicit loops; ATR trailing stop "modified" needs the platform's TR clipping (TR = max(min(H−L, 1.5×avg(H−L)), gap-adjusted terms)) — see course notes §D for the recorded definition.
- TrendSpider: RSI/CMO-style momentum on a higher timeframe is expressible with multi-timeframe indicator references (compute "EMA of change / EMA of abs change" on the HTF); no built-in "modified" ATR trailing stop — use the standard ATR trailing stop and accept a difference; divergence/trap logic requires custom scripting.
- thinkorswim-only: `close(period=…)`, `ATRTrailingStop` built-in, `CompoundValue` latches, `TickSize()`, `AddLabel`.

## 7. Relationship to other Simpler studies
- `true-momentum-score.md` embeds this oscillator (same lookup table) as one of five scoring components, but with an override threshold of 10 rather than 8 and different regime thresholds.
- `true-momentum-scan.md` reproduces TM/Sig on the chart close so the scan can be run on the HTF aggregation; its 30 m and 5 m rows use L2 = 40/45 instead of the chart study's 45/40 (transposed — one of them is a typo).
- `sam-cloud-multi-ma.md` and `iv-percentile.md` are cosmetic/context helpers in the same True Momentum Pro package.
- ATR stop (10, 3.1, EMA) is Shames' setting; Big 3 uses (9, 2.4, EMA); SpotGamma bootcamp uses (9, 2.9, EMA, modified).

## 8. Testable hypotheses
1. **First cross beats subsequent readings.** Event: `newBull` arrow (HTF-honest: evaluated at HTF bar close). Hypothesis: 10-HTF-bar forward return > return after bars where TM > Sig but no arrow, by ≥ 0.25 ATR.
2. **Strong-cross same-bar signals are not worse than confirmed ones.** Compare hit rate of strongBull (same-bar, gap ≥ 8) vs confirmedBull (next-bar) arrows; if strong ones underperform, the 8-point shortcut adds whipsaws.
3. **Caution precedes mean reversion.** Event: BullEmaOnly turns true (Sig ≥ 69, TM < 69). Hypothesis: 5-bar forward return is negative more often than the base rate, and "Extreme" bars that transition to Caution within 3 bars have the worst forward returns.
4. **Momo Elevated is regime, not timing.** Event: first bar of "Momo Elevated" (bull). Hypothesis: entry at that bar underperforms entry at the first pullback to EMA10/20 while Elevated persists (links to the Score's pullback bubbles).
5. **Trap labels have edge only intraday.** Compare the forward 5-bar return after "Bull Trap" on daily vs 15 m charts; hypothesis: negative on both, but statistically significant only intraday where the parameters (34/10/5) were tuned.
6. **Divergence is late.** Because the label prints 5 bars after the pivot, measure how much of the eventual reversal has already occurred by the label bar; if > 50%, divergence is confirmation, not entry.

## 9. Open questions / undisclosed
- Confirmation of HTF-bar vs chart-bar semantics for `C_H[1]` and the EMA lengths (see §5).
- Why L1/L2 differ between the chart study and the Scan for 30 m and 5 m.
- The origin of the specific thresholds (66/60/55/50, gaps 0.1/1/3.9/5/2, override 8) — presumably fitted; no documentation.
- Duplicate `BearTrend`/`BearTrend2` definition suggests an unfinished asymmetry (the bull side has two distinct thresholds).
- Whether the ATR light is meant as a stop (exit) or a trend filter — the code only colors a label.
