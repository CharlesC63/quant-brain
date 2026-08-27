# Small Account Futures (Joe Rokop, "Strike Zone") — distilled notes

Sources (archive `/tmp/sx/courses/Small Account Futures Elite/`):
| tag | file | pages / size |
|---|---|---|
| [Slides p.N] | Small Account Futures - Class Slides.pdf — "How to Consistently Grow a Small Account", Joe Rokop, Managing Director of Commodities & Equities | 154 pp (PDF page = slide number; title says "February 26th, 2021" but all trades are dated 2021–22 and live trading is March 2022 — class was 26 Feb 2022) |
| [Overview] | Small Account Futures Strategies Overview.pdf | 1 p |
| [Morning] | Small Account Futures Morning Checklist.pdf | 1 p |
| [Signals p.N] | Small Account Futures Signal Checklists.pdf | 2 pp (Rebound, Runaway tables) |
| [Shorthand p.N] | Short Hand - Trade Alert Explanation.pdf | 3 pp |
| [Screen p.N] | Reading Joe's Screen and Understanding Verbal Alerts.pdf | 3 pp |
| [FAQ p.N] | Small Account Futures  FAQ.pdf | 9 pp |
| [Links] | Shared Chart Links - Small Account Futures .pdf | 1 p (TOS workspace `https://tos.mx/Nyy42gd`) |
| [Sierra-Reg], [Sierra-Depth], [TOS-DL], [Tradovate-DL] | platform download instructions | 2 / 3 / 2 / 3 pp — install steps only, no strategy content |
| [SierraCht] | Sierra Chartbooks.zip → UpdatedSierrachartbooks/: Main HVA TradeRoom.Cht, SZS {ES,NQ,YM,RTY,CL,GC,HO,RB}.Cht (binary; Jan 2022) | 9 files |
| [TradovateCB file] | Tradovate Chartbooks.zip → Tradovate Chartbooks/: {ES,NQ,YM,RTY,CL,GC,ZB} - Joe.tradovate, Main.tradovate, Trading Room Overview.tradovate (JSON; Jul 2021) | 9 files |
| [Chat MM/DD HH:MM Name] | SmallAccountFutures_Elite_1809_ChatLog_03092022.txt (416 lines), …_03102022.txt (467 lines) | Elite live-trading chat; Joe (JR) answers verbally, posts 2 lines; Lee = moderator |

Instructor: Joe Rokop (ex-NYMEX floor, heating oil/gasoline group; "Chief architect of algorithmic and high-frequency trading strategies") [Slides p.10–11]. Live trading: Pro 2–3 Mar 2022, Elite 9–10 Mar 2022 (1–3pm CT / 8:20–10:20am CT) [Slides p.151–152].

---

## 1. Thesis (instructor's words)

- "Trading is all about recognizing high probability moments in time and executing against those patterns... riding the wave is the best way to make consistent profits in the futures market. This setup is all about riding the wave and following ANY trend" [FAQ p.1].
- "I capture moderate price movements in either direction by identifying short, medium, and long term trends in various markets... understand the proper risk : reward BEFORE the trade, based on market volatility and range. That's how I predetermine the targets and stop loss" [Slides p.6]. Targets are "Predetermined based off SR driven by volume driven by repetition overtime" [FAQ p.4].
- Why now (2022): "Market conditions now are very favorable for trading one lot and small account size... Scaling out is no longer a requirement; Intraday Range Extensions remain consistent. Often the market establishes a moderate intraday range and then works outwards" [Slides p.5]. "System works in bear markets!" [Slides p.6].
- Small-account creed: "hit singles over and over so we accumulate more capital without blowing our account" [Slides p.57]; "give ourselves as many at bats as we possibly can" [Slides p.58]; "Entries will be determined by stop losses not the other way around" [Slides p.89].
- "The macro drives the volume which drives the trend" [FAQ p.6].

## 2. Setup definition

