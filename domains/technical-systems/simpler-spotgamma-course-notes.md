# Simpler Trading / SpotGamma course notes (Squeeze Ultra, SpotGamma Bootcamp, Squeeze Intel, MTTU risk)

Distilled 2026-08-25 from the trader's own course files. Tags: `[ULTRA pN]` = "Sat Feb 28 2026 Squeeze Ultra-2.pdf" page N; `[ULTRA-FAQ]` = "FAQ For JC SQ Ultra Q1 2026.pdf"; `[MSU.ts]` / `[STATS.ts]` = ST_MultiSqueezeUltraSTUDY(1).ts / ST_SqueezeStatsUltraSTUDY(1).ts (companion ThinkScript, source disclosed); `[SGB pN]` = "Spot Gamma - Bootcamp.pdf" (Henry Gambell, 2024-01-13); `[VGC]` = "Simpler Jan 13 Vanna Gamma & Charm.pdf" (SpotGamma deck, unpaginated, slide titles quoted); `[CS1..CS4 sN]` = the four Doug Pless case-study pptx files, slide N; `[SI-FAQ]` / `[SI-INFO]` = Squeeze Intel FAQ / Classroom Details sheet; `[RISK pN]` = "Risk Management - Mastering the Trade University.pdf"; `[MTTU-chat date]` = MTTU main-chat logs.

## A. Squeeze Ultra — rules as taught

**Indicator math (from disclosed companion code, not the deck).** Bollinger: EMA basis, `nBB = 2.0`; Keltner: SMA midline + `EMA(TrueRange, Length) × factor`; `Length = 13 if aggregation < DAY else 21` (Squeeze Pro/TTM use 20 — visible as `TTM_Squeeze(CLOSE, 20, 1.5, 2.0, 1.0)` on `[ULTRA p46]`). Three compression tiers by Keltner factor: High = 1.0 (orange), Mid = 1.5 (red), Low = 2.0 (gray/black). Squeeze on when `BB_upper − KC_upper ≤ 0` for that tier `[MSU.ts script MTFSqueeze; STATS.ts]`.

**The "three dynamic volatility filters."** Marketing text only: "three dynamic filters designed to adapt to changing market volatility" and "an automated parameter that adapts to market conditions" `[ULTRA-FAQ]`. The deck never enumerates them. What the code shows: (1) length auto-switch 13/21 by timeframe; (2) the three KC multipliers 1.0/1.5/2.0; (3) the "ideal" trend/compression gate below. Whether these are the marketed "three filters" is inference — see §F.

**"Ideal" = the only thing that matters** ("Ideal settings or not ideal settings – that is the ONLY QUESTION AND CONSIDERATION" `[ULTRA p47]`). Coded definition `[MSU.ts]`:
- Ideal bull: `EMA8 > EMA13 > EMA21` AND `EMA13 > EMA13[1]` AND `EMA21 > EMA21[1]` AND `BB_upper ≥ KC(1.0)_upper` AND `BB_upper ≤ KC(1.5)_upper` (i.e. mid-tier compression but *not* the tightest tier).
- Ideal bear: `EMA8 < EMA13 < EMA21` AND `close ≤ SMA50` AND EMA13, EMA21 both falling, same compression band.
- Deck wording: "Super Clean simply means that the ideal conditions for a SQUEEZE LONG TRADE are currently being met. This is a strict filter." `[ULTRA p49]`; arrows print under bars when ideal — "IF Squeeze Ultra Arrows, then ideal entries are in between the 8, 13, and 21 EMAs" `[ULTRA p51]`; "see the arrows? that says its an ideal squeeze setup. no arrow? no ideal squeeze" `[MTTU-chat 3/10/2026, Lorna]`.
- Rarity: TSLA daily — 1 ideal in 8 months `[ULTRA p47–48]`; MSFT daily — once in the past year `[ULTRA p50]`.

