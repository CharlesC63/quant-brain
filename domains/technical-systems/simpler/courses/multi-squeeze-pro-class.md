# Multi Squeeze Pro Class ELITE — "Multi Squeeze & Multi Histogram" (John F. Carter, May 2020) — distilled notes

Distilled 2026-09-03. Instructor John F. Carter (Simpler Trading). Strategy class Saturday **May 16, 2020**; Pro live-trading May 19 and 21; Elite live-trading May 27 and 28, 2020 `[MSP p23]`. This is the **2020 Squeeze Pro / Multi-Squeeze Pro** generation — six years before the Squeeze Ultra tools the KB specs describe — so these notes record *deltas* against `indicators/squeeze-ultra.md`, `multi-squeeze-ultra.md`, `multi-histogram-ultra.md`, `triple-squeeze-pro.md` and ATLAS §3, not the shared mechanics.

**Sources and tags**
- `[MSP pN]` = "Multi Squeeze Pro and Multi Squeeze Histogram.txt", 211 pp (Saturday deck). **92 pages are image-only or blank**: 2, 9, 12, 14–15, 18, 20–21, 28–33, 37, 44–47, 49, 51, 53, 59–71, 74, 79–80, 93–94, 96–98, 100, 106, 110–116, 122, 125–129, 132–133, 135–136, 138, 140–142, 145–152, 154–155, 157–161, 166–168, 171, 175, 177, 187, 192–194, 207 — including the Squeeze Pro definition slides (44–47) and the Multi-Squeeze Pro walkthrough (59–71).
- `[LT sN]` = "Live Trading.txt", 78 slides (pptx). s2–37 = Tuesday May 19; s38–59 = Thursday May 21; s60–78 undated (their May 29 / Jun 5 weeklies fit the Elite days ⟨synthesis⟩). 34 slides are image-only: 8–9, 11–12, 14–15, 17, 19–21, 23–25, 27, 34–35, 41, 43–47, 49–51, 56, 58, 60–64, 66, 68.
- `[SCAN]` = "SqueezeScansMay2020.txt", 1 p — thinkorswim scan *conditions* (one-line booleans against built-in and ST studies), rendered in §7 as conditions, not study source.
- No chat logs.

---

## 1. Thesis

- The squeeze detects "Greater Than Expected Moves. Whether it is a monthly chart or 5 min" `[MSP p27]`; "The market makers always price in expected move … based on the greeks. They DO NOT take into account a squeeze" `[MSP p39]`; "NO SQUEEZE, NO TRADE … I miss a lot of moves!" `[MSP p40]`.
- The new claim is confluence: "multiple squeezes setting up on multiple time frames – I've found these tend to become both the highest probability trades as well as the best movers" `[MSP p52]`; "18 Time Frames = 18 Potentials for Anticipated Future Demand (AFD)" `[MSP p54]`; "Fuse Trades": the small timeframes fire and "roll into" the medium, which fire into "Longer time frames, which are the bomb that explodes" `[MSP p56]`.
- The Multi-Histogram answers "How do you know if the squeeze is setting up to fire long or short? … Before, we had NO IDEA if the squeezes were bullish or bearish" `[MSP p73, p77]`. Cycle frame: rallies take energy, declines only "a lack of buyers"; the tools "anticipate future demand" (BUY) and "slowing of demand" (SELL) `[MSP p105]`; histogram colours are labelled mark up / distribution / mark down / accumulation `[MSP p72]`.
- May-2020 framing, all [claimed] press figures: Robinhood +3M accounts, volume tripled, "72% of equity trades … 'buy orders'"; TDA +600K; "90% of them are going to lose money … It might as well be yours"; "Top 5 Most Volatile Of The Last 100 Years" `[MSP p5, p7–8]`.

## 2. Setup definition

**2a. Squeeze Pro tiers (2020 wording).** "Most Frequent: The Black Dots are the loosest high probability setting. Medium Frequent: The Red Dots (standard squeeze) are moderately tight. Least Frequent: The Orange Dots are the tightest setting. Black dots are the only ones that can happen by themselves" `[MSP p48]`; "Black Dots can turn into Red Dots. Red Dots can turn into Orange Dots … If you see Orange Dots, they are on top of red dots and black dots" `[MSP p50]`. **The deck never prints the band parameters** (slides 44–47 are images). The scan file names the tiers `"Low"` = black, default = red, `"High"` = orange `[SCAN]`; the numbers come from the KB's code-derived spec — SMA20 ± 2σ vs SMA20 + SMA20(TR) × 2.0 / 1.5 / 1.0, tightest tier wins `[indicators/triple-squeeze-pro.md §3]` — and Purdy's watchlist column (nk 2.0 / 1.5 / 1.0) `[courses/triple-squeeze-pro.md §7]`. The "traditional" squeeze is the built-in `TTM_Squeeze()`, i.e. the red 1.5× tier `[SCAN]`. Delta vs Ultra: length 20, SMA basis here; 13/21, EMA-hybrid there `[indicators/squeeze-ultra.md §3, §7]`.

