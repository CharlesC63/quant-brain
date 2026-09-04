# ORATS University (100 + 200 series) and methodology blog — primary-source distillation

**Fetched 2026-09-04.** All content below is from ORATS's own pages (WebFetch only). Every claim carries a `[tag]` naming the page it came from; the tag→URL map is §1. `[claimed]` marks anything ORATS asserts without showing data.

---

## 0. What this covers, and which desk decisions it informs

Two 100-series lessons (why Black-Scholes fails, what SMV replaces it with), four 200-series lessons (surface, earnings, predictive indicators, historical data), eight methodology blog posts named by the desk, plus one blog post found during the fetch that turns out to be the actual source of a number the KB already carries (`blog.orats.com/are-you-still-using-close-to-close-historical-volatility`).

Decisions this bears on:

| Desk artifact | What this file changes |
|---|---|
| `docs/REGIME_PLAYBOOK.md` §1b — the `iv30d/orFcst20d` > 1.15 / < 0.85 gate and its circularity caveat | Both thresholds now have a primary source (previously 0.85 was "unsourced", `sources/orats-skill-verification.md` claim 36). The circularity caveat gets **worse, not better** — see §3 `orFcst20d`/`orFcstInf` and §6 C1 |
| `docs/REGIME_PLAYBOOK.md` §1b reading (2) `orHv20d / orFcstInf` (Natenberg "recent HV vs the long-term mean") | ORATS's own blog calls `orFcstInf` an **implied**-volatility forecast. If that wording is right the ratio is realized-vs-implied, not HV-vs-its-own-mean, and the Natenberg mapping is broken. §6 C1 |
| `research/S1-surface-compression/` (`orFcst20d/exErnIv30d`, `orHv5d/orHv90d`, `slopepctile`, `contango`) | The "cheap-pure-HV" control in S1 §4 is now clearly the *primary* arm, not a control (§5) |
| `research/S2-gex-proxy-regime/RESULTS.md` (5-day realized/implied 0.70 positive-gamma vs 0.92 negative-gamma) | ORATS's forward/flat-forward ratio is a competing, cheaper regime signal making the same kind of claim; §7 H4 tests it against the gamma label |
| `skills/orats/references/methodology.md` §3, §7, §8 and `sources/orats-skill-verification.md` claims 50, 51, 65 | Three corrections, one confirmation-by-different-source (§3, §6) |
| `sources/orats/DASHBOARD_INDICATOR_CATALOG.md` §3 "Low IV30d" | Scan reproduced exactly; the KB's research-notes version is missing 3 of 14 filters (§3, §6 C5) |
| Natenberg doctrine (`domains/options-pricing-greeks/books/natenberg-part3-ch12-14.md`) | ORATS's forecast is confirmed as Natenberg's Ch.14 construction *with the implied blend baked in and the weights unpublished* — the doctrine's "vol is priced implied-vs-forecast, never level" survives, but ORATS's packaging cannot be used as the independent forecast side of that comparison (§5) |

**One-line verdict:** the pages are a clean *taxonomy* and a confirmed set of *formulas*, but almost every predictive assertion is qualitative and undated. Nothing here is evidence; it is a list of things to test.

---

## 1. Source table

| Tag | Title | URL | Date shown | Fetched |
|---|---|---|---|---|
| `[univ-index]` | ORATS University (curriculum index) | https://orats.com/university | — | yes |
| `[univ-102]` | 102 — Option pricing models | https://orats.com/university/option-pricing-models | — | yes |
| `[univ-103]` | 103 — The true price of an option | https://orats.com/university/the-true-price-of-an-option | — | yes |
| `[univ-201]` | 201 — Volatility surface | https://orats.com/university/volatility-surface | — | yes |
| `[univ-202]` | 202 — Volatility around earnings | https://orats.com/university/volatility-around-earnings | — | yes |
| `[univ-203]` | 203 — Predictive indicators | https://orats.com/university/predictive-indicators | — | yes |
| `[univ-204]` | 204 — Historical data | https://orats.com/university/historical-data | — | yes |
| `[blog-smv]` | Smoothing Options Implied Volatilities Using ORATS SMV System | https://orats.com/blog/smoothing-options-implied-volatilities-using-orats-smv-system | Fri 13 Sep 2019 | yes |
| `[blog-surface]` | Describing The Implied Volatility Options Surface | https://orats.com/blog/describing-the-implied-volatility-options-surface | 9 Jun 2020 | yes |
| `[blog-fcst]` | Forecasting The Options Volatility Surface | https://orats.com/blog/forecasting-the-options-volatility-surface | 29 Jun 2020 | yes |
| `[blog-xern]` | How ORATS Removes Earnings Effect from Implied Volatility | https://orats.com/blog/how-orats-removes-earnings-effect-from-implied-volatility | 25 Feb 2019 | yes |
| `[blog-hvfcst]` | How ORATS Uses Historical Volatility Forecasts… | https://orats.com/blog/how-to-use-hv-forecasts | 14 Nov 2025 | yes |
| `[blog-cheapiv]` | Find Stocks With Undervalued Implied Volatility (Low IV30d scan) | https://orats.com/blog/find-stocks-with-undervalued-implied-volatility | 20 Aug 2023 | yes |
| `[blog-interp]` | Implied Volatility Term Structure and Interpolated IVs | https://orats.com/blog/implied-volatility-term-structure-and-interpolated-ivs | 30 Mar 2019 | yes |
| `[blog-hv]` | Our Special Historical Volatility Calculation at ORATS | https://orats.com/blog/our-special-historical-volatility-calculation-at-orats | 6 Mar 2019 | yes |
| `[blog-c2c]` | Are You Still Using Close-to-Close Historical Volatility? *(not on the desk list; found while hunting the flash-crash numbers)* | https://blog.orats.com/are-you-still-using-close-to-close-historical-volatility | not shown | yes |

Curriculum index note: lesson 101 ("Master the art of options") links back to `/university` itself — there is no separate 101 page. The desk catalogue's slugs were all correct except that the lessons are numbered 102/103 rather than sitting under a "100 Intro" path.

---

## 2. Per-page content

### 2.1 `[univ-102]` Option pricing models

Black-Scholes (Black & Scholes 1973, "The Pricing of Options and Corporate Liabilities") rests on five assumptions, given as: underlying movement is "random, normally distributed" and resembles a random walk; European exercise only; volatility of the underlying is "known and constant"; risk-free rate known and constant; no dividends during the option's life. Nobel recognition came 24 years after publication. CBOE listed stock options began 1973.

Three developments ORATS says broke the assumptions: (a) weekly and daily expirations — monthlies dominated before the 2010s; (b) "Black Swan events" (Taleb) driving options-based hedging, which produces *different volatilities for calls versus puts*; (c) earnings — IV rises into the announcement and drops sharply after, directly contradicting constant volatility. GameStop is cited reaching "1000% implied volatility", with swings between 10% and 1000% inside single weeks. `[claimed]` — no data shown.

*Desk relevance:* item (b) is the stated origin of skew as a modelling object rather than a market artifact, and item (c) is why every cross-sectional IV comparison the desk makes must use `exErn*` fields.

### 2.2 `[univ-103]` The true price of an option

Five pricing inputs: strike, time to expiration, underlying price, interest and dividend rates, implied volatility — and "implied volatility is the most important" of the five.

Under Black-Scholes all strikes and expirations should share one IV; "in the real world, implied volatility is different for almost every strike and expiration." Standard chains invert the model, treating market price as known and solving for vol.

Three failure modes of that inversion: call and put IVs diverge at the same strike; low-delta, low-premium OTM options give unreliable IVs; illiquid names or wide bid-ask spreads produce faulty mid/last prices. Consequences named: bad "backtests, inaccurate Greeks, and inefficient risk management."

**SMV** ("Smoothed Market Values") is described as "a meticulously crafted series of equations." Inputs beyond raw price:
- *Rates.* Interest rates vary by stock, by expiration and by strike. Hard-to-borrow names carry a borrowing **cost** rather than interest income; longer-dated expirations typically show **lower** HTB rates than near-term.
- *Dividends.* Sourced from Wall Street Horizon, plus "an in-house dividend consultant for special cases and quality control."
- *Liquidity.* Market makers widen high-delta options; a low-strike, high-delta ITM **call** typically has a wider spread than the corresponding put, because the hedge involves trading the underlying.

