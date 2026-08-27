# SpotGamma Methodology and Critiques

## Contents
1. GEX formula variants
2. Sign conventions (naive, SpotGamma index, SpotGamma Equity Hub)
3. SpotGamma Inventory Model claims
4. HIRO computation
5. TRACE lenses and heatmaps
6. Vanna and charm as SpotGamma defines them
7. Critiques and academic evidence
8. What is and is not verifiable

---

## 1. GEX formula variants

**SqueezeMetrics naive (2017).** Per strike: calls `GEX = Γ × OI × 100`, puts `GEX = Γ × OI × (−100)`; sum across the chain; often scaled by spot to get dollar-delta-per-1-point. Assumptions stated in the white paper: "Call options are sold by investors; bought by market-makers. Put options are bought by investors; sold by market-makers," and "Market-makers hedge precisely to the option delta." Acknowledged limit: "It is not feasible to gauge the breadth of every market-maker's hedging band." https://squeezemetrics.com/monitor/download/pdf/white_paper.pdf

**SpotGamma support-site form.** "GEX = Gamma × Open Interest × Contract Multiplier × Spot Price²" — multiply by 100 and by spot squared "to express the result in dollar terms," then sum across strikes and expirations. https://support.spotgamma.com/hc/en-us/articles/15214161607827-GEX-Gamma-Exposure-Explained-What-It-Is-and-How-SpotGamma-Uses-It

**SpotGamma per-1% form (main site).** "Dollar GEX per 1% move = Γ × modeled dealer position × contract multiplier × spot² × 0.01," where "modeled dealer position" is positive when estimated dealer inventory is long gamma and negative when short. https://spotgamma.com/gamma-exposure-gex/

Relationship: spot² × 0.01 × Γ × OI × 100 = dollar change in dealer delta-hedge notional for a 1% move (Γ × ΔS gives Δdelta per contract; × 100 × OI contracts; × S converts shares to dollars; ΔS = 0.01·S supplies the second S). Dividing by spot recovers share-equivalent hedge flow per 1%.

**Update cadence.** "The most significant changes occur overnight as new open interest data from the prior day's trading is incorporated into the morning calculation"; also shifts after large expirations, large single-day moves, and IV changes; intraday updates during RTH. https://support.spotgamma.com/hc/en-us/articles/15214161607827-GEX-Gamma-Exposure-Explained-What-It-Is-and-How-SpotGamma-Uses-It

## 2. Sign conventions

| Model | Calls | Puts | Source |
|---|---|---|---|
| SqueezeMetrics naive | dealer long (+γ) | dealer short (−γ) | white paper above |
| SpotGamma index (SPX/SPY etc.) | + | − | https://spotgamma.com/gamma-exposure-gex/ ("A call-positive/put-negative public-data formula is a simplifying inventory convention—not a rule of option mathematics"); Absolute Gamma page: "puts are modeled with negative market gamma and calls with positive market gamma on index products" https://support.spotgamma.com/hc/en-us/articles/15297255426195-Absolute-Gamma |
| SpotGamma Equity Hub Total OI | "predominantly assumes that options are sold by market makers" — i.e., dealers short calls and puts, "with some SpotGamma adjustments" | same | https://support.spotgamma.com/hc/en-us/articles/39946988410771-What-is-the-Equity-Hub-Total-OI-Open-Interest-Model |
| SpotGamma Equity Hub Synthetic OI | "eliminating assumptions and categorizing transactions based on multiple new data feeds" (trade-classification based) | same | https://support.spotgamma.com/hc/en-us/articles/39946919887891-What-is-the-Equity-Hub-Synthetic-OI-Open-Interest-Model |

Observed consequence: GEO stat panel showed Call Gamma −20.53M and Put Gamma −2.28M, both negative `[dashboard 2026-08-25]`, consistent with a dealer-short-everything base assumption for stocks. Index and stock net-gamma figures are therefore not on the same sign basis. `[UNVERIFIED — inferred from one symbol]`

Wording error to be aware of: the support GEX article says calls "contribute positive GEX (dealers who sold calls are long gamma…)" and puts "contribute negative GEX (dealers who sold puts are also long gamma in aggregate…)". A sold option is short gamma regardless of type; read those parentheticals as garbled restatements of the convention in the table, not as a third model.

SpotGamma's own caveats: "Public OI does not identify the holder." "Every public GEX figure depends on modeling assumptions." Dealers "net risk across strikes, expirations, underlyings, and related products." https://spotgamma.com/gamma-exposure-gex/  And: "an options GEX model does not directly observe every futures hedge." (quoted via https://flashalpha.com/articles/spotgamma-review-2026-pricing-features-alternatives)

## 3. SpotGamma Inventory Model claims

