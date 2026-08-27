# Volume Breakout System ("The Floor Trader's Secret") — distilled notes

Sources (archive `/tmp/sx/courses/Volume Breakout System/`):
- `[FLOOR pN]` = "The Floor Traders Secret_ VOLUME BREAKOUT SYSTEM - Joe Rokop v2.pdf", 86 pp, class deck dated July 8, 2020 (PDF footer slide numbers = PDF page numbers). Primary source.
- `[SLIDES pN]` = "Volume Breakout System - Slides.pdf", 70 pp, an earlier draft of the same deck (same title page, fewer slides, several numbers differ — see §12).
- `[CHECKLIST]` = "Morning Checklist.pdf", 1 p, image-only (read visually), created 2020-06-29.
- `[REG pN]` = "Registering For and Downloading Sierra Charts.pdf", 2 pp, image-only.
- `[DL pN]` = "Sierra Chartbook - DOWNLOAD INSTRUCTIONS.pdf", 3 pp (p1 text + screenshots), created 2020-07-09.
- `[LINK]` = "Joe's Chart Share Link.txt" (two ThinkorSwim share links).
- `[CHT]` = `Chartbooks/` — 8 binary Sierra Chart `.Cht` files, listed in §2.6 (not parseable; contents inferred from `[DL]`).

Instructor: **Joe Rokop**, "Managing Director of Commodities and Equities," Simpler Trading `[DL p3]`; ex-NYMEX floor, proprietary and commercial/physical trader, "15 years experience," "chief architect of algorithmic and high-frequency trading strategies" `[FLOOR p6–8]`. Class July 8, 2020; live-trading sessions July 14/16/21/23, 2020, 9am–12pm CT `[FLOOR p1, p84]`. Platform: Sierra Chart (with Infinity Futures) and a pre-built ThinkorSwim chart `[FLOOR p82; DL p1]`.

---

## 1. Thesis

- Goal: "superior risk adjusted returns that are uncorrelated with traditional long investments" by capturing "moderate price movements in either direction" via "short, medium, and long term trends in various markets," adjusting "risk : reward ratios / absolute tick values based on market volatility and range" `[FLOOR p3–4]`.
- Works "exceptionally well due to: wide market ranges, high volume, big swings, high probability technical setups" (2020 context) `[FLOOR p5]`.
- Claimed edge: floor/OTC "market flow / volume knowledge," "pattern recognition to keep out of losing trades" `[FLOOR p8]`.
- Design principles: "trade signals are black and white," "we use multiples of 3 for easy scaling," "monetary risk : reward is predetermined" `[FLOOR p11]`. Futures rationale: liquidity, leverage ("margin requirements for oil are often as low as 5%... $10,000 of oil futures for only $500"), "less than 50 major futures markets and you can often get by with only watching 3 to 5" `[FLOOR p18–22]`.
- Core mechanism: **VWAP is a magnet and/or support/resistance** `[FLOOR p27]`; volume-derived HVA nodes are where moves stop or stall `[FLOOR p42–43]`; Market Delta / $TICK tells "who is in control" `[FLOOR p47]`.
- Closing summary of "why most traders fail": poor R:R setups; too many or too few trades; missing "daily ranges" and "correlations"; missing a "volume based charting system" `[FLOOR p83]`.

## 2. Setup definition

### 2.1 Three core charts `[FLOOR p13]`
1. **VWAP chart** on a trade/tick chart (each candle = X trades).
2. **HVA / Market Profile chart** (volume-at-price histogram).
3. **Control signal**: Market Delta (Sierra Chart numbers bars / cumulative delta) or $TICK (TOS).

### 2.2 VWAP chart contents `[FLOOR p26, p33]`
- VWAP line ("push vs pull," pink).
- **Fast EMA = 10 (white); Slow EMA = 50 (yellow)** — "must be calculated off the VWAP Tick / Trade Chart (X Candlesticks)"; "EMA values will of course have different values if calculated off of a typical candlestick chart. Our EMA's (with the VWAP charting system), use volume and thus, are more reliable" `[FLOOR p33]`.
- **CCI** (blue) — "a LEADING INDICATOR" for overbought/oversold and trend strength `[FLOOR p34]`. Threshold key: **Wide 250 / Moderate 225 / Average 200** `[FLOOR p37]`; every setup rule below uses ±200.
- CCI and VWAP formulas are shown as images only (no text) `[SLIDES p27, p43; FLOOR p36]`.

