# Monster Momo Method ("10x momentum" / Monster Momentum) — distilled notes

Sources (archives `/tmp/sx/courses/Monster Momo Strategy Class/` and `/tmp/sx/courses/Monster Momentum Method - 2 Live Trading Days/`):
- `[MM pN]` = "Monster MOMO June 7 Class Slides.pdf", 119 pp ("Riding the Momentum — Turning your instincts into actionable alerts," Sat June 7, 2025, John Carter). ~70% of pages are annotated chart screenshots; text quoted from the annotations was read visually.
- `[LIVE pN]` = "Monster MOMO Live Trading.pdf", 150 pp: pp 1–119 identical to `[MM]`; pp 120–122 three added "Key Points" slides; p 123 a member question; pp 124–133 annotated June 11, 2025 live-trading charts; pp 134–150 blank placeholders.
- `[MM-INFO pN]` = "Monster Momo Classroom Details Info Sheet .pdf", 3 pp (schedule + Rules of the Room).
- `[MM-chat time speaker]` = "Monster_Momo_Strategy_Class_main_chat.txt" (1,625 lines, 6/7/2025) and `[MM-off ...]` = its off-topic log (108 lines).
- `[LT-chat date time speaker]` = live-trading logs: ChatLog_2025-06-11.txt (1,246 lines), ChatLog_2025-06-12.txt (1,127), main_chat_07-09-2025.txt (496), main_chat_07-11-2025.txt (513); off-topic logs for 7/9 and 7/11 (24 and 38 lines, tech support only).
- `[KC.ts]` = `ST_HTF_KeltnerChannelsSTUDY.ts` (extracted from ST_HTF_KeltnerChannelsSTUDY.zip; Eric Purdy, rev 09/08/22; 1 KB, source disclosed).

Instructor: **John Carter (JC)**; indicators coded by **Eric Purdy** ("Eric managed to tease out the requirements and create the indicator" `[MM-chat 12:52 PM LornaBot]`; "Eric wrote it" `[2:43 PM]`), tested and installed by **Lorna St. George (LornaBot)**. Schedule `[MM-INFO p1]`: class Sat June 7, 2025 12–4pm CT; indicator installation Fri June 6 11:30am CT; live trading June 11, June 12, July 9, July 11, 2025, each 8–10am and 1:30–3pm CT (July days = Elite package). JC's trade alerts were posted in his Mastering the Trade (MTT) and Small Lot rooms, not in the class chat `[LT-chat 6/11 8:40 AM LornaBot]` — the class chat carries only fills echoed by members and Lorna.

---

## 1. Thesis

- Origin: JC's "first million dollar trade," TSLA Jan 14, 2014 (a ~$150 stock pre-splits, "$150 then = $2,250 per share today"): "It gapped down, then suddenly reversed on high volume... I started buying stock first on day trading margin (no premiums) and then calls and adding to it... the stock just kept going up relentlessly, blowing through all overhead resistance levels as if they weren't even there" `[MM p6]`; P/L Day $1,017,923 on the TOS screenshot `[MM p4]`. The class exists because "I decided to try to get my arms around my million dollar trades - done largely on experience and instinct - I wanted to try to quantify it from a technical analysis perspective" `[MM p5]`.
- Definition of the regime: "While a normal market ebbs and flows between resistance and support, or a rising moving average and its 2 ATR level... A momentum stock is a special situation that completely ignores the lines on the chart... with monster MOMO - it's a moment in time where one side has an insane conviction vs. the other side" `[MM p49]`; driven by "the side that is in the most trouble" — short squeezes, "market orders to buy at the ask... There is panic. As traders, we love being on the other side of panic" `[MM p50]`.
- Magnitude: index momo days move "1.5% or more"; a stock "momentum puke" or rally "can see the stock move 8%, 12%, even 20% in one day" `[MM p51–52]`.
- Two jobs of the tool: (1) flag when "support just ceases to exist - and resistance levels are merely a suggestion," so you don't "catch a falling piano" and don't get out "WAY WAY TOO EARLY" `[MM p58]`; (2) the **Reversal** signal — "the exhaustion of MONSTER MOMO" — because waiting for the opposite momo signal "on a 30M chart or daily chart, you would give up the ENTIRE MOVE and then some" `[MM p66–67]`. "MONSTER MOMO just means it keeps going for now" `[MM p65]`.
- Newton's law framing: "something in motion tends to stay in motion. Strong MOMO catches people's attention and sucks them in. Which is why the grey bars are ok - just a sign to trail up stops" `[MM p25]`.
- "Remember that the main purpose of this tool is to help traders stay in a trade LONGER should the MOMO appear" `[LIVE p122]`; "While my inspiration for this tool was capturing momentum on larger swing trades... it is a killer tool for day trading as well. Especially for 0DTE options as well as futures" `[MM p112]`.

## 2. Setup definition

### 2.1 What a "MOMO bar" is (as taught; code not disclosed)
Key points from the TSLA-2014 dissection `[MM p10]`:
1. "In this case there wasn't a squeeze - I love when a squeeze turns into MOMO, but MOMO doesn't always result from a squeeze."
2. "**VOLUME**. (SPX, NDX, etc won't initially show up as MOMO because there is no volume, so you have to turn off the volume filter)."
3. "**MACD turns positive and has an accelerating angle and width**."
4. "**Bollinger Band pierced and continues to be pierced**."
5. "**Price stays above 8 EMA and 8 EMA continues to rise** and not flatten out or roll over."
Chart annotations repeat these: "Repeated pushes through the Bollinger Band (not rejected)... price held the 8 EMA, and the 8 EMA continued to rise... Increasing angle and widening of MACD... High volume in the move... no squeeze. Tweet driven move" `[MM p8]`; studies on JC's chart are `MACD(12, 26, 9)`, `Volume Avg(50)`, `ST_SqueezePRO` `[MM p8, p11, p13]`. Lorna on inputs: "a bunch of stuff. highs/lows, standard devs, volume, signal windows, etc etc" `[MM-off 4:49 PM LornaBot]`; "the reversal doesn't have the [volume] option" `[MM-chat 12:52 PM LornaBot]`. Member reverse-engineering: "a perfect blend of MACD-like momo with Volume and breakout tracking" `[MM p106]`. Bearish is "the same... just in reverse" `[MM p23]`.

