# ST_TrueMomentum  (source file: `ST_TrueMomentumSTUDY.ts`, "Created by Sam Shames", "Last update 7/15/26", (c) 2026 Simpler Trading, 16,721 bytes)
**Family:** True Momentum Pro System (Sam Shames) · **Chart/scan/column:** lower-pane chart study (oscillator + EMA + arrows + 7 label types) · **Depends on:** built-in `ATRTrailingStop`; no other custom studies. Sibling files: `TrueMomentumScan.md` (scan port, numerically different), `TrueMomentumScore.md` (embeds a copy of this oscillator as a sub-script).

## Purpose
A 0–100 momentum oscillator computed on the *next-higher* timeframe's close, with a signal EMA, cross arrows, and a dashboard of labels (Momo / Caution / Extreme / ATR / divergence / bull-bear trap) so a trader can read "is momentum on, and is it fresh or exhausted" from one pane.

## Inputs
There are **no user inputs**. Everything is hard-wired and keyed off the chart's aggregation period.

| name (internal) | default | meaning |
|---|---|---|
| `preset` | chart aggregation | drives HTF choice and both lengths via a 16-row lookup |
| `higherTimeFrame` | see table | aggregation used for the close series |
| `L1` | see table | EMA length for numerator/denominator smoothing |
| `L2` | see table | EMA length of the signal line |
| cross spread | 8 | oscillator-minus-signal gap needed for a "strong" one-bar cross |
| extreme band | 69 / 31 | thresholds used by Caution/Extreme/Momo Elevated (plotted lines are 70/30) |
| ATR stop | period 10, factor 3.1, EMA, "modified" trail | for the ATR label only |
| divergence | pivot strength 5, min/max bars between pivots 10/100, osc diff ≥1, label 10 bars, price buffer 2 ticks, osc buffer 0.5 | |
| trap (daily+ / intraday) | lookback 21/34, max age 8/10, min confirm 3/5, label bars 5/8, buffer 1/3 ticks | |

### Preset lookup (chart TF → HTF, L1, L2)
| chart TF | HTF close used | L1 | L2 |
|---|---|---|---|
| ≥ Quarter | Quarter | 20 | 30 |
| Month | Quarter | 20 | 23 |
| Week | Month | 15 | 18 |
| 3-Day | Week | 30 | 80 |
| 2-Day | Week | 30 | 60 |
| Day | Week | 21 | 21 |
| 4H | 3-Day | 30 | 26 |
| 2H | 3-Day | 30 | 21 |
| 1H | Day | 30 | 21 |
| 30m | 4H | 33 | 45 |
| 15m | 1H | 30 | 35 |
| 10m | 1H | 30 | 40 |
| 5m | 30m | 50 | 40 |
| 3m | 15m | 50 | 50 |
| 2m | 10m | 50 | 50 |
| 1m | 10m | 50 | 35 |
| other (tick/range) | Day | 50 | 40 |

## Computation

### Core oscillator
Let `C_H[t]` be the HTF close as seen on chart bar `t`, and `Δ[t] = C_H[t] − C_H[t−1]` (difference between *consecutive chart bars* of the HTF series, not consecutive HTF bars — see MTF section).

```
A1 = EMA_L1(Δ)             # signed mean change
A2 = EMA_L1(|Δ|)           # mean absolute change
A3 = A1 / A2   (0 if A2 == 0)
TrueMomentum = 50 · (1 + A3)          ∈ [0, 100]
Signal       = EMA_L2(TrueMomentum)
```
EMA is the standard α = 2/(n+1) recursion.

**Identity:** because EMA is linear, `A1 = EMA(up) − EMA(down)` and `A2 = EMA(up) + EMA(down)` where `up = max(Δ,0)`, `down = max(−Δ,0)`. Hence
`TrueMomentum = 100 · EMA_L1(up) / (EMA_L1(up) + EMA_L1(down))` — **it is exactly an RSI whose Wilder smoothing (α = 1/n) is replaced by a standard EMA (α = 2/(L1+1))**, applied to the HTF close. It is also the Chande Momentum Oscillator rescaled to 0–100 with EMA instead of rolling sums. EMA(21) has α = 0.0909 ≈ Wilder RSI(11).