### 2.3 Tick-chart bar sizes (trades per candle) `[FLOOR p28]`
| Product | X trades/bar |
|---|---|
| CL | 377 |
| GC | 377 (listed a second time as 754 on the same slide) |
| YM | 377 |
| NQ | 377 / 754 |
| ES | 1594 |
| ZB | 754 / 1594 (`[SLIDES p26]` says 1594 only) |

Rationale: "Every product has a different amount of total volume traded each day. However, the time of each day is constant. Thus, when evaluating the volume (X) within a specified / constant time range (Y = 23 hours), one needs to ratio the candlesticks appropriately... Note: Total average range is also factored into these calculations looking back 21 days for the optimal value of X" `[FLOOR p28]`. The actual ratio formula is not given (see §13). Numbers are Fibonacci-adjacent (377, 754 = 2×377, 1594 ≈ 2×797).

### 2.4 HVA / Market Profile `[FLOOR p38–44]`
- "Identify the Peaks (or the widest cluster of bars)... Peaks = Support and Resistance" `[FLOOR p42]`.
- **Thick HVA lines** at the widest volume clusters = "stronger and more reliable levels of S/R where one can expect the move to stop. When the market makes a big move and hits a thick HVA, I look to exit / flatten up and wait for a new entry." **Thin HVA lines** at narrow peaks = "lighter levels... where one can expect the move to stall... I will use these levels as targets to reduce my position by scaling out" `[FLOOR p43]`.
- "The chosen time period will dictate recent or long term interest"; pair with "swing high / lows, psychological levels, fibonacci levels" `[FLOOR p44]`. The GC swing example uses a Sierra volume profile with "Profile Period: 1 Months" beside a 240-min chart `[FLOOR p71, chart header]`.

### 2.5 Control signal thresholds `[FLOOR p47]`
Two independent scales on the slide — the Sierra Market Delta thresholds are keyed to the tick-chart size, the TOS $TICK thresholds are **not** (they are a single conviction ladder regardless of chart):

| Sierra Market Delta (per-bar delta) by chart | threshold |
|---|---|
| 377-tick | > +200 buyers in control; < −200 sellers in control |
| 754-tick | ±400 |
| 1594-tick | ±1000 |

| TOS $TICK (any chart) | reading |
|---|---|
| ±600 | moderate conviction |
| ±800 | higher conviction |
| ±1000 | strong conviction |

"Market Delta measures the conviction of a move"; $TICK "shows a tremendous amount of buying conviction (equal and opposite to sell side)" `[FLOOR p47]`.