**Entry** `[ULTRA p52, p54–56, p79]`: (1) Is there a Squeeze Ultra (arrow)? (2) Buy pullbacks into the 8/13/21 EMA "green zone" (Bot_Sushi_Scalper_JC(8,13,21)). Don't wait for the 21 EMA — "the BEST CANDIDATES have a tendency to NOT MAKE IT THERE" `[p41–43]`. Pre-place GTC limit orders spread through the zone plus "low balls in case we get a one day flush"; scale in, accept partial fills. "If Ideal – I don't mind getting in with 1 arrow assuming we are in the buy zone. Scale in." `[p79]`. Worked example `[p56]`: stock $100, buy zone $96–$93, $95 delta-70 call 30 DTE at $9.00 → GTC entries 6.20 / 5.15 / 4.10, plus 3.00 for a flush through the 21 EMA.

**Instruments** `[ULTRA p52]`: stock; or ≥30-DTE slightly-ITM calls ("ok to go out to 60 days"); or OTM call debit spread 30 DTE, buy ~delta 40 / sell ~delta 20; or ATM put credit spread 30 DTE ("no need to go further"). No directional straight calls/puts without a squeeze `[p9]`.

**"Normal" range** `[ULTRA p29–30, p38–39]`: KeltnerChannels(1.5, 21, EMA) = normal 1.5-ATR envelope around 21 EMA. SPX 2/27/26: ATR(14, Wilders) = 80.20 → 1.5 ATR = 120 pts; "SPX spends nearly all its time in 21 EMA ± 120." Squeeze Ultras "often lead into gamma squeezes" that push through 1.5 to 2.5 ATR (80 × 2.5 = 200 pts) `[p32, p36, p38]`.

**Exits** `[ULTRA p57–67]`: Index checklist — exit 1/3 at 1.5 ATR; 1/3 at 2.5 ATR **or** 1.618 fib extension, whichever first; hold last third for Early In/Out momentum warning ("works better for stocks"); taking "the easy move" (21 EMA → 1.5 ATR ≈ 120 SPX pts) is fine `[p67]`. Track 127.2% and 161.8% fib extensions `[p58]`; 2.5-ATR purple bands = "stretch target" `[p59]`; indexes "pause at 1.5 ATR so it is a good place to start to scale out" `[p60]`. Early In & Out Pro (`ST_EarlyInNOutPRO(7, 9)`): bars recolor 1–3 bars before histogram momentum changes `[p60]`; final exit when histogram color has changed 2 bars in a row `[p65]`; green dot = black-dot squeeze about to fire, green bar = red/orange about to fire; firing order orange → red → black `[p61–62]`.

**Stops** `[ULTRA p51, p69–71]`: "Are the conditions that got me into this trade still true? If yes, I stay in. If no, I look to exit." Failed squeezes still thrust/retrace inside 1.5 ATR, so aim for scratch/small loss: entry at (1), next-day failure, optional add on the flush to −1.5 ATR at (2), exit on rebound into the zone at (3) `[p70]`. If price drops below the green box for "a day or two, it will often snap back" — hence long-dated options ("the gift of time") `[p71]`.

**Stats tool** `[STATS.ts; ULTRA p68]`: per timeframe/tier: squeeze count, fired long/short (fire = first bar out of squeeze; long if histogram > 0), avg squeeze length, avg rising/falling histogram cycle, avg/longest post-squeeze run (bars until first histogram inflection), avg/biggest post-squeeze % move (|close at inflection − close at fire|). SPX daily, 10-yr, MID tier, 2/27/26: count 37, fired long 27, short 10, avg squeeze length 5, current squeeze 20, avg rising hist 6, falling 6, avg post-squeeze run 7, longest 17, avg move 2.02% = $138.77, biggest 11.4% = $784.14. Older HD example: "average squeeze lasts 8 to 10 bars" vs option-implied 7-day $3.00 / 14-day $4.30 expected move `[p14, p17]`.

**Multi-Squeeze** `[MSU.ts; ULTRA p68]`: labels for up to six higher timeframes (defaults 15m, 1H, 4H, D, 2D, W); white label + 🔼/🔽 = ideal, orange/red/gray = compression tier; SPX 2/27/26 showed weekly ideal.

**Timeframes actually used**: daily (SPX/GOOGL/NVDA/MSFT/TSLA), 1h (CRWV), 2h (ES), 78m (ES), weekly (/NQ, SPX). **195m does not appear anywhere.** Position sizing: no number given — "Risk per trade depends on the setup" `[ULTRA-FAQ]`; "Position size correctly" `[p91]`. Plan: "1. only ideal squeezes 2. buy in the buy zone and scale in 3. plan for targets and stops" `[p95]`. Markets chop 80% / trend 20% `[p9]`.