### 2a. Markets and sessions
- Six products: ES, YM, NQ, RTY, CL, GC [Shorthand p.1–2][FAQ p.2]; starting set for small accounts: ES, NQ, CL [Slides p.67]. "buy/sell the strip" = one lot each of ES, YM, NQ [Shorthand p.1].
- Micros: MES, MYM, MNQ, M2K, MGC, MCL (1/10 of mini; QM = ½ CL) [Slides p.137]. "If you are charting, you want to chart the minis, not the micros" [Slides p.137][FAQ p.3].
- Joe's hours: 8:30–10:30am CT, 1:30–3pm CT, 6:30–9:30pm CT [FAQ p.3]. Execution note: "From 11:15 am CT to 1:00 pm CT reduce open day trading position by 50% and rarely make new trades... at lunch we enter a drifting market & volume-based strategies are no longer viable" [Morning].
- Three holding time frames: TF1 = 0 min–3 h (day trade), TF2 = 0–23 h, TF3 = 0 min–3/4 weeks [Slides p.22, 75][FAQ p.3]. TF1 optimal: "When a trade extends past three hours the momentum may begin to wane... the trend may begin to change" [Slides p.76]. TF1/TF2 are the small-account frames; TF3 once overnight margin exists [FAQ p.3].
- "The Recycle" 4–5pm CT: margin/P&L reset; "hack" for TF3 on day-trade margin = close at 3pm, re-enter at 5pm [Slides p.26, 82–84][FAQ p.5, 7].

