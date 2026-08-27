# ST HiLo Elite (lower study + Scan) — clean-room spec
Source: `ST_HiLoEliteSTUDY.ts` (26 KB) and `ST_HiLoElite_ScanSTUDY.ts` (Simpler Trading, "(c) 2026 SimplerTrading, LLC", "Last update 7/15/26", "Created by Sam Shames" — source NOT reproduced; this is a functional specification) · Spec date 2026-08-26

## 1. Purpose
A **slow full-stochastic "thrust" state machine**. A 50-bar (intraday / weekly) or 99-bar (daily) stochastic `%D` (EMA-smoothed twice with length 3) is compared against a **ladder of 15 "cross-above" levels and 15 "cross-below" levels** (preset tables per timeframe class), plus a set of **rate-of-change triggers** at the extremes and two **proportional-jump triggers**. Any bull trigger flips a persistent state `thrust` to +1 (line turns green), any bear trigger flips it to −1 (red). Arrows mark **state flips**; "Strong" marks flips produced by ≥2 simultaneous triggers; "Slingshot" marks a flip that comes within 2 bars of an opposite trigger while `%D` is outside the 40–60 band. A second, much slower stochastic (the "cycle" line, `%D` with K = 55/100/35 and D = 55/100/50) is used only for two labels: "Confirmed" (thrust agrees with the cycle) and "Extreme" (cycle > 80 or < 20). The Scan study re-implements the triggers on the scan aggregation and exposes six boolean scan types.

## 2. Inputs
The chart study has **no user inputs**; everything is preset from the chart aggregation (`GetAggregationPeriod()`), with three regimes: **Intraday** (< DAY), **Daily** (= DAY), **Weekly+** (> DAY).

| constant | Intraday | Daily | Weekly+ | role |
|---|---|---|---|---|
| `A1` / `A2` | 80 / 20 | 80 / 20 | 80 / 20 | reference lines (plotted, white) |
| `P1` (K lookback) | 50 | 99 | 50 | primary stochastic |
| `P2` (D length) | 3 | 3 | 3 | primary |
| `P3` (slowing) | 3 | 3 | 3 | primary |
| `X3` (K lookback, cycle) | 55 | 100 | 35 | cycle stochastic |
| `X4` (D length, cycle) | 55 | 100 | 50 | cycle |
| slowing (cycle) | 3 | 3 | 3 | cycle |

Scan study: one input `scanType` ∈ {AnyBuy (default), AnySell, StrongBuy, StrongSell, SlingshotBuy, SlingshotSell}.

## 3. Computation