### 2.2 Indicators and settings
- `ST_MomentumContinuation(both, yes, yes, 5)` and `ST_MomentumReversal(5)` are the parameter strings visible on JC's TOS charts `[MM p15, p40, p48, p56, p68–69, p82, p96–100]`; one chart shows `ST_MomentumContinuation(arrows, yes, yes, 5)` `[MM p69]`. First input = display mode ("the default is to use ARROWS only but if you click the dropdown you can shift to candles only or both" `[MM-chat 12:19 PM LornaBot]`); "JC doesn't use them [candles] on the daily chart" `[12:18 PM]`; last input = **Signal Window = 5** (member confirmation request `[MM-chat 2:13 PM Cedar Mah]`; "the 9 lookback on the 15m chart is pretty powerful though" `[LT-chat 6/11 12:18 PM LornaBot]`; "for which time frame do you use a 9 signal window?" `[MM-chat 5:02 PM HS]` — unanswered). Official defaults: https://intercom.help/simpler-trading/en/articles/11469824-about-monster-momo `[MM-chat 2:14 PM LornaBot]`.
- **Colors**: "yellow is down, blue is up for momentum"; "red is down, green is up (for reversals)" `[MM-chat 3:20 PM LornaBot]`; grey = "NO MO MOMO" `[MM p75]`. "For the MM Reversal Signal to show, we must first have experienced some Monster Momentum" `[MM p68]`. Semantics: "Think of grey bars as 'easy going' and not going to fight what is in front of it. Whereas blue will fight against overhead resistance and yellow will fight against lower support levels to try and push through" `[MM p111]`.
- **Printing**: "they print whenever the conditions are met. tldr: yes they can repaint until the bar closes" `[MM-chat 12:56 PM LornaBot]`; "it prints real time. as the criteria is met" `[1:47 PM]`.
- **Multi-time-frame labels** (Pro/Elite upgrade): rows of `MC`/`MR` chips per timeframe; "Bright colors = current bar signal; Darker colors = prior bar signal (i.e., 5 bars back)" `[MM p79]`; "TOS will NOT let you look down the time scale... the lowest timeframe you can see is the timeframe you are on" `[LT-chat 6/11 4:54 AM LornaBot]`; use continuous futures contracts or labels show no data `[4:56 AM]`; JC does not use labels on the daily `[6/11 6:16 AM LornaBot]`; JC's grids: "Monster Momo Multi 3 grid" (15m / 2m / 1m) and "MMM Intraday 6 grid" (1h/30m/20m/10m/4m/2m) `[MM p80–81, p88]`.
- **Extended hours**: "I personally prefer and keep extended hours OFF on intraday charts (ie 5M, 30M, etc)... cash session signals to be the most accurate. Fine to keep it on for futures and then I keep it off on stocks. NOTE on intraday scans (TOS) EXT is checked by default, so I UNCHECK THAT BOX" `[LIVE p121]`.
- **Companion levels**: 8/21 EMA on all charts (member: "seems that you follow the 8 ema and as long as 21 ema holds it keeps going" `[MM-chat 2:30 PM Jim Mitropoulos]`; Lorna: "8/21/34/55/89, etc. standard fib emas" `[LT-chat 7/9 9:23 AM]`); Keltner channels — `[KC.ts]` plots a higher-timeframe Keltner: `EMA(close, 21)` on `higherAggregationPeriod` (default HOUR) ± `1.5 × SMA(TrueRange, 21)` (cyan); "entry is often the 21 ema or the standard dev of the keltner channels" `[LT-chat 7/9 10:04 AM LornaBot]`; "the 21 or buying at -1 atr is what he uses" `[11:51 AM]`. Quant Pivots (daily/2h/4h H1/H2/L1/L2), Voodoo Lines, fib retracements/extensions, `ST_HTF_EMA(8, 15M...)` "Pct From 15M EMA8 / Daily EMA21 / Daily EMA5" labels `[MM p109–110]`; Quant Pivots and Voodoo "are alternate ways of looking at support and resistance... not critical" `[MM-chat 12:29 PM LornaBot]`. JC's higher-timeframe pairing: "15m and above he uses 4h" / "2 hour" on SPX `[MM-chat 4:56 PM LornaBot]`; "2hour on the spx, 4 hour in the futures" `[LT-chat 6/11 12:20 PM]`.
- **Platforms**: TOS and TradingView; scans TOS only (TradingView has no custom scans); not on TradeStation `[MM-chat 2:42 PM, 12:45 PM LornaBot]`; TOS scanner needs a live (funded) account, not the demo `[MM-chat 12:45 PM Jill Healy]`; no watchlist column exists `[2:39 PM LornaBot]`.

### 2.3 Timeframes
- "The KEY MOMENTUM for a lasting move isn't going to be found on a 2 minute chart... **30M is the key time frame for seeing those TSLA like moves.** For the TSLA trade, 30M (and 60M) held onto that MOMO all session. Whereas the 2M, 5M, 15M all had periods of MOMO and then grey bars. MOMO on the 30M and then grey bars on the 5M? BTFD" `[MM p20]`.
- "For swing trades, I'm looking primarily at the Daily and 30M chart. Getting MOMO on a daily chart is rare... what starts with MOMO on the daily can sustain for a bit, even after the MOMO runs out. If there are MOMO bars on the daily - Then drop down to the 30M and use GBTS for entry. **GBTS = Grey Bars To Support**" `[MM p23; MM-chat 1:55 PM JC]`.
- 2M: "useful for those initial bursts - but remember there will be a lot of noise"; "after that initial burst, there is generally some follow through - look for grey bars back to support" `[MM p12]`; "I like to watch it for momentum coming into a stock 'right now' that is also experiencing that MOMO on its larger time frames" `[MM p89]`.
- "The 3 and 5 minute charts are good for short term MONSTER MOMENTUM especially after the cash open" `[MM p75]`. "The larger time frames give key sustainability and real reversals - but the day to day action is in the lower time frames" `[MM p72]`. Monthly MOMO "is rare - but guess where most of my million dollar TSLA trades are?" `[MM p40]`.
- "Works on all time frames" `[MM-chat 2:35 PM LornaBot]`; Lorna uses the 2H Keltner on a 5m chart `[LT-chat 6/11 11:46 AM]`.