**2b. Histogram.** Light blue = above zero rising; dark blue = above zero falling; red = below zero falling; yellow = below zero rising `[MSP p72]`. The scan definitions use **strict** inequalities in all four buckets `[SCAN]`, so `hist == hist[1]` or `hist == 0` belongs to none — vs "otherwise yellow" in Multi-Histogram Ultra and "equal = falling" in Squeeze Ultra `[indicators/multi-histogram-ultra.md §3]` `[indicators/squeeze-ultra.md §3]`. The 2020 histogram is the built-in length-20 TTM regression histogram ⟨synthesis from the default call⟩.

**2c. Multi-Squeeze Pro / Multi-Histogram Pro.** 18 timeframes: "Orange = all 3 squeezes. Red = black and red squeezes. Black = black only. Green = no squeeze" `[MSP p54]`, plus the histogram colour per timeframe `[MSP p75–77]`. Timeframes named in text: 5/10/15/20/30 min, 60 min, 2H, 4H, 195 min, D, W, M `[MSP p55, p83, p85, p88, p99, p121, p211]` — 12 of 18. "Monthly chart is the most powerful" `[MSP p99]`. Delta vs 2025 Ultra strips: six user slots, EMA-hybrid bands `[indicators/multi-squeeze-ultra.md §2–3]`.

**2d. EMAs and trend gate.** EMAs 8, 21, 34, 55, 89 on all timeframes `[MSP p35–36]`. "If, at the time of the squeeze, the moving averages are all stacked positive … AND price is above the 34, the odds of the stock moving higher are 85%" `[MSP p36]` [claimed]. "Short setups can have 'sloppy moving averages crossing each other' whereas long setups need to be textbook" `[MSP p36]`.

**2e. Direction during the squeeze.** "If histogram is above zero AND price is above 21 EMA, solid long potential. If histogram is below zero and price is below 21 EMA, solid short potential" `[MSP p38]`. "4H Yellow, all above blue = Slingshot (The end of accumulation and the start of mark up)" `[MSP p78]` — a fourth "slingshot" for the ATLAS register `[ATLAS §3]`.

**2f. Hierarchy and charts.** "A larger term squeeze (daily or higher). A medium term squeeze (60m, 2H, 4H). A cluster of smaller squeezes (5m, 10m, etc)" `[MSP p55]`. Layouts: volume / Squeeze Pro / EMAs / both Multi strips `[MSP p209]`; 10X bars + Squeeze Pro + arrows + "Squeeze Pro Stats" `[MSP p210]`; three-grid **Daily / 195 min / 30 min** with the strips, EMAs, EarlyInNOut Bars, Squeeze Pro, VolumeAvg `[MSP p211]`. ATR on TOS defaults `[MSP p208]`.

**2g. EarlyInNOut Pro (2020).** "The green dots happen when there are only black dots and they are about to fire. A green BAR happens when a red or orange dot is about to fire … Orange dots will always fire before red and black dots. Red dots will always fire before black dots" `[MSP p131]` — "always" is definitional under nested tiers (bands widen through 1.0× before 1.5× before 2.0×) ⟨synthesis⟩. Internals undisclosed; the ATLAS gloss (`ST_EarlyInNOutPRO(7,9)` recolouring) is the 2026 version `[ATLAS §9]`.

**2h. 10X bars and channels.** Green/red/yellow = momentum up/down/none, "Momentum and Conviction" `[MSP p144]`; "if the bars turn yellow or red – the condition for being long is no longer valid, so we exit" `[MSP p188]`; spec in `courses/10x-formula.md §2a`. 21-bar price channels are S/R and "mid-point" on 30M and above `[MSP p139]`; after a 21-bar high "at some point IT WILL REVERSE on profit taking" `[MSP p156]`.

**2i. Markets.** Stocks (TSLA, LULU, NET, CME, IWM, BKNG), ES/NQ and their options, SPY/QQQ `[MSP p83–91, p108]`. For shorts "my first choice BY FAR is the indexes" — liquidity, no upgrade risk, fewer charts `[MSP p108–109]`.

## 3. Entry rules

