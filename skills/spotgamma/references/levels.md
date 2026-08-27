# SpotGamma Level Glossary (quoted)

Quotes are verbatim from the cited page unless marked paraphrase. `[dashboard 2026-08-25]` = observed on the user's logged-in dashboard. `[UNVERIFIED]` = not confirmed from primary text. Where SpotGamma describes the same level differently on different pages, both are quoted — the inconsistency is itself information.

## Contents
1. Index levels (SPX/SPY/NDX/QQQ/RUT/IWM)
2. Single-stock levels (Equity Hub)
3. Volatility and scanner metrics
4. Observed level sets

---

## 1. Index levels

### Call Wall
- "the strike with the most significant overhead call concentration" — "often acts as resistance and frequently marks the upper boundary of the expected range." https://spotgamma.com/options-key-levels-explained/
- Equity Hub wording: "Strike with largest call open interest. This is considered a resistance level for the stock." https://support.spotgamma.com/hc/en-us/articles/14356859960339-Understanding-Equity-Hub-Levels
- TrendSpider integration description: "largest net call gamma." https://trendspider.com/blog/spotgamma-levels-indicator-added-to-trendspider/
- Ranking metric (OI vs gamma vs "concentration") is therefore inconsistently described. `[UNVERIFIED which is used]`
- Simpler: "largest net positive gamma, resistance, shift higher bullish/lower bearish." `[Simpler CS1 s7–8]`

### Put Wall
- "the strike with the most significant downside put concentration" — "support, and is typically the lowest major support level in the profile." https://spotgamma.com/options-key-levels-explained/
- Equity Hub: "Strike with largest put open interest. This is considered a support level for the stock." https://support.spotgamma.com/hc/en-us/articles/14356859960339-Understanding-Equity-Hub-Levels
- Simpler: "largest net negative gamma, support, shift higher bullish." `[Simpler CS1 s7–8]`

### Zero Gamma (Gamma Flip)
- "the spot price where aggregate dealer gamma crosses zero." Above it "dealers are generally net long gamma" and hedging dampens movement; below, "net short gamma" and hedging amplifies. https://spotgamma.com/options-key-levels-explained/
- Absolute Gamma "tends to be at or near Zero Gamma." https://support.spotgamma.com/hc/en-us/articles/15297255426195-Absolute-Gamma
- Observed SPX 2026-08-24: Zero Gamma 7629, below the VT at 7700. `[dashboard 2026-08-25]`

### Volatility Trigger (VT)
- "The Volatility Trigger™ (VT) is our proprietary indicator which detects the level below which we expect bearish feedback loops (chain reactions) to start kicking in." https://support.spotgamma.com/hc/en-us/articles/15297954935699-Volatility-Trigger
- Statistics on the same page: when SPX opens above the VT, average 5-day realized volatility is 13%; when it opens below, 18%.
- "is generally the last major support above the Put Wall." (same page)
- Tactical guidance (paraphrase, same page): above VT consider selling secured puts; below VT consider bear put spreads.
- Distinct from Zero Gamma: derived "from the distribution of gamma rather than the single point where gamma flips." https://spotgamma.com/options-key-levels-explained/
- Computation undisclosed. `[UNVERIFIED]`
- Simpler teaches it as "gamma flip (above → dealers hedge against price; below → with price)" `[Simpler CS1 s7–8]` — a simplification SpotGamma's own page contradicts.

### Large Gamma Strikes 1–4
- "Large gamma strikes contain a significant amount of Gamma"; multiple are "often listed on an index product, and they are ranked with 'large gamma strike 1' being the strongest." https://support.spotgamma.com/hc/en-us/articles/15297803530131-Large-Gamma-Strike
- "highly-tactical strikes which can be more important than the Put Wall or Call Wall if trading in the middle of a normal range"; "for longer-term trading or high-volatility environments, the Put Wall and Call Wall take over as being more important levels of support and resistance." (same page)
- "tight proximity of the Large Gamma Strikes to the price can make them stronger magnets than distant walls." (same page)
- Ranking rule for 2–4 not documented. `[UNVERIFIED]`

