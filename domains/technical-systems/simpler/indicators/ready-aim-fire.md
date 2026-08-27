# Ready. Aim. Fire! Pro (chart study + scan) — clean-room spec
Source: `ST_Ready_Aim_Fire_ProSTUDY.ts` ("Last Update 7/13/2020") and `ST_RAF_Pro_ScanSTUDY.ts` ("Last Update 9/17/2020") (Simpler Trading / David H. Starr, © 2010–2020; "Ready.Aim.Fire!" is a registered trademark of Managematics LLC — source NOT reproduced; this is a functional specification) · Spec date 2026-08-26

## 1. Purpose
A lower-pane timing oscillator that stages entries in three steps on one timeframe: **Ready** = the first cross of a fast stochastic against a medium stochastic while the medium sits on the "wrong" side of 50 (i.e., a first counter-move attempt); **Aim** = a second (or later) such cross in the same regime; **Fire** = a slow, Fisher-transformed stochastic changing slope, ideally from beyond ±1.2. A "Pro" overlay colors the zero line by a displaced-TEMA trend filter and marks ADX up-turns as thrust squares. The scan version exposes the same states as booleans.

## 2. Inputs
| name | default | meaning | affects |
|---|---|---|---|
| `ProLength` | 28 | TEMA length for the trend filter; ADX length and TEMA displacement = floor(ProLength/2) = 14 | Pro trend/thrust |
| `OverboughtOversold` | 1.2 | ± threshold on the Fisher line used by alerts and the scan | Fire qualification |
| `GenerateAlerts` | No | enable audible alerts | alerts |
| `AlertRequiresAim` | Yes | alert only when the counter ≥ 2 in magnitude | alerts |
| scan only: `MustFire` | yes | require the Fisher slope turn; if no, only the level test applies | scan |
| scan only: `RAFLevel` | 2 | minimum |counter| (2 = Aim); 0 disables the counter test | scan |
| fixed | 5/3, 8/5, 17/5 | stochastic K-length / smoothing (EMA) for fast, medium, slow | all |
| fixed | 0.5·ATR(10) | dead band around the displaced TEMA | Pro trend |

## 3. Computation
All on the chart timeframe; no higher-timeframe references.

### 3.1 Three normalized stochastics
For (K, s) ∈ {(5,3), (8,5), (17,5)}: FastK = 100·(close − lowest low(K)) / (highest high(K) − lowest low(K)); FullK = EMA_s(FastK) (EMA smoothing, not SMA). Normalize: k = (clip(FullK, −100, 100) − 50) / 50.01 → k ∈ (−0.9998, +0.9998). Name them k1 (5/3), k2 (8/5), k3 (17/5). The 50.01 divisor keeps |k| < 1 so the logarithm below is finite.

### 3.2 Ready/Aim counter SC (path-dependent, initial value 0)
Regime is set by the sign of k2 on the current bar.
* If k2 > 0 (medium stochastic above midline): on a bar where k1 crosses *down* through k2 (k1 ≤ k2 now, k1 > k2 on the prior bar) **and** k2 was already > 0 on the prior bar, `CountChg` = −1, else 0. SC = min(0, SC_prev) + CountChg. Any positive count from the previous regime is discarded.
* Else (k2 ≤ 0): on a bar where k1 crosses *up* through k2 (k1 ≥ k2 now, k1 < k2 before) and k2 was ≤ 0 on the prior bar, `CountChg` = +1, else 0. SC = max(0, SC_prev) + CountChg.
* Result: SC counts consecutive counter-crosses inside the current k2 regime and resets to 0 when k2 changes sign. States: SC = +1 **Ready Buy**, SC ≥ +2 **Aim Buy**, SC = −1 **Ready Sell**, SC ≤ −2 **Aim Sell**, SC = 0 neutral.

### 3.3 Fire line (Ehlers Fisher transform of k3)
f = 0.5·ln((1 + k3)/(1 − k3)) + 0.5·f_prev (initial 0; if the log is NaN, hold f_prev). This is exactly Ehlers' Fisher-transform recursion applied to the 17/5 EMA-smoothed stochastic; range is about ±4.6 in practice (hard cap ±9.2 at k3 = ±0.9998).
* `MajorBuy` event: sign(f − f_prev) > sign(f_prev − f_prev2), i.e. the slope turns up (from down or flat). Plotted as an up-arrow at f_prev (the trough).
* `MajorSell` event: slope turns down. Down-arrow at f_prev (the peak).

### 3.4 Pro trend filter and thrust
* tavg = TEMA(close, 28); savg = tavg displaced *backward* 14 bars (value of tavg 14 bars ago); band = 0.5·ATR(10).
* `savgstate` = +1 if the bar's **low** > savg + band; −1 if the bar's **high** < savg − band; else 0.
* hh = ADX(14) (Wilder). Thrust square shown on a bar iff hh > hh_prev **and** hh_prev ≤ hh_prev2 — i.e., only the first bar of an ADX up-turn. Square color = trend state (green +1, red −1, yellow 0).
* The plotted zero line is drawn on all other bars, colored by `savgstate`. (A third plot intended to mark "thrust against trend" can never be non-NaN because it multiplies a 0/NaN series by the state; it is dead.)