### Cross / trend-state machine
```
crossUp   = TM crosses above Sig ;  crossDown = TM crosses below Sig
strongBull = crossUp   and (TM − Sig) ≥ 8
strongBear = crossDown and (Sig − TM) ≥ 8
confirmedBull = crossUp[1]   and TM > Sig       # cross last bar, still above this bar
confirmedBear = crossDown[1] and TM < Sig
bullSig = strongBull or confirmedBull ; bearSig = strongBear or confirmedBear
startBar = max(L1, L2) + 25                      # warm-up gate

trendDir[t] = 0                if bar < startBar
            = +1               if bullSig
            = −1               if bearSig
            = trendDir[t−1]    if trendDir[t−1] ≠ 0
            = sign(TM − Sig)   otherwise   (first bar after warm-up)
newBull = bullSig and trendDir[t−1] ≠ +1 and bar ≥ startBar
newBear = bearSig and trendDir[t−1] ≠ −1 and bar ≥ startBar
```
Net effect: a normal cross confirms on the **second** bar (one-bar lag); a cross with an ≥8-point gap confirms on the same bar. Only the first signal in each direction plots an arrow.

### "Momo" regime booleans (all on TM and Sig)
| name | condition |
|---|---|
| OscHigh / EmaHigh | TM ≥ 69 / Sig ≥ 69 |
| OscLow / EmaLow | TM ≤ 31 / Sig ≤ 31 |
| BullDouble | OscHigh & EmaHigh & TM > Sig |
| BearDouble | OscLow & EmaLow & TM < Sig |
| BullEmaOnly / BearEmaOnly | Sig extreme but TM not (→ "Caution") |
| BullOscOnly / BearOscOnly | TM extreme but Sig not |
| PosSpread1 | TM ≥ 66 & Sig ≥ 66 & (TM−Sig) ≥ 0.1 |
| NegSpread1 | TM ≤ 40 & Sig ≤ 40 & (TM−Sig) ≤ −0.1 |
| PosSpread2 | TM ≥ 60 & Sig ≥ 60 & gap ≥ 1 |
| NegSpread2 | TM ≤ 45 & Sig ≤ 45 & gap ≤ −1 |
| BullTrend | TM ≥ 55 & Sig ≥ 55 & gap ≥ 3.9 |
| BullTrend2 | TM ≥ 50 & Sig ≥ 50 & gap ≥ 5 |
| BearTrend (= BearTrend2, duplicated) | TM ≤ 50 & Sig ≤ 50 & gap ≤ −2 |
| BullOverride / BearOverride | gap ≥ +8 / ≤ −8 |
| TrendActive | OR of all spread/trend/override/double flags |

Note the **asymmetry**: bear-side spread requirements are looser (−2 vs +3.9/+5; 40/45 vs 66/60).

### Divergence detector
Pivot low at bar p when `low[p] == min(low over p−5..p+5)` (confirmed 5 bars later). Track last two pivot lows (bar index, price, and oscillator value = min of TM over a 5-bar window centred on the pivot) and likewise pivot highs.
```
bullDiv = 10 ≤ barsBetweenLows ≤ 100
        and lastLowPrice < prevLowPrice          # lower low in price
        and lastLowOsc − prevLowOsc ≥ 1          # higher low in oscillator
        and bar == lastLowBar + 5                # fires once, on confirmation bar
bearDiv = mirror (higher high in price, oscillator lower by ≥1)
```
A countdown state `divMachine` starts at +100 (bull) / −100 (bear) and increments each bar; label "Pos Div"/"Neg Div" shows for up to 10 bars, cancelled early if close breaks the divergence low by 2 ticks or TM breaks the prior oscillator low by 0.5 (mirror for bear).

### Bull/Bear trap detector
```
swingHigh = max(high[1..lookback]) ; newHigh = high > swingHigh[1] and high[1] ≤ swingHigh[1]
on newHigh: bullLevel = high ; brokenRes = swingHigh[1] ; bullBar = bar ; invalid = 0
age = bar − bullBar
invalid latches 1 once close > bullLevel + buffer      # breakout followed through
bullTrap = minConfirm ≤ age ≤ maxAge and close < brokenRes − buffer and not invalid[1]
```
Only the first trigger per breakout arms a label ("Bull Trap") for `labelBars`, cleared early if price makes a new high or closes back above the breakout level. Bear trap is the mirror.

