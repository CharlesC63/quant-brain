# JC's Sandbox Strategy (Quant Pivots + Quick Hits), Q3 2023 — distilled notes

Sources (archive `/tmp/sx/courses/Sandbox Strategy/` and `.../Sandbox Strategy Live Trading/`; the seven PDFs in the Live Trading folder are byte-identical (md5) to the Strategy folder, so only the chat log is unique to it):
- `[SLIDES pN]` = "Sandbox Strategy Class Slides.pdf", 199 pp, John F. Carter, class 2023-09-23 (≈70 image-only chart pages OCR'd; page cites below are PDF page numbers)
- `[GUIDE pN]` = "Sandbox Trading Guide.pdf", 17 pp, dated 2023-11-09 (post-class rules doc; 7 image pages OCR'd)
- `[PLAN pN]` = "John's General Trading Plan.pdf", 3 pp · `[LAYOUT pN]` = "John's General Indicators and Chart Layout.pdf", 3 pp · `[EMA pN]` = "John's EMA Settings.pdf", 4 pp · `[ROTFAQ]` = "RotationIndicatorsFAQ.pdf", 2 pp (Eric Purdy, indicator author) · `[SETUPS]` = "How to create John's Chart Setups.pdf", 1 p (link list) · `[INFO pN]` = "Classroom Details Info Sheet JC Quick Hits.pdf", 3 pp (the Sandbox class info sheet despite the filename)
- `[CHAT t]` = "Sandbox_1888_ChatLog_10132023.txt", 1,422 lines; 1,402 of them are from class day 9/23/2023 (JC = 86 lines, Lorna = 215). Times CT.
- Instructor: John Carter. Moderators: Lorna, Mandy Gambell. Indicator author: Eric Purdy (Quant Pivots, Squeeze/Trend Rotation, HTF EMA).

Related note: the Quick Hits tools this class assumes are documented in `quick-hits.md` (same folder).

## 1. Thesis
- "The machines bring order to the markets … they keep prices contained within their sphere of influence." Algos step in when price moves "outside the norm of actual price action" — and those norms are computed from *actual* historical high/low ranges, not ATR or option-implied expected moves, because "ATR and Expected Moves calculate the SAME NUMBER whether the move is up or down" `[SLIDES p8, p21]`.
- Quant Pivots (QP) plot those algo levels; the trade is to *fade* the crowd at the outer levels: "Instead of buying calls at H2, I now sell call credit spreads. Instead of buying puts at L2 I now sell put credit spreads … waiting for the crowd to get too enthusiastic or too panicky AND THEN stepping in … in the opposite direction of the crowd." `[SLIDES p13]`; "Friends Don't Let Friends Buy Calls At H2" `[p15]`; "You want to lose money 94% of the time? Buy calls when a stock hits weekly H2!" `[p11]`.
- Quick Hits (QH) multi-timeframe rotation signals supply the *timing* at the level; the discipline rule is "Quant Pivot + Quick Hit is your disciplined trade and only trade." `[GUIDE p3]`
- Income goal framing: 2.5%/week (≈10%/month) with a trailing 5% portfolio stop, wire out profits ("weekly VIG") `[SLIDES p160–161, p173–174, p192]`; for day trades, 1%/day is "done for the day" `[p82]`.

## 2. Setup definition
**ST_QuantPivots levels** `[SLIDES p27–29]`:
- H2 = 1 standard deviation above the average high print of the period; H1 = average high print of the period; White line = period open; L1 = average low print; L2 = 1 SD below the average low print. Highs and lows are averaged independently, so pivots are asymmetric around the open; in sustained trends the with-trend levels expand and counter-trend levels contract `[p29]`.
- Marketing text: levels "based on the average weekly moves over a 30 day period … statistics tell you the probability of closing below or above each Pivot level … not symmetrical" `[INFO p1]`.
- Settings seen on charts: `ST_QuantPivots(WEEK, 30, 1.0, yes, yes)` `[SLIDES p11, p20]`, `(MONTH, 30, 1.0, no, no)` `[p22, p25]`, `(QUARTER, 30, 1.0, no, yes)` `[p19]`. Settings dialog `[p43]`: analysis period (Day/Week/Month/Quarter/Year), averaging period = 30, "year quarter averaging period" = 10, N standard deviations = 1.0, show next period projections (JC: "Turn this to yes"), show statistics, show all periods, show errors. JC: "30 day is preferable as you have more data for the quant pivots to calculate" `[CHAT 4:22 PM]`.
- Timeframe ladder `[p34]`: Yearly = "BIG ANNUAL LEVELS (Indexes)"; Quarterly = "huge turns"; Monthly = "big turns"; Weekly = "medium turns"; 4d/3d/2d; Daily = "small turns"; 4h/2h/1h = "day trading levels"; 30m/20m/10m/5m…1m. Levels are fixed for their period (monthly for the month, weekly for the week, daily for the day, hourly for the next hour) `[p24]`. "I've found the monthly, weekly and daily levels to be incredibly solid." `[p24]`; "My favorite levels are the weekly." `[p23]`; "at the end of the day I REALLY like the 2H on SPX and 4H on ES" `[p74]`.
- Next-period projections: near the close the projected next-day levels are used to place overnight iron condors at L2/H2 `[p44]`.

**Quick Hits tools used** (`[INFO p1]`, details in quick-hits.md): Squeeze Rotation (6-TF squeeze histogram), Trend Rotation Reg (6-TF MACD 3/10 "regular"), Trend Rotation SD (same, SD-based levels). Chart strings: `ST_Trend_Rotation_Reg(HTF2, 3, 10, EXPONENTIAL, 6, HOUR, THIRTY_MIN, …)` on 5m `[p54, p73]`; `ST_Trend_Rotation_Reg(HTF3, 3, 10, EXPONENTIAL, 6, MONTH, WEEK, FOUR_DAYS, THREE_DAYS, TWO_DAYS, DAY, yes)` on daily `[p40, p44]`; `ST_Trend_Rotation_Reg_Signals(3, 10, 2.0, EXPONENTIAL, CLOSE, 6, HOUR, THIRTY_MIN, TWENTY_MIN, FIFTEEN_MIN, TEN_MIN, FIVE_MIN, 2, , 20X, 1.5, 2, …)` on 5m `[GUIDE p13]` — i.e. MACD(3,10) EMA, turn threshold 2.0, six TFs, "20X" = the 20-minute zero-cross label. On the 2m NDX chart a `_MODIFIED_041523` variant with threshold 0.0 and TFs 30/20/15/10… `[GUIDE p14]`.
- Dot/arrow semantics `[ROTFAQ]`: darker dots/arrows = smaller TF, brighter = larger; "Turn Threshold" filters turns near zero (higher = fewer dots; must be tuned per chart for Squeeze/Trend Reg; Trend SD threshold is in SD units so one value works everywhere); an HTF arrow is not fixed until that HTF bar closes; bar colours are the amalgam of all TFs and repaint until HTF bars close.

**Higher-timeframe EMA imports** (`ST_HTF_EMA`): `(21, 30M, 1.0, no, yes, no, THIRTY_MIN)` and `(8, 15M, 0.75, no, yes, no, FIFTEEN_MIN)` `[SLIDES p36, p44]`; `(5, Daily, 1.0, …)` on 30m `[GUIDE p7]`. Third input = % band (1.0% around 21 EMA 30m, 0.75% around 8 EMA 15m — the "1% bands" of Quick Hits). Labels "Pct From Daily EMA5 / 15M EMA8 / 30M EMA21 / 60M EMA50" sit on the chart `[SLIDES p54–65]`.

**Chart layouts** (the "5M Trio" grid) `[SLIDES p54–55, p68–74; GUIDE p7; SETUPS]`:
- 30M chart (ES/NQ): Daily 5, 8, 21 EMA imported; Daily Keltner 2.0 ATR on 21 EMA; Weekly Quant Pivots; QH rotations at 30, 60, 120, 240, D, 2D with the "thick line" = 2H (120); Squeeze; RAF Pro; "21 variable EMA red/green/neutral"; bars coloured to the 2H rotation `[GUIDE p7; SLIDES p71]`. "This gives us our roadmap of the day. Are we buying the dips or are we selling the rips?" `[GUIDE p5]`.
- 5M chart (SPX): Daily + 2H QP (ES: Daily + 4H QP); QH rotations 5/10/15/20/30/60; bars coloured to the 20M rotation; RAF Pro; volume. Middle 5M panel: 2.0 and 2.0 ATR hourly Keltners, 8 EMA 15M, 21 EMA 30M, major Voodoo lines, 10X bars, Sam HiLoPRO, Squeeze Pro, EMA-distance tabs; ES version uses VWAP with 2.0 SD bands `[SLIDES p54–55]`.
- 2M chart: Henry's Trailing ATR, Key Time of Day, Quick Hits, Micro Voodoo lines, candlesticks `[p54–55]`.
- Internals: $TICK, A/D, VIX, TNX, DXY, cumulative tick, POC, VWAP on ES/NQ `[p69]`; defaults SPX, NDX, NQ, ES ("I tend to use the ES/NQ for stocks since it has VWAP and volume") `[p68]`.
- Shared items: tos.mx/jkgGSve (tick chart), tos.mx/mCiurP9 (internals), tos.mx/lfIgODV (comparative tick); intercom articles 8393016 (3-panel 5m SPX QH+QP), 8393078 (dual-panel 30m futures), 8376954 (3-panel QP), 8404361 (3-panel SPX Trend Rotation) `[SETUPS]`; JC in chat: tos.mx/EPXskSw, tos.mx/ShefsfK `[CHAT 3:17, 3:27 PM]`; general style tos.mx/F5XE5sa `[LAYOUT p2]`.
- Standard JC EMAs 8/21/34/55/89 (+144, 200) `[EMA p1]`; the layout doc lists 8/21/34/55/200, VolumeAvg, custom 39/78/195-min charts, Squeeze Pro, Early In-N-Out Pro, Multi-Squeeze Pro, Voodoo, Reversal Arrows, RAF Pro `[LAYOUT p1–2]`.

**Markets**: SPX 0DTE/next-day spreads (primary), ES/NQ futures, NDX ICs; QP works on stocks (AAPL, TSLA, NVDA, QQQ examples). "I focus on SPX and NDX" `[CHAT 3:20 PM]`.

## 3. Entry rules
**Core rule** `[GUIDE p2–3]`: (1) Wait for a QP level (L1/H1/L2/H2). (2) Wait for a QH signal (Turn = green/red arrow; Cross = white arrow / 20X zero-cross label). (3) Take the trade. Level with no signal "will work a good amount of the time, but you could also be stepping in front of a freight train" (JC's NQ loss that week); QH turn with no level "is often short lived and will absolutely encourage over trading." "Fewer trades = fewer mistakes = fewer distractions = more money." `[GUIDE p3]`

**Daily checklist** `[GUIDE p8–9]`:
- Bullish day trades: 30M chart UP (price above daily 5/8/21, stacked); 8 EMA 15M above 21 EMA 30M; 20M momentum above zero (or below but turned green). Plan: bullish trades on pullbacks to QP levels after a confirmed QH signal; if unsure check the trailing ATR.
- Bearish: mirror (30M DOWN; 8<21; 20M below zero or above and turning red); bearish trades on rallies to QP levels after a confirmed QH signal.
- Mixed (MAs crossed, low vol): iron condors / iron flies, same day or next day `[GUIDE p9]`.
- 5M bias: if 8 EMA 15M > 21 EMA 30M focus long (put credit spreads, call debit spreads, long futures); vice versa. When 5M and 30M disagree, day-trade with the 5M ("path of least resistance") but expect rollover `[GUIDE p6, p10–11]`. "Often times when the 8EMA crosses the 21EMA, it is a major signal" `[GUIDE p11]`.
- "Don't Be A Dumb Ass" (DBAD) signal = 20X label when the 20-minute rotation crosses zero: below zero and red → no reason to go long; above zero and green → no reason to short; turns from red to green below zero are OK only if the 30M daily 5/8/21 are stacked positive `[GUIDE p12–13]`. Henry's trailing ATR: don't buy while the ATR bar is negative (purple, above price) or short while positive (light blue, below) `[GUIDE p14]`.
- Which timeframe's turn: "cross of the 20 minute time frame" `[CHAT Lorna 2:38 PM]`; "close of that ES bar with the green arrow yes" (entry on bar close) `[CHAT 4:18 PM]`; "if it is going to blow through you won't get any entry signals" `[CHAT 4:14 PM]`; "on a 5M chart … basically always fading, never chasing" `[CHAT 4:00 PM]`.
- Top-down `[SLIDES p70]`: where are weekly/monthly QP levels; are the QH trending higher/lower; above/below zero; has the 3D recently crossed ("When the 3D is above zero, much safer to buy the dip").
- Volume filter: "If you sell off into L2 or rally into H2 on average or low volume it is very high probability to fail (meaning it will be a good trade)" `[CHAT 4:20 PM]`.
- Level touch not required: "my favorite is when it doesn't quite touch L2, but I'm timing it with QH" `[CHAT 4:13 PM]`; at L2/H2 "will get in half at that level as I have faith in the level" `[CHAT 4:10 PM]`; "I do scale in, typically start with half size then have another bullet in the gun" `[CHAT 4:25 PM]`.
- Squeeze interplay: "never fight the squeeze" — if a 30M squeeze on SPX/ES has fired, go with it or wait; those days push through and close beyond 2H H2/L2 `[SLIDES p77]`. "a 5M or 30M squeeze is always useful and will typically take us to a 2H or 4H L2 or H2 level" `[p56]`. "Squeezes are good in between H1 and L1 as squeezes can take us to L2 and H2" `[p13]`.
- Instrument choice by signal colour: bar/label "red = bearish so sell call credit spreads, green = bullish so sell put credit spreads" `[CHAT 4:33 PM]`.

**Swing-level rules** (weekly/monthly QP) `[SLIDES p94, p96, p102–103, p109]`:
- Put credit spreads: price above weekly 21 EMA; sell on initial tests of weekly/monthly L1 and L2; "Strong trends will hold L1. Bigger news based flushes can get tests of L2." Monthly levels → weekly chart + weekly 21 EMA; weekly levels → daily chart + daily 21 EMA; quarterly → monthly chart + monthly 21 EMA. Daily levels and below are NOT for this (day trades / short-term targets only).
- Call credit spreads: mirror (below 21 EMA; sell into H1/H2; OK to add an ATM CCS at H2 and manage separately; never sell CCS on declines to L1/L2 = chasing) `[p103]`.
- NVDA example: above weekly 21 EMA → ATM PCS 15–30 DTE on L1 tests; below → ATM CCS at L1 15–30 DTE; "you can set these up in advance" `[p95]`.
- Iron condors by trend: downtrend (below 21 EMA) → PCS at L2, CCS at H1, because with-trend moves reach the "2" levels but retracements stop at the "1" levels `[p109]`.
- End-of-period: "If we are at L2 on the last day of the month – I'm fine waiting for the next month to setup" `[CHAT 3:19 PM]`.

**Time-of-day plays** `[SLIDES p76, p81]`:
- 10:30 CT: sell a 25- or 50-point-wide ATM iron fly, buy back 1:30–2:00 CT.
- Cheap OTM call debit spreads on early moves to Daily L1/H1 ("good place for reversals").
- 10 minutes before the close: IC at next day's projected Daily H2/L2, target 50% of credit; also "beginning of the day setup an IC at the H2 and L2 levels, look for 50%."
- Thursday: IC at next week's projected weekly H2/L2 (or delta 30 if not projectable), $10–25 wide SPX ($1–2.50 SPY), buy back Tuesday, reload Thursday; "TH/T iron condor using Friday expiration – I will do that in all market conditions" `[GUIDE p5]`.
- Iron flies/condors also when 30M MAs stacked positive near the 2.0 ATR band and/or VIX < 20; VIX > 20 = "generally in a downtrend on the 30M and the moves can be crazy" `[GUIDE p5]`.
- Expiration by level TF: "2H and 4H 0DTE, daily typically next day expiration. Weekly would be end of that week, monthly … end of that month" `[CHAT 3:45 PM]`.
- Strike placement: at H1 sell the CCS at H2 "to give yourself some breathing room"; at H2 sell ATM (mirror for L1/L2) `[p81]`; "he sells at the money spreads" `[CHAT Lorna 2:23 PM]`; credit minimum "25% of the spread. So $10 wide I want at least $2.50 credit" `[CHAT 3:51 PM]`.

## 4. Exit rules
- Default credit-spread target = 40% of the credit: sell $4.00, GTC buy-back at $2.40 `[SLIDES p81]`; live example: 3.25 credit → exit order 1.95 "which is 40% of the 3.25 credit. Default target" `[CHAT 4:28 PM]` (note: 1.95 = 60% *of* the credit; "40%" means the profit fraction). ICs: 50% of credit `[p42, p76, p81]`. Iron flies: bought back between 1:30–2:00 CT `[p76]`.
- Signal exit: "once you see red arrows and red bars no reason to be in it any longer" `[CHAT 3:56 PM]`; "if bars in that case go back to red I throw in the towel" `[CHAT 4:19 PM]`; "if QH turn against the trade I get out" `[CHAT 3:56 PM]`; "Exit at H1 or H2 or when you get a red arrow which indicates a momentum turn" `[SLIDES p53]`.
- Uncle point: "If I sell a 15 point wide spread for $5.00, if it gets to $10.00 and the conditions are walkdown or walk up against me – I take the loss" `[p78]`; "$10 wide spread sold at $4, generally cut it loose if it hits $6" `[CHAT 4:00 PM]`; early in session with price through the long strike → cut it, theta will bleed `[p78]`. Before 10 CT "the SPX can go 20 points against you and your spread would lose about $2.50" `[CHAT 4:20 PM]`.
- Walk-up/walk-down days = "DEATH to the QP/QH strategy" `[p62]`: $TICK below zero with its 5-period SMA on the 5M also below zero, VIX rising, ADD/ADDQ bleeding; go with it or do nothing `[p77]`; walkdowns do more damage than walkups `[p79]`.
- Swing/longer-dated defaults (older material carried into this deck) `[p93, p119]`: credit spreads/ICs 80% of max profit or exit at 3 DTE; if not hit by Wednesday of expiration week exit at market; never hold to expiration day; debit spreads 70% of width ($10 wide → $7.00), exit at 3 DTE; butterflies exit at target; long calls/puts take at least half at H1/L1.
- Time stop: not profitable 25% into the option's life → cut (12-day option, 3 days in) `[p180]`.
- Portfolio: trailing 5% NLV stop recomputed daily; hit it → flat for the week; "Don't lose your ass on a Friday" `[p173–174; PLAN p3]`.

## 5. Position sizing & risk
- Spreads: "1 contract per 10K max but scale in, in 3rds": 100K → 10 lots (start 5, add 5); 3.0M → 300 (100/100/100, "usually don't go past 200") `[SLIDES p81]`; "1 per 10K a manageable amount – more than that and it can get a little hairy" `[CHAT 3:38 PM]`; large account "same trades except $25 wide on spx and more contracts" `[CHAT 3:54 PM]`.
- Width/risk examples: SPX $10-wide IC 4350/4360/4275/4265 for 2.95 → max profit $295, max loss $705 ("$10 wide generally risking $700 to make $300 max"); $25-wide 4350/4375/4275/4250 for 5.80 → $580 / $1,920 `[p45–46]`. Spreads = "risking 2 to make 1, not 20 to make 1" `[CHAT 3:48 PM]`; would not "risk 7 to make 3" `[CHAT 3:57 PM]`.
- 1%-a-day plan: 100K, 7-lot $15-wide at L2/H2 for $4.00, buy back $2.40 = $1,120, "STOP TRADING" `[p82]`. 2.5%/week plan: 10-lot $10-wide PCS 3.75 → 1.25 = goal, but max loss −$6,250 exceeds the 5% weekly stop → trade fewer/smaller or diversify `[p175]`.
- Portfolio construct: ≤5 positions; 2 with-market, 1 counter (index puts as insurance), 1 "honey badger", 1 non-correlated ETF (USO/GLD/TLT) `[p171]`; stops are portfolio (NLV) stops, not position stops `[p172]`.
- Trading Plan doc: default risk 5% of account per trade; stops "right outside the 2 ATR band on a daily chart"; goal 2.5–5% weekly, wire out 2.5% `[PLAN p1–2]`. Hedging: only to protect large open gains, not on new positions `[CHAT 4:30 PM; SLIDES p48]`.
- Butterflies: risk "a few hundred dollars" even on 100K, ~0.5% to make 4%+, ~30 DTE `[p115]`.
- Tax: prefer Section 1256 (SPX/NDX/RUT/VIX options, futures) 60/40 treatment; SPY/QQQ/IWM/DIA do not qualify `[p189]`.

## 6. Options structure preferences
- Day trades: SPX credit spreads ATM (or slightly OTM — JC prefers slightly OTM over ITM after the 9/18 trade: ITM gives "fat premiums" but needs price movement) `[p66–67]`; 0DTE for 2H/4H levels, next-day for daily `[CHAT 3:45 PM]`; widths $10 (small), $15, $25 (large) `[p78, p81–82; CHAT 3:54 PM]`; 1 SPX = 10 SPY `[CHAT 4:21 PM]`.
- Iron condors at H2/L2 (daily projections overnight; weekly Thu→Tue); iron flies 10:30–2:00 CT; delta 30 shorts when levels can't be projected `[p76]`.
- Simple bullish structures: sell delta-50 put / buy delta-30 put; buy delta-50 call / sell delta-30 call `[p185]`.
- Butterflies ~30 DTE as "cheap lotto tickets" (TSLA 990/1000/1010 for $0.25 → max $9.75) `[p111–116]`; "end of day I'll do butterflies that are cheap" `[CHAT 3:57 PM]`; Lorna: "recycled flies for credit work well" `[CHAT 4:45 PM]`.
- Instrument pros/cons: futures clean but unlimited risk; spreads forgiving but hard to exit on walk days; OTM debit spreads need direction+speed; ITM calls/puts like futures but can go to zero on 0DTE `[p80]`; "spreads easier to hold onto" `[CHAT 4:25 PM]`; stop-limits on SPX spreads get "stopped out almost instantly" `[CHAT Lorna 4:24 PM]`.
- Regular hours only for stocks; futures overnight fine `[CHAT 3:51 PM]`.

## 7. Scans / watchlists / checklists (verbatim where given)
- "Ok, the checklist . . . Bullish Day Trades: 30M chart up or down? UP (5, 8 21, price above all 3) · 8 EMA 15M above 21 EMA 30M: Bullish · 20M momentum above or below zero? Above zero or if below it has turned GREEN. · Plan: Bullish trades on pullbacks to QP levels after a confirmed QH signal. If unsure, check the trailing ATR." `[GUIDE p8]` (bearish mirror `[GUIDE p9]`).
- "QH and QP Checklist – Caution days" (30M squeeze fired? walk-up/walk-down internals?) `[SLIDES p77]`.
- Consistency rules: 2.5%/week; trailing 5% NLV stop; ≤5 positions; wire out weekly; 80% chop / 20% trend `[p160, p171–176]`.
- No scanner given; JC "focus on SPX and NDX. Can check with Eric" for QP scans `[CHAT 3:20 PM]`. Lorna: HPMR levels overlap QP "about 95% of the time" `[CHAT 12:16 PM]`.

## 8. Numbers & statistics quoted
QP containment stats printed by the tool (SPX unless noted; "Close > H1: n : %" format). All are in-sample tool output shown on slides, not independently verified:
- SPX yearly, 22 periods `[SLIDES p36]`: Touch>H1 11 (50%), Close>H1 10 (45.5%), Touch>H2 7 (31.8%), Close>H2 6 (27.3%), Touch<L1 5 (22.7%), Close<L1 3 (13.6%), Touch<L2 4 (18.2%), Close<L2 3 (13.6%); closes inside H1/L1 9 (40.9%), inside H2/L2 13 (59.1%). Extremes = 2008, Covid, 2022 hikes. "tested H2 this year which is likely going to keep a lid on the markets."
- SPX quarterly, 87 periods `[p37]`: Touch>H1 42 (48.3%), Close>H1 26 (29.9%), Touch>H2 18 (20.7%), Close>H2 8 (9.2%), Touch<L1 26 (29.9%), Close<L1 10 (11.5%), Touch<L2 15 (17.2%), Close<L2 5 (5.7%); inside H1/L1 51 (58.6%), inside H2/L2 74 (85.1%) — "levels for longer term iron condors".
- SPX monthly, 281 periods `[p39]`: Touch>H1 108 (38.4%), Close>H1 61 (21.7%), Touch>H2 37 (13.2%), Close>H2 19 (6.8%), Close<L1 13.2%, Close<L2 4.3%; inside H1/L1 183 (65.1%), inside H2/L2 250 (89%) — "rolling monthly iron condors."
- SPX weekly, 1,084 periods `[p40]`: Touch>H1 416 (38.4%), Close>H1 267 (24.6%), Touch>H2 176 (16.2%), Close>H2 106 (9.8%), Touch<L1 395 (36.4%), Close<L1 186 (17.2%), Touch<L2 156 (14.4%), Close<L2 81 (7.5%); inside H1/L1 631 (58.2%), inside H2/L2 897 (82.7%). Last 5 years `[p41]`: Close>H2 8.9%, Close<L2 6.6%, inside H1/L1 62.9%, inside H2/L2 84.4%, Close>H1 22.2%, Close<L1 14.9%.
- SPX daily, 1,299 periods `[p42, p44]`: Touch>H1 483 (37.2%), Close>H1 300 (23.1%), Touch>H2 221 (17%), Close>H2 125 (9.6%), Touch<L1 483 (37.2%), Close<L1 250 (19.2%), Touch<L2 208 (16%), Close<L2 119 (9.2%); inside H1/L1 57.7%, inside H2/L2 81.2%.
- SPX 2H, 30 days `[p50]`: "slightly higher moves outside of L2 and H2, but otherwise the percentages are similar."
- AAPL weekly, 35 periods `[p30–33]`: Close>H1 7 (20%), Touch>H1 15 (42.9%), Close>H2 5 (14.3%), Touch>H2 7 (20%), Close<L1 6 (17.1%), Touch<L1 13 (37.1%), Close<L2 2 (5.7%), Touch<L2 4 (11.4%). AAPL weekly (Feb 2022) `[p108]`: L2 holds 93%, H1 holds 76.3%.
- TSLA 2H/weekly H2 (Feb 2022): 7.3% chance of closing above weekly H2 `[p11]`; SPX weekly L2 on 2022-01-24: 7.3% chance of closing below `[p20]`; QQQ quarterly: 95% odds of retracing back inside the box by quarter end `[p19]`.
- Market regime: 80% chop / 20% trend `[p176]`.
- Account math: 2.5%/wk on 100K = $2,500 ≈ 10%/mo; 52 weeks wired = $130K `[p161]`; real 4-week sample from $155,999.28: +4.1%, −1.5%, +3.55%, +3.9% = $17,383 gross, $225 commissions, 10.98% month `[p166]`; trailing stop example 100K→109K Thu, stop 103,550 `[p174]`.
- IC tickets: $10 wide 2.95 (295/705), $25 wide 5.80 (580/1,920) `[p45–46]`; 9/18 trade: 100K account, ITM 4450/4465 CCS 18 SEP 23, ≈2.5% on the day; would rather have done 4360/4375 OTM `[p66]`.
- "$500 a day is very reasonable" `[p145]`; IBD tracks 197 industry groups `[p182]`.

## 9. Worked examples
- **ES/SPX Mon 2023-09-18** `[SLIDES p57–66]`: pre-open push into L2; open rally to ES 4500 = H2 → short futures, covered at L1; re-rally to H2 → sold SPX CCS; market ground through H2 into upper 2SD VWAP band, 5M squeeze fired long ("12 or 13 points … slow, relentless"); rollover signs (HiLoPRO, squeeze momentum) `[p58–60]`; SPX tested 2H H1 + Daily H1 at the 21 EMA 30M `[p59]`; internals mixed (TICKQ negative all day, AAPL held NQ) — not a walk-up day `[p62–63]`; CCS negative ~3 hours, then an 8-point ES drop and SPX stall at 4450 → target hit, "just over 4 hours. Not quite a QUICK hit" `[p64–65]`; in the large account shorted futures + ITM CCS, scaled both `[p67]`.
- **NQ short into H1/H2 (guide week)**: shorted H1, added at H2, stopped near highs — "had I watched the mag7 option flow on SG I wouldn't have fought this move" `[GUIDE p4]`; the freight-train lesson behind the "no signal, no trade" rule `[GUIDE p3]`.
- **SPX 2023-11-09** `[GUIDE p11]`: 8 EMA 15M above 21 EMA 30M; fall to near daily L1 + QH signals → sold PCS ("Easy peasy"); Powell spooked market later; 8 crossed below 21 → negative slant next day.
- **Live class trade 9/23 (recorded)**: credit 3.25, exit 1.95 hit on "the pop"; "could have made more had we held on but … the sandbox prevailed"; "1) don't be a confirmation whore, 2) hold onto the trade" `[CHAT 4:28–4:34 PM]`. Gold-room version entered at 1.80 credit `[CHAT 3:39 PM]`; another exit at 2.20 `[CHAT 3:55 PM]`.
- **SPX 2022-01-24**: gap down to weekly L2, 7.3% close-below odds → bought with "the AI machines" `[SLIDES p20]`. **NDX**: trendline break → SPY/QQQ puts, covered at weekly L2 / monthly L1 `[p35]`. **AAPL Feb 2022**: sold puts at L2 (93%) and calls at H1 (76.3%), rolled into the next week `[p107–108]`. **TSLA Jan 2022**: bought calls on a 2H squeeze at weekly H2 — the loss that started the method `[p10–11]`.

## 10. Where SpotGamma / ORATS / TrendSpider plug in (notes-writer's mapping)
- **SpotGamma**: JC himself cites "mag7 option flow on SG" as the missing filter on the NQ freight-train loss `[GUIDE p4]`. Natural uses: (a) confluence — treat QP H2/L2 that coincide with Call Wall / Put Wall / Vol Trigger as higher-conviction fade levels; (b) HIRO/flow as the walk-up/walk-down detector alongside $TICK/ADD `[SLIDES p77]`; (c) SpotGamma's implied move vs QP asymmetric levels as the "symmetric vs asymmetric" comparison JC draws `[p21–22]`.
- **ORATS**: expected-move and delta lookups for the Thursday delta-30 IC rule `[p76]` and the delta 50/30 spread templates `[p185]`; IV rank for the VIX<20 iron-fly condition `[GUIDE p5]`; historical straddle data to test JC's claim that QP levels beat symmetric expected moves.
- **TrendSpider**: replicate QP = per-period average of (High−Open) and (Open−Low) over the last 30 periods ±1 SD (see §13 for the unresolved definition); HTF EMA imports (5D/8×15m/21×30m/50×60m) with % bands are native multi-TF indicators; a "close beyond H2/L2" event log to reproduce the containment stats and to backtest the 40%/50% profit-target rules.

## 11. Testable hypotheses
1. Containment: on SPX weekly bars, the fraction of weeks closing above H2 (avg-high + 1 SD) is ≈ 9–10% and below L2 ≈ 7–8% out of sample (claimed 9.8% / 7.5% over 1,084 weeks `[SLIDES p40]`); daily ≈ 9.6% / 9.2% `[p42]`.
2. Asymmetry adds edge: QP up- and down-levels differ from the symmetric option expected move, and an IC placed at QP H2/L2 has a higher realized win rate than one placed at ±1 straddle-implied move for the same expiry `[p21–22, p44]`.
3. Fading H2/L2 only with a 20-minute MACD(3,10) turn/zero-cross filter has better expectancy than fading every touch (the "freight train" claim `[GUIDE p3]`); and a volume condition (touch on ≤ average volume) improves it further `[CHAT 4:20 PM]`.
4. Walk days: when $TICK and its 5-SMA on 5m stay below zero with ADD falling, the probability of a close beyond 2H L2 is materially higher than baseline `[p77]`; such days should be identifiable by 10:30 CT.
5. Profit-target rule: a 40%-of-credit buy-back on ATM SPX 0DTE spreads entered at a QP level+QH signal fills on ≥70% of trades, and the residual tail loss is dominated by walk days `[p81; CHAT 4:28 PM]`.
6. 30M squeeze fired → price reaches the 2H/4H L2/H2 in the fire direction more often than not before the squeeze momentum turns `[p56, p77]`.
7. Thursday→Tuesday weekly IC at projected weekly H2/L2 (delta ~30) returns ≥50% of credit by Tuesday in most weeks; VIX>20 weeks fail more often `[p76; GUIDE p5]`.

## 12. Contradictions with other Simpler material or textbooks
- Squeeze location: here "squeezes are good in between H1 and L1" `[SLIDES p13]`; the 2015 Layup class says squeezes "in the middle of a channel" fizzle and only 90th/10th-percentile squeezes are worth buying (see layup-strategies.md). Different channel definitions, opposite advice.
- Trade direction at extremes: Layup (2015) buys momentum at channel highs; Sandbox (2023) sells premium against H2 ("Friends don't let friends buy calls at H2" `[p15]`). JC frames it as a learned reversal `[p10–13]`.
- Profit targets: 40% of credit (day trades) `[p81]` vs "80% of max profit … 2.00 × .20 = .40" and 3-DTE exits (swing section) `[p93, p119]` vs IC 50% `[p42, p76]`; Quick Hits 2022 used 60%-of-credit exits and IC 80% (quick-hits.md).
- Keltner width: 2.0 ATR daily/hourly here `[GUIDE p7; SLIDES p54]` vs 3.0 ATR hourly for ICs in Quick Hits 2022 (VIX>25 → 3.0, else 2.0) `[QHS p114]`.
- Sizing: 1 contract per $10K "max" `[p81]` vs Trading Plan "default risk 5% of my account" and stops "outside the 2 ATR band on a daily chart" `[PLAN p2]` (a swing-trade plan reused across packages). EMA doc lists 8/21/34/55/89 `[EMA p1]`; layout doc lists 8/21/34/55/200 `[LAYOUT p1]`.
- NDX: Quick Hits 2022 warned NDX options are illiquid ("either work great or horrible") `[QHS p35]`; here weekly NDX ICs are a standing trade `[p81]`.
- Statistics: "1 SD above the average high" is presented as an ~84% level, yet the tool's own close-above-H2 rates (7–10%) imply H2 sits further out in the close distribution than one SD of closes; the SD is of highs, not closes — a textbook mismatch worth remembering when comparing with option-implied ±1σ.
- 2.5%/week ≈ 10%/month `[p161]` is arithmetic, not compounded; the "real world" 10.98% month `[p166]` is one sample.

## 13. Undisclosed / open questions
- Exact QP formula: "average high print of the period" — average of the period High relative to what (period open? prior close?) over how many periods (the "30" input vs the tool's "Weekly Periods Analyzed: 35/1,084")? What does "year quarter averaging period 10" do (the code uses it in place of 30 for QUARTER/YEAR)? Is the SD computed on the highs or on the (High−Open) distances? No ThinkScript was provided.
- Touch/close stats are shown without dates, so the sample windows are unverifiable (yearly "22 periods" and quarterly "87 periods" both said to be ~20 years).
- QH signal definitions (turn threshold = 2.0 in MACD units? what constitutes a "turn"?) live in the Quick Hits indicator files, not in this archive.
- Henry's trailing ATR, Sam HiLoPRO, RAF Pro, Voodoo lines, Key Time of Day, 10X bars are used on the charts but never defined here.
- No win-rate or P&L track record for the QP+QH combination; the 9/18 example is a 4-hour hold that JC calls "not quite a QUICK hit".
- Live-trading sessions (Sept 28, Oct 12 2023) have no notes in the archive; the chat file (misnamed 10/13) is the 9/23 class chat.
- Whether Sandbox chart shares (tos.mx links above) still resolve was not tested.
