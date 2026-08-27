# HTF helpers (HTF EMA, HTF Keltner, HTF %-from-EMA label) · Layup Channels · Channel-Percent column — clean-room specs
Sources (Simpler Trading; source NOT reproduced; these are functional specifications) · Spec date 2026-08-26
| file | header |
|---|---|
| `ST_HTF_EMASTUDY.ts` | By Eric Purdy, Last Revision 11/07/22, © 2022 |
| `ST_HTF_KeltnerChannels_090822STUDY.ts` | By Eric Purdy, Last Revision 09/08/22, © 2022 |
| `ST_HTF_PercentFromEMALabel_090822STUDY.ts` | By Eric Purdy, Last Revision 09/08/22, © 2022 |
| `ST_LayupChannelsSTUDY.ts` | © 2015 Simpler Trading, Revision 08/16/15 |
| `ST_ChannelPercent_CustomColumnSTUDY.ts` | © 2015 Simpler Trading, Revision 08/16/15 |

---
# A. ST_HTF_EMA

## A1. Purpose
Plots one higher-timeframe EMA (default daily 21) on any lower-timeframe chart, optionally with a ±% envelope and cloud, a label showing the chart close's % distance from that EMA, and an alert when the distance exceeds the envelope width.

## A2. Inputs
| name | default | meaning |
|---|---|---|
| `length` | 21 | EMA length on the HTF |
| `timeFrame` | DAY | HTF aggregation |
| `timeFrameLabel` | "Daily" | free text for the label (not derived from `timeFrame`) |
| `envelopePercentage` | 0.75 | envelope half-width in % and alert threshold |
| `showEnvelope` | no | draw envelope + cloud |
| `showLabel` | yes | label |
| `alertON` | no | alert |

## A3. Computation
ema = EMA_21(close_HTF). upper = ema·(1 + 0.75/100), lower = ema·(1 − 0.75/100) when shown. pct = 100·(close_chart − ema)/ema.

## A4. Signals / plots / alerts
Plot ema (white, weight 5); envelope lines + gray cloud; label "Pct From <label> EMA<len>: x.xx%"; alert (silent) when |pct| > envelopePercentage.

