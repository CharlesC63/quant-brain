# Cumulative $TICK — ST_CumulativeTick + ST_ComparativeTICK — clean-room specs
Sources: `ST_CumulativeTickSTUDY.ts` (© 2015 Simpler Trading, Last Update 07 APR 2015) and `ST_ComparativeTICKSTUDY.ts` (© 2015 Simpler Trading, Last Update 05 May 2015), from `SimplerX/Day Trading Futures Strategy plus Live Trading/$TICKS Indicators/` (Joe Rokop's futures class) — source NOT reproduced; these are functional specifications · Spec date 2026-09-03

---
# A. ST_CumulativeTick

## A1. Purpose
A lower-pane running sum of the NYSE $TICK (or another exchange tick) through the regular session, reset daily — the "cumulative tick" breadth line Rokop reads for trend days vs chop — plus optional dashed reference lines showing the *average* cumulative tick at 10:30, 12:00, 13:30 and 15:00 on past positive days and past negative days.

## A2. Inputs
| name | default | meaning |
|---|---|---|
| `showTimePivots` | no | draw the eight average-at-pivot lines and their bubbles |
| `closeTime` | 1555 | last bar included in the sum (ET) |
| `TICK_SYMBOL` | $TICK | one of 17 tick symbols: `$TICK`, `$TICK/Q`, `$TICKA/AC/AR/ARC/C/C/Q`, `$TIKI/IC`, `$TIKND/NDC`, `$TIKRL`, `$TIKSP/SPC`, `$TIKUS/USC` |
| fixed | open 09:30; pivots 10:30, 12:00, 13:30, 15:00 | ET session clock |

Designed for a **20-day 5-minute** chart of /ES, /NQ, /TF (RTY), /YM; on other symbols the average lines can be lost (the study's own hint).

## A3. Computation
* `tickData = hlc3(TICK_SYMBOL)` per chart bar (not the close — the bar's (H+L+C)/3 of the tick index).
* `CT` resets to 0 on the first bar of each day; between 09:30 and `closeTime` inclusive, `CT = CT₋₁ + tickData`; outside the window `CT = 0`. Plot = `CT` (points; magenta rising, orange when `CT < CT₋₁`), zero line.
* Pivot snapshots: `ticksAtPivotₖ` = `CT` on the first bar at or after each pivot time (held for the day); `ticksAtClose` likewise. A day is *positive* if `CT > 0` on the first bar at/after `closeTime`, *negative* if `< 0` (a zero close counts as neither).
* Running totals over all loaded days: Σ(pivot snapshot on positive days), Σ(… negative days), and the day counts; the eight average lines = total ÷ count, each drawn as `HighestAll(value on the chart's last bar)`, dashed dark gray, labelled "+10:30 … −15:00" at the session open of the last day.

## A4. Signals / plots
Cumulative line with colour by slope; zero line; the eight average-at-time lines (optional); a vertical line at 09:30 and at the day boundary. No alerts, no scan.

## A5. Repaint & look-ahead audit
* The average lines are `HighestAll` of a value computed on the **last** bar → they show the averages over the *entire loaded history* (20 days) on every past day, including days after the one being looked at — a mild look-ahead when eyeballing "where the cumulative tick usually sits at 12:00 on an up day". Live, they are the trailing-20-day averages and are fine.
* `once_per_bar`: values update at bar close only.
* `hlc3` of the tick index depends on the bar's intrabar tick extremes; a 5-minute bar's tick H/L are noisy — the sum inherits that.
* Day classification uses the sum at 15:55, not the close — a late reversal after 15:55 does not change the day's label.

## A6. Portability notes
* Requires an exchange tick series (NYSE $TICK is not in Massive or ORATS; it is a Cboe/NYSE-derived index available in ToS and via some market-data vendors — TrendSpider carries `$TICK` for charts, not backtests). Nothing in the 703 lake reproduces it; a **proxy** from Massive 1-minute bars is the up-minus-down count across the top-N liquid names per minute (an "internal breadth tick"), which is a different object and must be labelled as such.
* Python: trivial once a tick series exists — session-reset cumulative sum + time-of-day snapshots.

## A7. Relationship
`docs/ZERO_DTE_PLAYBOOK.md` §3 rows 10 and "Invalidates" (5-SMA $TICK crossing zero for 3 bars; MAG7 vs $TIKND divergence) and the `MAG7_Pressure.ts` aggregate-tick study in `sources/tos-suite/`; Rokop's Market Delta and the Opening TICK Gap Fade PDF now in SimplerX. The comparative version (B) is the four-exchange normalised form.

## A8. Testable hypotheses
* H-CT1: sign of `CT` at 10:30 predicts the sign of the RTH close-to-close move with > 55 % accuracy on trend days (defined ex post by range expansion) — the base rate for "a trend day declares itself by 10:30".
* H-CT2: the average-at-pivot lines carry no information beyond the day's own `CT` slope (their conditional accuracy ≈ unconditional) — the test that decides whether the optional lines matter.

## A9. Open questions
* 2015 study: `$TICK` symbol semantics and the 17-symbol list may have changed at Schwab; verify each symbol still resolves.
* Whether Rokop reads the *value* or the *slope* — the class videos (18 mp4 in the folder, not ingested) decide; the study colours by slope.

---
# B. ST_ComparativeTICK

## B1. Purpose
Four session-reset cumulative tick lines on one pane, each **normalised by the exchange's issue count** so NYSE, NASDAQ, S&P 500 and Russell 2000 ticks are comparable: `$TICK/($ADVN+$DECN+$UNCN)`, `$TIKRL/($ADVRL+$DECLRL+$UNCHRL)`, `$TIKSP/($ADVSP+$DECLSP+$UNCHSP)`, `$TICK/Q/($ADVN/Q+$DECN/Q+$UNCN/Q)`; plus "all four rising" / "all four falling" markers at zero. Designed for a 10-day 1-minute chart.

## B2. Inputs
`closeTime` (1555), `labelOffset` (5), `showFloatingLabels` (yes); open fixed at 09:30.

## B3. Computation
Per bar and exchange: `TickData = hlc3(tick symbol) ÷ (advancers + decliners + unchanged)` — the tick as a fraction of listed issues (±1 = every issue on an uptick/downtick). Cumulative sum per exchange with the same daily reset and session window as A; a line is blanked (NaN) while its sum is exactly 0. Down-slope bars are overlaid as white points. `allUp` (green triangles at 0) when all four sums rose this bar; `allDown` (red squares) when all four fell. Colours: NYSE magenta, R2000 dark green, S&P dark red, NASDAQ blue; floating labels at the right edge or static labels.

## B4–B5
No alerts/scan. Repaint: none beyond `once_per_bar`; the normaliser uses the *current* bar's issue counts (they change slowly intraday, fine). Missing any advance/decline symbol makes that exchange's line NaN.

## B6. Portability
Needs eight breadth symbols per exchange in addition to the four tick indices — ToS-only in practice. Proxy in the lake: per-minute fraction of universe names printing above their prior minute close (Massive 1-minute bars), by index membership — a stated proxy, not the study.

## B7–B9
Relationship: the "$TIKND divergence = narrow mega-cap push" rule in the 0DTE playbook is the NASDAQ line diverging from the other three here. H-CmT1: `allUp`/`allDown` persistence (P(next bar same) ) vs the single-exchange line — is the four-way agreement more than a lagged version of NYSE alone? Open: the 2015 symbol names for the S&P and Russell advance/decline series may no longer resolve at Schwab.