Mechanism, in ORATS's own order: solve for "the residual yield that lines up call and put implied volatilities" → one vol per strike → fit "a non-arbitrageable smooth curve" using a proprietary skew generator with "bounded flexible spline bands", adjustments for put-call parity deviations, and elimination of calendar and butterfly arbitrage in the theoretical values. The resulting SMV IV goes back into the pricing model to produce theos, which are compared to the market bid-ask to flag over/under-priced options. SMV is said to generate "hundreds of new indicators."

> **Correction to the KB.** `sources/orats-skill-verification.md` claim 65 marks "bounded spline" as UNVERIFIABLE. `[univ-103]` states "bounded flexible spline bands" verbatim. The claim should move to CONFIRMED (wording: *flexible spline bands*, bounded — not "cubic spline bounded by bid-ask", which is a separate `[blog-surface]` statement, see §2.9).

### 2.3 `[univ-201]` Volatility surface

Surface = "the volatility of all options across all strikes and all expirations for a single symbol"; 3D axes are time to maturity (x), moneyness (y), IV (z). ORATS prefers a 2D panel of per-expiration mini-graphs over the 3D plot.

**Term structure** = ATM (50 delta) IV across expirations. Contango = short-term IVs below long-term; backwardation = short-term above long-term. "Contango is the normal state of affairs for the options market." Earnings materially affect term structure.

**Three skew shapes.**
- *Call skew* — OTM calls (higher strikes) above ITM calls, "flattened J". Causes named: borrowing difficulty, liquidity, investor sentiment.
- *Put skew* — OTM puts above ITM puts; because prices fall faster than they rise, so investors pay up for downside.
- *SMV skew* — after aligning puts and calls and imposing no-arbitrage, the unified curve is frequently U-shaped (the "smile"), because ATM IV tends to be **lower** than IV at further-out deltas on both wings.

**Slope** = "the measure of the steepness of the skew, or how lopsided it is", computed as the tangent at the 50-delta point. The worked picture runs 100 delta on the left to 0 delta on the right, and a downward-sloping tangent in that orientation is a **positive** skew slope. Slope can be negative or flat.

### 2.4 `[univ-202]` Volatility around earnings

**The pedagogical example.** A $100 stock at 25% IV implies "68% chance that the stock will be trading between $75 and $125 exactly one year from now" (one SD). Put an earnings announcement 11 months out and the expected range widens to "$70 and $130", so IV must be raised from 25% to 30%.
⚠ *This is a linear-normal illustration, not ORATS's arithmetic* — a lognormal 1-SD band at 25% is not ±25%, and 30% does not map exactly to ±30%. Use it as intuition; do not derive an expected-move rule from it.

**Why it matters (three reasons given):** information in IV is lost without the adjustment; comparisons to ETFs (which have no earnings) become impossible; historical comparisons fail because earnings dates move.

**Computing the earnings effect — three steps.** (1) Accurate IV from accurate inputs: interest, dividends, residual rates (the SMV process). (2) Accurate announcement dates, to determine which earnings apply to which expiration. (3) Solve for the implied earnings effect producing "the most rational resultant monthly implied volatility relationships."

Worked timing: a stock announcing 8/30/2018 after the close has **no** earnings effect in the 8/24/2018 expiry and the **largest** effect in 8/31/2018, because "the earnings effect will have a greater percentage of days relative to the number of days to expiration."

**Interpolating days.** After stripping the effect, ORATS computes constant-maturity IV at **10, 20, 30, 60, 90, 180 and 365 days**. For a 30-day target built from a 26-day and a 33-day expiration, "the 33 day receives greater weighting (3 days from target versus 4 days)". With earnings 28 days out, the earnings portion is removed from the 33-day expiry's IV and not from the 26-day's.

**Interpolating deltas.** Presented at **5, 25, 50, 75 and 95 delta** for each constant-maturity tenor.

**Implied earnings move ≠ implied earnings effect.** The move is "the percentage move of the stock price implied by the at-the-money IV relationships", used to judge "the viability of straddle and strangle strategies." Stated payoff logic: actual move outside the implied range → long straddles profitable; inside → short straddles profitable. `[claimed]` — a tautology stated as a finding; no hit-rate given.

**Inter-earnings IV vs HV.** Compare the last three calendar months of HV (inter-earnings HV) to IV for the upcoming quarter (inter-earnings IV), to see "if the upcoming IV is overshooting the HV for the period leading up to an announcement."

**Coverage.** EOD options data for "over 5,000 tickers since the beginning of 2007, and one-minute options data since August 2020."

**Five forecast parameters** (this is the canonical list):
1. "20 business day (~1 month calendar) forecast of future statistical volatility", from historical observations back to 2007 using "a modified Parkinson method"
2. "Infinite forecast of statistical volatility", derived from IV term-structure observations
3. Earnings forecast: day-of and day-after earnings, seasonality, recentness, median and average of move divided by expected move
4. "The steepness of the IV skew (slope)"
5. "The curvature of the IV skew (deriv)"

Given ATM IV, slope and deriv, IV for any strike and DTE follows by interpolating between the ATM and infinite values.

**Three-step summary of the whole pipeline:** SMV for accurate IVs → remove earnings effect and interpolate to a smooth surface over time and delta → summarize into indicators (slope, deriv, contango) → compare theo to market.

### 2.5 `[univ-203]` Predictive indicators

See §4 for the claims table; content summary here.

Four indicator families are given a predictive reading — ex-earnings IV, slope, contango, and the forward/flat-forward ratio — each with the same three-comparison template: **versus a component average**, **versus ORATS's forecast**, **versus its own percentile**. Component averages are sector/index component-weighted composites addressed as `XLK_C`, `IWM_C` (the `_C` suffix the Stock Scanner uses; consistent with `DASHBOARD_INDICATOR_CATALOG.md` §1). "Other indicators" named in passing: historical volatility, confidence, borrow rate, deriv — with the assertion that *ratios between* these indicators carry predictive value and feed the scanner and backtester.

Forward-vol worked example: 20-day IV 9.1%, 30-day IV 9.6% → the 20-to-30-day forward volatility is 10.5%. **This reproduces exactly under calendar-day variance additivity:** √((30·9.6² − 20·9.1²)/10) = √110.86 = 10.53%. Five intervals are published: 20→30, 30→60, 30→90, 60→90, 90→180 (matching `fwd30_20, fwd60_30, fwd90_30, fwd90_60, fwd180_90`).

### 2.6 `[univ-204]` Historical data

Three datasets.

**Near-EOD.** 2007→present; full chain, Greeks, theos, IVs; 5,000+ symbols; collected "14 minutes before market close" (3:46 PM ET). One-time purchase delivered by AWS S3 archive with read-only credentials, **access lasting 14 days**; or a monthly subscription over FTP, ready nightly at midnight "per OPRA regulations". Tools suggested: Cyberduck or AWS CLI.

**1-minute intraday.** August 2020→present; every minute; 5,000+ symbols; S3 (customer creates the bucket). Standard delivery is 15-minute delayed; live available with possible extra fees for professional-status users. **≈28 TB, growing ≈21 GB per trading day.**

**Hard-drive delivery.** Gzip CSVs on three 20 TB USB drives (60 TB). Two ranges: 1-minute **October 2020**→present ≈28 TB, and a **2-minute archive January 2015 → September 2020 ≈11 TB**. SHA256 manifests, insured two-day courier, free shipping US/Canada, 1–2 week turnaround.

> **New to the KB:** the *2-minute archive back to January 2015* is a data tier the KB does not record anywhere. `sources/research/orats-research-notes.md` §1 lists intraday as Aug/Oct 2020 only. If the desk ever needs pre-2020 intraday for S6/0DTE work, this is the only ORATS route — and it is a 2-minute grid, not 1-minute. Note also the two intraday start dates are here stated as **Aug 2020 (S3/API)** and **October 2020 (hard drive)** on the *same page*, which is the same ~2-month discrepancy the research notes flagged as UNVERIFIED; it now looks like a product-vs-feed distinction rather than an error.