### 2.4 Markets
Stocks (optionable, weeklies preferred — §7), SPX/NDX/SPY 0DTE, ES/NQ/MES futures, BTC futures `[MM p96]`, /CL ("crude can really move so MOMO is great on it" `[LT-chat 6/12 12:51 PM heather]`), GLD/GC, TLT. Index volume caveat in §2.1.

## 3. Entry rules

### 3.1 Swing (Daily → 30M)
1. Find daily MOMO via scan or the watch-list (§7); "Big MOMO on the daily chart on NFLX. Hard to get in if you missed the beginning of the move? Drop down to the 30M and buy GBTS (grey bars to support)... When there is MOMO on the larger time frame, the odds increase exponentially that any grey bar pullbacks or consolidation will resolve themselves to the upside" `[MM p24]`.
2. GBTS location = 8/21 EMA, a Voodoo line / S/R level, or "the Fib Pocket (50/61.8 zone)": "Grey bar move to a key voo doo line, or support/resistance level, or into the Fib Pocket (50/61.8 zone) you wanna see that grey to fade the move" `[MM p84]`; "Look for Grey Bar consolidation to continue as long as that 8 and 21 EMA are in alignment"; "Ugly on 5M = traders getting stopped out of a perfectly solid consolidation pattern on the 30M. Your best entry is OPS (other people's stops)" `[MM p22]`; "5M GBTS while 30M MOMO = BTFD" `[MM p21]`.
3. Freshness: "if you find something that is like 6 daily bars in MOMO keep in mind it is already long in the tooth. You can look at grey bar pullbacks on the 30M. But ideally we are getting into trades like a squeeze that turns into a MOMO and now we can hold onto it for longer. OR we are finding early MOMO only 1 or 2 bars in" `[LIVE p120]`; "I like to find things that are 'early to MOMO'" `[MM p32]`; "Possible START of a move. Breaking out. Squeeze. MOMO all the things" `[MM p39]`; "My favorite setup with a squeeze that TURNS INTO MOMO!" `[MM p91]`.
4. Location filter: MRVL had a daily squeeze but "is trading well below its recent range so it will have a lot of overhead and baggage so I pass on this type of squeeze" `[LIVE p126]`; PLTR "grey bars near the ATH with a daily squeeze" was the preferred shape `[LIVE p132]`; "There is nothing bearish about a chart at all time highs" — Henry Gambell via `[MM-chat 2:16 PM LornaBot]`.
5. Do not fight opposite momo: "if you are trying to buy the dip - don't buy support if there is MONSTER MOMO to the downside!" `[MM p65]`; "Some downside MOMO - DON'T BUY IT YET!!... Ok to give it a shot now" only after the green reversal arrow `[MM p91]`; "Not only be out of longs but DON'T CATCH A FALLING KNIFE!" `[MM p60]`.
6. Counter-trend / reversal entries: the red/green arrows are "used as an exit signal as well as a reversal entry signal" `[MM p70]`, "but I like to combine them with the MOMO signals" `[MM p68]`. Quality rule: "DAILY CHARTS: Red arrows with blue bars I'm not concerned but red arrows with grey bars and you are looking at the possibility of a steeper retracement"; "30M red or green arrow is typically a legit short term reversal even if the bars are colored" `[LIVE p124]`; HOOD "grey bar and a RED arrow - generally not the time I'm looking to enter" `[LIVE p125]`; "a reversal arrow with momentum just shows you that things may pause. with GREY arrows it is far more likely it will reverse" `[LT-chat 7/9 10:59 AM LornaBot]`; TSLA 6/10: "MOMO Flush to the downside on the daily and the 30M. When we got the GREEN ARROW on the 30M that is when I looked at longs" `[LIVE p128]`. "a green arrow is great but you can't just buy and sell when you get those right? look at the emas, the squeeze, the overall trajectory" `[LT-chat 7/9 10:03 AM LornaBot]`.
7. Gap handling: RGTI "gapped up. Has MOMO" `[LT-chat 6/11 6:39 AM Andrew]` → JC bought the daily dip with ~37 DTE (member echo: "buying the Daily dip and giving 37 days" `[6:58 AM Mark Lasoff]`), added "on the first little pullback" `[9:05 AM LornaBot]`.

