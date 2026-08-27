# Triple Squeeze Pro Workshop — "Triple Squeezes & Layups" (John Carter, Mar 9 2024) + Live Trading files — distilled notes

Sources:
- Archive `Triple Squeeze Pro Workshop Strategy/`:
  - `[JCW p.N]` = "JC WORKSHOP CLASS.pdf", 45 pp, John Carter. **Pages 3–9 and 11–44 are chart screenshots with text callouts (image-only)** — transcribed from rendered pages; only pp. 1–2, 5(text), 6(text), 10 and 45 carry extractable text.
  - `[INFO p.N]` = "JC WorkShop Triple Squeeze Classroom Details Info Sheet.pdf", 3 pp.
  - `[PLAN p.N]` = "John's General Trading Plan.pdf", 3 pp (byte-identical copy in the Live Trading archive).
  - `[LINKS]` = "Shared Chart Links for TOS - Workshop only -2.pdf", 1 p.
  - `[ZIP:file]` = "Triple Squeeze Workshop Bonus Tools.zip" → `ST_ATRSTOPwALERTSTUDY.ts`, `ST_HOLB_LOHBV2STUDY.ts`, `ST_HTF_KeltnerChannelsSTUDY.ts`, `blank_CustomColumnStudy.ts` (full source; the Triple Squeeze Pro study itself and the Layup Channels study are **not** in the archive — share links only).
- Archive `Triple Squeeze Pro Workshop Live Trading/`:
  - `[LT-LINKS]` = "Shared Chart Links for TOS-2.pdf", 1 p (adds "Full chart layout from JC").
  - `[WLCOL p.N]` = "Squeeze Pro TOS Watchlist Column Code.pdf", 2 pp (Eric Purdy watchlist-column thinkScript).
- No chat logs in either archive. Dates: workshop Sat Mar 9 2024 12–2pm CT; indicator install Thu Mar 7 2024 2pm CT; Elite live trading Tue Mar 26 & Wed Mar 27 2024, 8–9am CT `[INFO p.1]`. Chart screenshots are timestamped 3/6–3/9/2024.

---

## 1. Thesis

- "The Big Money is Chasing the Same Stocks For One Simple Reason – They Have No Choice." Funds are "too big to own more than 1% of an individual stock due to liquidity – but they can own a large percent of a sector"; sector rotation "drives their returns"; "$100M into XLC means $29.5M of that is going into META" (META = 29.5% of XLC) `[JCW p.2]`.
- "When the XLK sector builds up a squeeze (Weekly in this case) then all stocks in the XLK benefit, with the largest stock receiving the most order flow" `[JCW p.3]`.
- "The biggest moves happen when an index, sector and a key top 10 stock in that sector all have a squeeze. Institutional money is coming in fast and aggressive into the biggest stocks" `[JCW p.4]` (QQQ / XLK / MSFT weekly, all squeezing and all breaking to new highs).
- The failure mode the tool is meant to remove: "It's the mediocre setups we CAN'T SEE that slowly kill our trading dreams." MSFT daily squeeze (Sep 2023) "fail so quickly and die? NO SUPPORT FROM XLK OR QQQ. This means NO institutional buying… Squeeze with NO institutional support" `[JCW p.5]`.
- Layup half of the thesis: "Algos work with actual price movement. This is easier for computers to work with. There aren't any nuances etc that can happen with indicators" `[JCW p.10]`; "Algos understand price" `[JCW p.21]` — hence trailing price channels (Layup Channels) rather than indicator levels.
- Carter's plan frame: "Go into looking at the market without a bias"; "My trading relies on the Squeeze. I find it's best to only trade when I have a Squeeze forming" `[PLAN p.1, p.3]`.

## 2. Setup definition

