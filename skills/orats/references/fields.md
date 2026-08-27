# ORATS API Field Reference

Per-endpoint field definitions (camelCase keys match API response). Units per SKILL.md.

---

## Strikes Chain

Paired call/put per strike. Schema by endpoint:
- `live-strikes`/`-monthly`: StrikeChain (all below).
- `hist-eod-strikes`/`-options`: HistStrikeChain — StrikeChain MINUS `{call,put}SmvVol`.
- `hist-intraday-strikes-chain`/`-option`: StrikeChain + `tickerId`, `monthId`, `snapShotEstTime`, `snapShotDate`.

| Field | Type | Description |
|-------|------|-------------|
| ticker, tradeDate, expirDate | string | Underlying + dates (YYYY-MM-DD). |
| dte | integer | Days to expiration. |
| strike | number | Option strike. |
| stockPrice, spotPrice | number | Stock / cash-index spot (≈ equal on equities/ETFs). stockPrice via parity initially, exact after ~15 min. |
| {call,put}{Volume,OpenInterest,BidSize,AskSize} | integer | Side-scoped volume, OI, bid/ask sizes. |
| {call,put}{BidPrice,AskPrice} | number | Side-scoped bid/ask market price. |
| {call,put}Value | number | Side-scoped theo from smvVol. |
| {call,put}{BidIv,MidIv,AskIv} | number | Side-scoped raw IV at bid/mid/ask. |
| smvVol | number | ORATS final smoothed IV (one per strike). |
| {call,put}SmvVol | number | SMV residual-rate adjustment (live + intraday only). |
| extSmvVol, ext{Call,Put}Value | number | Smoothed IV + theos from forecast surface. |
| residualRate | number | Implied rate residual from parity. |
| delta, gamma, theta, vega, rho, phi | number | Standard Greeks; phi = dividend sensitivity. |
| driftlessTheta | number | Theta minus underlying drift. |
| quoteDate | string | Market quote ISO timestamp. |
| snapShotEstTime, snapShotDate | string | Snapshot HHMM + ISO — intraday only. |
| expiryTod | string | "am" or "pm". |
| updatedAt | string | Update timestamp. |

---

## Strikes Options (live-strikes-options only)

Single-leg option keyed by OCC symbol. Same fields as Strikes Chain minus the `{call,put}*` prefix, plus: `optionSymbol` (OCC), `optionType` ("Put"/"Call"), `optValue`/`optSmvVol`/`extOptValue` (un-prefixed theos). `hist-eod-strikes-options`/`hist-intraday-strikes-option` return chain schemas instead.

---

## Monies Implied

Per-expiration IV surface. Endpoints:
- `live-monies-implied`: MoniesImplied
- `hist-eod-monies-implied`: HistMoniesImplied
- `hist-intraday-monies-implied`: IntraMoniesImplied — adds `tickerId`, `monthId`, `dte`, `dtePct`, `snapShotEstTime`, `snapShotDate`

| Field | Type | Description |
|-------|------|-------------|
| ticker, tradeDate, expirDate | string | Underlying + dates (YYYY-MM-DD). |
| stockPrice, spotPrice | number | Stock / cash-index spot. |
| riskFreeRate, yieldRate | number | Continuous risk-free rate + dividend yield (discrete-div NPV). |
| residualYieldRate, residualRateSlp, residualR2 | number | Residual yield at 50 delta + regression slope + R². |
| confidence | number | Fraction of delta range w/ market coverage (0–1). |
| mwVol | number | ATM-weighted market width in IV terms. |
| vol0..vol100 (21 fields, 5-delta steps) | number | Per-call-delta seed IV (vol50 = ATM; D-delta PUT = vol(100−D·100)). |
| typeFlag | integer | Settlement style: 0 = equity/ETF (American), 2 = cash-settled index (European). |
| atmiv | number | ATM IV for this expiry. |
| slope | number | Skew slope (tangent at 50 delta). |
| deriv | number | Skew curvature (rate of slope change per 10 delta points). |
| fit | number | Curve-fit residual (small values near 0; sentinel `1e9` for non-convergence). **Not an IV** despite upstream label. |
| calVol, unadjVol | number | Smoothed ATM term-structure IV; `unadjVol` excludes earnings. |
| earnEffect | number | Market implied earnings effect. |
| quoteDate, updatedAt | string | Quote + update timestamps. |
| snapShotEstTime, snapShotDate | string | Snapshot HHMM + ISO — intraday only. |
| expiryTod | string | "am" or "pm". |

