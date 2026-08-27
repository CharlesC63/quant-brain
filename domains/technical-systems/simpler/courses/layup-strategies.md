# Layups (& Slam Dunks) — John Carter, 2015-08-15 — distilled notes

Sources (archive `/tmp/sx/courses/Layup Strategies/`):
- `[LAY pN]` = "Slides/layupSAT.pdf", 112 pp (SimplerOptions.com era, dated Saturday August 15, 2015). "layupSAT(Black and White).pdf" is the same 112-page deck in B&W; "layupSAT.pptx" is the source deck (same slides; its two notes pages are empty). ≈45 chart pages were OCR'd; cites are PDF page numbers.
- `[TSW]` = "TS Workspace/PriceChannel.tsw" — TradeStation 9.1 workspace (OLE compound file) containing two AZO charts: "AZO 78 min [NYSE]" and "AZO Daily [NYSE]", each with Volume Avg and two Price Channel studies (inputs recovered from the embedded streams, see §2).
- Instructor: John F. Carter. No chat log, no companion indicator code in this archive.
- Cross-check note: the task asked to reconcile the "Layup Channels" definition against `../indicators/htf-helpers-layup.md`; that spec file does not exist in the knowledge base at the time of writing (indicators/ is empty), so §2 records the definition as taught plus the `.tsw` settings, and §13 lists what a spec would need to pin down.

## 1. Thesis
- Vocabulary: "Layup = a quick, 'easy' move to the upside. Slam Dunk = a quick, 'easy' move to the downside." Not scalping: "A typical trade lasts 1 to 3 days, typically taking initial profits in 3 to 6 trading hours" — initiated at the open → partial profits that afternoon; initiated at the close → hold overnight, take some off next day; "no need to stare at the charts" `[LAY p2]`.
- Market context (2015): more "out of the blue" non-squeeze moves and whipsaw inside squeezes; weekly squeezes "volatile and sloppy" so early entries die and late entries miss `[p18–28]`. Response: "Get out on the EBB, not the FLOW!" — catch the initial thrust, exit before the reversal `[p33, p35]`.
- Edge claim: "stocks will generally blow through their expected move, but make their way back to their expected move in time for expiration. Ebb and flow! This is why we get out on the ebb!" `[p48]`.
- Positioning vs premium selling: selling spreads outside the expected move is "mathematically safe" but "limited to 20%, or so, per year" `[p44–45]`; layups use directional long options with decay made a non-issue by buying 20–40 DTE `[p46–47]`.
- Filter logic: Channel % "immediately eliminating the mediocre trade off your plate"; squeezes at channel extremes "AUTOMATICALLY LINE UP with many powerful patterns" (flags, Elliott 5th waves, .786 retracement) `[p71–76]`.

