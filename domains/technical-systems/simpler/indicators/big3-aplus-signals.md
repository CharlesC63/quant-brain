# Big 3 A+ Signals (upper study) — clean-room spec
Source: `ST_Big3_APlus_SignalsSTUDY.ts` (Simpler Trading, © 2024-26 — source NOT reproduced; this is a functional specification) · Header: "Revision: 3/12/26 - Taylor Horton" · Spec date 2026-08-26

## 1. Purpose
Price-pane companion to the lower Big 3 Squeeze study: prints the 15-vs-15 Big 3 score as a label, an "A+ SETUP" label, green/red A+ arrows under bars where the score is perfect inside a Big 3 squeeze, and a white "entry dot" when that bar is also within 1.25 ATRs of the 21 EMA.

## 2. Inputs
| name | default | meaning |
|---|---|---|
| `showarrows` | YES | arrows and dots |
| `size`, `location` | SMALL, TOP_LEFT | label cosmetics |
Colors: A+ GREEN, A− RED, Entry dot WHITE, score label green/red/(0,102,255).
Hard-wired: as in `big3-squeeze.md` (Bollinger 20/2σ, Keltner 20/1.75 platform defaults, MACD 24/52/9 EMA, ATR stop 9/2.4/EMA, EMA 5/8/21/34, SMA 50/200, proximity ATR = SMA_14(TrueRange)). Also defines EMA21 ± 3·ATR bands and a `B3BULL` flag (stack + MACD > 0 + close > SMA50) that are computed but unused.

## 3. Computation
Identical 15-condition bull and bear lists and `B3Score = BullScore − BearScore` as `big3-squeeze.md` §3, **except** the stack definitions are the simple ones:
- `SP` = EMA5 > EMA8 > EMA21 > EMA34 and EMA21 > SMA50
- `SN` = EMA5 < EMA8 < EMA21 < EMA34 and EMA21 < SMA50
(The lower study's SP adds EMA8 > SMA200, close > SMA200 and SMA50 rising; those are separately conditions 11, 8 and 2 here, so the practical difference is only when SP-simple is true while one of those fails — the upper score can be one point higher.)

- `APLUSBULL` = sqz and B3Score > 14; `APLUSBEAR` = sqz and B3Score < −14.
- `BullZone` = (close − EMA21)/SMA_14(TR) ≤ 1.25; `BearZone` = ≥ −1.25 (one-sided, as in the lower study).
- Momentum term uses `Diff` = local MACD histogram (a second reference to the platform MACD histogram with the same lengths, `MD`, is computed but only used in the unused `B3BULL`).

## 4. Signals / plots / labels / alerts / scan conditions
- `APlusBullSqueeze`: green boolean up-arrow at the bar low when APLUSBULL. `APlusBearSqueeze`: red down-arrow **also at the bar low** (not the high — cosmetic inconsistency) when APLUSBEAR.
- `BullDot`: white point at the low when APLUSBULL and BullZone; `BearDot`: white point at the low when APLUSBEAR and BearZone.
- Label " A+ SETUP": green / red / dark gray.
- Label " B3 SCORE: n": green if n ≥ 10, red if n ≤ −10, blue otherwise. (Note the ±10 label threshold differs from the ±14 A+ threshold — the label goes green well before an A+.)
- No alerts; arrows/dots are scan-usable.

## 5. Repaint & look-ahead audit
As `big3-squeeze.md`: single aggregation, `[1]` offsets, no look-ahead; intrabar repaint of score/arrows/dots until close; arrows are levels (repeat on consecutive qualifying bars).

## 6. Portability notes
Same as `big3-squeeze.md`. Arrow-at-low placement is cosmetic.

## 7. Relationship to other Simpler studies
- Upper-pane rendering of `big3-squeeze.md`'s A+ logic with the simple-SP variant (shared verbatim with `big3-squeeze-labels.md`).
- Entry dot = the lower study's BUYZONE (1.25 ATR) but without the 1.5-ATR second tier.
- Pairs with `big3-slingshot-signals.md` (which prints the score-14 pullback case) and `big3-targets-and-ma-lines.md`.

## 8. Testable hypotheses
1. **Dot vs arrow.** Event: first A+ arrow bar with vs without the white dot. Hypothesis: dot bars (≤ 1.25 ATR above the 21 EMA) have lower 5-bar MAE and equal-or-better 10-bar return.
2. **Score ≥ 10 as a regime.** Fraction of bars with B3Score ≥ 10 that reach 15 within 10 bars; and forward return of ≥ 10 bars vs ≥ 14 bars — quantifies how much the green score label over-promises.
3. **Consistency check.** Count bars where this study shows A+ and the lower study does not (only possible via the SP difference); expected small but nonzero on bars with SMA50 flat.

## 9. Open questions / undisclosed
- Whether the simple SP or the extended SP is the intended definition (two files each way, all dated 3/12/26 or later).
- Purpose of the unused EMA21 ± 3 ATR bands here (duplicated from the Targets study).