### 3.1 Primary stochastic (`SlowD`)
`FastK = 100·(close − Lowest(low, P1)) / (Highest(high, P1) − Lowest(low, P1))`; `FullK = EMA(FastK, 3)` (slowing); `SlowD = EMA(FullK, 3)`. Chart study uses the platform Full Stochastic with EXPONENTIAL averaging; the Scan re-implements it by hand and, when the range is zero, **carries forward the previous FastK** (the platform built-in's zero-range behaviour is not specified in the source).

### 3.2 Cycle stochastic (`SlowD_X`)
Same construction with `Highest/Lowest` over `X3`, slowing 3, then `SlowD_X = EMA(FullK_X, X4)`. Intraday: `EMA55(EMA3(FastK55))`; Daily: `EMA100(EMA3(FastK100))`; Weekly: `EMA50(EMA3(FastK35))`. Hidden plot; only feeds labels.

### 3.3 Level ladders (exact constants)
Bull triggers fire when `SlowD` **crosses above** any `OS_k`; bear triggers when it **crosses below** any `OB_k`. Despite the names, both ladders live mostly in the 25–76 band (they are not classic 20/80 overbought/oversold levels).

| k | OS Intraday | OB Intraday | OS Daily | OB Daily | OS Weekly+ | OB Weekly+ |
|---|---|---|---|---|---|---|
| 1 | 74.95 | 24.9 | 75.8 | 32.5 | 76.25 | 29 |
| 2 | 73.5 | 29.9 | 74.02 | 34 | 75 | 33.8 |
| 3 | 71 | 33 | 73 | 37.25 | 72.55 | 36.5 |
| 4 | 70 | 37.5 | 70.02 | 39.65 | 71 | 40 |
| 5 | 67.5 | 42 | 68.6 | 42.4 | 69.3 | 43.4 |
| 6 | 66 | 44.4 | 66.5 | 45.05 | 65 | 48.9 |
| 7 | 65 | 47.4 | 64.45 | 47.5 | 63.2 | 53.4 |
| 8 | 62 | 53.4 | 63 | 50.4 | 60.75 | 57 |
| 9 | 61 | 59.99 | 62.1 | 57.4 | 58.1 | 60.0 |
| 10 | 60 | 61.9 | 59.26 | 59.25 | 55 | 63.1 |
| 11 | 55.2 | 64.4 | 55.1 | 62 | 50.1 | 65 |
| 12 | 50.6 | 67.4 | 51.65 | 64.45 | 45.3 | 68.6 |
| 13 | 47.5 | 69.5 | 44.75 | 67.9 | 41 | 70 |
| 14 | 45.5 | 72 | 41.6 | 71.4 | 37.4 | 72.5 |
| 15 | 41 | 74 | 39.9 | 73.6 | 35.2 | 74.5 |

Effective reading: any upward crossing of a level in [41, 75] (intraday) is bullish; any downward crossing of a level in [24.9, 74] is bearish. Above ~76 / below ~25 only the ROC triggers can act. (Chart study also plots `OB1..3`/`OS1..3` as hidden white lines and a `fifty` line.)

### 3.4 Rate-of-change and jump triggers (all regimes; `Δ = SlowD − SlowD[1]`)
| name | condition |
|---|---|
| `OBSell` | 87.4 ≤ D ≤ 91.08 ∧ Δ ≤ −1.95 |
| `OBSell2` | 92.38 ≤ D ≤ 94.329 ∧ Δ ≤ −2.11 |
| `OBSell3` | 78.6 ≤ D ≤ 100 ∧ Δ ≤ −2.65 |
| `OBBuy` | 90.68 ≤ D ≤ 93.16 ∧ Δ ≥ 2.02 |
| `OBBuy2` | 87 ≤ D ≤ 96 ∧ Δ ≥ 2.5 |
| `OBBuy3` | 93.48 ≤ D ≤ 95.43 ∧ Δ ≥ 1.405 |
| `OBBuy4` | 81 ≤ D ≤ 100 ∧ Δ ≥ 3.14 |
| `OSSell` | 12.75 ≤ D ≤ 24.6 ∧ Δ ≤ −3.3 |
| `OSSell2` | 1 ≤ D ≤ 76 ∧ Δ ≤ −4.1 |
| `OSSell3` | 1 ≤ D ≤ 100 ∧ Δ ≤ −6 |
| `OSBuy` | 36 ≤ D ≤ 100 ∧ Δ ≥ 4.45 |
| `OSBuy2` | 22.5 ≤ D ≤ 100 ∧ Δ ≥ 5.05 |
| `DoubleBuy` | D ≥ 1.42·D[1] ∧ D ≥ 10 |
| `DoubleBuy2` | D ≥ 1.57·D[1] ∧ 7.5 ≤ D < 10 |
| `DoubleSell` | D ≤ 0.89·D[1] ∧ D ≥ 10 |

Scan drops the redundant `≤ 100` / `≥ 1` bounds in `OBSell3`, `OBBuy4`, `OSBuy`, `OSBuy2`, keeps `≥ 1` in `OSSell3` — numerically equivalent for D ∈ [0,100].

### 3.5 State machine
- `anyBuy` = any of the 15 `upD_k` ∨ OBBuy..OBBuy4 ∨ OSBuy, OSBuy2 ∨ DoubleBuy, DoubleBuy2 (23 sources). `anySell` = any of 15 `downD_k` ∨ OBSell..3 ∨ OSSell..3 ∨ DoubleSell (22 sources).
- **`thrust`** ∈ {+1, −1, 0}: `+1` if `anyBuy`; else `−1` if `anySell`; else `thrust[1]`; initial 0. Buy wins ties.
- `isNewBuyThrust = thrust[1] != +1`; `isNewSellThrust = thrust[1] != −1`.
- **`buyCount`** = number of the 23 buy sources true this bar, counted **only if `isNewBuyThrust`** (so it is 0 on any bar where the state was already +1). Each ladder level counts separately (crossing two levels in one bar = 2). `sellCount` mirrors.
- **`strongDirection`** ∈ {+1, −1, 0}: `+1` if `buyCount ≥ 2`; else `−1` if `sellCount ≥ 2`; else `0` if (`strongDirection[1] = +1` ∧ `sellCount ≥ 1`) or (`= −1` ∧ `buyCount ≥ 1`); else carry; initial 0. `isStrong = strongDirection != 0`. Because counts are only non-zero on flip bars, "strong" persists from a ≥2-trigger flip until the next opposite flip.
- **Slingshot:** `lastBuyBar` / `lastSellBar` = bar number of the most recent `anyBuy` / `anySell` **including the current bar**. `validZone = SlowD ≤ 40 ∨ SlowD ≥ 60`. `bullSlingshotEvent = anyBuy ∧ (bar − lastSellBar ≤ 2) ∧ validZone` (a sell trigger this bar or one of the previous two); `bearSlingshotEvent` mirrors. Sticky flags: `bullSlingshotSticky` = 1 on event, 0 on any `anySell`, else carry (event evaluated first, so a same-bar buy+sell sets it); `bearSlingshotSticky` mirrors with reset on `anyBuy`.
- Cycle relations: `BullCycle = SlowD > SlowD_X`, `BearCycle = SlowD < SlowD_X`; `BullCycle2 = SlowD_X > 80`, `BearCycle2 = SlowD_X < 20`.

## 4. Signals / plots / labels / alerts / scan conditions
- **`SlowD`** (weight 4) colored green RGB(0,191,0) when `thrust = +1`, red when −1, gray when 0. `SlowK` hidden. `OverBought`/`OverSold` (80/20, white, weight 3), `fifty` (50, white).
- **`BuyArrow`** (up, white, weight 5): on a bar with `isNewBuyThrust` and at least one buy source; y-position = the **lowest-k `OS_k` level crossed** (so the arrow sits on the ladder rung), or `SlowD` itself if only a ROC/jump trigger fired. **`SellArrow`** mirrors on `OB_k`. Arrows therefore mark **state flips** (first bull trigger after a non-bull state), not every trigger.
- 30 `UpSignal1..15`/`DownSignal1..15` plots and 15 `OverBoughtSell/Buy…`, `OverSoldSell/Buy…`, `UpSignalDouble/2`, `DownSignalDouble` plots are all **constant NaN** (dead code retained for style slots).
- `SlowD_X` (hidden, weight 5) colored green if `SlowD > SlowD_X` else red; `OverBought_X`/`OverSold_X` hidden.
- **Labels** (always on):
  1. Thrust label: "Strong Thrust + SS" if (`bullSlingshotSticky` ∨ `bearSlingshotSticky`) ∧ `isStrong`; else "Thrust + SS" if either sticky; else "Strong Thrust" if `isStrong`; else "Thrust" if `thrust ≠ 0`; else "". Color: green if `thrust = +1` ∨ `bullSlingshotSticky`; red if `thrust = −1` ∨ `bearSlingshotSticky`; gray otherwise.
  2. "Confirmed" (green if `BullCycle`, red if `BearCycle`) when (`thrust = +1` ∧ `BullCycle`) ∨ (`thrust = −1` ∧ `BearCycle`); otherwise "Unconfirmed" (gray).
  3. "Extreme" when `SlowD_X > 80` or `< 20` — both cases use the same blue RGB(0,115,255) (`Bull2` and `Bear2` are defined identically).
- **No alerts** in the chart study.
- **Scan** (`Scan` plot, boolean):
  - `AnyBuy`: `anyBuy ∨ anyBuy[1] ∨ strongBuyBar ∨ bullSlingshot` (2-bar window on any bull trigger).
  - `AnySell`: mirror.
  - `StrongBuy`: `strongBuyBar ∧ ¬strongBuyBar[1]` where `strongBuyBar = buyCount ≥ 2 ∧ thrust[1] ≠ +1`.
  - `StrongSell`: mirror.
  - `SlingshotBuy`: `anyBuy ∧ (anySell ∨ anySell[1] ∨ anySell[2]) ∧ validZone` (the *event*, not the sticky flag). `SlingshotSell`: mirror.
  - **Scan/chart discrepancy:** the Scan's `buyCount` collapses all 15 ladder crossings into **one** term (`upD`), so a bar crossing two rungs with no ROC trigger is "Strong" on the chart but **not** in the scan; scan "Strong" requires a rung cross plus a ROC/jump trigger, or two non-ladder triggers.

## 5. Repaint & look-ahead audit
- No higher-timeframe references and no negative offsets anywhere; all inputs are `high/low/close` of the current and prior bars. **Bar-close final; intrabar the current bar's `SlowD`, triggers, arrows and labels move until close** (the stochastic uses the forming bar's high/low/close).
- `crosses above/below` uses only `[0]` and `[1]`.
- **Path dependence:** `thrust`, `strongDirection`, `lastBuyBar/lastSellBar`, sticky slingshots are recursive from bar 1 with initial 0. The first arrow after load depends on the initial 0 state; after one buy and one sell trigger the state is history-independent. Different loaded-history lengths can change early arrows, and `SlowD_X` (EMA up to length 100 on a 100-bar stochastic) needs several hundred bars to converge, so the "Confirmed"/"Extreme" labels differ between a 1-year and a 5-year daily chart.
- Arrows never disappear once the bar closes (no future offsets). Labels are current-bar only (AddLabel) and carry no history; `Thrust + SS` and `Strong` states are visible only through the label, not through any plot — so they cannot be backtested from the chart study, only from the Scan (which exposes the event versions).
- Level constants differ by aggregation class; a study loaded on a 4-hour chart uses the Intraday set, on weekly/monthly the Weekly+ set.