### 2a. Triple Squeeze = stock + sector + index squeeze alignment
- **Definition (as used)**: the traded symbol is in a squeeze on the chart timeframe AND its sector ETF AND a broad index (SPY/QQQ) are in squeezes on the same timeframe. "Triple +" = more than three aligned (e.g., stock + sector + index + several top holdings) `[JCW p.31, p.33]`.
- **Tool**: `ST_TripleSqueezePro` lower pane — one row of dots per symbol (up to 10 inputs, `symbol1…symbol10`, `show labels = Yes`); **red dot = that symbol is in a squeeze on the chart's timeframe, green = not squeezing**; the trader looks for vertical stacks of red across rows `[JCW p.6–9, p.13]`. Squeeze definition inherits the Squeeze Pro/TTM defaults visible in the headers: `TTM_Squeeze(CLOSE, 20, 1.5, 2.0, 1.0)` `[JCW p.4]` and `ST_SqueezePRO` `[JCW p.6]`.
- **Symbol sets actually used** (row 10 at the top → row 1 at the bottom):
  - Broad/daily default: SPY, QQQ, IWM, $DJI, XLF, XLK, MAGS, XLC, XLV, SMH `[JCW p.6–8, p.18–19]`.
  - Mega-cap/intraday set (the input dialog shown): QQQ, XLK, XLC, MSFT, META, AAPL, AMZN, GOOGL, NVDA, TSLA `[JCW p.13, p.20–25, p.30–36, p.41–43]`. For intraday index trading: "take this 30M chart, plot the QQQ, and then have the SPY, XLK, XLC and the 7 MAG stocks underneath – so I can see when they are all squeezing together" `[JCW p.9]` (SPY, XLK, XLC, MSFT, META, AAPL, AMZN, GOOGL, NVDA, TSLA).
  - Sector-specific: for ISRG (XLV) the rows are SPY, XLV, LLY, JNJ, ABBV, MRK, TMO, ABT, DHR, PFE — i.e., index + sector ETF + the ETF's top holdings `[JCW p.15–16]`. Holdings pulled from the SPDR site: XLV as of 3/08/2024 — LLY 11.23%, UNH 8.14%, JNJ 7.10%, ABBV 5.83%, MRK 5.78%, TMO 4.27%, ABT 3.88%, DHR 3.08%, PFE 2.84%, AMGN 2.71% `[JCW p.14]`.
- **Timeframes**: weekly (thesis charts `[p.3–4]`), daily (`[p.5–6, p.15–19, p.27–28]`), 30-minute (`[p.7–9, p.17]`), 10-minute (the working intraday chart, `[p.20–25, p.30–36, p.41–43]`), 2-minute /NQ (`[p.40]`). Plan-level favourites: "Daily and the 30 minute charts. I also like the 195 minute chart" `[PLAN p.1]`. "I also use it on 30M charts" `[JCW p.7]`.
- **Trend filter**: "I like to see the 8 EMA daily above the 21 EMA daily" for an uptrend `[JCW p.27]`; when the 8 crosses below the 21 "it is better to pass on buying the dip – go buy the dip on a stock that is in an uptrend" `[JCW p.28]` (TSLA). Plan-level filters: price above the 34-period MA; stacked MAs on the daily; within 10% of 52-week/all-time highs is "especially good"; a monthly or weekly squeeze is a bonus `[PLAN p.2]`.

### 2b. "Normal range" — HTF Keltner on the 5 EMA
- Daily Keltner Channels set at the **5 EMA ± 1.5 ATR, EXPONENTIAL** average type: "This range in the field prices play in on a short term basis." SPY 3/8/24: daily ATR = 4.75, 1.5 × 4.75 = 7.12, but with EXPONENTIAL smoothing the bands sit 8.82 from the mean — "makes the bands a little wider or a little narrower than standard" `[JCW p.18]`.
- Why the 5 EMA: "While I'm a huge fan of the 21 EMA, for stocks that are on the move, it is very rare that we get a chance to enter at the 21 EMA, while the 5 EMA is tested nearly every day" `[JCW p.19]` (NVDA daily).
- Imported onto the 10-minute chart via `ST_HTF_KeltnerChannels(length 5, ATR multiplier 1.5, higher aggregation = Day)`: "so I know exactly where they are located and I don't get overly excited about price action that plows into those overhead levels" `[JCW p.20, p.29]`. Bonus-file defaults are length 21 / 1.5 / HOUR `[ZIP:ST_HTF_KeltnerChannelsSTUDY.ts]`; Carter's chart headers read `ST_HTF_KeltnerChannels (5, 1.5, DAY)` `[JCW p.20, p.30]`.