## B. SpotGamma as taught by Simpler

**Level definitions** `[CS1 s7–8; CS3 s7]`: Absolute/Key Gamma Strike = largest total gamma, S/R; Volatility Trigger = gamma flip (above → dealers hedge against price; below → with price); Call Wall = largest net positive gamma, resistance, shift higher bullish/lower bearish; Put Wall = largest net negative gamma, support, shift higher bullish; Hedge Wall = largest change in gamma, major S/R; Key Delta Strike ITM at expiry → reversal risk; negative SG Gamma Index / Gamma Notional → high vol; HIRO = real-time dealer hedging impact.

**Process** `[CS1 s2]`: Planning = positions + day-over-day level changes; Execution = price reaction at levels + order flow (CVD, icebergs, stops on Bookmap) + HIRO.

**Case decision rules**:
- CS1 ES 2023-08-18 (OPEX): SPX AGS 4400, VT 4400, CW 4600, PW 4350, SGI −2.39, GN −$1.36B; SPY 440/445/460/430, −0.623, −$2.75B `[s11]`. Thesis: vol high (negative index/notional, skewed vanna); bullish because put-dominated expiration with 30.35% of SPY gamma expiring EOD `[s19]`. Long ES on pullback/reversal at SPX 4340 support + bullish CVD + icebergs + buy stops; targets SPY 436 / SPX 4375 combo / SPY 437 / SPX 4377 `[s20]`. Confirmations: VIX drop, reversal at 4340, "Put Vanna rally" `[s24]`.
- CS2 ES 2023-09-20 (FOMC): SPX 4500/4450/4500/4400, −0.933, −$470M; SPY 440/445/450/440 `[s11]`. Bearish because SPY AGS and Call Wall shifted lower and SPX VT shifted lower `[s17]`; HIRO showed put buying `[s18]`; short at ES 4500 / SPX 4450 VT; targets SPY 440 AGS/PW and SPX 4400 PW `[s19, s22]`.
- CS3 META 2023-10-17: overnight Hedge Wall 302.5 → 297.5, Put Wall 295 → 317.5 `[s11]`; vol high (high SG Momentum), slightly bullish (Put Wall shift higher) `[s15]`; HIRO Flow alert 10:14:20 AM `[s17]`; long stock on reversal at 317.50 Put Wall; target 325 high liquidity `[s18]`.
- CS4 TSLA 2023-11-06: Call Wall 220 → 225 (slightly bullish pre-market) `[s11, s15]`, but HIRO showed call selling/put buying → short at 225 Call Wall; targets 220 Key Gamma Strike, 215 Hedge Wall `[s18, s21]`. Rule: real-time HIRO overrides the overnight level bias.

**Henry Gambell's execution layer** `[SGB]`: SPX via vertical spreads ("95% of the time selling them") and unbalanced butterflies ("99% of the time buying them for a credit") `[p13]`; deep-ITM 0DTE SPX credit spreads = "risk a little to make a lot," lower POP, justified only at key gamma levels `[p15–19]`. 2024-01-08: HIRO ≈ +5B at 10:04 → "not going to be looking to take short signals when we have a HIRO reading near 5B" `[p47]`; sold 10× SPX Jan-8 4750/4725 put vertical @18.00 credit at 11:00 with SPX ≈ 4725 (max loss 7.00 vs 18.00 gain); "Enter full position all at once, looking for a technical reason to prove me wrong (ATR shift). If that doesn't happen, scale out at monetary targets… covering the final half with 60m left"; exits 4.20 / 4.00 / 3.10 / 2.80 / 3.00 / 1.80 as SPX approached the 4750 short strike = gamma/combo level `[p50–52]`; HIRO closed +12B `[p53]`. NVDA 2024-01-08: Key Gamma Strike & Call Wall 500, HIRO Flow alert 8:31:35 with weekly Squeeze Pro red dots; +6.4%, highest HIRO in 30 days, 46% of flow tied to Friday expiry `[p56–61]`. NFLX 2024-01-09: "Put Wall Breached" alert 3:11:59 AM; Hedge/Put Wall 475 held ("as long as the Hedge Wall doesn't roll lower, it should continue to offer support"); sold 12-Jan 475/465 put vertical @2.90 (3 DTE) 9:31 AM, closed @1.38 1:18 PM `[p64–71]`. Futures: HIRO alert → buy 3 /ESH24 @4817.50 8:06:43, sell @4834.00 8:32:07 at Call Wall / Combo L1 `[p75]`.

