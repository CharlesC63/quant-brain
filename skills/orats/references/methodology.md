# ORATS Methodology

## 1. SMV (Smoothed Market Values)

Raw IV fails from call/put divergence, wing distortion, stale mids. SMV's 3-step pipeline at ~3:46 PM ET (avoids EOD quote decay):
1. **Quote cleaning / residual yield.** Dividend data (Wall Street Horizon) + rates → modified binomial; residual yield via put-call parity equalizes call/put IVs (85–15 delta, weighted to 50 — the delta range and weighting are not stated in public ORATS docs; UNVERIFIED).
2. **Curve fitting.** Proprietary fit ORATS describes as "akin to a cubic spline" bounded by bid-ask → non-arbitrageable surface; the "~99% within bid-ask" figure is from ORATS marketing/blog, not audited.
3. **Theos + Greeks.** From SMV pricing model.

**Confidence.** Monies: fraction of delta range w/ market coverage (0–1). Cores/summaries: weighted across monthly IVs (option count + bid-ask width). Low confidence ⇒ historical fallback.

**Unified smvVol.** One IV per strike from the smooth surface. Per-side/ext*/driftlessTheta: fields.md StrikeChain.

---

## 2. IV Surface and Monies

21 vol buckets per expiration: vol100 (deep ITM call) through vol0 (deep OTM call) in 5-delta steps. vol50 = ATM IV. Families: `monies-implied` (market), `monies-forecast` (predicted); each w/ live + historical variants.

**Worked strike-IV example** (formula SKILL.md): atmIv=30, slope=1, deriv=0.1, delta=0.75 → 31.688.

---

## 3. Constant-Maturity Interpolation

**90-DTE:** weights 0.8139 (30d) + 0.1861 (inf). If iv30d=32, ivInf=28: 32·0.8139 + 28·0.1861 = 31.26.

**iv60d/iv90d NOT derivable from (iv30d, rVol2y).** Summaries fits a multi-pillar ATM curve — 20d/60d/90d/6m/1y are independent points. Reconstructing via sqrt-weights diverges a few %; some tickers have iv60d < both iv30d AND rVol2y (impossible from a weighted avg). Use the formula for target-DTE rates; don't expect it to reproduce reported tenors.

---

## 4. Term Structure

`contango` = slope of ATM ex-earnings IVs for sub-45d expirations (~72% of days since 2007). Positive = normal (calm). Negative = backwardation (stress). Collapse toward 0 vs 10-day MA = warning.

### Forward Volatility
Implied vol over a future window from two IV pillars. `fwd{far}_{near}` = vol from `near`-DTE to `far`-DTE (`fwd30_20` = day 20→30). Pairs: `30_20`, `60_30`, `90_30`, `90_60`, `180_90`.

**Flat forward** (`ffwd*`): theoretical pricing. **Flat/forward ratio** (`fbfwd*`): <1 foreshadows underperformance. Ex-earnings: `fexErn*`, `ffexErn*`, `fbfexErn*`.

---

## 5. Skew (Slope and Derivative)

**Shapes:** put skew (most equities), call skew (momentum names), SMV smile (both wings ≥ ATM).

**Slope** = IV change per 10 call-delta points (tangent at 50d). Positive = normal put skew.
**Derivative** = rate of slope change per 10 delta points (curvature). Higher = more pronounced U-shape.

### Skew Valuation
1. **vs ETF** (`etfSlopeRatio`): >1 = relatively steep (expensive puts).
2. **vs forecast** (`slopeFcst`): current > forecast = overvalued skew.
3. **vs percentile** (`slopepctile`): 1y percentile — high = historically steep.

Higher-than-recent = expensive puts (favors risk reversals, selling put spreads); lower = cheap puts (favors collars, buying put spreads).

---

## 6. Earnings Effects

### IEE vs Implied Earnings Move

| Concept | Cores | Summaries | Monies | Measures |
|---------|-------|-----------|--------|----------|
| Earnings effect | impliedIee | ieeEarnEffect | earnEffect | Additional IV in months spanning earnings |
| Earnings move (term structure) | impErnMv (= impMth2ErnMv) | impliedMove | — | Expected % stock price change from term structure model |
| Earnings move (front-month) | impliedEarningsMove | impliedEarningsMove | — | Front-month implied earnings % move (distinct calculation from impliedMove) |
| Forecast effect | fcstErnEffct | — | — | Predicted effect from 12+ quarters |