- TRACE "adds its proprietary Options Inventory Model and intraday trade data, including 0DTE activity, to estimate how positioning changes during the session." Deficiencies SG attributes to naive GEX: prior-night static OI; omitting 0DTE (cited as 59% of 2025 SPX volume per Cboe); ignoring intraday changes; fixed sign assumptions. https://spotgamma.com/gamma-exposure-gex/
- TRACE is "driven by SpotGamma's proprietary Options Inventory Model that determines intraday positioning for SPX options"; "updates every 1-minute"; "5-day forward projections." https://support.spotgamma.com/hc/en-us/articles/33607907909011-What-is-SpotGamma-TRACE  The July-2025 PDF manual says the heatmap "updates every 10 minutes." https://spotgamma.com/wp-content/uploads/2025/07/TRACE-User-Manual-Final-Version.pdf  Refresh claims conflict.
- Internals (how trades are assigned to Market Makers / Customers / Pro Customers / Firms / Broker Dealers, how expiring and rolled positions are aged, how futures hedges are inferred) are not published anywhere found. `[UNVERIFIED as to method]`
- Equity Hub's Synthetic OI is the single-stock analogue (Alpha tier); adds High/Low Volatility Points. https://support.spotgamma.com/hc/en-us/articles/39946919887891-What-is-the-Equity-Hub-Synthetic-OI-Open-Interest-Model

## 4. HIRO computation

- "measures and aggregates the delta notional value from every option trade, estimating the hedging requirement associated with each transaction," across "400+ US tickers." https://support.spotgamma.com/hc/en-us/articles/4420646443539-What-is-the-SpotGamma-HIRO-Indicator
- Sign: "HIRO knows who the aggressors are because that information is signed as metadata by the data vendor that SpotGamma uses." Rising call delta → "net buyers of calls (hitting the ask)"; rising put delta → "net sellers (hitting the bid)." "If a trade is merely filled at the midpoint between the bid and the ask, then the aggressor is undetermined." https://support.spotgamma.com/hc/en-us/articles/15213287245459-Aggressors  Nothing on the page addresses spreads / multi-leg prints. The dashboard Flow Data table exposes Side = ASK/BID/MID and a "Spread" flag per print. `[dashboard 2026-08-25]`
- Weighting: delta-notional ("proprietary signal similar to that of delta notional… standardized across underlyings"); no gamma-weighted variant found. Lines: purple aggregate, blue puts, orange calls, green next-expiration, red "retail-only Delta hedging pressure based on non-institutional trades." https://spotgamma.com/how-to-use-spotgamma-hiro-indicator/
- Cumulative from the open; resets daily; 1d/5d views; Extended Hours toggle; universes S&P 500 (SPX+SPY+XSP+ES=F combined), Mag7, S&P Equities. `[dashboard 2026-08-25]`
- Interpretation: HIRO is a flow-pressure proxy, not a position. Sign = direction dealers must hedge (positive = dealers net buying underlying to hedge customer flow). Its dollar level is only meaningful against the 30-day range gauge.
- Blind spots `[UNVERIFIED — analyst inference]`: midpoint fills (a large share of institutional and multi-leg SPX flow) are dropped or mis-signed; delta-weighting means a large far-OTM 0DTE sweep contributes little even if its gamma is decisive into the close.

## 5. TRACE lenses and heatmaps

- Positioning lens: Market Makers (default), Customers, Pro Customers, Firms, Broker Dealers — presumably mapped from OCC/OPRA account-type flags (customer / professional customer / firm / broker-dealer / market maker) `[UNVERIFIED mapping]`. https://support.spotgamma.com/hc/en-us/articles/33607907909011-What-is-SpotGamma-TRACE
- Gamma heatmap: blue = "Lower expected volatility (positive market maker gamma)"; red = "Higher expected volatility (negative market maker gamma)"; white/black = transition. Delta Pressure: positive-gamma context blue = buying support, red = selling resistance; negative-gamma context blue = upward acceleration, red = downward acceleration. https://spotgamma.com/wp-content/uploads/2025/07/TRACE-User-Manual-Final-Version.pdf
- Charm Pressure: red = "Options are passively gaining value (sell more futures, less support)"; blue = "passively losing value (buy more futures, more support)"; "spot price tends to move towards zones where positive and negative Market Maker charm meet at EOD"; charm "can lead to a pinning effect at EOD." https://support.spotgamma.com/hc/en-us/articles/33608198289043-What-is-the-Charm-Pressure-Heatmap
- No vanna heatmap in TRACE. Observed controls: Stability gauge (25% that day), GEX-by-strike bars, 5-min heatmap, 0DTE GEX / Inverted / Key levels toggles, multi-day scrubber. `[dashboard 2026-08-25]`

## 6. Vanna and charm (SpotGamma definitions)