1. **Be positioned before the fire.** "scale in over the course of a few days … when the squeeze starts, price is near the 34 EMA. Once it crosses back above the 21, it's a buy signal … the goal is to 'be positioned' when the squeeze fires" `[MSP p34]`. "When do I get in? (After 5 red dots)" `[MSP p38]`.
2. **21 EMA order, 8–34 zone.** "the ideal entry is the 21 EMA. But the entry zone is in between the 8 and 34 EMAs. It's fine to scale in at the 8, 21 and 34 … Most stocks will head back to the 21 while the squeeze is forming" `[LT s16]`. "Set your limit orders and get ready for the next pullback" `[LT s2]`; near the level, "don't be a dick for a tick. Just get the position!" `[LT s3]`.
3. **Price the GTC limit with delta.** AMD 55.10, daily 21 EMA 53.32, distance 1.78; "delta 70 … 1.78 × .70 = 1.25. Current June $51 calls are 6.00. Minus 1.25 is 4.75. Boom" `[LT s10]`; EA 7.90 vs 10.25 `[LT s13]`; recheck the 21 EMA "every few days … It's ok if you just leave it – remember we want to catch those algo flushes" `[LT s13]`.
4. **Anticipate the stop-run.** "algos routinely run stops … WORK pushes through support on high volume, flushes down towards $29 then quickly moves back to $31 … place buy orders at these 'flush' zones. Often times this will line up with the 21 EMA on the daily" `[LT s28–29]`; "the best entries often happen after a 'flush of volume' through key support in an uptrend" `[MSP p143]`.
5. **Clean or not.** "If Clean, get in early. If not clean, wait until it fires, pass, or do a non directional strategy like long strangles or straddles" `[MSP p130]`; "clean" is otherwise undefined ⟨synthesis: §2d–2e satisfied⟩.
6. **Extended but close** → "if the calls are expensive … do a call debit spread. These are VERY forgiving" `[LT s16]`.
7. **Size up only on alignment**: index (SPY/ES/QQQ/NQ) daily or weekly squeeze + stock squeeze + sector-ETF squeeze, "Last? I want to see that the 10 day SMA of the put call ratio is neutral to bearish, meaning above .90 at a minimum" `[LT s65]`.
8. **Timeframe leg-in ladder** (W, D, 2H, 30M all squeezing): "Buy 'next week's' Delta 70 calls at the 30M 21 EMA. Buy 3-4 week out Delta 70 calls at the 2H 21 EMA. Buy 5-6 week out Delta 70 calls at the D 21 EMA. Buy 8-10 week out Delta 70 calls at the W 21 EMA" `[MSP p81]`.
9. **Intraday read.** ES: 5/15/20/30-min squeezes, histogram below zero but yellow, EMAs stacked, strip mostly light blue/yellow, EarlyInNOut green dots → long `[MSP p83–84]`; CME: strip red/yellow/dark blue, red EarlyInNOut bars, squeezes 5/10/15/20/4H/D/W, EMAs stacked negative → short `[MSP p85–87]`. "Don't anticipate, just participate" `[LT s74]`.
10. **Cadence**: "2 well thought out, well structure trades a week" `[LT s67]`.

## 4. Exit rules

- **Structure**: "as long as the structure of the trade is still valid, I will hold and add on pullbacks (EMAs stacked, price stays above the 34 EMA on a closing basis). If this STRUCTURE fails, then I bail" `[MSP p92]`; "The squeeze is over once the momentum shifts" `[MSP p34]`; 10X yellow/red → exit `[MSP p188]`; EarlyInNOut "for getting out while the getting's good" `[MSP p134]`.
- **ATR ladder**: "Start with 2 ATR stop … if you move 2 ATR from entry in your favor, take off half and move stop to breakeven. From there … every 1 ATR the stock moves up – Trail the stop another 1 ATR … taking 'easy profits' … Exceptions? High short interest stock on a high volume day" `[LT s26]`. Stop = "twice the value of the ATR … of the time frame I am trading"; better, "trade small enough to 'risk the debit' and not worry about a specific stop loss" `[LT s33]`; "trade smaller and use wider stops to stay out of the 'algo generated stop runs'" `[LT s3]`.
- **The course contradicts itself**: "when a stock does puke and break below the 34 EMA on a closing basis, I will often ADD to it and then just try to get out on an 'inevitable' rally back to the 21 EMA mean. Here is LITE" `[LT s33]` (images; outcome absent) vs "If this STRUCTURE fails, then I bail" `[MSP p92]`.
- **Target**: "the 2 ATR move from the 21 EMA … this is where you should be getting OUT not IN" `[LT s55]`. Spreads: "debit spreads, my default target is 70% of the width … credit spreads … 80% of the width" `[LT s18]`; the orders say "(80% of max profit)" and implement it (PCS sold 1.99, buy back 0.40) `[LT s5]` — "of the width" is a slip.
- **Multi-expiry unwind**: "Buy May, June, July, Aug options. Close May when 60M squeeze loses steam. Close June when 4H … July when daily … Aug when weekly" `[MSP p57]`; "leg out … according to time frame" `[MSP p81]`.
- **Hedges**: "You aren't looking to perfectly hedge … If ES gets to 21 EMA, take off the SPY puts" `[LT s57]`; Sunday-night long index futures against SPY/IWM puts — "My longs didn't respond Monday" `[LT s22]`.
- **Slump**: "GO FLAT and take a week off" `[LT s77]`; "The first loss is the best loss … Re entry is only a commission away" `[MSP p172]`.

## 5. Position sizing & risk