## 4. Signals / plots / labels / alerts / scan conditions
* Vertical line on every k1/k2 cross event in the "correct" regime: (k2 > 0 and k1 crosses ≤ k2) or (k2 < 0 and k1 crosses ≥ k2). Label "AIM" if |SC| > 1 else "READY"; color: SC > 1 bright green, SC = 1 dark green (0,120,0), SC < −1 bright red, otherwise dark red (120,0,0). (Note the line condition does not require the prior-bar regime test used by the counter, so a line can appear with SC unchanged; it is then colored "Ready Sell" by the fall-through branch.)
* Pane cloud between ±OverboughtOversold: dark green when SC = 1, bright green when SC ≥ 2, dark red when SC = −1, bright red when SC ≤ −2 (the cloud's band order is swapped to flip color); none when SC = 0.
* Plots: Major (Fisher line, magenta, weight 2); MajorBuy/MajorSell arrows (weight 5); Overbought = +1.2 and Oversold = −1.2 (blue).
* Alerts (only if `GenerateAlerts`): Buy when (AlertRequiresAim = No or SC > 1) **and** a MajorBuy event occurred with f_prev ≤ −1.2; Sell when (… or SC < −1) and MajorSell with f_prev ≥ +1.2.
* **Scan plots** (`ST_RAF_Pro_Scan`): `RAFBuy` = (OverboughtOversold = 0 or f_prev < −OB) and (RAFLevel = 0 or SC ≥ RAFLevel), where with `MustFire` = yes the f_prev term only exists on a slope-turn-up bar (else NaN → false) and with `MustFire` = no it is tested every bar. `RAFSell` mirrored. `Pro_Trend` = savgstate ∈ {−1,0,+1}; `Pro_Thrust` = savgstate on an ADX up-turn bar, NaN otherwise. With defaults (RAFLevel 2, MustFire yes, OB 1.2) the scan fires only on a Fire bar from beyond ±1.2 with an Aim count.

## 5. Repaint & look-ahead audit
* No HTF references, no negative offsets, no `HighestAll`. The backward TEMA displacement uses a *positive* offset (past values) → no look-ahead.
* Stochastics, ATR, ADX and `savgstate` use the current bar's high/low/close, so all states are provisional until bar close; the SC counter can tick and un-tick intrabar.
* `SC` and `f` are recursive with initial value 0: SC re-synchronizes at the first k2 sign change, f has α = 0.5 so history dependence dies within ~10 bars. Values are therefore practically independent of how much history is loaded.
* MajorBuy/MajorSell are plotted at f_prev on the bar *after* the extreme (one-bar confirmation), not on the extreme bar.

## 6. Portability notes
* Python: `FullK = EMA(FastK, s)`; TEMA = 3·EMA1 − 3·EMA2 + EMA3; ADX per Wilder (thinkorswim `ADX` default averaging is Wilder's); ATR(10) Wilder. Everything else is elementary. Replicate `CompoundValue(1, …, 0)` as "initial value 0".
* TrendSpider: stochastic with EMA smoothing, TEMA, ADX and ATR are native; the SC counter needs a scripted state variable; the Fisher recursion needs a custom series.
* thinkorswim-only: `AddVerticalLine`, `AddCloud` (cosmetic), `GetValue(x, n)` = x[n].

## 7. Relationship to other Simpler studies
* Same author as Micro Voodoo Lines (`voodoo-lines.md`); no shared code.
* The Pro trend filter (displaced TEMA ± ½ATR, ADX turn) is Starr's own; it is not the Big-3/Squeeze machinery used by Simpler's other authors.
* The scan file is a numerically identical port that exposes `RAFBuy`, `RAFSell`, `Pro_Trend`, `Pro_Thrust` for Stock Hacker; `RAFLevel`/`MustFire` exist only there.

## 8. Testable hypotheses
1. **Aim > Ready.** Event A: bar where SC transitions to +2 while k2 ≤ 0. Event B: SC transitions to +1. Forward 10-bar return of A should exceed B with the same sign convention; falsified if not.
2. **Fire-from-extreme edge.** Event: MajorBuy with f_prev ≤ −1.2 and SC ≥ 2 (the default scan). Hypothesis: mean 10-bar excess return > 0 and win rate > 50% across a liquid-ETF universe over 2015–2025; falsified by a two-sided t-test at 5%.
3. **Pro filter adds value.** Compare event 2 conditioned on savgstate = +1 versus savgstate = −1; the filter is useful only if the +1 subset outperforms by a margin larger than its sample noise.
4. **Thrust square is not predictive.** Event: ADX up-turn square. Test whether 5-bar absolute return differs from the unconditional distribution; the square is only a first derivative sign change and is expected to be noise.

## 9. Open questions / undisclosed
* Why the stochastic normalization uses 50.01 rather than a symmetric ±0.999 clamp (Ehlers' convention); functionally it is a Fisher-transform guard.
* The trademarked naming implies a documented methodology (from "Managematics"); this spec covers only what the code does.
* Whether the intended chart timeframe is fixed (the defaults suggest daily; nothing in the code depends on timeframe).