### 2.6 Market regimes, markets, chartbooks
- Six market conditions to classify before choosing a setup: Bullish/Neutral/Bearish × Quiet/Volatile `[FLOOR p76]` — no quantitative definition given.
- Markets: "I trade multiple asset classes, but Crude Oil is my jam!!! Market Selection is KEY. Do What You Know" `[FLOOR p72]`; "Intimate product knowledge, volume, and understanding gives you a sound fundamental bias. Lean on this bias when you take technical signals" `[FLOOR p73]`.
- **Chartbooks `[CHT]`** (all binary; sizes/dates from directory listing): `Chartbook for Sierra.Cht` (1,226 KB, 2020-06-30) — this matches the "Main" comprehensive chartbook "intended for experienced Sierra Chart users / traders with multiple screens" `[DL p1]`; `Trader Joe CL.Cht`, `Trader Joe ES.Cht`, `Trader Joe GC.Cht`, `Trader Joe NQ.Cht`, `Trader Joe RT.Cht`, `Trader Joe YM.Cht`, `Trader Joe ZB.Cht` (366–848 KB, 2020-07-06) — the "second version... a series of smaller lighter Chartbooks. Each Chartbook contains five charts for each individual product... intended to be loaded / opened at the same time. Thus, you can toggle between Chartbooks displaying one product at a time on one monitor" `[DL p1–2]`. Note RT (Russell) has a chartbook but no tick size in the §2.3 table. The `[DL p2]` screenshot of the NQ chartbook shows: a TPO/volume-profile pane, a 754-trade VWAP chart with CCI, a 30-min chart, a numbers-bars (delta) chart with "Cumulative Delta Bars," and a volume/profile pane.
- Sierra Chart setup `[REG p1–2; DL p1]`: register at sierrachart.com/RegisterStep1.php → Account Management → Activate Services → select **"5 - Advanced - 36 USD/Month"** → Update and Renew Now → pay $36 under Recurring Services → download from the Sierra software-download page → install → log in. Chartbooks go in `C:/SierraChart/SierraChartTransActMA/Data/` (Infinity Futures users) or `C:/SierraChart//Data/` (independent users) `[DL p1]`. "Neither myself nor Simpler Trading has any professional or monetary association with Sierra Charts... the most powerful available charting platform for retail traders - and quite frankly - the least expensive" `[DL p1]`.
- TOS shared chart: `http://tos.mx/KrFMo1E`; "New link 07-15-2020 https://tos.mx/NppcFPb" `[LINK]`.

## 3. Entry rules

Four core setups: 1. Breakouts; 2. Return to the mean (VWAP); 3. Trending into VWAP – RTM expansion; 4. Reversals `[FLOOR p14]` (the earlier deck lists only three: Breakouts / RTM / Reversals `[SLIDES p13]`). "All trades should only be executed in accordance with other associated technicals" (repeated on every setup slide).

### 3.1 VWAP behaviour by regime
- Bullish: from below, VWAP is a "magnet pivot point" — "look for the market to rally up to, and THROUGH, the VWAP after a slow period of neutral chop AND CONTINUE TO RALLY"; from above, VWAP is "magnet support" — "look for a pullback to the VWAP and rest a bid (to go long) just above/near the VWAP... AND RESUME TO RALLY" `[FLOOR p50]`.
- Bearish: mirror — "rest an offer (to initiate a short / cover a long) just under the VWAP" on a pop; or break "down to, and THROUGH, the VWAP after a slow period of neutral chop AND CONTINUE TO BREAK" `[FLOOR p53]`.

### 3.2 Trending (RTM) long — conditions
- From the downside `[FLOOR p51]`: (1) Fast EMA over Slow EMA; (2) both EMAs above VWAP; (3) **CCI under +200** (not overbought); (4) price has dipped under the VWAP. (Draft deck says "CCI above −200" and adds "stalled at a level of support" `[SLIDES p39, p45]` — see §12.)
- From the upside `[FLOOR p52]`: same EMA/VWAP alignment; "CCI under +200 (preferably under −200)"; "Market Price to have stalled over the VWAP"; trigger = "We go LONG when Fast EMA crosses above Slow EMA."

### 3.3 Trending short — conditions
- From the downside `[FLOOR p54]`: Fast under Slow; both under VWAP; **CCI above −200** (not oversold); price fell under VWAP "AND THEN popped back up to VWAP to meet resistance." Entry: "Sell 3 YM @ 26,635 when Market Price pops back to VWAP."
- From the upside `[FLOOR p55]`: same, with "Market Price to have fallen under the VWAP" (CL example per `[SLIDES p34]`).

### 3.4 Reversals `[FLOOR p56]`
- Long: "market to break below the VWAP and then trade sideways near a low. Then, when the Fast EMA crosses over the Slow EMA, initiate your long, and the VWAP should act as a magnet resistance level pulling the market up. Rest an offer on / near the VWAP (to cover your long)."
- Short: mirror ("rally above the VWAP and then trade sideways near a high... Fast EMA crosses under the Slow EMA... Rest a bid on / near the VWAP").
- Draft-deck framing: reversal = "going short during an overall bullish market against the daily trend"; conditions "Fast EMA under the Slow EMA; both to be above the VWAP; Market Price to have made a large move off of, or away from the VWAP"; "Look to take the market back in its overall trend on the daily or the macro" `[SLIDES p48, p50]`.
- **Sizing note: "Generally, I only take reversal with 1 or 2 lots (out of 3 max lots)"** `[FLOOR p56]`.