## Outputs
| plot / label | trigger | style |
|---|---|---|
| `TrueMomentum` | always | weight 4; green if trendDir=+1 (or 0 and TM>Sig) else red |
| `EMA` (signal) | always | weight 4; same colour rule |
| `UpArrow` / `DownArrow` | `newBull` / `newBear`, plotted at Signal value | white, weight 5 |
| `OverSold`=30, `OverBought`=70, `MidLine`=50 | constants | white weight 3 |
| Label "Caution" | BullEmaOnly (red) or BearEmaOnly (green) | i.e., signal still extreme but oscillator has left the zone — colour is the *opposite* of the old trend |
| Label Momo | "Momo Elevated" if BullDouble/BearDouble or OscOnly or (Override & TM extreme); "Momo" if any other TrendActive flag; else "Neutral" | green if any bull flag, red if any bear flag, else gray |
| Label "ATR" | always; green if close > ATRTrailingStop(10, 3.1, EMA, modified) else red | |
| Label "Pos Div"/"Neg Div" | divMachine > 0 / < 0 | gray |
| Label "Bull Trap"/"Bear Trap" | trap active & countdown > 0 | gray |
| Label "Extreme" | TM ≥ 69 & Sig ≥ 69, or TM ≤ 31 & Sig ≤ 31 | blue (0,115,255) |

No alerts, no scan booleans in this file.

## Timeframe & MTF behavior
* Reads `close(period = HTF)` on a lower-TF chart. In thinkScript, historical lower-TF bars are **pre-filled with the completed HTF close**, so on a daily chart every daily bar of a historical week carries that week's *Friday* close. `Δ` is therefore non-zero only on the first daily bar of each week (and equals the full weekly change), while `Δ = 0` on the other four bars. **Lookahead:** Monday's value already knows Friday's close; backtests on history will be optimistic.
* **Live vs historical mismatch:** on the current (developing) HTF bar, `C_H[t]` updates every chart bar, so `Δ` becomes the *daily* change; after reload the week collapses into one impulse. The live oscillator path is not the historical path (classic repaint).
* **Effective smoothing:** since both A1 and A2 decay identically during the zero bars, the ratio equals an EMA over HTF bars with `α_H = 1 − (1−α)^m`, `m` = chart bars per HTF bar. Daily/weekly, L1 = 21, m = 5: α_H = 0.379 → **≈ 4.3-week EMA-RSI**. Weekly/monthly (L1 15, m ≈ 4.33) ≈ 3.6 months; hourly/daily (L1 30, m ≈ 6.5) ≈ 4.7 days. The table's varying L1 values collapse to "roughly a 4–5 HTF-bar RSI" in every regime. On historical data the oscillator is a **step function** that changes once per HTF bar.
* Recursive state: `trendDir`, divergence trackers, trap trackers, all via `CompoundValue` (bar-indexed, no HTF recursion). Bar-count warm-up `max(L1,L2)+25`.

## Python reference
```python
import numpy as np, pandas as pd

def ema(s, n): return s.ewm(alpha=2/(n+1), adjust=False).mean()

def true_momentum(c_htf: pd.Series, L1: int, L2: int):
    """c_htf: HTF close *as seen on each chart bar* (pre-filled if replicating TOS history;
    use the HTF's own bars if replicating the scan). Returns (TM, Signal)."""
    d  = c_htf.diff().fillna(0.0)
    a1, a2 = ema(d, L1), ema(d.abs(), L1)
    a3 = np.where(a2 > 0, a1 / a2, 0.0)
    tm = pd.Series(50 * (1 + a3), index=c_htf.index)
    return tm, ema(tm, L2)

def cross_signals(tm, sig, gap=8):
    above = tm > sig
    cu = above & ~above.shift(1, fill_value=False)
    cd = ~above & above.shift(1, fill_value=False)
    bull = (cu & ((tm - sig) >= gap)) | (cu.shift(1, fill_value=False) & above)
    bear = (cd & ((sig - tm) >= gap)) | (cd.shift(1, fill_value=False) & ~above)
    return bull, bear

def prefill_htf(daily_close: pd.Series, rule="W-FRI"):
    """Emulate TOS: every daily bar carries its week's final close."""
    return daily_close.groupby(daily_close.index.to_period(rule[0])).transform("last")
```
**Test vector 1** — HTF close rises by exactly +1 every HTF bar (no zeros): `Δ ≡ 1 ⇒ A1 = A2 ⇒ TM = 100` from bar 2 onward; Signal converges to 100 monotonically; no cross ever occurs; Momo label = "Momo Elevated" green; Extreme label on once Signal ≥ 69.
**Test vector 2** — HTF close alternates +1, −1, +1, …: `A1 → 0` (oscillates with amplitude ≈ α), `A2 → 1`, so `TM ≈ 50 ± 50α` (≈ 50 ± 4.5 for L1 = 21); Signal ≈ 50; crosses occur every bar but never with gap ≥ 8, so `confirmedBull/Bear` fire on alternate bars and `trendDir` flips each bar — arrows on each flip. Zero-change series (`Δ ≡ 0`) gives `A2 = 0 ⇒ TM = 50` exactly.