### 3.2 Day trading (index 0DTE / futures)
- Grids: 15m (context) + 2m/1m or 3m/5m for triggers `[MM p80–81]`; "MMM kicked in at 5910 and rode it all the way to 5960 before the MMM Reversal indicator kicked in" (ES 3m, May 19, 2025 after the Moody's downgrade) `[MM p75]`.
- Fib-pocket credit spreads: "when we have a grey bar drift back to the IDEAL ENTRY ZONE (50 to 61.8 retracement) the odds of it working are super high because there is NO MOMO to push it through. This is the call credit spread we did later in the day today" (ES 6/5/25, 100% 6009 → 0% 5960.32) `[MM p83]`; NFP 6/6: "best trade of the day was the Fib Pocket, and then later in the day selling back to 6000 SPX... Even if you [get] negative MOMO on the 2M and 5M that's fine as long as the 15M stays grey on these larger intraday retracements" `[MM p85]`.
- Adding with momo: "ES flushes this morning. I add a put credit spread on 0DTE SPX at point #1 and then add to it at point #2 and then take profit at point #3" `[MM p63]`.
- Quant-pivot interaction: "We come up to H1, blue bars... and KEEP ON GOING up to H2"; "Move into H1 turns grey and the move stops cold"; "Yellow to L1 pushes it through to L2" `[MM p109–110]`; "the 2 hr and 4 hr QP aligning is strong resistance usually, when MoMo hits, that level is a speed bump" `[LT-chat 6/11 7:26 AM Bill in Dallas]`. Voodoo/QP levels "melted like buttah" under momo (ES 5/29: fire line 5931.75, daily QP 5983) `[MM p76]`.
- Member-documented repeatable process (slide reproduced by JC) `[MM p105]`: "Gap down into Support (daily quant L1, SG PW and 5950 - SG Hiro holding and slowly turning up); Watch 4 min MMomo for slowing (from yellow, Green arrow and a couple gray bars); Enter OOM PCSs; (15Min Green Reversal = extra confidence); Add Frosting PCS on blue momo (if/when occurs) and walk away."
- Time of day: "London fix/euro close is a good reversal time... london fix happens at 10 am central. euro close is at 10:30 am" `[LT-chat 6/11 7:42–7:44 AM LornaBot]`; SPX premium-selling zone "Between 10am to 1pm central" `[6/11 10:35 AM JC]`; power hour put butterfly `[MM p108]`.
- Lorna's futures process (not JC's): "when I got the momo signal up after the data release I bought. I scaled at the first red line [QP] and set my stops to break even and then walked the stop up as it continued. when I got the red arrow I got out" `[LT-chat 6/12 5:59 AM]`; "was a clean reversal but I waited for the grey bars on the 5m for confirm" `[6/11 11:49 AM]`.

## 4. Exit rules

- **Hold rule**: "Grey bar... just a sign to trail up stops and see how long it can continue" `[MM p25]`; "as long as it is holding that rising 8EMA you can hold" `[MM p19]`; "For a trailing stop - you can use 21 EMA. Though as long as the bars are mostly blue, know that you have key MOMO requirements in place. And even when there is a MOMO reversal - it doesn't mean the move is over, it is just taking a pause" `[MM p18]`; "watch the momo.. unless it changes from when you got in - you know you can hold" `[LT-chat 6/11 8:57 AM LornaBot]`.
- **Exit trigger**: "Grey bars, 8 EMA starts to flatten out, price starts to move below the 8EMA and we get the red reversal arrow" `[MM p19]`; on the 15M "I like to see some gray first, then when you get the reversal bar it tends to be an end of the current move" `[MM p80]`; "The downside MOMO starts quickly on the lower time frames" `[MM p81]`; "the gray with the reversal arrow is either Get Out or get ready to go opposite" `[LT-chat 7/9 11:21 AM Bill in Dallas]`; "MOMO UP at some point typically results in MOMO DOWN... a stock that has experienced a spike can later have a bad hangover after the party. Don't get caught holding the bag!" `[LIVE p124]`.
- Member question left for the room: "What if you're in on a daily stock and the 30 min bars turn yellow / momentum to the downside (with or without an 8/21 EMA cross on the 30). Would you consider that a 'get out' or 'trim position' signal potentially? INOD as example" `[LIVE p123; LT-chat 6/11 7:17 AM Benjamin]` — Lorna's answer for intraday: "if you were watching the 15 or 30 and took a trade based on that then i would watch the lower stuff to see if they are all rotating the opposite and tighten stops or exit" `[6/11 9:08 AM]`; for daily swings: "nothing has changed from when he got in. its a daily swing setup, not intraday" `[9:03 AM]`.
- **Options money management**: "our options have doubled in price. In this situation I typically book the gain and then ROLL UP and buy the current near at the money option. This is a way to protect capital because if it reverses then you have less money on the table. i.e., buy at 6, sell at 12, then roll and buy the new ATM at 6. You've booked 6K and now have at max risk 6K instead of 12K" `[LIVE p130]`; "Sell for a double then you can roll up to the current ATM options trading for $6 to $7" `[LIVE p131]`. TSLA 2014: "It rallied into the close. I sold about half my position. Didn't sleep. Sold the rest at the gap up on the open" `[MM p9]`.
- **SPX credit spreads**: "once you get to about $3 of profit that is the 'easy money'... I'll set an exit order. As you get closer to the end of the day, a big swing can wipe out gains quickly and turn it into a 4 to 6 point loss. Between 10am to 1pm central is that nice zone" `[LT-chat 6/11 10:34–10:35 AM JC]`.
- Scaling philosophy (Lorna): "base hits are awesome... scaling out and leaving a runner or 2 makes my life so much easier" `[LT-chat 7/11 10:13 AM]`.
- No numeric stop is ever stated by JC (member asks "What are the stop out levels when using MOMO trade?" `[MM-chat 4:32 PM Pawan Somani]` and "do you establish mental stops?" `[LT-chat 6/12 6:44 AM Henry B]` go unanswered in text).

## 5. Position sizing & risk

- None stated. "remember that he is trading a larger account.. scale the trades he posts to match your own account size and risk tolerance!" `[LT-chat 6/11 6:46 AM LornaBot]`; alerts are 10-lot spreads / 10–25-lot verticals / 100-lot verticals (§9). SPX "isn't really small account friendly. you can always convert those to xsp... a 1 dollar spread works just fine... 1/10th the size" `[LT-chat 6/11 12:36–12:38 PM LornaBot]`.
- Risk containment is done by structure (roll-up after a double, §4; cheap next-day calls plus a spread, §9), not by a stated % rule. Options for overnight holds: member question `[MM-chat 2:22 PM Jenny P]` unanswered.
- Room rules: no unsubstantiated income claims; hypothetical results must be labeled `[MM-INFO p3, rule 10]`.

## 6. Options structure preferences