### 3.5 Breakouts `[FLOOR p59]`
- Long: "look for the market to rally past (or off) the VWAP towards new highs. At this point the Fast EMA will have crossed over the Slow EMA, while Market Price (and both EMAs) will be above the VWAP. **Initiate your long position 2 points above the daily high** and ride the wave up to the next level of resistance (HVA / swing high low / etc)."
- Short: mirror — "**2 points below the daily low**," ride to next support.
- Example checklist on the ES short breakout: Fast under Slow; "Both EMA stalling above the VWAP"; CCI above −200; "Market Price makes a new daily low" `[FLOOR p60]`.
- NQ long: "The NQ bursts out of an HVA Node... bursts out of its daily range and we buy 2 pts above the high" `[FLOOR p61]`.

### 3.6 Order types and alert syntax
- "If you place a 'limit order', instead of trading 'at market', you may well miss your entry on a fast-moving day" `[FLOOR p75]`; limit orders are for resting bids/offers at VWAP/HVA (§3.1).
- Alert shorthand: `b`/`s` = buy/sell, `1` = qty, product, price in ticks-notation, tag `[to open]`/`[to close]`, `SL`: e.g. "**b1 CL 3972 [to open], s1 CL 3920 [to close], stop loss @ 4005**" `[FLOOR p16, p81]`. Floor lingo: buying — say price then quantity ("bidding 41.00 for 10 lots"); selling — quantity then price ("offering 10 lots at 41.00") `[FLOOR p77–78]`.

## 4. Exit rules

- **Targets**: next HVA / swing level `[FLOOR p59]`; thick HVA → "exit / flatten up"; thin HVA → scale out `[FLOOR p43]`. Scale out in thirds ("multiples of 3") `[FLOOR p11]`; the YM short covers "in increments of 50 points" `[FLOOR p54]`; NQ long scales 1 lot each at +35 / +85 / +135 pts `[FLOOR p61]`; YM long scales on Fast-EMA-crosses-under-Slow and at the close `[FLOOR p52]`.
- **Trade Example One ladder (CL)**: t1 = 11 ticks ($110), t2 = 22 ticks ($220), t3 = 33 ticks (printed "$300"; 33 ticks × $10 = $330) "...or MORE with trailing stop loss" → +$660 total on 3 lots `[FLOOR p63]`.
- **Stops — four options** `[FLOOR p65; SLIDES p47]`: (1) move to break-even +1 after the market moves 50% toward target; (2) move to b/e +1 after the market "covers your risk (by magnitude or risk dollars)"; (3) trailing stop "a few ticks behind the slow moving EMA" (50 EMA); (4) trail in increments as each target is hit.
- Conservative vs aggressive stop placement: CL re-engage long example, "Stop @ 40.05 (conservative) --OR-- Stop @ 39.85 (aggressive). Dealers Choice" `[FLOOR p66; SLIDES p25]`.
- **Time stops**: "Most positions (~85%) are closed out by the end of day" `[FLOOR p67]`. Lunch rule `[CHECKLIST, Execution Note]`: "At 11:15 am CT to 1:00 pm CT... Reduce open day trading position by 50% and rarely make new trades; If I am over my goal, I will only risk the monetary balance; I accept that at lunch we enter a drifting market & volume based strategies are no longer viable."
- Reversal exits: cover at/near VWAP (the magnet) `[FLOOR p56]`.

## 5. Position sizing & risk

