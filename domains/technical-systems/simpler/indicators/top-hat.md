# Top Hat (ST_MTF_KeltnerHedge) + Top Hat Scan — clean-room spec
Source: `ST_Top_HatSTUDY.ts` (header "ST_MTF_KeltnerHedge", By Eric Purdy, Last Revision 12/08/17, © 2017 Simpler Trading) and `ST_TopHatScanSTUDY.ts` (no header; Stock Hacker helper) — source NOT reproduced; this is a functional specification · Spec date 2026-08-26

## 1. Purpose
Flags bars whose high pierces the 2.5-ATR upper Keltner channel on **three higher timeframes at once** (default Day, Week and Month) — a "Top Hat" — or whose low pierces all three lower channels ("Bottom Hat"). It is a multi-timeframe extension/exhaustion marker used as a hedging/profit-taking cue rather than an entry. The scan file is a single-timeframe reduction (one Keltner on the scan's aggregation) so it can be run in Stock Hacker.

## 2. Inputs
| name | default | meaning | affects |
|---|---|---|---|
| `ATRFactor` | 2.5 | channel width multiplier | all three channels (scan: the one channel) |
| `higherHedgePeriod1` | WEEK | aggregation of channel 1 | chart study only |
| `higherHedgePeriod2` | MONTH | aggregation of channel 2 | chart study only |
| `higherHedgePeriod3` | DAY | aggregation of channel 3 | chart study only |
| fixed | length 20; price = HTF close | EMA and ATR length | all |

Each higher aggregation must be ≥ the chart aggregation (thinkorswim rejects a secondary period shorter than the chart's), so the default set only loads on daily-or-lower charts.

## 3. Computation
For each aggregation A ∈ {P1, P2, P3}:
* mid_A = EMA_20(close_A)
* atr_A = SMA_20(TrueRange_A), TrueRange on the A-timeframe high/close/low (max of H−L, |H−C_prev|, |L−C_prev| per the built-in)
* upper_A = mid_A + 2.5·atr_A; lower_A = mid_A − 2.5·atr_A
These series are evaluated on the higher timeframe's bar sequence and mapped onto chart bars (one value per HTF period).

Scan version: same with A = the scan's own aggregation (EMA_20 of close, SMA_20 of TrueRange, factor 2.5).

## 4. Signals / plots / labels / alerts / scan conditions
* `highZoneAlert` (boolean wedge up, magenta): chart-bar **high** > upper_P1 **and** > upper_P2 **and** > upper_P3.
* `lowZoneAlert` (boolean wedge down, magenta): chart-bar **low** < lower_P1 and < lower_P2 and < lower_P3.
* Alerts: "Top Hat Alert" / "Bottom Hat Alert" on every bar the condition is true (Alert.BAR, ring).
* Scan plots: `TopHat` = high > upper; `BottomHat` = low < lower (single timeframe, no MTF logic — a materially weaker condition than the chart study).
* Nothing is drawn for the channels themselves; only the wedges.

## 5. Repaint & look-ahead audit
* **HTF completed-bar leakage (historical bars).** On historical chart bars thinkorswim displays, for every chart bar inside a weekly/monthly period, that period's *final* EMA/ATR values (computed from the period's final close and true range). A Top Hat printed on a Tuesday in a past week is therefore judged against a channel that already incorporates Wednesday–Friday's data. Live, the current-period channel uses the in-progress HTF bar and moves intrabar. **Backtests on the plotted wedges overstate live behavior**; reproduce it by using only completed prior HTF bars (shift each HTF series by one HTF period) or by recomputing the in-progress EMA/ATR from partial data at each chart bar.
* Condition uses the current bar's high/low → provisional until the chart bar closes, but it cannot un-print after the bar closes (assuming the HTF channel is frozen, which it is not until the HTF period closes — a second source of historical/live mismatch).
* No `[−n]` offsets, no `HighestAll`, no recursion.
* The DAY channel on a daily chart is the chart's own timeframe — no leakage for that leg.

## 6. Portability notes
* Python: resample to D/W/M, compute EMA(20) of close and SMA(20) of true range per timeframe, forward-fill onto the chart index **using only closed periods** (or partial-period recomputation if the live behavior is wanted), then test high/low against all three.
* TrendSpider: MTF Keltner (EMA basis, SMA-ATR) is native; the "all three" AND is a simple condition. Verify that the platform's Keltner uses SMA of TR (not Wilder ATR) and EMA basis to match.
* thinkorswim-only: `fundamental(…, period=)` mapping; `Alert`.

## 7. Relationship to other Simpler studies
* Same Keltner block (EMA-20 basis, SMA-20 of TR) as `ST_HTF_KeltnerChannels` (`htf-helpers-layup.md`, length 21, factor 1.5) — the Top Hat is that channel at 2.5× and length 20, ANDed across three timeframes.
* Complements the Squeeze family (Keltner inside Bollinger) conceptually; no code sharing.
* The scan study is the only Stock Hacker entry point; the chart study's MTF condition cannot be scanned directly.

## 8. Testable hypotheses
1. **Mean reversion after a Top Hat.** Event: daily-chart Top Hat (high above D, W and M 2.5-ATR channels using only closed prior W/M bars). Hypothesis: 10-day forward return is negative on average and the 10-day max adverse excursion relative to the signal high exceeds 1 daily ATR in > 60% of cases. Falsified if forward return ≥ 0 or the excursion rate ≤ 50%.
2. **Leakage magnitude.** Count Top Hats using (a) plotted (completed-period) channels vs (b) closed-prior-period channels over 2015–2025 on SPY components. Hypothesis: (a) prints materially fewer (channels are wider by the period's end when the signal bar is an extreme); a difference > 20% confirms that the historical display is not tradable as shown.
3. **Single-TF scan is not equivalent.** The scan's TopHat on a daily scan should fire ≥ 3× as often as the MTF chart signal; if the multiple is < 1.5×, the extra timeframes add little.

## 9. Open questions / undisclosed
* Intended chart timeframe (the "hedge" naming suggests daily with W/M overlays, or 65-min with D/W/M).
* Whether the built-in `TrueRange` in thinkorswim is called with argument order (high, close, low) as intended (the source passes high, close, low — matches the built-in's signature, so the ATR is standard).
* Any recommended follow-through rule after a hat (none coded).
