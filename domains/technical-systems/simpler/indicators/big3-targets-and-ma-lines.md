# Big 3 Targets + Big 3 MA Lines (display helpers) — clean-room spec
Sources: `ST_Big3_TargetsSTUDY.ts` (Simpler Trading, © 2024-26; "Revision: 3/20/26 - LSG") and `ST_Big3_MA_LinesSTUDY.ts` (© 2024-26; "Revision: 3/20/26 - Taylor Horton") — source NOT reproduced; this is a functional specification · Spec date 2026-08-26

**Combined spec:** both are right-edge level-line helpers with no signal logic.

## 1. Purpose
- **Targets**: draws two dashed horizontal lines in the chart's right margin at the current bar's 21 EMA ± 3.0 × ATR(14) — the Big 3 method's profit-target envelope (upper green, lower red).
- **MA Lines**: draws three solid horizontal segments over the last 8 bars at the current values of the 21 EMA (white), 50 SMA (blue) and 200 SMA (red), so the levels are readable at the right edge without the full moving-average plots.

## 2. Inputs
Targets: `plotBarsBack` 5 (how many bars before the last bar the lines start), `multiplier` 3.0 (ATR multiple). Hard-wired EMA 21, ATR 14 (platform ATR default = Wilder smoothing).
MA Lines: none (EMA 21, SMA 50, SMA 200, 8 dots hard-wired).

## 3. Computation
Targets: `UB = EMA_21(close) + m·ATR_14`, `LB = EMA_21(close) − m·ATR_14`, with `ATR_14` = Wilder-smoothed average true range (platform `ATR` default). The series is carried forward into the right-margin (no-data) area, and the plot is shifted so that the value from `plotBarsBack` bars ahead is shown — the net visual effect is a flat line at the last bar's UB/LB running from `lastBar − plotBarsBack + 1` into the expansion area.
Note the family uses two different ATRs: this file's Wilder ATR(14) for targets vs `SMA_14(TrueRange)` in the signal studies' "ATRs from EMA" zone test. At 3× the difference is a few percent of the band width.

MA Lines: the last bar's EMA21/SMA50/SMA200 values broadcast over the last 8 bars.

## 4. Signals / plots / labels / alerts / scan conditions
Targets: `Upper`/`Lower` dashed weight-2 lines. MA Lines: three weight-3 line segments. Nothing else.

## 5. Repaint & look-ahead audit
Both use negative offsets (`[-n]`) and/or whole-chart maxima to detect the last bar and broadcast its value — display-only look-ahead. The lines are not a historical series and must not be backtested as plotted; the honest equivalent is simply `EMA21 ± 3·ATR14` evaluated per bar (Targets) or the plain MAs (MA Lines). The last bar's values repaint intrabar.

## 6. Portability notes
Trivial. Python: `ema21 ± 3*atr14_wilder`. TrendSpider: Keltner-style channel with EMA 21 basis and 3× ATR(14), or two price alerts at the levels.

## 7. Relationship to other Simpler studies
- Targets = the exit envelope for `big3-squeeze.md` / `big3-aplus-signals.md` / `big3-slingshot-signals.md` (the A+ study also computes EMA21 ± 3·SMA-ATR bands but never plots them).
- Compare Squeeze Ultra's taught targets: 1.5 ATR and 2.5 ATR from the 21 EMA (course notes §A); Big 3 uses a single 3.0 ATR band.
- MA Lines are the same right-edge technique as `sam-cloud-multi-ma.md` (Multi MA), applied to the Big 3's three reference averages on the chart timeframe.

## 8. Testable hypotheses
1. **3-ATR target reach rate.** After an A+ bull release, fraction of trades that touch EMA21 + 3·ATR14 (computed at entry) within 20 bars before touching the ATR trailing stop; hypothesis: 25–40% (a 3-ATR target is a stretch target, consistent with the Ultra class's 2.5-ATR "purple band").
2. **Dynamic vs fixed target.** Compare exit at the entry-time band vs exit when price touches the *current* band (which drifts with EMA21 and ATR); hypothesis: the dynamic band is hit more often but captures less.
3. **Wilder vs SMA ATR.** Difference in band width between the two ATR definitions exceeds 5% on > 30% of bars for high-beta names — enough to matter for target placement.

## 9. Open questions / undisclosed
- Whether targets are meant to be scaled (e.g. 1/3 at 1.5, 1/3 at 3.0) — only the 3.0 band is coded.
- Why the family mixes Wilder and SMA ATRs.