## 2. Setup definition
**Channel %** `[LAY p49–57]`: "where price action currently is trading in relation to the highs and lows of a specific time based channel." Two daily channels: 21-day ("a new high that is higher than the last 20 days" → 21 used deliberately) and 252-day (52-week) `[p57, p66]`. Add a "price channel" on the daily set to 252 days `[p53]`. Readings: middle = "directionless … STAY AWAY FROM THE MIDDLE" `[p54]`; >80% = above the .786 retracement, "cleared the final hurdle to test prior highs" `[p75]`; >100% = "new highs being made right now" `[p79]`; 95% of both the 21-day and 52-week channels "is a powerful signal" `[p61]`; squeeze at ~70% fizzled after 4 bars, at 50% "even more wishy washy" `[p69–70]`.
- Intraday: 78-minute chart because 390 min / 78 = 5 equal bars per RTH day `[p64–65]`; on it use a 105-bar channel (= 21 days × 5) and a 21-bar channel ("intraday pops") `[p66–67, p80]`.
- `[TSW]` settings, AZO 78-min chart: Price Channel Length 21, Displace 0, ColorPercentP true; Price Channel Length 105, Displace 0, ColorPercentP true; Volume Avg AvgLength 50, AlertPct 50 (UpColor Cyan, DownColor Red). AZO Daily chart: Price Channel 21 and 252 (same colour settings); Volume Avg 50/50. Colour bands: PercentPVeryHigh Yellow, High Red, Low Magenta, VeryLow Cyan, alert-cell background DarkGray. (TradeStation's Price Channel study exposes a "PercentP" plot = position of close inside the channel; the deck never prints the formula — see §13.)
- RadarScreen columns "Channel Pct:1" (252-day) and "Channel Pct:2" (21-day) on daily; on the 78-min list "Channel Pct:1" = 105 bars, "Pct:2" = 21 bars; sortable; readings shown up to 104.92% `[p78–80]`.
**Intraday Volume %** `[p82–91]`: average volume *by time of day* over the last 15 days vs today's cumulative volume at the same time; e.g. normally 200,000 shares by 10:30 ET, today 400,000 = "something big" `[p84–85]`. TradeStation study `$IntradayVolAvg(15, 100)`: white bars = average volume by time, dots = actual (purple below, blue above, yellow = >100% of average) `[p89]`; RadarScreen column "Intraday VolAvgPct / Vol%" `[p91]`. AZO Aug 10–14 2015: average → higher → double → higher → average `[p89]`.
**Squeeze** (TTM_Squeeze, inputs `(Close, 1, "Futures=1 Stocks=2 FX=3", 20, 1.5, 2, …)` = 20-period, Keltner 1.5, Bollinger 2.0; Momentum(12,14)) — "Bollinger Bands (red) are trading inside of the Keltner Channels (blue)" `[p16–17]`; "nice to have but it is ok if they aren't there" `[p93]`; a 512-tick GOOGL squeeze is "enough of a signal" for the easy retest trade `[p99]`.
**Ideal long layup** `[p93]`: high Channel % (near/at 21-day and 52-week highs), intraday volume % over 100 (AZO: "115% higher than normal"), squeezes on daily/weekly a bonus; "the stock is the car; volume is the gas."
**Markets**: single stocks (AZO, TSLA, FB, CMG, CSTR, GOOGL, NFLX examples), indexes; platform TradeStation/ThinkorSwim radar `[p77]`.

## 3. Entry rules
- Universe filter: squeezes on daily or 78-min charts trading in the 90th percentile of their channel = best longs; 10th percentile = shorts; "These days I'm avoiding most others" `[LAY p81]`. 95% of both 21d and 52w channels = strongest `[p61]`.
- Trigger: the volume surge — "it is a MOOT POINT unless there is an early surge in intraday volume" `[p62]`; "Just looking for stocks trading in the upper or lower extremes of their channel, on higher than normal volume. And if there is a squeeze it is a bonus." `[p91]`; low-volume channel breaks are "worthless" `[p73]`.
- Timing: AZO's daily squeeze broke a 21-day high on low volume; "9 bars into the squeeze, just when most squeezes are 'done' and it looks like chasing – intraday volume exploded" — that was the entry `[p63]`. Weekly-squeeze timing problem (point 1 too early, point 2 too late) is solved by waiting for the intraday volume/channel alert `[p22, p28, p93]`.
- Instrument: buy options 20–40 DTE ("It's like we are truly 'just buying stock at a cheaper price'") `[p47]`; AZO: SEP calls 37 DTE, delta 77, "deeper in the money … so that my premium decay is minimal" `[p96]`.
- Size at entry: "start off with larger than normal size" (normally 5 → maybe 10) `[p94]`; the aggressive plan puts $20K of a $100K account in a morning layup `[p110]`.
- Order placement: AZO layup orders 2015-08-12 12:18–12:22 CT, SEP 15 680 calls bought 40.00–42.00 LMT in clips of 8/1/2/4/1/3/12; earlier at 9:26 a 10-lot AUG 690/680 put credit spread sold 2.60/1.45 (1.15 credit) as the "normal" theta-positive position `[p98, p96]`. "I 'should have' bought these during the morning session" `[p98]`.
- Easy target first: "The easy trade isn't a move to and through those highs. The easy trade is a move back to prior resistance" `[p99]`.

## 4. Exit rules
- Place GTC "LHF (low hanging fruit)" sell orders immediately after entry — "protecting yourself from yourself" `[LAY p95, p97]` (AZO: SELL SEP 680 CALL 45.00 LMT against a ~41 cost `[p97]`; target price 722 for the layup leg, weekly-chart target 755 `[p92]`).
- Scale-out schedule (aggressive $100K plan): sell at least half the same day to eliminate overnight risk; sell a quarter the next day; leave the last quarter to run and manage "normally" — $10 option × 20 contracts: sell 10 at $13, next day 5 at $15, hold 5 `[p110]`.
- Volume stop: "Stay in some of the trade as long as intraday volume is staying above average. Once it goes back to average – get out!" `[p112]`.
- Time limit is part of the definition: "a clear entry trigger and exit targets, and, most importantly, a time limit. Get in, get your cash, and get out of there." `[p34]`; 1–3 days, first profits in 3–6 hours `[p2]`.
- Price stop: ~2% of equity on the "normal" plan ($10 option → out at $6) `[p109]`; layups use "larger size and tighter stops" because it's a start-of-momentum play with no overnight exposure on the full size `[p111]`; no explicit tick/ATR stop given.
- Don't hold big size overnight `[p112]`.

## 5. Position sizing & risk
- Framing: "How much can I make? How much am I willing to risk?" drive position size, risk per trade, trade type `[LAY p101]`. Aggressive goals → fewer positions, more risk each `[p104]`. 1%/trade is right for conservative accounts; 10–20 positions at 1% each = distraction, better as spreads yielding 2–5%/month (24–60%/yr) `[p104–105]`.
- Normal directional plan, $100K: buy $5,000 of options (max disaster 5%), stop ≈2% of equity — $10 option × 5 contracts, out at $6 `[p109]`.
- Layup plan, $100K: $20K in the morning trade (20 contracts of a $10 option), half off intraday, quarter next day, quarter runner `[p110]`; account should be "90% cash half the time" `[p108]`; one good trade a week is fine `[p108]`.
- AZO position snapshot `[p34]`: 100 shares (721.17), diagonal (+SEP 690 C / −AUG 710 C), 10-lot AUG 690/680 put vertical, and SEP 680 calls in lots of 20/2/4/16 at 41.00–42.00, marked 64.85 (open P/L on the singles ≈ $30,357 / $5,081 / $7,605 / $27,865 shown).

## 6. Options structure preferences
- Long calls/puts 20–40 DTE, ITM (delta ~0.77 in the example) so "premium decay will be a non issue" `[LAY p47, p96]`; avoid options expiring in 1–3 days even though the trade lasts 1–3 days `[p47]`.
- Selling "to finance one you bought" is fine; the normal (non-layup) structure is a vertical/diagonal plus a put credit spread to be theta-positive and hold through ebbs and flows `[p46, p96]`; buy calls vs sell puts contrast (CMG: stock + long call + short put; CSTR: bought $55 calls then sold $55 puts) `[p41–42]`.
- Premium decay curve reminder: decay is slowest 120→90 days, most rapid under 30 days `[p43]`; OTM options are 100% premium `[p40]`.
- No IV condition stated (see §13).

## 7. Scans / watchlists / checklists (verbatim where given)
- "Any markets that are in squeezes on daily or 78 minute charts and are trading in the 90th percentile of their channel, make the best long candidates … And vice versa – 10th percentile – for down candidates." `[LAY p81]`
- RadarScreen layout: Symbol, Interval, Last, Net Chg, Net %Chg, Volume Today, "52 Wk High", "TTM Channel Pct:1" (252d), "TTM Channel Pct:2" (21d), "TTM Squeeze Status"; sort by Channel % `[p78–79]`. Intraday list: 78-min interval, Channel Pct:1 (105 bars), Pct:2 (21 bars), "$Intraday VolAvgPct / Vol%", Status `[p80, p91]`.
- Ideal-setup checklist `[p93]`: channel % near the top (both 21d and 52w), intraday volume % > 100, squeeze(s) optional.
- Scanner availability (2015): TradeStation and ThinkorSwim; web scanner "looking at adding" `[p77]`.

## 8. Numbers & statistics quoted
- Trade duration 1–3 days; initial profits in 3–6 trading hours `[LAY p2]`.
- 390 RTH minutes / 78 = 5 bars; 21 days × 5 = 105 bars `[p65–66]`.
- Channel thresholds: 90th/10th percentile `[p81]`; 95% both channels `[p61]`; >80% = above .786 retracement `[p75]`; 70% squeeze fizzled after 4 bars `[p69]`; >100% = new highs now `[p79]`.
- Intraday volume: 15-day average by time; alert at 100% (`$IntradayVolAvg(15,100)`) `[p89]`; AZO 115% above normal `[p93]`; Volume Avg (50, 50) `[TSW; p58–63]`.
- DTE: 20–40 `[p47]`; AZO 37 DTE, delta 77 `[p96]`.
- Money management: 1%/trade conservative; 2–5%/month = 24–60%/yr for spread income `[p104–105]`; $5K options / 2% stop / 5 contracts of a $10 option `[p109]`; $20K layup / 20 contracts / sell 10 @13, 5 @15 next day, hold 5 `[p110]`; 90% cash half the time `[p108]`.
- AZO fills: 680 calls 40.00–42.00 on 2015-08-12 12:18–12:22 CT; AUG 690/680 put spread 2.60/1.45 at 9:26; LHF order 45.00; targets 722 (layup) and 755 (weekly) `[p92, p97–98]`; marked 64.85 by 8/14 `[p34]`.
- GOOGL 512-tick squeeze, retest target 703.73 `[p99]`; TSLA "205 to 227" no-squeeze move `[p56]`.
- Premium-selling ceiling "20%, or so, per year" `[p45]`; "Most of the time, stocks stay within their mathematically calculated expected move" `[p48]` (no percentage given).

## 9. Worked examples
- **AZO, Aug 2015** `[LAY p34, p52, p62–63, p89, p92–93, p96–98]`: July daily squeeze near the top of the 52-week channel; broke the 21-day high on low volume; 9 bars into the squeeze intraday volume ran 115% above normal (Aug 11–13: above / double / above average); weekly and daily squeezes on; entry SEP 680 calls (delta 77, 37 DTE) 40–42 on Aug 12 midday plus the pre-existing AUG 690/680 put spread; LHF sell at 45; targets 722 then 755; calls marked 64.85 two days later with the stock at 741. "AZO hit all the criteria of a layup trade. A quick trade, without an intraday squeeze to set us up, with a clear entry trigger and exit targets, and, most importantly, a time limit."
- **FB 78-min** `[p69–70]`: squeeze at 70% of channel fizzled after 4 bars; squeezes in the 95% zone of the 21-bar or 21-day channel "did much better, and lasted longer."
- **TSLA** `[p56–59]`: 205 → 227 with no squeeze and low prior volume, near the upper 21-day channel; only intraday volume % + channel % would have caught it as it happened.
- **GOOGL 512-tick** `[p99]`: squeeze → "easy" retest of 703.73 prior resistance as the layup; hold a "normal position" for more only afterwards.
- **CMG / CSTR** `[p41–42]`: buy-calls-vs-sell-puts illustrations (CSTR flat for a week: long $55 calls lost, short $55 puts gained).

## 10. Where SpotGamma / ORATS / TrendSpider plug in (notes-writer's mapping)
- **TrendSpider**: Channel % = Donchian-channel position ((close − lowest low)/(highest high − lowest low)) over 21 and 252 daily bars, and over 21 and 105 bars on a 78-minute chart (TrendSpider supports 78-min via custom intervals); relative volume by time-of-day ("intraday volume %") is available as RVOL-by-time; squeeze (Bollinger inside Keltner) is native. A scan = [ChannelPct252 ≥ 90 AND ChannelPct21 ≥ 90 AND RVOL_time ≥ 100% (AND squeeze on)] with the mirror for shorts; the backtester can test the half-off-same-day schedule.
- **ORATS**: expected-move and delta data to pick the 20–40 DTE, delta ~0.75 contract JC uses `[p47, p96]`; IV percentile as the missing filter (buying long premium into a high-IV breakout is the risk this class ignores); earnings calendar to avoid event-driven "volume surges".
- **SpotGamma**: for index/mega-cap layups, Call Wall / Put Wall as the "prior resistance" easy targets `[p99]` and as a reason a channel break may stall; positive-gamma regimes dampen the momentum thrust the strategy needs, negative-gamma regimes amplify it — a regime flag for whether to size up.

## 11. Testable hypotheses
1. Squeeze fires (first non-squeeze bar) on daily/78-min charts where Channel%(252) ≥ 90 produce larger and longer post-fire runs than fires with Channel% between 30 and 70 `[LAY p68–70, p81]`.
2. Breakouts of a 21-day high accompanied by time-of-day relative volume ≥ 200% (double) close the day higher than the breakout price more often than breakouts on ≤ 100% relative volume `[p73, p85, p89]`.
3. Momentum decays fast: for such breakouts the median maximum favourable excursion occurs within 3–6 RTH hours and gives back ≥ 38% within 1–3 days ("get out on the ebb") `[p2, p29, p33]`.
4. Stocks that blow through the option-implied expected move on the layup day revert to within the expected move by expiration more than half the time `[p48]`.
5. The 78-minute 105-bar channel position agrees with the daily 21-day channel position within ±5 points on ≥ 90% of bars (i.e., the intraday proxy is faithful) `[p66–67]`.
6. Requiring both Channel%(21) and Channel%(252) ≥ 95 shrinks the candidate set but raises the next-3-day win rate vs either alone `[p61]`.
7. Exiting the runner when intraday volume % falls back to ≤ 100% avoids more drawdown than a fixed 2-day hold `[p112]`.

## 12. Contradictions with other Simpler material or textbooks
- Direction at extremes: this class buys momentum at channel highs; the 2023 Sandbox class sells call credit spreads at Quant-Pivot H2 ("Friends Don't Let Friends Buy Calls At H2") and the Quick Hits class fades 0.75–1% extensions from key EMAs — JC reversed the stance (sandbox-strategy.md §12).
- Squeeze location: "squeezes in the middle of a channel … much higher probability of fizzling" `[LAY p68]` vs Sandbox: "Squeezes are good in between H1 and L1" (different channel definitions, opposite advice).
- Sizing: "larger than normal size and tighter stops" `[p111]` conflicts with JC's later "1 contract per $10K, scale in thirds" and with the General Trading Plan's 5% default risk and daily 2-ATR stops.
- Expected-move logic: here stocks "blow through their expected move" then return by expiration `[p48]`, used to justify long options; the 2022–23 classes use the same containment (70%) to justify *selling* premium at the expected move.
- Textbook: Channel % is a Donchian/"%R"-type position measure; readings >100% require the channel to lag the current bar (previous-bar channel), which the deck never states. Buying deep-ITM 20–40 DTE options "so decay is a non-issue" understates vega risk on a breakout where IV can drop; volume-by-time RVOL is standard, but the "over 100%" alert is a low bar (many stocks exceed their 15-day average intraday on any news).

## 13. Undisclosed / open questions
- Exact Channel % formula (close vs high; channel of prior N bars or including current; TradeStation's PercentP) — needed before any indicator spec can be called a faithful "Layup Channel"; the missing `htf-helpers-layup.md` should state it and the 21/105/252 lengths from `[TSW]`.
- Whether the 90th/10th percentile is applied to the 21-day, the 252-day, or both, for the scan; the deck shows both columns but the rule sentence names "their channel" `[p81]`.
- Intraday volume % definition details: cumulative-since-open vs per-bar; 15-day lookback fixed?; how "alert pct 100" behaves; ToS equivalent not given.
- No stop-loss rule in price/ATR terms for the layup leg, no IV filter, no earnings exclusion, no win-rate or sample beyond AZO/FB/TSLA anecdotes.
- Scale-out prices ($13/$15 on a $10 option) are illustrative, not derived; the AZO LHF at 45 vs cost 41 is ≈+10%.
- Indicator ownership: "we can do this right now with TradeStation and with ThinkorSwim" `[p77]` — the ToS versions (TTM Channel Pct, $IntradayVolAvg) are not in the archive; the TradeStation workspace uses the built-in Price Channel and Volume Avg studies rather than a custom "Layup" study.
- 2015 material; the 78-minute bar convention assumes 8:30–15:00 CT RTH and predates the SPX 0DTE regime JC later says changed intraday behaviour (quick-hits.md §1).