**Dividends.** Wall Street Horizon; expected ex-dates and forecast amounts for the next **2.67 years** for all US exchange-listed optionable stocks; daily FTP. Four files: *Dividends* (nearest ex-date, expected amount, status ∈ Estimated / Acknowledged / Acknowledged by some sources / Overridden); *Stock Div Forecasts* (projected dividend vs the options-market-implied amount, split-adjusted, USD-converted); *Stock Div Hist Growth* (raw proprietary forecast, not compared to market-implied); *Special Dividends* (confirmed only, complying with the OCC "12.5" rule).

**Implied futures price.** Index options price off futures, but futures do not exist for every expiration, so ORATS uses put-call parity to interpolate an implied futures rate **at each expiration**; in ORATS tools and APIs the "stock price" attached to index options **is that per-expiration implied futures price**. ORATS explicitly warns index prices "may differ slightly from other data sources" as a result. — This corroborates `skills/orats/SKILL.md` "Index quirks" from a primary source.

### 2.7 `[blog-smv]` Smoothing implied volatilities using SMV (13 Sep 2019)

Five-step process:
1. **Quote cleaning / normalization** — raw exchange quotes validated using ORATS's **modified binomial pricing engine** and its dividend feed.
2. **Residual yield** — derived from put-call parity, to handle hard-to-borrow names or divergent dividend assumptions; this is what aligns call and put IVs.
3. **Curve fitting** — a non-arbitrageable smooth curve fitted through strike-level IVs taken from call and put **mid-price** IVs.
4. **Historical incorporation** — for thinly traded securities with low market confidence, historical data is blended in.
5. **Wing treatment** — OTM options with minimal premium get special handling to produce realistic IVs "rather than raw bid-ask derived figures."

"These SMV market datasets are available from 2007 to present." The strikes report is described as 34+ data points: symbol, stock price, expiration, years to expiration, strike, call/put volume and OI, bids/asks, theos, IV at bid/mid/ask, smoothed IV, interest rate, dividend rate, Greeks (delta, gamma, theta, vega, rho, phi), and external volatility forecasts with their theoretical values.

### 2.8 `[blog-hv]` Our special HV calculation (6 Mar 2019) and `[blog-c2c]`

`[blog-hv]`: ORATS uses "a modified open high low close intraday volatility calculation." **No formula is published.** Methods they say they evaluated: close-to-close, high-low, high-low-close, GARCH. Fields named: `or1dHv`, `or5dHv`, `cls5dHv`, `xErnOr5dHv`, `xErncls5dHv`. Seven IV/HV ratio fields named: `ivAvg1mXErnHvRatio`, `ivAvg1yXErnHvRatio`, `ivStdev1yHvXErnRatio`, `etfIvXErnHvRatio`, `etfIvAvg1mHvXErnRatio`, `etfIvAvg1yHvXErnRatio`, `etfIvStdev1yXErnHvRatio` — all comparing 30-day IV to 20-day ex-earnings HV with monthly/yearly averages, standard deviations, and ETF-relative versions. **This page contains no numbers, no examples and no benchmarks.**

`[blog-c2c]` is where the KB's flash-crash figures actually live: the 6 May 2010 flash crash at 2:32 pm, S&P 500 down 8% in 36 minutes before rebounding — **ORATS 5-day HV 52.18% vs close-to-close 5-day HV 25.18%**, "MORE THAN DOUBLE". The article's other stated advantage: the intraday method permits a **one-day** HV, which close-to-close cannot compute.

> **Correction to the KB.** `sources/orats-skill-verification.md` claim 51 cites "W blog" for the flash-crash figures without naming which; `skills/orats/references/methodology.md` §7 carries the numbers in the same paragraph as the "modified OHLC" wording sourced to `[blog-hv]`. The numbers are **not on `[blog-hv]`** — they are on `blog.orats.com/are-you-still-using-close-to-close-historical-volatility`. Values confirmed exactly; only the citation is wrong.

### 2.9 `[blog-surface]` Describing the IV surface (9 Jun 2020)

Surface = 3D: independent variables **time to expiration and option delta**, dependent variable IV. Summarized by three characteristics:
1. **ATM IV** — the baseline at 50 delta.
2. **Strike slope** — "a measure of the amount that implied volatility changes for every increase of 10 call delta points".
3. **Derivative (curvature)** — "a measure of the rate at which the strike slope changes for every increase of 10 call delta points".

Processing details:
- Snapshot "approximately 14 minutes before market close".
- **Delta range analyzed: 85 to 15 call deltas.**
- **Weighting: greater weight near 50 delta**; and OTM options are weighted up such that "the 20 delta call IV will get more weighting than the same strike 80 delta put".
- **Smooth market values sit inside the bid-ask "~99% of the time".**

Five methodology steps: align calls and puts using residual yields → estimate slope via a best-fit line → apply the derivative to minimize errors from the slope line to actual mid-market IVs → run a **cubic spline** process with localized strike-IV adjustments → compute final slope and derivative.

Comparative outputs: slope percentile rankings across securities, component-average ratios, and relationships to benchmark indices (SPY for ETFs).

**Pricing engine:** "a binomial tree approach as described in Haug 'The Complete Guide to Option Pricing Formulas'", using "percentage of a day starting at **95% at the open and 5% at the close**."

> **New to the KB.** The 95%/5% intraday day-count convention appears nowhere in `skills/orats/`. It matters: on an option's last trading day ORATS's time input is 0.95 days at the open and 0.05 days at the close, so 0DTE theta/gamma from ORATS are computed on a *non-zero* residual time that shrinks intraday. It also gives the likely reason `strikes.dte = calendar days + 1` (SKILL.md gotcha) — the convention carries a fraction of the expiration day itself.

> **Corrections to the KB.** `sources/orats-skill-verification.md` claim 65 marks "85–15 delta" and "~99% within bid-ask" as UNVERIFIABLE, and `methodology.md` §1 flags "85–15 delta, weighted to 50" as "not stated in public ORATS docs; UNVERIFIED". **All three are stated verbatim on `[blog-surface]`.** Move to CONFIRMED. The one genuinely new element is the OTM-side weighting rule (20-delta call over the same-strike 80-delta put), which the KB does not record at all.

### 2.10 `[blog-fcst]` Forecasting the volatility surface (29 Jun 2020)

Five forecast parameters:
1. **`orFcst20d`** — "20 business day (~1 month calendar) forecast of future statistical volatility"; "based on observations often back to 2007 of historical volatility using a **modified Parkinson method**."
2. **`orFcstInf`** — "**Infinite forecast of implied volatility** … based on observations of summarized implied volatility."
3. **`fcstErnEffct`** — earnings effect forecast: day-of and day-after earnings, seasonality, recency weighting, median/average move relative to expected move.
4. **`slopeFcst` / `slopeFcstInf`** — strike-slope forecasts at 30 days and infinite.
5. **`derivFcst` / `derivFcstInf`** — curvature forecasts at 30 days and infinite.

