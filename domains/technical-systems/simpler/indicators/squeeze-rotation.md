# ST Squeeze Rotation (base + Signals + Alert + Scan) — clean-room spec
Source: `ST_Squeeze_RotationSTUDY.ts`, `ST_Squeeze_Rotation_SignalsSTUDY.ts`, `ST_Squeeze_Rotation_AlertSTUDY.ts`, `ST_Squeeze_Rotation_ScanSTUDY.ts` (Simpler Trading, © 2022-23 — source NOT reproduced; this is a functional specification) · Header: "By Eric Purdy", revisions 05/09/23 (base), 08/14/23 (Signals), 05/22/23 (Alert, Scan) · Spec date 2026-08-26

## 1. Purpose
A six-timeframe stack of the classic TTM-Squeeze **momentum histogram** (linear-regression of close minus the mean of a 20-bar Donchian midline and a 20-bar EMA). "Rotation" here means **timeframe rotation**, not sector rotation: the trader watches momentum flip first on the fastest aggregation (default 1 min) and then "rotate" up through 2, 3, 4, 5 and 10 min as a move matures. The base study draws all six histograms in one lower pane and colors price bars by how many of the six agree (4/5/6 of 6). The Signals study prints per-bar arrows when any timeframe's histogram **crosses zero** or **turns** (V-bottom / A-top), the Alert study fires the same events for one timeframe, and the Scan study exposes the four events on the scan aggregation.

## 2. Inputs

### Base (`ST_Squeeze_Rotation`)
| name | default | meaning | affects |
|---|---|---|---|
| `colorPrice` | `aggregate` (enum: none, aggregate, HTF0..HTF5) | price-bar coloring mode: aggregate count, one chosen timeframe, or off | price bars |
| `zeroLineFilter` | NO | when YES, aggregate count only credits histograms that are *above zero and rising* (bull) / *below zero and falling* (bear) | aggregate count |
| `useSqueezeColors` | YES | histogram lines colored by 4-state momentum color; NO = one fixed color per timeframe | lower pane |
| `higherTimeFrame0..5` | 10 min, 5 min, 4 min, 3 min, 2 min, 1 min | the six aggregations (note: named "higher" but defaults *descend*; designed for a 1-min chart) | all |
| `numberOfTimeFrames` | 6 | slots ≥ this index are NaN/ignored (slot 0 is always on) | all |

### Signals (`ST_Squeeze_Rotation_Signals`)
| name | default | meaning | affects |
|---|---|---|---|
| `turnThreshold` | 0 | `tt`: turn-up only counts if histogram < −tt; turn-down only if > +tt (histogram units) | turn events |
| `numberOfTimeFrames`, `higherTimeFrame0..5` | as base | same | all |
| `keyTimeFrame` | "0" (enum "0".."5","None") | which slot gets text bubbles | bubbles |
| `keyTimeFrameTurnLabel` / `keyTimeFrameCrossLabel` | "10m turn" / "10m cross" | bubble text; empty string suppresses | bubbles |
| `keyTimeFrameLabelOffsetATRs` | 2.0 | bubble vertical offset in ATR(14) multiples | bubbles |
| `alertTimeFrame` | "0" | slot whose events fire chart alerts | alerts |
| `alertType` | "Cross" (Cross/Turn/Both) | which event class alerts | alerts |
| `timeFrameNSignals` (N=0..5) | "Both" (Cross/Turn/Both/None) | per-slot enable of arrow events | arrows/bubbles |
| `timeFrameNSameSideTurns` | no | allow "same-side" turns (trough while > 0, peak while < 0) for slot N | turn events |

### Alert (`ST_Squeeze_Rotation_Alert`) — single timeframe
| name | default | meaning |
|---|---|---|
| `alertDescription` | "Ten Min" | text appended to alert message |
| `turnThreshold` | 0 | as above |
| `sameSideTurns` | no | as above |
| `period` | 10 min | the one aggregation evaluated |

### Scan (`ST_Squeeze_Rotation_Scan`) — chart/scan aggregation only
| name | default | meaning |
|---|---|---|
| `turnThreshold` | 0 | as above |
| `sameSideTurns` | no | as above |

## 3. Computation

### 3.1 Per-timeframe momentum histogram (shared block, all four files)
For aggregation `aP`, using that aggregation's `c`,`h`,`l`:
1. `donchMid = (Highest(h,20) + Lowest(l,20)) / 2`
2. `ema20 = EMA(c, 20)`
3. `dev = c − (donchMid + ema20)/2`
4. `hEst = LinRegValue(dev, 20)` — the fitted value at the current bar of an OLS line over the last 20 bars (thinkorswim `Inertia`). All lengths are **20 bars of the target aggregation**, identical across slots; there is no per-timeframe length scaling.

Engine note: because every operand carries `period = aP`, thinkorswim evaluates the whole expression (Highest/Lowest/EMA/LinReg and the `[1]`,`[2]` offsets) in **HTF bar-space**, then maps each HTF bar's value onto the chart bars it contains. So `hEst[1]` = previous *HTF* bar.

