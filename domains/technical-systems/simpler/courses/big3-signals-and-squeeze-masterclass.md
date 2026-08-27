# Taylor Horton — Big 3 Signals (Q3 2022) + Big 3 Squeeze Master Class Elite (Jul 2024) — distilled notes

Distilled 2026-08-26 from the two class archives. Instructor: Taylor Horton (Simpler Trading / "Focused Trades"). Two generations of the same system: the **2022 "Big 3 Buy/Sell Signals"** indicator (arrows + MTF labels, criteria = squeeze + 21 EMA + stacked EMAs + ADX/DMI, confirmed on the timeframe above) and the **2024 "B3 Squeeze"** rebuild (12-point score, white dot = A+, slingshot, ±3 ATR targets, score sheet).

**Sources and tags**
- `[SL pN]` = "BIG 3 CLASS SLIDES.pdf", 189 pp, class of 2022-07-23 (page numbers = printed slide numbers).
- `[CHEAT pN]` = "_Q3 2022 Taylor Buy Signal Class Cheat Sheet.pdf", 4 pp.
- `[REV pN]` = "BIG 3 REVERSALS.pdf", 15 pp (bonus, Aug 2022).
- `[BULL-CK]` / `[BEAR-CK]` = "Bullish Checklist.pdf" / "Bearish Checklist.pdf", 1 p each (pre-Big-3 "pre-flight" checklists).
- `[LINKS pN]` = "Taylor Horton's Big 3 Chart Links.pdf", 2 pp; `[INSTALL]` = install guide, 4 pp; `[THURS]` = bonus Thursday session links, 1 p; `[MV-PDF]` = "BIG 3 MARKET VIEW - PDF VERSION.pdf", 1 p.
- Workbooks (2022): `[MV.xlsx]` BIG 3 MARKET VIEW, `[MAXLOSS.xlsx]` MAX LOSS MAX PROFIT, `[POSSIZE.xlsx]` POSITION SIZING TEMPLATE, `[COMPOUND.xlsx]` TH - Weekly Compounding Sheet, `[SECTORS.xlsx]` Sector_and_Holdings_.
- `[CHAT 7/23/22 hh:mm]` = TaylorsBig3_1843_ChatLog_07232022.txt (Taylor posts as "T"; moderators Mirza, Mandy Gambell, STSaraJones, ST_Emilija).
- `[MC pN]` = "Big 3 Squeeze Master Class 1.pdf", 93 pp (Session 1, ~2024-06-29; trades dated May–Jul 2024).
- `[MC-CS pN]` = "B3 Squeeze Cheat Sheet.pdf", 36 pp (same content as MC, re-paginated).
- `[SCANS]` = "Bull_Bear Squeeze Scan Links.pdf", 1 p; `[WL]` = "Primary Watchlists.pdf", 1 p.
- `[SCORE.xlsx]` = "B3 Score Sheet.xlsx", sheet CORE WATCHLIST, dated 2024-07-01.

Image-only pages were read visually where they carried settings (21 EMA and Keltner input dialogs, scoring screenshots, score-sheet screenshot).

---

## 1. Thesis

- "Markets trade sideways and chop around 80% of the time – the other 20% of the time, they are making directional moves. The squeeze allows us to take entries in stocks right before they begin explosive moves … on ANY time frame" `[SL p32]`; repeated in 2024: "80% of the time, stocks are doing NOTHING (chop) … Trading WITHOUT a squeeze is a recipe for getting beaten up in the chop" `[MC p7]`.
- The edge is claimed to come from *conditioning* the squeeze on direction: "The key to trading the squeeze successfully is to stack the odds in your favor of the squeeze firing in your desired direction … by focusing on the right trend, structure, and momentum criteria" `[SL p39]`. "Big 3" = 1. Trend 2. Structure 3. Momentum `[MC p5]`.
- "A+ or NOTHING": the indicator prints only when "100% of our bullish OR bearish criteria lines up" `[SL p78]`; "90% WILL NOT cut it!" `[SL p69]`; "No buy or sell signal = NOT A+" `[SL p24]`. 2024 version: "IF THERE IS NO WHITE DOT, WE DO NOT HAVE A TRADE!!!! … A squeeze WITHOUT a white dot is NOTHING more than a 'glorified chop-fest'" `[MC p44–45]`.
- Design intent: "keep my opinions and emotions out … I don't want to think, I just want to react … Don't want to be reliant on just one time frame" `[SL p12]`; "Criteria > Timeframe" `[SL p13, p131]`.
- Reversion to the mean is the exit logic: "All stocks do is move away from, or back to, the 21 EMA … GOLDEN RULE: All markets revert to the mean at some point. This applies to every time frame!" `[SL p45–46]`; "take our profits into the strength BEFORE the RTM" `[SL p49]`.
- Claimed win rate: "achieving a 70%+ win rate trading squeezes with the right criteria is very achievable" `[SL p37]`; "90%+ of the trades I take are squeezes" `[SL p39]`.