Three R² statistics: **`fcstR2`** (accuracy of `orFcst20d`), **`fcstR2Imp`** (accuracy of `orIvFcst20d`), **`impliedR2`** (the market's IV as a predictor of future historical volatility).

**Strike-IV formula, verbatim:**
```
Atmiv*(1+(slope/1000+(deriv/1000*(delta*100-50)/2))*(delta*100-50))
```

*Worked example 1.* `atmIvM1` 30, slope 1, deriv 0.1, delta 0.75 → **31.688**.
Recomputed: 30·(1 + (0.001 + 0.0001·12.5)·25) = 30·1.05625 = 31.6875. ✓

*Worked example 2 (90 DTE).* Interpolate the 30-day parameters at **81%** and the infinite parameters at **19%**: IV → **31.26**, slope → **1.19**, deriv → **0.084**, and the resulting **25-delta IV = 31.15**.
Recomputed with those three interpolated inputs: 31.26·(1 + (0.00119 + 0.000084·(−12.5))·(−25)) = 31.26·0.9965 = **31.15**. ✓ — the published formula reproduces ORATS's own 90-DTE example exactly, which is the strongest confirmation the desk has that the reconstruction in `skills/orats/SKILL.md` is the real one and not a CLI-doc paraphrase.

Note the weights: 81%/19% here vs the KB's 0.8139/0.1861 from the sqrt-DTE rule. Consistent — the KB's precision is the recomputation, ORATS rounds.

### 2.11 `[blog-xern]` Removing the earnings effect (25 Feb 2019)

Four steps: accurate IV from accurate inputs (interest, dividends, residual rates) → accurate announcement dates to determine how many earnings apply to each expiration → solve for an implied earnings effect "that makes the most rational resultant monthly implied volatility relationships" → present monthly and constant-maturity readings historically.

Stated magnitude: earnings can inflate front-month IV **by as much as 50%** `[claimed]` — no distribution or sample given.

**LULU case study, August 2018.** Earnings 8/30/2018 after the close. The 8/25/2018 expiry shows no earnings effect; 8/31/2018 shows the largest. **Implied earnings move 10.93%**; **average absolute earnings move over 12 periods 11.698%.** After removal, IV retains a downward-sloping (backwardated) term structure.

**TSLA example.** Earnings announced 8/1; with-earnings and ex-earnings readings converge sharply after the announcement.

### 2.12 `[blog-interp]` Term structure and interpolated IVs (30 Mar 2019)

**Three distinct interpolation methods with three distinct API column families** — this is the most decision-relevant thing on any of these pages:

| Method | How | API header |
|---|---|---|
| 1. Simple interpolation | Uses only the expirations immediately before and after the target maturity, weighted by distance | `iv10d` (and the rest of the `iv{T}` family) |
| 2. Ex-earnings interpolation | Same two expirations, but the earnings effect is stripped from whichever expiry spans an earnings date first | `exErnIv30d` (and the `exErnIv{T}` family) |
| 3. Term-structure IVs | Uses **all** available expirations; minimizes deviations from a formulaic "rational" term structure anchored to a 30-calendar-day IV and a 2-year IV; **solves the implied earnings effect simultaneously** | `orIvXern20d` (20 business ≈ 30 calendar days), `orIvXernInf` (asymptotic), `impliedEe` |

Applications given: method 1 for comparing across constant maturities (10, 20, 30, 60, 90, 180, 365); method 2 for normalized readings; method 3 for theoretical alignment.

> **This resolves an open KB puzzle.** `skills/orats/references/methodology.md` §3 records that `iv60d`/`iv90d` are "NOT derivable from (iv30d, rVol2y)" and that some tickers show impossible weighted-average relationships. The reason is now explicit: the `iv{T}` family is **pairwise bracket interpolation, tenor by tenor** — each tenor uses a different pair of expirations and there is no single fitted curve behind them. The sqrt-DTE 30d/inf blend is method **3**'s machinery (`orIvXern*`), not method 1's. Same explanation covers `SKILL.md`'s note that ivrank `iv` tracks `orIvXern20d` and not `exErnIv30d`: those are two different interpolation *methods*, not two windows.

### 2.13 `[blog-hvfcst]` How ORATS uses HV forecasts (14 Nov 2025)

Five fields: `orFcst20d` (20-day realized-vol forecast, **excluding earnings effects**), `orIvFcst20d` (forecast IV level in 20 trading days), `orFcstInf` (**"long-term mean reversion target volatility"**), `orHvXern20d` (20-day HV excluding earnings days), `fcstR2` (confidence, an R²).

**Thresholds — both now primary-sourced:**
- `iv30d / orFcst20d` **> 1.15** → options potentially overpriced, premium-selling opportunity
- `iv30d / orFcst20d` **< 0.85** → options potentially underpriced, premium-buying opportunity

**Confidence bands:** R² **> 0.5** high confidence; R² **< 0.3** lower confidence; R² **> 0.4** the minimum threshold for reliable forecasts **in backtesting**.

Forecast inputs listed: ex-earnings HV as a "cleaner baseline for normal market conditions"; IV-HV historical relationship analysis; **sector ETF and broad-market volatility signals**; earnings adjustments (`ieeEarnEffect`, `fcstErnEffct`, `impliedEarningsMove`). Access: `/datav2/hist/cores` and `/datav2/cores.summaries`.

No backtest results, no sample, no P&L. `[claimed]`.

> **Correction to the KB.** `sources/orats-skill-verification.md` claim 36 records the 1.15 threshold as sourced from a CLI openapi example and marks **0.85 as "unsourced"** (verdict PARTIAL). `[blog-hvfcst]` states both symmetrically. Move to CONFIRMED. Also note this page is dated **Nov 2025** — it is by far the most recent of the set and the only one that states the 0.4 backtesting floor the KB already uses.

### 2.14 `[blog-cheapiv]` Low IV30d scan (20 Aug 2023)

All **fourteen** filters, exactly:

| # | Filter | Meaning given |
|---|---|---|
| 1 | `iv30d / orHv90d < 0.9` | 30-day IV over 90-day historical intraday vol |
| 2 | `iv30d` ratio to Best ETF_C **< 1.68** | stock IV vs its sector-ETF component composite |
| 3 | `orFcst20d / exErnIv30d > 1` | forecast above ex-earnings IV |
| 4 | `stockPrice > 5` | |
| 5 | `confidence > 40` | confidence in the vol forecast from option-market metrics |
| 6 | `iv30d > 5` | |
| 7 | `ivPct1m < 66` | |
| 8 | `ivPct1y < 66` | |
| 9 | `etfIvHvXernRatio < 1` | stock's ex-earnings IV/HV ratio vs the ETF's |
| 10 | `exErnIv30d_ratioTo5dAvg < 1` | |
| 11 | `exErnIv30d_ratioTo20dAvg < 1` | |
| 12 | `exErnIv30d_ratioTo50dAvg < 1` | |
| 13 | `avgOptVolu20d > 500` | |
| 14 | `tkOver = 0` | excludes takeover situations |

Recommended expression: "Long straddles and strangles are good strategies" `[claimed]` — no results shown.

> **Correction to the KB.** `sources/research/orats-research-notes.md` §2 lists this scan but **omits filters 2, 6 and 14** (`iv30d` ratio to Best ETF_C < 1.68, `iv30d` > 5, `tkOver = 0`). `sources/orats/DASHBOARD_INDICATOR_CATALOG.md` §3 lists all fourteen indicator *names* correctly but no thresholds; the thresholds above are the blog's. The 1.68 constant in particular is not anywhere in the KB, and filter 14 is a survivorship/event filter whose omission would change any replication.

---

## 3. Field derivations — what ORATS actually says, field by field

Only ORATS's own statements from the pages in §1. "Not on these pages" means the desk's definition comes from elsewhere (docs.orats.io / the CLI bundle) and is *not corroborated here* — which is not the same as wrong.

| Field | ORATS's stated derivation | KB delta |
|---|---|---|
| `iv30d`, `iv60d`, `iv90d` (and the whole `iv{T}` family, T ∈ 10/20/30/60/90/180/365 d) | **Simple bracket interpolation**: the expirations immediately before and after the target maturity, weighted by day-distance to the target — the nearer expiry weighted more (30-day target from 26d and 33d: the 33d gets more weight, "3 days from target versus 4 days") `[blog-interp][univ-202]` | KB `methodology.md` §3 says these tenors are "independent points" from "a multi-pillar ATM curve" and cannot be reconstructed by sqrt-weighting. **The observation is right, the explanation is wrong** — they are independent because each tenor is its own two-expiry interpolation, not because a multi-pillar curve is fitted. Fix §3 |
| `exErnIv30d` (and `exErnIv{T}`) | Same bracket interpolation, but the earnings-attributable portion of IV is removed from whichever bracketing expiry spans an earnings date before weighting `[blog-interp][univ-202]` | KB correct; the *mechanism* (per-expiry subtraction before, not after, weighting) is new |
| `orIvXern20d`, `orIvXernInf`, `impliedEe` | **Term-structure method**: uses *all* expirations; minimizes deviation from a formulaic rational term structure anchored to a 30-calendar-day IV and a 2-year IV; the implied earnings effect is solved **simultaneously** with the curve `[blog-interp]` | New. Explains `orIvXern20d ≠ exErnIv30d` and the ivrank `iv` mismatch in `SKILL.md` |
| `atmIv` / `atmiv` | IV at 50 delta; the baseline of the three-parameter surface summary `[blog-surface]` | Consistent |
| `slope` | "the amount that implied volatility changes for every increase of **10 call delta points**"; estimated as a **best-fit line** over the 85→15 call-delta range, weighted toward 50 delta; the tangent at 50 delta `[blog-surface][univ-201]` | Consistent; delta range and weighting now primary-sourced (was UNVERIFIED) |
| `deriv` | "the rate at which the strike slope changes for every increase of 10 call delta points"; applied **after** the slope line, to minimize the error between the slope line and actual mid-market IVs `[blog-surface]` | Consistent; the "fitted second, as an error-minimizer" ordering is new and supports the KB's note that slope/deriv are fit *outputs*, not seeds |
| Strike IV from (atmIv, slope, deriv, delta) | `Atmiv*(1+(slope/1000+(deriv/1000*(delta*100-50)/2))*(delta*100-50))` — verbatim `[blog-fcst]`. Reproduces both published examples (31.688 at δ0.75; 31.15 at δ0.25 on the 90-DTE interpolated inputs) | Identical to `SKILL.md`. The "reliable 25–75 delta" qualifier is **still not sourced** — ORATS's own 25-delta example is at the edge of that band and works |
| Constant-maturity interpolation to a target DTE | 90-DTE = 30-day parameters at **81%** + infinite at **19%**, applied *separately* to IV, slope and deriv (→ 31.26, 1.19, 0.084) `[blog-fcst]` | KB gives 0.8139/0.1861 (the exact sqrt recomputation) and applies it only to IV. **New: the same weights are applied to slope and deriv too** — the desk can therefore build a full constant-maturity skew, not just an ATM level |
| `orFcst20d` | 20-business-day (~1 calendar month) forecast of **future statistical (realized) volatility**, from HV observations back to 2007 using "a **modified Parkinson method**" `[blog-fcst][univ-202]`; ex-earnings `[blog-hvfcst]`. Additional inputs: ex-earnings HV baseline, IV-HV historical relationships, **sector ETF and broad-market vol**, earnings adjustments `[blog-hvfcst]`. Weights unpublished | **Correction:** `sources/orats-skill-verification.md` claim 50 says "ORATS never says Parkinson" (verdict PARTIAL) and `methodology.md` §7 was rewritten to "modified OHLC intraday estimator". **Two ORATS pages say "modified Parkinson method" verbatim.** Note the split: the *HV field* (`orHv*`) is "modified open high low close" `[blog-hv]`; the *forecast* is "modified Parkinson" `[blog-fcst][univ-202]`. Both wordings are ORATS's; they attach to different objects |
| `orFcstInf` | **Contradictory across ORATS pages.** `[blog-fcst]`: "Infinite forecast of **implied** volatility … based on observations of summarized implied volatility." `[univ-202]`: "Infinite forecast of **statistical** volatility", derived from IV term-structure observations. `[blog-hvfcst]`: "long-term mean reversion target volatility" | KB (`methodology.md` §8, `fields.md`) says "infinite-horizon RV forecast (2y mean-reversion target)". Two of three ORATS pages agree the *inputs* are implied; only one calls the *output* implied. See §6 C1 — this is the single most consequential ambiguity in the set |
| `fcstR2` | R² for `orFcst20d` `[blog-fcst]`. Bands: > 0.5 high confidence, < 0.3 lower, > 0.4 minimum for reliable backtesting `[blog-hvfcst]` | Confirms KB thresholds from a primary source. Also confirms two siblings the KB records but does not explain: `fcstR2Imp` (accuracy of `orIvFcst20d`) and `impliedR2` (**the market's own IV as a predictor of future HV** — i.e. ORATS ships a per-name measure of how good the market's forecast is; the desk does not use this anywhere) |
| `contango` | "the slope of at-the-money **ex-earnings** IVs across shorter-term expirations (**under 45 days**)" `[univ-203]`. Positive = short-term IVs below long-term = normal; negative = backwardation `[univ-201][univ-203]` | Consistent with KB `methodology.md` §4. The "~72% of days since 2007" figure in the KB is **not** on any page in this set (it is from the separate contango blog) |
| Forward vol `fwd{far}_{near}` | Standard variance-additive forward volatility on the constant-maturity term structure; ORATS's worked example (20d 9.1%, 30d 9.6% → 10.5%) reproduces as √((30·9.6² − 20·9.1²)/10) = 10.53% `[univ-203]`. Five intervals published: 20→30, 30→60, 30→90, 60→90, 90→180 | **New:** the KB documents the *fields* but never states the formula or that it is calendar-day (not business-day) variance-weighted. Now verified numerically |
| Flat forward `ffwd*` / ratio `fbfwd*` | "A more complex calculation that ORATS uses to compute a ratio against standard forward volatility" — **the calculation is not published** `[univ-203]` | KB calls `ffwd*` "theoretical pricing" — that is an interpretation, not ORATS's words. The honest state is: undefined |
| Implied earnings effect (`impliedIee` / `ieeEarnEffect` / `impliedEe`) | Solved so the resulting **monthly IV term-structure relationships are "most rational"**, given accurate announcement dates and how many earnings fall in each expiration `[blog-xern][univ-202]`. In method 3 it is solved jointly with the term-structure fit `[blog-interp]`. Magnitude: front-month IV inflated "by as much as 50%" `[claimed]` | Consistent with KB. "Most rational" is never defined — the objective function is proprietary, so IEE is not independently reproducible |
| Implied earnings **move** | "the percentage move of the stock price implied by the at-the-money IV relationships" `[univ-202]`; LULU 10.93% vs a 12-period average absolute move of 11.698% `[blog-xern]` | Consistent with KB's IEE-vs-move distinction |
| SMV smoothing | 5 steps: clean quotes with a modified binomial engine + ORATS dividend feed → residual yield from put-call parity → non-arbitrageable curve through call/put **mid** IVs → historical blend when confidence is low → wing treatment for low-premium OTM `[blog-smv]`. Fit detail: best-fit slope line → deriv as error-minimizer → **cubic spline** with localized strike adjustments `[blog-surface]`; "bounded flexible spline bands", plus put-call-parity adjustment and removal of calendar and butterfly arbitrage `[univ-103]`. Delta range **85→15 call delta**, weighted toward 50 delta, OTM side favored (a 20-delta call outweighs the same-strike 80-delta put); theos inside the bid-ask **~99% of the time** `[blog-surface]` | Confirms three KB items previously flagged UNVERIFIED. **New:** the OTM weighting rule, the cubic-spline-after-quadratic ordering, and the explicit butterfly/calendar arbitrage removal |
| Pricing engine / day count | Binomial tree per Haug, *The Complete Guide to Option Pricing Formulas*; day fraction "starting at **95% at the open and 5% at the close**" `[blog-surface]` | **Entirely new to the KB.** Directly relevant to 0DTE Greeks and to `strikes.dte = calendar + 1` |
| Borrow / residual yield | A **residual yield rate** solved from put-call parity per expiration, to absorb hard-to-borrow costs and divergent dividend assumptions, and to align call and put IVs `[blog-smv][univ-103]`. HTB stocks carry a borrowing cost instead of interest income, and **longer-dated expirations typically show lower HTB rates than near-term** `[univ-103]` | Consistent with KB §9. **New:** the term structure of borrow (long-dated < near-term) — the KB has `borrow30` and `borrow2yr` as two numbers with no stated relationship; ORATS says the normal shape is `borrow2yr < borrow30` |
| Dividends | Wall Street Horizon; expected ex-dates + forecast amounts **2.67 years** forward; four file types with a status field (Estimated / Acknowledged / Acknowledged by some sources / Overridden); special dividends follow the OCC "12.5" rule; plus an in-house dividend consultant for special cases `[univ-204][univ-103]` | Confirms KB; the status vocabulary and OCC rule are new |
| Index `stockPrice` | Per-expiration **implied futures price** interpolated from put-call parity; ORATS warns index prices may differ from other vendors as a result `[univ-204]` | Confirms `SKILL.md` "Index quirks" from a primary source |
| `confidence` | Named as an indicator; used in the Low IV30d scan as `confidence > 40`; SMV falls back to historical data when confidence is low `[blog-smv][blog-cheapiv][univ-203]` | The KB's precise definition (fraction of the delta range with market coverage, 0–1 on monies; weighted across monthly IVs on cores/summaries) is **not on these pages**. Not contradicted, just uncorroborated |
| `ivPct1y`, `ivPct1m`, `ivRank1y` | Used but **never defined** on any page in this set — only "the current IV's ranking over the preceding 12 months. Lower percentile readings indicate undervaluation" `[univ-203]`, and the `< 66` scan thresholds `[blog-cheapiv]` | The rank-vs-percentile distinction the desk relies on (rank = range-based and spike-distorted; percentile = observation-count) is **not sourced here**. It stands on docs.orats.io only |
| `orHv{N}d` / `clsHv{N}d` | "a modified open high low close intraday volatility calculation"; **no formula published**; ORATS says they evaluated close-to-close, high-low, high-low-close and GARCH `[blog-hv]`. Advantage demonstrated by the 6 May 2010 flash crash: `or5dHv` 52.18% vs `cls5dHv` 25.18%, and the intraday method supports a 1-day HV where close-to-close cannot `[blog-c2c]` | Values confirmed; **citation in the KB is wrong** (§2.8). "Modified Parkinson" belongs to the *forecast*, not to `orHv` |

---

## 4. Predictive-indicator claims

Every predictive assertion ORATS makes across these pages. **None is accompanied by a sample, a period, a hit rate, or a P&L. All are `[claimed]`.**

| # | Signal | Exact claim | Statistics quoted | Sample / period | Status |
|---|---|---|---|---|---|
| P1 | Ex-earnings IV level | "IV is negatively correlated to stock performance, meaning that high IV is usually a bearish signal" `[univ-203]` | none | none | `[claimed]` |
| P2 | `exErnIv30d` vs sector component average (`XLK_C`) | Ratio **below its 10-day moving average** = bullish; IV is declining relative to comparable holdings `[univ-203]` | none | none | `[claimed]` |
| P3 | `exErnIv30d` vs forecast | "When the forecast exceeds current IV, the current level is considered undervalued" `[univ-203]`; operationalised as `iv30d/orFcst20d` < 0.85 buy / > 1.15 sell `[blog-hvfcst]` | thresholds 1.15 / 0.85; `fcstR2` bands 0.5 / 0.4 / 0.3 | none | `[claimed]` — thresholds stated, never validated |
| P4 | `exErnIv30d` vs 1-year percentile | Lower percentile = undervalued `[univ-203]`; scan uses `ivPct1m < 66` and `ivPct1y < 66` `[blog-cheapiv]` | 66 | none | `[claimed]` |
| P5 | Slope level vs recent | When slope rises above recent levels, "lower strike puts are more expensive and the higher strike calls are cheaper than usual" → skew overvalued → risk reversals; undervalued → collars `[univ-203]` | none | none | `[claimed]` — the mechanical reading is definitional; the *strategy* mapping is the claim |
| P6 | Slope vs component average (`IWM_C`) | Ratio **above its 10-day MA** = skew overvalued `[univ-203]` | none | none | `[claimed]` |
| P7 | Slope vs forecast | "When forecast falls below current slope, slope is overvalued" (`slopeFcst` and `slopeFcstInf` both published) `[univ-203]` | none | none | `[claimed]` |
| P8 | Slope percentile | Higher 1-year percentile = overvalued `[univ-203]` | none | none | `[claimed]` |
| P9 | Contango sign | "Contango is **positively related** to stock performance." Negative contango (backwardation) "can be a bad sign for the market" `[univ-203]` | none | none | `[claimed]` |
| P10 | Contango tenor choice | The sub-45-day term structure is the important one "because traders get more leverage using shorter term options" `[univ-203]` | 45 days | none | `[claimed]` — a rationale, not a result |
| P11 | Flat-forward / forward ratio | The ratio "has been found to be a good signal for foreshadowing movement in the underlying instrument" `[univ-203]` | Oct 2017 = lowest-volatility month at **5.4% realized volatility** and simultaneously the **high** of the forward ratio; **Feb 2018, Oct 2018 and Dec 2018** vol spikes were each "preceded by a drop in the forward ratio" | 4 months, 2017–2018, in-sample, no counts | `[claimed]` — 4 anecdotes; direction not even stated consistently (a *high* ratio coincides with calm, a *drop* precedes a spike) |
| P12 | Ratios among "other indicators" | Ratios between historical volatility, confidence, borrow rate and deriv "possess predictive value" `[univ-203]` | none | none | `[claimed]` — unfalsifiable as stated |
| P13 | Implied vs actual earnings move | Actual move outside the implied range → long straddles profitable; inside → short straddles `[univ-202]` | LULU implied 10.93% vs 12-period average absolute move 11.698% `[blog-xern]` | 1 ticker, 1 event | tautological ex-post; the *tradeable* form is whether implied systematically exceeds realized |
| P14 | Inter-earnings IV vs HV | Compare trailing-3-month HV to the upcoming quarter's IV to see "if the upcoming IV is overshooting the HV" `[univ-202]` | none | none | `[claimed]` |
| P15 | Low IV30d scan | The 14-filter scan finds undervalued IV; "Long straddles and strangles are good strategies" `[blog-cheapiv]` | 14 thresholds (§2.14) | none | `[claimed]` |
| P16 | SMV theo vs market | Theoretical values compared against the bid-ask identify over/underpriced options `[univ-103]`; theos land inside the bid-ask ~99% of the time `[blog-surface]` | ~99% | none | The 99% figure is a *fit-quality* statistic, and it cuts against P16: if theo is inside the spread 99% of the time, single-contract mispricing signals are rare by construction |

**Cross-claim tension worth recording:** P1 (high IV → bearish) is a *level* signal; P3 (IV vs forecast) is a *relative-value* signal. They can point opposite ways on the same name, and ORATS never says which wins. The desk's Natenberg doctrine already settles this (level is a prior, ratio is the gate) — but note that ORATS itself publishes the level claim as a predictive indicator.

---

## 5. Applicability to desk artifacts

**`docs/REGIME_PLAYBOOK.md` §1b — the `iv30d/orFcst20d` gate.**
Both thresholds (1.15 / 0.85) are now primary-sourced to `[blog-hvfcst]`, symmetrically stated, together with the `fcstR2` > 0.4 backtesting floor the playbook already uses. Upgrade the citation from "[ORATS skill]" to `[blog-hvfcst]`.
The **circularity caveat gets stronger, not weaker.** The playbook records that `orFcst20d` "already blends IV–HV relationships and sector vol into the realized forecast." `[blog-hvfcst]` confirms exactly that list. But `[blog-fcst]` adds the harder problem: `orFcstInf` — the long-horizon anchor the 20-day forecast mean-reverts toward — is described by ORATS as derived from **summarized implied volatility observations**. If the anchor is implied-derived, then `iv30d/orFcst20d` contains implied on both sides of the ratio at the long end, and `orHv20d/orFcstInf` (playbook reading 2) is *not* Natenberg's "recent HV versus its long-term mean" at all. Keep `iv30d/orHv20d` beside the gate as the playbook already instructs, and add `orHv20d/orHv252d` as the implied-free version of reading 2.

**`research/S1-surface-compression/`.**
S1 uses `orFcst20d/exErnIv30d` (cheap leg), `orHv5d/orHv90d` (coil), `slopepctile`, `contango`, `ivPct1y`. Three consequences:
1. S1 §7's kill condition — "if the joint effect survives with `orFcst20d` but not with the cheap-pure-HV control, the cheap leg is an ORATS construction artifact" — is now **more likely to bite**, because the implied contamination reaches the infinite anchor as well as the 20-day forecast. The Amendment-1 K1 arm (the pure-HV forecast F = 0.30·hv_10d + 0.35·hv_20d + 0.20·hv_60d + 0.15·hv_252d) should be read as the **primary** arm and the `orFcst20d` version as the vendor comparison, not the reverse.
2. The `exErnIv30d` leg is a **two-expiry bracket interpolation with per-expiry earnings subtraction** `[blog-interp]`, not a fitted curve. Where an event date sits near a bracketing expiry boundary, `exErnIv30d` can jump for purely mechanical reasons as the bracket rolls. That is a plausible source of spurious events in the cheap leg and should be checked at the bracket-roll dates.
3. S1's `contango` feature is defined on **sub-45-day** expirations only `[univ-203]`, so it is not comparable to the lake's `term_slope_30_90` used in Amendment 1. Note the substitution explicitly.

**`research/S2-gex-proxy-regime/RESULTS.md`.**
S2 measures 5-day realized/implied at **0.92 in negative gamma vs 0.70 in positive gamma**, and shows the split survives inside every IV quintile. ORATS's P11 (flat-forward/forward ratio "foreshadows movement") is a competing claim about the same object — forward realized movement — from a cheaper, chain-only input with no OI reconstruction. ORATS supports it with four in-sample months (Oct 2017, Feb/Oct/Dec 2018); S2 supports its label with 2,434 days and an episode-by-episode breakdown. **The right use of P11 is as a challenger feature inside the S2 framework, not as an independent signal** — see H4. Note also that S2's headline (realized/implied ≈ 0.70 in the benign regime) is itself an unconditional statement that ORATS's whole `iv30d/orFcst20d` > 1.15 gate is trying to time; a gate that fires on 1.15 in a world where the base rate is 0.70 is selecting *within* a persistently rich market, not identifying richness per se.

**Natenberg doctrine (`domains/options-pricing-greeks/books/natenberg-part3-ch12-14.md`).**
The doctrine — vol is priced implied-vs-forecast, never level — is confirmed as ORATS's own framing: `[univ-203]` P3 states the forecast comparison as the valuation test, and `[blog-hvfcst]` gives it thresholds. The Ch.14 mapping already in the KB ("`orFcst20d` = his horizon-matched forecast; `orFcstInf` = his long-term mean") needs one amendment: **Natenberg's long-term mean is a historical construct, ORATS's `orFcstInf` is described as implied-derived.** So ORATS's package is Natenberg's forecast *with the 25–75% implied blend applied at both the window level and the anchor level, weights unpublished at both.* The doctrine's own remedy applies — Natenberg says the blend weight should be chosen by the trader's confidence in the historical forecast, which is impossible when the weight is hidden. Recommendation for the playbook: keep the ORATS gate as the *operational* trigger, and carry the implied-free ladder (`orHv5d/10d/20d/60d/252d`, weighted to the option's life, shrunk to `orHv252d`) as the *doctrinal* forecast whenever the two disagree by more than the 0.15 band.

