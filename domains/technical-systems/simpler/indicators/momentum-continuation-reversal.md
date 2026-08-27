# ST Momentum Continuation / Momentum Reversal (single-TF + MTF label variants) — clean-room spec
Source: `ST_MomentumContinuationSTUDY(1).ts` (05/20/25), `ST_MomentumReversalSTUDY(1).ts` (05/20/25), `ST_MTF_MomentumContinuationSTUDY(1).ts` (05/21/25), `ST_MTF_MomentumContinuation_ZeroVolumeSTUDY.ts` (07/18/25, "#hint: Use this version on volumeless tickers such as SPX"), `ST_MTF_MomentumReversalSTUDY(1).ts` (05/21/25) — all "(c) 2025 Simpler Trading LLC, By Eric Purdy"; source NOT reproduced; functional specification · Spec date 2026-08-26

## 1. Purpose
Two complementary bar-level triggers built on a 20-period Bollinger band:
- **Momentum Continuation (MC):** price has touched/exceeded the upper band within the last `signalWindow` bars, volume is above its 50-bar average, and the MACD(12,26,9) histogram is ≥ 0 → "buy continuation" (mirror for sell). It is a *condition*, true on every qualifying bar, not a one-shot.
- **Momentum Reversal (MR):** the bar that set a 21-bar low is stored; the **first close above that bar's high** (a reclaim), occurring within `signalWindow` bars of a lower-band touch → "reversal buy" (mirror: first close below the low of the 21-bar-high bar after an upper-band touch → "reversal sell"). One-shot per new extreme.
The MTF variants evaluate the same logic on six higher aggregations and render only **labels** (no arrows/plots), with a 2-bar "history" state so a signal that fired on a recent HTF bar is still visible.

## 2. Inputs

### `ST_MomentumContinuation` (upper study)
| name | default | meaning |
|---|---|---|
| `displayMode` | both (candles / arrows / both) | color candles, draw arrows, or both |
| `colorNoSignalCandles` | yes | paint non-signal bars gray (only if candles mode active) |
| `useVolume` | yes | require `volume > SMA50(volume)`; auto-disabled when `VWAP()` is NaN (volumeless symbol) |
| `signalWindow` | 5 | max bars since band touch (inclusive count; touch bar = 1) |

### `ST_MomentumReversal`
| name | default | meaning |
|---|---|---|
| `signalWindow` | 5 | as above |

### `ST_MTF_MomentumContinuation` / `_ZeroVolume` / `ST_MTF_MomentumReversal`
| name | default | meaning |
|---|---|---|
| `size` | LARGE | label font |
| `location` | BOTTOM_LEFT | label anchor |
| `historyBars` | 2 | HTF bars (excluding current) over which a past signal keeps a "history" color |
| `useVolume` | yes (MC only; absent in ZeroVolume and MR) | volume filter |
| `enableLabels` | yes | master switch; ZeroVolume additionally **self-disables on any symbol where `VWAP()` is not NaN** so it can coexist with the standard version |
| `higherTimeFrame0..5` | 2 min, 4 min, 10 min, 20 min, 30 min, 60 min | slots; each is evaluated only if chart aggregation ≤ slot aggregation |
| signalWindow | 5 (script constant, not exposed) | as above |

## 3. Computation (single-TF; MTF uses the same math on `close/high/low/volume(period = HTF_k)`)
1. `mid = SMA(close, 20)`, `sd = StDev(close, 20)`, `upper = mid + 2·sd`, `lower = mid − 2·sd`.
2. **Bars-since-touch counters:** `PH = 1 if high >= upper else PH[1] + 1`; `PL = 1 if low <= lower else PL[1] + 1`. (Uninitialized history makes the first bar 1, so the first ≤5 bars of loaded data trivially satisfy `PH <= 5`.)
3. **MC only:** `VA = SMA(volume, 50)`; `macd = EMA12(close) − EMA26(close)`; `sig = EMA9(macd)`; `Diff = macd − sig`.
   - `buy = PH <= signalWindow ∧ (volume > VA if useVolume else true) ∧ Diff >= 0`
   - `sell = PL <= signalWindow ∧ (volume > VA if useVolume) ∧ Diff <= 0`
   - Single-TF: `useVolume` is forced off when `VWAP()` is NaN. MTF standard version has **no** such fallback — on a volumeless symbol `volume > VA` is `0 > 0` = false, so it never signals; use the ZeroVolume build (volume condition removed entirely).
4. **MR only:**
   - `lowBar = low == Lowest(low, 21)` (bar making a fresh 21-bar low, inclusive of itself).
   - `HOLB` = `high` of the most recent `lowBar` (held until the next one).
   - `cntA` = 0 on a `lowBar`; else `cntA[1] + 1` if `close > HOLB`, else `cntA[1]`.
   - `buy = cntA == 1 ∧ cntA[1] == 0` → the first close above the low bar's high since that low was set. A new 21-bar low resets the counter, so each fresh low can produce exactly one buy.
   - Mirror: `highBar = high == Highest(high, 21)`, `LOHB` = its low, `cntB` counts closes below `LOHB`, `sell = cntB == 1 ∧ cntB[1] == 0`.
   - `ReversalBuy = buy ∧ PL <= signalWindow`; `ReversalSell = sell ∧ PH <= signalWindow`.
5. **MTF state code per slot** (`d_k`): `1` if buy now; else `−1` if sell now; else `11` if `Sum(buy, historyBars)[1] > 0` (a buy on any of the previous `historyBars` HTF bars, excluding current); else `−11` for sell history; else `0`. Priority buy > sell > buy-history > sell-history. Slot is skipped (`d_k = 0`, no label) when chart aggregation > HTF_k.

