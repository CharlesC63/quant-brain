# Big 3 Slingshot Signals (upper study) — clean-room spec
Source: `ST_Big3_Slingshot_SignalsSTUDY.ts` (Simpler Trading, © 2024; dated 10/22/24; no author line — source NOT reproduced; this is a functional specification) · Spec date 2026-08-26

## 1. Purpose
Price-pane arrows for the Big 3 "Slingshot": a Big 3 squeeze occurring while trend and structure are perfectly aligned but the MACD histogram is on the wrong side of zero and just turning back — the momentum pullback inside an established trend that "slingshots" when the squeeze releases.

## 2. Inputs
| name | default | meaning |
|---|---|---|
| `showarrows` | YES | arrows on/off |
Hard-wired: Bollinger 20/2σ and Keltner 20/1.75 (platform defaults, SMA basis, SMA TR); MACD 24/52/9 EMA; ATR trailing stop 9/2.4/EMA/modified; EMA 5/8/21/34; SMA 50/200.

## 3. Computation
- `sqz` = BB_up − KC_up < 0 (as `big3-squeeze.md`).
- `Diff` = MACD(24, 52, 9) histogram.
- `S1` (full bull alignment, 15 tests): SMA50, EMA21, SMA200 each rising vs previous bar; EMA5 > EMA8 > EMA21 > EMA34; close > EMA21, > SMA50, > SMA200; EMA8 > EMA21, > SMA50, > SMA200; EMA21 > SMA50, > SMA200; SMA50 > SMA200; close > ATR trailing stop.
- `S2` mirrored (falling slopes, "<" everywhere, close < stop).
- `SLINGBULL` = sqz and S1 and Diff < 0 and Diff > Diff[1].
- `SLINGBEAR` = sqz and S2 and Diff > 0 and Diff < Diff[1].
Equivalent to "lower-study B3Score = ±14 with the missing point being momentum, and momentum inflecting".

## 4. Signals / plots / labels / alerts / scan conditions
`SlingshotBull`: boolean up-arrow at the bar low; `SlingshotBear`: boolean down-arrow, also at the bar low. Levels, not edges. No labels, alerts or other outputs. Default arrow colors (not set in the file).

## 5. Repaint & look-ahead audit
Single aggregation; `[1]` offsets only; no look-ahead. Intrabar repaint: `Diff > Diff[1]` and the squeeze test flip with the forming bar's close; the ATR stop is recursive. Stable at close. Consecutive qualifying bars each get an arrow.

## 6. Portability notes
Same primitives as `big3-squeeze.md`; the arrow condition is a single boolean.

## 7. Relationship to other Simpler studies
- Exact upper-pane copy of the slingshot logic in `big3-squeeze.md` (which draws it at 0 in the lower pane in cyan/dark orange).
- Complements `big3-aplus-signals.md`: A+ = score 15 in squeeze; Slingshot = score 14 in squeeze with momentum the missing point and turning.

## 8. Testable hypotheses
1. **Slingshot precedes histogram zero-cross.** Event: first SLINGBULL bar. Hypothesis: Diff crosses above 0 within 5 bars in ≥ 55% of cases; when it does, the 10-bar return is ≥ 1 ATR on average.
2. **Slingshot vs A+.** Compare 10-bar forward returns of first Slingshot bars vs first A+ bars on the same symbols; hypothesis: Slingshot entries have better reward-to-MAE because they buy the pullback rather than the extension.
3. **Squeeze requirement matters.** Compare S1-and-momentum-turning bars with and without `sqz`; if hit rates are equal, the squeeze filter is decorative for this signal.

## 9. Open questions / undisclosed
- No follow-through or exit rule; no requirement that the histogram subsequently cross zero.
- Bear arrow placed at the low (cosmetic).