- Standard clip = **3 lots** (scale in/out in thirds); reversals 1–2 lots `[FLOOR p11, p56]`.
- **Risk per trade example: CL 16 ticks = $160 per lot → −$480 on 3 lots** `[FLOOR p63]`. Targets +$660 → R:R 480:660 = 3:4 `[FLOOR p64]`.
- "Optimal Risk : Reward = 2:3 or >" `[FLOOR p63]`. Expectancy arithmetic as taught: "With a 60% winning ratio: 40% loss × $3.00 = $12.00; 60% win × $4.00 = $24.00; R:R = 12:24 = 1:2" `[FLOOR p64]`.
- "The System is designed to fail... With a win ratio of 65% Wins vs Losses, we PLAN ON LOSING 35 percent of the time. DON'T FOCUS ON A LOSS, we expect them. If our Risk : Reward is too high... good trades are passing us by... we are scared to initiate risk" `[FLOOR p69]`.
- **PnL rules** (monthly/quarterly/yearly): Max Up Day > Max Down Day ("or 1:2"); Number of Up Days > Number of Down Days ("or 1:1"); Average Up Day > Average Down Day ("or 1:1"). "PnL metrics... are dependent account size" `[FLOOR p68]`.
- Holding-period mix: "0 min to 3 hours (60% of trades); 0 min to 23 hours (25%); 0 min to 3 weeks (15%)" `[FLOOR p67]` (draft: 70/20/10 `[SLIDES p58]`). "To avoid the necessity of a large futures account requiring excess margin capabilities, we keep most overnight positions under 2 lots per trade" `[FLOOR p67]`.
- Overnight: "When the market opens at 5pm CT I look to initiate my overnight position based on current technical indicators (S/R levels from HVA)... Around the EURO open from 1 - 3am CT all the charts begin to come together and the overall method begins to FLOURISH" `[FLOOR p70]`.
- Personal-state gate: checklist item 10 — "Should I be trading size? Does pnl momo, psychology, & market conditions warrant big risk?" `[CHECKLIST]`.
- Account-size assumptions: none stated beyond the leverage illustration ($500 margin on $10,000 oil) `[FLOOR p20]` and per-contract dollar risk.

## 6. Options structure preferences

Not applicable — the course is outright futures only (CL, ES, NQ, YM, GC, ZB, RT). Options are mentioned only in the instructor's biography `[FLOOR p7]`.

## 7. Scans / watchlists / checklists

**Morning Checklist (verbatim structure)** `[CHECKLIST]`:
- **Personal Inventory** ("Scale each item from 1 to 10 - add answers get a total: x / 100"): 1. sleep/rested; 2. exercise; 3. diet; 4. mood; 5. "Am I relaxed? Do I feel comfortable with risk and taking stops?"; 6. pressured/worried about a down day; 7. focused, distractions; 8. "Am I cavalier or calculated? Am I properly analyzing the market?"; 9. impartial vs stubborn; 10. "Should I be trading size?..."
- **Market Inventory**: 1. most recent headlines and are they in effect; 2. most pertinent news; 3. "Have I read the proper reports / done recent research / analysis? Twitter, Reuters, PIRA, Schork Report, MarketWatch, etc"; 4. economic events of the day and effect on my markets; 5. "Is there sufficient news supporting the current trend and my directional bias?"
- **Trend Inventory**: 1. current trend — 0min ___ / 15min ___; 2. overnight trend — 12hr ___ / 3hr ___; 3. overall trend — Wkly / Month / Long Term; 4. "Do the trends match up?" Daily / Overall; 5. "Does my bias match the trends?" Daily / Overall; 6. "Does this trend setup facilitate risk-on? Are these market conditions favorable to our strategy?"
- **Technical Inventory**: 1. "Where are spreads pointing at? (specific to crude) CL __ BRN __ ES __ RB __ HO __"; 2. closest HVAs (5 blanks); 3. EMAs / VWAP; 4. last week's high/low and settles; 5. "What are the correlations doing and are they useful? Direction __ Usefulness __".
- **Review Plan**; **Review All Charts and Technicals**; **Execution Note** (lunch rule, §4).

No stock/futures scanner is used; the universe is the fixed list of chartbook products.

## 8. Numbers & statistics quoted