---

## 6. Contradictions

**C1 — `orFcstInf`: implied or statistical? (ORATS vs ORATS vs the KB.)**
`[blog-fcst]`: "Infinite forecast of **implied** volatility … based on observations of summarized implied volatility."
`[univ-202]`: "Infinite forecast of **statistical** volatility", derived from IV term-structure observations.
`[blog-hvfcst]`: "long-term mean reversion target volatility."
KB (`methodology.md` §8, `fields.md`): "infinite-horizon RV forecast (2y mean-reversion target)."
All four agree the *inputs* are the implied term structure. They disagree on what the *output* is. This is not cosmetic: it decides whether `orHv20d/orFcstInf` (REGIME_PLAYBOOK §1b reading 2) is an HV-vs-mean reading or a realized-vs-implied reading. **Resolvable empirically:** regress `orFcstInf(t)` on `iv1yr(t)` and on `orHv252d(t)` across a panel; if it tracks `iv1yr` it is an implied object. Until then the playbook should not call it "the long-term mean".

**C2 — Which bracketing expiry gets the weight.**
`[univ-202]`: for a 30-day target from 26d and 33d, "the 33 day receives greater weighting (3 days from target versus 4 days)."
`[blog-interp]` as fetched: "weighting the 26-day more heavily since it's 4 days away versus 3 days for the 33-day."
These are opposite. **Inverse-distance weighting makes `[univ-202]` correct** (the nearer expiry, 3 days away, gets more weight); `[blog-interp]`'s sentence is internally inconsistent (it cites the distances that support the opposite conclusion). Treat `[univ-202]` as authoritative and flag `[blog-interp]`'s wording as an error on ORATS's page. Matters for anyone replicating `iv30d`.

