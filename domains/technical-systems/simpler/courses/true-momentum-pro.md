# True Momentum Pro System (Sam Shames, "TrueMomentum Evolution", May 16 2026) — distilled notes

Sources (archive `True Momentum Pro System/`):
- `[CLASS p.N]` = "2026 Sam True Momentum System Pro Class.pdf", 152 pp, Sam Shames (VP of Options, Simpler Trading; trading since 2007), class date May 16 2026. Pages 51, 87–92, 94–98, 103, 123 are image-only code/table screenshots — transcribed from rendered images.
- `[FAQ p.N]` = "Q2 2026 SS True Momentum System Pro FAQ.pdf", 3 pp (marketing FAQ).
- `[INFO p.N]` = "TMS Pro Classroom Details Info Sheet.pdf", 5 pp (schedule + rules of the room).
- `[SCAN p.N]` = "Bull and Bear scan share for TOS.pdf", 2 pp (two tos.mx links only).
- `[XLSM]` = "Weekly Score Sheet.xlsm" — one sheet (`Sheet1`, A1:M227), **no VBA module in the archive** despite the .xlsm extension; formulas + 7 conditional-format bands dumped below.
- `[TS:IVPct]` = `IVPercentileSTUDY.ts`; `[TS:MultiMA]` = `ST_Multi_MASTUDY.ts`; `[TS:SamCloud]` = `ST_SamCloudSTUDY.ts` (small helper studies; the three core studies — ST_TrueMomentum, TrueMomentumScore, TrueMomentumScan — are specified in `domains/simpler-systems/indicators/TrueMomentum.md` and siblings, not repeated here).
- No chat logs in this archive.

Schedule `[INFO p.1–2]`: indicator install session May 15 2026 12–1pm CT; strategy class May 16 12–4pm CT; live trading May 20, May 27, Jun 3, Jun 10 (12–3pm CT). Platforms: ThinkorSwim and TradingView `[FAQ p.2]`.

---

## 1. Thesis

- "Instead of trying to find signal in noise, avoid the noise completely. This is the reason I developed the TrueMomentum System. We now have a systemized way of not having to think about anything other than following the signal!" `[CLASS p.11]`. "Humans will want to see patterns in noise that are not there. Our indicators help us see through this" `[CLASS p.10]`.
- Markets move up, down, sideways — "Most of the time they are moving sideways" — so two momentum indicators are needed: one for trend (TrueMomentum) and one for range/thrust (HiLo Elite) `[CLASS p.18]`. Motivating example: "GOOGL had full bull structure… look what happened next. This is why momentum is so important" `[CLASS p.19]`.
- The three price drivers are "structure, thrust, and trend momentum," converted "into a single, objective buy or sell signal" `[FAQ p.1–2]`. Class language is **L.M.T. = Level, Momentum, Trigger** `[CLASS p.15, p.105]`.
- Chart metaphor: Fuselage = horizontal S/R (static, "strongest of all"); Wings = moving averages (dynamic structure); Engine = momentum indicators `[CLASS p.23]`. "Price Structure is Most Important" `[CLASS p.24]`; "Plane on the runway > HiLo > Sky > TM" (HiLo thrust "usually precedes trend momentum") `[CLASS p.73]`.
- Expectation-setting: "No indicator works 100% of the time. Release yourself from the outcome and trust the probabilities" `[CLASS p.14]`; "It's okay if the signal says neutral, trust the signal" `[CLASS p.65]`; "MANY stocks will be neutral, that is okay" `[CLASS p.58]`.

## 2. Setup definition

### 2a. Indicator stack `[CLASS p.12]`
Moving averages 10 & 20 EMA + 50 & 200 SMA; TrueMomentum Score (Buy/Sell bubbles); HiLo Elite; TrueMomentum; Swing Levels (Pro); Squeeze (Free or Pro — "PREMIUM SQUEEZE IS NOT REQUIRED… no functional difference… for this class" `[CLASS p.22]`). Optional advanced overlays: Fibonacci, Voodoo lines, Quant Pivots, SpotGamma levels `[CLASS p.27]`.

Helper studies in the folder:
- `ST_SamCloud`: cloud between EMA(20) and SMA(50); green (0,191,0) when 20EMA > 50SMA, red otherwise `[TS:SamCloud]`.
- `ST_Multi_MA`: plots a single higher-timeframe MA (default DAY, length 21, EXPONENTIAL, computed at bar close via `close(period)[1]`) as a short right-edge segment with a label such as "D21"; `showHistorical` off by default `[TS:MultiMA]`.
- `IVPercentile`: IV percentile = % of the last 252 days where `imp_volatility()` < current IV; label red if > 69, green (0,191,0) if < 29, gray between; hidden on intraday `[TS:IVPct]`. (The class chart headers show "IV: 67%" / "IV: 46%" labels from this study `[CLASS p.94–97]`.)

### 2b. Moving averages `[CLASS p.26]`
"10 & 20ema – Most important for short term trend, the 20ema is viewed as the 'price mean'. 50 & 200sma – Most important for holding and building structure." Trend requires MAs "Angled up/down, not sideways" and "Stacked fastest to slowest or vice versa" `[CLASS p.35]`.

### 2c. Swing Levels Pro `[CLASS p.24–25]`
"Automatically draws in horizontal support/resistance levels based on previous highs and lows… the strongest form of S/R." Setting = lookback; "I use a 100 setting most of the time." Sam's per-timeframe settings `[CLASS p.25]`:

| Timeframe | Swing Levels setting |
|---|---|
| Weekly | 50 |
| Daily | 100 |
| Hourly | 100 |
| 15-min | 150 |
| Below 15-min | 200 |

Chart headers show `ST_SwingLevels (100, 100)` on daily MSFT/SPY charts `[CLASS p.94–95]`. Combining Swing Levels with 20EMA/50/200SMA "gives us 'price structure' which is the most important thing on the chart" `[CLASS p.27]`.

### 2d. Squeeze `[CLASS p.21]`
Red dots = squeeze on; green dot after red = fire; histogram gives direction. "Squeezes typically go 8-10 bars on that timeframe (Rule of thumb, not an expectation)": weekly 8–10 weeks, daily 8–10 days, hourly 8–10 hours.

### 2e. Trend vs. range `[CLASS p.30–32]`
Trend = sustained HH/HL (or LH/LL), an *imbalance*; MAs "become more reliable and stronger forms of dynamic support." Range = sideways within prior highs/lows with sideways MAs "especially 50/200sma", a *balance*; "Most times markets trade in a range"; in ranges "Use highs and lows, static support or Swing Levels."

### 2f. TrueMomentum (the "x-ray of momentum") `[CLASS p.34–66]`
- Two lines: fast (green) and slow (red), white lines at 70 / 50 / 30. "Works best in trending markets showing moving average alignment." "The most important indicator of the system" `[CLASS p.34]`. It reads its data from the **next-higher timeframe** ("Daily TM references WEEKLY data"; "Candle close is key") `[CLASS p.98]`. HTF map `[CLASS p.98]`:

| Chart TF | References (HTF) | Bar window | Chart TF | References | Bar window |
|---|---|---|---|---|---|
| Quarter | Quarter | 1 | 1-Hour | Daily | 7 |
| Month | Quarter | 3 | 30-Min | 4-Hour | 8 |
| Week | Month | 4 | 15-Min | 1-Hour | 4 |
| 3-Day | Week | 2 | 10-Min | 1-Hour | 6 |
| 2-Day | Week | 3 | 5-Min | 30-Min | 6 |
| Daily | Weekly | 5 | 3-Min | 15-Min | 5 |
| 4-Hour | 3-Day | 5 | 2-Min | 10-Min | 5 |
| 2-Hour | 3-Day | 10 | 1-Min | 10-Min | 10 |

