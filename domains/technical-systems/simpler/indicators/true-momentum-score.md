# True Momentum Score — clean-room spec
Source: `ST_TrueMomentumScoreSTUDY.ts` (Simpler Trading, © 2026 — source NOT reproduced; this is a functional specification) · Header: "Created by Sam Shames · Last update 7/15/26" · Spec date 2026-08-26

## 1. Purpose
Upper-pane composite scoring study. It sums five components — moving-average trend structure (±35), ATR trailing-stop side (±5), a timeframe-dependent MACD histogram sign (±5), the True Momentum oscillator's position/spread (±45), and a stochastic "HiLo thrust" state (±20) — into a score nominally read as a percentage (−110 … +110, displayed as e.g. "Bull: 85%"), applies an intraday below-200-SMA penalty, colors candles by score band, prints Trend/Momo sub-labels, and prints Buy/Sell bubbles for (a) pullbacks to the 10/20 EMA while the score is strongly bullish/bearish and (b) score regime transitions. It is the "one number" version of Sam Shames' True Momentum system.

## 2. Inputs
| name | default | meaning | affects |
|---|---|---|---|
| `ShowCandleColors` | yes | color bars by total score | candles |
| `ShowBubbles` | yes | Buy/Sell bubbles | bubbles |
| `ATRLength` | 10 | ATR for the pullback proximity test | pullback bubbles |
| `ATRMult10` | 0.33 | proximity to EMA10 in ATRs | Max-bull/bear pullback |
| `ATRMult20` | 0.45 | proximity to EMA20 in ATRs | Bull/bear pullback |
| `BubbleTextStyle` | BuySell (Arrows, BS) | bubble text "Buy"/"Sell", "^"/"v", "B"/"S" | cosmetics |
| Global colors | MaxBull (8,116,4), Bull (0,191,0), Neutral GRAY, Bear RED, MaxBear (170,0,0) | | |

Everything else is hard-wired, and much of it depends on the chart aggregation (three classes: intraday < DAY, DAY, above DAY).

## 3. Computation
### 3.1 Trend component `MA` (range −35 … +35)
EMA10, EMA20 of close; SMA50, SMA200 of close, each replaced by the cumulative mean of all closes so far while the true SMA is not yet defined (warm-up substitute). `has200` = true SMA200 defined.

Weighted bull count (max 10): EMA10 > EMA20 → 2; EMA10 > SMA50 → 3; EMA20 > SMA50 → 3; SMA50 > SMA200 (only if has200) → 2. Bear count mirrored with strict "<" (so ties score neither side).

Mapping to points, with has200: count 10 → 35; ≥ 7 → 30; ≥ 5 → 20; ≥ 3 → 10; ≥ 1 → 5; 0 → 0. Without has200 (max 8): ≥ 7 → 35; ≥ 5 → 25; ≥ 3 → 10; else 0. Bear mapping identical with negative sign. `MA = Bull_MA + Bear_MA` (both terms are added; because bull/bear tests are mutually exclusive per pair the two rarely both exceed 0, but e.g. bull 5 / bear 5 → +20 − 20 = 0).

### 3.2 ATR component `ATRv` (±5)
Platform ATR trailing stop, period 10, factor 3.1, EMA average, default (modified) trail: +5 if close > stop, −5 if close < stop, 0 if the stop is undefined.

### 3.3 MACD component `MACDv` (±5)
EMA MACD with lengths by class: intraday fast 34 / slow 55 / signal 55; daily 55 / 75 / 55; above daily 21 / 55 / 34. Histogram = MACD line − signal. +5 if > 0, −5 if < 0, 0 if exactly 0.

### 3.4 True Momentum component `TO` (range −45 … +45)
`TM` and `Sig` exactly as in `true-momentum.md` §3.1 (same HTF/L1/L2 lookup keyed on the chart aggregation; A3 = 0 when A2 == 0). Let `gap = TM − Sig`, `d = |gap|`.

Named regions: `ExtremeBull` = TM ≥ 66 and Sig ≥ 66; `ExtremeBear` = TM ≤ 40 and Sig ≤ 40; `DeltaBull` = TM ≥ 60 and Sig ≥ 59.5; `DeltaBear` = TM ≤ 45 and Sig ≤ 45.