### Combo Strikes 1–4
- "The Combo Strikes combine the total Gamma outstanding for the S&P, Nasdaq, and Russell by adding together the impact of each group's ETF options and Index options to provide you with one value." https://support.spotgamma.com/hc/en-us/articles/15350781318291-What-is-the-Combo-Strike-index-chart
- Chart reading (paraphrase, same page): positive bars = call-heavy gamma → support / lower vol; negative bars = put-heavy gamma → resistance / higher vol; "Next Expiration" button isolates expiring positions.
- Products: SPX, SPY, NDX, QQQ, RUT, IWM.
- Observed SPX 2026-08-24: Combo 1 7897, Combo 2 7797, Combo 3 7498, Combo 4 7598 — Combo numbering is by strength, not price order. `[dashboard 2026-08-25]`

### Absolute Gamma Strike
- "Absolute gamma is the strike with the largest total gamma." Computed by adding the absolute value of put gamma to the absolute value of call gamma (puts modeled negative, calls positive on index products). https://support.spotgamma.com/hc/en-us/articles/15297255426195-Absolute-Gamma
- "a strong support/resistance level and a magnet" — expected to act as a "sticky pin" under net long dealer gamma. (same page)
- Difference from Key Gamma Strike not documented anywhere found. `[UNVERIFIED]`
- Market Overview has a dedicated "SPX Absolute Gamma" tab. `[dashboard 2026-08-25]`

### SG Implied 1-Day Move
- "a proprietary estimate of the expected one standard deviation range for the next trading day"; "the SPX has closed within its Implied 1-Day Move on about 76% of trading days, and has stayed inside it intraday on about 65% of days." https://spotgamma.com/options-key-levels-explained/
- Levels are "set daily" and "hold for the trading session"; no hold/breach statistics for walls are published. (same page)

### Concentration Table (index)
- Shows "many key metrics across the current complex at a glance, filtered by expiration date": calls, puts, gamma notional, delta notional per expiration. https://support.spotgamma.com/hc/en-us/articles/15350936322963-What-is-the-index-Concentration-Table
- Guidance (paraphrase): focus on expirations where more than 20% of deltas or gammas expire; higher puts expiring → possible short-term bottom; higher calls expiring → possible short-term top.
- Simpler CS1 used "30.35% of SPY gamma expiring EOD" with put-dominated positioning as a bullish OPEX thesis. `[Simpler CS1 s19]`

### Gamma Index / Gamma Notional (SG "SGI", "GN")
- Used in Simpler case studies as regime numbers (e.g., SPX SGI −2.39, GN −$1.36B on 2023-08-18; negative → high vol). `[Simpler CS1 s11]` Definitions not found on support pages fetched. `[UNVERIFIED]`

---

## 2. Single-stock levels (Equity Hub)

Coverage "more than 3,500 stocks and indices"; "This data is updated once daily." https://support.spotgamma.com/hc/en-us/articles/1500003037862-What-is-Equity-Hub  The All Symbols table showed 5,020 rows. `[dashboard 2026-08-25]`

### Key Gamma Strike
- Equity Hub: "Options Strike with the most total gamma. A stock may pin or trade around the strike with the largest gamma position." https://support.spotgamma.com/hc/en-us/articles/14356859960339-Understanding-Equity-Hub-Levels
- "The key gamma strike has the largest magnitude of combined gamma. This is often a sticking point and a target for the price, especially when the market is in overall positive gamma." https://support.spotgamma.com/hc/en-us/articles/15297780226451-Key-Gamma-Strike
- Same page: "more tactical" and "immediately more likely to interact with the price as support/resistance than the Call Wall"; may matter more than the Call Wall in normal conditions, especially when between Put Wall and Call Wall.
- Observed GEO: Key Gamma Strike coincided with Call Wall at 35. `[dashboard 2026-08-25]`

### Key Delta Strike
- "Options strike with the most total delta. When the key delta strike is in the money it may signal a reversal of a stock after expiration." https://support.spotgamma.com/hc/en-us/articles/14356859960339-Understanding-Equity-Hub-Levels
- OTM strikes need more OI to qualify; when calls dominate it "can be below the Put Wall" because of ITM options. https://support.spotgamma.com/hc/en-us/articles/15297677809683-Key-Delta-Strike
- Observed GEO: Key Delta Strike 31 (between Put Wall 29 and Call Wall 35). HIRO panel showed SPX Key Delta 7000, far below the Put Wall 7500. `[dashboard 2026-08-25]`