Observed in screenshots and chat (no explicit DTE/delta rules given):
- Swing on momo stocks: long calls ~1–5 weeks out, often ATM after rolling — FUTU 20 JUN 25 105 C bought @6.25 on June 5 `[MM p64]`, at 12.50 mark on June 11 → sell, roll to current ATM `[LIVE p131]`; RGTI calls filled 2.61–2.69 June 11 with ~37 DTE `[LT-chat 6/11 6:42–6:58 AM]`; CRCL calls 4.05–4.10 `[6:54–6:55 AM]`; PLTR 5.55 fill July 11 `[LT-chat 7/11 10:05 AM LornaBot]`; HIMS 50-strike calls up 50% next day `[6/12 6:53 AM harish]`; OUST call $1.75 `[6/12 11:09 AM]`.
- Event/tweet-driven: TSLA 6/5/25 "bought cheap $300 calls for tomorrow and then an OTM debit spread for next week" — +10 6 JUN 300 C @2.03 and +25/−25 13 JUN 300/325 C @5.17 `[MM p61, p64]`.
- Bearish stock momo: put debit spread — COIN +10/−10 6 JUN 240/255 P @5.25 "looking to hold into next week" `[MM p73]`; META +10 6 JUN 680/675 P @1.05 `[MM p64]`.
- At ATH continuation: MSFT 6 JUN 465/470/475 call butterfly (+10/−20/+10 @1.15) plus 20 JUN 465/485 call vertical (+100/−100 @5.744) `[MM p87]`.
- Index 0DTE: put/call credit spreads 10-lot 15-wide (SPX 5 JUN 5950/5965 CCS @6.90; 5975/5960 PCS @7.50, closed @4.80) `[MM p64]`; iron condors (NDX 11 JUN 22000/22100/22000/21900 @54.55 — "I'm not saying its a good idea" `[LT-chat 6/11 10:17 AM JC]`; SPX 29 MAY IC `[MM p77]`); iron flies "I tend to stick to SPX on iron flies as they are a little easier to get out of" than NDX `[6/11 9:55 AM JC]`; "the 8 is magic intraday" for theta on the fly `[9:55 AM LornaBot]`; put butterfly centered 5975 at power hour `[MM p108]`; 0DTE SPY 595 call ".17 cents... traded up to $2.20" `[MM p103]`.
- Weekly-options universe preferred: scan "Intersect with: Weeklys" — "it allows you to find stuff that has weekly options" `[LT-chat 6/11 1:04 PM LornaBot]`.
- IV: not discussed beyond "those IV numbers... went bonkers on the news" `[6/11 5:56 AM LornaBot]`.

## 7. Scans / watchlists / checklists

**Watch first**: "a few things that you just WATCH real time... the S&P 500 and Nasdaq intraday and a handful of key stocks like TSLA" `[MM p26]`. Then: "We don't have to scan every little time frame - Let's scan on the Daily Chart for Momentum Continuation - And then once we find them, we can look for GBTS on the 30M chart for entries" `[MM p27]`. Bill in Dallas' summary of JC: "the whole point... looking to an upper time frame... if the bars on the upper time frame stay blue it's a good sign" `[MM-off 3:03 PM]`.

**TOS Stock Hacker configurations shown (verbatim fields):**
| Scan | Scan in / Intersect | Filters | Study | Result |
|---|---|---|---|---|
| "MOMO continuation UP" `[MM p28]` (6/7/25) | All Stocks / Weeklys | Last min 5.00; Volume min 50,000; % change (no bound) | Custom `ST_MomentumContinuation()`, aggregation D, sorted % change desc | 41 |
| same without Weeklys `[MM p36]` | All Stocks / none | same | same | 339 — "just a lot to wade through and there will be a lot of junk" |
| "General Filter Settings" `[MM p37]` | **All Optionable** / none | **Last min 20.00; Volume min 1,000,000; Market cap min 1,000 M** | same, D | 72 (caption says "for July 7") |
| Weekly `[MM p42]` | All Optionable | Last ≥20; Volume 1,000,000–200,000,000; Mkt cap ≥1,000 M | same, **Wk** | 97 |
| Monthly `[MM p44]` | All Optionable | same | same, **Mo** | 6: INOD, SMR, HIMS, BPMC, MAG, MP |
| 5/29/25 daily `[MM p99]` | All Stocks / Weeklys | Last ≥5; Vol ≥50,000 | same, D | 33 |
| "MOMO Reversal Down" `[MM p101]` | All Optionable / Weeklys | Last ≥5; Vol ≥50,000 | `ST_MomentumReversal().SellScan`, D | 20 |
| 2H reversal-down `[LIVE p127]` | — | — | reversal, 2h | surfaced CTAS ("Very MEH") |

Notes: "The minimum of $5.00, 50K in volume and no filter for market cap also brings in a lot of junk" `[MM p36]`. Volume: "TOO MUCH volume on an average daily basis means a lot of outstanding shares and just harder to move on a percentage basis. The biggest % movers tend to be stocks trading HIGHER volume than normal for them, but also typically under 10M shares (vs. like 100M shares)" `[MM p34]`; "Sorting by Net Change is more interesting. Top 10 net change % some of the bigger movers are well under 10M shares. TOTALLY FINE!" `[MM p35]`. The BuyScan/SellScan plots are for the scanner; JC's chart showed `SellSignal` — "Johns track may detect situations a bit earlier, as they are forming" `[MM-chat 3:09 PM robert carlin]`; "Eric made the buy scan but they are the same" `[LT-chat 6/11 1:01 PM LornaBot]`. TOS quirk: "TOS is now defaulting MAX to blank -- and that FAILS.. you have to put in the max value" `[6/11 12:58 PM LornaBot]`. Scan results are few at the open and balloon after the close `[6/11 5:47 AM Ad_In]` (unanswered). Import indicators before building scans; type `st_mo` to find them `[MM-chat 4:13–4:15 PM LornaBot]`. Selection among results: "Remember we only need to identify 2-3 stocks to trade" `[MM-chat 2:57 PM Jonathan B]`; JC's own tickers named in class: APLD, CRSP `[4:48–4:49 PM]`.

**No formal checklist** is given; the closest is `[MM p105]` (§3.2) and the freshness/location rules in §3.1.

