# Sam Cloud + Multi MA (True Momentum package helpers) — clean-room spec
Sources: `ST_SamCloudSTUDY.ts` (Simpler Trading, © 2026; "Created by Sam Shames · Last update 5/5/26") and `ST_Multi_MASTUDY.ts` (© 2020; "By Sam Shames · Last Revision 5/1/26") — source NOT reproduced; this is a functional specification · Spec date 2026-08-26

**Combined spec:** both files are trivial display helpers with no signal logic, so they share one document.

## 1. Purpose
- **Sam Cloud**: shades the area between a fast and a slow moving average (default EMA20 vs SMA50) green when fast > slow, red otherwise — a visual for the `EMA20 > SMA50` term of the True Momentum Score's trend block.
- **Multi MA**: draws a short horizontal segment at the right edge of the chart at the current value of a moving average computed on a *different* (typically higher) timeframe, with a bubble like "D21" — a "where is the daily 21 EMA right now" level line for intraday charts.

## 2. Inputs
Sam Cloud: `FastType` EXPONENTIAL, `FastLength` 20, `SlowType` SIMPLE, `SlowLength` 50.
Multi MA: `displayUpdate` {atBarClose (default), realTime}; `showHistorical` No; `showLabels` YES; `period` DAY; `length` 21; `averageType` EXPONENTIAL; `plotBarsBack` 3; `labelOffset` 3; global color WHITE.

## 3. Computation
Sam Cloud: `Fast = MA_FastType(close, FastLength)`, `Slow = MA_SlowType(close, SlowLength)`; cloud between them, color by sign of Fast − Slow. No hysteresis.

Multi MA: `MA = MA_type(C_H, length)` on the HTF close; in `atBarClose` mode the HTF close is lagged one HTF bar (`C_H[1]`) so the value only changes when an HTF bar completes; in `realTime` mode the developing HTF bar is used. The plotted line = the MA value on the last bar, drawn only on the last `plotBarsBack` bars (via a whole-chart maximum of a series that is non-NaN only on the last bar). `Historical_MA` optionally plots the full stepwise series. Bubble text = timeframe token ("D", "W", "4H", "60m", "15m", …) + length.

## 4. Signals / plots / labels / alerts / scan conditions
None beyond the cloud, the level line, and the bubble. No alerts, no scan plots.

## 5. Repaint & look-ahead audit
- Sam Cloud: chart-aggregation only; current bar repaints intrabar; no look-ahead.
- Multi MA: uses `close[-1]` (one bar ahead) to detect the last bar and `HighestAll` to broadcast the last value — display-only look-ahead that is meaningless for backtests (the line is a right-edge level, not a historical series). `Historical_MA` in `atBarClose` mode is honest (lagged one HTF bar); in `realTime` mode it shows the HTF bar's final value on historical chart bars (structural look-ahead).

## 6. Portability notes
- Python/TrendSpider: trivial (two MAs; HTF MA via resample + shift or multi-timeframe reference). Nothing platform-specific except the right-edge drawing trick.

## 7. Relationship to other Simpler studies
- Sam Cloud visualizes `bull3`/`bear3` (EMA20 vs SMA50) of `true-momentum-score.md`.
- Multi MA is the generic "HTF MA level" pattern; `big3-targets-and-ma-lines.md` uses the same right-edge technique for EMA21/SMA50/SMA200.
- The `atBarClose` lag is the same one-HTF-bar shift recommended for honest MTF backtests throughout these specs.

## 8. Testable hypotheses
1. Cloud color (EMA20 > SMA50) as a regime filter: long-only True Momentum arrows taken only when the cloud is green have a higher hit rate than unfiltered arrows.
2. HTF 21-EMA proximity: intraday bars whose low touches within 0.25 ATR of the daily 21 EMA (atBarClose value) while the daily cloud is green show positive 10-bar forward return more often than random bars.
3. atBarClose vs realTime: the realTime daily EMA level moves by more than 0.25 ATR(14, daily) intraday on > 20% of days — i.e., the realTime setting materially changes the level a trader would act on.

## 9. Open questions / undisclosed
- None material; the studies are what they appear to be.

## Variants seen 2026-09-03 (operator exports in `SimplerX/`)
- `SamCloudSTUDY.ts` (loose, no header): the same two-MA cloud with **FastLength = 21** instead of the shipped 20 — the operator's own edit (an 8/21-style fast line); the shipped `ST_SamCloudSTUDY.ts` (© 2026, 5/5/26) in `True Momentum Pro System/` is unchanged. Record which is on the chart when citing a Sam Cloud read.
- `ST_Multi_MASTUDY-2.ts` = Eric Purdy's original (Last Revision 10/07/20); `True Momentum Pro System/ST_Multi_MASTUDY.ts` = Sam Shames' 5/1/26 re-issue — the bodies are byte-identical apart from the header, so the spec above covers both.
- `IVPercentileSTUDY.ts` and `ST_KeyTimeMarkersSTUDY.ts` re-exported loose are identical to the copies already spec'd (`iv-percentile.md`, `key-time-markers-ivpercent.md`).