### 3.2 Four-state color code (base study)
`state = 3` if `hEst > 0 and hEst > hEst[1]` (cyan, "positive rising"); `2` if `hEst > 0` otherwise (blue, "positive falling/flat"); `1` if `hEst < 0 and hEst < hEst[1]` (red, "negative falling"); else `0` (yellow, "negative rising/flat", and also exactly-zero). Asymmetry: positive-and-flat → 2, negative-and-flat → 0.

### 3.3 Aggregate counts (base study)
- `sumP` = number of active slots with state ∈ {3, 0} → "histogram rising" regardless of sign.
- `sumN` = −(number with state ∈ {1, 2}) → "histogram falling".
- With `zeroLineFilter = YES`: `sumPF` counts only state 3, `sumNF` only state 1.
- Disabled slots are NaN and count as 0, so with `numberOfTimeFrames = k < 6` the maximum is k (never "6 of 6").

### 3.4 Events (Signals/Alert/Scan)
Per slot k, evaluated in that slot's bar-space:
- **Cross**: `c_k = +1` if `hEst > 0 and hEst[1] <= 0`; `−1` if `hEst < 0 and hEst[1] >= 0`; else 0.
- **Turn** (`t_k`): with threshold `tt` and flag `allowSST`:
  - `+1` (turn up) if `hEst > hEst[1] and hEst[1] <= hEst[2]` (a trough at [1]) **and** (`hEst < −tt` **or** (`allowSST` and `hEst > 0`)).
  - `−1` (turn down) if `hEst < hEst[1] and hEst[1] >= hEst[2]` (a peak at [1]) **and** (`hEst > tt` **or** (`allowSST` and `hEst < 0`)).
  - Note the threshold is applied to the **current** histogram value, not the trough/peak value (contrast Trend Rotation, which tests `Value[1]`).
- **Bar-alignment gate** `b_k` (Signals only): `open == open(period=HTF_k) and close[1] == close(period=HTF_k)[1]` — heuristic detector of "this chart bar is the first bar of a new HTF_k bar". Always true when HTF_k equals the chart aggregation; false positives possible when prices repeat.

### 3.5 Signals aggregation
- `sumP` = Σ_k [c_k = +1 ∧ b_k ∧ slot k enabled for Cross]; `sumN` likewise for −1.
- `sumPT` = Σ_k [t_k = +1 ∧ b_k ∧ slot k enabled for Turn]; `sumNT` for −1.
- Disabled slots (index ≥ `numberOfTimeFrames`) contribute 0.

## 4. Signals / plots / labels / alerts / scan conditions

### Base study plots
- `h1..h6`: the six histograms (line plots in one lower pane), colored per §3.2 when `useSqueezeColors`, else fixed red/white/yellow/blue/green/violet by slot. `zero` reference line.
- Price coloring (`AssignPriceColor`):
  - `aggregate` and `zeroLineFilter = NO`: lime if `sumP == 6`, green if 5, dark green if 4; else orange if `sumN == −6`, red if −5, dark red if −4; else gray. (Bull test precedes bear test; the two are mutually exclusive per slot so no true conflict.)
  - `aggregate` and `zeroLineFilter = YES`: same thresholds on `sumPF`/`sumNF`.
  - `HTFk`: bar takes slot k's 4-state color.
  - `none`: unchanged.

### Signals study plots
- `CrossUp`: boolean up-arrow at `low` when `sumP > 0` (white, weight 1). `CrossDown`: down-arrow at `high` when `sumN > 0`.
- `TurnUp`: up-arrow at `low` when `sumPT > 0`, weight 5, colored by the lowest-index slot with `t_k = +1` (all six per-slot colors default to RGB(0,255,0); the color test does **not** apply `b_k`). `TurnDown` symmetric (RGB(255,0,0)).
- Bubbles (only for `keyTimeFrame` slot, only if label text non-empty): "…turn"/"…cross" at `low − 2·ATR(14)` (bull, lime) or `high + 2·ATR(14)` (bear, pink). Bubble conditions include `b_k`.
- Chart alerts (`Alert.BAR`, `Sound.Ring`), gated by `alertType`: `alertCrossUp = CrossUp ∧ (c_k = +1 for k = alertTimeFrame)` — **note the alert branch does not apply `b_k`**, so it fires when *some* aligned slot crossed and the alert slot crossed on any of its bars; same for CrossDown / TurnUp / TurnDown.

### Alert study (single aggregation `period`)
Hidden plots `BullCross`, `BearCross`, `BullTurn`, `BearTurn` = 1/0 from `c`,`t` on `period`; each raises a silent `Alert.BAR` with message "Bull Cross <alertDescription>" etc. No bar-alignment gate: on a chart faster than `period` the cross condition stays true on every chart bar inside the HTF bar, so the alert repeats once per chart bar.

### Scan study
Same four hidden 1/0 plots, computed on the scan aggregation (no `period` argument). Scan on e.g. `BullTurn is true`. Defaults: `tt = 0`, SST off.