## 8. Numbers & statistics quoted

| Claim | Source | Note |
|---|---|---|
| TSLA 1/14/2014: P/L Day $1,017,923; +600 Jan-14 145 C (avg 6.64), +110 150 C, ~30,000 shares | `[MM p4]` | Screenshot; unverifiable |
| "up around 300K... Up 200K. Up 180K. Up 160K" intraday drawdown before resuming | `[MM p9]` | Anecdote |
| 2020 TSLA: P/L Day $1,038,889, P/L Open $3,778,652; 21 AUG 20 1700/1800 calls ±500 | `[MM p48]` | Screenshot |
| Index momo days ≥1.5%; stocks 8/12/20% in a day | `[MM p51–52]` | Unquantified |
| CRWV 2H: "quick move from $80 to $110"; 161.8% ext $83.84, 200% $95.72 | `[MM p59]` | May 2025 |
| SPX 6/5/25 0DTE PCS+CCS: P/L Day $63,120 | `[MM p64]` | Screenshot |
| ES 3m 5/19/25: MMM 5910 → 5960 | `[MM p75]` | |
| SPX 5/29/25 bearish day P/L $67,225 | `[MM p77]` | Screenshot |
| MSFT 6/5/25: P/L Day $22,006; ATH 468.35 | `[MM p87]` | |
| SPY 595 0DTE call .17 → 2.20 (6/3/25) | `[MM p103]` | ~12× |
| Member EOD call scalp +140% | `[MM p104]` | Member claim |
| BTC daily reversals at 75K and 112K | `[MM p96]` | |
| FUTU 105 C 6.25 → 12.50; roll rule "booked 6K, max risk 6K instead of 12K" | `[LIVE p130–131]` | 10 lots |
| RGTI: member "up 12k on rgti.. paid for the class" | `[LT-chat 6/11 7:20 AM terrencebilodeau]` | Member |
| SPX "about $3 of profit... easy money"; late-day reversal "4 to 6 point loss" | `[LT-chat 6/11 10:34–10:35 AM JC]` | Rule of thumb |
| Signal window default 5; "9 lookback on the 15m" | `[MM p15; LT-chat 6/11 12:18 PM]` | |
| Upgrade pricing: Basic→Pro $600 ($1,097 value); Basic→Elite $2,300 ($2,994); Pro→Elite $1,700 ($1,897) | `[MM p115–116]` | Marketing |
| SpotGamma affiliate: 50% off first month | `[LT-chat 7/9 11:26 AM LornaBot]` | |

No hit rates, expectancies, or backtests are given anywhere. "we test and test and test.. I tested this per the same standard I use for everything" `[MM-chat 5:01 PM LornaBot]` — no results shown.

## 9. Worked examples

**Class deck (dates from chart headers):**
1. **TSLA Jan 14, 2014** `[MM p4–15]`: gap down, reversal on volume; entry on the 15m as MACD turned up and price reclaimed the 8 EMA ("Almost Shaken Out" on the first pullback); 30m/60m stayed MOMO all day, 5m went grey while "still bullish"; sold half at the close, rest on the gap-up open. Daily chart in hindsight shows blue MOMO bars at the 1/13–1/14 low `[p15]`.
2. **CRWV May–June 2025** `[MM p16–19, p59–60]`: 2H MOMO from ~$60 to $148; "I got in 'late' as it approached its 161.8% extension - but the quick move from $80 to $110 was a lot of fun"; 5m showed grey bars + 8 EMA flattening + red arrow at the top; 30m on 6/5 flipped to yellow — "DON'T CATCH A FALLING KNIFE."
3. **AMZN / MSFT / NFLX / APLD / NBIS / RBLX / ROKU / ETSY / INOD / CRSP / LMND / SMR / HIMS** `[MM p21–24, p29–33, p38–39, p41, p43, p45–46]`: daily-MOMO names from the 6/7 scan with 30M GBTS entries marked; MSFT "trade we exited on Friday" at the 468.35 ATH; INOD/SMR/HIMS appear on the monthly scan.
4. **TSLA June 5, 2025 "tweet war"** `[MM p61–62]`: fell all day (yellow 15m bars), momentum-exhaustion green arrow near the close → long into the close via 6 JUN 300 C @2.03 (10) and 13 JUN 300/325 C @5.17 (25); 6/10–6/11 follow-up: "MOMO Flush... GREEN ARROW on the 30M... nice rally into the end of day and into the next day" `[LIVE p128]`.
5. **SPX June 5, 2025** `[MM p63–64]`: 0DTE PCS 5975/5960 sold @7.50 in two adds on the morning flush, closed @4.80; CCS 5950/5965 @6.90 later; day P/L $63,120.
6. **COIN May 20–28, 2025** `[MM p72–73, p90]`: daily/4h/2h red reversal arrows → put debit spread 240/255 @5.25; 5/28 short-term momo down "leading us back to the 21 EMA at $240."
7. **ES May 19 / May 29 / June 3 / June 5–6, 2025** `[MM p75–76, p80–81, p83, p85]`: 3m momo 5910→5960; gap-up day where fireline 5931.75 and QP 5983 failed as support under yellow momo; 15m grind to 5990 with red arrow then lower-timeframe yellow; fib-pocket CCS from 6009 high; NFP fib pocket then sell to 6000.
8. **MSFT June 5–6, 2025** `[MM p86–87]`: new ATH "even with all the market drama"; butterfly 465/470/475 plus 465/485 vertical; P/L day $22,006.
9. **IONQ June 2025** `[MM p88]`: 6-grid shows momo push, consolidation, second push on 2m/4m/10m into the close.
10. **NET May 2025** `[MM p91]`: squeeze → MOMO ("my favorite setup"), "huge reversal" red arrow at ~$175, downside momo ("DON'T BUY IT YET"), green arrow ("Ok to give it a shot now").
11. **SPX May 29, 2025** `[MM p77]`: bearish focus early; P/L day $67,225 across 5920 C / 5850 P / 5910 P verticals and an iron condor.
12. **Member trades** `[MM p104–108]`: MES momo reversal + 2h QP (Lorna, 5/15); SPX put butterfly centered 5975 at power hour (Small Lot room), members +$415 / +$615.