### Hedge Wall
- "Proprietary SpotGamma level, considered a major support or resistance level, where risk exposure changes significantly for options dealers." https://support.spotgamma.com/hc/en-us/articles/14356859960339-Understanding-Equity-Hub-Levels
- "A Hedge Wall has a similar impact for individual stocks as the Volatility Trigger™ for indices, and can be thought of as the point where realized volatility is expected to start increasing." https://support.spotgamma.com/hc/en-us/articles/15297582984723-Hedge-Wall
- "the expected percentage range over a period of time based on historical prices with 68.3% confidence" (same page — i.e., a one-sigma historical range enters the calculation; how is undisclosed `[UNVERIFIED]`).
- "Above the Hedge Wall, we might usually expect to have more success with mean reversion rather than momentum strategies." (same page)
- Also shown for indices on the HIRO panel (SPX Hedge Wall 7700 = VT 7700 that day). `[dashboard 2026-08-25]`
- Simpler: "largest change in gamma, major S/R." `[Simpler CS3 s7]`

### Call Gamma / Put Gamma
- "The total amount of call gamma for the underlying stock as of the previous close." / "The total amount of put gamma for the underlying stock as of the previous close." https://support.spotgamma.com/hc/en-us/articles/14356859960339-Understanding-Equity-Hub-Levels
- Observed GEO: Call Gamma −20.53M, Put Gamma −2.28M — both negative under the Total OI model. `[dashboard 2026-08-25]` See methodology file §2 for the sign discussion.

### Next Expiry Gamma % / Next Expiry Delta %
- Flagged as meaningful "above 25%", indicating "significant concentration of short dated options positions"; directional impact depends on put vs call delta expiring. https://support.spotgamma.com/hc/en-us/articles/14356859960339-Understanding-Equity-Hub-Levels

### Options Impact
- Column in the Equity Hub / Scanners export. No definition found on any support page fetched. `[UNVERIFIED — likely a scalar of options-driven hedging influence; treat as a ranking column only]`

### High Volatility Point / Low Volatility Point (Synthetic OI only)
- Synthetic OI Model "introduces two new levels: the High Volatility Point (most negative gamma) and Low Volatility Point (most positive gamma)" (paraphrase). Alpha tier. https://support.spotgamma.com/hc/en-us/articles/39946919887891-What-is-the-Equity-Hub-Synthetic-OI-Open-Interest-Model

### Total OI vs Synthetic OI model
- Total OI "pulls in total OI, includes some SpotGamma adjustments, and predominantly assumes that options are sold by market makers"; "shows key support and resistance levels using all open interest", updating nightly. https://support.spotgamma.com/hc/en-us/articles/39946988410771-What-is-the-Equity-Hub-Total-OI-Open-Interest-Model
- Synthetic OI "enhances data precision by eliminating assumptions and categorizing transactions based on multiple new data feeds and proprietary SpotGamma algorithms"; "With the prevalence of 0DTE options in the market, the Synthetic OI Model can be more meaningful than the Total OI lens." https://support.spotgamma.com/hc/en-us/articles/39946919887891-What-is-the-Equity-Hub-Synthetic-OI-Open-Interest-Model

### Equity Hub chart artifacts `[dashboard 2026-08-25]`
- Composite View y-axis "SG Acceleration Indicator" vs strike; footer "Gamma Hedge Est" (GEO −697,276), "Largest Gamma Strike <expiry>", "Largest Delta Strike <expiry>"; legends "Recent Activity", "Position Size". Definitions not found. `[UNVERIFIED]`
- Views: Composite · Put & Call Impact · Live Price & SG Levels · History · Risk Reversal · Fixed Strike Matrix · Term Structure · Volatility Skew.
- Risk Reversal chart: "This chart measures how the implied volatility for the selected stock is skewed. Stocks with extreme skew may be poised for a near-term reversal." https://support.spotgamma.com/hc/en-us/articles/1500003037862-What-is-Equity-Hub

---

## 3. Volatility and scanner metrics

### VRP (Variance / Volatility Risk Premium)
- Quoting Euan Sinclair: "The variance premium is the tendency for implied volatility to be higher than subsequently realized volatility." https://support.spotgamma.com/hc/en-us/articles/15249783047315-VRP-Variance-Risk-Premium
- Measured by comparing historical realized vol to implied vol; IV < RV = "VRP inversion", favorable for long options / wide debit spreads; long premium otherwise pays a built-in VRP penalty. (paraphrase, same page) Windows and thresholds not given. `[UNVERIFIED]`
- Market Overview has a VRP tab; Scanners have a VRP scanner for "expensive volatility." `[dashboard 2026-08-25; https://spotgamma.com/sharpen-your-skills-compass-scanners-session/]`

