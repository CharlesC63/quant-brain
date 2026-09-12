# S5 — Signal timeframe vs holding period: which chart carries the edge, and does the daily regime rule survive intraday?
Status: **PRE-REGISTERED — UNPARKED and rewritten 2026-09-05** (the 2026-09-04 parking was wrong on both counts; see Amendment 1) · Originally registered 2026-08-27 · Owner: operator · Trial budget: 2 (the ordering claim per block), + 2 for the regime-inversion arm; family accounting in §5

## Amendment 1 — 2026-09-05 · why this file was unparked

On 2026-09-04 this study was parked with two reasons, both wrong:

1. *"Needs the minute lake the data freeze does not fund."* **False.** The minute lake is already mirrored and paid for: `s3://optionsrr-703-research-…/massive/us_indices/minute_aggs_v1/` holds US index 1-minute bars for **2023 → 2026-07** (verified 2026-09-05 by listing; ≈ 141 MB gz per trading day, ≈ 750 days). The freeze (QDP §7) forbids **new vendor purchases**, not reading a mirror that already exists. Nothing here costs a dollar.
2. *"The daily arm has no directional edge (S1b-v2), so claim (A) would compare zeros."* **Backwards.** (A) claims expectancy *rises monotonically* with timeframe. A zero at the daily rung is one point on that curve, not a refutation — and the sign of what sits below it is exactly the decision the operator faces every day, because **the desk does not primarily trade daily fires.** It trades 195m and 78m (Squeeze Intel publishes 195m display rows; Layup is "D + 78m"; Big 3 maps 4H → 10–15 DTE and 2H–15m → 5–10 DTE; `docs/discretionary/MEAN_AND_TIMEFRAME.md` puts entry timing 1–2 rungs below the thesis). S1b-v2 measured the **daily** fire only. Its null does not transfer, and the repo has been over-claiming when it says "the squeeze is dead" without the word *daily*.

A third reason to run it is stronger than either: **`research/S2-gex-proxy-regime/RESULTS.md` already predicts that the desk's new regime rules may invert intraday.** S2 Run 1 states that at the daily horizon the market mean-reverts in negative gamma and trends gently in positive gamma — *"the opposite of the vendor narrative ('negative gamma = trending, positive = pinned'), which describes intraday hedging flow and is untested here."* The four rules promoted into `REGIME_PLAYBOOK.md` §11 and made the spine of the discretionary desk are **daily-horizon rules**. If the vendor narrative is right intraday, "fade in negative gamma" is exactly backwards on the timeframe the operator actually trades. That is a live safety question, not a research nicety, and it is the reason arm (D) below is registered.

**Data constraint, verified 2026-09-05 and binding on this file.** `massive-stocks/by-ticker/<T>/<year>.parquet` is **daily only** (SPY 2016 = 12 KB ≈ 252 rows). There is **no single-name or ETF intraday history in the 703 lake.** So the original §2 ("universe as S1", 1,500 names) is impossible inside the freeze. This study runs on **index minute bars only** — the `I:` symbols in `minute_aggs_v1`, 2023 → 2026-06 — and its conclusions transfer to single names only as a prior, stated as such. Before the run, confirm which symbols that feed carries (whether SPY/QQQ appear beside I:SPX/I:NDX); if the operator's Mac holds the `data/cache/intraday_massive/` SPY 1-min series that `research/S6-zero-dte/HYPOTHESIS.md` §6 cites as "≥ 5y", that extends the sample and is an operator-run extraction, not a purchase.

## 1. Claim
**(A) Timeframe ladder.** For squeeze fires taken *as taught* (tier → 0 after ≥ 3 in-squeeze bars, per `indicators/squeeze-ultra.md` §3 with L = 13 intraday / 21 daily), expectancy per trade in ATR of the fire timeframe is **monotone in timeframe** — 30m < 78m < 195m < daily — after costs at the 50%-of-spread rung.
**(B) Signal timeframe ≠ holding period.** A fire on a *lower* timeframe used to time entry into a **daily-horizon hold** (10 trading days, the S1b-v2 outcome window) has higher expectancy than the same daily-horizon entry taken without the lower-timeframe trigger. This is the arm the cost math does not constrain: one spread paid, a multi-day hold, and it is what the instructors actually teach.
**(D) Regime inversion.** The sign of the gamma-regime effect on directional continuation **inverts** between the intraday horizon (≤ 1 day) and the daily horizon: negative gamma trends intraday and mean-reverts daily. Null: the sign is the same at both horizons.

(C) from the 2026-08-27 registration — bars-to-target median in [5, 10] on every timeframe — is retained as a **reported diagnostic, not a tested claim**.