**C3 — LULU's no-earnings-effect expiry: 8/24 or 8/25/2018?**
`[univ-202]` says 8/24/2018; `[blog-xern]` says 8/25/2018. The August 2018 monthly expiration was Friday **8/24**. Cosmetic, but it means the two pages were written from the same study with one transcription error, so neither is an independent confirmation of the other.

**C4 — "Modified Parkinson" vs "modified open high low close".**
`[blog-fcst]` and `[univ-202]` both say the *forecast* uses "a modified Parkinson method". `[blog-hv]` says the *HV field* is "a modified open high low close intraday volatility calculation" and never says Parkinson. **These are not actually in conflict** — they describe different objects — but `sources/orats-skill-verification.md` claim 50 ("ORATS never says Parkinson", PARTIAL) and the resulting rewrite of `methodology.md` §7 treated them as one object and concluded ORATS never uses the word. That conclusion is wrong; the fix is to attach each wording to its own field.

**C5 — The Low IV30d scan, KB vs source.**
`sources/research/orats-research-notes.md` §2 lists 9 of the 14 filters and omits `iv30d` ratio to Best ETF_C < 1.68, `iv30d > 5`, and `tkOver = 0`. Not a contradiction, an incompleteness — but the 1.68 constant is unrecoverable from the KB and `tkOver = 0` is a survivorship filter whose absence changes replication.

