# Key Time Markers · shared IV-Percent label — clean-room specs
Sources: `ST_KeyTimeMarkersSTUDY.ts` (By Eric Purdy, 02/28/23; copies in `/tmp/sx/ts/` and `/tmp/sx/courses/MTTU/`) and `shared_IVPercentSTUDY.ts` (no header; Mastering the Trade University shared study) — source NOT reproduced; these are functional specifications · Spec date 2026-08-26

---
# A. ST_KeyTimeMarkers

## A1. Purpose
Draws seven vertical dotted lines at user-set clock times each session so intraday traders can see the "key times" taught in the course (opening-range end, reversal windows, closing hour).

## A2. Inputs
| slot | time (ET, HHMM) | label text |
|---|---|---|
| 1 | 0945 | "8:45" |
| 2 | 1020 | "9:20" |
| 3 | 1040 | "9:40" |
| 4 | 1130 | "10:30" |
| 5 | 1520 | "2:20" |
| 6 | 1540 | "2:40" |
| 7 | 1600 | "Close" |
Each slot has a time input and a free-text label input; line color is a single global (white). **The default labels are the Eastern times minus one hour, i.e. Central Time** (Simpler Trading is Austin-based); the inputs themselves are interpreted by thinkorswim in exchange (ET) time.

## A3. Computation
For each slot: draw a vertical line on the first bar whose bar-time is at or past the slot time (seconds-till-time ≤ 0 now and > 0 on the prior bar). One line per session per slot; nothing on bars where the transition does not occur.

## A4. Signals / plots
Vertical lines only (Curve.POINTS style). No plots, alerts or scan outputs.

## A5. Repaint audit
Time-only; deterministic. The 16:00 slot needs a bar whose time is ≥ 16:00, so on an RTH-only chart whose last bar is 15:55 (5-min) the "Close" line never prints; it prints on charts with extended hours. On 10-min or coarser bars a slot that does not coincide with a bar boundary shifts to the next bar start (e.g., 10:20 on a 15-min chart prints at 10:30).

## A6. Portability
Trivial: session-time boundary detection. Convert ET to the platform's session timezone.

## A7. Relationship
Course scaffolding for MTTU; pairs with `ST_IntradayVolAvg` (pace at a key time) and the VSCORE window (05:00–09:00) from `vscore-volume-suite.md`. No code sharing.

## A8. Testable hypotheses
1. Event: 5-min bar range at the 10:30 ET marker vs. the mean 5-min range of the 09:30–11:00 window; hypothesis: no significant difference (the marker is not a volatility event). Falsified if the 10:30 bar's range is > 1.2× the window mean with p < 0.05.
2. Event: sign of the 09:30–10:20 move vs. sign of the 10:20–11:30 move on ES; the "9:20 reversal" claim predicts negative sign agreement (< 45%); falsified if agreement ≥ 50%.
3. The 14:20–14:40 window: absolute return over 14:20–15:00 vs any other 40-minute window; falsified if not in the top quartile.

## A9. Open questions
* The course's rationale for each time (not in code).
* Whether labels should be corrected to ET for users outside Central Time.

---
# B. shared_IVPercent

## B1. Purpose
A single colored label "IV%: x" giving the current implied volatility's position within its trailing range — **this is IV *rank* (min–max position), not IV percentile** despite the name — with a red→green color gradient (red at 0, green at 100).

## B2. Inputs
| name | default | meaning |
|---|---|---|
| `length` | 252 | bars for the IV high/low (1 year on a daily chart) |
| `brightness` | 100 | scales label intensity between 0.2 and 1.0 |

## B3. Computation
* iv = platform implied volatility series; ivClean = iv with NaN forward-filled (so missing days do not break the extremes).
* ivHi = highest ivClean over 252 bars; ivLo = lowest; ivRange = ivHi − ivLo.
* ivp = round(100·(iv − ivLo)/ivRange, 1) — uses the raw (unfilled) iv in the numerator, so on a day with missing IV the label is NaN.
* Color: level = 2.55·ivp; intensity = 0.2 + 0.008·brightness clipped to [0.2, 1.0]; label RGB = (intensity·(255 − level), intensity·level, 0).

## B4. Plots / labels
Label only. No alerts or scan outputs.

## B5. Repaint audit
* `imp_volatility()` is a daily fundamental; on intraday charts each bar carries the day's value, so `length` = 252 spans 252 *chart bars*, not a year — use on daily charts only or scale `length`.
* Platform IV history can be revised/back-filled by the data vendor; the rank is only as stable as that series. No look-ahead in the formula.
* Division by zero if IV is flat over the window (ivRange = 0) → NaN.

## B6. Portability
IV rank = (IV − min₂₅₂)/(max₂₅₂ − min₂₅₂). ORATS/TrendSpider expose IV rank and IV percentile separately; map this label to **rank**. Any 30-day ATM/constant-maturity IV series works; thinkorswim's `imp_volatility` is its own blended figure, so absolute values will differ slightly from other vendors.

## B7. Relationship
Shared across MTTU course materials as a positioning aid for options premium selling/buying; complements no other study in this batch. The mislabeling (rank vs percentile) matters when comparing with vendor "IV percentile" figures, which count days rather than measuring range position.

## B8. Testable hypotheses
1. Rank vs percentile divergence: over 2015–2025 on SPY, |IVrank − IVpercentile| exceeds 20 points on > 25% of days (falsified if < 10%); confirms that the label cannot be substituted for percentile.
2. Premium-selling edge: days with IV rank ≥ 50 have realized 30-day volatility below IV in > 70% of cases (variance risk premium); falsified if < 60%.
3. Mean reversion: IV rank ≥ 80 is followed by a lower rank 20 trading days later in > 65% of cases; falsified if < 55%.

## B9. Open questions
* Which IV series thinkorswim's `imp_volatility` represents (vendor blend), and its behavior on futures/indices.
* Whether the course intends "IV%" to mean rank; the code is unambiguous but the label is not.