### Compass (Scanners)
- Guided view plots "IV rank against risk reversal rank to identify volatility extremes and directional bias, helping traders decide when to buy or sell volatility, with clear quadrant interpretations." Explorer view: "a flexible research playground" with "customizable multi-axis analysis such as IV percentile vs. realized volatility for volatility risk premium (VRP) scanning." https://spotgamma.com/sharpen-your-skills-compass-scanners-session/
- Observed quadrants (x = IV Rank, y = Risk Reversal Rank): Expensive Vol/Upside · Expensive Vol/Downside · Cheap Vol/Upside · Cheap Vol/Downside. `[dashboard 2026-08-25]` Quadrant trade rules are not documented `[UNVERIFIED]`; natural reading: Expensive Vol → sell premium in the skewed direction, Cheap Vol → buy premium; Upside/Downside = which wing is rich.

### IV Rank, Skew Rank, Garch Rank, Options Implied Move
- Shown in the Equity Hub stat panel (GEO: IV Rank 11.57%, Skew Rank 85.94%, Garch Rank 9.17%, Options Implied Move $0.93, 1M RV 32.87%, 1M IV 45.13%). `[dashboard 2026-08-25]`
- Lookbacks and formulas not found on support pages. Premium-selling article only says traders should use "RV forecasts like GARCH, comparing implied to exponential moving averages, examining the VRP (volatility risk premium) on various timeframes, and studying skew." https://support.spotgamma.com/hc/en-us/articles/15249470339603-Premium-Selling-Harvesting
- Working interpretation `[UNVERIFIED]`: Garch Rank = percentile rank of a GARCH RV forecast vs its own history (low = forecast quiet); Skew Rank = percentile of put-call skew (high = puts rich → hedged/fearful positioning). Prefer ORATS `ivPctile1y`, `orFcst20d`, `slope` for anything that needs a defined formula.

### Squeeze Candidates / Gamma Squeeze scanner
- "Gamma Squeeze - SpotGamma curates this list of stocks which may squeeze higher." Top 5 released on Discord Mondays 8:30 ET. https://support.spotgamma.com/hc/en-us/articles/8703166764435-Gamma-Squeeze-SpotGamma-Scanner
- Squeeze Scanner combines "short interest, gamma exposure, and options volume." https://spotgamma.com/sharpen-your-skills-compass-scanners-session/
- Observed 2026-08-24 list: RBLX, RDDT, SIRI, SMR, BE, CIFR, COIN, MRNA, HOOD, MSTR. `[dashboard 2026-08-25]` Thresholds undisclosed. `[UNVERIFIED]` Not the same thing as a TTM Squeeze — SpotGamma's "squeeze" is a short-squeeze/gamma-squeeze candidacy, not Bollinger-inside-Keltner compression.

---

## 4. Observed level sets `[dashboard 2026-08-25]`

**SPX 2026-08-24 (Index Levels, /ES = +16):** 8000 Large Gamma 1 · 7900 Call Wall · 7897 Combo 1 · 7797 Combo 2 · 7700 Volatility Trigger · 7700 Large Gamma 3 · 7629 Zero Gamma · 7600 Large Gamma 4 · 7598 Combo 4 · 7500 Put Wall · 7498 Combo 3 · 7000 Large Gamma 2.
HIRO panel levels: Hedge Wall 7700 · Key Gamma 8000 · Key Delta 7000 · Call Wall 7900 · Put Wall 7500. Current HIRO 347M; 30-day range −12B : +17B.

**GEO 2026-08-25 (Equity Hub, Total OI):** Price 32.18 · Key Gamma Strike / Call Wall 35 · Hedge Wall / Put Wall 29 · Key Delta 31 · Skew Rank 85.94% · IV Rank 11.57% · Call Gamma −20.53M · Put Gamma −2.28M · Top Gamma Exp 2026-09-18 · Top Delta Exp 2027-01-15 · Call Vol 46.97K · Put Vol 109 · P/C OI 0.27 · 1M RV 32.87% · 1M IV 45.13% · Garch Rank 9.17% · Options Implied Move $0.93. Squeeze Intel 2026-08-24 `cwall 35.0 / pwall 29.0` matched.