### 2c. Layup Channels (trailing price channels)
- `ST_LayupChannels(8, 3, 34)`: yearly channel period **8**, daily channel period **3**, intraday channel period **34** `[JCW p.22]`. On a 10-minute chart: **white = 34-bar (10-min) trailing price channel; yellow = 3-day trailing channel; purple = 8-day trailing channel** `[JCW p.21]`.
- "Layup/Convergence when 2 or all 3 of these levels come together." Strength ranking: "white: support, yellow: strong support, purple: super strong support" `[JCW p.21]`.
- Labels print where price sits inside each range: e.g. META "8 period daily channel: 65%, 3 period daily channel: 57%, 34 period intraday channel: 27%" — "It will tell you this even if you have the upper or lower bars hidden" `[JCW p.32]`.
- **Uptrend chart** hides the high-side plots (dailyHighChannel, yearlyHighChannel, intradayHighChannel — Show plot off; bubbles/titles on) `[JCW p.22]`; keeps Upper Keltner, Mid Keltner, Lower 34, Lower 3D, Lower 8D; hides Lower Keltner, Upper 34, Upper 3D, Upper 8D `[JCW p.31]`.
- **Downtrend chart** (TSLA) is the mirror: "Remove the bottom support lines, and then use trailing 34 bar, 3 day and 8 day price channels as places to short" `[JCW p.25]`; hide dailyLowChannel, yearlyLowChannel, intradaylowChannel `[JCW p.26]`; hide the Upper Keltner band `[JCW p.29]`. "By setting up a 'downtrend' chart… it reminds me to stop looking at it from a 'buy the dip' angle and instead to 'sell the rip'" `[JCW p.30]`.
- Optional: show all six; "interesting in terms of finding layup style momentum to the upside, like when the 34 crosses up through the 3. Generally though with a strong uptrend, I am looking to buy support with squeezes" `[JCW p.23]`.

### 2d. Bonus studies (full source in zip)
- `ST_AtrStopWAlert`: trail type modified, **ATR period 9, factor 2.9**, first trade long, EXPONENTIAL; modified TR = max(min(H−L, 1.5×avg(H−L, 9)), gap-adjusted H−C[1], gap-adjusted C[1]−L); stop = close ∓ 2.9 × EMA9(TR), ratchets, flips on close crossing; blue = long state, red = short; alerts on state flips `[ZIP:ST_ATRSTOPwALERTSTUDY.ts]`. Carter's /NQ chart runs `shared_ST_ATRSTOPwALERT_HG_edit (modified, 9, 2.9, long, EXPONENTIAL)` `[JCW p.40]`.
- `ST HOLB LOHB V2`: lookback 21; **buy arrow = first close above the high of the lowest-low bar of the last 21; sell arrow = first close below the low of the highest-high bar**; plots 21-bar high/low channel and a 21 EMA midline; audible alerts `[ZIP:ST_HOLB_LOHBV2STUDY.ts]`.
- `blank_CustomColumnStudy`: `plot c = close;` — placeholder for pasting the watchlist-column code `[ZIP:blank_CustomColumnStudy.ts; LINKS]`.

## 3. Entry rules

1. **Require the squeeze stack.** Stock in a squeeze with sector ETF and index (and ideally top holdings) also red on the Triple Squeeze rows on the same timeframe `[JCW p.4, p.6–9]`. Plan rule 1: "There has to be a Squeeze. A monthly or weekly Squeeze is a bonus" `[PLAN p.2]`.
2. **Trend filter**: daily 8 EMA > 21 EMA for longs `[JCW p.27–28]`; price above the 34-period MA, stacked daily MAs, within 10% of highs preferred `[PLAN p.2]`.
3. **Buy support, not breakouts**: "Accumulate at the 5 EMA daily, ideally with a squeeze, triple squeeze" `[JCW p.20]`; "I'm looking for triple + squeezes ideally against the 5 EMA Daily (blue dotted line from Keltner) and/or 34 bar price channel, 3D and/or 8D price channel, even better when they converge for a layup" `[JCW p.31]`. SMCI: "drifted back to the trailing 3 day lows on low volume. Buy signals remind us not to panic and to buy, with a target at that projected red line, 1.5 ATR of the daily 5 EMA" `[JCW p.33]`.
4. **Gaps**: "Gaps into? Feed the ducks and wait for the next entry" `[JCW p.20]` — do not chase a gap into resistance; take profits and wait.
5. **Shorts** (downtrend chart): "Look for long squeezes into falling price channel resistance to fail and rollover" `[JCW p.30]`; short at the trailing 34-bar / 3-day / 8-day highs `[JCW p.25]`.
6. **Intraday index trades**: 30-min QQQ with SPY/XLK/XLC + Mag-7 rows; act when "they are all squeezing together" `[JCW p.9]`. NVDA 30-min: "Nice squeeze and GREAT backup action across SPY, QQQ, XLK, and SMH" `[JCW p.8]`.
7. **Timing** of the documented trades: NVDA 10-min squeeze building Wed Mar 6 2024 with QQQ, XLK and some Mag-7 also in 10-min squeezes → entered that day `[JCW p.36]`; overnight hold, sold next morning `[JCW p.39]`.

