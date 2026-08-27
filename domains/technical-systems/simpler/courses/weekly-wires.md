# Weekly Wires 2022 (John Carter / QuantPivots) — distilled notes

Sources (archive `/tmp/sx/courses/Weekly Wires 2022 Strategy/`):
| tag | file | pages / size |
|---|---|---|
| [Slides p.N] | JC Weekly Wires - March 2022 - Class Slides.pdf | 191 pp (PDF page = printed slide number; ~40 pages are chart screenshots read as images) |
| [Classroom p.N] | Classroom Details_ Weekly Wires 2022.pdf | 3 pp (schedule + room rules) |
| [FAQ p.N] | John#U2019s Weekly Wires FAQ Doc.pdf | 3 pp |
| [ATR p.N] | John's Average True Range Setup.pdf | 4 pp |
| [EMA p.N] | John's EMA Settings.pdf | 4 pp |
| [Layout p.N] | John's Indicators and Chart Layout.pdf | 3 pp |
| [Plan p.N] | John's Trading Plan.pdf | 3 pp |
| [QPScans p.N] | QuantPivots Scans.pdf | 2 pp (p.2 blank) |
| [ScansTxt] | QuantPivotsWeeklyExampleScans.txt | 4 TOS share links |
| [Watchlist] | John's Watchlist - March 21, 2022 - Sheet1.csv | 66 rows × 13 cols, 17 named lists |
| [StopsXlsx cell] | Stops and Targets.xlsx | 1 sheet ("Sheet1", B2:H28) — target/stop calculator, NOT a trade log |
| [VigXlsx cell] | Vig Spreadsheet (1).xlsx | 1 sheet ("Sheet1", A2:J59) — 54-week compounding/wire-out projection, NOT a trade log |
| [Chat HH:MM Name] | WeeklyWires_Strategy_1812_ChatLog_03052022.txt | 2,475 lines, class-day chat (Lorna = ST moderator; JC posts once) |

Instructor: John F. Carter. Material date: class Saturday 5 Mar 2022 12–4pm CT; Pro live trading 22–23 Mar 2022 1–3pm CT; Elite live trading 28–29 Mar 2022 8:20–10:20am CT [Classroom p.1]. Tool included in all packages: ST_QuantPivots (TOS + TradingView only) [Classroom p.1][FAQ p.2][Chat 03:14 Lorna].

**What "Weekly Wires" means:** it is not an options structure — it is the *weekly wire-out of profits*. Goal = make 2.5% of account per week, then auto-wire a fixed slice (1%–2.5%) out of the brokerage account every Friday, "the weekly VIG" your "partners" demand [Slides p.45–47, 77–78][Plan p.1]. The trading engine underneath is: sell ATM vertical credit spreads / iron condors at QuantPivots levels (statistically-derived weekly/monthly range levels), plus cheap butterflies at quarterly levels, managed with a trailing *portfolio* (NLV) stop.

---

## 1. Thesis (instructor's words, briefly)

- Q4 2021 his "normal trades that have been working solid" stopped being consistent, so he investigated "the machines" [Slides p.16]. Claim: AI/algorithmic funds compute "actual" ranges (daily, weekly, monthly, quarterly, yearly, and intraday 30-min, 2/3/4-day) from years of price history, separately for up-moves and down-moves, and intervene when price moves "outside the norm of actual price action" — "This is when the machines attack" [Slides p.88]. They also watch levels 1 standard deviation beyond those [Slides p.93].
- "Do you know there are levels where if you go long or short, you have exactly a 7% chance of being right?" — the machines fade those; most traders lose because they buy/sell there [Slides p.86].
- ATR and Greeks-based expected moves compute the SAME number up and down; the machine ranges are asymmetric ("the pivots are generally not symmetric around the open") — this asymmetry is claimed as the edge [Slides p.88, 102].
- "The machines bring order to the markets... they keep prices contained within their sphere of influence" [Slides p.26]. "Instead of fighting the machines, we can join them" [Slides p.41]. Marketing hook: "On January 24th [2022], this turned into my first million dollar trade of 2022" — screenshot shows SPX P/L Day $1,362,220.00 and HD +$152,100 [Slides p.30].
- Business framing: "Trading comes down to a very simple formula" (formula slide is an image, unreadable) [Slides p.11]; "Know The Game. Take the Cash." [Slides p.12]; 80% of the time markets chop, 20% they trend — "The key is to NOT CARE because you have a system that creates consistency no matter what the market conditions are" [Slides p.62].
- Moderator disclaimer in chat: "it is a model for calculating the price pivot points. it then uses those to calculate the statistics on the points. we are not saying this is an AI machine" [Chat 03:29 Lorna].

## 2. Setup definition