## 2. Event definition
- **Bars.** Index 1-minute aggregates from `minute_aggs_v1`, RTH only, aggregated to 15m / 30m / 78m / 195m by the ToS convention (390 RTH minutes → 26 / 13 / 5 / 2 bars per day; the 195m and 78m grids must be validated against the operator's ToS screenshots before any outcome is read — template item (o), and the same conformance rule that caught S1b).
- **Fire**, per timeframe, is the S1b-v2 event with the spec's own length: tier → 0 after ≥ 3 in-squeeze bars of any tier, `L = 13` on intraday timeframes and `L = 21` on daily, EMA-basis Bollinger, SMA-basis Keltner with EMA-smoothed true range. Direction = sign of the TTM histogram on the fire timeframe.
- **Arm (B)** additionally requires the daily tier and daily histogram sign at the prior daily close, so the lower-timeframe fire is a *trigger inside a daily thesis*, never a standalone signal.
- **Arm (D)** needs no fire: it is the S2 exploratory measurement (continuation of the prior move) recomputed at intraday horizons — next-bar and next-3-bar continuation on 15m/30m/78m by gamma regime, against the same measurement at 1/5/10 days.
- Universe: the index symbols the feed carries (confirm before running). Earnings exclusion is not applicable to indices.

## 3. Features frozen at the fire
Timeframe; `tier_from` and `tier_max`; bars in squeeze; |histogram| in ATR of the timeframe; daily tier and daily stack agreement; S2 gamma regime and distance to Zero Gamma; time of day of the fire; ATR(5)/ATR(50) velocity tercile. ≤ 8.

## 4. Outcomes
Per timeframe: expectancy and hit rate to +1.5 / −1.0 ATR of that timeframe; **and, for arm (B), the S1b-v2 outcome set unchanged** (market-adjusted 10-day return from the next daily open, triple barrier in ATR-14, MFE/MAE) so the two studies are directly comparable. All at three fill rungs (mid, 50% of spread, touch) — for an index the spread is the option spread of the taught structure at that timeframe's DTE (Big 3's map: daily 30+, 4H 10–15, 2H–15m 5–10), not the underlying's. Controls: the same holds entered without a fire; and, for (B), the daily thesis alone.

## 5. Hurdle and trial accounting
- **(A)** monotone ordering across the four timeframes with non-overlapping CIs between at least one adjacent pair, under **all three clustering units** (bar, session, week). One trial per block.
- **(B)** the triggered arm beats the untriggered daily thesis by ≥ 0.10 ATR of expectancy with the CI excluding zero under all three units, at the 50% rung. Scored on detrended returns.
- **(D)** the intraday and daily signs differ with non-overlapping CIs. One trial per block.
- **Family accounting.** The squeeze-fire family stands at **26** trials (arm × block, per `templates/HYPOTHESIS_TEMPLATE.md` (b)). (A) and (B) add 2 per block → **34** after train and validation. The per-timeframe readings inside (A) are *reported, not tested* — the ordering is the claim, which is what keeps this from being four separate cherry-pickable arms. MinBTL at N = 34, SR target 1 ≈ 4.2 years; the intraday sample is 3.5 years, so **(A) and (B) cannot clear MinBTL on intraday data alone** and this is stated up front: a pass is provisional pending either the Mac's deeper SPY series or more forward data. (D) is a *sign* test on a base rate, not a strategy Sharpe, and is not subject to MinBTL.

## 6. Data & code
`massive/us_indices/minute_aggs_v1/` 2023 → 2026-06 (operator-run extraction of the needed symbols on the Mac — 106 GB of daily CSVs is not pulled through presigned URLs); daily bars from the S1 panel; the S2 regime table. Code: `code/s5_timeframe.py`, reusing `s1b2_fire.py`'s tier classifier verbatim so the event definition cannot drift between studies. Blocks: train 2023-01 → 2025-06, validate 2025-07 → 2026-03, holdout 2026-04 → 2026-06 opened once.

## 7. What would kill it
195m/78m aggregation that does not match ToS bar-for-bar (the S1b lesson: validate before outcomes); the whole intraday sample sitting inside one volatility regime (2023–2026 has no 2008 and no 2020); costs at the touch rung erasing every intraday rung — which would *confirm* (A)'s monotone ordering while making the bottom of the ladder untradeable, and that is a finding, not a failure; (D) failing to separate because the proxy Zero Gamma is an EOD object with no intraday update.

## 8. Validation
Purged by date on the stacked event table (multi-timeframe fires on the same index in the same session are near-duplicates, not independent); embargo ≥ 1 label horizon per timeframe; three clustering units throughout; the ordering in (A) and the contrast in (B) scored on **detrended** returns, because every long-biased fire on a drifting index inherits drift that scales with the holding period and would manufacture the claimed ordering by itself [Aronson p.39–44 (23–28); AFML p.131–136 (104–109)]. Chan's non-overlapping (look-back, hold) correlation grid per timeframe is the cheap pre-test for (A) [Chan 2013 p.152–155 (134–137)].

## Note — 2026-09-06 · operator statement: "I do trade on daily"
Amendment 1's premise that "the desk does not primarily trade daily fires" is corrected: the desk trades the daily chart as well as 195m/78m. The daily null (S1b-v2) is therefore a direct measurement of part of the desk's trading, not one point on a curve the desk never uses. This study's questions (A), (B) and (D) stand unchanged for the intraday part; its motivation no longer includes the claim that the daily result is irrelevant to the desk.

## Note — 2026-09-12 (late): the single-name and ETF minute bars exist
`massive/us_stocks_sip/minute_aggs_v1/` in the 703 mirror holds 1-minute bars for every listed name and ETF, 2016-07-05 → 2026-07-02 (45.5 GB gz; `sources/data-lake/LAKE_ACCESS.md` "Single-name and ETF minute bars"), alongside the index files 2023 → 2026-07. Arms (A) and (B) are therefore runnable on the desk's own names, not only on indices, and the intraday-sample limit stated above applies to the index arm only; the single-name arms have the panel's full nine years. Nothing here is registered or re-cut by this note; the arms, hurdles and trial counts stand as written and any run is a new ledger row.