## 4. Exit rules

- **First target = the projected 1.5-ATR band above the daily 5 EMA** (upper HTF Keltner): SMCI target "at that projected red line, 1.5 ATR of the daily 5 EMA" `[JCW p.33]`; "Even SMCI doesn't go up forever. Running into the projected 1.5 ATR from the 5 EMA gives it pause" `[JCW p.34]`; SPX "makes new highs against the projected 1.5 ATR 5 EMA band. Sells off the next day and rides the 34 bar all the way into the trailing 3 day price channel, where it finds support" `[JCW p.35]`.
- **Feed the ducks at levels**: META at 520 — "the pull to the mean will always kick in… be mindful of feeding the ducks (taking profits) at these levels" `[JCW p.31]`.
- **Plan-level**: "For trade exits, I look at Fibonacci extensions to find resistance levels, and also watch for signs from my indicators that the move is weakening" `[PLAN p.2]`.
- **Stops**: "I generally place stops right outside the 2 ATR band on a daily chart" `[PLAN p.2]`. Futures/intraday mechanical exit: /NQ "rallies its average daily range (first red line) and 10M fast MACD starts to rollover and cross below zero. Trailing stop ATR goes from blue (bullish) to purple (bearish). Price falls to daily support (first green line). Can exit at line level or wait until ATR cross" `[JCW p.40]` (ATR stop 9 × 2.9 modified EMA; QuantPivots daily lines for ADR).
- **Butterfly management**: ASML 1000 fly — "Didn't panic since 1) butterflies are very forgiving and 2) everything pulls back to the mean in terms of the 5 daily EMA and rising 3 day price channel" `[JCW p.43]`; "If we can hang out around the 1000 level we will make money each day. I am targeting a range of $12 to $17 for an exit" on a $3.60 debit `[JCW p.44]`.
- **Overnight**: "I wanted to be flat overnight" on day-trade structures; hold only if the close is "solid" `[JCW p.39]`. Plan: "Don't lose your ass on a Friday"; "Lighten up on the weekends" `[PLAN p.1, p.3]`.

## 5. Position sizing & risk