**TO_A (±15), first match wins:**
1. d ≥ 1.4 → +15 if TM > Sig else −15
2. ExtremeBull and TM > Sig and d ≥ 0.1 → +15
3. ExtremeBear and TM < Sig and d ≥ 0.1 → −15
4. DeltaBull and TM > Sig and d ≥ 1 → +15
5. DeltaBear and TM < Sig and d ≥ 1 → −15
6. else 0

**PosBias (±20 / ±10), first match wins:**
1. ExtremeBull and d ≥ 0.25 and TM > Sig → +20
2. ExtremeBear and d ≥ 0.25 and TM < Sig → −20
3. DeltaBull and d ≥ 2.5 and TM > Sig → +20
4. DeltaBear and d ≥ 1.1 and TM < Sig → −20
5. TM ≥ 55 and Sig ≥ 55 and d ≥ 3.9 and TM > Sig → +20
6. TM ≥ 50 and Sig ≥ 50 and d ≥ 5 and TM > Sig → +20
7. TM ≤ 50 and Sig ≤ 50 and d ≥ 2 and TM < Sig → −20
8. TM ≥ 50 and Sig ≥ 50 and d ≥ 3 and TM > Sig → +10
9. TM ≤ 50 and Sig ≤ 50 and d ≥ 1.5 and TM < Sig → −10
10. else 0

**OverrideBias (±10):** gap ≥ 10 → +10; gap ≤ −10 → −10; else 0.
**TO_B** = PosBias if PosBias ≠ 0, else OverrideBias.

**TO_C (±10):** only if d ≥ 3.5: TM ≥ 51 and Sig ≤ 50 → +10; TM ≤ 49.3 and Sig ≥ 50 → −10; else 0 (a wide-spread midline cross bonus).

`TO = TO_A + TO_B + TO_C`.

### 3.5 HiLo thrust component `HLP` (±20)
Two full stochastics (%D of a smoothed %K, EMA smoothing, slowing 3, %D length 3 for the primary):
- Primary `SlowD`: %K length P1 = 99 on daily, 50 intraday and above daily; %D 3; slowing 3; EMA.
- Secondary `SlowD_X`: %K / %D lengths 35/50 above daily, 100/100 daily, 55/55 intraday; slowing 3; EMA.

Fifteen "cross-up" levels U1..U15 and fifteen "cross-down" levels D1..D15 per class (the file names them OverSold/OverBought, but the up-levels are mostly *above* the down-levels — it is a ladder, not an OB/OS pair):

Above daily — down-levels D1..D15: 29, 33.8, 36.5, 40, 43.4, 48.9, 53.4, 57, 60.0, 63.1, 65, 68.6, 70, 72.5, 74.5; up-levels U1..U15: 76.25, 75, 72.55, 71, 69.3, 65, 63.2, 60.75, 58.1, 55, 50.1, 45.3, 41, 37.4, 35.2.

Daily — D: 32.5, 34, 37.25, 39.65, 42.4, 45.05, 47.5, 50.4, 57.4, 59.25, 62, 64.45, 67.9, 71.4, 73.6; U: 75.8, 74.02, 73, 70.02, 68.6, 66.5, 64.45, 63, 62.1, 59.26, 55.1, 51.65, 44.75, 41.6, 39.9.

Intraday — D: 24.9, 29.9, 33, 37.5, 42, 44.4, 47.4, 53.4, 59.99, 61.9, 64.4, 67.4, 69.5, 72, 74; U: 74.95, 73.5, 71, 70, 67.5, 66, 65, 62, 61, 60, 55.2, 50.6, 47.5, 45.5, 41.

Level events: `upD_i` = SlowD crosses above U_i; `downD_i` = SlowD crosses below D_i.

Rate-of-change ("thrust") events on `r = SlowD − SlowD[1]` (all classes):
- Sell in overbought: 87.4 ≤ SlowD ≤ 91.08 and r ≤ −1.95; 92.38 ≤ SlowD ≤ 94.329 and r ≤ −2.11; 78.6 ≤ SlowD ≤ 100 and r ≤ −2.65.
- Buy in overbought: 90.68–93.16 and r ≥ 2.02; 87–96 and r ≥ 2.5; 93.48–95.43 and r ≥ 1.405; 81–100 and r ≥ 3.14.
- Sell in oversold: 12.75–24.6 and r ≤ −3.3; 1–76 and r ≤ −4.1; 1–100 and r ≤ −6.
- Buy in oversold: 36–100 and r ≥ 4.45; 22.5–100 and r ≥ 5.05.
- Ratio ("double") events: SlowD ≥ 1.42 × SlowD[1] and SlowD ≥ 10 → buy; SlowD ≥ 1.57 × SlowD[1] and 7.5 ≤ SlowD < 10 → buy; SlowD ≤ 0.89 × SlowD[1] and SlowD ≥ 10 → sell.