| Claim | Source | Verifiable? |
|---|---|---|
| Tick sizes CL/GC/YM 377, NQ 377/754, ES 1594, ZB 754/1594; 21-day range lookback | `[FLOOR p28]` | Chartbooks would confirm; formula undisclosed |
| CCI key 250/225/200 | `[FLOOR p37]` | — |
| Delta ±200 / ±400 / ±1000 by bar size; $TICK ±600/800/1000 | `[FLOOR p47]` | Testable (H3) |
| Trending long: profit $3,400, risk $600, ~1:5 | `[FLOOR p51; SLIDES p30]` | Single anecdote |
| YM pullback long: buy 3 @10,725 (11:40), sell 1 @10,770 (13:10), 1 @10,800 (14:40), 1 @10,830 (14:59) = "+$4,500" | `[FLOOR p52]` | **Does not compute**: (45+75+105) pts × $5 = $1,125. YM ≈ 10,7xx dates the chart to ~2009–10 |
| YM short: sell 3 @26,635, cover @26,562/26,512/26,462; profit $1,845, risk $750, "~2:5" | `[FLOOR p54]` | Computes: 369 pts × $5 = $1,845; risk = 50 pts × 3 × $5 |
| Trending short (CL): profit $3,800, risk $600, ~1:6 | `[FLOOR p55; SLIDES p34]` | Anecdote |
| ES reversal long: b1 @3128, s1 @3144; profit $800, risk $350 (~1:2) | `[FLOOR p57]` | 16 pts × $50 = $800 ✓; risk = 7 pts |
| Reversal short: profit $1,800, risk $600 (~1:3) | `[FLOOR p58; SLIDES p31–32]` | Anecdote |
| ES breakout short: S3 @3180 on new low, b1 @3167, b2 @3145; profit $4,125, risk $1,050 (~1:4) | `[FLOOR p60]` | 13 + 2×35 = 83 pts × $50 = **$4,150** (slide says $4,125); risk = 7 pts × 3 |
| NQ breakout long: buy 3 @1760, sell 1 @1795/1845/1895 | `[FLOOR p61]` | Implies 255 pts × $20 = $5,100 (not stated); NQ ≈ 1760 dates chart to ~2010 |
| CL risk 16 ticks = $160/lot; −$480 on 3; targets 11/22/33 ticks → +$660; 3:4; 60% win → 1:2 | `[FLOOR p63–64]` | t3 printed "$300" should be $330 |
| Planned win rate 65% | `[FLOOR p69]` | **Unverified** — no track record shown |
| Holding buckets 60/25/15% (draft 70/20/10); ~85% closed by EOD | `[FLOOR p67; SLIDES p58]` | Unverified |
| Oil margin "as low as 5%" | `[FLOOR p20]` | Roughly true for 2020 CL |
| Sierra Chart level 5 = $36/month | `[DL p1; REG p1]` | Platform pricing |

## 9. Worked examples

1. **YM trending long (pullback to VWAP)** `[FLOOR p52]`: "Market sinks toward VWAP and then resumes uptrend — we go LONG when Fast EMA crosses above Slow EMA." Buy 3 @10,725 at 11:40; sell 1 @10,770 at 13:10 on Fast-under-Slow cross; sell 1 @10,800 at 14:40 on the next cross; sell 1 @10,830 at 14:59 at the close. Stated PnL +$4,500 (see §8).
2. **YM trending short (pop to VWAP)** `[FLOOR p54]`: sell 3 @26,635 when price pops back to VWAP after falling under it; cover 1 each at 26,562 / 26,512 / 26,462 (50-pt increments); profit $1,845 vs risk $750.
3. **ES reversal long** `[FLOOR p57]`: price broke below VWAP, went sideways at lows; Fast crossed over Slow → B1 ES @3128; offer rested at VWAP → sold @3144. +$800 vs $350 risk.
4. **ES breakout short (TOS)** `[FLOOR p60]`: new daily low with Fast under Slow, EMAs stalling above VWAP, CCI > −200 → S3 @3180; cover b1 @3167, b2 @3145 at HVA levels shown on the right-hand volume profile. $4,125 stated profit vs $1,050 risk.
5. **NQ breakout long (Sierra)** `[FLOOR p61]`: NQ "bursts out of an HVA node" and its daily range → buy 3 @1760 (2 pts above the high); sell 1 @1795, 1 @1845, 1 @1895.
6. **CL re-engage long** `[FLOOR p66]`: entry near 39.9–40.0 with stop 40.05 (conservative) or 39.85 (aggressive) — "in LIVE TRADING you will learn how to play this move cautiously vs aggressively."
7. **GC monthly swing** `[FLOOR p71]`: GCQ20 240-min chart on 2020-07-17 (last 1812.1) with VWAP and green HVA zones drawn from a 1-month volume profile (nodes ≈ 1680–1700, 1760–1780, ≈1840–1850 resistance); no entry/exit stated — illustrates the "0 min to 3 weeks" bucket.
8. **Alert example** `[FLOOR p16]`: "b1 CL 3972 [to open], s1 CL 3920 [to close], stop loss @ 4005" — a 52-tick target against a 33-tick stop (≈ 1.6:1), consistent with the "2:3 or better" rule.