- "My default risk for a trade is 5% of my account. I don't let the trade go to max loss, but 5% is what I would be willing to risk going into a trade. I will go bigger as well" `[PLAN p.2]`.
- Goals: "make 2.5% to 5% weekly, and wire out 2.5%" in the large account; "consistent growth" in the small `[PLAN p.1]`. Objectives: cut what isn't working; lighten up on weekends; "Don't make a decision that could lead to giving back all my gains" `[PLAN p.1]`.
- Sizes actually shown (Carter's account, not prescriptive): NVDA 100-lot verticals (P/L day $74,000; open $103,300) `[JCW p.37]`; ASML fly +10/−20/+10 = $3,600 risk `[JCW p.44]`; SPX 0DTE unbalanced fly, COIN call debit spread `[JCW p.39]`.
- Structural ratio: "3 ATM put credit spreads is about the same profit potential as 1 ATM call (assuming normal expected price ranges). But the PCS has a much higher probability of success" `[JCW p.38]`.
- Golden rules: "Don't be a dick for a tick"; "When you get the chance, feed the ducks"; "Don't lose your ass on a Friday" `[PLAN p.3]`.

## 6. Options structure preferences

- **Default combo on a triple squeeze**: "Sold an at the money put credit spread and bought a slightly out of the money call debit spread" `[JCW p.36]`. NVDA Mar 6 2024 (spot ≈ 887, target "test of and possible push through $900"): short 875 P / long 850 P (100×, Mar 8 weekly, 1 DTE at screenshot) + long 885 C / short 900 C (100×) `[JCW p.37]`. Next morning NVDA 904.98: PCS P/L day +$36,400 (open +$57,100), CDS +$37,600 (open +$47,100) `[JCW p.37]`.
- **Why both**: "The put credit spread is more forgiving, while the call debit spread has better risk to reward potential. There are times when I would have rather have just 'bought straight calls' along with a put credit spread in order to maximize upside" `[JCW p.37]`. "Because a put credit spread has a higher probability of success, I will often do large put credit spreads and then combine them with smaller call debit spreads or straight calls" `[JCW p.38]`.
- **Why debit spreads over calls on day trades**: flat-overnight preference; COIN Mar 15 225/260 call debit spread (8 DTE): "I LOST money on my long 225 call but the decay in the long [sic — short] 260 call turned the trade profitable" (225C −$9,773, 260C +$13,354, net +$3,581) `[JCW p.39]`. NVDA position closed +$73,964 on the day; SPX Mar 7 0DTE 5145/5160/5175 call unbalanced fly +$12,800 `[JCW p.39]`.
- **Butterflies at a level**: ASML daily squeeze near 950 → 15 Mar 24 970/1000/1030 call butterfly +10/−20/+10 at $3.60 debit ($3,600 risk; max $30.00 = $30,000 "if we 'pin' magically at 1000 on Friday… that is a lot to ask"); exit target $12–$17 `[JCW p.43–44]`. Position screenshot: 970C 16.71, 1000C 8.87, 1030C 4.63; theta +432.69; P/L open +$3,500 `[JCW p.44]`.
- Expiry choice in evidence: 1–8 DTE weeklies for the squeeze trades; 0DTE SPX flies for the index day trade `[JCW p.37, p.39]`. No DTE or delta rule is stated in words.

## 7. Scans / watchlists / checklists

- **ST Scanner "Daily Triple Squeeze Pro"** `[JCW p.11–12]`: "this scan looks for stocks which are consolidating in a Squeeze on the daily chart and where the ETF for its [sector is also in a squ]eeze. The impact of these squeezes releasing can feed off each other to propel the stock. So can an overall market squeeze, if it exists, and an additional column indicates if the [SPY is in a squ]eeze… daily consolidation of a stock, its sector, and potentially the S&P 500" (bracketed text occluded by the menu overlay in the screenshot). Result columns: Vol (avg), Has Weekly? (✓✓✓ / ✗✗✗), Option OI, Short %, Compression (0-None / 1-Low / 2-Mid / 3-High), Sector, Sector Compression, SPY Compression. Sample XLV rows (3/9/2024): CVS 75.07 / 1-Low; ISRG 391.85, vol 1,485,520, weekly ✓✓✓, OI 59,966, short 0.93%, 1-Low, XLV 1-Low, SPY 0-None; JNJ 159.52 1-Low; LLY 761.98 2-Mid; MDT 85.13 2-Mid `[JCW p.12]`.
- Other daily scans listed in the same menu: Bullish/Bearish Nested Squeeze, Bullish/Bearish Continuation Pro, 3 ATR Down/Up, Voodoo, Pop Candidate, Pop Squeeze Candidate Pro, Internals, RAF Sell/Buy, RAF Pro Thrust Sell/Buy, RAF Mid-Range Sell `[JCW p.11]`.
- **TOS watchlist column, unified (Eric Purdy 08/14/19)** `[WLCOL p.1]`: three squeeze tiers by Keltner factor — `TTM_Squeeze(nk=2.0)` = Low, default (1.5) = Mid, `nk=1.0` = High; per tier counts bars in squeeze (`…C`) and bars since fire up to 10 (`…F`); label `L:n[S|F]|M:n[S|F]|H:n[S|F]`; background lime if any tier fired (≤10 bars ago), else orange = High squeeze, red = Mid, pink = Low, light gray = none.
- **Single column (2020)** `[WLCOL p.2]`: `factor = 2.0` (edit to 1.5 Mid / 1.0 High); shows `Squeeze:N` (red) while in squeeze; for 5 bars after firing shows `Fired:N Long|Short` (green if long, orange if short) with direction = histogram rising on the fire bar.
- **Chart links** `[LINKS; LT-LINKS]`: Triple Squeeze Pro http://tos.mx/!GdZt2UQ1 (Live-Trading sheet prints a malformed `!dZt2UQ1GdZt2UQ1`); HTF Keltner http://tos.mx/!dzA28a9l; ATR Trailing Stop "Henry Style" https://tos.mx/!g4bfDdHy; Layup Indicators http://tos.mx/!7vzaCvx9; Blank custom column http://tos.mx/!jnXt0zMA; full JC chart layout http://tos.mx/nFYXRNd.
- **Chart layout in evidence** (10-min "triple squeeze pro 30M" grid): price + `ST_LayupChannels(8,3,34)` + `ST_HTF_KeltnerChannels(5,1.5,DAY)` + `ST_10x(14,20,20,50,no,no)` labels; `ST_SqueezePRO`; `ST_TripleSqueezePro(10 symbols)`; `VolumeAvg(50)` or `ST_IntradayVolAvg(930,100)` with "Intraday Vol%" label `[JCW p.20, p.33, p.36, p.41–42]`. Three-grid D / 30m / 10m of the same symbol `[JCW p.17, p.43]`.
- **Journal**: daily notes on mistakes, oversizing, trading outside the rules `[PLAN p.3]`.

## 8. Numbers & statistics quoted

| Claim | Source | Note |
|---|---|---|
| META = 29.5% of XLC; GOOGL 21.6%; AMZN 26% / TSLA 13.6% of XLY; BRK.b 13.6% / JPM 9.6% / V 8.1% of XLF; LLY 11.2% / UNH 9% / JNJ 7% of XLV; GE, CAT, UBER, UNP ≈ 4% each of XLI; MSFT 23% / AAPL 19.5% / NVDA 7% of XLK | `[JCW p.2]` | Sector Tracker screenshot, ~Feb 2024 |
| 1-yr sector returns: S&P +26.83%, XLC +47.66%, XLK +48.16%, XLY +24.04%, XLI +19.16%, XLV +13.57%, XLF +13.11%, XLB +7.66%, XLP +2.16%, XLE +1.40%, XLRE −0.33%, XLU −6.95% | `[JCW p.2]` | same screenshot |
| Funds "too big to own more than 1% of an individual stock" | `[JCW p.2]` | unverified generalisation |
| SPY daily ATR 4.75; 1.5× = 7.12; EMA-smoothed bands 8.82 | `[JCW p.18]` | 3/8/2024 |
| Layup periods 8 / 3 / 34; HTF Keltner 5 EMA × 1.5 ATR; ATR stop 9 × 2.9 | `[JCW p.22, p.29; ZIP]` | settings |
| Watchlist tiers nk 2.0 / 1.5 / 1.0; fired window 10 bars (unified) / 5 bars (single) | `[WLCOL p.1–2]` | code |
| 3 ATM PCS ≈ 1 ATM call in profit potential | `[JCW p.38]` | heuristic, unverified |
| ASML fly: $3.60 debit, max $30.00, target $12–17 | `[JCW p.44]` | dated trade |
| NVDA P/L +$74,000 day / +$103,300 open; COIN +$3,581; SPX +$12,800 | `[JCW p.37, p.39]` | account screenshots, not audited |
| Goals 2.5–5%/week, wire 2.5%; default risk 5%; stops outside 2 ATR daily; within 10% of highs | `[PLAN p.1–2]` | plan text |
| No win rates, expectancy, or backtests are given anywhere. | — | — |

## 9. Worked examples

- **QQQ / XLK / MSFT weekly (through 2/26/24)**: all three in weekly squeezes at the Oct-2023 low and again at the Oct-2023/Jan-2024 base; all broke to new highs (QQQ Hi 440.59, XLK 208.47, MSFT 420.82) `[JCW p.3–4]`.
- **MSFT daily Sep–Oct 2023 (failure case)**: MSFT squeezed while QQQ and XLK showed "No Squeeze"; MSFT's squeeze "fail[ed] so quickly" `[JCW p.5]`. Same MSFT daily with the Triple Squeeze rows: clusters of red across SPY/QQQ/IWM/$DJI/XLF/XLK/MAGS/XLC/XLV/SMH in late Oct, mid Jan and mid Feb marked as the good ones `[JCW p.6]`.
- **META 30-min 2/28/24**: META squeeze with SPY, QQQ, XLK, MAGS, XLC also forming squeezes `[JCW p.7]`. **NVDA 30-min**: room trade, "GREAT backup action across SPY, QQQ, XLK, and SMH" `[JCW p.8]`.
- **ISRG daily (3/8/24, 391.85)**: scan hit; ISRG, XLV and several top XLV components squeezing; 8-period daily channel 46%, 3-period 39% `[JCW p.12, p.15–17]`.
- **NVDA 10-min Mar 6–7 2024**: 10-min squeeze with QQQ/XLK/Mag-7 rows red; ATM PCS 875/850 + OTM CDS 885/900, 100 lots each; NVDA 904.98 next morning; closed +$73,964 `[JCW p.36–39]`.
- **SMCI 10-min (3/6–3/7/24)**: pullback to trailing 3-day lows on low volume → buy, target the upper 1.5-ATR daily band ≈ 1169.5 hit next day; 8-day channel label 91% → 89% `[JCW p.33–34, p.41]`.
- **SPX 10-min (3/6/24)**: new high 5149.67 at the 1.5-ATR band, next-day sell-off down the 34-bar channel to the 3-day channel ≈ 5056.82 `[JCW p.35]`.
- **META 10-min (3/8/24, 505.95)**: 8-day 65% / 3-day 57% / 34-bar 27%; profit-taking at 520 `[JCW p.31–32]`.
- **TSLA daily/10-min (3/8/24, 175.34)**: 8 EMA crossed below 21 EMA after the ~$300 top → downtrend template, short the trailing highs; Hi 205.6 / Lo 173.7 channel markers `[JCW p.25, p.28, p.30]`.
- **ASML (3/8/24, 994.33)**: daily squeeze near 950, 970/1000/1030 15-Mar fly at $3.60; "exploded through" 1000 `[JCW p.43–44]`.
- **/NQ 2-min 3/8/24**: ADR target line hit at 18,436.5, MACD roll, ATR stop flip blue→purple, fall to daily support 18,154 `[JCW p.40]`.
- **COIN 10-min (3/7/24, 238.55)**: 8-day 98% / 3-day 97% / 34-bar 93% — extended, no entry called `[JCW p.42]`.

## 10. Where SpotGamma / ORATS / TrendSpider plug in (notes-writer's mapping)

- **SpotGamma → the "institutional support" test and the target band.** Carter's sector-flow thesis `[JCW p.2]` is a positioning argument; SpotGamma's Call Wall / Put Wall / Hedge Wall on the stock, sector ETF and SPY are the direct observable. Mapping: a triple squeeze whose stock, sector ETF and SPY all sit between their Put Wall and Volatility Trigger is the "squeeze with support" case; a stock squeeze with SPY below its Volatility Trigger is the `[JCW p.5]` failure case. Use the Call Wall as the alternative to the 5 EMA + 1.5 ATR first target and as the butterfly centre strike (ASML 1000 `[JCW p.44]`). HIRO on the sector ETF answers "is institutional money coming in fast" `[JCW p.4]` intraday.
- **ORATS → structure selection and the PCS:CDS ratio.** The "3 ATM PCS ≈ 1 ATM call" heuristic `[JCW p.38]` can be priced exactly per name with ORATS strikes (delta, theo value) at the chosen DTE; use `ivPct1y`/`ivRank1y` to decide whether the PCS (credit) or the CDS/straight calls (debit) should carry the size, and the ORATS expected-move fields to check whether the 1.5-ATR daily band lies inside the 1-DTE implied move before selling the ATM put spread.
- **TrendSpider → automating the Triple Squeeze Pro rows and the scan.** The row study is a multi-symbol squeeze check: for each symbol `request.history(ticker, resolution)` landed on the chart series, compute `BB_upper − KC_upper ≤ 0` at the 1.0 / 1.5 / 2.0 Keltner tiers (see `simpler-spotgamma-course-notes.md §A` for the Ultra formula) and stack the booleans. The ST Scanner's "Daily Triple Squeeze Pro" `[JCW p.11]` becomes a TrendSpider scan with a sector-ETF lookup table (XLV → LLY, UNH, …) plus a SPY squeeze column; Layup Channels are `highest(high, n)` / `lowest(low, n)` on 8-week, 3-day and 34-bar windows, and HTF Keltner is EMA(5, D) ± 1.5 × ATR(5, D) landed onto the intraday series.

## 11. Testable hypotheses

1. **Support-conditioned squeeze fires.** Daily squeeze fires (first bar out of squeeze, histogram > 0) on stocks whose sector ETF and SPY were also in a daily squeeze during the prior 5 bars produce a larger 10-bar forward return than fires with neither aligned `[JCW p.4–5]`. Metric: mean/median 10-bar return and hit rate, S&P 500 constituents 2019–2025, ≥ 500 events per group. Falsified if the aligned group is not better at p < 0.05.
2. **Order of magnitude by alignment count.** Forward return scales monotonically with the number of aligned squeezes (stock only < +sector < +index < +top-3 holdings) — the "triple +" claim `[JCW p.31, p.33]`.
3. **5 EMA vs 21 EMA touch frequency.** In stocks with 8 EMA > 21 EMA and price within 10% of 52-week highs, the daily 5 EMA is touched on > 60% of days while the 21 EMA is touched on < 20% `[JCW p.19]`.
4. **1.5-ATR band as first target.** After a long entry at the daily 5 EMA with a triple squeeze on, price reaches 5 EMA + 1.5 × ATR(5, EMA) within 5 bars more than 50% of the time, and the first touch is followed by a pullback of ≥ 0.5 ATR within 3 bars in the majority of cases ("gives it pause" `[JCW p.34]`).
5. **Layup convergence.** Bars where the 34-bar, 3-day and 8-day channel lows are within 0.25 ATR of each other ("layup" `[JCW p.21]`) precede a positive 10-bar return more often than random bars at the same channel-percent label.
6. **Failure-case diagnostic.** Daily stock squeezes with sector ETF and SPY compression = 0-None `[JCW p.11–12]` have a below-median post-fire run length (bars to first histogram inflection) versus those with sector compression ≥ 1-Low.
7. **PCS + CDS combo vs straight calls.** On triple-squeeze entries, the combined ATM-PCS + OTM-CDS structure (sized 3:1 by spread count `[JCW p.38]`) has a higher Sharpe over 1–3 DTE holds than delta-70 long calls of equal notional risk, at the cost of lower average payoff on the top-decile moves.

## 12. Contradictions with other Simpler material or textbooks

- **Timeframe of the "195-minute" chart**: named as a favourite `[PLAN p.1]` but never appears in the workshop; Carter works on W/D/30m/10m/2m here (same absence noted in the Squeeze Ultra notes).
- **Entry location**: this workshop says buy the **5 EMA** (21 EMA rarely reached) `[JCW p.19–20]`; Squeeze Ultra (2026) buys the 8/13/21 EMA "green zone" with GTC ladders and says the best candidates never reach the 21 either (see `simpler-spotgamma-course-notes.md §A`). Same spirit, different anchor MA.
- **Stops**: plan says "right outside the 2 ATR band on a daily chart" `[PLAN p.2]`; the workshop's intraday exit is the 9 × 2.9 modified-EMA ATR trailing stop flip `[JCW p.40; ZIP]`, and Sam Shames' system uses 10 × 3.1 (see `true-momentum-pro.md §2f`).
- **Risk per trade**: Carter default 5% "and bigger" `[PLAN p.2]` vs MTTU "Don't risk more than 2%" and Shames' 2–5% of NLV.
- **Keltner smoothing**: Carter prefers EXPONENTIAL ATR smoothing for the 1.5-ATR band `[JCW p.18]`; the bonus HTF Keltner file uses a simple `Average(TrueRange)` `[ZIP:ST_HTF_KeltnerChannelsSTUDY.ts]`; TTM/Squeeze Pro default Keltner is SMA midline + EMA(TR) (per the Ultra companion code). Bands therefore differ by ~1–2 ATR-tenths across the three.
- **COIN callout** says "the decay in the long 260 call" `[JCW p.39]` — the 260 leg is the short leg of a 225/260 call debit spread (P/L +$13,354 on that leg), so "long" is a slip.
- **Chart-link typo**: Live-Trading sheet's Triple Squeeze link `!dZt2UQ1GdZt2UQ1` vs workshop `!GdZt2UQ1` `[LINKS; LT-LINKS]`.
- **Textbook**: Carter's "algos work with actual price movement… no nuances" `[JCW p.10]` is an assertion about market microstructure with no evidence offered; Donchian-style channels (the Layup Channels are 8-week / 3-day / 34-bar high-low channels) are a 1960s trend-following construct, not proprietary.

## 13. Undisclosed / open questions

- Source code for `ST_TripleSqueezePro` and `ST_LayupChannels` is not in the archive (share links only) — exact squeeze definition per row (which Keltner tier, BB/KC lengths) and whether dot colours encode compression level or only on/off are inferred from screenshots.
- The ST Scanner's "Daily Triple Squeeze Pro" universe, minimum volume/OI filters, and how "Sector" is assigned are not disclosed; only column names and one XLV result page are visible `[JCW p.11–12]`.
- How many of the 10 rows must be red to qualify ("triple" = 3, "triple +" undefined) `[JCW p.31, p.33]`.
- Options rules in words: no stated DTE, delta, or width for the PCS/CDS combo; the 3:1 PCS-to-call ratio is a rough equivalence, not a sizing rule `[JCW p.38]`.
- "Full chart layout from JC" and the Layup class itself (Elite upgrade, $300, "Pre-recorded Layup Class", 2 live days) are outside the archive `[JCW p.45; INFO p.1]`. The two Elite live-trading sessions (Mar 26–27 2024) are not included.
- Whether the 8-period "yearly" channel means 8 weeks/months/bars of a yearly aggregation is not stated; on the 10-min charts it is labelled "8 period daily channel" and described as "8 day trailing price channel" `[JCW p.21–22, p.32]`.
- The "Quick Hits and Sand Box vs. triple squeeze and layup?" slide `[JCW p.40]` poses the comparison but gives no answer.