## Quant critique
* **What it measures:** an EMA-RSI of the higher-timeframe close, i.e., the fraction of recent HTF price change that was upward. Nothing "true" or novel — the 50·(1+A3) rescaling hides the RSI identity.
* **Free parameters:** 16×3 preset constants (48), cross gap (1), extreme bands (2), 12 spread/trend thresholds, ATR (2), divergence (7), trap (10) ≈ **80 hard-coded numbers, zero user inputs**. The L1 table is largely cosmetic because the MTF pre-fill makes the effective length ≈ 4–5 HTF bars in every regime.
* **Hidden thresholds:** labels use 69/31 while plotted lines say 70/30; "Momo" thresholds 66/60/55/50 and 40/45/50 are asymmetric with no stated rationale; `BearTrend2` is a verbatim duplicate of `BearTrend`.
* **Lookahead/repaint:** the dominant risk. Any historical performance claim for the arrows on a daily chart is contaminated by Friday-close knowledge on Monday. Use the HTF's own bars (the scan's formulation) for honest testing.
* **Overlap:** the same oscillator is re-implemented inside `ST_TrueMomentumScore`; the ATR label duplicates the Score's ATR component; the 69/31 bands duplicate the Scan's `OscAbove70/EmaAbove70` plots.
* **Failure modes:** chop around 50 produces alternating arrows (see test vector 2); the step-function nature means intra-week price action cannot move the oscillator on history; the trap detector's fixed tick buffers are instrument-scale dependent (1 tick on a $500 stock vs a $5 stock).

## Testable hypotheses
1. **RSI equivalence:** on HTF bars, `TM` equals `100·EMA(up)/(EMA(up)+EMA(down))` to machine precision (metric: max abs diff over a 5-year daily series < 1e-9).
2. **Effective length:** for daily/weekly, TM computed on pre-filled daily bars with L1 = 21 matches an EMA-RSI on weekly bars with α = 0.379 (metric: correlation > 0.999, MAE < 0.1 pts).
3. **Arrow edge with vs without lookahead:** forward 10-HTF-bar return after `newBull` is significantly lower when computed on HTF-bar-aligned data than on pre-filled data (metric: mean return difference, paired t-test across ≥ 200 signals on SPY/QQQ/IWM components).
4. **Gap-8 same-bar signal vs 2-bar confirmation:** the ≥8 "strong" cross has a higher hit-rate (close-to-close 5-bar return > 0) than the lagged confirmed cross (metric: hit-rate, sample ≥ 300 each).
5. **Caution label as exhaustion:** conditional on "Caution" (Sig ≥ 69, TM < 69), the next 10-bar return is below unconditional mean (metric: t-stat of difference; expect negative).
6. **Divergence:** "Pos Div" precedes a positive 20-bar return more often than random bars matched by TM level (metric: lift in probability, bootstrap CI).

## Open questions / undisclosed
* Whether `close(period=…)` pre-fill is what the author intended or an unrecognised artefact; the Scan (run on HTF bars) contradicts the chart study's effective length.
* `ATRTrailingStop` "modified" trail type — exact platform recursion not reproduced here; treat as chandelier-style flip stop.
* No documentation of why extreme band is 69/31 while lines are 70/30.
* Tick-size behaviour on cash indices / futures with non-uniform ticks.