## 6. Portability notes
- Stochastic: `rolling(P1).min/max`, then `ewm(span=3, adjust=False)` twice; cycle line `ewm(span=X4)` after the 3-span. Zero-range: choose carry-forward (Scan behaviour).
- `crosses above L` ⇒ `D[1] <= L < D` (or strict `<` on the prior bar — thinkorswim's exact touch semantics are undocumented in source; treat exact touches as negligible for continuous data).
- The ladder is 30 constants × 3 regimes — table above is complete and exact.
- State machine is a straightforward loop; vectorise with `np.select` + forward-fill for `thrust`, cumulative bar index for last-trigger distances.
- TrendSpider: Full Stochastic (K, 3, D) with EMA smoothing may not be available (TS typically offers SMA smoothing) — implement in a custom script; the 15-rung crossing and state persistence need scripted variables.
- thinkorswim-only: `StochasticFull` reference study, `CompoundValue`, `AddLabel`, `GetAggregationPeriod` presets.

## 7. Relationship to other Simpler studies
- `ST_TrueMomentumScore` (same author, same 7/15/26 date) embeds **this entire block** (identical presets, ladders, ROC constants, `SlowD_X` cycle line) as one component of its score — HiLo Elite is the standalone form.
- `ST_Ready_Aim_Fire_Pro` also builds on EMA-smoothed Full Stochastics but with short lengths (5/8/17) — different lineage.
- "Slingshot" terminology overlaps with `ST_Big3_Slingshot_Signals`, but the mechanics here (opposite triggers within 2 bars outside 40–60) are unrelated to the Big3 (EMA-pullback) slingshot.
- Scan is a reimplementation, not a `reference`; keep the two in sync when constants change.

## 8. Testable hypotheses
1. **Thrust flips are informative only outside the mid-band:** Event = `BuyArrow` bar (state flip to +1) on daily bars, split by `SlowD ≤ 40` vs `40 < SlowD < 60` vs `≥ 60` at the flip. Hypothesis: the 10-day mean return of the `≤ 40` group exceeds the mid-band group by ≥0.5 % and the mid-band group is indistinguishable from zero; falsified if the mid-band group is as good.
2. **"Strong" (≥2 simultaneous triggers) adds edge over plain flips:** Event A = chart-definition strong bull flip (`buyCount ≥ 2`), Event B = single-trigger flip. Hypothesis: A's 10-bar win rate (close > flip-bar close) exceeds B's by ≥5 points on 5-min ES over ≥300 events; falsified otherwise.
3. **Slingshot is a whipsaw, not a reversal:** Event = `SlingshotBuy` scan true. Hypothesis: within the next 5 bars a bear trigger (`anySell`) fires in >50 % of events and the 5-bar return is ≤ that of non-slingshot bull flips; falsified if slingshot flips outperform.
4. **Cycle confirmation filter:** Compare bull flips with "Confirmed" (`SlowD > SlowD_X`) vs "Unconfirmed". Hypothesis: Confirmed flips have higher 20-bar mean return; falsified if Unconfirmed ≥ Confirmed. Requires ≥500 bars of warm-up before the first counted event.
5. **Ladder density makes the state mostly a sign-of-slope proxy:** Hypothesis: on daily data, `thrust` agrees with `sign(SlowD − SlowD[1])` on >85 % of bars where 25 < SlowD < 76; if agreement is <70 %, the rungs contribute information beyond slope.

## 9. Open questions / undisclosed
- Provenance of the 90 ladder constants and 15 ROC/jump thresholds (values like 94.329, 1.405, 59.99, 70.02 strongly suggest an optimizer or hand-fit; no rationale in source). Out-of-sample validity is unknown.
- Why "OverSold" levels sit at 75 and "OverBought" at 25 — naming is inverted relative to the action (cross-above = buy).
- Platform `StochasticFull` handling of zero range (Scan carries forward; chart may output 0 or NaN).
- `crosses` exact inclusivity on touches.
- The 45 NaN plots suggest a previous per-trigger-arrow version; whether that version's arrows were at the level or at `SlowD` is unknown (current: ladder rung for level crosses, `SlowD` for ROC triggers).
- No inputs exist to override presets; users on unusual aggregations (e.g., 2-day) get the Weekly+ set silently.
