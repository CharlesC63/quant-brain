# Big 3 Squeeze MTF labels — clean-room spec
Source: `ST_Big3_Squeeze_MTFSTUDY.ts` (Simpler Trading, © 2023; dated 03/28/24; no author line — source NOT reproduced; this is a functional specification) · Spec date 2026-08-26

## 1. Purpose
Upper-pane strip of up to ten labels ("B3 SQZ:W", "3D", "2D", "D", "4H", "2H", "1H", "30m", "15m", "5m") showing, per timeframe, whether a Big 3 squeeze is on and whether a reduced Big 3 bull/bear alignment holds on that timeframe. Timeframes below the chart aggregation are suppressed.

## 2. Inputs
None (colors only: Neutral DARK_GRAY, Bull GREEN, Bear RED, Squeeze (0,102,255), SlingBull CYAN and SlingBear DARK_ORANGE — the last two are defined but never used).

## 3. Computation
Per timeframe T, using HTF OHLC at period T:
- `SQZ_T`: `BB_up − KC_up ≤ 0` (note "≤", vs "<" in the single-TF study) with `BB_up = SMA_20(C_T) + 2·StDev_20(C_T)`, `KC_up = SMA_20(C_T) + 1.75·SMA_20(TrueRange_T)`.
- `CA_T`: +1 if the **chart's** close > SMA_50(C_T), else −1 (mixed aggregation: current chart close vs the HTF 50-SMA).
- `SS_T`: +1 if EMA5 > EMA8 > EMA21 > EMA34 and EMA21 > SMA50 on the HTF; −1 if the full bear mirror; 0 otherwise.
- `MD_T`: +1 if HTF MACD(24, 52, 9, EMA) histogram > 0, else −1 (zero counts as bearish).
- `Bull_T` = CA = +1 and SS = +1 and MD = +1 and SQZ; `Bear_T` = all −1 and SQZ.
Timeframes: Week, 3 Day, 2 Day, Day, 4 h, 2 h, 1 h, 30 m, 15 m, 5 m. A timeframe is evaluated only if the chart aggregation ≤ T; otherwise all four values are forced to 0.

Quirk: the 30-minute "in squeeze" color additionally requires the 1-hour squeeze to be on (30 m label is blue only if both 30 m and 1 h squeezes are on; the 30 m Bull/Bear states do not carry that requirement). Likely a copy-paste artifact.

## 4. Signals / plots / labels / alerts / scan conditions
Ten labels; color: green if Bull_T, red if Bear_T, blue (0,102,255) if squeeze on, dark gray otherwise. No plots, alerts or scan outputs.

## 5. Repaint & look-ahead audit
- Same HTF label semantics as `multi-squeeze-ultra.md`: historical chart bars inside a completed HTF bar display the HTF bar's final state (look-ahead when replaying); the forming HTF bar's state repaints intrabar.
- `CA_T` mixes chart close with the HTF SMA, so it updates every chart bar (no HTF-final-value effect for that term alone).
- No latches, no `HighestAll`, no negative offsets.

## 6. Portability notes
- Python: resample per timeframe; four booleans; shift one HTF bar before mapping down. TrendSpider: multi-timeframe conditions native.
- thinkorswim-only: `close(period=…)`, `AddLabel`.

## 7. Relationship to other Simpler studies
- Reduced version of `big3-squeeze.md` (4 tests instead of the 15-point score; no slopes, no ATR stop, no SMA200). A green label here is a weaker claim than an A+ in the lower study.
- Same squeeze definition (20 / 2σ / 1.75, SMA basis) except "≤" vs "<".
- Structural twin of `multi-squeeze-ultra.md`.

## 8. Testable hypotheses
1. **HTF green stack raises A+ hit rate.** Event: chart-TF A+ bull release while the Daily and Weekly labels are green (completed-bar basis). Hypothesis: 10-bar forward return ≥ 1.5× that of A+ releases without HTF confirmation.
2. **Reduced vs full score.** Fraction of Daily-label-green days that are also lower-study A+ (score 15) days; expected well under 50% — quantify how much the MTF strip over-signals.
3. **The 30 m/1 h coupling.** Measure whether requiring the 1 h squeeze alongside the 30 m squeeze improves the 30 m release hit rate; if not, the quirk is harmless but uninformative.

## 9. Open questions / undisclosed
- Whether the chart-close-vs-HTF-SMA50 mixing is intentional (it makes `CA` respond intrabar while SS/MD are HTF-final).
- The unused Slingshot colors hint at a planned per-TF slingshot state never implemented.