## 2. Setup definition

### 2a. 2022 Big 3 Buy/Sell Signals (indicator: `st_big_3_signals_study.ts`, ThinkorSwim only) `[INSTALL p3]`

Five tools `[SL p26]`: (1) TTM Squeeze or Squeeze Pro, (2) 21-period EMA, (3) stacked EMAs, (4) ADX + DMI, (5) Keltner Channels.

| Ingredient | Bullish | Bearish | Source |
|---|---|---|---|
| Squeeze | present (any compression; bright label = mid-compression) | present | `[SL p70–71, p82]` |
| Trend | close above 21 EMA | close below 21 EMA | `[SL p70–71]` |
| Structure | 5 EMA > 8 > 21 > 34 > 55 > 89 ("positively stacked") | 5 < 8 < 21 < 34 < 55 < 89 | `[SL p53, p55]` |
| Momentum | ADX (white) > 20 = strong trend; DMI green (+DI) above red (−DI) | DMI red above green; slides label "ADX below 20 = weak trend" as the bearish picture | `[SL p58, p61–62]` |
| MTF | criteria met on this timeframe **and the timeframe above** | same | `[SL p85–87, p95–98]` |

- 21 EMA input dialog: price CLOSE, length 21, displace 0, show breakout signals No `[SL p41, image]`.
- Keltner 1 ATR: displace 0, factor 1.0, length 21, price CLOSE, average type EXPONENTIAL, true-range average type SIMPLE `[SL p65, image]`; 2 ATR identical with factor 2.0 `[SL p66]`. "+1/−1 ATR is the 'entry zone'; +2/−2 ATR is the profit-target for longs and shorts" `[SL p64]`.
- Cheat-sheet statement of the daily signal `[CHEAT p1, p3]`: a daily **buy** arrow needs Weekly: close > weekly 21 EMA (Trend), positively stacked EMAs (Structure), green 10x bars (Momentum) **and** Daily: daily squeeze, green 10x bars, positively stacked EMAs, ADX above 20, bullish DMI. Daily **sell** arrow: weekly close < 21 EMA, negatively stacked, red 10x bars; daily squeeze, red 10x bars, negatively stacked, **"ADX below 20"**, bearish DMI. ("10x bars" = Simpler's 10x Bars ADX/DMI bar-colouring study; the moderator confirms yellow 10x bars = ADX/DMI not aligned `[CHAT 7/23/22 12:38]`.)
- Signal ladder `[SL p87, p98]`: Daily = weekly+daily; 4h = daily+4h; 2h = 4h+2h; 1h = 2h+1h; 30m = 1h+30m; 15m = 30m+15m; 5m = 15m+5m. Timeframes on the shared grid: weekly, daily, 4h, 2h, 1h, 30m, 15m, 5m `[CHAT 7/23/22 12:51]`.
- Label colours `[SL p80; CHEAT p4]`: Dark green = bullish criteria met, no squeeze ("more useful for buying the dip"); Light/bright green = criteria + squeeze (mid-compression per `[SL p82]`, "THIS IS MY GO-TO SETUP"); Dark red / light red = bearish equivalents; Yellow = neutral. Cheat sheet also describes green/red/"white/blue" dots, the white/blue neutral dot "especially useful for timing oversold bounces" `[CHEAT p1]`.
- Works on anything chartable in TOS `[CHAT 7/23/22 14:47]` but **not** on tick or Renko charts `[CHAT 7/23/22 15:11]`; no watchlist columns existed for the 2022 version `[CHAT 7/23/22 16:22]`.

### 2b. Pre-Big-3 "pre-flight" checklists (still shipped with the 2022 class)

- Daily bullish `[BULL-CK]`: daily squeeze; positively stacked EMAs; "trading in the buy-zone"; positive histogram; sector has similar structure. Weekly bullish: positively stacked EMAs; above 21 EMA; positive histogram; sector similar; squeeze "a huge bonus, though not a requirement." "Our best swing trades will take place when a bullish weekly trend is behind us."
- Daily bearish `[BEAR-CK]`: daily squeeze ("if no squeeze on daily, lower time frames such as the 195-minute will suffice"); **neutral or** negatively stacked EMAs; trading within −1 ATR of the 21 EMA ("the closer the better"); histogram printing DARK BLUE or RED bars. Weekly bearish: neutral/negatively stacked; within −1 ATR of 21 EMA; dark-blue/red histogram; sector similar; squeeze bonus.

### 2c. 2024 B3 Squeeze (Master Class)

- **B3 Squeeze histogram**: "A modified version of the TTM squeeze, with custom compression + momentum settings. Blue dots = squeeze. Green dots = no squeeze (or the squeeze has fired)" `[MC p8]`. Settings not disclosed.
- **Momentum histogram**: "Based on custom MACD settings. Green line above zero = bull momentum increasing; Blue line above zero = bull momentum decreasing; Red line below zero = bear momentum increasing; Blue line below zero = bear momentum increasing [sic — decreasing intended]" `[MC p11]`. "No Momentum = No Gas!" `[MC p16]`. MACD parameters not disclosed.
- **Structure criteria (bull)** `[MC p25]`: 1. 8 EMA > 21 EMA; 2. 21 EMA > 50 SMA; 3. 50 SMA > 200 SMA; 4. positively stacked EMAs (5 > 8 > 21 > 34); 5. price > 21 EMA; 6. price > 50 SMA; 7. price > 200 SMA; 8. price > ATR trailing stop. Bear = all reversed `[MC p26]`.
- **Trend criteria (bull)** `[MC p30]`: 21 EMA, 50 SMA, 200 SMA each "trending HIGHER"; bear = each trending lower `[MC p32]`. Slope definition not disclosed.
- **Scoring system** `[MC p35–36]`: the 8 structure + 3 trend items plus 12. "Momentum > 0" (bull) / "Momentum < 0" (bear). Score printed on chart as "B3 SCORE: 12" next to an "A+ SETUP" label `[MC p37, image]`; BA 2024-06-28 daily showed "B3 SCORE: 1" `[MC p38, image]`.
- **A+ Squeeze = white dot** `[MC p42]`: "A+ Bull Squeeze = white dot + B3 score of +12 (ALL of the bull criteria for trend, structure, and momentum is met). A+ Bear Squeeze = white dot + B3 score of −12." "The white dot is our ENTIRE checklist for explosive squeezes, in one indicator" `[MC p44]`.
- **Signals** `[MC p18–20]`: green bar/arrow = B3 buy signal (short-term trend/structure/momentum), red = sell; "Green arrow on histogram = squeeze + buy signal". MTF labels: green = buy, red = sell, **gray** = neutral `[MC p21]` (yellow in 2022). Chart label row on the SPY example: "A+ SETUP | BIG 3 SCORE | BIG 3 SIGNALS | BIG 3 SQUEEZE | STRUCTURE | TRAILING STOP | TS = … | BULL TARGET = … | BEAR TARGET = …" `[MC p22, image]`.
- **Slingshot squeeze** `[MC p64, p66]`: Blue arrow = slingshot bull = "Squeeze + bull trend + bull structure; Momentum still < 0, but trying to cross positive. Should momentum cross ABOVE 0, this will become an A+ setup. This makes the slingshot signal a GREAT heads up." Orange arrow = slingshot bear (momentum > 0 trying to cross negative).
- **Watchlist columns** `[MC p63]`: Green A+ = A+ bull; Red A+ = A+ bear; Blue B3 = neutral squeeze; Green B3 = squeeze + buy signal; Red B3 = squeeze + sell signal; Light blue B3 = slingshot bull; Orange B3 = slingshot bear. Score columns B3:W, B3:D, B3:4h, B3:1H, B3:30m `[MC p39, image]`.
- Keltner (2024): factor **3.0**, length 21, CLOSE, EXPONENTIAL, TR avg SIMPLE `[MC p77, image]` — the green/red target lines are ±3 ATR `[MC p75–76]`.
- Timeframes `[MC p71, p73]`: swing = Weekly, 3-Day, 2-Day, Daily, 4-hour; day trade = 1h, 30m, 15m, 5m.
- Markets: US equities/ETFs/index options; futures used for "clues" (/ES /NQ /RTY /YM, Bitcoin futures) `[SL p166–168]`.

## 3. Entry rules

- 2022: "RULE 1: on any time frame, our goal is to take our entries at the 21EMA, and take profits before the RTM. RULE 2: regardless of the time frame of our setup, we want to aim to take entries as close to the DAILY 21EMA as possible" `[SL p51]`. "In a squeeze, the 21EMA is the 'launching pad'" `[SL p44]`.
- Bullish playbook = two trades `[SL p107]`: (1) the squeeze with a buy signal ("I WILL NOT GET LONG IN A SQUEEZE WITHOUT A BUY SIGNAL" `[SL p108]`), (2) buying the dip to the 21 EMA — "we ONLY buy the dip when our buy signals are printed" `[SL p123]`; "As soon as a stock LOSES our buy signal, we IMMEDIATELY stop buying the dip" `[SL p127]`. Bearish mirror: bearish squeeze, or short the rally to the 21 EMA ("STFR") `[SL p139–140, p147, p152]`.
- Neutral signal = "no trade (or an iron condor to profit from the chop)" `[SL p105]`.
- 2024: "Our goal should be to take our entries as CLOSE to the 21EMA as possible! This is what allows us to work a great R:R" `[MC p79]`. Step 3 of the process is an explicit R:R check `[MC p87]` with risk = distance to 21 EMA, reward = distance to +3 ATR line: MSFT 447 / 21 EMA 418 / target 465 → risk −29, reward +18 (reject); DIA 391 / 390 / 400 → −1 / +9 (accept); LRCX 1065 / 940 / 1140 → −125 / +75 (reject); WMT 68 / 66.50 / 70 → −1.50 / +2 `[MC p82–85]`.
- "RISK MANAGEMENT IN ONE QUESTION: 'If I was looking for a new trade, based on the current signals, would I buy this RIGHT HERE, RIGHT NOW??'" `[MC p81]`.
- Order types: all examples are limit orders on options/verticals (e.g., "BOT +1 ZM 100 15 JUL 22 117 CALL @5.50 LMT" `[SL p13]`). No laddering or timing-window rules given.

## 4. Exit rules

- 2022 targets: "+2/−2 ATR is the profit-target" `[SL p64]`; "For bullish trades, we want to take profits into the strength at +2ATR" `[SL p68]`; "At −2ATR, there is a growing probability of an eventual reversion to the mean" `[SL p67]`. Playbook slides widen it: "GOLDEN RULE: when a squeeze has our buy signal, there is a strong probability of a push into +2-3ATR … take profits at +2-3ATR REGARDLESS of the time frame" `[SL p109, p138, p141, p161]`.
- Squeeze duration heuristic: "When a squeeze fires, the move typically lasts 8-10 bars on any given time frame — Weekly 8-10 weeks, Daily 8-10 days, Hourly 8-10 hours. HINT: we are only looking to catch the push into OUR TARGETS!!" `[SL p38]`.
- 2024 targets: green line = +3 ATR above the 21 EMA, red line = −3 ATR; "the move from the 21EMA into the +3ATR extension is the 'easy' part of the move" `[MC p75–76]`.
- Stop (2024): "When we lose our white dots and price breaks BELOW the 21EMA, that is where I will cut my loss (at the latest)! The 'rocket ship' is no longer on the launching pad. It is NO longer an A+ setup" `[MC p80]`. Stop (2022): implicit — exit the playbook when the signal vanishes `[SL p127, p152]`. No scaling or time-stop rules stated.

## 5. Position sizing & risk

- `[POSSIZE.xlsx Sheet1]`: single row — ACCOUNT BALANCE 50,000 × {1%, 2.5%, 5%, 10%, 15%, 20%, 25%} = 500 / 1,250 / 2,500 / 5,000 / 7,500 / 10,000 / 12,500. No guidance on which tier applies to which setup.
- `[MAXLOSS.xlsx Sheet1]`: credit-spread calculator. Columns STOCK, CONTRACTS, ENTRY PRICE, SPREAD, WIDTH, VALUE `=(C*D)*100`, MAX LOSS `=(WIDTH−ENTRY)*100`, MAX PROFIT `=ENTRY*100`, EXIT PRICE, P&L `=VALUE−(C*EXIT)*100`. Example row: NOW, 1 contract, entry 2.80, "17 SEP 570/560P", width 10 → value $280, max loss $720, max profit $280, exit 0.25 → P&L $255. Note: "THE WIDTH OF THE SPREAD IS THE DIFFERENCE BETWEEN THE STRIKE YOU SOLD, AND THE STRIKE YOU BOUGHT."
- `[COMPOUND.xlsx Sheet1]`: STARTING BALANCE $1,000, WEEKLY GROWTH 5%, 50 rows/year × 5 years, `New = Start×(1+g)`. Cached values: week 1 → $1,050; year-1 end $11,467; year 2 $131,501; year 3 $1,507,977; year 4 $17,292,581; year 5 **$198,300,938**. Stray cells J128:O130 list tickers "GOOGL, DKNG, MA, V, FTCH 3 DAY, JMIA WEEKLY 21, ROKUWK21, FSLY WK50". Treat as an aspirational sheet, not a plan (see §12).
- Account-growth claim: "In just 3 months, this account grew 75% with $24,000 in gains. Starting point of $32k of capital. 100% checklist trades. 75% growth in 10-12 weeks" `[SL p18]`.
- No per-trade risk %, max positions, or drawdown rule is stated anywhere in either class.

## 6. Options structure preferences

- DTE by timeframe (identical for longs and shorts) `[SL p136, p159]`: Daily 30+ DTE; 4h 10-15+; 2h, 1h, 30m, 15m 5-10+; 5m 2-5+ DTE. "The biggest difference between big time frames and lower time frames is the 'speed' at which the trade unfolds" `[SL p135]`.
- Strikes `[SL p137, p160]`: buying calls/puts → ATM/ITM, "usually delta 70"; selling put/call credit spreads → ATM short strike.
- Structures used in examples: long calls/puts, ATM put credit spreads (bullish), call credit spreads (bearish), call butterflies (2024: SPX, NVDA 940/950/960, GOOGL, AMZN) `[MC p4, p51]`; credit spreads scored as "% of max profit" (TSLA 185/180 PCS 1.34 → 0.50 = "+60% of max profit" `[MC p62]`).
- 2024 process step 4: "choose strategy + DTE" `[MC p87]` — no IV condition anywhere.

## 7. Scans / watchlists / checklists

- **Daily Big 3 routine** `[SL p163]`: Step 1 indices with Big 3 labels; Step 2 sectors; Step 3 "market leaders"; Step 4 run the Big 3 scans. "As goes the markets, goes the stocks … work our bullish playbook aggressively when the indices meet our bullish criteria" `[SL p164]`.
- **Market View grid** `[MV.xlsx Sheet1; MV-PDF; SL p165–170]`: indices SPY, QQQ, IWM, DOW; futures /ES, /NQ, /RTY, /YM; sectors XLK (big tech), SMH (semis), XLF, XLV, XLE, XLU, XLI, IYT (transports), IYR (real estate), XLP, XLB, XLC, XLY, XBI. Market leaders: "AAPL, AMZN, TSLA, GOOGL, MSFT, GS, BAC, NVDA (to name a few)" `[SL p171]`. The xlsx is just the ticker column (Sheet2/Sheet3 empty) — the user fills in label colours by hand.
- **Sector holdings** `[SECTORS.xlsx Sheet1]`: 9 columns × 10 tickers each — XLK: BABA*, MSFT, FB, V, GOOGL, INTC, CSCO, AAPL, VZ, T; XLF: AXP, CB, WFC, BAC, C, JPM, GS, USB, MS, BRK.B; XLB: IP, LYB, SHW, APD, NEM, ECL, MON, PX, DWDP, PPG; XLE: PSX, COP, SLB, VLO, HAL, KMI, OXY, XOM, CBX, EOG; XLI: BA, CAT, UTX, MMM, UNP, UPS, GD, GE, HON, LMT; XLV: JNJ, GILD, ABBV, UNH, ABT, BMY, PFE, AMGN, MRK, MDT; XLY: SBUX, NFLX, MCD, DIS, CMCSA, AMZN, HD, NKE, PCLN, TWX; IYR: PLD, AMT, EQIX, WY, PSA, SPG, HCN, CCI, EQR, AVB; XLP: PG, KO, PEP, PM, WMT, COST, MO, MDLZ, CL, WBA. (*Stale c. 2017-18 constituents — MON, PX, DWDP, UTX, TWX, PCLN no longer exist; BABA was never in XLK.)
- **Bullish Big 3 Squeeze scan (TOS)** `[SL p173]`: "Squeezes; Above 21EMA (launching pad); Daily chart MUST be over 21EMA; Positively stacked EMAs; Bullish ADX + DMI." Links: bearish scan http://tos.mx/kGZVTaf, bullish http://tos.mx/ZdUB0aO, flex grid https://tos.mx/XWoPwpi, free chart share http://tos.mx/VqV9nJd `[LINKS p1]`. Changing timeframe: change every criterion's aggregation "except for the daily timeframe one for the 21 ma" `[CHAT 7/23/22 15:18]`. The scans work without owning the underlying indicators `[CHAT 7/23/22 15:57]`.
- **2024 scans** `[SCANS]`: "+12 Bull Squeeze Scan: http://tos.mx/!1GqYpPT3; −12 Bear Squeeze Scan: http://tos.mx/!XZP7uwJR — updated criteria for A+ squeezes … the primary scans I use going forward."
- **2024 primary watchlists** `[WL; MC p67–69]`: INDICES SPX, QQQ, DIA, IWM, RSP; SECTORS XLK, SMH, XLF, XLV, XLE, XLC, IYR, ARKK, XLU, XLB, IYT, XLI, IBB, GBTC; "MONEY MAKERS" AAPL, AMZN, NFLX, NVDA, GOOGL, MSFT, META, TSLA, AMD, AVGO.
- **A+ process** `[MC p87]`: "Step 1: find an A+ squeeze (using the watchlist columns or scans). Step 2: check the sector ranking on the spreadsheet. Step 3: check the R:R of the current entry. Step 4: choose strategy + DTE." Sector lookup via Yahoo Finance profile tab; ETF holdings via ETFDB.com `[MC p88–89]`.
- **B3 Score Sheet** `[SCORE.xlsx CORE WATCHLIST, 2024-07-01]`: TOTAL SCORE `=SUM(W,D,4H,1H,30M)` (max +60 `[MC p40]`), rows ranked. Indexes: QQQ 49 (12/12/10/8/7), SPX 38, DIA 27, IWM −7, RSP −26. Sectors: XLK 52, XLY 43, GLD 30, SMH 28, XLE 27, XLC 26, SLV 23, XLF 17, IYR 16, ARKK 14, GBTC 12, IBB 7, IYT 3, XLV −10, XLP −20, XLU −26, HYG −31, XLB −35, XLI −35. "BIG $": AAPL 58, MSFT 58, AMZN 56, AVGO 46, TSLA 45, GOOGL 36, NVDA 22, NFLX 22, META 17, AMD −31. (The slide version dated 6/26/2024 shows a different snapshot: SPX 51, QQQ 49, DIA 26, RSP −20, IWM −25; XLC 58, XLY 54, XLK 35 … XLB −28 `[MC p40, image]`.) It is a manually keyed ranking sheet — no trade log and no statistics live in any of the workbooks.
- Reversal checklist `[REV p7]`: "STEP 1: OVERSOLD ON WEEKLY CHART (= trading at −2ATR on the weekly `[REV p3]`). STEP 2: TRADING BACK ABOVE DAILY 21EMA. STEP 3: CANCELLATION OF ALL SELL SIGNALS (BEARISH TO NEUTRAL). STEP 4: LOWER TIME FRAME BUY SIGNALS (NEUTRAL TO BULLISH). STEP 5: LOWER TIME FRAME SQUEEZES." "GOLDEN RULE = OVERSOLD IS NOT ENOUGH!!" `[REV p2]`; BITO hit weekly −2 ATR in late May 2022 then fell "ANOTHER −36%" `[REV p4]`; SMH bottomed at weekly −2 ATR then rallied "more than 20% over the last 4 weeks" `[REV p5]`; Bitcoin was the live example `[REV p13–15]`.

## 8. Numbers & statistics quoted

| Claim | Value | Source | Verifiable? |
|---|---|---|---|
| Market chops vs trends | 80% / 20% | `[SL p32; MC p7]` | No definition of "chop"; unverifiable as stated |
| Win rate with criteria | "70%+ … very achievable" | `[SL p37]` | No sample given |
| Squeeze move length | 8–10 bars any timeframe | `[SL p38]` | Testable (H1) |
| Own trade mix | 90%+ squeezes | `[SL p39]` | No |
| Account growth | +75% ($24k on $32k) in 10–12 weeks | `[SL p18]` | No statements |
| Master-class track record | 33 A+ trades, 27 W / 6 L, 82%, avg win +60%, avg loss −33% | `[MC p3–4]` | Self-reported, ~2-month window; implied expectancy ≈ 0.82×60 − 0.18×33 ≈ +43%/trade — implausible as a steady state |
| Listed winners | SPX fly +100, AMZN CDS +30, GOOGL +60, WFC +20/+25, LMND +133, NVDA fly +100, NVDA +45, GOOGL fly +40, NFLX +165, TSLA +38, NVDA PCS +57, TMUS +50, META puts +46, COIN +50, AI +70, NFLX CDS +35, PG +36, GOOGL +42/+30/+50, TSLA PCS +24/+20, AMZN +77/+99, AMZN fly +80, AAPL +78 | `[MC p4]` | Self-reported |
| Listed losers | MCHP −24, TSLA −19, TMUS −20, MRK −56, LMND −47, PG −39 | `[MC p4]` | Self-reported |
| 2022 examples | CSCO 30m squeeze +15% in 2 days; QQQ 5m +80% in 2 days; COIN +80% in 2 days | `[SL p19–23]` | No fills shown |
| Score maximum | +60 (5 TFs × 12) | `[MC p40]` | Definitional |

Arithmetic checks on quoted trades: ZM 117C 5.50→8.20 = +49% (slide says +50%, "Leverage −$550/contract, Profit +$270") `[SL p13]`; MCD 245/250 CCS 1.85→0.78 = +$107, 58% of max profit, on $315 risk `[SL p57]`; WYNN 65/70 CCS 1.80→0.76 = +$104 on $320 max loss = 32% on risk, 58% of max credit — the slide's "Almost a 60% return" is return on max credit, not on capital at risk `[SL p102]`; AMZN put verticals: +6,900 +2,850 +855 +2,715 = +$13,320 ✓, "57% return" base undefined `[SL p15]`; NVDA 50× 520/515 PCS 1.67→0.40 = +$6,350 ✓ `[SL p16]`; TSLA 35× 650/645 PCS 1.67→0.24 = +$5,005 ✓ `[SL p17]`; ZM 110/105 PCS 1.60→1.04 (2022-06-22 09:47 → 06-24 15:38) `[SL p132]`.

## 9. Worked examples

- ZM 2022-07-07/08: 30-min squeeze, bought dip into the daily 21 EMA, "took profits on the push towards the target of +2ATR" `[SL p13, p44]`.
- MCD 2022-05-12→05-18: bearish daily squeeze, sold 10 JUN 22 245/250 call vertical @1.85, closed @0.78 `[SL p57]`.
- WYNN 2022-05-18→05-24: "Short the rally" — sold 17 JUN 22 65/70 call vertical @1.80, closed @0.76 `[SL p102]`.
- ZM 2022-06-22→06-24: lower-timeframe buy-the-dip via 15 JUL 22 110/105 put credit spread @1.60→1.04 `[SL p132]`.
- TSLA "to $850+?" flagged as a favourite setup for the week of 2022-07-25 `[SL p134]`; CSCO on the watch list `[SL p48]`.
- 2024 A+ examples `[MC p47–54]`: GOOGL 2-day A+ squeeze, 5 JUL 24 175C 5.00→6.50 (+30%); GOOGL 4-hour, 19 JUL 24 180C 4.68→7.04 (+50%); TMUS daily, JUN 21 162.5C 4.10→6.25 (+50%); META 5-minute bear, 7 JUN 24 460P 6.15→9.00 (+46%); NVDA 30-minute, 17 MAY 940/950/960 call fly 0.58→1.20 (+100%); NFLX 15-minute, 24 MAY 24 635C 3.55→9.35 (+165%); losses MRK JUN 21 135C 1.10→0.48 (−56%), PG 19 JUL 24 165C 5.20→3.15 (−39%). NFLX "had A+ setups on the daily, 2hour, 1hour, and 30m timeframes" `[MC p58]`; TSLA 2h/1h A+, 28 JUN 24 185/180 PCS 1.34→0.50 `[MC p62]`; AMZN weekly white dot + score 12 on 2024-06-24 at ~197 `[MC p37, image]`.

## 10. Where SpotGamma / ORATS / TrendSpider plug in (notes-writer's mapping, not Taylor's)

- **TrendSpider**: every 2022 criterion is expressible as a multi-timeframe scan (TTM squeeze on TF and TF-above; close > EMA21; EMA5>8>21>34>55>89; ADX(14)>20 and +DI>−DI) and the 2024 score as a 12-term sum in the scripting API; Keltner(21, EMA, ×1/×2/×3) gives the entry zone and targets; the Strategy Tester can run §11. The 8-EMA/50-SMA/200-SMA slope needs an explicit definition (e.g., MA > MA[n]) — Taylor never gives one.
- **ORATS**: use the DTE table (§6) to pick expirations and delta-70 strikes from the strikes chain; compare the ±2/±3 ATR target distance with the ORATS implied expected move for the chosen expiry — a target outside the implied 1σ is a low-probability target in the option's own pricing; IV rank/percentile decides long calls (low IV) vs ATM credit spreads (high IV), a decision Taylor leaves to taste.
- **SpotGamma**: for index/mega-cap A+ squeezes, Call Wall / Put Wall / Hedge Wall sit between the 21 EMA and the ±2-3 ATR line and are natural partial-profit points; HIRO direction at a squeeze release is an independent confirmation that dealers' hedging is pushing the same way; Taylor's Step 1 "check the indices" maps to the SG regime check (above/below Volatility Trigger). See simpler-spotgamma-course-notes.md §B.

## 11. Testable hypotheses (falsifiable, event-defined)

1. **8-10 bar rule**: for TTM squeeze releases (BB inside KC(1.5,20) → outside) on daily, hourly and weekly bars, the median bars from release to the first histogram inflection is in [8,10]. (Squeeze Ultra's own stats gave SPX daily avg post-squeeze run = 7 — prior evidence against.)
2. **Conditional fire direction**: daily squeezes meeting all 2022 bullish criteria on daily **and** weekly (close>EMA21, 5>8>21>34>55>89 stack, ADX>20, +DI>−DI) fire long (close 5 bars after release > release close) in ≥70% of cases vs ≤55% for unconditioned squeezes, S&P 500 constituents 2015-2025.
3. **+2 ATR before 21 EMA**: after a bullish signal with entry within 1 ATR of the 21 EMA, price touches KC(2.0) upper before closing below the 21 EMA at a rate materially higher than for random long entries with the same stop/target geometry.
4. **RTM after +2 ATR**: after a close above KC(2.0) upper, the probability of touching the 21 EMA within 10 bars exceeds the unconditional 10-bar probability (justifies "take profit before the RTM").
5. **Reversal checklist vs oversold-only**: weekly close ≤ KC(2.0) lower, then daily close > 21 EMA with sell signal cancelled → 20-day forward return is positive on average and beats entries taken on the weekly −2 ATR touch alone (BITO −36% case).
6. **Slingshot conversion**: the fraction of slingshot-bull prints (squeeze + score ≥ 11 with momentum < 0) that become white dots within 5 bars, and the forward 10-bar return conditional on conversion vs non-conversion.
7. **Score-sheet rotation**: top-quartile TOTAL SCORE sectors outperform bottom-quartile over the next 5 trading days (sign test on weekly snapshots).
8. **82% replication**: forward paper-trade every white-dot print on the 10 "money makers" for 6 months with the stated 21-EMA stop and +3 ATR target; reject the 82% / +60% / −33% profile if the win rate < 65% or avg-win/avg-loss < 1.2.

## 12. Contradictions with other Simpler material or textbooks

- **ADX sign for shorts**: the slides define ADX > 20 as "strong trend" for either direction `[SL p58]`, but the bearish momentum slides say "ADX (white line) below 20 = weak trend; DMI red above green = bearish momentum" `[SL p61–62]` and the cheat sheet's daily **sell** criteria require "ADX below 20" `[CHEAT p3]` while buy criteria require ADX above 20 `[CHEAT p1]`. Textbook ADX (Wilder) is direction-agnostic; requiring a weak-trend reading for shorts contradicts the "trend and momentum ingredient" rationale. Whether the code actually gates sells on ADX < 20 is undisclosed.
- **Target drift**: ±2 ATR `[SL p64, p68]` → "+2-3 ATR" `[SL p109]` → ±3 ATR lines with Keltner factor 3.0 `[MC p75–77]`. Master-class R:R examples use the 3-ATR line as "reward".
- **Structure definition drift**: 2022 requires a six-EMA stack 5/8/21/34/55/89 `[SL p53]`; 2024 requires 5/8/21/34 plus 8>21 EMA, 21 EMA>50 SMA>200 SMA and price above all three plus an ATR trailing stop `[MC p25]`. The pre-flight bearish checklist accepts "neutral or negatively stacked" `[BEAR-CK]`, which the slides forbid ("No positively stacked EMAs? NO TRADE!" `[SL p55]`).
- **MTF confirmation**: 2022 requires the timeframe above `[SL p85]`; 2024 A+ is a single-timeframe score of ±12 with MTF handled by the score sheet; the moderator also softened it: "not necessary to have everything moving in your favor on all time frames especially if you're on a 5 minute" `[CHAT 7/23/22 16:52]`.
- **vs John Carter's plan** (Options Flow / Sandbox archives): Carter's structure test is price > 34 (or 55) MA and 8>21>34>55 stack on the daily, stops "right outside the 2 ATR band on a daily chart" — i.e., Carter's stop sits where Taylor's 2022 *target* sits; Carter caps a single-trade risk at 5% and 20% of the account at risk, whereas Taylor's sizing sheet goes to 25% of account per trade with no rule attached.
- **vs Squeeze Ultra**: Ultra defines "ideal" as mid-tier compression only (BB between KC 1.0 and 1.5) with an 8/13/21 EMA stack; Big 3 2022 accepts any compression but labels mid-compression as the go-to `[SL p82]`; Big 3's "white dot" and Ultra's "white label/arrow" are different indicators with different gates.
- **Compounding sheet**: 5%/week compounding to $198M in 5 years `[COMPOUND.xlsx]` contradicts every risk statement in the Simpler risk material (2% per trade, drawdown control) and the instructor's own 82%/+60%/−33% record would not produce it after sizing.
- Textbook: Keltner channels are usually built on a 20-period EMA with ×1.5 or ×2 ATR; Taylor uses length 21 with ×1/×2 (2022) and ×3 (2024) — consistent with Carter's "Mastering the Trade" conventions, not Chester Keltner's.

## 13. Undisclosed / open questions

- Big 3 indicator source is not in the archive; the exact ADX/DMI period, squeeze compression setting, and whether "10x bars" colour is the momentum gate are unknown.
- B3 Squeeze (2024) "custom compression + momentum settings" and the MACD parameters of the momentum histogram are not disclosed `[MC p8, p11]`; nor the ATR trailing-stop parameters (Taylor's separate "ATR Trailing Stop" PDF is only a TOS share link).
- **Score arithmetic**: with 12 criteria each scored ±1 the total would always be even, yet the score sheet shows 11, 9, 7, 5, 3, 1, −1, −5, −11 `[SCORE.xlsx; MC p39–40]` — so each criterion must have a third (0) state or unequal weights. Not explained.
- "Trending higher" for the 21 EMA / 50 SMA / 200 SMA has no lookback definition.
- "Trading in the buy-zone" `[BULL-CK]` is undefined (probably within +1 ATR of the 21 EMA per the bearish sheet's "within −1ATR").
- Why the bearish sheet allows a 195-minute squeeze as a substitute for a daily squeeze, and whether the indicator does the same.
- No position-sizing rule ties the 1%-25% tiers to setup grade; no max concurrent positions; no earnings/event filter; no liquidity filter for the scans.
- No out-of-sample or backtest evidence for the 70%+ / 82% claims; the 33-trade log has no dates, sizes, or account-level P&L.
- Whether the +12/−12 scans `[SCANS]` require the white dot (squeeze) or only the score.
- Session 2 (day trading incl. 0DTE) and Session 3 (game plan) of the Master Class `[MC p92–93]` are not in the archive; nor are the six 2022 Thursday bonus sessions (YouTube links only `[THURS]`).