**Live trading June 11, 2025** `[LIVE p124–133; LT-chat 6/11]`: RKLB (red arrows on colored vs grey bars); HOOD (grey + red arrow → no entry); MRVL (pass — below range); CTAS (2H reversal scan, pass); TSLA (30M green arrow long, MTT room); FUTU (daily squeeze → MOMO through 61.8%/78.6% fibs; 20 JUN 105 C from 6.25 to 12.50 → book and roll); PLTR (daily squeeze at ATH, breakout with 5M/30M momo, 6/11 11:15 AM); **RGTI** long calls filled 2.61–2.69 ~6:42 AM CT on the daily dip, added on first pullback, still held by members into August after "trimmed 1/3 and rolled" `[LT-chat 7/9 9:18 AM Vincent]`; **CRCL** calls 4.05–4.10; NDX iron condor 22000/22100/22000/21900 @54.55; SPX 13 JUN 6000/5950 put vertical mentioned `[6/11 12:54 PM i.Cup]`; "spx 6000 key if it breaks can get ugly" `[6/11 11:15 AM JC]`.

**June 12, 2025** `[LT-chat 6/12]`: SPX iron fly (10am–1pm zone; "very violent afternoon lol - 8 point spx range" `[11:29 AM JC]`); HIMS 50 C +50%; OKLO calls stalled at 68.30; ORCL post-earnings PCS + next-week call; AVGO calls (member add @8.25); OUST 1.75 call; TLT the day's momo; SPX butterfly at 6050 for the next day ("expensive" per members).

**July 9 / 11, 2025** `[LT-chat 7/9, 7/11]`: CRDO fill after a pullback (7/9 10:28 AM); COIN 11 JUL 390/400/410 call butterfly @1.55 (from MTT) ~60% ITM / near a double on 7/11 with grey bars on 15m/5m; PLTR 5.55 fill 7/11; BROS 18 JUL call; JC posted an ES/NQ point-of-control chart `http://tos.mx/!eUtD9A8l` `[7/11 10:53 AM JC]`; SPX exit order hit 7/11 1:28 PM. Member PCS: SPX 6210/6195 for +1.20 (7/9) `[11:07 AM Jonathan B]`.

## 10. Where SpotGamma / ORATS / TrendSpider plug in (notes-writer's mapping)

- **SpotGamma**: already embedded by the room — the `[MM p105]` process uses "SG PW [Put Wall] and 5950 - SG Hiro holding and slowly turning up" as the support and flow confirmation before entering 0DTE PCS on a 4-min green reversal; members quote SG 1-day expected move 6045 and "Gamma strike" 6060 `[LT-chat 6/12 8:03, 8:27 AM]`. Mapping: (a) Blue momo into the Call Wall in positive gamma = expect the "stall/grey" outcome; in negative gamma = expect "melted like buttah" continuation; (b) HIRO slope = an external check on the volume filter for SPX/NDX, where the indicator's own volume input is disabled; (c) Put/Call Wall = candidate "key level" for GBTS entries. Affiliate: spotgamma.com/simpler.
- **ORATS**: (a) confirm the roll-up rule economics — after a double, compare the new ATM call's IV rank vs the old strike's; (b) use IV30/HV20 and earnings flags to avoid buying momo calls into an IV crush (ORCL post-earnings PCS vs call); (c) for the SPX 10am–1pm credit-spread window, size strikes off ORATS expected move rather than the "$3 easy money" heuristic; (d) flag momo names where skew is already extreme (short-squeeze regime) for smaller size.
- **TrendSpider**: the disclosed proxy (§2.1) is fully scriptable — MACD(12,26,9) histogram rising and > 0, close > BB(20,2) upper for ≥2 bars, close > EMA8 with EMA8 rising, volume > SMA50 — as a multi-timeframe scanner (daily → 30m GBTS alert when price touches EMA21 or the 50–61.8% fib while the daily condition holds). Replaces the TOS-only scan for TradingView/non-US users; TrendSpider's raindrop/volume-profile can stand in for the "OPS" consolidation read.

## 11. Testable hypotheses (proxy MOMO definition from §2.1; event = first bar satisfying it)