## A5. Repaint audit
HTF completed-bar leakage on historical bars (each chart bar inside a day/week shows that period's final EMA); live, the current-period EMA updates with the in-progress HTF close. `pct` mixes the live chart close with that EMA. No offsets, no recursion.

---
# B. ST_HTF_KeltnerChannels

## B1. Purpose
Single higher-timeframe Keltner channel (EMA basis, SMA-of-true-range width) drawn on a lower-timeframe chart.

## B2. Inputs
`Length` = 21; `ATRMultiplier1` = 1.5; `higherAggregationPeriod` = HOUR.

## B3. Computation
mid = EMA_21(close_HTF); atr = SMA_21(TrueRange_HTF); upper = mid + 1.5·atr; lower = mid − 1.5·atr.

## B4. Plots
Mid, Upper_Band, Lower_Band (cyan, weight 2). No signals/alerts.

## B5. Repaint audit
As A5 (completed-period values on history; in-progress values live). Requires HTF ≥ chart aggregation.

---
# C. ST_HTF_PercentFromEMALabel

## C1. Purpose
Label-only: % distance of the **HTF close** (not the chart close) from the HTF EMA.

## C2. Inputs
`timeFrameLabel` = "Daily"; `EMALength` = 21; `higherTimeFrame` = DAY.

## C3. Computation / label
ma = EMA_21(close_HTF); pct = 100·(close_HTF − ma)/ma; label "Pct From <label> EMA<len>: x.xx%" (white).

## C4. Repaint audit
Label-only; live value uses the in-progress HTF close. Differs from A's label only in using close_HTF instead of the chart close (identical on the last bar of a period).

---
# D. ST_LayupChannels

## D1. Purpose
Donchian-style channels of the *prior* N bars on three scales — intraday (21 chart bars), daily (21 daily bars) and "yearly" (252 daily bars) — with labels giving where the close sits inside each channel as a percentage (0% = at the channel low, 100% = at the high). Simpler's "layup" language refers to entries near a channel edge with room to the other edge.

## D2. Inputs
| name | default | meaning |
|---|---|---|
| `yearlyChannelPeriod` | 252 | daily bars for the yearly channel |
| `dailyChannelPeriod` | 21 | daily bars for the daily channel |
| `intradayChannelPeriod` | 21 | chart bars for the intraday channel (intraday charts only) |

## D3. Computation
* intradayHigh/Low = highest high / lowest low of the previous 21 chart bars, **excluding the current bar** (one-bar offset); only on charts below DAY.
* dailyHigh/Low = highest/lowest of the previous 21 completed daily bars; yearlyHigh/Low = previous 252 daily bars (evaluated on the daily series, then mapped to chart bars; on a daily chart the offset excludes today).
* rangePct_X = 100·round((close − low_X)/(high_X − low_X), 2) if the range > 0 else 0 → whole-percent resolution (rounded to 2 dp *before* scaling by 100).

## D4. Plots / labels
Intraday channel (cyan), daily (yellow, weight 2), yearly (magenta, weight 3). Labels "<N> period daily channel: x%" (yearly, magenta; daily, yellow) and "<N> period intraday channel: x%" (cyan, intraday charts only). No alerts/scan outputs.

## D5. Repaint audit
* Channels use *completed* prior bars (offset 1) → no look-ahead, no intrabar drift of the channel itself; only the % label moves with the live close.
* On intraday charts the daily/yearly channels are stepped by day and exclude the current day — clean.
* Values are unaffected by the amount of loaded history beyond the 252 daily bars required (if fewer are loaded the yearly channel uses what exists).

---
# E. ST_ChannelPercent_CustomColumn

## E1. Purpose
Stock Hacker / watchlist column: position of the close within the previous `lookback` bars' high–low channel, in whole percent.

## E2. Inputs
`lookback` = 21.

## E3. Computation
high_ch = highest high of the previous 21 bars (excluding current); low_ch = lowest low likewise; Rangepercent = 100·round((close − low_ch)/(high_ch − low_ch), 2), 0 if the range is not positive. Output can exceed 100 or go below 0 when the current bar breaks the prior channel.

## E4. Repaint audit
Clean (prior bars only; current close live).

---
# F. Portability notes (all five)
* Python: resample to the HTF, EMA/SMA/true range, forward-fill onto chart bars **from closed periods only** to avoid the leakage in A/B/C; Donchian channels = rolling max/min shifted by one.
* TrendSpider: MTF EMA, MTF Keltner (check EMA basis + SMA-TR width) and Donchian are native; the % labels are simple expressions.
* thinkorswim-only: `fundamental(…, period=)`, `AddLabel`, `AddCloud`.

# G. Relationship to other Simpler studies
* B is the single-timeframe building block of the Top Hat (`top-hat.md`: same EMA/SMA-TR Keltner, length 20, factor 2.5, three timeframes ANDed).
* A/C share the "% from EMA" label idea with the Big-3 studies' distance-from-21-EMA readouts; A is the general-purpose one.
* D/E are the 2015 "Simpler Indicators" generation (same header family as `ST_IntradayVolAvg` in `vscore-volume-suite.md`); the channel-percent column is the scan-side twin of the Layup labels.

# H. Testable hypotheses
1. **Layup edge**: event = daily close with daily-channel % ≤ 10 while yearly-channel % ≥ 70 (pullback in an uptrend). Hypothesis: 10-day forward return > unconditional; falsified if not significant on a large-cap universe 2010–2025.
2. **Envelope alert as exhaustion**: the 0.75% default is too small to be meaningful on daily equities, so test the mechanism at 3%: event = daily bar where |pct from daily EMA21| first exceeds 3%. Hypothesis: the 5-day forward return has the opposite sign to the excursion in > 55% of cases; falsified otherwise.
3. **HTF Keltner 1.5×** on the hourly: bars closing outside the band revert to the mid within 20 chart bars in > 70% of cases; falsified if < 60%.
4. **Leakage check** for A/B: recompute the daily EMA on a 5-min chart using closed days only and measure the mean absolute difference from the plotted (completed-day) series during the day; if > 0.1% of price, backtests on the plotted line are materially biased.

# I. Open questions / undisclosed
* Why `timeFrameLabel` is free text rather than derived (risk of mislabeled charts).
* The precise "layup" entry rule (which channel edge, which timeframe alignment) is not in code — only the channels and percentages are.
