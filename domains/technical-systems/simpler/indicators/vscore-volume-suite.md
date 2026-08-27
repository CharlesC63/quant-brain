# VScore / VWAP / Volume-profile / Volume-label suite — clean-room specs
Sources (Simpler Trading; © as noted; source NOT reproduced; these are functional specifications) · Spec date 2026-08-26
| file | header |
|---|---|
| `ST_VScore_EndOfDaySTUDY.ts` | By Eric Purdy & Lorna St. George, Revision 06/30/26, © 2021–2026 Raghee Horner |
| `ST_VSCORE_SignalsSTUDY.ts` | By Lorna St. George, Revision 06/30/26 (latest 4/20/25), © Raghee Horner |
| `ST_VScoreBands_EndOfDaySTUDY.ts` | By Eric Purdy, 04/23/20, © 2020 Simpler Trading |
| `ST_VScoreBands_IntradaySTUDY.ts` | By Lorna St. George, Revision 06/30/26, © Raghee Horner ("Institutional Sweep" overlay) |
| `ST_VProfile_EndOfDay_041519_STUDY.ts`, `ST_VProfile_Intraday_041519_STUDY.ts` | By Eric Purdy, 04/15/19, © 2019 |
| `ST_VWAPMax_092922_STUDY.ts` | By Lorna St. George, 09/29/2022, © 2022 |
| `ST_IntradayVolAvgSTUDY.ts`, `ST_IntradayVolumePercentCustomColumnSTUDY.ts` | © 2015 Simpler Trading, Rev 08/16/15 and 08/14/15 |
| `RHVolumeLabels_101822_STUDY.ts` | no header (Raghee Horner volume labels, 10/18/22 per filename) |

> **Headline finding.** Every "VScore"/"VScoreBands" study weights its "VWAP" and standard deviation with a helper `V()` that is **not volume**. `V()` = the 34-bar range-weighted average of close: weights PV = max(high − low, |close − close_prev|), V = Σ₃₄(close·PV) / Σ₃₄(PV) (falls back to close if ΣPV = 0). Because V ≈ price level and varies slowly, the "VWAP" is essentially the *cumulative mean of price* since the anchor (slightly tilted toward higher-priced bars) and the "VScore" is a plain running z-score of close against that mean and its running SD. No volume enters anywhere in the VScore family, which is why they run identically on cash indices (SPX, NDX) that have no volume. Only `ST_VWAPMax`, the two VProfile studies and the three volume-label studies use actual volume.

---
# A. Shared building blocks

**A1. Synthetic weight V()** — defined above. Lookback 34 bars of the chart timeframe.

**A2. Anchored weighted mean and running SD** (used by all VScore studies, with weight w = V() and price P = close or hlc3 as noted):
* S_w = Σ w, S_pw = Σ P·w, from the anchor bar onward (reset at anchor).
* mean = S_pw / S_w.
* SD is a *running* deviation: S_sq = Σ (P_t − mean_t)²·w_t where mean_t is the mean **as of bar t** (not the final mean); SD = sqrt(S_sq / S_w). This is the standard thinkorswim anchored-VWAP-SD approximation and slightly understates the true weighted SD early in the window.
* z = (close − mean) / SD.

**A3. Intraday anchor detector** (VScoreBands_Intraday, VProfile_Intraday, VWAPMax): anchor bar = first bar at or after `anchorTimeEST` (seconds-from-time crosses from < 0 to ≥ 0) **or** a day change while already past the anchor time (covers days where no bar sits exactly on the anchor, e.g. holidays/partial sessions). VSCORE_Signals uses the simpler "seconds-till-time crosses ≤ 0" form.

---
# B. ST_VScore_EndOfDay (lower pane, daily+ only)

## B1. Purpose
Z-score of the daily close versus the anchored mean since a fixed start date (default 2020-03-23, the COVID low), with ±1/±2/±3 reference lines. Used as a "how stretched is price from the long-run anchored average" gauge.

## B2. Inputs
| name | default | meaning |
|---|---|---|
| `startDateYyyyMmDd` | 20200323 | anchor date; bars with date ≥ this are included |

## B3. Computation
P = hlc3, w = V(); cumulative sums over bars with date ≥ start (via total-sum of masked terms); running SD per A2; `VWAPZScore` = (close − mean)/SD, displayed from the bar *after* the first included bar.