**Vanna / gamma / charm** `[VGC]`: Gamma = dDelta/dPrice; Charm = dDelta/dTime; Vanna = dDelta/dIV. Hedge tables: +gamma → sell rallies/buy dips (vol suppressed); −gamma → buy rallies/sell dips. Vanna: dealers long calls/short puts sell stock when IV rises, buy when IV falls; short calls/long puts the reverse. Charm: time passing → dealers long calls/short puts buy stock; short calls/long puts sell stock. OPEX cycle: positions build into expiration, "Theta removes the Delta of out of the money options… Gamma concentrates," then "Cycle Reset." Vanna/vol cycle: "Peak Fear or Event Passes" → IV falls, delta rises, "*Volatility is mean reverting*." Three key questions: where are dealers long/short options (gamma)? is vol high/low and how might it change (vanna)? are big positions set to expire (charm)? VIX expiration and end-of-day charm are not explicitly covered beyond "positions set to expire" and CS1's 30.35%-expiring-EOD thesis.

**Squeeze + SpotGamma combination**: Carter — "Squeeze Ultras often lead into Gamma Squeezes… dealers have to start buying ES futures to cover their short SPX calls exposure" `[ULTRA p32, p37]`. Gambell — Squeeze Pro and gamma squeeze "almost can be thought of in the same way" `[SGB p56]`. Time-of-day triggers (ST_KeyTimeMarkers): 8:45, 9:20, 9:40, 10:30, 2:20, 2:40 CT, close; "right at noon Central" cited as a trigger `[SGB p43]`.

## C. Squeeze Intel (nightly system)

Published "every evening (around 4:30 PM CT)" `[SI-INFO]`. Inputs claimed: Squeeze indicator + "gamma exposure (GEX), dealer positioning, options flow, max pain, and key market structure levels," "institutional order flow, and macro market data" `[SI-FAQ]`. Report sections: Top Picks (filtered from a broader scan; each with specific options strategy, entry, target, stop, a "dealer map," flow analysis, news, risk breakdown), Portfolio Updates, Deep Dives, Market Regime, Interesting Finds, Squeeze Master Table `[SI-INFO]`. Alerts (entries/exits) via mobile app or the alert-only room `[SI-FAQ; SI-INFO]`. **No grading scheme, scan universe, filter thresholds, or portfolio-sizing rules are disclosed.**

## D. Risk management + ATR trailing stop (MTTU)

- Three headline rules on the classroom slide: "Don't risk more than 2%," "ATR Trailing Stop," "2 closes against the 21 EMA" `[RISK p5]`.
- Seven risk types (directional, correlation, leverage, tail, volatility, liquidity, model) `[RISK p6–13]`. Numbers: COR1M under 8 = warning `[p8]`; $5 option on $200 stock = 40:1 leverage `[p9]`; 3σ "should" be 0.3% but is more `[p10]`; IV rank on 52-week lookback; VIX outside daily upper Bollinger = extended `[p11]`; position size (% of portfolio per trade) is "your primary lever" `[p9]`.
- ATR Trailing Stop (ST_ATRSTOPwALERT): trail type **modified**, ATR period **9**, factor **2.9**, first trade long, **EXPONENTIAL** `[SGB p29, p32]`. Grid `[SGB p35–40]`: 3m / 2m / 1m at 9 × 2.9 (2m = primary; 1m = early warning; 3m = confirmation); 5m at 9 × 3.4 ("most lenient — if this has shifted against my position, I usually shouldn't be involved"); 2m at 9 × 3.4 (primary alternate); 1m at 9 × 2.4 (most aggressive, "mostly just watching"). Strong trend days: no reversal until the 1m shifts `[p42]`. Henry uses the defaults on 1m/3m for intraday SPX `[MTTU-chat 3/10/2026]`. Sam Shames' True Momentum Score uses ATRTrailingStop(10, 3.1, EMA) `[ST_TrueMomentumScoreSTUDY.ts]`. "Taylor's ATR Trailing Stop.pdf" is only a TOS share link (http://tos.mx/!xyAQWZpe). TOS "modified" trail (platform source, not course text): TR = max(min(H−L, 1.5×avg(H−L)), gap-adjusted H−C[1], gap-adjusted C[1]−L); long stop = max(stop[1], close − factor × EMA(TR, period)); flips on close crossing.