`anyBuy` = any upD_i or any buy event; `anySell` = any downD_i or any sell event. `thrust` latch: +1 on anyBuy, −1 on anySell (buy wins if both), else carry (initial 0).
`BullCycle` = SlowD > SlowD_X; `BearCycle` = SlowD < SlowD_X.
`HLP_A` = +5 / −5 by thrust; `HLP_B` = +15 if thrust = +1 and BullCycle, −15 if thrust = −1 and BearCycle, else 0. `HLP = HLP_A + HLP_B` ∈ {−20, −5, 0, +5, +20}.

### 3.6 Totals
- `base = TO + HLP + MA + ATRv + MACDv` (theoretical range ±110).
- Penalty: −5 if intraday and SMA200 defined and close < SMA200 and −95 ≤ base ≤ 100.
- `total = base + penalty`.
- `Trend% = (MA + ATRv + penalty) × 100/40` (so ±100 = all trend components aligned).
- `Momo% = (TO + HLP + MACDv) × 100/60` (can exceed ±100 since the numerator's max is 70).

## 4. Signals / plots / labels / alerts / scan conditions
**Total label** (always): text/color bands on `total`: ≥ 100 "Max Bull" (dark green); ≥ 75 "Bull" (green); 45–74 "Neutral" but colored blue (0,115,255); −34…44 "Neutral" gray; ≤ −100 "Max Bear" (dark red); ≤ −75 "Bear" (red); −74…−45 "Neutral" colored slate (60,60,110). Text always includes the numeric score with a "%" suffix.

**Trend label**: color only — ≥ 100 dark green, ≥ 75 green, 50–74 blue, ≤ −100 dark red, ≤ −75 red, −74…−50 slate, else gray.
**Momo label**: ≥ 100 dark green, ≤ −100 dark red, ≤ −70 red, ≥ 70 green, 25–69 blue, −69…−25 slate, else gray.

**Candle colors** (if enabled): total ≥ 95 MaxBull; ≥ 75 Bull; ≤ −95 MaxBear; ≤ −75 Bear; everything else gray (the "NeutralUp/Dn" slots exist but are gray).

**Pullback bubbles** (first bar the condition becomes true):
- `MaxBullPullback` = total ≥ 95 and |low − EMA10| ≤ 0.33 × ATR(10) → "Buy" (green, below the low)
- `BullPullback` = 75 ≤ total < 95 and |low − EMA20| ≤ 0.45 × ATR(10) → "Buy" (green)
- `MaxBearRally` = total ≤ −95 and |high − EMA10| ≤ 0.33 ATR → "Sell" (red, above the high)
- `BearRally` = −95 < total ≤ −75 and |high − EMA20| ≤ 0.45 ATR → "Sell" (red)

**Regime-transition bubbles** (evaluated every bar, not edge-triggered):
- `FromMaxBullToWeak` = total[1] ≥ 95 and total ≤ 65 → "Sell" (white)
- `FromBullToWeak` = 75 ≤ total[1] < 95 and total ≤ 55 → "Sell" (white)
- `FromMaxBearToWeak` = total[1] ≤ −95 and total ≥ −65 → "Buy" (white)
- `FromBearToWeak` = −95 < total[1] ≤ −75 and total ≥ −55 → "Buy" (white)
- `NeutralUpToBull` = total[1] ≤ 45 and total ≥ 75 → "Buy" (green) unless any other bubble fires this bar
- `NeutralDnToBear` = total[1] ≥ −45 and total ≤ −75 → "Sell" (red) unless any other bubble fires

No alerts, no scan plots (the study can be used in a scan only via its candle-color logic reimplemented separately).

## 5. Repaint & look-ahead audit
- `TO` inherits the HTF-series behaviour of `true-momentum.md`: historical chart bars inside a completed HTF bar show the HTF bar's final oscillator; the forming HTF bar's oscillator (and hence up to 45 points of score) moves intrabar until the HTF closes. This is the dominant repaint source; on a daily chart the weekly-close dependence means Monday–Thursday scores are provisional.
- All other components use chart-aggregation data with `[1]` offsets — no future references, no `HighestAll`.
- `thrust` is a recursive latch; path-dependent on history length. The cumulative-mean SMA substitutes depend on the first loaded bar.
- Regime-transition bubbles compare `total[1]` with `total`; because `total` on the current bar repaints intrabar, transition bubbles can appear and disappear within a bar. Pullback bubbles use the current bar's low/high (intrabar) and are edge-triggered on the first bar — stable once the bar closes.
- Candle colors of the current bar repaint intrabar; historical candles are stable except for the HTF-final-value effect above.

## 6. Portability notes
- Python: straightforward vectorization for MA/MACD/ATR-stop/stochastics; `TO` needs the HTF resample + one-bar shift for honesty; `thrust` and level crossings need a loop or `np.sign` diff logic; "modified" ATR trailing stop needs the platform's TR clipping (see course notes §D). Full stochastic: %K_raw = 100·(C − LL_K)/(HH_K − LL_K), FullK = EMA_3(%K_raw), FullD = EMA_D(FullK).
- TrendSpider: all pieces are standard indicators (EMA/SMA, MACD with custom lengths, stochastic with custom lengths and EMA smoothing, ATR trailing stop); the 30 level crossings and ROC events are many conditions but expressible; weights are scripted arithmetic. HTF momentum via multi-timeframe reference.
- thinkorswim-only: `ATRTrailingStop`, `StochasticFull` reference, `CompoundValue`, `AssignPriceColor`, `AddChartBubble`, `GetAggregationPeriod()`.

## 7. Relationship to other Simpler studies
- Embeds the `true-momentum.md` oscillator (same lookup table) with different thresholds (override 10 vs 8; regions 66/60/55/50 with their own gap tests).
- The HiLo component is a descendant of Simpler's HiLo Elite / HiLo Pro stochastic-ladder logic (`ST_HiLoEliteSTUDY.ts`, not covered here); the level tables appear to be tuned constants from that lineage.
- MA/ATR/MACD trend block parallels the Big 3 score philosophy (`big3-squeeze.md`) but with weighted rather than unit counts and Shames' 10/20/50/200 set instead of Horton's 5/8/21/34/50/200.
- `sam-cloud-multi-ma.md` draws the EMA20/SMA50 cloud that corresponds to the `bull3`/`bear3` test here.

## 8. Testable hypotheses
1. **Score monotonicity.** Bucket bars by total (≤ −95, −94…−75, …, ≥ 95) and measure mean forward 10-bar return; hypothesis: monotone increasing across buckets, with the ≥ 95 bucket ≥ 2× the 75–94 bucket. Use HTF-honest TO.
2. **Pullback bubbles beat regime entries.** Compare forward 10-bar return after `MaxBullPullback` "Buy" bubbles vs after `NeutralUpToBull` bubbles; hypothesis: pullback entries have higher median return and lower MAE.
3. **Component ablation.** Recompute total without HLP (±20) and without TO (±45); if the forward-return ranking of buckets is unchanged, those components add weight but no information. Specifically test whether the 30-level stochastic ladder outperforms a plain "SlowD rising/falling" ±20.
4. **Intraday penalty is redundant.** The −5 below-SMA200 penalty rarely changes the band (bands are 20–30 points wide); measure the fraction of intraday bars where the penalty flips a band label; if < 2%, it is cosmetic.
5. **Transition sells are early.** After `FromMaxBullToWeak`, measure whether price is higher 10 bars later more often than not (the bubble may mark a pullback in a trend rather than a top).

## 9. Open questions / undisclosed
- Provenance of the 90 stochastic level constants and the 12 ROC thresholds (fitted, presumably on specific instruments; no documentation).
- Whether HTF semantics for TO are intended to be read intrabar.
- `Momo%` can exceed ±100 (numerator max 70, divisor 60) — apparently an oversight; the label bands still work.
- The "Neutral" label text for 45–74 while colored blue — is 45–74 meant to be tradeable ("NeutralUp")? Candle colors say no (gray), label color says maybe.
- No exit logic beyond transition bubbles; no stop is coded (ATR stop only contributes ±5).