## B4. Plots
VWAPZScore (magenta, weight 2); Mean = 0 (white), ±1 (gray), ±2 (dark red / dark green), ±3 (red / green), all drawn only on/after the start date. No alerts or scan plots.

## B5. Repaint audit
* Cumulative from a fixed date: if the chart does not load back to the start date, the anchor silently becomes the first loaded bar (the masked total-sums start wherever data starts) — **values depend on the loaded history**.
* Running-SD approximation (A2) makes early-window z-scores unstable; no negative offsets; hidden on intraday charts.

---
# C. ST_VSCORE_Signals (lower pane, intraday only)

## C1. Purpose
Daily-reset VScore anchored at 05:00 ET (Raghee Horner's "European open" anchor). Records the VScore's high and low over a pre-market window (default 05:00–09:00 ET), then after the window flags when the live VScore breaches or approaches those extremes.

## C2. Inputs
| name | default | meaning |
|---|---|---|
| `periodStartEST` | 0500 | anchor and window start |
| `periodEndEST` | 0900 | window end (statistics freeze) |
| `showLabels` / `plotArrows` / `plotHighLow` | yes | display toggles |
| `howclose` | 0.2 | "near" band as a *fraction of the extreme's own value* (see C3) |
| `displayAlert`, `alertSound` | yes, ding | alerts on breaches |
| `LabelLocation`, `LabelFontSize` | top-left, small | cosmetics |

## C3. Computation
* Anchor bar `v2` = first bar at/after start time; window flag `v11` = 1 from the anchor bar up to (not including) the first bar at/after end time.
* P = close, w = V(): S_pw, S_w reset at the anchor; variance accumulator seeded with 0.01 at the anchor (prevents 0/0), then adds (close − mean_t)²·w; SD = sqrt(acc / S_w); z = (close − mean)/SD (`VWAPZScore1`, cyan).
* HOP = running max of z during the window (initialized at the anchor bar); LOP = running min; both frozen after the window (rounded to 4 dp for display).
* After the window (v11 = 0) and if the extreme is non-zero: `highBreach` = z ≥ HOP; `nearHigh` = HOP·(1 − 0.2) ≤ z < HOP; `lowBreach` = z ≤ LOP; `nearLow` = LOP < z ≤ LOP·(1 − 0.2). Because the "near" band is proportional to the extreme's value, **nearHigh only exists when HOP > 0 and nearLow only when LOP < 0** (otherwise the inequalities are contradictory); at HOP = +2 the band is [1.6, 2), at HOP = +0.5 it is [0.4, 0.5).
* Arrows fire on the **first** bar of each condition (rising edge): highBreach → red down-arrow at z + 0.5; nearHigh → yellow down-arrow; lowBreach → green up-arrow at z − 0.5; nearLow → yellow up-arrow.

## C4. Plots / labels / alerts
z line; 0, ±1, ±2, ±3 reference lines; HOP/LOP white dashes; vertical magenta lines at window start ("Start") and end ("End"); labels "VScore High", "VScore Low", "Current VScore"; alerts "VSCORE Low breached" / "VSCORE High breached" on the rising-edge bars.

## C5. Repaint audit
* No look-ahead; all recursive from the day's anchor. z uses the live close → arrows can appear intrabar and vanish before the bar closes (rising-edge on live data). After bar close nothing revises.
* First day on the chart before any anchor: accumulators run from bar 1 (no reset) — garbage until the first 05:00 anchor.
* Session/timezone: times are exchange-ET; the chart must include the 05:00–09:00 extended-hours bars or the window never opens (HOP/LOP stay at the last valid values).

---
# D. ST_VScoreBands_EndOfDay (upper, daily+ only)

## D1. Purpose
Price-space version of B: anchored mean since a fixed date with ±1/2/3 SD bands.

## D2. Inputs
`startDateYyyyMmDd` = 20200323; `price` = close.

## D3. Computation
Anchor = the bar whose date **equals** the start date (exact match, not ≥). Sums reset there; P = `price` (close), w = V(); running SD per A2. Bands: mean ± 1·SD (gray), ± 2·SD (dark red/green), ± 3·SD (red/green). Plots shown only for date ≥ start.

## D4. Repaint audit
* If the exact start date is not a bar (weekend/holiday or not loaded), **no reset ever occurs** and the sums accumulate from the first loaded bar while still being displayed from the start date — a silent mis-anchor. Otherwise no look-ahead.

---
# E. ST_VScoreBands_Intraday + "Institutional Sweep" (upper, intraday only)

## E1. Purpose
Daily 05:00-ET-anchored mean with ±1/2/3 SD bands (weight V(), price = close), plus an independent liquidity-sweep signal: a bar that wicks below the prior N-bar low (or above the prior N-bar high) by a minimum ATR fraction and closes back inside.

## E2. Inputs
| name | default | meaning |
|---|---|---|
| `anchorTimeEST` | 0500 | daily reset for the bands |
| `price` | close | band price |
| `lookback` | 20 | prior-bar window for the swept level (excludes current bar) |
| `confirmation_bars` | 1 | 1 = close back inside on the sweep bar; 2 = also accept confirmation by the *next* bar (look-ahead) |
| `require_wick_sweep` | yes | require low < level and close > level (redundant with the 1-bar rule) |
| `min_penetration` | 0.0 | extra distance beyond the level the wick must reach |
| `use_atr_filter`, `atr_length`, `atr_mult_min` | yes, 14, 0.25 | wick depth beyond the level must be ≥ 0.25·ATR(14) |
| `show_levels`, `show_labels`, `enableAlerts` | yes, yes, no | display |

## E3. Computation
* Bands: anchor per A3 at 05:00 ET; mean/SD per A2 with w = V(), P = close; plots mean (white), ±1 (gray), ±2, ±3.
* PH = highest high of the previous 20 bars (excluding current); PL = lowest low of the previous 20 bars.
* Long sweep = low < PL − min_pen **and** close > PL (conf = 1) **and** (if wick required) low < PL and close > PL **and** (if ATR filter) PL − low ≥ 0.25·ATR(14).
* With conf = 2 the close test becomes: close > PL **or** (next bar's close > PL and next bar's low ≥ this low).
* Short sweep mirrored on PH.

## E4. Plots / alerts
Up-arrow (cyan) at low − 0.25·ATR and a gray stop dot at low − 0.10·ATR on long sweeps; down-arrow (magenta) and dot on shorts; PH/PL short-dash levels; vertical magenta line on the anchor bar; parameter label; alerts "Institutional Sweep LONG/SHORT".

## E5. Repaint audit
* conf = 1 (default): no look-ahead; the signal uses the current bar's low/close → provisional intrabar, fixed at close.
* **conf = 2 reads the next bar (`[−1]`)**: the arrow on bar t can appear only after bar t+1 closes, and a backtest reading the arrow at bar t is one bar early. Live, the arrow is drawn on t retroactively.
* Bands: same anchor caveats as C5. The sweep logic ignores the bands entirely — they are cosmetically co-located, not a filter.

---
# F. ST_VProfile_EndOfDay / ST_VProfile_Intraday

## F1. Purpose
Thin wrappers around thinkorswim's built-in volume profile: EOD = one profile accumulated from a fixed start date (default 2018-12-24) plotting POC, value-area high and low; Intraday = a new profile each day at 09:30 ET with one row per tick.

## F2. Inputs
EOD: `startDateYyyyMmDd` = 20181224. Intraday: `anchorTimeEST` = 0930, `price` (unused by the profile). Value-area percent is the platform default (70%).

## F3. Computation / plots
Profile starts on the first bar with date ≥ start (EOD) or on the anchor bar (Intraday; anchor per A3); "onExpansion" off. Plots: POC (white, weight 3), VAH (pink), VAL (lime), horizontal.

## F4. Repaint audit
* POC/VAH/VAL are **developing** values on each bar (the profile as of that bar) — no look-ahead — but a profile's final POC differs from the developing one. Real volume is used. On cash indices without volume the built-in profile is empty/NaN.
* EOD: same loaded-history caveat as B5 if the chart does not reach the start date.

## F5. Portability
Needs a volume-at-price histogram (TrendSpider: anchored volume profile native; Python: bin volume by price per bar using the bar's range, then POC = max bin, VA = 70% of volume around POC). Not reproducible from OHLCV exactly (thinkorswim distributes bar volume across price rows by its own rule).

---
# G. ST_VWAPMax (upper; intraday and daily branches)

## G1. Purpose
True volume-weighted VWAP (intraday: anchored daily at 07:00 ET; daily+: anchored at a fixed date, default 2022-01-01) with optional "maximum permissible deviation" bands (±3 SD and ± half the session range) and a "Trendalorian" signal: a 3-period EMA of close crossing the VWAP.

## G2. Inputs
| name | default | meaning |
|---|---|---|
| `price` | close | intraday VWAP price (daily branch uses hlc3 regardless) |
| `anchorTimeEST` | 0700 | intraday daily reset |
| `startDateYyyyMmDd` | 20220101 | daily-branch anchor |
| `standardDeviations` | 3.0 | SD band multiplier |
| `arrowlookback` | 8 | fractal window for arrow placement |
| `emacross` | 3 | EMA length for the cross |
| `DisplayMaximumPermissableDeviations` | no | show SD and half-range bands |
| `DisplayTrendalorian` | yes | show cross arrows |
| `EnableAlerts` | no | alerts on crosses |

## G3. Computation
* Intraday (chart aggregation < DAY): anchor per A3 at 07:00; S_pv = Σ price·volume, S_v = Σ volume; VWAP = S_pv/S_v; running SD per A2 with w = volume; HOP/LOP = session high/low since anchor; mp = (HOP − LOP)/2. The VWAP plot is blanked on the bar *before* each anchor (uses a one-bar forward reference purely to break the line).
* Daily+: VWAP = Σ hlc3·volume / Σ volume over bars with date ≥ start; SD likewise; HOP/LOP cumulative since start.
* MA1 = EMA_3(close). `tcUP` = MA1 crosses above VWAP; `tcDown` = crosses below.
* Bands (if enabled): VWAP ± 3·SD (short dash), VWAP ± mp (long dash).

## G4. Plots / alerts
VWAP (cyan, weight 2); bands pink/green; cross arrows (cyan, weight 5) placed at the lowest low of the 8-bar fractal window (up) / highest high (down); alerts "Trendalorian crossing UP/DOWN".

## G5. Repaint audit
* The cross **condition** is clean (EMA-3 vs VWAP on the current bar; provisional intrabar).
* Arrow **placement** uses the Darvas fractal-offset block: y = min(low) over bars t−1 … t+6 (or fewer near the right edge) — a forward window, so arrow y-positions shift as new bars arrive. Cosmetic only; do not read the arrow's price as a stop level in backtests.
* The blank-before-anchor uses `[−1]` — cosmetic.
* Daily branch: loaded-history caveat as B5.

---
# H. ST_IntradayVolAvg (lower) and ST_IntradayVolumePercent_CustomColumn

## H1. Purpose
Compares today's cumulative session volume at the current time-of-day with the average cumulative volume at the *same time-of-day* over all prior days on the chart ("is volume running above pace?"). Intended for 1–15 minute RTH-only charts, e.g. 15 days × 5 minutes.

## H2. Inputs
`referenceTimeEST` = 0930 (session start for the cumulative sum); `referencePercentage` = 100 (label turns yellow when the pace is more than +100% above average, i.e. > 2× normal); column version has only the reference time.

## H3. Computation
* Reference bar = the bar exactly at 09:30 or the first bar after it; CV = cumulative volume from the reference bar.
* maxLookBack = number of chart bars in 8 hours (8·3600000 / aggregation ms; 96 on a 5-min chart).
* `seriesCount` at bar t = (seriesCount at the most recent prior bar within maxLookBack bars that has the same seconds-from-09:30) + 1 — a recursive chain that counts how many days on the chart contain this time-of-day (0 if no match is found).
* `totalCV` = the same chain summing CV → total cumulative-at-this-time across all days including today.
* avgCV = (totalCV − CV) / (seriesCount − 1) (average over prior days); `percentOfAve` = 100·round(CV / avgCV, 3) − 100.

## H4. Plots / labels
Histogram of avgCV (yellow if percentOfAve > referencePercentage else light gray); points of today's CV (cyan if above average, magenta if below); label "Intraday Vol% <n>"; warning label if the chart period is > 15 minutes. Column version outputs `percentOfAve`.

## H5. Repaint audit
* No look-ahead; uses the current bar's partial volume (provisional intrabar).
* **Requires extended hours OFF**: the 8-hour lookback must reach yesterday's same-time bar; with a 16-hour session the chain breaks, seriesCount becomes 0 and the ratio divides by −1 (nonsense output). Also breaks around holidays/half days (the same-time bar may not exist → chain resets and the average is computed over fewer days).
* The average includes every prior day on the chart, so the number of days loaded is a hidden parameter.

---
# I. RHVolumeLabels (lower; label-only)

## I1. Purpose
Volume dashboard labels: 30-day average daily volume, today's volume and its % of that average (≥ 200% "unusual", ≥ 100% elevated), plus an N-bar (default 21) average of chart-bar volume and the current bar's % of it.

## I2. Inputs
`Show30DayAvg`, `ShowTodayVolume`, `ShowPercentOf30DayAvg`, `Show30BarAvg`, `ShowCurrentBar` (all yes); `UnusualVolumePercent` = 200; `volumeLookback` = 30 (declared but unused — the daily average is hard-wired to 30); `averageLastNumberofBars` = 21.

## I3. Computation
On charts ≤ daily: avg30 = mean of daily volume over the previous 30 *daily* bars (excluding today); today = daily volume (partial intraday); pct30 = round(100·today/avg30). On any chart: avgN = mean of the previous 21 chart bars' volume (excluding current); pctBar = round(100·volume/avgN). Colors: ≥ 200% green, ≥ 100% orange, else gray/white.

## I4. Repaint audit
Label-only, no history. "Today" is partial until the close, so pct30 mechanically rises through the day — compare it against the time-of-day pace from section H, not against 100%. Uses real volume; on cash indices the labels are NaN/blank.

---
# J. Portability notes (suite)
* V(): `pv = max(h−l, |c−c.shift(1)|)`; `V = (c·pv).rolling(34).sum() / pv.rolling(34).sum()`. Then cumulative sums reset at the anchor; running SD as in A2. Everything is pandas-trivial.
* Anchors: 05:00/07:00/09:30 ET with day-change fallback; fixed-date anchors for daily studies.
* thinkorswim-only: `TotalSum` (cumulative sum), `SecondsTillTime`/`SecondsFromTime`, `VolumeProfile` object, `AddVerticalLine`, `once_per_bar`.
* TrendSpider: anchored VWAP with SD bands is native but volume-weighted; to reproduce VScore exactly you must supply the synthetic weight (or accept that a plain cumulative mean/SD of price is within a few basis points of it).

# K. Relationship to other Simpler studies
* V() is shared verbatim by the four VScore files (2020 → 2026), i.e. the synthetic-weight design predates the Raghee Horner branding. `ST_VWAPMax` (2022) is the only study in the family using real volume and is the "VWAP" that the Trendalorian cross refers to.
* The fractal-offset arrow-placement block in VWAPMax is copied from `ST_Darvas_Signals` (`darvas-quantpivots-multicross.md`).
* The intraday anchor detector (A3) is shared by VProfile_Intraday, VWAPMax and VScoreBands_Intraday.
* Raghee Horner's published method uses the 34-EMA "wave" and 5:00 ET anchor; the 34-bar V() lookback and 05:00 default align with that.

# L. Testable hypotheses
1. **V() ≈ price weighting.** On SPY 5-min, 2023–2025, the VScore computed with V() and a VScore computed with unit weights should have correlation > 0.995 and mean absolute difference < 0.05 z. Falsified if either fails; if confirmed, "V" carries no information.
2. **Pre-market VScore extreme breach (C).** Event: first post-09:00 highBreach. Hypothesis: 30-minute forward return after a *high* breach is ≤ 0 on average (fade) — the study's arrow coloring implies reversal. Falsified if forward return > 0 with p < 0.05.
3. **Sweep signal (E).** Event: long sweep with default filters on ES 5-min RTH. Hypothesis: the stop dot (low − 0.1·ATR) is not hit within 10 bars in > 60% of cases and the mean 10-bar return > 0. Falsified otherwise.
4. **Trendalorian (G).** EMA-3/VWAP crosses on a 5-min chart should number > 8 per session on average; if the median holding period between crosses is < 4 bars the signal is whipsaw-dominated.
5. **Volume pace (H).** Days where `percentOfAve` > 100 at 10:30 ET have a larger RTH range (relative to 20-day average) than days where it is < 0; falsified if the ratio is not > 1.2.

# M. Open questions / undisclosed
* Why the VScore family substitutes a price-based weight for volume (index compatibility is the plausible reason, but undocumented); the 2026 revisions kept it, so it is deliberate.
* Whether "howclose" was intended as absolute z-units (0.2 z) — the coded proportional band behaves very differently near zero.
* thinkorswim's value-area percentage and volume-at-price distribution rule for the VProfile wrappers.
* `volumeLookback` in RHVolumeLabels is declared but not wired (hard-coded 30).