## 10. Where SpotGamma / ORATS / TrendSpider plug in (notes-writer's mapping)

- **SpotGamma** (ES/NQ only): HVA nodes are volume-derived S/R; SpotGamma Combo/Key Gamma strikes, Call/Put Walls and Hedge Wall are dealer-derived S/R. A thick HVA that coincides with a SpotGamma level is a higher-confidence "flatten" target; a breakout "2 pts above the daily high" that also clears the Call Wall in positive-gamma regimes should be treated as a fade risk, in negative-gamma regimes as continuation. HIRO is the closest analogue to Rokop's Market Delta "who is in control" read for index futures. Not applicable to CL/GC/ZB.
- **ORATS**: no direct role (futures). Could supply the "Quiet vs Volatile" regime label for the six market conditions via IV rank / IV30-vs-HV20 on USO/GLD/TLT/SPY proxies, and OVX/VIX levels for CL/ES.
- **TrendSpider**: can host the VWAP + EMA(10)/EMA(50) + CCI(±200) rule set as alerts on 1-min bars (tick/volume bars only if the plan supports them; otherwise the 377/754/1594-trade bars have to be approximated with 1–3-min bars, which breaks the "volume-ratioed" premise). Volume-profile (visible range) can approximate HVA nodes. Delta/cumulative-delta is not available — needs Sierra/Bookmap.

## 11. Testable hypotheses (event-defined)

1. **RTM long expectancy**: On CL 377-trade bars (proxy: 1-min if tick bars unavailable), event = EMA10 > EMA50, both > session VWAP, CCI(20) < +200, and close crosses back above VWAP after having been below it. H: mean 60-bar MFE ≥ 33 ticks and P(MFE ≥ 11 ticks before MAE ≥ 16 ticks) > 60% `[FLOOR p51, p63]`. Falsified if hit-rate < 50%.
2. **Breakout 2-pt rule**: ES event = new session high/low + 2 pts with EMA/VWAP alignment as in §3.5. H: price reaches the next volume-profile HVA (≥ 13 pts away) before retracing 7 pts (the p60 risk) in > 50% of events `[FLOOR p59–60]`.
3. **Delta thresholds**: On 377-tick CL bars, bars with cumulative delta > +200 (< −200) are followed by higher (lower) closes over the next 10 bars with probability > 55% `[FLOOR p47]`; ES at ±1000 on 1594-tick bars likewise.
4. **Lunch drift**: 11:15–13:00 CT bars have realized range per bar and VWAP-strategy expectancy at least 30% below the 08:30–11:15 CT window `[CHECKLIST]`; falsified if no significant difference.
5. **Euro-open flourish**: 01:00–03:00 CT has higher trend persistence (autocorrelation of 377-tick bar returns) than 19:00–01:00 CT `[FLOOR p70]`.
6. **HVA thickness**: moves into a "thick" node (top-decile volume-at-price) reverse or stall (no new extreme within 20 bars) more often than moves into "thin" nodes `[FLOOR p43]`.
7. **CCI band**: using ±200 as the OB/OS gate (Rokop) vs textbook ±100 changes signal count by ≥ 50% and per-trade expectancy by less than the noise floor — i.e., the gate is mostly cosmetic. Falsified if ±200 materially improves expectancy.
8. **Reported win rate**: the full rule set on 2020 H2 CL data reproduces ≥ 60% winners at 3:4 R:R `[FLOOR p64, p69]`; falsified if < 50%.

