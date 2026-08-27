# SpotGamma — logged-in dashboard findings (2026-08-25, user's account)

Observed by driving the user's Chrome session at dashboard.spotgamma.com. Account has HIRO, TRACE, Tape, Volatility Dashboard visible → Alpha-tier features present.

## Navigation (sidebar)
- Market Overview · Training Course
- REAL TIME SIGNALS: HIRO · Volatility Dashboard · TRACE · Tape
- EQUITY CONSOLE: Equity Hub · Scanners
- MARKET CENTRAL: Founder's Notes · Reports · Options Calculator · Indices · Canvas · Integrations
- Resources · Social · Account

## Market Overview (/home)
- Tabs: S&P ES=F Live Prices · SPX Gamma Model · SPX Combo Strikes · SPX Absolute Gamma
- Right panel "Index Levels" per SPX/SPY/NDX/QQQ/RUT/IWM with a **Copy All** button. Example 2026-08-24 SPX (with /ES equivalents, +16 basis):
  8000 Large Gamma 1 · 7900 Call Wall · 7897 Combo 1 · 7797 Combo 2 · 7700 Volatility Trigger · 7700 Large Gamma 3 · 7629 Zero Gamma · 7600 Large Gamma 4 · 7598 Combo 4 · 7500 Put Wall · 7498 Combo 3 · 7000 Large Gamma 2
- Other tabs: SpotGamma Levels · Index Metrics · Support & Resistance
- Lower panels: **Squeeze Candidates** list (RBLX, RDDT, SIRI, SMR, BE, CIFR, COIN, MRNA, HOOD, MSTR on 8/24) and **VRP** tab; Events Calendar / Earnings / Earnings Chart.

## Integrations (/integrations) — tabs: TradingView · Thinkorswim · TrendSpider · Bookmap · NinjaTrader · Jigsaw · ESignal · Sierra Chart · EdgePro
- **Thinkorswim**: a downloadable thinkscript study file that "loads levels for ALL products"; **must be re-downloaded and re-pasted daily** (ToS limitation). Steps: Studies → Create → paste code → set Chart Settings > Time Axis > Expansion Area ≥ 20 bars so labels show.
- **TrendSpider**: add "SpotGamma Levels" from TrendSpider Tools Store → Market Overview > Index Levels > **Copy All** → paste into the indicator's Input Data box.
- Policy: sharing levels or personalized integration links = account termination.

## Equity Hub (/equityhub?sym=GEO), model selector "Total OI Model" (vs Synthetic OI)
- Views: Composite View · Put & Call Impact · Live Price & SG Levels · History · Risk Reversal · Fixed Strike Matrix · Term Structure · Volatility Skew
- Composite chart y-axis = "SG Acceleration Indicator" vs strike; labeled lines: Key Gamma Strike/Call Wall $35 · Hedge Wall/Put Wall $29 · Key Delta Strike $31 · Last Closing $32.72; footer: Gamma Hedge Est −697,276 · Largest Gamma Strike 09/18/2026 · Largest Delta Strike 01/15/2027; legends "Recent Activity" and "Position Size".
- Stat panel (GEO 8/25): Price 32.18 · Call Wall 35 · Put Wall 29 · Skew Rank 85.94% · IV Rank 11.57% · Call Gamma −20.53M · Put Gamma −2.28M · Top Gamma Exp 2026-09-18 · Top Delta Exp 2027-01-15 · Call Vol 46.97K · Put Vol 109 · P/C OI 0.27 · 1M RV 32.87% · 1M IV 45.13% · Garch Rank 9.17% · Options Implied Move $0.93.
- **Cross-check:** Squeeze Intel JSON 2026-08-24 for GEO has `cwall: 35.0, pwall: 29.0` — identical to SpotGamma Equity Hub → Squeeze Intel's GEX-wall layer is SpotGamma-sourced or same OI model.
- Bottom table "SG Scanners / Stock Scanners / All Symbols" — **5,020 rows**, columns: Symbol, Current Price, Previous Close, Stock Volume, 52W High/Low, Earnings Date, Key Gamma Strike, Key Delta Strike, Hedge Wall, Call Wall, Put Wall, Options Impact — with **Export** button. This is the daily bulk data path (no public API).

## HIRO (/hiro)
- Header: date, "Showing Pre-Market", Extended Hours toggle, 1d/5d, 5m, Total | Put/Call, Next Expiry toggle, All Trades toggle; universes: S&P 500 (combined SPX, SPY, XSP, ES=F) · Mag7 · S&P Equities.
- Right panel: Current HIRO 347M; 30-Day HIRO Range −12B : 17B; SpotGamma Levels (Hedge Wall 7700, Key Gamma 8000, Key Delta 7000, Call Wall 7900, Put Wall 7500); Trending tiles with per-ticker HIRO (e.g., NVDA −889.9M).
- Bottom: **Flow Data** table: Time, Symbol, Side (**ASK/BID/MID**), Buy/Sell, C/P, Strike, Volume, OI, Expiration, Size, Premium, Spot, Option Price, Flags (e.g., "Spread"), Bid. Also Contracts Data and Stock Screener tabs, Filters, Live Flow, Sync Time. Confirms aggressor sign comes from side metadata; MID fills are labeled and ambiguous.

## TRACE (/trace)
- "SPX Gamma Exposure and GEX by Strike — Market Makers"; Stability gauge (25%); dropdown Gamma (others: delta/charm pressure); GEX-by-strike bar chart left; 5-min heatmap of gamma $ notional by strike vs time right; positioning lens dropdown "Market Makers"; toggles: 0DTE GEX, Inverted, Key levels; date picker; timeline scrubber back several days.

## Scanners (/scanners)
- "Compass": 2×2 of IV Rank (x) × Risk Reversal Rank (y): Expensive Vol/Upside · Expensive Vol/Downside · Cheap Vol/Upside · Cheap Vol/Downside; Guided/Explorer views; watchlists + SG Scanners; Stock Details table with same level columns + Export.

## Not seen / unverified
- Account/plan page redirected to /home; exact tier name not captured (feature set implies Alpha).
- No API page; export is CSV via Equity Hub/Scanners tables.
