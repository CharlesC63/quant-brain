# Big 3 Squeeze Labels (Trend / Structure / Momentum) — clean-room spec
Source: `ST_Big3SqueezeLabelsSTUDY.ts` (Simpler Trading, © 2024-26 — source NOT reproduced; this is a functional specification) · Header: "Revision: 3/12/26 - Taylor Horton" · Spec date 2026-08-26

## 1. Purpose
Three upper-pane labels — " TREND ", " STRUCTURE ", " MOMENTUM " — that decompose the Big 3 score into its three named pillars and color each green/red/blue. This is the literal "Big 3" readout: all three green = the trend, the moving-average structure and the MACD momentum agree to the upside.

## 2. Inputs
| name | default | meaning |
|---|---|---|
| `size`, `location` | SMALL, TOP_LEFT | label cosmetics |
Colors: Bull GREEN, Bull2 DARK_GREEN, Bear RED, Bear2 DARK_RED, neutral blue (0,102,255 in the labels; a (0,102,204) global is defined but unused).
Hard-wired constants as in `big3-aplus-signals.md` (simple SP/SN stacks; MACD 24/52/9; ATR stop 9/2.4/EMA; EMA 5/8/21/34; SMA 50/200; SMA_14(TR) ATR; EMA21 ± 3 ATR bands computed but unused). The full 15-point score, A+ flags and entry zones are also computed but not displayed.

## 3. Computation
**Trend pillar:** `TRENDSCORE` = (number of {SMA50, EMA21, SMA200} rising) − (number falling), range −3 … +3.
**Structure pillar:** 11 bull tests: SP; close > EMA21; close > SMA50; close > SMA200; EMA8 > EMA21; EMA8 > SMA50; EMA8 > SMA200; EMA21 > SMA50; EMA21 > SMA200; SMA50 > SMA200; close > ATR trailing stop. 11 bear mirrors. `SSCORE` = bull count − bear count, range −11 … +11.
**Momentum pillar:** `Diff` = MACD(24, 52, 9) histogram; `Bull1` = Diff > 0 and rising; `Bear1` = Diff < 0 and falling; `MD` = the same histogram via the platform study.

Trend (3) + Structure (11) + Momentum (1) = the 15 conditions of `big3-squeeze.md`; B3Score = TRENDSCORE + SSCORE + (Bull1 − Bear1).

## 4. Signals / plots / labels / alerts / scan conditions
- " TREND ": green if TRENDSCORE > 2 (all three rising), red if < −2 (all three falling), blue otherwise.
- " STRUCTURE ": green if SSCORE > 6 (bull − bear ≥ 7; since each pair is mutually exclusive this admits 7–0, 8–0/1, 9–0/1/2, 10–0/1, 11–0), red if < −6, blue otherwise.
- " MOMENTUM ": green if histogram > 0 and rising; dark green if > 0 and not rising; red if < 0 and falling; dark red if < 0 and not falling; blue if exactly 0.
No plots, alerts or scan outputs.

## 5. Repaint & look-ahead audit
Single aggregation, `[1]` offsets, no look-ahead. All three labels repaint intrabar with the forming bar; stable at close.

## 6. Portability notes
Trivial: three counts. TrendSpider: native conditions; a dashboard-style label is not needed — use the three counts as filters.

## 7. Relationship to other Simpler studies
- Decomposition of `big3-squeeze.md` / `big3-aplus-signals.md` (simple-SP variant). "All three green" is weaker than A+ (structure green allows up to two failing tests; trend green requires all three slopes; momentum green = condition 1) and does not require a squeeze.
- Complementary to `big3-squeeze-mtf.md`, which shows a similar 3-part alignment per timeframe with different tests.

## 8. Testable hypotheses
1. **Three-green regime return.** Bars where all three labels are green vs all three red vs mixed: mean forward 10-bar return should be ordered green > mixed > red; if mixed ≈ green, structure/trend alone carry the information.
2. **Momentum label leads.** Event: MOMENTUM turns from dark green to green (histogram resumes rising) while TREND and STRUCTURE are green. Hypothesis: this "resume" event has a better 5-bar return than the first green-green-green bar of a new trend.
3. **Structure threshold.** Compare SSCORE ≥ 7 (label green) vs SSCORE = 11 (perfect) forward returns; if equal, the perfect-structure requirement inside A+ is redundant.

## 9. Open questions / undisclosed
- Whether "STRUCTURE > 6" (≥ 7 net) was chosen deliberately or as "more than half of 11 + margin".
- Unused computed A+/zone logic suggests this file was cut down from the A+ study.