The IEE is a volatility metric; the implied move is a stock-price expectation. Cross-ticker / historical comparisons should use `exErn*` fields (earnings effect removed).

### Earnings History (cores, 12 quarters)
`ernDate{K}`/`ernMv{K}`/`ernStraPct{K}`/`ernEffct{K}` for K=1..12 + `absAvgErnMv`/`ernMvStdv`.

### First Earnings Month
`fairVol90d` = front earnings month total IV; `fairXieeVol90d` = smoothed ex-earn IV + solved EE; `impErnMv90d` = earnings IV adder. Note: `impErnMv90d ≠ fairVol90d − fairXieeVol90d` (term-structure decomposition, not simple subtraction).

---

## 7. Historical Volatility

**ORATS intraday HV (orHv) — ORATS calls this a "modified OHLC" intraday estimator (often described as modified Parkinson; exact formula unpublished).** Intraday OHLC-based; unique 1-day window captures moves close-to-close misses. Flash crash 5d: orHv=52.18% vs clsHv=25.18%.

**Windows:** fields.md (Cores/HVs); 30d/100d are hvs-only. Ex-earnings: `orHvXern*`/`clsHvXern*`.

**IV-HV Ratios:** `ivHvXernRatio` = `orIvXern` / `orHvXern20d` (>1 = options expensive vs realized). `volOfVol`/`volOfIvol` = stdev of daily HV / ex-earnings IV.

---

## 8. Forecasting

1. **orFcst20d** — 20-day realized-vol forecast built from the OHLC intraday HV family plus ex-earnings HV, IV-HV relationships and sector-ETF vol (weights unpublished).
2. **orFcstInf** — infinite-horizon RV forecast (2y mean-reversion target). "Infinite" ≡ "2y" empirically. No `orIvFcstInf` (only `orFcst20d` paired with `orIvFcst20d`).
3. **fcstErnEffct** — earnings (seasonality, recency, history).
4. **slopeFcst/slopeFcstInf** — skew steepness (30-day put/call).
5. **derivFcst/derivFcstInf** — skew curvature.

**fcstR2:** >0.5 = high confidence, <0.3 = lower.

---

## 9. Dividends, Borrow Rates, Residual Rate

**Dividends.** Source: Wall Street Horizon (2.67y forecast). Per-field defs: fields.md.

**annIdiv vs annActDiv:** divergence = market-priced dividend change. annIdiv > annActDiv = expected increase; annIdiv < annActDiv (or negative) = expected cut OR borrow-cost dominance on HTB stocks (`annActDiv > 0` but `annIdiv < 0` ⇒ borrow drives parity).

**Borrow rates.** Implied HTB cost from call/put mid−theo averages. Fields: `borrow30`, `borrow2yr`/`borrow2y`. Near-zero = ETB; >5% = HTB.

**Residual rate (monies):** per-expiration from parity.
- `residualYieldRate` — dividend yield at 50 delta.
- `residualRateSlp` — slope across deltas (non-zero → skewed borrow).
- `residualR2` — fit quality.

(`residualRate` lives on *strikes* endpoints — per-contract implied rate.)

---

## 10. Correlations and Beta

- `correlSpy{1m,1y}` — ex-earnings IV correlation w/ SPY. >0.7 = macro-driven; <0.3 = idiosyncratic.
- `correlEtf{1m,1y}` — IV corr w/ sector ETF. Low within own sector = unusual (potential catalyst).
- `beta{1m,1y}` — price beta w/ SPY. Hedging ratios.

**IV corr vs price beta — different signals:** high IV corr + low price beta = options mispriced vs realized. Low IV corr + high price beta = idiosyncratic IV regime. Sudden `correlSpy1m` drop = upcoming company-specific event.

---

## 11. Field Alias Disambiguation

Cross-schema *semantic* pairs (naming aliases like `iv1y`/`iv1yr`, `impErnMv`/`impliedMove` live in SKILL.md):

