# ST Trend Rotation — Reg and SD variants (base + Signals + Alert + Scan) — clean-room spec
Source: `ST_Trend_Rotation_RegSTUDY.ts` (rev 05/09/23), `ST_Trend_Rotation_Reg_SignalsSTUDY.ts` (header "ST_Trend_Rotation_Reg_Signals_MODIFIED", © 2022, 2025, rev 09/10/2025, "By Eric Purdy & Lorna St. George — added alert toggle and turned them off by default"), `ST_Trend_Rotation_Reg_AlertSTUDY.ts` (05/22/23), `ST_Trend_Rotation_Reg_ScanSTUDY.ts` (05/22/23), `ST_Trend_Rotation_SDSTUDY.ts` (05/22/23), `ST_Trend_Rotation_SD_SignalsSTUDY.ts` (08/14/23), `ST_Trend_Rotation_SD_AlertSTUDY.ts` (05/22/23), `ST_Trend_Rotation_SD_ScanSTUDY.ts` (05/23/23) — all Simpler Trading, "By Eric Purdy" unless noted; source NOT reproduced; functional specification · Spec date 2026-08-26

## 1. Purpose
Same six-timeframe "rotation" scaffold as Squeeze Rotation (see `squeeze-rotation.md`), but the per-timeframe oscillator is a **fast-minus-slow moving-average difference** (default EMA 3 − EMA 10 of close — a MACD-line / Raschke "3-10" style trend oscillator).
- **Reg** = the raw oscillator in price units. Nothing in the code is a regression; "Reg" is best read as *regular / un-normalized*. (Inference — see §9.)
- **SD** = the same oscillator converted to a rolling **z-score** over 200 bars: `(Value − SMA200(Value)) / StDev200(Value)`. Hence "SD" = standard deviation. Consequence: in SD the "zero line" is the oscillator's own 200-bar mean, so an SD zero-cross means "3-10 spread crossed its 200-bar average", not "EMA3 crossed EMA10".
Both base studies plot the six oscillators and color price bars by how many timeframes are rising/falling; Signals studies mark zero-crosses and turns; Alert/Scan expose the events.

## 2. Inputs