## 12. Contradictions

**Within the archive (v2 vs draft deck):**
- Holding-period split 60/25/15% `[FLOOR p67]` vs 70/20/10% `[SLIDES p58]`.
- Trending-long CCI gate "under +200" `[FLOOR p51]` vs "above −200" `[SLIDES p39]`.
- Breakout long conditions in the draft — "NEW daily high... Market Price to have dipped under the VWAP and stalled at a level of support" `[SLIDES p51]` — are internally inconsistent (new high vs below VWAP); v2 drops the dip clause `[FLOOR p59]`.
- ZB bar size 754/1594 `[FLOOR p28]` vs 1594 `[SLIDES p26]`; GC listed as both 377 and 754 on the same slide.
- Reversal-long condition text on `[FLOOR p57]` ("Both EMA's stalling under the VWAP at new lows" and "Market Price stalling above the VWAP at new highs") is a copy-paste mismatch with the definition on `[FLOOR p56]`.
- Arithmetic: YM +$4,500 vs $1,125 computed; ES $4,125 vs $4,150; t3 "$300" vs $330 (§8).
- Four setups `[FLOOR p14]` vs three `[SLIDES p13]`; "Part Five" signals vs "Part Four."

**With other Simpler material:**
- EMAs: Rokop 10/50 on tick bars vs Carter's 8/21 (and 8/13/21 "green zone") on time bars; Rokop trails behind the 50 EMA, Carter trails the 21 EMA or an ATR trailing stop (see `simpler-spotgamma-course-notes.md` §D).
- VWAP-as-magnet reversals (fade extension back to VWAP) vs Carter's Monster Momo "a momentum stock... completely ignores the lines on the chart" (`monster-momentum.md` §1) — mean-reversion vs continuation assumptions.
- Lunch: Rokop cuts size 50% at 11:15 CT; Carter's SPX iron-fly "nice zone" is 10am–1pm CT (`monster-momentum.md` §4).

**With textbooks:**
- CCI (Lambert 1980) uses ±100 as the OB/OS band; Rokop's ±200/225/250 are non-standard and undocumented.
- "Market Profile (HVA)" is used loosely — the deck's definition mixes TPO/time-based Market Profile with Volume Profile `[FLOOR p38–39]`.
- The "60% win → R:R 12:24 = 1:2" slide `[FLOOR p64]` mislabels expectancy ratio as risk:reward.

## 13. Undisclosed / open questions

- The formula ratioing trades-per-bar to a 23-hour session and 21-day average range `[FLOOR p28]` — only the outputs (377/754/1594) are given.
- CCI period (default 14? 20?) and EMA settings inside the chartbooks (binary `.Cht`, not readable here); VWAP anchor (session vs continuous) and whether VWAP resets at 17:00 CT.
- Volume-profile lookback per chart (only the GC example's "1 Months" is visible).
- Definition of "stalled," "slow period of neutral chop," and "large move away from VWAP" — no bar counts or ATR distances.
- How the six market conditions are determined and which setup maps to which.
- Any track record supporting the 65% win rate, the holding-period mix, or the example P&Ls (several of which do not compute).
- Position sizing relative to account equity; max daily loss; how "monetary balance" in the lunch rule is set.
- Live-trading sessions (July 14–23, 2020) are not in the archive; the promised "cautious vs aggressive" stop logic `[FLOOR p66]` is therefore unexplained.
- Correlation and "spreads" inputs on the checklist (CL/BRN/ES/RB/HO) — no rule for how a spread reading changes a trade.