### 2b. Chart template ("VWAP chart")
- Tick/trade charts: CL 377, GC 377, YM 377, RTY 377, NQ 754 (or 377), ES 1594 — sized by volume over the constant 23-h day and the 21-day average range [Slides p.37][FAQ p.3]. Tradovate chartbooks confirm: ES 1594-tick with CCI(14), EMA 10 (white), EMA 50, VWAP; plus a 30-min TPO chart, a 1594-tick VolProfile, and a 60-min chart with EMA 8 / EMA 34 [TradovateCB ES - Joe.tradovate]; NQ 754-tick [TradovateCB NQ - Joe.tradovate]; CL/GC/YM/RTY 377-tick, GC 300-min, YM 360-min [TradovateCB]. Chat confirms "10 and 50 EMA, CCI, VWAP" (not 8/21) [Chat 03/10 10:38 Lee].
- VWAP (pink) = "Push vs Pull", "acts as a magnet and/or support and resistance", used for entries AND exits [Slides p.31, 35–36]. Anchor: Tradovate anchors at the Globex open (previous evening) [Chat 03/09 14:22 Lee].
- EMAs: Fast 10 (white), Slow 50 (yellow), "must be calculated off the VWAP Tick / Trade Chart" [Slides p.40]; "EMA's should primarily be reserved for taking good entries" [Slides p.41]; "In wide market ranges EMAs cross more, in tight markets they cross less" [Slides p.39].
- CCI (14, blue): overbought/oversold bands 250 (wide range) / 225 (moderate — Joe's current) / 200 (average); "SET LINES to 200 on Charts"; "The CCI is a LEADING INDICATOR"; reserved for entries [Slides p.42–46].
- HVA (High Volume Area / volume profile): "Where the volume is high, the line sticks out to the right, thus becoming a level of S/R"; look back a year (365 days); draw levels manually once, nudge as profile evolves [Slides p.24, 50–52][FAQ p.7–8]. POC "will act as a magnet"; S/R levels weight entries, POC weights exits [FAQ p.8]. "HVA's are primarily used for entries as well as Exits" [Slides p.53].
- Conviction gauges: TOS $TICK ±600 moderate / ±800 higher / ±1000 strong; Sierra Market Delta ±200 on 377-tick, ±400 on 754-tick, ±1000 on 1594-tick — "More for immediate entry and exit" [Slides p.49].
- Golden Key: per-market point tables for stop/targets by range regime ("average range over the last 21 days") — see §4 [Slides p.23, 92].

### 2c. Trend inventory (morning checklist) [Morning]
Current trend (0 min / 15 min), overnight (12 h / 3 h), overall (weekly / monthly / long-term); "Do the trends match up? Does my bias match the trends? Does this trend setup facilitate risk-on?" Technical inventory per product: crude spreads, closest HVAs, EMAs/VWAP, last week's high/low/settle, correlations (direction / usefulness).

## 3. Entry rules

### 3a. Rebound signal (mean-reversion to VWAP, with trend) [Overview][Signals p.1][Slides p.108–116]
1. Market conditions: trending; daily trend matches overall trend. Best case: overall = weekly = daily trend; worst: "Neutral Choppy market without a clear DAILY TREND" [Signals p.1].
2. Entry: **limit order** "Buy the market pullback (above the VWAP) as a temporary break subsides and the market rebounds back in the direction of the trend" [Signals p.1]. VWAP trending up.
3. Fast EMA "will retreat to / near and graze the VWAP"; slow EMA "will not puncture / violate the VWAP" [Signals p.1][Slides p.110].
4. CCI oversold < −200 (long) [Signals p.1][Slides p.112].
5. HVA "sitting directly underneath buy level" [Signals p.1].
6. Correlated markets "will have already bounced and/or are still rallying"; when correlated markets are breaking hard, place limits on the VWAP rather than waiting for EMA cross [Slides p.112].
7. Risk profile: "Moderate Risk with Potential High Reward"; moderate stop "Because we are looking for a precise turnaround at the VWAP we don't have to give this set up a wide berth"; "successful mainly after a smooth bounce" [Slides p.109].
8. Live-room nuance: a trend flip for rebound purposes was taken as price crossing through VWAP ("because we broke above vwap") [Chat 03/10 10:06 Delta70]; entering before price fully reaches VWAP in volatile tape [Chat 03/10 11:30 Delta70] — Joe's verbal answers not in text.

### 3b. Runaway signal (breakout of HOD/LOD, with trend) [Overview][Signals p.2][Slides p.119–130]
1. Market conditions: trending; breakout aligned with weekly and overall trend [Signals p.2].
2. Entry: **buy stop 2 points above HOD** (sell stop below LOD) [Signals p.2][Slides p.130].
3. The new high must be a Globex high, not just a cash-session high, and sit above an S/R level [Slides p.122].
4. Fast EMA above slow EMA, both over VWAP; CCI < +250 (not already overbought) [Slides p.123].
5. Range filter: "The range on the day... should not already be overextended"; optimal ranges at signal time: ES < 30 pts, YM < 250, NQ < 100, CL < 100 (1.00) [Slides p.123, 129]. "If the market is down big on the day, and an upside breakout is in the green, that trade has a low probability"; moderately down day making a new high moderately in the green = HIGH probability [Slides p.123, 125].
6. Risk profile: "Small Risk: HUGE Reward"; tight stops "because this is a purely momentum based trending trade" [Signals p.2][Slides p.121].

### 3c. Alert format and risk labels
- Alert: `b3 es mp` = buy 3 ES at market; `s3 ym mp`; Entry / Target 1 / Target 2 / Target 3 / Stop Loss; lots in multiples of 3 "for easy scaling" [Shorthand p.1–3][Slides p.14]. Verbal: price-then-quantity = buying, quantity-then-price = selling; handles dropped ("buying one across the board at 67, 26, and 92.50" = ES 4,367 / YM 34,026 / NQ 15,092.50) [Screen p.1].
- Risk labels: CONS = quiet trending market; MOD = in between; AGG = volatile/fast or "when a clear DAILY trend has yet to be solidified" [Slides p.15].
- Entries may be market when moving fast — "As long as we get the position in an entry zone, we're good. All the exit orders are limits" [FAQ p.4].

## 4. Exit rules

### 4a. Rebound exits [Signals p.1][Slides p.113–116]
- t1 = limit between entry and HOD/LOD, sitting under an HVA; reduce "at or after our initial risk was covered 1x to 2x over".
- t2 = "soft" mental target near HOD/LOD next to an HVA; once price trades through t2, place a protective stop there "to protect profits if the market fails to expand / break out of its Globex Range".
- t3 = trailing stop **3 pts behind the slow (50) EMA**.
- Caveat: if t1 filled and price returns to VWAP, "play this range until the signal pans out" [Slides p.116].

### 4b. Runaway exits [Signals p.2][Slides p.126–130]
- T1 = limit at the farthest HVA S/R, ideally covering risk 2–3×; "give the market room to run and not cut ourselves off at the knees".
- T2 = trailing: exit at market when EMAs cross, OR exit 2nd lot when price pulls back the absolute value of initial risk.
- T3 = trail behind slow EMA by: ES 2 pts, CL 2 pts (0.02?), YM 10 pts, NQ 5 pts ("3NQ = 5 pts") [Slides p.130]. Targets at previous daily high/low, prior day's final VWAP print, distant heavy HVAs [Slides p.121].

### 4c. Stops
- "we will not be putting a futures trade on without stop losses" [FAQ p.4]. Initial trades: moderate stops, wide targets [Slides p.58, 89]. Tight stops only with "a level of defense" (HVA) between entry and stop [Slides p.65]. Stops moved to break-even after t1 fills (alert "Stop Loss (Updated) => B/E") [Shorthand p.3].
- Breakeven math: "divide your stop loss by your average best case scenario exit. I.E. t1, t2, and t3 are all filled" [FAQ p.8].
- Golden Key tables (points; Range = 21-day average daily range regime) [Slides p.93–102]:

| Market | Regime | Stop | T1 | T2 | T3 | Range |
|---|---|---|---|---|---|---|
| ES | Tight | 2.5 | 3.5 | 6.0 | 9.0 | <25 |
| ES | Medium | 5.5 | 4.5 | 8.5 | 12.5 | 30–50 |
| ES | Wide | 7.5 | 9.5 | 19.5 | 29.5 | 50+ |
| ES 2.0 | Tight | 6.5 | 5.0 | 11.0 | 17.5 | 45 |
| ES 2.0 | Medium | 8.5 | 6.5 | 13.5 | 22.5 | 60 |
| ES 2.0 | Wide | 12.5 | 10.5 | 22.5 | 33.5 | 75+ |
| YM | Tight | 25 | 20 | 40 | 90 | <150 |
| YM | Medium | 50 | 40 | 90 | 140 | 200–250 |
| YM | Wide | 75 | 50+ | 90+ | 190+ | 300+ |
| YM 2.0 | Tight | 40 | 30 | 70 | 95 | <150 |
| YM 2.0 | Medium | 65 | 55 | 110 | 190 | 200–250 |
| YM 2.0 | Wide | 80 | 75 | 160 | 250 | 300+ |
| NQ | Tight | 15 | 15 | 30 | 45 | 75 |
| NQ | Medium | 25 | 40 | 75 | 90 | 150 |
| NQ | Wide | 40 | 40 | 90 | 140 | 190+ |
| NQ 2.0 | Tight | 15 | 15 | 25 | 45 | 75 |
| NQ 2.0 | Medium | 25 | 25 | 45 | 75 | 150 |
| NQ 2.0 | Wide | 40 | 35 | 85 | 120 | 190+ |
| GC | Tight | 5 | 5/6 | 9/10 | 14 | 30 |
| GC | Medium | 7.5 | 5/7.5 | 10/13 | 19.5 | 45 |
| GC | Wide | 15 | 12 | 22 | 38 | 60+ |
| GC 2.0 | Tight | 3.5 | 4 | 8 | 12 | 20 |
| GC 2.0 | Medium | 7.5 | 5/7.5 | 12 | 20 | 35 |
| GC 2.0 | Wide | 15 | 12 | 22 | 38 | 50+ |
| CL | Tight | 16 | 11 | 22 | 33 | 100 |
| CL | Medium | 20 | 15 | 33 | 45 | 150 |
| CL | Wide | 35 | 20 | 45 | 90 | 200+ |
| CL 2.0 | Tight | 18 | 20 | 35 | 50 | 125 |
| CL 2.0 | Medium | 35 | 22 | 44 | 75 | 175 |
| CL 2.0 | Wide | 60 | 50 | 125 | 175 | 200+ |

(CL/GC values are in ticks/cents; "2.0" = updated Feb-2022 tables; CL "WIDE as of late" [Slides p.102].) Caveats: ES — "Stack Your Stops": use TIGHT stop with MEDIUM targets; tighten stops/widen targets when market is flying [Slides p.94]. YM — slowest fills; double down only if correlated markets agree [Slides p.96]. NQ — Tight regime suits Middle-Out / Day Reversals / Breakouts; Medium suits Rebounds / Intraday Reversals; Wide suits overnight trades [Slides p.98]. GC — "Any time I can tighten up my stop loss and widen my targets, that's great. But you never want to do it the other way around" [Slides p.100]. "For the foreseeable future, I will completely ignore tight and stick with... medium or wide" [Slides p.92].
- Active management: "Use active targets. Use a loose trailing stop along your slow moving EMA"; exit methods: limit orders, trailing stops, "Flier" (runner) [Slides p.91].

## 5. Position sizing & risk

- Account: works "with as little as $500 using micros"; Joe's alert book = $10K margin, max 3 lots; overnight ≤ 2 lots [FAQ p.2–3][Slides p.135, 137].
- Dollar risk: "no greater than $1500 (only... best case scenarios) and should average $500–$800 per trade" [Slides p.16]; day 1 on $10K: risk $500–800 on 1–2 trades; never > $1K/trade/day (10% of account) [Slides p.56, 58]. A second trade after a $500–800 loss requires "optimal" conditions [Slides p.58]. Don't retry the same position more than 3× in a day; "flat is a position too" [Slides p.147].
- Lot size: 1–2 lots; wide stop → 1 lot; tight stop → 2–3 lots [Slides p.64]. "Go For Home Runs — full sized and full wide stop losses" is the thing NOT to do [Slides p.56].
- Micro economics: fees per micro = fees per mini, so R:R "will have an unfavorable skew"; 1/10 P&L [Slides p.135–136][FAQ p.2]. ES $50/pt, MES $5/pt [Slides p.137]. NQ 11/17 example: mini risk $1,843 : reward $3,480 → micro $184.30 : $348 [Slides p.111].
- Broker/margin: Tradovate 23-h day-trade margin; TOS popular; IBKR higher requirements [FAQ p.4, 7]. Sierra Chart package 5 ($38/mo) needed for HVA [FAQ p.5].
- Paying yourself: when the account doubles, take 15% of profits as income and 15% to savings; $10K→$20K: $1.5K + $1.5K out, continue with $17K; repeat at $34K ($2,550 each, $28,900 stays) [Slides p.140–141]. Year-end: "wipe my account by 70–80% maintaining a balance of 3x original balance" (reset at $30K on a $10K start) [Slides p.142].
- Psychology: 1–10 personal-inventory score (sleep, exercise, diet, mood, risk comfort, pressure, focus, calculated vs cavalier, impartiality, "Should I be trading size?") [Morning].

## 6. Options structure preferences

Not applicable — futures only. "Is risk capped like it is with trading options? Absolutely — we will not be putting a futures trade on without stop losses" [FAQ p.4]. Overnight exposure capped at 2 lots [FAQ p.3].

## 7. Scans / watchlists / checklists (verbatim)

- **Rebound checklist** (15 items) [Signals p.1]: 1 Market Conditions — trending, daily = overall; 2 Risk — moderate/high reward; 3 Entry — limit, buy pullback above VWAP as break subsides; 4 VWAP trending up; 5 fast EMA grazes VWAP; 6 CCI < −200; 7 slow EMA does not violate VWAP; 8 HVA directly under buy level; 9 Exit 1 limit after 1–2× risk covered; 10 Exit 2 soft target at Globex range edge; 11 Exit 3 trail 3 pts behind slow EMA; 12 Stop moderate; 13 Caveat — replay VWAP range, watch correlated markets; 14 BCS overall = weekly = daily; 15 WCS neutral chop.
- **Runaway checklist** (15 items) [Signals p.2]: 1 trending, aligned with weekly/overall; 2 small risk / huge reward; 3 buy stop 2 pts above HOD; 4 VWAP up; 5 fast/slow EMA; 6 CCI < +250; 7 fast > slow > VWAP; 8 new high above S/R; 9 Exit 1 limit at farthest HVA after risk covered; 10 Exit 2 EMA cross or pullback = initial risk; 11 Exit 3 trail X pts behind slow EMA; 12 stop tight; 13 hit ratio depends on range at alert; 14 BCS narrow range in trending market; 15 WCS wide, extended ranges.
- **Morning checklist**: personal inventory (10 questions, score /100), market inventory (headlines, news, reports — Twitter, Reuters, PIRA, Schork Report, MarketWatch; economic events), trend inventory, technical inventory (spreads for crude, closest HVAs, EMAs/VWAP, last week's H/L/settle, correlations), execution note (lunch rule) [Morning].
- Shared chart: TOS workspace `https://tos.mx/Nyy42gd`; Tradovate and Sierra chartbooks per product [Links][TradovateCB][SierraCht].

## 8. Numbers & statistics quoted

| Claim | Source | Note |
|---|---|---|
| Strike Zone Mastery alert book: start $10,000 margin → $312,292.26 (3,023%), 166 days, 99 up / 67 down days, avg win $4,583, avg loss −$2,240, "32.6 X" annualized, Jan 2022 P&L $49,357 | Slides p.17 | Notes-writer check: 99×4,583 − 67×2,240 = $303,637 (≈3% below stated total — rounding of averages); up-day rate 99/166 = 59.6%; win/loss ratio 2.05 (matches "Average Win is 2X the Average Loss"). Unverifiable; alert-based, not audited. |
| March 2021 alerts P&L $9,827.50; Jan 2022 $49,357.30; total $290,647.56; "Up 2806% in less than 1 year" | Slides p.18 | conflicts with p.17 total ($312,292) — different cut-off dates presumably; waterfall chart shows one losing month (June) [Slides p.19] |
| Risk per trade avg $500–800, max $1,500; day-1 cap $1K on $10K | Slides p.16, 56 | rule |
| Tick sizes: ES 1594, NQ 754/377, others 377 | Slides p.37; FAQ p.3 | confirmed in Tradovate chartbooks |
| CCI bands 200/225/250; $TICK ±600/800/1000; Delta ±200/400/1000 | Slides p.45, 49 | rule |
| Runaway range filters ES<30, YM<250, NQ<100, CL<100 | Slides p.129 | rule |
| 12 screenshot trades (all winners, cherry-picked): ES 2/24/22 +$875 (risk $500); YM 12/31/21 +$1,975 (risk $1,125, 175.6%); NQ 1/19/22 +$2,945 (risk $660, "1:5"); NQ 12/01/21 +$1,000 (risk $1,260); NQ breakout 2/23/22 +$1,400 (risk $800); NQ rebound 2/23/22 +$2,800 (risk $700); ES 2/25/22 +$3,750 (risk $750); CL 1/12/22 +$2,800 (risk $750, 373.3%); ES 1/6/22 +$1,061 (risk $925, 114.7%); NQ 11/17/21 +$3,545 (risk $1,843); NQ runaway 12/16/21 +$2,875 (risk $1,080, 266.2%); NQ runaway 8/11/21 +$2,600 (risk $1,500) | Slides p.7–9, 60, 66, 78, 81, 86, 105, 111, 124, 132 | Notes-writer sums: total +$27,626 on $11,893 risked (2.32× aggregate R), mean +$2,302/trade — computed by adding the "Result"/PnL and "Risk $$$" boxes on each slide; NOT a track record (no losers shown). |
| Live trading 10 Mar 2022: "We've lost practically EVERY trade we taken???" | Chat 03/10 10:22 Jeffrey | participant report; multiple MNQ/MCL/MES stop-outs that morning [Chat 03/10 09:44–11:27] |
| Sierra Chart $38/month, package 5 required | FAQ p.5 | stated |

**No trade log** exists in the archive; the only aggregate stats are the slide-17 summary row.

## 9. Worked examples

1. **ES rebound short, 24 Feb 2022 (pre-class):** sell 1 ES @ 4,153 near VWAP after pullback; T1 4,135.50 filled in 10 minutes; +$875 on $500 risk (stop printed as "15,230" — typo) [Slides p.7].
2. **YM rebound off HVA, 31 Dec 2021:** sell 5 YM @ 36,335; stop 36,380 (45 pts, $1,125); buys 36,281 / 36,254 / 36,225 / 2× 36,260; 79 pts, +$1,975, 175.6% of risk, < 1 hr [Slides p.8, 59].
3. **NQ rebound, 19 Jan 2022:** sell 3 NQ @ 15,197 (fast EMA at VWAP on 754-tick, rejected from HVA); T1 15,165 / T2 15,130 / T3 15,090; stop 15,230; fills 15,171 / 15,139 / 15,133; +$2,945, "Ratio ~1:5", < 30 min [Slides p.9, 106].
4. **NQ TF3 swing, 1 Dec 2021:** buy 1 @ 16,323.50, stop 16,260 (63 pts / $1,260); sold 16,373.50 (+50 pts, $1,000) in 4 hours; "Risk was Zero in just 30 minutes" (stop to B/E) [Slides p.60].
5. **NQ breakout (runaway short), 23 Feb 2022:** sell 1 @ 13,640 below LOD, stop 13,680 (40 pts, $800), cover 13,570 (+70 pts, $1,400) in 1 hr; initial R:R 1:3, actual 1:2 [Slides p.66].
6. **NQ rebound short, 23 Feb 2022:** sell 1 @ 13,860 at VWAP/fast-EMA, stop 13,895 (35 pts, $700), cover 13,720 (+140 pts, $2,800) in <3 h; initial 1:6, actual 1:4 [Slides p.78].
7. **ES rebound long, 25 Feb 2022:** buy 1 @ 4,285 (pullback to VWAP), stop 4,270 (15 pts, $750), sold 4,360 (+75 pts, $3,750) in 3 h; actual 1:5 [Slides p.81].
8. **CL TF3 short, 12 Jan 2022:** sell 3 CL @ 82.90, stop 83.15 (0.25, $750), covers 82.30 / 81.95 / 81.65; +$2,800 (373.3%) over 25 h [Slides p.86].
9. **ES rebound, 6 Jan 2022:** buy 2 @ 4,695.25 avg, stop 4,686 (9.25 pts, $925), sells 4,701 and 4,707.50; +$1,061 (114.7%) [Slides p.105, 118].
10. **NQ rebound (scaled), 17 Nov 2021:** 6 lots built 16,297.50–16,336.25 (avg 16,317.42), sold avg 16,346.96; +$3,545 (micro $354.50); initial risk $1,843 : reward $3,480 [Slides p.111].
11. **NQ runaway "breakout front run", 16 Dec 2021:** 4 lots avg buy 15,976.75, stop 16,040 (13.5 pts, $1,080), sells 16,026.50 ×2 / 16,007.75 / 15,990; +$2,875 (266.2%) [Slides p.124].
12. **NQ runaway short, 11 Aug 2021:** sell 4 @ 15,010, covers 14,985 / 14,976 / 14,965 / 14,984; +$2,600 in 20 min (micro $260); initial $1,500 : $2,700 [Slides p.132].
13. **CL CCI demo (2020, 377-tick):** s1 CL @ 19.93 at CCI overbought, b1 @ 19.45 / 19.70 at oversold; PnL $710 on $360 risk [Slides p.43].

## 10. Where SpotGamma / ORATS / TrendSpider plug in (notes-writer's mapping)

- **TrendSpider / Python:** the system is fully mechanical on tick bars — VWAP (Globex-anchored), EMA 10/50 on tick bars, CCI(14) thresholds, HOD/LOD ±2 pts stop entries, and Golden-Key point stops/targets. Rebuild with tick-aggregated ES/NQ data (1594/754 trades per bar); volume profile HVAs from 365-day composite profile (POC/HVN detection). Backtest TF1 rules with the 11:15–13:00 CT no-new-trades window.
- **SpotGamma:** HVA nodes on ES/SPX frequently coincide with high-OI strikes / Call-Put Walls; Vol Trigger vs. VWAP regime (above = rebound longs, below = shorts) is a natural filter to test. Hiro/gamma-flip intraday could stand in for Joe's "correlated markets already bounced" tell.
- **ORATS:** no options component; only use is ES implied-move as a proxy for the "range regime" (tight/medium/wide) that selects the Golden Key row.

## 11. Testable hypotheses

1. H_rebound: On ES 1594-tick bars (2019–2025), when slow EMA(50) > VWAP, fast EMA(10) touches VWAP, and CCI(14) < −200, a limit long at VWAP with the Medium Golden-Key stop (5.5 pts) and T1 (4.5 pts) wins > 55% and has positive expectancy after $4 RT commissions.
2. H_runaway-range: Buy-stops 2 pts above the Globex HOD have a higher hit rate to T1 (Tight 3.5 pts) when the day's range at signal is < 30 ES pts than when ≥ 30 (Joe's range caveat); reject if the difference is < 5 percentage points.
3. H_globex-high: Breakouts above a Globex high outperform breakouts above a cash-session-only high (win rate to +2R before −1R).
4. H_lunch: Rebound/runaway signals fired 11:15–13:00 CT have lower expectancy than 08:30–10:30 CT signals (volume-driven S/R fails in drift).
5. H_HVA-defense: Trades with an HVA node between entry and stop are stopped out less often (< 35%) than trades without one (> 45%).
6. H_EMA-trail: Trailing 3 pts behind EMA(50) captures more of the post-T1 move than a fixed T2/T3 grid in Wide regimes but less in Tight regimes.
7. H_micro-fees: With identical fills, MES/MNQ versions of the 12 example trades net < 8% of mini P&L after fees (i.e., fee drag exceeds 20% of gross on micros), which would confirm the "unfavorable skew" warning.
8. H_CCI-bands: The optimal CCI threshold tracks the 21-day range (200 average / 225 moderate / 250 wide), i.e., rebound win rate is maximized at 250 in Wide regimes and 200 in Tight regimes.

## 12. Contradictions with other Simpler material or textbooks

- Title date "February 26th, 2021" vs. 2022 trade dates and 2022 live trading [Slides p.1 vs p.7, 151].
- Two different cumulative P&L figures: $312,292.26 [Slides p.17] vs. $290,647.56 [Slides p.18]; "3023%" vs "2806%".
- TF3 defined as 0 min–4 weeks [FAQ p.3] vs. 0–3 weeks [Slides p.22, 75]; slides p.84–85 headline "Time Frame 3 - 0 min - 3 hours" (typo).
- ES pre-class stop "15,230" [Slides p.7] is an NQ price (copy error); "Ratio ~1:5" on NQ 1/19 uses $660 risk for a 3-lot trade whose stop (33 pts) implies $1,980 [Slides p.9].
- EMA lengths: slides/FAQ 10 & 50 [Slides p.40][FAQ p.1] but the Tradovate 60-min/hourly charts use 8 & 34 [TradovateCB]; a participant asked whether Joe's EMAs are 8/21 — moderator: 10/50 [Chat 03/10 10:33–10:38].
- Golden Key v1 vs "2.0" tables give different stops for the same regime (ES Tight 2.5 → 6.5) with no rule for which to use [Slides p.93–94].
- Risk cap 10% of account on day 1 [Slides p.56] is far above the 2–5%/trade guidance in JC's Small Lot class [small-account-growth.md §5] and Weekly Wires' 5% weekly NLV stop.
- Alert-book track record is on a $10K *margin* balance, so percentage returns are on margin, not on capital at risk — not comparable to account-return figures in other courses.
- Textbook: VWAP mean-reversion in a trending market is standard; the claim that CCI is a "LEADING INDICATOR" [Slides p.42] is not supported by the CCI construction (it is a normalized deviation from a moving average — coincident/lagging).

## 13. Undisclosed / open questions

- Exact VWAP anchor for stocks/futures across platforms (Tradovate anchors at Globex open; TOS/Sierra differed by 10 ES pts in the live room [Chat 03/09 14:20–14:23]).
- "3NQ = 5 pts" trail value and CL "2 pts" units (ticks? cents?) [Slides p.130].
- How to pick Golden Key v1 vs 2.0, and the exact 21-day range computation (daily H−L on RTH or Globex?).
- Middle-Out and Day-Reversal setups (3 of Joe's "5 main setups") are named [Slides p.98, 107] but not taught.
- Overnight swing (TF2/TF3) stop management ("do you trade without stop losses?... following your swing trades I get stopped out but you're still in the next day" [Chat 03/10 11:32–11:37 Joel B]) — unanswered in text.
- HVA drawing methodology beyond "line sticks out to the right"; number of levels per product; whether monthly merges are re-done.
- Slides 68–73 are placeholder text ("Insert example of a slow ES market") — fast/slow market classification never delivered.
- No losing-trade examples, no per-signal hit rates, no drawdown of the alert book (waterfall shows one red month, magnitude unreadable) [Slides p.19].
- Sierra .Cht chartbooks are binary; study parameters not recoverable here (only Tradovate JSON was parsed).