### Base Reg (`ST_Trend_Rotation_Reg`)
| name | default | meaning | affects |
|---|---|---|---|
| `colorPrice` | `aggregate` (none/aggregate/HTF0..5) | price-bar color mode | price bars |
| `fastLength` / `slowLength` | 3 / 10 | MA lengths (bars of each slot's aggregation) | oscillator |
| `averageType` | EXPONENTIAL | MA type for both | oscillator |
| price | CLOSE (**hard-coded `def`, not an input** in the Reg base) | source | oscillator |
| `numberOfTimeFrames` | 6 | slots ≥ index are NaN | all |
| `higherTimeFrame0..5` | 10, 5, 4, 3, 2, 1 min | aggregations (descending; 1-min chart intended) | all |
| `alternateOscillatorColors` | NO | YES = each line cyan when rising, magenta when falling; NO = fixed per-slot colors (orange, cyan, red, blue, magenta, lime) | lower pane |

### Base SD (`ST_Trend_Rotation_SD`)
As Reg plus: `standardDeviationLength` = 200 (z-score window, bars of each slot's aggregation); `price` **is** an input (default CLOSE).

### Signals (Reg and SD)
Same block as Squeeze Rotation Signals: `turnThreshold` (0.0; **price units in Reg, z-units in SD**), `keyTimeFrame` ("0"), `keyTimeFrameTurnLabel` ("10m turn"), `keyTimeFrameCrossLabel` ("10m cross"), `keyTimeFrameLabelOffsetATRs` (2.0), `alertTimeFrame` ("0"), `alertType` ("Cross"), `timeFrameNSignals` ("Both"), `timeFrameNSameSideTurns` (no), `numberOfTimeFrames` (6), the six aggregations, `fastLength` 3, `slowLength` 10, `averageType` EXPONENTIAL, `price` CLOSE. SD Signals adds `standardDeviationLength` 200. **Reg Signals (2025 MODIFIED) adds `enableAlerts` = NO**; SD Signals has no such toggle (alerts always armed).

### Alert (Reg / SD) — single aggregation
`alertDescription` "Ten Min", `fastLength` 3, `slowLength` 10, `turnThreshold` 0.0, `sameSideTurns` no, `averageType` EXPONENTIAL, `price` CLOSE, `higherAggregationPeriod` 10 min; SD adds `standardDeviationLength` 200.

### Scan (Reg / SD) — scan aggregation
`fastLength` 3, `slowLength` 10, `turnThreshold` 0.0, `averageType` EXPONENTIAL, `sameSideTurns` no; SD adds `standardDeviationLength` 200. Source is `close` (no `price` input).

## 3. Computation

### 3.1 Reg oscillator (per slot k, in slot bar-space)
`Value_k = MA(type, price@HTF_k, fast) − MA(type, price@HTF_k, slow)`; default `EMA3 − EMA10`.
Rising flag: `Value_k > Value_k[1]`; falling: `Value_k < Value_k[1]` (equal = neither). (The base study computes the [1] value as the difference of the two `[1]`-shifted MAs — algebraically identical to `Value[1]`.)

### 3.2 SD oscillator
`Value_k` as above, then `mean = SMA(Value_k, 200)`, `sd = StDev(Value_k, 200)`, `Z_k = (Value_k − mean) / sd`.
Rising flag `r_k = +1 if Z_k > Z_k[1] else −1` — **no neutral state**: flat (or NaN) counts as falling.

### 3.3 Events (Signals / Alert / Scan). Let `V` = `Value` (Reg) or `Z` (SD).
- **Cross** `c_k`: `+1` if `V > 0 and V[1] <= 0`; `−1` if `V < 0 and V[1] >= 0`; else 0.
- **Turn** `t_k` with threshold `tt`, flag `allowSST`:
  - turn up = `V > V[1] and V[2] >= V[1]` (trough at [1]) **and** (`V[1] < −tt` **or** (`allowSST` and `V[1] > 0`)).
  - turn down = `V < V[1] and V[2] <= V[1]` (peak at [1]) **and** (`V[1] > tt` **or** (`allowSST` and `V[1] < 0`)).
  - Threshold is tested on the **trough/peak value `V[1]`** (differs from Squeeze Rotation, which tests the current value).
  - **Reg_Alert deviation:** its same-side turn-down clause tests `V[1] > tt` instead of `V[1] < 0`, which is already covered by the primary clause → `sameSideTurns` has **no effect on bear turns** in Reg_Alert.
  - **SD_Alert deviation:** turn-down has **no same-side clause at all** → same net effect (SST only enables bull same-side turns).
  - Reg_Scan, SD_Scan, Reg_Signals, SD_Signals implement both sides correctly.
- **Bar-alignment gate** `b_k` (Signals only): `open == open@HTF_k and close[1] == close@HTF_k[1]` (first chart bar of an HTF bar, heuristic).
- **Slot enable defect (SD_Signals only):** `c2..c5` are gated on `numberOfTimeFrames > 1` instead of `> 2..5`, so with `numberOfTimeFrames` ∈ {2..5} the cross events of "disabled" slots still fire (turn events are gated correctly). Reg_Signals gates both correctly.

### 3.4 Aggregate counts
- Base Reg: `sumP` = # slots rising, `sumN` = −# slots falling (equal excluded from both).
- Base SD: `sumP` = # slots with `r_k = +1`, `sumN` = −# with `r_k = −1` (so `sumP − sumN` = active slots).
- Signals: `sumP/sumN` = # slots with aligned (`b_k`) cross ±1 and slot enabled for Cross; `sumPT/sumNT` for turns.

## 4. Signals / plots / labels / alerts / scan conditions
- **Base plots:** `Value0..Value5` (Reg: price units; SD: z-units), `ZeroLine`. Line colors per `alternateOscillatorColors`.
- **Base price coloring (`aggregate`):** lime/green/dark green when `sumP` = 6/5/4; orange/red/dark red when `sumN` = −6/−5/−4; gray otherwise. `HTFk` mode: cyan if slot k rising else magenta. With `numberOfTimeFrames < 6`, "6 of 6" is unreachable.
- **Signals plots:** `CrossUp` (up-arrow at `low`, white, weight 1) when `sumP > 0`; `CrossDown` (at `high`); `TurnUp` (up-arrow at `low`, weight 5, colored by lowest-index slot with `t_k=+1`, default RGB(0,255,0), color test ignores `b_k`); `TurnDown` (RGB(255,0,0)).
- **Bubbles:** for `keyTimeFrame` slot only, text from inputs, at `low − 2·ATR(14)` (lime, drawn below) / `high + 2·ATR(14)` (pink, drawn above). SD_Signals suppresses bubbles when the label is ""; **Reg_Signals does not** (empty bubble still drawn).
- **Chart alerts (Signals):** `alertCrossUp = CrossUp ∧ c_k=+1 (k = alertTimeFrame)`, no `b_k` on the alert-slot term; similarly CrossDown/TurnUp/TurnDown; gated by `alertType`; `Alert.BAR`, `Sound.Ring`. Reg_Signals additionally requires `enableAlerts` (default NO).
- **Alert studies:** hidden 1/0 plots `BullCross`, `BearCross`, `BullTurn`, `BearTurn` on `higherAggregationPeriod`; silent `Alert.BAR` with "Bull Cross <alertDescription>" etc.; no alignment gate → repeats each chart bar inside the HTF bar if chart is faster than the period.
- **Scan studies:** same four hidden 1/0 plots on the scan aggregation.

## 5. Repaint & look-ahead audit
- Identical HTF mechanics to Squeeze Rotation: historical chart bars carry the **completed** HTF bar's value, so Signals arrows (gated to the first chart bar of the HTF bar) are drawn up to (HTF/chart − 1) chart bars before the information existed. Live, every slot value, color and count repaints until HTF close.
- SD adds a second, subtler issue: the 200-bar mean/sd are HTF-bar windows (e.g., 200 ten-minute bars ≈ 5 sessions). Early in loaded history `sd` is undefined → NaN z, and `r_k` treats NaN as falling.
- Turn detection needs `[2]` → confirmed only two HTF bars after the trough; the arrow appears (historically) on the first chart bar of the confirming HTF bar.
- No use of intrabar `high/low` in the oscillator; `high/low` only position arrows/bubbles.
- No recursive `rec`/CompoundValue state; no AddLabel-only logic.
- Cross/turn on the chart-aggregation slot (1-min on a 1-min chart) are clean.

## 6. Portability notes
- Reg: `ewm(span=3)` − `ewm(span=10)` on close (thinkorswim EMA seeds on first value, α = 2/(n+1)); `averageType` may be SIMPLE/WEIGHTED/WILDERS/HULL — replicate only EXPONENTIAL unless needed.
- SD: `rolling(200).mean()` and `rolling(200).std(ddof=?)` — thinkorswim `StDev` divisor (population vs sample) is not documented in the source; at N=200 the difference is 0.25 %, immaterial for cross/turn events but flag it.
- MTF alignment as in `squeeze-rotation.md` §6 (shift HTF outputs to HTF close for a tradable replica).
- TrendSpider: "MACD" with (3,10) and signal ignored gives `Value`; z-score requires a custom script or "Standard Deviation" + arithmetic; multi-timeframe reference available.
- thinkorswim-only: `MovingAverage(AverageType…)`, `Fundamental(FundamentalType…, period=…)`, `AssignPriceColor`, `AddChartBubble`, `Alert`.

## 7. Relationship to other Simpler studies
- Scaffold (six slots, `b_k`, key-timeframe bubbles, alert routing, price-color ladder, Turn/Cross scripts) is shared verbatim with `ST_Squeeze_Rotation_Signals`; the SD family wraps the Reg oscillator in a z-score and is otherwise a copy.
- The Reg oscillator equals the MACD line of `ST_MomentumContinuation` with lengths changed (12/26 there, 3/10 here).
- No `reference` dependencies; each file re-embeds its scripts. Reg_Signals is the only file touched in 2025 (alert toggle).

## 8. Testable hypotheses
1. **SD z-cross vs Reg zero-cross timing:** Event R = 10-min Reg cross up (EMA3 > EMA10) at 10-min close; Event S = 10-min SD cross up. Hypothesis: S occurs on average ≥1 ten-minute bar *earlier* than R in the same swing (because the 200-bar mean of a trending oscillator is offset from zero) and has a lower win rate on a 6-bar horizon. Falsified if S is not earlier or wins more.
2. **Turn-below-threshold quality scales with `tt`:** For SD_Scan on 5-min bars, compare `BullTurn` with `tt = 0` vs `tt = 1.0` vs `tt = 2.0`. Hypothesis: mean 12-bar forward return is monotonically increasing in `tt` while event count falls ≥60 % per step; falsified if non-monotone.
3. **Rising-count breadth predicts continuation:** Event = base SD `sumP` reaching 6 from ≤4 within one 1-min bar (all six z-scores rising). Hypothesis: next 15-min return sign matches the 10-min oscillator sign >55 % of the time; falsified at ≤50 %.
4. **Reg_Alert bear same-side turns are dead:** Deterministic check — with `sameSideTurns = yes`, the count of `BearTurn` events from Reg_Alert equals the count with `sameSideTurns = no`, while `BullTurn` counts differ. Confirms the §3.3 defect.

## 9. Open questions / undisclosed
- Meaning of "Reg" is not stated anywhere in code; "regular" is inferred from the SD contrast. Could also be marketing shorthand for "regime"; nothing depends on it.
- thinkorswim `StDev` divisor (N vs N−1).
- Whether the `numberOfTimeFrames` gate bug in SD_Signals and the SST asymmetries in both Alert studies were ever corrected in later revisions (files in hand are 2023, only Reg_Signals is 2025).
- Intended turn threshold units for SD (z-units) are undocumented; the script default `tt = 2` is overridden by the top-level default 0.0, suggesting the author considered ±2σ at some point.
- Why the base Reg study hard-codes `price` while every sibling exposes it.