- No account size, dollar risk or percentage anywhere. "If you trade big with tight stops, this won't work for you. If you trade smaller and risk the debit or max risk, this will get SO MUCH easier" `[LT s36]`; "position size, position size, position size" `[LT s77]`.
- **Scale with alignment**: "When this 'alignment' happens, I take larger positions. Simply because the odds are so much more in favor" `[LT s65]`; otherwise "play small. Or even better – wait" `[LT s67]`. TSLA: the tools "told me it was ok to: Trade larger than normal size" `[MSP p195]`.
- **Goals**: "5% per week and wire money out" `[MSP p165]`; "2.5% per week does add up … 3.5% or … 5.0% … One week 2.3%. The next … lose 1.8% … 3.9% … average 5.0% … AND wire out 2.5%" `[MSP p169]`; "Making 20% a year doesn't take a lot of skill … 2.5% to 5.0% per week? Takes the skill set of executing a precise plan" `[MSP p182]` [claimed]. ⟨synthesis: 5%/wk ≈ 1,164%/yr, 2.5%/wk ≈ 261%/yr compounded; the deck's own example averages 1.47%/wk.⟩
- **Sizes in evidence** (JC's orders): 10-lots LLY (20 after adding), TSLA, FDX, GLD, NFLX, EA, SMAR, XLK; 1 lot REGN; BABA 100-lot call vertical + 20/10/10-lot puts; CRM 10-lot iron fly and straddle `[LT s4–5, s52–54, s75–76]`.
- Mindset block (Douglas paraphrase, Pressfield, PTJ) `[MSP p162–206]`: "track and watch your equity curve on a week to week basis" `[MSP p179]`.

## 6. Options structure preferences

- Menu: bullish "Long calls, call debit spreads, short put credit spreads, diagonals"; bearish mirror; "Iron Condors? These work great AFTER the squeeze is over" `[MSP p39]`.
- Risk ladder: "Long call: Most reward, most risk. Call debit spread: Medium … Put Credit spread: Low risk, low reward … to smooth out your equity curve, consider spreads" `[LT s18]`.
- **Three structures on one entry** (NFLX at the daily 21 EMA): ATM PCS (highest probability), ATM CDS, ITM call; "ideal … days to expiration: PCS: 8 days, CDA: 15 days, Call: 30 days" `[LT s42]`. Filled: 5 Jun 415C 26.85 (15 DTE), 29 May 435/450 CDS 5.83, 29 May 435/430 PCS 2.32 (8 DTE) `[LT s52]` — the call at 15, not 30.
- **Delta 70** singles throughout `[MSP p81]` `[LT s10]`; TSLA when extended: ATM CDS + slightly OTM PCS (820/840 at 8.25; 800/795 at 1.99) `[LT s16, s4]`.
- **DTE by timeframe, JC verbatim**: 30M → next week; 2H → 3–4 weeks; D → 5–6 weeks; W → 8–10 weeks `[MSP p81]`; May/Jun/Jul/Aug ↔ 60M/4H/D/W `[MSP p57]`. Book: June monthlies (≈ 31 DTE) for FDX, LLY, AMD, EA, GLD; next-week TSLA spreads `[LT s4]`.
- **Not clean → non-directional**: "Straddle = buy a $100 call and a $100 put (delta 50). Strangle = buy a $105 call and a $95 put (delta 30 ish)" `[MSP p130]`.
- **IV condition**: none beyond "calls are expensive … call debit spread" `[LT s16]`; "any moves over 1% are great" `[MSP p195]`. Hedges: SPY/IWM puts, index futures `[LT s22, s57]`; "Long strong longs, hedge with the indexes" `[MSP p13]`.

## 7. Scans / watchlists / checklists

**Sources of trades** `[MSP p118]`: "1. Market Internals 2. Scanner 3. TOS Scans a. Squeezes within 10% of 52 week highs b. Short Candidates c. Just Black Squeezes, Just Orange Squeezes 4. IBD Lists."

**Scanner checklist (verbatim)** `[MSP p119]`: "1. Does it have a Squeeze? 2. Is volume over 500,000 shares? 3. Is the stock near 52 week highs? 4. Bonus: does the sector ETF have a Squeeze too? 5. Bonus: is there high short interest? High short interest is 10% or higher." "I like the 195 minute Squeeze Lists. Filter by High Short % … higher than 10% short interest" `[MSP p121]`. "Daily Bullish Continuation: Click on '52 Wk. Range %' twice" `[MSP p123]`; "Daily Triple Squeeze Pro: Click on the 'Compression' column" `[MSP p124]` (the 2024 scan of `courses/triple-squeeze-pro.md §7`, four years earlier).

**Scan conditions** `[SCAN]`:

| Scan | Condition |
|---|---|
| Traditional: in a red-dot squeeze | `TTM_Squeeze().SqueezeAlert == 0` |
| Traditional: fired | `TTM_Squeeze().SqueezeAlert == 1 and TTM_Squeeze().SqueezeAlert[1] == 0` |
| Pro: black / red / orange squeeze | `ST_SqueezePro_Scan("squeeze type" = "Low")` / `ST_SqueezePro_Scan()` / `ST_SqueezePro_Scan("squeeze type" = "High")` |
| Pro: black / red / orange fired | `!ST_SqueezePro_Scan(type) and ST_SqueezePro_Scan(type)[1]` |
| Histogram light blue / dark blue | `TTM_Squeeze() > TTM_Squeeze()[1] and TTM_Squeeze() > 0` / `< … [1] and > 0` |
| Histogram yellow / red | `> … [1] and TTM_Squeeze() < 0` / `< … [1] and < 0` |

⟨synthesis⟩ If `ST_SqueezePro_Scan(type)` is the nested boolean (BB inside that Keltner), "black fired" is a true release and "red/orange fired" are loosening events — p131's "orange fires before red before black"; if it is the exclusive tier code, "red fired" also triggers on tightening, as the Ultra alerts do `[indicators/squeeze-ultra.md §3]`. Source not in the archive.

Chart link `http://tos.mx/AUqWDiO` `[LT s48]`; morning ritual "review the next 5 slides every morning" `[LT s69]` (images).

## 8. Numbers & statistics quoted

Flags as ATLAS §5: **U** unverifiable · **D** definitional · **A** arithmetic · **I** implausible steady state · **M** measured against by the desk.

| Item | Value | Source | Flag |
|---|---|---|---|
| Stacked 8/21/34/55/89 + price > 34 at the squeeze → "moving higher" | 85% | `[MSP p36]` | U [claimed]; **M**: S1b F2 (stack) ≈ F1 |
| Squeeze duration | "8 to 10 bars" on every timeframe; 5 min = 40–50 min | `[MSP p38]` | U; Stats Ultra length 5 / run 7 `[ATLAS §5]` |
| Entry timing | "After 5 red dots" | `[MSP p38]` | D; **M**: S1b F3 (≥ 6 bars) no better |
| DTE ladder | 30M next wk; 2H 3–4 wk; D 5–6 wk; W 8–10 wk; Δ70 | `[MSP p81]` | D — JC verbatim, see §12 |
| Structure DTE | PCS 8 / CDS 15 / call 30 | `[LT s42]` | D |
| Stop / scale / trail | 2 ATR; half at +2 ATR, stop to BE; trail 1 ATR per ATR | `[LT s26, s33]` | D |
| Target | 2 ATR from the 21 EMA | `[LT s55]` | D; **M**: S1b P(+1.5 ATR first) 0.36–0.38 on any entry |
| Spread targets | debit 70% of width; credit 80% of max profit | `[LT s18, s5]` | D (= WW slides `[ATLAS §4]`) |
| GTC pricing | 55.10 − 53.32 = 1.78 × 0.70 = 1.25; 6.00 − 1.25 = 4.75 | `[LT s10]` | D (checks) |
| LLY average after add | 6.80 and 3.45 → "5.08" | `[LT s53]` | A (5.125) |
| Scan filters | vol > 500K; SI ≥ 10%; near 52-wk high; 195-min lists | `[MSP p119–121]` | D |
| Push-it filter | put/call 10-day SMA ≥ 0.90 | `[LT s65]` | U |
| Weekly goal | 5%/wk, wire 2.5%; "20%/yr takes no skill" | `[MSP p165–182]` | I |
| "Stat of the Day" | SPY > 50 SMA and > 2% below 200 SMA, since 1928 → next 2–12 wks −2% to −10% "82% of the time" | `[MSP p13]` | U (uncited) |
| Trend fraction | PTJ "about 15 percent of the time" | `[MSP p173]` | U; "80/20" elsewhere `[ATLAS §5]` |
| Straddle / strangle | Δ50 / "Δ30 ish" | `[MSP p130]` | D |
| Anecdotes | TSLA "$1M in a day … $1.5M", "$20.00 (12%) in 1 day"; WORK "quarter million" | `[MSP p191–195]` `[LT s32]` | U |

No hit rate, expectancy, sample or P&L for the squeeze or the multi-squeeze is given; "Squeeze Pro Stats" is on the layout `[MSP p210]` with no output quoted.

## 9. Worked examples

- **ES / CME / LULU / NET** (May 2020, intraday): the §3.9 reads; LULU had green EarlyInNOut bars, EMAs "tight, trying to stack positively", 15/20/30-min squeezes → long `[MSP p83–91]`; NET captions are placeholders. IWM monthly = mark down `[MSP p99]`; TSLA 15-min "quick hit" `[MSP p104]` (images).
- **May 19 book** `[LT s4–5]`: FDX Jun 120P 8.28 → 19.50, 110P 3.69 → 11.50; TSLA 29 May 820/840 CDS 8.25 → 14.00 (70% of width), 800/795 PCS 1.99 → 0.40 (80% of max); LLY Jun 155C 6.80 → 12.50; GTC AMD Jun 51C 4.75, EA Jun 110C 7.90, GLD Jun 160C 4.20.
- **May 21** `[LT s38–40, s52–54]`: S&P "approaching the 200 period SMA … will act as resistance"; LLY weak → added 155C at 3.45 (20 lots, target cut to 7.25); GLD filled 4.20 → 8.00; AMD cancelled; NFLX at the daily 21 EMA with the three-structure stack (targets 35.00 / 10.50 / 0.50). "down on LLY, then up on GLD, FDX, NFLX and TSLA" `[LT s59]`. Final outcomes absent.
- **Elite-week targets** `[LT s75–76]`: REGN Jun 560/580 call vertical → 14.00 (70%); EA 110C → 14.50; SMAR 55C → 5.50; CRM 29 May 182.5/190/182.5/175 iron fly and 182.5 straddle both "BUY … TO CLOSE" at 3.00 (sold to open ⟨synthesis⟩; CRM reported May 28); BABA 5 Jun 200/205 call vertical buy-to-close 0.40 ×100 with Jun 210/205/190 puts → 16.00 / 11.50 / 4.50 (a short BABA book); XLK Jun 99/92 puts → 8.00 / 3.00; NFLX 29 May 420/415 PCS → 0.40.
- **WORK**: flush to ~$29, back to $31; "a quick move to the 8 EMA on the daily and 21 EMA on the 195M … Anyone staring at the 1 minute chart panicked" `[LT s29–32]`. **LITE**: add-below-the-34 example, images `[LT s33–35]`.

## 10. Where SpotGamma / ORATS / TrendSpider plug in (notes-writer's mapping)

- **SpotGamma.** "Alignment" `[LT s65]` and "algo flush zones" `[LT s28–29]` are positioning claims; the observable is dealer gamma and the walls. Put the 21-EMA GTC ladder where the daily 21 EMA meets the Put Wall / Hedge Wall (the flush through support is the below-VT vacuum); take the "2 ATR from the 21" target at the first Large Gamma / Call Wall; "if ES gets to 21 EMA, take off the SPY puts" `[LT s57]` → take-off at Zero Gamma / VT. Route "short the indexes" `[MSP p108]` to negative-gamma day trades only — S2 found swing shorts in negative gamma weakly wrong 2016–2026 `[docs/REGIME_PLAYBOOK.md §9]` — and "iron condors after the squeeze" `[MSP p39]` to positive gamma, where S4 found tier-2 squeezes a premium-selling state (+0.22 SD) `[docs/REGIME_PLAYBOOK.md §11]`. HIRO is the intraday "flush of volume" `[MSP p143]` read.
- **ORATS.** Put/call 10-SMA ≥ 0.90 `[LT s65]` → CBOE total P/C or ORATS put/call volume (`pc_vol`, ATLAS §3); "calls are expensive → CDS" `[LT s16]` is the qualitative form of `iv30d/orFcst20d` (> 1.15 → PCS carries size, < 0.85 → the Δ70 call) `[docs/REGIME_PLAYBOOK.md §11.1]`; the Δ70 recipe `[LT s10]` → strikes-chain delta/theo at the 21-EMA price; the DTE ladders → expirations; the p130 long straddle must be priced against S1 (cheapest-and-most-compressed quintile still realizes 0.87–0.94 of implied) `[research/S1-surface-compression/RESULTS.md]`; earnings are never mentioned (CRM's orders sit on its report) → `wksNextErn`, row 11. Short interest is FINRA data, not ORATS.
- **TrendSpider.** The `[SCAN]` conditions are BB(20,2σ) vs KC(20, ×2.0/1.5/1.0, SMA-TR) plus histogram sign/slope; the 18-slot strip exceeds per-chart MTF references — build it as scanner columns; the p119 checklist is one scan (volume, 52-wk %, sector-ETF lookup, short-interest column); the 21-EMA entry is a price alert; the s26 ladder is a Strategy-Tester exit for §11 H6.

## 11. Testable hypotheses (daily OHLCV; universe `liquid_chain` as in S1/S1b; entry next open; market-adjusted returns; 5 bp/side)

1. **"Most stocks head back to the 21 while the squeeze is forming"** `[LT s16]`. Event: first daily bar in Pro tier ≥ 1 with close ≥ EMA21 + 0.5 ATR14 and EMA8 > EMA21. Metric: P(low ≤ EMA21 before tier returns to 0). Null: ≤ 50%. Below 50% the GTC ladder mostly misses the trade.
2. **The 85% stack claim** `[MSP p36]`. Event: first squeeze bar (tier 0 → ≥ 1) with 8 > 21 > 34 > 55 > 89 and close > EMA34. Metric: P(close 10 bars after the release > release close); adjusted 10-day return. Null: ≤ unconditional 10-day up-rate on stacked days (≈ 0.55). Prior (S1b F2): no lift.
3. **Histogram sign + 21-EMA side → direction** `[MSP p38]`. Event: daily release with (hist > 0 ∧ close > EMA21) or the mirror on the last in-squeeze bar. Metric: sign agreement of the 10-day adjusted return. Null: ≤ 52% (S1b: sign alone ≈ chance); falsified unless ≥ +5 pts.
4. **Fuse — weekly confluence** `[MSP p52–56]`. Event: daily release with the weekly tier ≥ 1 at the prior weekly close (resampled). Metric: P(+2 ATR before −2 ATR in 20 bars); 20-day adjusted return vs daily-only releases. Null: equal.
5. **Tier depth** `[MSP p48–50, p131]`. Event: release after a squeeze that reached tier 3 vs never beyond tier 1. Metric: 10-day |adjusted return|, MFE/ATR. Null: equal (S1 prior: tighter → slightly less).
6. **The s26 ladder** `[LT s26, s55]`. Event: release in the histogram direction. Arms: (a) 2-ATR stop / half at +2 / 1-ATR trail; (b) 2 ATR from EMA21 target, 2-ATR stop; (c) close below EMA34; (d) 10-bar hold. Metric: expectancy (ATR), MFE captured, give-back. Null: (a) ≤ (d). Feeds S3.
7. **Put/call 10-SMA ≥ 0.90** `[LT s65]`. Event: SPY daily release long, CBOE total P/C 10-SMA ≥ 0.90 vs < 0.90. Metric: 20-day return, P(+2 ATR first). Null: equal.
8. **"Stat of the Day"** `[MSP p13]`. Event: first day SPX closes above SMA50 and > 2% below SMA200. Metric: 4/8/12-week return; P(< −2%). Null: unconditional (claim 82%). SPX 1928–2025.
9. **Short interest ≥ 10%** `[MSP p119]` `[LT s26]`. Event: release long on SI ≥ 10% (FINRA, lagged) vs < 10%. Metric: 10-day adjusted return; P(MFE ≥ 3 ATR). Null: equal.
10. **Algo-flush entry** `[LT s28–29]` `[MSP p143]`. Event: bull stack, low < EMA21 − 0.5 ATR with volume ≥ 1.5 × SMA20, close back above EMA21 within 2 bars. Metric: 10-day adjusted return vs stack days without the flush. Null: equal.

## 12. Contradictions with other Simpler material or textbooks

- **Desk measurements vs the thesis.** "NO SQUEEZE, NO TRADE" `[MSP p40]` and "market makers … DO NOT take into account a squeeze" `[MSP p39]`: S1 found the most compressed and cheapest-implied names still realize 0.87–0.94 of implied at 10 days, with a tighter coil predicting slightly *less* expansion (Spearman +0.07) — so the p130 long straddle/strangle is bought above subsequent realized `[research/S1-surface-compression/RESULTS.md]`. S1b found the daily fire in the histogram direction at −5 / +3 bp adjusted 10-day (train/valid), P(+1.5 ATR before −1 ATR) 0.36–0.38 = the unconditional control, stack and squeeze length adding nothing — which removes the basis of "85%" `[MSP p36]`, "after 5 red dots" `[MSP p38]` and "the odds are so much more in favor" `[LT s65]` `[research/S1b-squeeze-fire/RESULTS.md]`. Untested: the multi-timeframe fuse (H4), intraday fires, fires by gamma regime.
- **VC-1 needs amending.** `VERIFIED_CLAIMS.md VC-1` says the only formal timeframe→DTE ladder is Taylor Horton's and JC's material has "no 4-hour chart reference for his own trading." This deck has JC's ladder — 30M next week, **2H 3–4 weeks**, D 5–6 weeks, W 8–10 weeks `[MSP p81]` — and a 4H tier (60M/4H/D/W ↔ May/Jun/Jul/Aug) `[MSP p57]`. JC's 2H (3–4 wk) exceeds Taylor's 2h = 5–10+ DTE; his daily (5–6 wk) exceeds his 2026 "30 days"; the book bought ≈ 31-DTE June monthlies `[LT s4]` and a 15-DTE NFLX call against the "ideal 30" `[LT s42, s52]`.
- **Bail vs add below the 34** — internal: `[MSP p92]` vs `[LT s33]`. Chan: stops and signal-reversal exits belong to momentum trades; a fade "will never recommend a stop loss" and exits at the mean `[chan-quantitative-trading.md p.123, p.173–174]`. The s33 add is a stop-less fade to the 21-EMA mean grafted onto a failed momentum trade — Chan-consistent as a fade, not as risk control; `docs/REGIME_PLAYBOOK.md §8` keeps the two families apart.
- **Entry anchor drift**: 34-then-21, zone 8–34 (2020) `[MSP p34]` `[LT s16]` → 5 EMA, "very rare … at the 21" (2024) `[courses/triple-squeeze-pro.md §2b]` → 8/13/21 zone (2026) `[ATLAS §4]`; gate "> 34" `[MSP p36, p92]` vs "> 55" on the 2026 checklist `[ATLAS §4]`.
- **Squeeze definition drift**: Pro 20/SMA, tiers 2.0/1.5/1.0 `[indicators/triple-squeeze-pro.md §3]` vs Ultra 13/21 EMA-hybrid, ideal = tier 2 only `[indicators/squeeze-ultra.md §3]`; this deck treats orange (tier 3) as tightest and best-timed `[MSP p48, p131]` and scans "Just Orange Squeezes" `[MSP p118]` — the 2026 code rejects that tier. 18 fixed timeframes vs six slots; histogram edge case unclassified / yellow / falling `[SCAN]` `[ATLAS §2c]`.
- **Duration**: "8 to 10 bars" `[MSP p38]` vs Stats Ultra length 5 / run 7 `[ATLAS §5]`; playbook default "exit on the histogram, not the count" `[docs/REGIME_PLAYBOOK.md §9]`.
- **Stops**: 2 × ATR of the traded timeframe `[LT s33]` and "outside the 2 ATR band" (Sept-2020 plan) `[courses/options-flow-secrets.md §4]` agree; 1 × ATR14 (2017 10x) `[courses/10x-formula.md §4]` does not; "risk the debit" vs "2 ATR stop" sit in one session `[LT s26, s33]`.
- **Targets**: 2 ATR from the 21 `[LT s55]` = Small Lot's 2 ATR, below Ultra 2.5 / Big 3 3 ATR `[ATLAS §4]`; credit "80% of the width" `[LT s18]` is a slip for 80% of max profit `[LT s5]`, matching the WW slides and above the 40–50% day-trade defaults `[docs/REGIME_PLAYBOOK.md §9]`.
- **Condors "AFTER the squeeze"** `[MSP p39]` vs S4: in positive gamma the tier-2 squeeze *is* the premium-selling state; in crisis, never `[docs/REGIME_PLAYBOOK.md §11]`. The CRM short iron fly / straddle on earnings day `[LT s75]` is the opposite vega of p130's long straddle on the same "don't know the direction" premise.
- **"Short the indexes"** `[MSP p108–109]` vs S2/S4: negative-gamma bear stacks had no reliable family; shorting weakly wrong 2016–2026 `[docs/REGIME_PLAYBOOK.md §9, §11]` — a liquidity argument for day trades only.
- **Trend fraction**: PTJ 15% `[MSP p173]` vs "80/20" in Big 3, Weekly Wires, 10x `[ATLAS §5]`.
- **Sizing vs Chan**: "larger positions" on alignment `[LT s65]` and 5%/week `[MSP p165]` rest on no return series; Chan sizes f = m/s² on a trailing window, half-Kelly, then the worst-loss cap, and treats growth as g = r + S²/2 `[chan-quantitative-trading.md p.110–122]`; REGIME_PLAYBOOK §8 caps at 2% / min(half-Kelly, worst-loss, capital). Weekly wire-outs `[MSP p169, p179]` are the Weekly Wires TPS in embryo `[ATLAS §9]`. "Re entry is only a commission away" `[MSP p172]` ignores the spread cost that turned Chan's ES reversion from Sharpe 3 to −3 `[chan-quantitative-trading.md p.25–26]`.
- **EarlyInNOut**: dots-vs-bars logic `[MSP p131]` vs the ATLAS `(7,9)` recolouring gloss `[ATLAS §9]` — different versions, neither coded in the KB. **10X**: "momentum is accelerating" `[MSP p144]` overstates a lagging DMI/ADX state `[courses/10x-formula.md §12]`.

## 13. Undisclosed / open questions

- The six unnamed Multi-Squeeze Pro timeframes; the image-only definition and walkthrough slides (44–47, 59–71, 79–80, 93–98, 110–116, 125–129).
- Whether `ST_SqueezePro_Scan` is nested or exclusive per tier (§7); what "clean" means operationally `[MSP p130]`; whether "5 red dots" must be consecutive and on which timeframe.
- EarlyInNOut Pro internals; "Squeeze Pro Stats" output `[MSP p210]`; 10X settings on these charts.
- Account size and per-trade risk; final P&L of the May book and Elite targets; LITE `[LT s33]`; the CRM opening trades (two closing orders at 3.00 on overlapping structures) `[LT s75]`; Elite days (May 27–28) carry no dated slides.
- Source and definition of the p13 "Stat of the Day" (sample, "2% of its 200 SMA", 2–12-week window).
- Earnings handling — never mentioned, though FDX (Jun 30), NFLX, LLY and CRM (May 28) carried event risk inside the option lives.
- The Sunday-night futures hedge `[LT s22]`: size, instrument, outcome; s57 says when to take SPY puts off, never when to put them on.