### 2a. The indicator: ST_QuantPivots (internal study name on some screenshots: `ST_UniversalStatistics`)
- Parameter signature as it appears on chart headers: `ST_QuantPivots(WEEK, 30, 1.0, yes, yes)` / `(MONTH, 30, 1.0, no, no)` / `(DAY, 30, 1.0, yes, yes)` / `(QUARTER, 30, 1.0, no, yes)` / `(YEAR, 30, 1.0, yes, yes)` [Slides p.31, 33, 89, 92, 94–96, 98, 100, 111–115, 127, 135, 140, 143]. First arg = period; 30 = lookback (FAQ: "based on the average weekly moves over a 30 day period" [FAQ p.1]); 1.0 = SD multiplier ("he uses the default 1 sd" [Chat 03:49 Lorna]); the two yes/no flags are undocumented in the archive (likely show-stats / use-extended-hours; see §13).
- Five plots [Slides p.101]:
  - **H2** = 1 standard deviation above the average high print of the period
  - **H1** = the average high print over this period
  - **White line** = opening price of this period (chat: the light-blue straight line is "the midpoint of the pivots on the open"; the solid white line on John's charts is the 21 EMA, not a pivot [Chat 03:18–03:22, 04:13 Lorna])
  - **L1** = the average low print over this period
  - **L2** = 1 SD below the average low print
- H1 and L1 are computed independently, so pivots are asymmetric; "During sustained trend moves, the levels in the direction of trend will expand while the levels counter to the trend will contract" [Slides p.102].
- Levels are fixed for the whole period: monthly for the month, weekly for the week, daily for the day, hourly for "the next hour" [Slides p.92]; weekly levels are "generated at the sunday open for the week" (futures); for stocks "they dont have any data until the open" [Chat 03:33, 05:13–05:14 Lorna]. Quarters are calendar quarters, not options-expiry quarters [Chat 03:31 Lorna].
- Statistics labels (per level, over N periods in the loaded chart): `Touch > H1 : count : %`, `Close > H1`, `Touch > H2`, `Close > H2`, `Touch < L1`, `Close < L1`, `Touch < L2`, `Close < L2`, `Total Closes Inside H1/L1`, `Total Closes Inside H2/L2` [Slides p.98, 100]. Percentages are based on closes, touches are wicks [Chat 05:24 Lorna]. N = number of periods in the loaded chart data (e.g., 35 weeks on a "6 M 1D" AAPL chart; 359 days on a "360 D 1h" SPX chart) [Slides p.100, 98][Chat 03:57 Lorna]. Red box "insufficient data" = not enough history for the period chosen; for quarterly/yearly use a 10-year daily chart [Chat 04:10–04:25 Lorna][Slides p.115 shows the error on a yearly chart].
- Data settings: for stocks turn OFF extended-hours ("if you use overnight data on stocks you will get skewed results"); for futures (23-hr session) he uses overnight data; for indexes (SPX) extended hours checked, for equities unchecked [Chat 02:53, 02:55, 05:36–05:37 Lorna][Chat 03:56 Richard_ATX]. Not valid on tick charts (price-based model) [Chat 12:41, 05:42 Lorna].
- Alerts exist in the tool [Chat 03:44 Lorna]. Works on "anything you can chart on TOS" with enough data, including options price charts? — "correct. it does not [work on TradingView options]. Trading View does not have option data" [Chat 05:31 Lorna]; option-chart support on TOS not confirmed.

### 2b. Which period's levels, on which chart timeframe [Slides p.108–110, 128, 134]
| Levels | Use for | Chart to view on | Trend filter |
|---|---|---|---|
| Yearly | "BIG ANNUAL LEVELS (Indexes)" | monthly chart | — |
| Quarterly | "Huge levels for Huge turns"; butterfly targets | daily chart (p.109) / monthly chart + monthly 21 EMA for spreads (p.128) | monthly 21 EMA |
| Monthly | "Big levels for big turns" | daily chart (p.109); for spreads: weekly chart + weekly 21 EMA (p.128) | weekly 21 EMA |
| Weekly | "Medium levels for medium turns" — **his favorite** ("good for a full trading week") | daily, "but something like a 2 hour chart is better IMO" | daily 21 EMA |
| 4-day / 3-day / 2-day | (listed, no rule) | | |
| Daily | "Small levels for small turns"; substitute for floor-trader pivots; day trades / short-term targets on long calls & puts | hourly or 30-min chart | **NOT a recommended strategy for credit spreads** at daily or below |
| 4h / 2h / 1h / 30m … 1m | day-trading levels | 30-min or lower (2h levels) | |

- Rule: view on a timeframe SMALLER than the level period; levels do not change with chart timeframe; weekly levels won't render on a monthly chart [Slides p.109–110]. "As a rule of thumb, I'm looking at the time frame in which there is a squeeze setting up" [Slides p.109].
- Trend definition: 21 EMA baseline; price above and EMA sloping up = uptrend; a CLOSE above/below the 21 EMA "2 days in a row" = potential trend change [Slides p.18].

### 2c. Chart template (supporting docs)
- EMAs: 8 (yellow), 21 (white), 34 (magenta), 55 (cyan), 89 (red), optionally 144 (grey) and 200 (green) [EMA p.1].
- Three Keltner Channel instances at factor 1.0 / 2.0 / 3.0 ("John's 3 ATR setup"); length may be 21, EMA-based [ATR p.1–4].
- Core free indicators: EMAs (8, 21, 34, 55, 200), VolumeAvg, custom timeframes 39 / 78 / 195-min and daily [Layout p.1]. Premium: 3-ATR/Keltner, Squeeze Pro, Early In-N-Out Pro, Multi-Squeeze Pro, Voodoo Lines, Reversal Arrows (HOLB/LOHB), Ready Aim Fire Pro. TOS share link `https://tos.mx/F5XE5sa` [Layout p.2]. Moderator: he uses 10x bars and Early In-N-Out; not Heikin-Ashi [Chat 03:05, 04:32 Lorna].

## 3. Entry rules

### 3a. Put credit spreads (bullish income) [Slides p.126–128, 127 annotation]
1. Price above the 21 EMA on the **weekly** chart (when trading monthly levels) / daily 21 EMA (weekly levels) [Slides p.126, 128].
2. "Sell put credit spreads on initial tests of weekly or monthly L1 Levels and L2 Levels. Strong trends will hold L1. Bigger news based flushes can get tests of L2" [Slides p.126].
3. Strike: **at the money** short put — NVDA annotation: "when it is trading above the weekly 21 EMA, sell at the money put credit spreads 15 to 30 days out on tests of L1. If price pushes below 21 EMA, then switch and sell at the money call credit spreads at L1 15 to 30 days out. NOTE — you can set these up in advance" [Slides p.127]. Generic structure: sell the ~$100 put, buy the $95 put with stock at $100 ($5 wide) [Slides p.123]; TOS example: stock $101.50, sell $100 put / buy $95 put [Slides p.122].
4. Delta version of the same idea (bullish): "Sell a Delta 50 put, buy a Delta 30 put" or "Buy a Delta 50 call, sell a Delta 30 call" — "puts theta decay in your favor" [Slides p.71].
5. Sizing example: "$10 wide put credit spread for $3.75, buy it back at $1.25" ×10 lots = the weekly goal on a $100K account [Slides p.61].

### 3b. Call credit spreads (bearish income) [Slides p.131–135]
- Price below the 21 EMA (daily 21 EMA with weekly levels). "With QQQ below the daily 21 EMA on the weekly quant levels, moves into H1 and H2 can be used to sell call credit spreads, and yes it is ok to add a new at the money call credit spread at H2 and manage it separately" [Slides p.135].
- **Anti-chasing rule (verbatim):** "WE DEFINITELY ARE NOT NOT NOT selling call credit spreads on declines to L1 and L2 (chasing) and of course we aren't selling put credit spreads at those levels because the path of least resistance is lower. REMEMBER TO MAKE THIS EASY." Sideways at the level still wins [Slides p.135].
- Structure example: stock $98.50, sell $100 call / buy $104 call [Slides p.130]; text example sell 100C / buy 105C, credit 2.00 [Slides p.131 — note the slide's max-loss arithmetic is garbled, see §12].
- Chat relay: "that's what he said about not buying calls in the downtrend, though you might sell a PCS at L2" [Chat 05:23 Neil in FL].

### 3c. Iron condors [Slides p.137–141]
- Trend decides leg placement: "Downtrend as we have defined as price being below 21 EMA? Then use L2 as your level to sell the put credit spread and H1 as your level to sell the call credit spread. Why? Trend moves can hit the '2' levels in the direction of the trend but the retracements get stopped at the '1 levels' in the opposite direction of the trend" [Slides p.141]. (By symmetry, uptrend → sell puts at L1, calls at H2 — inference, not stated.)
- Generic: stock $124.50 — sell 115P/buy 105P, sell 140C/buy 150C [Slides p.137].
- AAPL worked example: "I sold puts at L2, which holds 93% of the time, and at H1, which holds 76.3% of the time, and let that roll into the following week where the levels became more advantageous" [Slides p.33, 140]. Weekly stats shown: 270 weeks, Close<L2 7%, Close>H1 23.7% [Slides p.33].
- He "doesn't typically do iron flies" [Chat 04:38 Josh relaying JC].

### 3d. Butterflies ("cheap lotto tickets" / "cheap seeds planted in advance") [Slides p.143–149]
- Target = a quarterly (or monthly) level; expiration matched to the end of the quarter: "Quarterly levels make great butterfly targets. Currently AMZN is in between L1 and L2. I like the idea of butterflies at each level to match the end of the quarter in terms of expiration date" [Slides p.143].
- "if you go out 30 days or so, you can get them REALLY CHEAP... Often risking half a percent to potentially make 4% or more" [Slides p.147].
- Structures: long call fly buy 100C / sell 2×120C / buy 140C with stock $94; long put fly buy 140P / sell 2×120P / buy 100P with stock $145 [Slides p.145–146]. TSLA: buy 990C / sell 2×1000C / buy 1010C, 7 DTE (18 Feb 2022), 0.25 debit, max loss $25, max gain $975, POP 3%, delta 0.27 [Slides p.148–149]. AMZN: +1 fly 1 APR 22 3075/3100/3125 calls @0.85, max profit $2,415, max loss $85 [Slides p.144].

### 3e. Directional trades using the levels (secondary)
- Squeeze-based longs/shorts with levels as targets: "When a squeeze runs out of momentum that is also a good time to exit longs and SHORT if we are against a key level. And then we just use the levels to exit" [Slides p.34].
- Join the machines at L2: "On January 24, I watched SPX gap down and test L2. Knowing there is only a 7.3% chance it would close below that level, I joined in with the AI machines as a buyer" [Slides p.31].
- General (non-QP) entry rules from the Trading Plan: squeeze required (monthly/weekly squeeze a bonus); price above the 34 EMA; stacked EMAs on daily; within 10% of 52-week/all-time high is "especially good" [Plan p.2].

### 3f. Timing
- "you can set these up in advance" (spreads at levels) [Slides p.127]; butterflies "planted in advance" [Slides p.144]. Weekly levels are known from Sunday open [Chat 03:33 Lorna]. No specific entry hour is given; the general plan lists favorite timeframes daily / 30-min / 195-min [Plan p.1]. Chat question "timing when you enter the IC... mid-point or leg in at H1/L1" [Chat 04:10 Ad_In] is not answered in text.

## 4. Exit rules

- **Credit spreads / iron condors:** immediately after fill, place a GTC buy-back at **80% of max profit** — "2.00 x .20 = .40 Multiply your credit by .20 and that is your target" [Slides p.125, 151]. Rationale: a $5 spread sold at 2.00 now at .40 = risking 4.60 to make .40 [Slides p.125].
- **Time stop:** "NEVER hold till day of expiration. TOO MUCH manipulation. If your target isn't hit by Wednesday of expiration week, just exit at current price" [Slides p.125]; Chapter 8 version: "if that isn't hit and we are 3 days to expiration, we exit" [Slides p.151].
- **Debit spreads:** target 70% of the width ($10 wide → $7.00); exit at 3 DTE if not hit [Slides p.151].
- **Butterflies:** "if we hit the target, we exit... hitting the target is enough" [Slides p.151].
- **Long calls/puts:** "there isn't much point in hanging on past L1 (for long puts) or H1 (for long calls). At the very least should take off half at these levels" [Slides p.151]. Time stop: "If your trade isn't profitable 25% into the expiration, cut it loose (i.e., if your long call expires in 12 days, and after 3 days it isn't profitable, cut it loose)" [Slides p.66].
- **Stops-and-Targets workbook (differs from slides):** credit spreads — "Target is 70% of max available profit", GTC close = credit × 0.3; "Stop is 50% of the max loss": stop-to-close = credit + 0.5×(width − credit) [StopsXlsx H6:H7, C7:C8, C11:C14]. Debit spreads — target 70% of width, GTC stop at 50% of debit paid [StopsXlsx C21:C26]. Sample inputs in the file: credit 2.06, width 2 (credit exceeds width, so the computed stop cells are negative/garbage — the sheet was saved with placeholder numbers) [StopsXlsx C6, C11, C12=-0.06, C13=-0.03].
- Exit spreads as spreads, the way you opened them [Slides p.133]. Exit rule for the AAPL IC: let it "roll into the following week" when levels improve [Slides p.33].
- General plan: stops "right outside the 2 ATR band on a daily chart"; exits at Fibonacci extensions / indicator weakening [Plan p.2].
- Commandments: "Don't be a dick for a tick"; "When you get the chance, feed the ducks"; "Don't lose your ass on a Friday" [Plan p.3].

## 5. Position sizing & risk

- **Goal:** 2.5% of account per week ("aggressive yet achievable... I would be very careful about going HIGHER") [Slides p.45–46]; Trading Plan says large account 2.5–5%/week, wire out 2.5% [Plan p.1]. ≈10%/month; $100K → $2,500/wk → $130,000/yr wired out uncompounded [Slides p.47].
- **Trailing portfolio stop (TPS) — "the most important tool in a traders toolbox":** initial stop 5% below Monday's NLV (100K → 95K); if hit, done for the week. Trail: Thursday NLV 109K → stop 109K × 0.95 = $103,550 (slide literally reads "109K x .05% = $5450 or $103,550" — a source typo for 5%); if hit Friday, liquidate everything and book +3.55% for the week; next week's stop is 5% below the new start [Slides p.59–60]. Hard stops are NLV-based, not per position [Slides p.58].
- **Sizing consequence:** a 10-lot $10-wide PCS at 3.75 can make the week's goal, but max loss −$6,250 would breach the 5% weekly stop; "When in doubt, TRADE SMALLER" [Slides p.61].
- **Portfolio shape:** max 5 positions (cut one before adding a 6th); 2 with the market; 1 against (e.g., QQQ puts vs. AAPL/GOOGL calls, "insurance"); 1 "honey badger" (stock uncorrelated to indexes); 1 non-correlated ETF (USO, GLD, TLT) [Slides p.57]. 1–2 positions is fine [Slides p.58]. Don't stack 5 "long tech" 10-lots [Slides p.61]; IBD tracks 197 industry groups — as of 5 Mar 2022 oil/energy/chemicals/ag/mining/shipping led [Slides p.68].
- Per-trade risk (general): "John risks up to 5% of his portfolio per trade" [FAQ p.3]; "My default risk for a trade is 5% of my account. I don't let the trade go to max loss" [Plan p.2]. Butterflies: "you don't need to risk more than a few hundred dollars" on $100K, ~0.5% to make 4%+ [Slides p.147].
- Account size: "Any account size" [FAQ p.2]; spreads need a margin account [Chat 04:41–04:43 Lorna].
- Wire-out: set an auto wire every Friday; "It can be 1%. Make 2.5%, wire out 1%" [Slides p.78]. Also prefer Section 1256 contracts (futures, options on futures, SPX/NDX/RUT/VIX options: 60/40 tax) — SPY/QQQ/IWM/DIA do NOT qualify [Slides p.75].
- **Vig Spreadsheet model** [VigXlsx]: inputs C2=0.05 (weekly gain), E2=0.025 (wire-out). Each row: balance B, gain C=B×0.05, post-gain D=B+C, wire E=D×0.025, next B=D−E. Start B3=100,000 [VigXlsx B3]. 54 rows (weeks). Outputs: ending balance B59 = **$346,958.46**; total wired out E59 = **$282,061.75**; combined G59 = **$629,020.21** [VigXlsx B59, E59, G59]. Check: net weekly factor 1.05×0.975 = 1.02375; 100,000×1.02375^53 = 346,958 ✓. Stray "1" flags in J8 and G25 are unlabeled.

## 6. Options structure preferences

- Instrument preference for consistency: "there is NO REASON to buy a straight call or straight put" — credit spreads (PCS, CCS, IC) are "way more forgiving, but limit your gains. BUT THAT'S OK WE JUST WANT 2.5%"; debit spreads/diagonals "a nice in between"; butterflies "low risk, high reward" [Slides p.67, 71]. Naked options rejected (gap risk, assignment, buying power) except naked puts to acquire stock [Slides p.119, 121].
- Strikes: short leg **at the money** at the level (PCS/CCS) [Slides p.122, 124, 127, 132, 135]; or delta 50 short / delta 30 long [Slides p.71].
- Width: examples $5 wide [Slides p.123], $10 wide [Slides p.61, 151], $1 wide QQQ IC (339/340C, 338/337P, 10 lots, 0.94–0.95 credit, 14 Mar 22 weekly, ~10 DTE) [Slides p.138], AAPL IC 5-wide wings (−177.5/+182.5 C, −165/+160 P, 100 lots, 1.10 credit, 18 Feb 22) [Slides p.139].
- DTE: credit spreads **15–30 days** [Slides p.127]; butterflies ~30 days [Slides p.147] or quarter-end expiry [Slides p.143]; live examples 7–10 DTE on weeklies [Slides p.138, 149].
- IV conditions: none stated. Only IV reference is TSLA IVx 62.4% (±56.60) on the butterfly screenshot [Slides p.149].
- Level preference by product: "The levels are particularly effective against broad indexes. SPY, SPX, ES... By doing options, we can add cheap insurance as a stop loss in case the news shakes things up" [Slides p.36]. H1/L1 "are the most important levels" [Chat 05:25 Lorna].

## 7. Scans / watchlists / checklists

- **QuantPivots scan recipe (verbatim steps)** [QPScans p.1]: Stock Hacker → clear filters → add filter → Study → Custom → thinkScript Editor tab → delete `ADXCrossover()` → type `ST_QuantPivots()` → in Inspector choose one of the **four Scan plots** in the Plot dropdown → make sure Aggregation matches the analysis period → set any customized parameters → run.
- Example weekly scans (TOS share links): Weekly H2 `http://tos.mx/egTj4zO`; Weekly H1 `http://tos.mx/pzEt64x`; Weekly L2 `http://tos.mx/KVzjc5a`; Weekly L1 `http://tos.mx/rxCL6Ao` [ScansTxt]. (Scans did not exist on class day: "we do not have any scans for it as yet"; TradingView cannot scan [Chat 02:00, 03:49 Lorna].)
- **John's Watchlist 21 Mar 2022** [Watchlist] — 17 lists (*** marks headers): XLY (AMZN TSLA HD MCD NKE LOW SBUX TGT BKNG TJX); XLC (FB GOOGL GOOG NFLX VZ TMUS CMCSA CHTR T DIS); XLP (PG PEP KO WMT COST MDLZ EL PM MO CL); XLE (XOM CVX COP EOG SLB PXD MPC WMB VLO OXY); XLF (BRK.B JPM BAC WFC MS GS AXP C SCHW SPGI); XLV (UNH JNJ PFE TMO ABT ABBV LLY DHR MRK BMY); XLU (NEE DUK SO D EXC AEP SRE XEL PEG AWK); XLB (LIN SHW APD ECL FCX NEM DOW DD CTVA NUE); XLRE (AMT PLD CCI EQIX PSA SPG DLR SBAC O WELL); XLK (AAPL MSFT NVDA V ADBE MA CRM CSCO AVGO ACN PYPL INTC QCOM INTU TXN AMD ORCL AMAT NOW IBM ADP ADI LRCX MU FIS FISV KLAC NXPI SNPS CTSH); XLI (UNP UPS HON RTX BA CAT GE MMM DE LMT); Biotech IBB (AMGN MRNA GILD REGN SGEN VRTX IQV ILMN MTD BIIB); IYT/Transports (UNP UPS CSX NSC ODFL UBER FDX LUV EXPD DAL); Big Cap 20 (CF NTR FMC CNQ MOS AA HAL APA DVN MRO OXY CLR COP CVX SU HES XOM VLO PXD EOG); Semis SMH (NVDA TSM ASML AMD QCOM MU TXN AVGO AMAT ADI LRCX INTC NXPI XLNX KLAC SNPS MRVL CDNS MCHP STM TER SWKS); Stocks that Funds are Buying (AOSL NOG ROCC EBC GNK BTU MNRL GDEN ZIM FLNG SD LFG DAC RELX GRIN SSL); IPO Leaders (EDR ZIM GFS HRMY); Simpler Short Interest (AAWW CORT CPE PCRX ZIM CARG QLYS CLF); IBD Sector Leaders (AMD MPWR NVDA TMHC CLFD); Rel Strength at New Highs (BLNG LXU MOS MUR TMST TRQ EQNR X CLF CMRE NUE STLD TGI PSTG SWCH TRTN LLY DE CME BOX); IBD 50 (CF MATX CLF MTDR AOSL AMPH CMC SITM NVDA ACLS ZIM CPE MP VRTX BLDR REGN BX TSLA DAR WCC CMRE ANET FMC WIRE SAIA ARES JBHT ONTO ATSG CSL KNSL ENPH ENTG MPWR REXR TMHC PCRX HZNP GLOB AVGO HRMY GWW PSA JBL PFE POWI FSK DAVA GSL LXU). JC in chat: "yes I think IBD is great" [Chat 03:03 JC].
- **Weekly plan questions to write out** [Slides p.56]: how much of account at risk; allocation trades vs cash; trade types; duration; when to hedge.
- Consistency checklist [Slides p.65, 70]: scale out at "easy targets"; setups must be "High Probability, Zero Chance for Disaster"; no "stocks of the day" [Slides p.69].
- Psychology checklist (Mark Douglas five truths, hide your P&L, FOMO vs JOMO) [Slides p.154–187].

## 8. Numbers & statistics quoted (source page; verifiability)

| Claim | Source | Note |
|---|---|---|
| 2.5%/wk goal; ≈10%/mo; $2,500/wk on $100K; $130K/yr wired uncompounded | Slides p.45–47 | arithmetic |
| $100K compounded at 2.5%/wk for 52 wks = $361,111.23 | Slides p.48 | 1.025^52×100K = 361,111 ✓ |
| 2.5% table ends $370,139.02 | Slides p.49–51 | = 53 weeks (1.025^53) ✓ |
| 3.5%/wk → $633,228.11; 5%/wk → $1,255,887.85 | Slides p.51 | do not match 52/53-wk compounding exactly (1.035^52=598K; 1.05^52=1,264K); unverifiable how built |
| "Real world" 4-week run: start $155,999.28; +$7,396 (+4.1%), −$2,433.25 (−1.5%), +$5,855.25 (+3.55%), +$6,565 (+3.9%); total $17,383, commissions $225, net $17,158, 10.98%/mo | Slides p.52 | unverifiable (no statements). Notes-writer stats from these 4 data points: win rate 3/4 = 75%; avg weekly P&L $4,345.75; max drawdown −$2,433.25 = −1.49% from the $163,395.28 peak (single losing week); total +11.14% — computed as sum/count of the four weekly P&Ls and peak-to-trough of the 5 balances |
| Jan 24 2022: SPX P/L Day $1,362,220; HD $152,100 | Slides p.30 | screenshot; unverifiable |
| SPX weekly (41 wks, 2 Feb 2022): Touch>H1 43.9%, Close>H1 31.7%, Touch>H2 24.4%, Close>H2 17.1%, Touch<L1 48.8%, Close<L1 22%, Touch<L2 19.5%, **Close<L2 7.3%**, inside H1/L1 46.3%, inside H2/L2 75.6% | Slides p.31 | tool output; reproducible only with the tool |
| /ES weekly (269 wks): Close>H1 25.7%, Close>H2 10%, Close<L1 14.1%, **Close<L2 6.3%**, inside H2/L2 83.6% ("93.7% chance the algos would step in as we approached L2") | Slides p.35 | tool output |
| AAPL weekly (270 wks): Close>H1 23.7%, Close>H2 10.4%, Close<L1 17%, Close<L2 7% ("L2 holds 93%, H1 holds 76.3%") | Slides p.33, 140 | tool output |
| AAPL weekly (35 wks): Close>H1 20%, Close>H2 14.3%, Close<L1 17.1%, Close<L2 5.7%, Touch>H1 42.9%, Touch>H2 20%, Touch<L1 37.1%, Touch<L2 11.4%; inside H2/L2 80% | Slides p.100, 103–106 | tool output |
| SPX daily (359 days, 22 Feb 2022): Touch>H1 38.4%, Close>H1 24.5%, Touch>H2 18.1%, Close>H2 10%, Touch<L1 37.9%, Close<L1 20.1%, Touch<L2 17.3%, Close<L2 8.9%, inside H1/L1 55.4%, inside H2/L2 81.1% | Slides p.98 | tool output |
| SPX daily (181 days, 30-min chart): Close>H1 24.9%, Close>H2 11.6%, Close<L1 20.4%, Close<L2 12.2%, inside H1/L1 54.7%, inside H2/L2 76.2% | Slides p.111 | tool output |
| SPX daily (187 days, hourly): Close>H1 24.1%, Close>H2 10.7%, Close<L1 18.7%, Close<L2 10.7%, inside H2/L2 78.6% | Slides p.112 | tool output |
| SPX monthly (69 mo): Close>H1 27.5%, Close>H2 8.7%, Close<L1 11.6%, Close<L2 7.2%, inside H2/L2 84.1% | Slides p.113 | tool output |
| SPX quarterly (44 q): Close>H1 29.5%, Close>H2 13.6%, Close<L1 6.8%, Close<L2 4.5%, inside H2/L2 81.8% | Slides p.114 | tool output |
| "exactly a 7% chance of being right" at certain levels | Slides p.86 | rhetorical; matches Close<L2 ≈ 6–7% above |
| 80% chop / 20% trend | Slides p.62 | unverifiable |
| Butterfly: risk ~0.5% to make 4%+; TSLA fly 0.25 debit, max gain $975 (39:1) | Slides p.147–149 | screenshot |
| DWAC: Mar $80 calls bought 14.00 Tue close, sold 20.00 into daily H1 next morning; +$27,600 open on 50 contracts; DWAC then fell $10 to L1 | Slides p.37–39 | screenshot |
| Per-trade risk up to 5% | FAQ p.3; Plan p.2 | stated |
| Weekly-wires vig model: 5% gain/2.5% wire × 54 weeks → $346,958 balance + $282,062 wired | VigXlsx B59/E59 | formula-verified |

**No trade log exists in this archive.** Neither workbook nor the CSV records trades; the only performance series is the 4 weekly P&Ls on Slides p.52 (stats above).

## 9. Worked examples

1. **SPX 24 Jan 2022 (long at weekly L2)** — SPX gapped down to weekly L2 (Close<L2 historically 7.3% over 41 wks); bought with "the AI machines"; screenshot P/L Day $1,362,220 [Slides p.30–31]. Structure not disclosed.
2. **/ES Jul 2021 (short after squeeze exhaustion, cover at L2)** — squeeze fired long then ran out; shorted against key level; "The ES closes outside of L2 only 6% of the time... 'Get the heck out'" as price approached L2 (~4232.75 Price Level 1); position screenshot: 1/50 JUL21 Wk4 4300/4350 call vertical (−100/+100) and +100 4275 puts; P/L Day $503,787.50, P/L Open $290,505 [Slides p.34–36].
3. **AAPL iron condor, 16 Feb 2022** — sold 100× 18 FEB 22: −177.5C/+182.5C, −165P/+160P at 1.10 credit (short strikes at weekly H1 175.63 / L2 160.95 area); 2 days in: P/L Day $700, P/L Open $8,700; "Not an exciting trade but definitely a low stress play over the course of a week" [Slides p.33, 139–140].
4. **QQQ iron condor order, ~4 Mar 2022** — sell 10× 14 MAR 22 weekly: −339C/+340C, −338P/+337P, limit 0.94 credit (mid .96) — an ATM $1-wide condor at the weekly levels (QQQ 337.30, below the daily 21 EMA) [Slides p.135, 138].
5. **NVDA put credit spread template (28 Feb 2022, NVDA 229.36, weekly 21 EMA 249.8)** — ATM PCS 15–30 DTE on tests of L1 while above weekly 21 EMA; flip to ATM CCS at L1 if below [Slides p.127].
6. **TSLA butterfly, ~11 Feb 2022** — +1 990C / −2 1000C / +1 1010C, 18 Feb 22 (7 DTE), 0.25 debit; target TSLA ≈ 1000 near expiry; max loss $25, max gain $975 [Slides p.148–149].
7. **AMZN quarterly-level butterflies, 4 Mar 2022 (AMZN 2912.82, quarterly L1 3040.12? / L2 2783.61, H1 3850.75, H2 4132.84)** — +1 1 APR 22 3075/3100/3125 call fly @0.85, max profit $2,415 [Slides p.143–144].
8. **DWAC, 1–2 Mar 2022** — multi-timeframe squeezes → bought Mar $80 calls at 14.00 (Tue close), sold 20.00 into daily H1 (101.94) next morning ("take the money and run"); DWAC tested daily H1 twice, failed, dropped $10 to L1 92.07 [Slides p.37–39].
9. **TSLA loss, ~4 Mar 2022** — anticipated daily squeeze firing long "up to and possibly a little through H2 on the weekly. The level held and I exited the position for a loss" [Slides p.40].
10. **/NQ weekly levels, 22 Feb 2022** — L1 13,630.63 held the overnight "death fall" for 6 hours; plan: rally into H1 14,211.08 "and if we get there for it to get sold HARD" [Slides p.92]. /ES weekly (22 Feb): H2 4419.96, H1 4383.15, open 4324.25, L1 4251.89, L2 4189.72; "I would expect any rally to 4383 to fail and get rejected" [Slides p.90, 95]. SPX daily 22 Feb: H2 4387.24, H1 4365.02, L1 4281.91, L2 4250.6 — move to H1 sold, move to L1 bought [Slides p.96].

## 10. Where SpotGamma / ORATS / TrendSpider plug in (notes-writer's mapping)

- **QuantPivots levels ≈ a range-statistics model** (average high/low print of the period, ±1 SD). Reproducible outside TOS: for each period compute open, mean(high−open) and mean(low−open) over the last 30 periods, SD of those, then H1/H2/L1/L2. TrendSpider (or Python on daily/weekly bars) can rebuild and backtest touch/close frequencies directly.
- **SpotGamma:** compare weekly H1/L1 with SpotGamma's Call Wall / Put Wall / Vol Trigger and Key Gamma Strikes; the "machines step in" narrative maps naturally to dealer hedging flows near large-gamma strikes. Test whether coincidence of QP L1/L2 with the Put Wall raises hold rates.
- **ORATS:** the 15–30 DTE ATM credit spread rule can be priced against ORATS implied move / expected-move vs. realized; and IV rank could be an added filter (none in the course). ORATS backtester can run "sell ATM vertical at L1 touch, close at 80% profit or Wed-of-expiry-week" directly if levels are exported.
- **TrendSpider:** 21 EMA slope/2-close trend filter, multi-timeframe squeeze, and H/L level alerts are all scriptable; the four scan plots (above/below H1/H2/L1/L2) become scanner conditions.

## 11. Testable hypotheses (falsifiable, event-defined)

1. H_asym: On SPX/ES weekly bars, mean(high−open) ≠ mean(low−open) over rolling 30-week windows, and the sign of the asymmetry predicts the following week's close direction better than chance (test: rolling 30-wk means, sign test, 2010–2025).
2. H_L2: P(weekly close < L2) for SPX ≈ 6–8% and P(close > H2) ≈ 10–17% out of sample (2022–2025), where L2/H2 are rebuilt per §10 (event = weekly close vs level). Reject if either frequency differs from the slide values by >5 points with n>150.
3. H_touch-fade: After the first intraweek touch of weekly L1 with price above the daily 21 EMA, the week closes above L1 ≥ 75% of the time (Slides p.126 "strong trends will hold L1"). Event = first touch; outcome = weekly close.
4. H_PCS: Selling an ATM 15–30 DTE put vertical at the first L1 touch (trend filter on), closing at 80% of credit or Wednesday of expiry week, has positive expectancy after commissions vs. selling the same spread on a random day (ORATS backtest, 2018–2025).
5. H_IC-trend: In downtrends (below 21 EMA), an IC with short put at L2 and short call at H1 out-performs a symmetric H1/L1 or H2/L2 condor on win rate and drawdown (Slides p.141).
6. H_TPS: Applying a 5% trailing weekly NLV stop to a simulated portfolio of these spreads reduces max drawdown by more than it reduces CAGR (i.e., improves MAR ratio) versus no portfolio stop.
7. H_day-levels: Daily H1/L1 touches on SPX 30-min bars are followed by a reversal of ≥0.25×(H1−open) within 4 bars more often than random touches of an equally-distant fixed-ATR band (tests "machines step in" vs. generic mean-reversion).
8. H_fly: Quarterly-level butterflies at ~30 DTE for ~0.5% risk have a hit rate high enough to be positive EV (need ≥1/8 hit at 4% payoff); testable on SPX/AMZN/TSLA with the quarterly levels.

## 12. Contradictions (within the archive and vs. other Simpler material)

- **Profit target:** Slides say GTC at 80% of max profit (credit × 0.20) [Slides p.125, 151]; Stops-and-Targets workbook says 70% (credit × 0.30) with a 50%-of-max-loss stop [StopsXlsx H6:H7]. Slides never define a per-spread stop (stops are NLV-based) [Slides p.58, 151].
- **Time stop:** "exit Wednesday of expiration week" [Slides p.125] vs. "3 days to expiration" [Slides p.151] (same thing for a Friday expiry, different for weeklies mid-week).
- **Weekly goal:** slides 2.5%/wk with warning not to go higher [Slides p.46]; Trading Plan 2.5–5%/wk and wire 2.5% [Plan p.1]; Vig workbook models 5% gain / 2.5% wire [VigXlsx C2:E2]; slide says wire "1%" [Slides p.78].
- **Trailing stop arithmetic typo:** "109K x .05% = $5450" — should read 5% [Slides p.60].
- **Call credit spread max-loss example garbled:** "sell $100 call, buy $105 put ... 100 − 95 − 2.00 = 3.00" [Slides p.131] — should be buy 105 call, max loss 105−100−2 = 3.00.
- **Per-trade risk 5%** [FAQ p.3; Plan p.2] vs. a 5% *weekly portfolio* stop [Slides p.59] — one trade at max loss can exhaust the weekly stop; slides acknowledge this [Slides p.61].
- **Indicator description:** FAQ says levels are "based on the average weekly moves over a 30 day period" [FAQ p.1] while slides use 30 *periods* of the chosen aggregation (30 weeks/months/quarters) [Slides p.101, 107].
- **Machines narrative vs. own moderator:** "we are not saying this is an AI machine" [Chat 03:29 Lorna]; slides say "the calculated levels that AI looks at" [Slides p.93].
- Vs. Carter's *Mastering the Trade*/other Simpler classes: this class de-emphasizes Squeeze/10x/RAF [FAQ p.1] but the trading plan and several examples still require a squeeze [Plan p.2; Slides p.34, 37, 40, 109].
- Vs. textbook option theory: "ATM credit spread 15–30 DTE" collects maximum extrinsic but has ~50% POP before the level edge; the class's 80%-of-credit target on an ATM spread is aggressive relative to common 50% targets — there is no stated IV filter, which most premium-selling literature requires.

## 13. Undisclosed / open questions

- Exact QuantPivots math (is "average high print" the mean of period highs relative to open? SD of what series? 30-period simple or exponential?) — chat: "these levels are calculated based on the MODEL... it calculates based on the price data" [Chat 02:53 Lorna]; not disclosed. Meaning of the two boolean parameters in `ST_QuantPivots(WEEK, 30, 1.0, yes, yes)`.
- Which of the "four Scan plots" correspond to which condition (above H1 / above H2 / below L1 / below L2 presumed from the share-link names).
- Entry timing within the day/week (open, mid-point, leg-in at H1/L1?) — asked, unanswered [Chat 04:10 Ad_In]. Whether to enter on touch or on a close back inside.
- Spread width rule (examples range $1 to $10 wide) and lot-size formula beyond "trade smaller."
- What happens when weekly and monthly levels conflict, or when shorter-period levels sit outside longer ones [Chat 04:10 Darryle] — unanswered.
- Actual trade records / win rate for the strategy: only the 4-week anecdote [Slides p.52] and screenshots; live-trading days (22–23, 28–29 Mar 2022) are not in the archive.
- Earnings handling for single-stock spreads (NVDA screenshot shows "earnings w news" flag, no rule).
- The "million dollar trade" structure on SPX (Jan 24) [Slides p.30] is not shown.
- Iron condor management when one side is tested (only "manage it separately" for an added CCS at H2 [Slides p.135]).