---

## Monies Forecast

`live-monies-forecast`, `hist-eod-monies-forecast`. Subset of Monies Implied: `ticker`, `tradeDate`, `expirDate`, `stockPrice`, `riskFreeRate`, `vol0..vol100`, `quoteDate`, `updatedAt`, `expiryTod` (live only). No `atmiv` — use `vol50`.

---

## Summaries

Cross-expiration metrics per ticker. `live-summaries`, `hist-eod-summaries`; intraday adds `snapShotEstTime`/`snapShotDate`.

| Field | Type | Description |
|-------|------|-------------|
| ticker, tradeDate | string | Underlying + trade date (YYYY-MM-DD). |
| stockPrice | number | Stock price. |
| annActDiv, annIdiv | number | Annual actual / implied dividend (parity). |
| nextDiv, impliedNextDiv | number | Next actual / implied dividend. |
| borrow30, borrow2y | number | Implied HTB rate at 30d / 2y. |
| riskFree30, riskFree2y | number | Risk-free rate at 30d / 2y. |
| confidence | number | Weighted confidence from monthly IVs. |
| ieeEarnEffect | number | Implied earnings effect (percentage). |
| impliedMove | number | Term-structure implied % stock move (= cores `impErnMv` after unit scaling). |
| impliedEarningsMove | number | Front-month implied earnings % (distinct from impliedMove). Null on `live-summaries` for no-earnings tickers; 0 elsewhere. |
| rip | number | Dollar options threshold for delta calcs. |
| skewing | number | 30d − 2y vol adjusted. |
| contango | number | Short-term contango of ATM ex-earnings IVs. |
| totalErrorConf | number | Weighted squared error × confidence. |
| mwAdj30, mwAdj2y | number | Market width at 30d / 2y. |
| rVol30, rVol2y | number | Interpolated 30d / 2y IV. |
| rSlp30, rSlp2y | number | 30d / 2y skew slope. |
| rDrv30, rDrv2y | number | 30d / 2y curvature (derivative). |
| iv{T} / exErnIv{T} | number | T-cal-day interpolated IV; `exErn*` removes earnings. T ∈ {10d,20d,30d,60d,90d,6m,1y}. 14 fields. |
| dlt{D}Iv{T} / exErnDlt{D}Iv{T} | number | Per-delta IV (decimal). D ∈ {5,25,75,95}, T as above. 56 fields. Ex: `exErnDlt25Iv90d` = 90d 25-delta IV ex-earnings. |
| fwd{A}_{B}, fexErn, ffwd, ffexErn, fbfwd, fbfexErn | number | Forward-vol ladder A→B ∈ {30_20,60_30,90_60,180_90,90_30}. 30 fields. `fwd`=forward, `fexErn`=ex-earn, `ff*`=flat forward, `fbf*`=flat/forward ratio. |
| quoteDate | string | Quote timestamp — live/intraday only (hist-eod-summaries does not return it). |
| updatedAt | string | Update timestamp. |
| snapShotEstTime, snapShotDate | string | Intraday only. |

---

## Cores

Comprehensive per-ticker analytics. `delayed-cores`, `hist-eod-cores`. Run `--list-fields true` to verify current set.