**C6 — Flash-crash figures attributed to the wrong article.**
`methodology.md` §7 and `orats-skill-verification.md` claim 51 place 52.18%/25.18% on `[blog-hv]`. They are on `[blog-c2c]` (`blog.orats.com`, a different host). Values correct, citation wrong.

**C7 — Intraday start date, stated twice on one page.**
`[univ-204]` gives the 1-minute S3/API history as **August 2020** and the hard-drive 1-minute range as **October 2020**, within the same lesson. `[univ-202]` says August 2020. The research notes flagged this as [UNVERIFIED]; it now appears to be a genuine product-vs-feed distinction rather than a typo, but ORATS never reconciles it.

**C8 — Two conflicting readings of the ~99% statistic.**
`[univ-103]` presents theo-vs-market comparison as the way to find over/underpriced options; `[blog-surface]` reports that SMV theos are inside the bid-ask ~99% of the time. If theo is inside the spread essentially always, then "overpriced/underpriced" can only mean *relative to the smoothed surface*, not relative to a tradeable dislocation. The desk should read every ORATS "mispricing" signal as a surface-relative residual, not an arbitrage.

---

## 7. Testable hypotheses

Style per `research/S1b-squeeze-fire/HYPOTHESIS.md`. Each is event-defined with an explicit null, a horizon, a control and a kill condition. None is registered — these are candidates for the ledger.

### H-U1 — Is `orFcstInf` an implied object? (resolves C1; blocks the playbook's reading 2)
- **Event:** every (ticker, day) in the liquid universe with non-null `orFcstInf`, `iv1yr`, `orHv252d`, `orIvXernInf`.
- **Test:** panel regression of `orFcstInf(t)` on `iv1yr(t)` and `orHv252d(t)` with ticker fixed effects; and the lead-lag cross-correlation of Δ`orFcstInf` against Δ`iv1yr` and Δ`orHv252d` at lags −5…+5 days.
- **Null H₀:** `orFcstInf` loads no more on `iv1yr` than on `orHv252d` (equal standardized betas, and no faster response to implied shocks than to realized shocks).
- **Decision:** if β(implied) > 2·β(realized) and Δ`orFcstInf` responds to implied shocks within 1 day but to realized shocks only over 20+, `orFcstInf` is an implied construct → strike "long-term mean" from REGIME_PLAYBOOK §1b reading 2 and substitute `orHv252d`.
- **Kills it:** loadings roughly equal, or `orFcstInf` is nearly constant per name (in which case it is a fitted asymptote and neither reading applies).