1. **Daily continuation**: For US optionable stocks with price ≥ $20, ≥ 1M shares/day and ≥ $1B market cap (the class scan filter, §7; the 200M upper bound is the notes-writer's liquidity cap, not a class rule), a first daily MOMO bar (proxy) is followed by positive 5- and 10-day excess returns vs SPY with hit-rate > 55% `[MM p23, p27]`. Falsified if hit-rate ≤ 50% or mean excess ≤ 0.
2. **Long-in-the-tooth**: runs of ≥ 6 consecutive daily MOMO bars have lower forward 10-day return and higher 10-day drawdown than runs of 1–2 bars `[LIVE p120]`.
3. **GBTS**: with the daily in MOMO, a 30m grey pullback that touches the 30m EMA21 (or the 50–61.8% retracement of the last impulse) is followed by a new high before a close below the 30m EMA21 in > 60% of cases `[MM p21–24, p84]`; falsified at ≤ 50%.
4. **Reversal quality**: reversal arrows (proxy: MACD histogram turns down while price closes below EMA8) that occur on grey bars produce larger 10-bar adverse moves than those on colored bars `[LIVE p124; LT-chat 7/9 10:59 AM]`.
5. **Squeeze → MOMO**: MOMO bars that begin within 3 bars of a Squeeze Pro fire have longer runs (bars until first reversal) than MOMO without a prior squeeze `[MM p10, p91; LIVE p120]`.
6. **Index post-open momo**: ES 3m MOMO in the first 30 minutes after 8:30 CT continues ≥ 0.5% before a reversal arrow in > 50% of instances `[MM p75]`.
7. **Cash-session-only signals**: daily/30m MOMO computed on cash-session bars yields higher forward-return hit-rate than the same computed with extended hours on `[LIVE p121]`.
8. **Grey-zone credit spreads**: SPX 0DTE credit spreads sold when the 15m is grey and price is in the 50–61.8% pocket, 10am–1pm CT, have higher expiration-worthless rate than the same spreads sold with 15m colored bars `[MM p83, p85; LT-chat 6/11 10:35 AM]`.
9. **Volume-share filter**: among scan hits, names with < 10M shares/day produce larger 5-day % moves than those > 50M `[MM p34–35]`.

## 12. Contradictions

**Internal:**
- "GET IN EARLY, GET OUT EARLY" `[MM p114]` vs "the main purpose of this tool is to help traders stay in a trade LONGER" `[LIVE p122]`.
- "30M is the key time frame" `[MM p20]` vs Lorna's install session using 5m/15m with adjusted signal windows (member: "Seems as though JC is leaning towards using 30 min instead of 15 min" `[MM-chat 2:31 PM Mike Medi]`); "he changes them sometimes" `[LT-chat 6/11 12:18 PM LornaBot]`.
- Signal window 5 on charts `[MM p15]` vs "9 lookback on the 15m" `[LT-chat 6/11 12:18 PM]`; scanner uses BuyScan/SellScan while JC's chart used SellSignal `[MM-chat 2:53 PM, 3:09 PM]`.
- "A momentum stock... completely ignores the lines on the chart" `[MM p49]` vs entries and targets defined entirely by lines (21 EMA, fib pocket, Quant Pivots, Voodoo, SG walls) `[MM p84, p105, p109]`. Resolution as taught: lines matter when bars are grey, not when colored `[MM p111]`.
- Caption "72 results for July 7" on a June 7 scan `[MM p37]`.
- Reversal arrows described as "used as an exit signal as well as a reversal entry signal" `[MM p70]` vs "grey bar and a RED arrow - generally not the time I'm looking to enter" `[LIVE p125]` and "you can't just buy and sell when you get those" `[LT-chat 7/9 10:03 AM]`.

**With other Simpler material:**
- Squeeze Ultra (`simpler-spotgamma-course-notes.md` §A) scales out at 1.5 / 2.5 ATR and treats 3-ATR extension as "too extended"; Monster Momo says to hold through extension while bars stay blue — a member asked exactly this ("NBIS... at its 3ATR on the keltner which we would usually consider too extended" `[MM-chat 2:40 PM JS]`; no text answer). Lorna's answer "the 21 or buying at −1 ATR" `[LT-chat 7/9 11:51 AM]` re-imports the Keltner framework.
- MTTU risk rules ("2 closes against the 21 EMA," ATR trailing stop 9 × 2.9) vs Momo's "trail the 21 EMA" / "hold while 8 EMA rises" / red arrow — three different exit engines.
- Volume Breakout System (Rokop, `volume-breakout-system.md`): VWAP-magnet mean reversion and CCI ±200 overbought gates vs Momo's "don't fight the MOMO" and Bollinger-riding continuation.
- Henry Gambell's SpotGamma execution (`simpler-spotgamma-course-notes.md` §B): "not going to be looking to take short signals when HIRO ≈ +5B" is consistent with Momo's flow logic but adds a flow threshold Momo lacks.

**With textbooks / literature:**
- Bollinger (2001) treats "walking the band" as continuation — consistent. Classic CCI/RSI overbought fading and Lambert's rules contradict Momo by design.
- Academic momentum (Jegadeesh–Titman 3–12-month; intraday momentum Gao et al. 2018) supports continuation at horizons far longer/shorter than "6 daily bars"; short-term (1-week/1-month) reversal (Jegadeesh 1990, Lehmann 1990) argues against buying after multi-day spikes — aligned with the "long in the tooth" caveat but not with buying day-1 momo in small caps without a liquidity screen beyond 50K shares.
- Rolling up after a double `[LIVE p130]` is a delta/vega swap, not a pure "risk halving": the new ATM call carries higher vega/theta per dollar and resets breakeven.

## 13. Undisclosed / open questions

- The indicator formulas: which MACD/BB/EMA/volume conditions, lookbacks, and thresholds; what "signal window" does (bars since condition? confirmation count?); what the two boolean inputs in `ST_MomentumContinuation(both, yes, yes, 5)` are (one is presumably the volume filter); how `SellSignal` differs from `SellScan`; how MTF labels aggregate.
- Reversal logic: Lorna says "highs/lows, standard devs"; exact trigger unknown; whether it needs N prior momo bars.
- No statistics: win rate, average run length, false-signal rate by timeframe; no backtest despite "we test and test."
- Risk: no stop distance, no position size, no max loss per day; how overnight momo-call risk is managed (asked twice, unanswered).
- Options selection: DTE and delta for momo calls are never stated (observed: ~1–5 weeks, ATM after roll); credit-spread width/delta for 0DTE (observed: 15-wide, 10 lots).
- Scan-result ranking: how JC picks "2–3 stocks" out of 41–339 hits; role of Squeeze Pro as a scan filter (asked `[MM-chat 2:45 PM, 3:11 PM]`, unanswered in text).
- Index treatment: with the volume filter off, what remains of the definition for SPX/NDX; whether ES volume is used on SPX charts (TradingView does `[MM-chat 1:31 PM LornaBot]`).
- Whether the daily-scan candidate list should be taken from the prior close (results "balloon" after the close) `[LT-chat 6/11 5:47 AM]`.
- Trend Rotation / TR3NDY / Hi-Lo Pro overlap: "trend rotation... measures the momentum on that time frame" `[LT-chat 6/11 9:58 AM JC]`; "very different. hilowpro is an oscillator that shows you ranges and breakouts" `[MM-chat 4:55 PM LornaBot]` — no combined rule set.
- The live-trading recordings (where alerts and reasoning were spoken) are not in the archive; slides 134–150 are blank.