## E. Testable hypotheses

1. Ideal-bull bars (MSU.ts definition) on daily SPX/NDX-100 names are followed by a ≥1.5-ATR(14) move above the 21 EMA within 10 bars more often than non-ideal mid squeezes.
2. Ideal squeezes fire long (histogram > 0 on exit) at ≥ 27/37 ≈ 73% of the time (SPX daily stat `[ULTRA p68]`) out of sample and on other indexes.
3. Post-fire run averages ≈ 7 bars and ≈ 2% on SPX daily; distribution is fat-tailed (max 11.4%).
4. Ideal daily setups occur ≤ 2×/yr per mega-cap (TSLA 1/8mo, MSFT 1/yr) — scarcity is itself testable.
5. After an ideal fire, entering at the first touch of the 8–21 EMA zone outperforms waiting for the 21 EMA on hit rate and missed-trade count.
6. In a failed ideal squeeze, price returns to the EMA zone within 2 bars in ≥ 50% of cases (the "scratch" thesis).
7. On SPX daily, closes stay inside 21 EMA ± 1.5 × ATR(14) "nearly all the time" (test: ≥ 90% of bars).
8. Ideal squeeze fires are more likely to exceed 2.5 ATR when SG Gamma Notional is negative or price is below the Vol Trigger.
9. 1.618 fib extension of the pre-squeeze swing vs 2.5 ATR: whichever is closer is hit first ≥ 70% of runs that reach 1.5 ATR.
10. Early In/Out color change precedes histogram inflection by 1–3 bars with hit rate > 60% and reduces give-back vs 2-bar histogram exit.
11. Put Wall shift higher overnight (CS3) predicts positive next-day close at better than 55%; Call Wall shift lower predicts negative.
12. Below-Vol-Trigger sessions with negative gamma notional have realized range ≥ 1.5× the median of above-VT sessions.
13. Days where opening HIRO > +5B (SPX) close green and never flip the 2m ATR(9, 2.9) trailing stop to short before noon CT more often than chance.
14. OPEX days with > 30% of SPY gamma expiring and put-dominated positioning show an afternoon vanna/charm rally (positive 12:00–close return) more often than non-OPEX days.
15. ATR(9, 2.9, EMA, modified) on 2m ES generates fewer whipsaws (state flips) per trend day than 2m at 9 × 2.4, and the 9 × 3.4 variant has 0 flips on top-decile HIRO days.

## F. Open questions / undisclosed

- The actual identity of the "three dynamic volatility filters" and the "automated parameter"; whether the Ultra plot code differs from the Multi-Squeeze `MTFSqueeze` script (only companion tools' source was shared, not ST_SqueezeUltra itself).
- Why ideal requires mid-tier compression but excludes the tightest (1.0×) tier — deliberate or a code quirk.
- Arrow semantics: whether the on-chart arrow == `result 4/5` from MSU.ts, and what "Squeeze over"/"No Ideal Squeeze" labels key on.
- No position-size %, max concurrent positions, or per-trade risk from Carter; only the generic 2% rule from MTTU.
- No hard stop distance; stops are conditional ("conditions still true?").
- Early In/Out Pro parameters (7, 9) meaning; Bot_Sushi_Scalper_JC "green zone" exact bounds.
- "195m" timeframe: not in any file; 78m and 2h are.
- Squeeze Intel: scan universe, grading/ranking, how GEX/flow/max-pain filters are weighted, portfolio rules, historical hit rate.
- SpotGamma: Vol Trigger and Hedge Wall are proprietary; HIRO threshold ("near 5B") is anecdotal; no stats on level hold rates.
- VIX-expiration and end-of-day charm effects are not explicitly treated in these decks despite the request; only the general OPEX/charm cycle.
- Henry's "Time of Day triggers" list and COR1M usage are referenced but not fully specified in the files.