### H-U2 — Does the IV-vs-forecast gate beat the implied-free forecast? (the circularity test, promoted from S1 §7)
- **Event:** daily, liquid universe, `wksNextErn > 3`, `avgOptVolu20d > 5000`, `fcstR2 > 0.4`. Two signals computed the same day: **A** = `iv30d/orFcst20d` < 0.85 (buy) or > 1.15 (sell); **B** = `iv30d/F` on the same thresholds, F = the implied-free Natenberg ladder (0.30·orHv10d + 0.35·orHv20d + 0.20·orHv60d + 0.15·orHv252d).
- **Outcome:** realized/implied over the next 20 trading days = `orHv20d(t+20) / exErnIv30d(t)`; and the P&L of a delta-hedged 30-DTE ATM straddle held 20 days, entered at 3:46 PM with ORATS's own 75%-of-spread single-leg slippage convention.
- **Null H₀:** signal A's mean outcome equals signal B's, i.e. the vendor forecast adds nothing over the implied-free ladder (block bootstrap, block = 20 days, CI on the *difference* containing 0).
- **Decision:** if A ≈ B, the gate is a repackaged HV ladder and the playbook should carry B (transparent, reproducible, no vendor dependency). If A ≫ B, ORATS's implied blend is adding real information and the circularity caveat can be downgraded to a footnote. If **A < B**, the implied contamination is actively hurting and the gate should be replaced.
- **Kills it:** `fcstR2 > 0.4` leaves too few names for a per-year read; or both signals fail to separate from the unconditional base rate (S2's 0.70), in which case neither forecast is informative and the finding is about the gate's existence, not its construction.

### H-U3 — Contango sign as a directional signal (P9)
- **Event:** daily, per name and for SPY/QQQ/IWM separately: `contango` crosses from ≥ 0 to < 0 (entry into backwardation), and the mirror crossing. One event per name per 20 days.
- **Outcome:** market-adjusted return over 5, 10 and 20 trading days (cross-sectional median of the same-day universe subtracted, per S1b §4a); and forward realized vol `orHv10d(t+10)/exErnIv30d(t)`.
- **Null H₀:** median 10-day market-adjusted return after a backwardation entry is 0, and is no different from the median after a contango entry.
- **Prior from ORATS:** P9 says contango is positively related to stock performance, so backwardation entries should be negative.
- **Controls:** all universe-days; days already in backwardation (level, not crossing) — this separates the *state* claim from the *transition* claim; and the same test conditioned on the S2 gamma label, since backwardation and negative gamma are likely to co-occur.
- **Kills it:** the effect vanishes after conditioning on the S2 gamma regime (then contango is a noisy gamma proxy, not an independent signal); or it exists only in 2008/2020; or it exists at the index level but not cross-sectionally (then it is one macro time series, n≈a few dozen episodes, not 1,500 names).

### H-U4 — Flat-forward / forward ratio as a vol-spike precursor (P11, against the S2 benchmark)
- **Event:** SPY (and SPX complex), daily. `fbfexErn30_20` (ex-earnings flat/forward ratio) drops below its own trailing-252-day 10th percentile, having been above the 50th within the prior 10 days. ORATS's own anecdotes are index-level, so the primary test is index-level; a cross-sectional version runs as a secondary arm.
- **Outcome:** (a) P(a ≥ 2σ single-day move in the next 20 trading days) vs the unconditional base rate; (b) `orHv20d(t+20)/orHv20d(t)`; (c) 20-day change in VIX.
- **Null H₀:** P(vol spike | ratio drop) = unconditional P(vol spike), and the 20-day HV expansion ratio has the same distribution as on all other days.
- **Explicit benchmark:** the same three outcomes conditioned on the **S2 negative-gamma label**, and on both together. The question that matters for the desk is not whether the ratio has *any* information but whether it has information **beyond** the gamma label that S2 already validated 19 years deep.
- **Sample discipline:** ORATS's evidence is four months in 2017–2018. Run 2007→2026, report per-year, and treat 2017–2018 as in-sample for ORATS — the out-of-sample verdict is everything outside it.
- **Kills it:** the effect is confined to 2017–2018; or it disappears once the gamma label is included; or the ratio's own definition proves unrecoverable (`ffwd*` is unpublished, per §3 — so a failure here may be a data-definition failure, not a signal failure, and must be reported as such).

### H-U5 — Skew valuation: does `slope` vs `slopeFcst` predict skew, or price? (P5–P8)
- **Event:** daily, liquid universe, `wksNextErn > 3`. Rich-skew event = `slope/slopeFcst` in the top cross-sectional decile **and** `slopepctile` > 80; cheap-skew event = bottom decile and `slopepctile` < 20. One event per name per 20 days.
- **Outcome (two separate claims, tested separately):**
  (a) *Skew mean-reversion* — `slope(t+20) − slope(t)`, i.e. does rich skew actually flatten?
  (b) *Trade P&L* — a 20-day, delta-hedged 25-delta risk reversal (short put / long call) on rich-skew events and a collar on cheap-skew events, ORATS slippage convention, entered at 3:46 PM.
- **Null H₀:** (a) E[Δslope] = 0 for both event legs; (b) the risk-reversal P&L is 0 net of costs and no better than the same structure entered on random days matched on `iv30d` and sector.
- **Why both:** ORATS's claim P5–P8 is about *valuation* (skew is over/undervalued), but the strategy mapping (risk reversals / collars) only pays if the mean-reversion in (a) is large enough to survive the delta-hedging path and the spread. A signal can pass (a) and fail (b); only (b) is tradeable.
- **Controls:** rich-skew events split by the S2 gamma regime (put skew steepens in negative gamma — the two conditions are entangled); and the `slopeFcst`-free version using only `slopepctile`, to test whether ORATS's skew *forecast* adds anything over the raw percentile (the same circularity question as H-U2, on the skew axis).
- **Kills it:** (a) reverts but (b) does not clear costs; or the `slopeFcst` arm matches the percentile-only arm (the forecast is decoration); or all of the effect sits in the 20% of names with the widest markets, where `mwAdj30` says the P&L is unrealizable.

### H-U6 — Is the earnings-effect solve exploitable, or self-consistent? (P13, P14)
- **Event:** every scheduled earnings announcement in the liquid universe, 2007→2026, with `impliedEarningsMove` available at T−1 (close before the announcement) and the realized move computable at T+1. Exclude names where the announcement time is `2359` (undisclosed) per `SKILL.md` gotcha 3.
- **Outcome:** the ratio realized |move| / `impliedEarningsMove`, and the P&L of a T−1-to-T+1 short ATM straddle at ORATS's slippage convention.
- **Null H₀:** median realized/implied = 1 (the implied move is unbiased), and the short-straddle P&L is 0.
- **Conditioning variables, all from these pages:** `fcstErnEffct/impliedIee` (ORATS's own forecast-vs-market earnings-effect ratio, the "Bullish Upcoming Earnings" scan's key field), `absAvgErnMv/impliedEarningsMove` (the LULU comparison generalized: 11.698% history vs 10.93% implied — ORATS's own worked example is a case where **history exceeds implied**, i.e. the straddle looked *cheap*), and the inter-earnings IV/HV overshoot of P14.
- **Decision:** if median realized/implied < 1 with a CI excluding 1, the earnings straddle is systematically rich and `fcstErnEffct/impliedIee` should be a live desk field; the size of the effect sets whether it survives the earnings-week spread widening.
- **Kills it:** the effect is entirely in sub-$10 or sub-500-contract names; or it disappears after 2019 (crowding); or `impliedEarningsMove` proves to be a transformation of the same term-structure solve that produces `impliedIee`, making the ratio internally circular in the same way C1 makes the vol gate circular — check by regressing one on the other before trusting any conditional result.

---

## 8. What these pages do **not** answer

Recorded so the desk stops looking: the flat-forward calculation (`ffwd*`) is never defined; the "most rational term structure" objective function behind IEE and `orIvXern*` is never given; the weights inside `orFcst20d` are never given; `confidence`, `ivPct*` and `ivRank*` have no formulas on any page in this set; the `orHv` estimator has no formula anywhere (only that it is "modified OHLC" and that they rejected close-to-close, high-low, high-low-close and GARCH); and there is not one out-of-sample statistic, hit rate, or P&L for any predictive claim in §4.
