# GRaB Candles Premium (Horner 34-EMA wave) + FibQueen 8/34 EMA Trigger (Shay) — clean-room specs
Sources: `ST_GRaBCandlesPremiumSTUDY.ts` (© 2018 Simpler Trading, Revision 02/20/18; from `SimplerX/Day Trading Futures Strategy plus Live Trading/GRaB Indicator/`) and `FibQueen_EMA_TriggerSTUDY.ts` (no header; file dated 2017; from `SimplerX/Timing Mastery Live/Danielle's Fibonacci Folder/8_34 Moving Average Cross Indicator/`, shipped with a manual) — source NOT reproduced; these are functional specifications · Spec date 2026-09-03

---
# A. ST_GRaBCandlesPremium — Raghee Horner's "wave"

## A1. Purpose
Colours candles by their position relative to a three-line 34-period EMA "wave" (EMA of high, EMA of close, EMA of low): **green** above the wave (bullish trend), **red** below it (bearish), **blue/cyan** inside it (no trend). The wave is Horner's trend filter; the colours are GRaB = Green-Red-and-Blue.

## A2. Inputs
`length` (34).

## A3. Computation
`EMAofHigh = EMA_34(high)`, `EMAofClose = EMA_34(close)`, `EMAofLow = EMA_34(low)` (plotted green/blue/red, weight 2). Bar colour: close > EMAofHigh → GREEN if up-bar (open < close) else DARK_GREEN; close < EMAofLow → RED if up-bar else DARK_RED; otherwise CYAN (up-bar) / BLUE (down-bar). Transition flags: `newGreen` = first close above EMAofHigh; `newRed` = first close below EMAofLow; `newBlue` = close re-enters the wave from either side.

## A4. Signals / alerts
Silent alerts (no sound) on `newGreen`, `newRed`, `newBlue` each bar they occur.

## A5. Repaint & look-ahead audit
None: current-bar close only, provisional until the bar closes. Colour flips at the close; the alert fires on the same bar.

## A6. Portability
Three EMAs — anything. TrendSpider: script; the "candle colour" is a chart-paint, the *state* (above/inside/below) is the feature.

## A7. Relationship
Horner's wave is the trend filter behind the VScore/VWAPMax suite [indicators/vscore-volume-suite.md]; the state {above, inside, below} is a 3-state trend label comparable to the 8/13/21 EMA stack used in S1b/S4 (the stack is faster; the 34-wave is a cleaner "no-trend" band). Chan's "classify as mean-reverting or trending first" [chan-quantitative-trading.md Ch. 7a] — the inside-wave state is the explicit no-trend class.

## A8. Testable hypotheses
* H-GR1: 10-day forward return conditional on the wave state (above/inside/below) is monotone after detrending; inside-wave days have lower realized vol than the unconditional (the "chop" class Pardo warns about) — a candidate S4 feature.
* H-GR2: `newGreen` (first close above the 34-EMA of highs) has no edge over "close above 21 EMA" once drift is removed (S1b-style entry test).

## A9. Open questions
* "Premium" vs the free GRaB study: the difference is unknown (probably the dark-shade down-bars and alerts).

---
# B. FibQueen_EMA_Trigger — Danielle Shay's 8/34 EMA cross

## B1. Purpose
Prints an up-arrow one tick below the low of the bar on which the 8-EMA crosses above the 34-EMA, a down-arrow one tick above the high on the cross below, and alerts one bar later. Used in Timing Mastery as the *trigger* after a Fibonacci retracement setup (the manual in the same folder describes the entry rules; not ingested).

## B2. Inputs
`price` (close), `fast_length` (8), `slow_length` (34), `displace` (0).

## B3. Computation
`fastema = EMA_8(price[−displace])`, `slowema = EMA_34(price[−displace])`; `crossover` = fast > slow and fast₋₁ ≤ slow₋₁; `crossunder` symmetric. `LongTrigger` plotted at `low − tickSize()` on crossover bars; `ShortTrigger` at `high + tickSize()` on crossunder bars.

## B4. Signals / alerts
Boolean arrows (green up / red down, weight 3); alerts "Long Trigger"/"Short Trigger" fire on the bar **after** the cross (`crossover[1]`), Alert.Bar, ding.

## B5. Repaint & look-ahead audit
* `displace = 0` by default; a **negative** displace shifts the EMA *forward* (`price[−displace]` with displace < 0 reads future bars) — a look-ahead knob; keep it 0 in research.
* Otherwise none; the cross is provisional intrabar and final at the close; the alert is one bar late by design.

## B6. Portability
Trivial (two EMAs). TrendSpider: native MA-cross condition.

## B7. Relationship
The same object as the Sam Cloud 20/50 and Multi-MA stacks [indicators/sam-cloud-multi-ma.md] at faster lengths; the 8/34 pair is also the Big 3's EMA 8/34 line pair [indicators/big3-squeeze.md]. Chan: a two-parameter momentum rule with a shrinking optimal horizon [chan-quantitative-trading.md Ch. 7e] — the cross is the entry *and* the exit (signal reversal), which is the principled stop for a momentum rule.

## B8. Testable hypotheses
* H-FQ1: 8/34 EMA cross on daily SPY 2007–2026 vs buy-and-hold, detrended: the classic result is negative expectancy after costs on liquid indices; positive only in trending years — report by S2 regime (positive gamma should be where it works, per S2's continuation finding).

## B9. Open questions
* The Timing Mastery manual (PDF in the same folder) defines the Fibonacci context; the trigger alone is not the system. Course folder not yet ingested (253 files, 27 PDFs, 40 videos).