("Bar window" = chart bars per HTF bar; matches the `m` used in the indicator spec's effective-length analysis.)

- **Slow-line shape is read first** `[CLASS p.37]`: up-sloping = strong bull; down-sloping = strong bear; flat = neutral → "move up or down one timeframe, or move on to the HiLo."
- **Qualifying uptrend** `[CLASS p.39]`: slow line sloping up and climbing; fast above slow, also climbing; fast finds support at rising slow line; fast > 50; ideally both > 50. "Pullbacks to rising moving averages or Swing Levels are seen as buys." Downtrend mirror `[CLASS p.40]`; "Kickbacks to falling moving averages or Swing Levels are seen as sells."
- **Messy/neutral** `[CLASS p.42–43]`: green crossing back and forth through red → default to slow-line shape and both-lines-vs-50; flat slow line → check one TF up and one TF down; neutral = flat slow line, sloppy fast/slow, or one line above 50 and one below → "look for thrust momentum via the HiLo."
- **Bull & bear zones** `[CLASS p.58]`: both lines > 50 = side bullish; both < 50 = side bearish; "Neutral bull can move higher but in a sloppy weak way"; "Higher timeframes take priority."
- **Labels** `[CLASS p.45–54]`:
  - Trend label: Green = fast ABOVE slow; Red = fast BELOW slow; Neutral = lines "too close together" → use HiLo `[p.45]`.
  - `Momo *` = fast line > 70 or < 30 ("somewhat rare"; reversals can happen here but "in general this is a strong position for trend") `[p.46]`.
  - `Extreme` / `**` = fast AND slow both > 70 or < 30 ("rare… very strong position for trend. Overbought/oversold is good! Can persist much longer than you think, but move up stops") `[p.47]`. "Redlining" = slow line hits/crosses 70 or 30 — "not by itself a buy or sell signal… a spinning top that wobbles will fall. Move up stops!" `[p.48]`.
  - `Caution` (red) = slow > fast with slow > 70 and fast < 70 — "potentially very bearish setup until resolved"; `Caution` (green) = slow < fast with slow < 30 and fast > 30 `[p.49]`.
  - `ATR` label: green = price above trailing ATR stop, red = below; "you want to go in the direction of this." Settings `[p.50–51]`: trail type **modified**, ATR period **10**, ATR factor **3.1**, first trade long, average type **EXPONENTIAL**.
  - `Bull trap` / `Bear trap`: price breaks above a swing high (below a swing low) then reverses back; label persists until price breaks the triggering level OR a **5-bar (daily+) / 8-bar (intraday)** timeout; "INERT… only signal a pattern to note" `[p.52]`. Framed as Wyckoff springs & upthrusts `[p.53, p.119]`.
  - `Pos Div` = price lower low, TM higher low; `Neg Div` = price higher high, TM lower high; label stays **20 bars**; inert `[p.54]`. Divergences "can take a long time to play out and require a technical break to trigger!" `[p.62–63]`.
- **White lines as momentum S/R** `[CLASS p.56–57]`: 70/50/30 and the slow line itself act as S/R for the fast line; "Strong momentum will go through these levels."
- **Trend shifts** happen "most reliably when the shape of the slow line changes," plus fast-line crossovers and sloppy structure `[CLASS p.60]`.
- **Checklist** `[CLASS p.65]`: shape of red line? both lines above/below 50? messy or clean? near 70/50/30? distance between lines? divergences?
- **"Final exam" pattern** `[CLASS p.66]`: clear downtrend (red above green, both falling) → positive divergence at lows (price lower low; green makes a "W" with higher low) → green crosses up through red before price pops, and before the MAs cross.

### 2g. HiLo Elite `[CLASS p.68–82]`
- "A RANGE indicator – (custom Slow Stochastic with variable dynamic triggers) – our primary indicator when TrueMomentum is neutral… a way to measure 'thrust' more than a buy or sell arrow" `[p.68]`. Use when: sideways MAs; TM neutral; TM slow line flat; TM messy `[p.69]`.
- Green line behaviour `[p.70]`: range → ping-pongs between the upper and lower white lines; weak trend → stays on one side of 50; strong trend → pinned to top/bottom without crossing the white lines. White lines at **20 / 50 / 80** act as S/R: "Strong thrusts will find support at the top (80)… Good thrusts… at the middle (50)" `[p.71]`.
- Labels:
  - `Thrust` green/red = direction of the last arrow `[p.74]`.
  - `Confirmed` / `Not Confirmed` = hidden secondary oscillator aligned with last thrust; "confirmed signals carry more weight in the scoring system. Unconfirmed pullbacks in trends are likely setups to buy" `[p.75]`. The hidden line can be shown via Studies > HLE gear > `SlowD_X` > Show Plot ("I do not recommend it") `[p.80]`.
  - `Thrust *` = slingshot: a signal fires, then within 1–2 bars the opposite fires; "Similar effect to Squeeze firing. More value in trend than range. Will not fire between 40-60 zones" `[p.76]`.
  - `Strong` = a signal that triggers two or more arrow triggers at once; "Usually happens on initial breakouts. Combined with volume can confirm base breakouts" `[p.77]`.
  - `Strong *` = strong + slingshot simultaneously — "Best signal on HiLo Elite" `[p.78]`.
  - `Extreme` = secondary oscillator above 80 / below 20; rare; "warrants moving up stops" `[p.79]`.
- "Box of bees" = arrows up and down in a row = total indecision → wait or avoid; "Often break against trend similar to high comp sqz" `[p.81]`. "Don't be an arrow monkey": arrows are not a blind buy/sell; when TM looks ideal, countertrend HiLo thrusts "only imply mean reversion to the moving averages" `[p.82]`.

### 2h. TrueMomentum Score (TMS) — the scoring system `[CLASS p.84–99]`
**Composition** `[CLASS p.91]`: "Total Max Score: +/- 100. Trend is 40% of the total. Momo is 60% of the total. Trend = EMA structure + ATR position (10>20>50>200 ideal = max points; ATR position is last trend input). Momo = TrueMomentum position (40%) + HiLo (20%) + MACD (5%)." (Note the stated momo parts sum to 65, not 60 — see §12.)

**EMA-structure points (code shown on slide)** `[CLASS p.87]`:
```
bull1 = EMA10 > EMA20  → 2 pts     bear1 = EMA20 > EMA10  → 2
bull2 = EMA10 > SMA50  → 3 pts     bear2 = SMA50 > EMA10  → 3
bull3 = EMA20 > SMA50  → 3 pts     bear3 = SMA50 > EMA20  → 3
bull4 = SMA50 > SMA200 → 2 pts (only if 200 bars exist)   bear4 mirror → 2
bullCount = sum (max 10)
Bull_MA (200 available):  count==10 → 35 | ≥7 → 30 | ≥5 → 20 | ≥3 → 10 | ≥1 → 5 | else 0
Bull_MA (no 200 yet):     count≥7 → 35 | ≥5 → 25 | ≥3 → 10 | ≥1 → 0 | else 0
```
"There is an intraday only penalty of -5 points if price is below an INTRADAY 200sma" `[CLASS p.87]`.

**ATR points** `[CLASS p.88]`: `ATRStop = ATRTrailingStop(period 10, factor 3.1, EXPONENTIAL)`; `ATR_Value = +5 if close > ATRStop else −5`. (So Trend max = 35 + 5 = 40.)

**MACD component** `[CLASS p.89]`: `fastLength 55, slowLength 75, macdLength 55, EXPONENTIAL`; `MACDLine = EMA55 − EMA75; Signal = EMA55(MACDLine); Histogram = MACD − Signal`. Point values not shown on the slide (stated as 5% of total `[p.91]`).

**TrueMomentum spread points** (`TrueMomentum` = fast, `EMA` = slow) `[CLASS p.90]`:
```
BullishOverride = (TM − EMA) ≥ 10 ; BearishOverride ≤ −10
ExtremeBull = TM ≥ 65 and EMA ≥ 65 ; ExtremeBear = TM ≤ 35 and EMA ≤ 35
DeltaBull   = TM ≥ 60 and EMA ≥ 60 ; DeltaBear   = TM ≤ 40 and EMA ≤ 40
TO_EMA_Delta = |TM − EMA|
TO_A = ±15 if delta ≥ 1.4 (sign of TM−EMA)
       else ±15 if Extreme{Bull,Bear} on the right side and delta ≥ 0.1
       else ±15 if Delta{Bull,Bear} on the right side and delta ≥ 0.8
       else 0
PosBias = +20 ExtremeBull & delta ≥ 0.1 & TM > EMA | −20 mirror
        | +20 DeltaBull & delta ≥ 2.5 & TM > EMA   | −20 mirror
        | +20 TM ≥ 55 & EMA ≥ 55 & delta ≥ 3 & TM > EMA
        | +20 TM ≥ 51 & EMA ≥ 51 & delta ≥ 3.5 & TM > EMA
        | −20 TM ≤ 50 & EMA ≤ 49.9 & delta ≥ 1.4 & TM < EMA
        | +10 TM ≥ 50 & EMA ≥ 50 & delta ≥ 3 & TM > EMA
        | −10 TM ≤ 50 & EMA ≤ 49.9 & delta ≥ 1 & TM < EMA
        | 0
OverrideBias = +10 / −10 / 0 by Bullish/BearishOverride
TO_B = OverrideBias if (Override ≠ 0 and (PosBias == 0 or sign differs)) else PosBias
TO_C = if delta ≥ 3.4: (+10 if TM ≥ 50.5 & EMA ≤ 50 ; −10 if TM ≤ 49.5 & EMA ≥ 50 ; else 0) else 0
```
Bear-side thresholds are looser than bull-side (−20 at delta ≥ 1.4 vs +20 at delta ≥ 3). Sam's caption on each code slide: "You don't need to know this."

**Total score bands ("You definitely want to know this")** `[CLASS p.92]`:

| totalScore | Label | Colour |
|---|---|---|
| ≥ 100 | "Max Bull: N%" | dark green (8,116,4) |
| 75 … 99 | "Bull: N%" | green (0,191,0) |
| 45 … 74 | "Neutral: N%" | blue (0,115,255) — the "neutral-bull" zone |
| −44 … 44 | "Neutral: N%" | gray |
| −45 … −74 | "Neutral: N%" | dark purple (60,60,110) — "neutral-bear" |
| −75 … −99 | "Bear: N%" | red |
| ≤ −100 | "Max Bear: N%" | dark red (170,0,0) |

(The label code also contains an `else if totalScore >= -34 then "Neutral"` branch that is text-only and colour-redundant.) Label styles: Buy/Sell (default), B/S, or Arrows; candle colours and bubbles can be turned off `[CLASS p.85]`.

**"A+ setup" / Full Alignment** `[CLASS p.121, p.124]`: MAs correctly positioned with defined angle; TM slow ("TrendOsc red") line angled up/down; clean TrendOsc; HiLo "in a smile or frown"; **Max Bull/Bear score on TMS** (≥ 100 / ≤ −100). Sam sizes up on these ("scaled bets… higher allocation to A+ setups" — "think Blackjack, counting cards") `[p.124]`.

## 3. Entry rules

**Trend Buy bubbles** `[CLASS p.94]`: "Total Score > 95 = 10ema; Total Score 94–75 = 20ema. Scores 95+ trigger at .33 ATR zone near 10EMA. Scores below 95 and 75 or above trigger at .45 ATR zone near 20EMA." I.e., with a Bull/Max-Bull score, a pullback into a band of ±0.33 ATR around the 10 EMA (score ≥ 95) or ±0.45 ATR around the 20 EMA (score 75–94) prints a green "Buy" bubble. Example: SPY 3Y-daily with "Max Bull: 100%" and repeated Buy bubbles at the 10 EMA `[p.94]`. **Trend Sell** mirror: score ≤ −95 → 10 EMA / 0.33 ATR; −94 to −75 → 20 EMA / 0.45 ATR `[CLASS p.96]` (slide text literally reads "> -95" and "-94 - -75"; ATR length not stated).

**Reversal bubbles (white)** `[CLASS p.95, p.97]` — coded on the score's bar-over-bar change:
```
FromMaxBullToWeak = totalScore[1] ≥ 95  and totalScore ≤ 65
FromBullToWeak    = totalScore[1] ≥ 75 and totalScore[1] < 95 and totalScore ≤ 55
FromMaxBearToWeak = totalScore[1] ≤ −95 and totalScore ≥ −65
FromBearToWeak    = totalScore[1] ≤ −75 and totalScore[1] > −95 and totalScore ≥ −55
NeutralUpToBull   = totalScore[1] ≤ 45  and totalScore ≥ 75
NeutralDnToBear   = totalScore[1] ≥ −35 and totalScore ≤ −80
```
Example: MSFT daily downtrend → "Buy" bubble at the Swing Level low (~$380) after a string of Sells `[p.95]`; MSFT uptrend → "Sell" bubble at ~$520 after Buys `[p.97]`. "White reversal bubbles work best with lower timeframe confirmation" `[CLASS p.99]`.

**Bubble usage** `[CLASS p.99]`: "Candle close is key. Review TM repainting scenarios. Happens in both directions." "Green/red bubbles don't require more confirmation (probabilities game) however if you do use lower timeframe confirmation that allows better precision and edge at the low cost of paying slightly more." "If you are trading under 15min charts you are playing the game on 'expert mode'."

**L.M.T. gate before any trade** `[CLASS p.105–108]`:
- Level ("Points of Interest"): Swing Levels highs/lows; 10/20 EMA S/R **only in trends**; 50/200 SMA S/R **in weak/neutral trend**; VWAP & anchored VWAP ("strong levels especially for day trading"); Fibonacci confluence, extensions/retracements, .618s; Voodoo Lines, Trailing ATR, Quant Pivots, SpotGamma Walls `[p.106]`.
- Momentum shift: HiLo thrust arrows in neutral markets; TM green-through-red crossover; fast or slow line hitting the top/bottom white line ("especially if it's the red line"); TM divergences ("only with trigger!"); EMA crossovers on a lower timeframe from the anchor `[p.107]`.
- Trigger: close above/below a Swing Level or any POI; HiLo thrust in the trend direction; **close above the high of the low bar / below the low of the high bar**; lower-TF MA crossover (10/20 or 20/50) `[p.108]`.

**Multi-timeframe** `[CLASS p.102–103]`: "Look one timeframe down": W→D for swing, 15m→5m for day trading; "Prioritize longer term over short term, but understand short term changes first." Sam's weekend screens: QTR / M / 3D / 2D | W / D | 4hr / 60m / 15m `[p.103]`. "Most powerful timeframes – 5m/15m/60m/4hr/D/W" `[p.136]`.

**Pre-trade checklist** `[CLASS p.125]`: "Index > Sector > Stock." Know whether VIX is nearer resistance or support; what bonds and the dollar are doing; fill in Weekly Scores for SPY, QQQ, the sector, VIX, then the stock — "Make sure everything is in harmony."

**Day trading** `[CLASS p.118]`: nothing changes except the anchor/steer timeframes; more focus on internals ($TIKUS, $ADUSD, VIX), 0DTE/weekly options, futures if directional; "Don't let a losing intended daytrade turn into an unintended swing trade"; "You have to EARN YOUR SPEED."

## 4. Exit rules

- Profit targets `[CLASS p.115]`: previous swing highs/lows; Fibonacci extensions/retracements; any other S/R (prior high/low, moving averages).
- Fibonacci `[CLASS p.110–113]`: retracements from major swing high→low; longer timeframe = stronger; confluence across swings matters; **.618 and .382 most weighted**; symmetry (3-point) projections with **1.00** most weighted ("I like to use .618 on symmetry, not the 'official' way"); Fib is "secondary structure behind highs/lows (Swing Levels Pro)."
- Stops `[CLASS p.116]`: "The best stop is to ask yourself, 'what got me into this trade?' If any of those conditions have changed the trade is no longer valid." Covers S/R break, momentum change, index change, ATR flips. "Can also use a percentage (%) of risk stop or a monetary stop." "You need many reasons to get into a trade, but only one reason to exit."
- Move-up-stops triggers scattered through the deck: Extreme label `[p.47]`, redlining `[p.48]`, negative divergence `[p.62]`, HiLo Extreme `[p.79]`. Positive divergence → "exit shorts soon and begin monitoring long triggers" `[p.63]`.
- ATR trailing stop (10, 3.1, EMA, modified) is embedded for the label but "We will not cover ATR strategies in this class" `[p.51]`.

## 5. Position sizing & risk `[CLASS p.124]`

- "Common sizing is 2-5% of Net Liquidating Value (NLV) per trade." "Take your NLV and divide it by 100. That is 1% account risk, or 1 unit." Decide units per trade; flat bets vs scaled bets; "I prefer scaled bets with higher allocations to better setups."
- Size "to be able to take stop based on setup changes" `[p.116]`. Start small: "Allow for the strategy and indicators to prove themselves to you first with smaller trades" `[p.148]`.
- Account size: "flexible enough for both smaller and larger accounts" `[FAQ p.2]` — no numbers.
- Calendar risk: witching weeks (3rd-Friday expirations in Mar/Jun/Sep/Dec) "can be choppy… okay to be defensive or flat" `[p.132]`; Fed announcements (forexfactory calendar) — "Don't fight the Fed" `[p.133]`; seasonality is secondary but "powerful" when aligned `[p.131]`.

## 6. Options structure preferences

**Strategy Selection Matrix** `[CLASS p.121–122]`:

| Regime | Definition | Strategies |
|---|---|---|
| Full alignment (trend) | MAs stacked & angled; TM red line angled; clean TM; HiLo smile/frown; Max Bull/Bear TMS | Buy calls/puts **delta 70**; debit spreads long **D50–70** / short **D30–20**; wide or OTM butterflies with centre strike at resistance. "Prioritize high deltas, less important to maintain positive theta" |
| Messy / neutral | Sideways MAs (esp. 50/200); TM green crossing back and forth; HiLo ping-pong; Neutral TMS | Sell credit spreads ("bread & butter… for most"); ITM regular butterflies; iron condors; unbalanced butterflies (advanced); ratio spreads (advanced). "Prioritize theta positive, delta minimal" |

**"My Favorite Strategies"** `[CLASS p.123]`: Slow directional charts with falling volatility → credit spreads ("favorite strategy, best house edge") and butterflies (centre at resistance, wings at support). Faster directional charts with rising volatility → debit spreads (long option at support, short at resistance) and calls/puts (**delta 70, either 45 DTE or 21 DTE** — underlined on the slide). "Selling premium (credit spreads/flys) is safer while buying premium… riskier but offers higher payout. SETUP + MARKET VOLATILITY DETERMINES BEST STRATEGY." Always know where VIX and IV are `[p.136]`; "Premium sellers usually win" `[p.136]`. IV percentile study thresholds: >69 high (red), <29 low (green), 252-day lookback `[TS:IVPct]`.

## 7. Scans / watchlists / checklists

- Scans `[CLASS p.127, p.129; SCAN p.1]`: Sam's primary tool is the Simpler Trading Scanner (simplertrading.com/join/scanner). For TOS users he shares a "Max Bull" scan (https://tos.mx/!16G1oKM0) and a Bear scan (https://tos.mx/!3eTvJxkj), "based on the Squeeze + early momentum signals"; the two scan study files must be installed first; custom variants are the user's responsibility (support@simplertrading.com). **Scan criteria themselves are not printed anywhere in the archive** — only the share links.
- Watchlist column behaviour is not documented here.
- **Weekly Score Sheet** `[XLSM Sheet1]` — the instructor's weekend scorecard, filled by hand with the TMS total score (as a %) for each symbol on five timeframes:
  - Columns: A DATE (mm-dd-yy) · B LONG TERM SCORE `=(C+D)/2` · C WEEKLY · D DAILY · F SHORT TERM SCORE `=(G+H+I)/3` · G 4HR · H 1HR · I 30M · K STRENGTH % `=(C*3 + D*3 + G + H + I)/9` (weekly and daily weighted 3× each vs 1× for each intraday TF) · L SQUEEZES (free text). All score cells formatted `0%`, seeded with 0.
  - Universe (121 rows): **INDEXES** (14): SPY, QQQ, DIA, IWM, RSP, QQQE, MAG7, MTUM, VTI (All U.S.), VT (All World), /NKD (Japan), DAX:DBI (Europe), FXI (China), EEM. **SECTORS** (30): XLB, XLC, XLE, OIH, XLF, KRE, XLI, XLK, XLP, XLU, XLV, XLY, XLRE, XBI, XME, XRT, GDX, SMH, IGV, $DJT, ITB, ARKK, ITA, JETS, UFO, BOTZ, URA, ICLN, TAN, KWEB. **MAJOR STOCKS** (46): AAPL, ALAB, AMAT, AMZN, AMD, APP, AVGO, BABA, BRK/B, CAT, CEG, COIN, CRDO, CRWD, CVNA, GE, GEV, GOOGL, GS, IONQ, IREN, HD, HOOD, INTC, JPM, LITE, LLY, META, MSFT, MSTR, MU, NBIS, NFLX, NVDA, OKLO, ORCL, PLTR, RKLB, SLB, TSLA, TSM, UNH, V, VRT, WMT, XOM. **BONDS + MISC** (16): /ZT, /ZN, /ZB, TLT, LQD, HYG, $DXY, AUD/JPY, /VX, VIX, VXX, VVIX, $SPXA50R, $PCALL, SKEW, T10Y2Y:FRED. **COMMODITIES** (15): $DJCI, /CL, USO, /RB, /NG, /HG, /GC, GLD, /SI, SLV, /BTC, /ETH, /ZC, /ZS, /ZW.
  - Conditional-format bands (applied to every score/strength cell): ≥ 95% dark green (006100); 75–94% green (00B050); > 40% and < 75% blue (2F75B5); −40%…40% non-zero gray (D9D9D9); −74%…< −40% purple (524B85); > −100% and < −74% red (FF0000); ≤ −95% dark red (9C0006). (Sheet uses 40 as the neutral edge where the indicator label uses 45.)
- Notes-to-self on Sam's monitor `[CLASS p.135]`: "Fully Focused or Fully Flat" · "Anything Can Happen. Always Be Closing" · "Follow Your Signal."
- Random-thoughts rules `[CLASS p.136–137]`: prioritise liquidity; know where VIX & IV sit; "Open candle, open indicator!"; turn off extended hours for equities, leave on for futures; "Don't be promiscuous with your strategies"; speak in scores/structure/levels, not ideas; "Always lean bullish into the rig"; "Be able to explain EVERY PIXEL on your screen"; focus on a handful of stocks and learn their personality.

## 8. Numbers & statistics quoted

| Claim | Source | Verifiable? |
|---|---|---|
| Squeezes "typically go 8-10 bars" per timeframe | `[CLASS p.21]` | rule of thumb; testable (see §11) |
| Max score ±100; Trend 40 / Momo 60; TM 40, HiLo 20, MACD 5 | `[CLASS p.91]` | internally inconsistent (sums to 65); code max for TM ≈ 35 |
| EMA points 2/3/3/2; MA tiers 35/30/20/10/5; intraday −5 below 200 SMA | `[CLASS p.87]` | code screenshot |
| ATR ±5 at ATRTrailingStop(10, 3.1, EMA) | `[CLASS p.88, p.51]` | code screenshot |
| MACD 55/75/55 EMA | `[CLASS p.89]` | code screenshot |
| Score bands 100/75/45/−45/−75/−100 | `[CLASS p.92]` | code screenshot |
| Buy zones: ≥95 → 10 EMA ±0.33 ATR; 75–94 → 20 EMA ±0.45 ATR | `[CLASS p.94, p.96]` | ATR length unstated |
| Reversal thresholds 95→65, 75→55, 45→75, −35→−80 | `[CLASS p.95, p.97]` | code screenshot |
| Trap timeout 5 bars daily+ / 8 intraday; divergence label 20 bars | `[CLASS p.52, p.54]` | slide text (indicator spec shows label 10 bars for divergence — see §12) |
| Slingshot "Will not fire between 40-60"; HiLo lines 20/50/80 | `[CLASS p.76, p.71]` | slide text |
| Sizing 2–5% NLV; 1 unit = NLV/100 | `[CLASS p.124]` | convention |
| Delta 70 singles; debit spreads D50–70 / D30–20; 45 or 21 DTE | `[CLASS p.121, p.123]` | convention |
| IV percentile thresholds 69 / 29 over 252 days | `[TS:IVPct]` | code |
| Fib: .618/.382 most weighted; symmetry 1.00 | `[CLASS p.110–113]` | convention |
| Swing Levels 50/100/100/150/200 by TF | `[CLASS p.25]` | preference |
| Weekly score weights 3:3:1:1:1 | `[XLSM K5]` | formula |
| No performance statistics, win rates, or backtests are quoted anywhere in the archive. | — | — |

## 9. Worked examples

- **GOOGL** — "full bull structure… look what happened next" (chart only; used to argue momentum > structure) `[CLASS p.19]`; also the Fibonacci-symmetry example `[p.111]`.
- **IWM** — Fibonacci retracement example, major swing high→low `[p.110]`; **MSFT** — second symmetry example `[p.112]`.
- **SPY 3Y daily (as of 5/8/26, C 737.62, ATR label R 3.51)** — "Max Bull: 100%", Trend/Momo green, IV 46%; Buy bubbles at every 10 EMA pullback along the SamCloud `[CLASS p.94]`.
- **MSFT 3Y daily (5/8/26, C 415.12, IV 67%)** — string of Sell bubbles down a red cloud; white "Buy" reversal bubble at the Swing Level near 380 as score flips from Bear to weak `[p.95]`; earlier uptrend leg to ~555 with Buys, then a Sell reversal bubble at ~520 `[p.97]`.
- **XLC 5Y 2-day chart (as of 4/17/26, 119.10)** — the "final exam": downtrend into the late-2022 low, positive divergence "W", green-through-red cross ahead of price and ahead of the 20 EMA / 50 SMA cloud flip `[p.66]`.
- **SPX daily** — "box of bees" (alternating HiLo arrows during chop) `[p.81]`.
- No entry/exit prices, P&L, or dated trades are given.

## 10. Where SpotGamma / ORATS / TrendSpider plug in (notes-writer's mapping)

- **SpotGamma → the "L" in L.M.T.** Sam explicitly lists "SpotGamma Walls" as levels `[CLASS p.106]` and "SpotGamma levels (optional)" as structure `[p.27]`. Mapping: Put Wall / Hedge Wall as the Swing-Level-equivalent for reversal-buy bubbles; Call Wall as the "centre strike at resistance" for the butterfly structures in §6; Volatility Trigger as the regime filter between the "full alignment" and "messy" rows of the strategy matrix.
- **ORATS → the volatility half of "SETUP + MARKET VOLATILITY."** Replace the TOS `IVPercentile` study (252-day percentile, 69/29 cut-offs) with `ivPct1y` / `ivPctile1y` (and `ivRank1y`) from the ORATS cores/summaries endpoints; use `ivPctileSpy` to judge stock-vs-market vol before choosing credit (falling vol) vs debit (rising vol) structures `[CLASS p.123]`. Delta-70 / 45-or-21-DTE selection maps directly onto ORATS strikes queries by delta and DTE.
- **TrendSpider → automation of the score and the scoresheet.** The score's EMA/SMA/ATR-stop/MACD pieces and the TM spread rules on `[CLASS p.87–92]` are fully specified and portable (see `skills/trendspider/references/thinkscript-porting.md`; `close(period=HTF)` becomes `request.history(ticker, HTF)` landed onto the chart series — mind the pre-fill/lookahead caveat in the indicator spec). The Weekly Score Sheet's 121-symbol × 5-TF grid is a natural TrendSpider multi-symbol scan/heat-map; STRENGTH % = (3W + 3D + 4H + 1H + 30m)/9.

## 11. Testable hypotheses

1. **Bubble edge by band.** On daily bars, forward 10-bar return after a green Buy bubble (score ≥ 75, price inside the 20 EMA ±0.45 ATR or 10 EMA ±0.33 ATR zone) exceeds the unconditional 10-bar return of the same symbol; and the ≥ 95 sub-sample beats the 75–94 sub-sample. Metric: mean excess return and hit rate, ≥ 300 events across the 46 "major stocks" list.
2. **Full-alignment sizing rule.** Trades taken only at "Max Bull: 100%" have a higher expectancy per unit risk than trades at 75–99, justifying the "scaled bets" rule `[p.124]`. Falsified if expectancy is not monotone in score band.
3. **Reversal bubbles need lower-TF confirmation** `[p.99]`. White `FromBearToWeak` buy bubbles followed within 3 bars by a lower-TF (60m) HiLo up-thrust outperform unconfirmed ones by ≥ 1 ATR over 10 bars.
4. **HiLo "Strong *" is the best HiLo signal** `[p.78]`. Conditional 5-bar return after `Strong *` > after `Strong` > after plain `Thrust`, in trending regimes (score ≥ 75) — ordering testable with bootstrap CIs.
5. **Extreme persistence.** After an `Extreme` label (both TM lines > 70), the trend continues (no close below the 20 EMA) for a median of more than 8 bars, i.e., "can persist much longer than you think" `[p.47]`; falsified if median ≤ 5 bars.
6. **Squeeze duration.** Daily TTM squeezes on the scoresheet universe have a median duration inside 8–10 bars `[p.21]`; falsified if the interquartile range excludes that band.
7. **Weekly-score weighting.** STRENGTH % computed with 3:3:1:1:1 weights predicts the next week's sign of return better than an equal-weight average (AUC comparison over ≥ 52 weeks × 121 symbols).
8. **Repaint cost.** Realised bubble timing on live data differs from historical reload ("Review TM repainting scenarios" `[p.99]`); measure the fraction of daily Buy bubbles that move or vanish after the weekly bar completes.

## 12. Contradictions with other Simpler material or textbooks

- **Momo percentages don't add up**: slide says Momo = 60% but lists TM 40% + HiLo 20% + MACD 5% = 65% `[CLASS p.91]`; the code shown for the TM component caps at 15 + 20 (+10 in a near-exclusive branch) `[p.90]`, so the working budget is closer to TM 35 + HiLo 20 + MACD 5 = 60 with Trend 35 + 5 = 40.
- **Thresholds differ between the Score's embedded copy and the standalone TrueMomentum study**: score code uses Extreme 65/35, Delta 60/40, override ±10 `[CLASS p.90]`; the chart study spec (`indicators/TrueMomentum.md`) uses 69/31 bands, 66/60 spreads and override ±8. (The shipped `ST_TrueMomentumScoreSTUDY.ts` of 7/15/26 differs again from the p.90 slide: ExtremeBull 66/66, ExtremeBear 40/40, DeltaBear 45/45, override ±10 — the slide is an older build.) Divergence label length: slide says 20 bars `[p.54]` vs 10 bars in the study spec. Trap timeout: slide 5/8 bars `[p.52]` — consistent with the spec's label bars 5/8.
- **Neutral edge**: indicator label uses 45 / −45 `[p.92]`; the Weekly Score Sheet colours use 40 / −40 `[XLSM CF]`; the reversal code uses 45 on the bull side but −35 on the bear side `[p.95]`.
- **Neutral text branch**: `>= -34 → "Neutral"` in the label code is unreachable-for-colour and asymmetric with the +45 band `[p.92]`.
- **Trend-sell slide signs** are typed as "> -95" / "-94 - -75" `[p.96]`; read as ≤ −95 and −94…−75.
- **ATR trailing-stop settings across Simpler**: Sam 10 × 3.1 EMA modified `[p.51]` vs Henry Gambell / MTTU 9 × 2.9 EMA modified (see `simpler-spotgamma-course-notes.md §D`) vs the Triple Squeeze bonus file (9 × 2.9). Same algorithm, different constants.
- **Overbought is good**: "Overbought/oversold is good!" `[p.47]` runs against textbook RSI/stochastic usage (fade > 70 / < 30); since TM is an EMA-RSI of the HTF close (per the indicator spec), Sam is explicitly advocating the trend-following reading of RSI extremes.
- **Squeeze duration**: "8-10 bars" `[p.21]` vs Carter's Squeeze Ultra stats (SPX daily mid-tier avg squeeze length 5, see `simpler-spotgamma-course-notes.md §A`).
- **Sizing**: 2–5% NLV per trade `[p.124]` vs MTTU's "Don't risk more than 2%" and Carter's default 5% risk (`John's General Trading Plan`).
- Marketing FAQ frames the system as removing interpretation `[FAQ p.1]`; the deck repeatedly says "you are still behind the controls… two pilots" `[p.99]` and "Don't be an arrow monkey" `[p.82]`.

## 13. Undisclosed / open questions

- HiLo Elite point values in the score (only "confirmed signals carry more weight" `[p.75]`) and the MACD point values `[p.89]` are not shown; HiLo's "variable dynamic triggers" and the hidden `SlowD_X` oscillator parameters are undisclosed `[p.68, p.80]`.
- ATR length/type used for the 0.33 / 0.45 "zones" around the 10/20 EMA `[p.94, p.96]`.
- Whether the "Momo *" label threshold is 70/30 (slide `[p.46]`) or 69/31 (study code per spec).
- Contents of the shared Max Bull / Bear scans — only tos.mx links `[SCAN p.1; CLASS p.127]`.
- The slide-91 percentage split vs. the code (see §12).
- Repaint mechanics of the HTF close pre-fill are acknowledged ("Review TM repainting scenarios" `[p.99]`) but not quantified.
- "Weekly Notes" format (reviewed live, `[p.128]`) is not in the archive; the .xlsm carries no macros.
- No statistics, backtests, or live-trading P&L are provided; live-trading sessions (May 20–Jun 10 2026) are not in the archive.
- "TrendOsc" on `[p.121–122]` appears to be the older name for TrueMomentum (slides `[p.62–63, p.76]` also say "Example is from old indicator").