> **Naming:** Cores = `iv1yr`/`exErnIv1yr`/`borrow2yr` (trailing `r`); Summaries drops it. `dlt*Iv*` use `1y` on both. Aliases bidirectional — SKILL.md.

| Field | Type | Description |
|-------|------|-------------|
| ticker, tradeDate | string | Underlying + trade date (YYYY-MM-DD). |
| assetType | integer | See methodology §12. |
| priorCls, pxCls | number | Prior trading day close (lags 1 day, NOT today's snap). |
| pxAtmIv | number | Stock price at 3:46 PM ET snapshot. Matches live-summaries.stockPrice near close. |
| mktCap | number | Market cap (000s). **hist-eod-cores encoding changed 2026-03-11: prior dates are in millions (×1e6), newer dates match delayed-cores thousands (×1e3) — cross-check when spanning that date.** |
| sector, sectorName | string | Sector (via CUSIP) + short name. |
| cVolu, pVolu, stkVolu | integer | Today's call / put option / stock volume. |
| cOi, pOi, oi | integer | Call / put / total OI. |
| avgOptVolu20d | number | 20-day avg total options volume. |
| orFcst20d, orIvFcst20d | number | 20-day realized-vol / IV forecast, ex-earnings. |
| orFcstInf | number | Infinite-horizon RV forecast (mean-reversion target). No `orIvFcstInf`. |
| orIvXern20d, orIvXernInf | number | 20-day / infinite-horizon ex-earnings IV. |
| iv200Ma | number | 200-day MA of `orIvXern20d`. |
| atmIv{M}, atmFitIv{M}, atmFcstIv{M}, dtEx{M} | number/int | ATM IV (market/fit/forecast) + DTE for monthly M ∈ {M1..M4}. M1 = front. |
| iRate5wk, iRateLt | number | Short / long treasury risk-free rate. |
| px1kGam | number | Cost of 1000 gamma/day for 30-day options. |
| volOfVol, volOfIvol | number | Annualized stdev of daily realized HV / ex-earnings 30-day IV. |
| slope, slopeInf | number | Skew slope at 30d / 2y. |
| slopeFcst, slopeFcstInf, fcstSlope | number | Forecast slope 30d/2y; `fcstSlope` ≡ `slopeFcst`. |
| deriv, derivInf, derivFcst, derivFcstInf | number | Skew curvature (current / forecast) at 30d / 2y. |
| mktWidthVol, mktWidthVolInf | number | Market width in IV points at 30d / 2y. |
| nextErnTod | integer | Time-of-day: 900=pre-open, 1200=midday, 1630=post-close, 2359=undisclosed (ETFs/indices, OR equities w/ TBD time — cross-check `hist-eod-earnings`). |
| ernMnth | integer | Month (1–12) of next earnings. Legacy; prefer `wksNextErn`. |
| rip | number | Dollar options threshold — excludes cheap options from delta-weighted calcs. NOT a floor-trader signal. |
| (deprecated fields) | mixed | Always 0/null/empty — see SKILL.md "Dead fields on cores". |
| fcstR2, fcstR2Imp, impliedR2 | number | Goodness-of-fit: RV forecast / IV forecast / 30-day IV regression. |
| orHv{N}d, clsHv{N}d, orHvXern{N}d, clsHvXern{N}d | number | HV lookbacks N ∈ {5,10,20,60,90,120,252,500,1000} + `orHv1d`. `orHv`=intraday modified-Parkinson, `clsHv`=close-to-close, `Xern` excludes earnings day + day after. 37 fields. |
| iv{T} / exErnIv{T} | number | Same 14 Summaries fields (cores uses `1yr`, summaries `1y`; aliased). |
| clsPx{P} / stkPxChng{P} | number | Prior-period close + % change. P ∈ {1w=5td, 1m=21td, 6m=126td, 1y=252td}. (1w variant is `stkPxChng1wk`.) |
| divFreq | integer | Dividend frequency. Encoding DIFFERS across endpoints: `delayed-cores` = days-between (quarterly=91, monthly=30); `hist-eod-cores` = payments-per-year integer (quarterly=4, monthly=12); `hist-eod-divs` = payments-per-year string ("4"/"12"). |
| divYield | number | Annualized dividend / stock price. |
| divDate, divAmt | string/number | Next dividend date / amount. |
| nextDiv, impliedNextDiv | number | Next actual / implied dividend. |
| annActDiv, annIdiv | number | Annual actual / implied dividend. |
| borrow30, borrow2yr | number | Implied HTB rate at 30d / 2y. |
| ernDate{K}, ernMv{K}, ernStraPct{K}, ernEffct{K} | mixed | Historical earnings K ∈ {1..12} quarters (K=1 most recent). `ernDate`=date, `ernMv`=%move, `ernStraPct`=straddle%stock, `ernEffct`=earnings effect (IV adder). 48 fields. |
| lastErn, lastErnTod | string/int | Last earnings date + time (Before=2, After=3, During=4, Unknown=1). |
| wksNextErn | integer | Weeks until next earnings. |
| absAvgErnMv, ernMvStdv | number | Mean / stdev of last 12 abs earnings moves. |
| impliedIee, impliedEe | number | Market implied earnings effect (IEE). `impliedEe` = legacy duplicate. |
| impErnMv, impMth2ErnMv | number | Term-structure implied stock move from earnings. "2nd month" label misleading. |
| fcstErnEffct | number | ORATS forecasted earnings effect. |
| tkOver | integer | 0=normal, 1=takeover/rumored (filter when scanning). |
| fairVol90d, fairXieeVol90d, fairMth2XieeVol90d | number | Front-month total IV / ex-earn IV+solved EE / 30d ex-earn IV+adder. |
| impErnMv90d, impErnMvMth290d | number | IV adder on front / 2nd earnings month (NOT a move — IV points). |
| dlt{D}Iv{T} / exErnDlt{D}Iv{T} | number | Per-delta IV (pct-points on cores). 56 fields — see Summaries. |
| fwd{A}_{B}, fexErn, ffwd, ffexErn, fbfwd, fbfexErn | number | Forward-vol ladder (30 fields) — see Summaries. |
| straPx{M}, fcstStraPx{M} | number | Straddle market price + ORATS forecast theo, M ∈ {M1, M2}. |
| smoothStraPxM1, smoothStrPxM2 | number | Smooth theo straddle; M2 missing 'a' (typo). |
| loStrike{M}, hiStrike{M} | number | Straddle/strangle low/high strikes, M ∈ {M1, M2}. |
| correlSpy{W}, correlEtf{W} | number | Ex-earnings IV corr w/ SPY / sector ETF, W ∈ {1m, 1y}. |
| beta{W} | number | Price beta w/ SPY, W ∈ {1m (30d), 1y (365d)}. |
| ivPctile1m, ivPctile1y | number | orIvXern percentile vs 1m / 1y range. |
| ivPctileSpy, ivPctileEtf | number | (orIvXern / SPY) and (orIvXern / ETF) 1y percentile. |
| ivStdvMean, ivStdv1y | number | orIvXern stdevs-from-mean + year stdev. |
| ivSpyRatio{S}, ivEtfRatio{S}, ivHvXernRatio{S}, etfIvHvXernRatio{S} | number | IV ratio + rolling stats. `ivSpyRatio`: {'', Avg1m, Avg1y, Stdv1y}. `ivEtfRatio`: {'', Avg1m, Avg1y} + oddball `ivEtFratioStdv1y` (capital F). Both `*HvXernRatio`: {'', 1m, 1y, Stdv1y} (no Avg). |
| slopepctile | number | 1y slope percentile. |
| slopeavg1m, slopeavg1y, slopeStdv1y | number | Slope 1m/1y avg + year stdev. |
| etfSlopeRatio{S} | number | Slope / ETF slope + rolling stats. S ∈ {'', Avg1m, Avg1y, AvgStdv1y}. |
| contango | number | Short-term contango of ATM ex-earnings IVs. |
| error, confidence | number | Total weighted squared error × confidence; total weighted confidence. |
| etfIncl, bestEtf | string | ETFs containing symbol (`etfIncl` always empty — dead); closest SPDR sector ETF (e.g., XLK, XLV); docs: "default to SPY or RUT if none" — `"N/A"` observed on some ETFs/indices. |
| impliedEarningsMove | number | Front-month implied earnings %. |
| updatedAt | string | Update timestamp. |

---

## IV Rank

`delayed-ivrank`, `hist-eod-ivrank`.

| Field | Type | Description |
|-------|------|-------------|
| ticker, tradeDate | string | Underlying + trade date. |
| iv | number | 30-day interpolated IV; tracks `cores.orIvXern20d` (NOT `exErnIv30d`). Typically within ~0.5 pts; may diverge 2+ pts on earnings-adjacent names (different snapshot windows). |
| ivRank1m, ivRank1y | number | (current − min) / (max − min) over 1m / 1y. |
| ivPct1m, ivPct1y | number | Percentile of IV vs past 1m / 1y observations. |
| updatedAt | string | Update timestamp. |

---

## Historical Volatility

`hist-eod-hvs`. Same field family as Cores HV row + 30d/100d windows.

| Field | Type | Description |
|-------|------|-------------|
| ticker, tradeDate | string | Underlying + trade date (YYYY-MM-DD). |
| orHv{N}d, clsHv{N}d, orHvXern{N}d, clsHvXern{N}d | number | HV lookbacks (see Cores). N ∈ {5,10,20,30,60,90,100,120,252,500,1000} + `orHv1d`. 45 fields. |
| updatedAt | string | Update timestamp. |

---

## Dailies

OHLCV per-ticker. `hist-eod-dailies`.

| Field | Type | Description |
|-------|------|-------------|
| ticker, tradeDate | string | Underlying + trade date. |
| clsPx, hiPx, loPx, open | number | OHLC, split+dividend-adjusted. |
| stockVolume | integer | Total stock volume (adjusted). |
| unadjClsPx, unadjHiPx, unadjLoPx, unadjOpen | number | OHLC, unadjusted. |
| unadjStockVolume | integer | Total stock volume (unadjusted). |
| updatedAt | string | Update timestamp. |

---

## Earnings

Historical earnings dates. `hist-eod-earnings`.

| Field | Type | Description |
|-------|------|-------------|
| ticker | string | Underlying symbol. |
| earnDate | string | Announcement date (YYYY-MM-DD). |
| anncTod | string | Same time-of-day codes as cores `nextErnTod`, but returned as string (not integer). |
| updatedAt | string | Update timestamp. |

---

## Splits

Historical stock splits. `hist-eod-splits`.

| Field | Type | Description |
|-------|------|-------------|
| ticker | string | Underlying symbol. |
| splitDate | string | Split date (YYYY-MM-DD). |
| divisor | number | Split ratio (e.g. 2.0 for 2-for-1). |

---

## Dividends

Historical dividends. `hist-eod-divs`.

| Field | Type | Description |
|-------|------|-------------|
| ticker | string | Underlying symbol. |
| exDate | string | Ex-dividend date (YYYY-MM-DD). |
| divAmt | number | Dividend amount. |
| divFreq | string | Payments per year as string ("4"=quarterly, "12"=monthly). Different from cores (days-between); don't cross-compare. |
| declaredDate | string | Declared date (YYYY-MM-DD). |

---

## Tickers

Available ticker list + date ranges. `delayed-tickers`.

| Field | Type | Description |
|-------|------|-------------|
| ticker | string | Underlying symbol. |
| min, max | string | Earliest / latest available trade date (YYYY-MM-DD). |