## 5. Repaint & look-ahead audit
- **HTF mapping look-ahead (Signals, historical bars):** thinkorswim writes a *completed* HTF bar's value onto every chart bar inside it. The arrow is gated by `b_k` to the **first** chart bar of the HTF bar, so historically it is drawn up to (HTF/chart − 1) chart bars before the HTF close that produced it (e.g., 9 one-minute bars early for the 10-min slot). Any backtest that acts on the arrow bar's close is contaminated.
- **Live repaint:** during the forming HTF bar, all slot values (and thus `c_k`, `t_k`, colors, price-bar color) update tick by tick and can flip; the first-bar arrow can appear then vanish. Values are only final at HTF close.
- **Base study price coloring:** the current HTF bar's contribution to `sumP/sumN` repaints until HTF close; historical bars show the final state (which was not knowable at the time for bars other than the last chart bar in each HTF bar).
- `[1]`,`[2]` offsets are HTF-bar offsets, not chart-bar offsets.
- Turn/cross use `close` only (via `hEst`); `high/low` enter only through the Donchian midline (no intrabar high/low trigger).
- LinReg with 20-bar window is not recursive; no `rec`-style path dependence. No `AddLabel`-only logic.
- The 1-min slot on a 1-min chart is exact (b = always true, no look-ahead).
- Scan/Alert single-aggregation variants are clean when run on the same aggregation as their target.

## 6. Portability notes
- Histogram: pandas `rolling(20).max/min`, `ewm(span=20, adjust=False)` (thinkorswim EMA seeds with the first value, α = 2/21), LinReg endpoint via `np.polyfit` on the last 20 points or TA-Lib `LINEARREG(dev, 20)`.
- MTF: resample OHLC to each aggregation, compute in that bar-space, then map back **with a shift so a chart bar only sees HTF values whose bar has closed** (i.e., `[1]` semantics) if you want a non-look-ahead replica; replicating thinkorswim's history requires no shift but is not tradable.
- `b_k` gate → replace with an explicit "first sub-bar of HTF bar" flag from timestamps.
- TrendSpider: "TTM Squeeze Pro momentum" / "Linear Regression" primitives exist; multi-timeframe indicator referencing is supported but confirm its close-of-bar alignment.
- thinkorswim-only: `Inertia`, `AssignPriceColor`, `AddChartBubble`, `Alert`.

## 7. Relationship to other Simpler studies
- The histogram block is byte-for-byte the same math as `ST_MultiHistogramUltra` (see `multi-histogram-ultra.md`; there, `Length` is an input; here fixed 20) and the momentum half of the `ST_SqueezeUltra`/`ST_Big3_Squeeze` families (`squeeze-ultra.md`).
- Same 6-slot scaffolding, `b_k` gate, key-timeframe bubbles, alert routing and price-color scheme as `ST_Trend_Rotation_Reg/SD_Signals` (see `trend-rotation.md`); only the per-slot oscillator differs.
- Base ⇐ nothing; Signals/Alert/Scan are independent (each re-embeds the histogram script); no study consumes another via `reference`.

## 8. Testable hypotheses
1. **Rotation leads price:** Event = first chart bar where `sumP` (base, `zeroLineFilter=NO`) rises from ≤3 to ≥5 with the 10-min slot in state 3. Hypothesis: mean 30-min forward return > 0 and > unconditional; falsified if not significant at p<0.05 over ≥500 events on ES 1-min.
2. **Turn-up below zero has edge; same-side turns do not:** Event A = 10-min `t=+1` with `tt=0`, SST off, evaluated **at the 10-min bar close** (no look-ahead); Event B = 10-min SST-only turn-up (trough while > 0). Hypothesis: A's 6-bar (60-min) forward return distribution has a higher mean than B's; falsified if B ≥ A.
3. **Look-ahead inflates apparent performance:** Compare P&L of "buy at CrossUp arrow bar close" using thinkorswim history vs. using arrows delayed to the HTF close. Hypothesis: the delayed version's win rate is ≥5 points lower; if equal, the repaint concern is immaterial for this aggregation pair.
4. **Full-stack agreement is rare and mean-reverting:** Event = `sumPF == 6` (all six positive and rising). Hypothesis: within the next 10 one-minute bars, at least one slot flips to state 2 in >80% of cases (exhaustion), and 10-bar forward return is not distinguishable from zero.

## 9. Open questions / undisclosed
- Whether "Rotation" is meant to be read as *sequence* (fast → slow timeframes) is inferred from the defaults; no code enforces ordering.
- The `Alert` branch of the Signals study omits `b_k`; unclear if deliberate (to alert on any bar of the HTF bar) or an oversight.
- Turn threshold is compared against the current value, unlike the Trend Rotation family which uses the [1] value — inconsistency across the product line, probably unintentional.
- thinkorswim `Inertia` regression exact weighting and its behaviour on the first 19 bars is undocumented (assumed NaN/partial).
- No guidance in code on which chart aggregation to use; defaults imply 1-min charts (a 1-min slot on a 5-min chart errors in thinkorswim because secondary aggregation must be ≥ chart aggregation).