| Cores | Summaries | Monies | Meaning |
|-------|-----------|--------|---------|
| orIvXern20d | exErnIv20d | unadjVol (per expiry) | Ex-earnings IV |
| atmIvM1 | rVol30 | atmiv / calVol | ATM IV (per-month / 30d const-mat / per-expiry smoothed). rVol30 ≠ calVol — related, not aliases. |
| slope | rSlp30 | slope | 30-day skew slope |
| slopeInf | rSlp2y | — | 2-year slope |
| deriv | rDrv30 | deriv | 30-day curvature |
| mktWidthVol | mwAdj30 | — | 30-day market width in IV |
| mktWidthVolInf | mwAdj2y | — | 2-year market width in IV |

---

## 12. Asset Types and Instrument Handling

| Code | Meaning | Exercise | Pricing Notes |
|------|---------|----------|---------------|
| 0 | ETB_NO_DIV | American | ETB, no dividends |
| 1 | HTB | American | HTB — elevated borrow affects put-call parity; `annIdiv` may be negative |
| 2 | HTB_DIV_PAYING | American | HTB with dividends |
| 3 | ETB_DIV_PAYING | American | ETB with dividends (most common: AAPL, MSFT) |
| 4 | INDEX | European | Cash-settled. `stockPrice` = implied futures via parity. Ignore dividend fields. |
| 5 | ETF | American | Standard ETF options |
| 6 | VIX_STYLE_EX | European | Forward-priced, unique expirations. Earnings fields not meaningful. Positive skew (upside calls costlier, unlike equities). |
| 7 | ETF_QDIV_ON_EX | American | ETF w/ quarterly divs on ex-date |
| 8 | ETF_MDIV_ON_EX | American | ETF w/ monthly divs on ex-date |
| 9 | INDEX_AMER_EX | American | Rare (OEX). Early-exercise premium in theo values. |
| 10 | LEVERAGED_ETF | American | Leveraged/inverse single-stock ETFs (AAPB=AAPL 2x, AMDL=AMD bull, etc.). Very high IV — don't mix w/ underlying for ratio screens. |
| 11 | OTHER_ETF | American | Defined-outcome / buffered / uncategorized ETFs. `sectorName`/`bestEtf`="N/A", often zero `mktCap`/IV — thin markets. |

## 13. Interpretation Thresholds

**Confidence** (def §1). Monies: >0.6 good; 0.3–0.6 historical fallback; <0.3 treat Greeks/theos cautiously. Cores/summaries: <0.5 = thin markets.

**fbfwd ratios (flat forward / forward).** >1.0: forward < flat (normal, benign). <1.0: forward > flat — historically correlates w/ subsequent underperformance. <0.95: notable. Ex-earnings `fbfexErn*` — better for screening.

**Forward vol (`fwd*`, `fexErn*`).** `fwd30_20 > iv30d`: higher vol in 20–30d than blended 30d — possible event (earnings/FOMC). `fwd60_30 < fwd30_20`: near-term premium fading. `fexErn` vs `fwd` divergence: earnings dominates the forward period. Unusually low `fwd60_30` → calendar spread (sell near / buy far).

**expiryTod.** `pm` (equity/ETF): close expiry. `am`: opening-print (SPX/NDX/RUT/VIX monthlies); stops trading day before. AM options may show unusual Greeks on last trading day (effective DTE differs).

---

## 14. Data Anomalies and Edge Cases

**Zero/null values:**
- Raw IV zeros (`{put,call}BidIv=0`) in deep ITM/OTM or solver non-convergence — `smvVol` still valid.
- Long `orHv`/`clsHv` = 0: insufficient history (e.g., 1000d HV on 2-year listing).
- Empty `sector`/`sectorName`: no CUSIP mapping (some ETFs, newer tickers).
- Dead fields / `nextErn=null`: SKILL.md gotcha #3.

**Newly listed / thinly traded:**
- Short listings → limited HV lookbacks (longer windows = 0).
- Low OI → wide spreads, low `confidence`, high `mwVol`.
- Check `delayed-tickers` `min`/`max` before historical queries.

**Coverage:** futures options unavailable (no /ES, /NQ, /CL). Equity/ETF/index only. Open interest is T+1 daily — intraday OI unavailable.