- "Vanna – measures delta change for a given change in implied volatility. Short puts and long calls have positive vanna. Therefore as IV declines/rises SPX dealers must buy/sell hedges." "Charm – measures delta change for a given change in time. As out of the money options decay, dealers have to buy back futures." https://spotgamma.com/options-vanna-charm/
- Simpler/SG deck hedge tables: +gamma → sell rallies/buy dips; −gamma → buy rallies/sell dips. Vanna: dealers long calls/short puts sell stock as IV rises, buy as IV falls. Charm: time passing → dealers long calls/short puts buy stock; short calls/long puts sell. OPEX cycle: build → theta strips OTM delta, gamma concentrates → reset. Three questions: where are dealers long/short options (gamma)? is vol high/low and how might it change (vanna)? are big positions set to expire (charm)? `[Simpler VGC]`
- The newer "Vanna and Charm Explained" page returned no body text; VIX-expiration vanna claims unverified. `[UNVERIFIED]` https://spotgamma.com/vanna-and-charm-explained/

## 7. Critiques and academic evidence

**Gross vs net / sign ambiguity.** Glassnode: if "50% of OI came from takers buying (dealers short) and 50% from takers selling (dealers long), the net dealer exposure is close to zero — yet the heuristic would still report a large exposure." https://research.glassnode.com/gamma-exposure/  SqueezeMetrics later: "what does zero GEX actually mean? Because in a way, it means nothing." https://squeezemetrics.com/download/The_Implied_Order_Book.pdf

**Supportive — regime effect on SPX.** Baltussen, Da, Lammers, Martens, "Hedging Demand and Market Intraday Momentum" (JFE 2021): using the same four assumptions as the naive model, "intraday momentum is much more pronounced on negative NGE days" and absent on positive NGE days; last-half-hour strategies Sharpe 0.87–1.73. Caveat: "our sample misses many long puts and short calls typically done OTC." https://academicweb.nd.edu/~zda/intramom.pdf ; https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3760365

**Supportive but liquidity-conditional.** Barbon & Buraschi, "Gamma Fragility": "intra-day momentum (reversal) is explained by the interaction of negative (positive) ex-ante gamma imbalance and illiquidity"; "The effect is stronger for the least liquid underlying securities." Implication: weakest exactly where most SG users trade (SPX/ES). https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3725454

**Limiting — 0DTE with real positions.** Amaya, Garcia-Ares, Pearson, Vasquez (Cboe-sponsored, proprietary OMM positions at 1-minute frequency): OMM gamma's "maximum impact… is to increase annualized realized daily volatility by 3.3 percentage points," which they call "not large." https://cdn.cboe.com/resources/education/research_publications/gammasqueezes.pdf  Cboe (Mandy Xu): 0DTE net MM gamma "$170mm to $670mm," "0.04% to 0.17% of the daily S&P futures liquidity," flow "remarkably balanced between buy vs. sell"; "Market makers may have offsetting positions in other expiries, or other equivalent products." https://www.cboe.com/insights/posts/volatility-insights-evaluating-the-market-impact-of-spx-0-dte-options

**Calibration of the SG 1-Day Move.** A stated 1σ band with 76% close-within is close to what any IV-based 1σ range returns once VRP is present (implied > realized most days). Treat as consistent-with-calibrated, not as edge over `orats` `impliedMove`. `[UNVERIFIED — analyst inference]`

**OI staleness.** OI publishes once nightly, so any OI-based level is stale intraday by construction; SG lists this as a naive-model flaw and pitches the Inventory Model as the fix, which cannot be audited externally. https://spotgamma.com/gamma-exposure-gex/ `[UNVERIFIED]`

**Hold-rate statistics.** None published for Call/Put Wall, Key Gamma, Large Gamma, or Combo levels. The only quantified claims are VT (13% vs 18% 5-day RV) and the 1-Day Move (76%/65%), both SG-computed without sample window or method. https://support.spotgamma.com/hc/en-us/articles/15297954935699-Volatility-Trigger ; https://spotgamma.com/options-key-levels-explained/

## 8. What is and is not verifiable

| Item | Status |
|---|---|
| Naive GEX from public OI (formula, convention) | reproducible from any chain snapshot (ORATS `hist-eod-strikes` has gamma + OI) |
| SG index net GEX sign | matches call+/put− convention; magnitudes depend on undisclosed "adjustments" |
| Call Wall / Put Wall | reproducible approximately as max call / put OI (or net gamma) strike; exact ranking metric unknown |
| Key Gamma / Absolute Gamma | reproducible approximately as the max-absolute-gamma strike; ranking differences unknown |
| Zero Gamma | reproducible by re-pricing the chain across spot and finding the sign change under the convention |
| VT, Hedge Wall, Large Gamma ranks, Options Impact, Inventory Model, Synthetic OI, HIRO standardization, Skew/Garch Rank | proprietary — black box |
| Level hit rates | not published — see SKILL.md §5 research hooks |