## 4. Signals / plots / labels / alerts / scan conditions
- **MC single-TF:** `buySignal` up-arrow (cyan, weight 3) / `sellSignal` down-arrow (orange) unless `displayMode = candles`; candle color cyan/orange/gray(optional) unless `displayMode = arrows`; hidden scan plots `BuyScan = buy`, `SellScan = sell`.
- **MR single-TF:** `ReversalBuySignal` up-arrow (green, weight 5), `ReversalSellSignal` down-arrow (red); hidden `BuyScan`/`SellScan` identical to the arrows.
- **MTF:** six `AddLabel`s, emitted in slot order 5→0 so the **leftmost label is the slowest slot (60 min)** and the rightmost the fastest (2 min). Text: "MC"/"MR" + aggregation name ("M", "W", "4D", "3D", "2D", "1D", "4H", "2H", or "<n>m" for ≤ 60 min; "?" otherwise). Color: MC cyan (1) / orange (−1) / blue (11) / dark orange (−11) / gray (0); MR green / red / dark green / dark red / gray.
- No alerts in any file. MTF versions expose **no plots**, so they cannot be scanned or used in conditional orders.

## 5. Repaint & look-ahead audit
- Single-TF: `buy/sell` use the current bar's `high/low/close/volume` → the condition can toggle intrabar and is final only at bar close. No future offsets. The `PH/PL` and `cnt` recursions are path-dependent from the start of loaded data (first ≤5 bars spuriously satisfy the window; the 21-bar extreme is undefined for the first 20 bars).
- MR's `buy` is a true one-shot (`cnt == 1 ∧ cnt[1] == 0`); no repaint after close.
- MTF: labels reflect the **forming** HTF bar live (flicker until HTF close). Historically irrelevant (labels have no history), but `Sum(buy, h)[1]` is computed in HTF bar-space so "history" means previous HTF bars, not chart bars.
- `IsNaN(VWAP())` gating is a symbol property, not time-varying — no repaint, but note it also disables volume logic on any symbol/session where VWAP is unavailable (e.g., some futures spreads, extended hours settings).
- AddLabel-only logic (MTF): entire signal path is presentation-only.

## 6. Portability notes
- Bollinger: `rolling(20).mean()`, `rolling(20).std(ddof=0 or 1 — thinkorswim divisor undocumented; ±2.6 % band width at N=20)`.
- MACD: `ewm(span=12/26/9, adjust=False)`.
- Counters: simple loops or `groupby(cumsum(touch))`. `Lowest(low,21)` = `rolling(21).min()` inclusive of current bar.
- Volume SMA50 needs the same aggregation's volume; on indices use the ZeroVolume rule (drop the filter).
- TrendSpider: Bollinger, MACD histogram, "bars since" can be expressed with its bars-since/`highest`/`lowest` primitives; the HOLB reclaim requires a scripted variable (value-at-event).
- thinkorswim-only: `VWAP()` NaN test, `GetAggregationPeriod`, `AssignPriceColor`, `AddLabel`.

## 7. Relationship to other Simpler studies
- Comments in MC ("disable so they don't clash with the volume-based and hammer then system") indicate MC/MR are companions to a separate hammer/volume signal study distributed with the same package (not in this file set; `ST_Big3_Slingshot_Signals` is the closest volume-based sibling).
- The MACD block (12/26/9) is the same construction as the Trend Rotation Reg oscillator with different lengths.
- `ST_MTF_MomentumContinuation_ZeroVolume` is a copy of the MTF MC with the volume term deleted and a self-hide rule; it is meant to be loaded **alongside** the standard one.
- No `reference` dependencies.

## 8. Testable hypotheses
1. **MC is a trend-persistence filter, not an entry timer:** Event = first bar of a `buy` run (buy true, buy[1] false) on 5-min ES. Hypothesis: the 10-bar forward return is positive on average but the maximum adverse excursion within 3 bars exceeds 0.5·ATR(14) in >50 % of events (i.e., entries need a pullback). Falsified if MAE median < 0.5·ATR.
2. **Volume filter adds edge on equities, none on index futures:** Compare `buy` with `useVolume` on vs off on SPY 5-min and on ES 5-min. Hypothesis: on-vs-off 10-bar mean return difference > 0 for SPY (p<0.05) and ≈ 0 for ES; falsified if the ES difference is also significant.
3. **MR reclaim beats naive band-touch reversal:** Event A = `ReversalBuy`; Event B = first bar with `PL == 1` (lower-band touch). Hypothesis: A's 20-bar win rate (close > entry) exceeds B's by ≥8 points; falsified otherwise.
4. **MTF alignment:** Event = MTF MC labels for 10, 20 and 30 min all in state 1 on the same chart bar (evaluated at 30-min close to avoid look-ahead). Hypothesis: 60-min forward return > single-slot (10 min only) events; falsified if not.

## 9. Open questions / undisclosed
- `signalWindow = 5` is fixed inside the MTF scripts; unknown whether the author intended to expose it.
- thinkorswim `StDev` divisor.
- The companion "hammer" system referenced in comments is not in the file set; whether MC/MR gate it or vice-versa is unknown.
- MTF versions lack any "chart aggregation > slot" label ("skipped") — silent omission may confuse users on higher-timeframe charts.
- Which `VWAP()` conditions return NaN (indices, some /ES spread symbols, extended-hours settings) is platform behaviour, not specified in code.
