# Verified claims register — operator questions checked against the Simpler sources (append-only)

Format: question as asked → verdict → every source statement found (file, page/line, speaker), then what the library does *not* say. Sources are the SimplerX archive (`/tmp/sx`, text-extracted 2026-09-02 to `/tmp/sx_text`); page numbers are the slide numbers printed on the decks.

## VC-1 · 2026-09-02 · "John Carter trading the squeeze: daily chart → at least 30 days out; 30-min chart → expiry this week or next; 2h/4h → 2–3 weeks"

**Verdict:** the daily-chart rule is **confirmed in JC's own words** (30 days minimum, up to 60 for long calls; 30 days and "no need to go further" for debit and credit spreads). The 30-minute rule is **consistent with the library but not stated by JC in those words** — the only formal timeframe→DTE ladder is Taylor Horton's, and JC's only typed statement on the 30-minute chart is "a few days to expiration". The 2h/4h rule is **not supported as stated**: Taylor gives 4h = 10–15+ DTE (≈ 2–3 weeks) but 2h = 5–10+ DTE (≈ 1–2 weeks); JC himself trades 2h/4h *levels* with 0DTE index spreads, never mentions a 4h chart (his intermediate chart is 195 min), and nowhere pairs a 2h/4h squeeze with a 2–3-week expiry.

### Daily chart — confirmed (JC)
- **Squeeze Ultra workshop deck, Sat Feb 28 2026, slide 52** ("When You Get The…"): "Can buy the stock… **Or at least 30 day out slightly in the money calls. Give yourself the gift of time it is ok to go out to 60 days, etc.** Or an OTM call debit spread (**30 days out – no need to go further**) Typically buy delta 40 and sell delta 20 give or take. Or an ATM put credit spread (**30 days out – no need to go further**)." Slide 56 worked example: "$95 delta 70 calls, **30 days out**, currently trading at $9.00" with GTC ladder 6.20 / 5.15 / 4.10 / 3.00 into the 8/13/21 buy zone.
- **Quick Hits Strategy class deck (2018-era squeeze section), slide 165** "Ways To Play Squeeze?": "**Old way: Daily chart? Buy a delta 70 call 15 days out.** New way: Daily chart with price at $85.00? Buy delta 90 $80 call at $7.00, **30 days out**. Buy 5 delta 30 $90 calls at $1.25, **90 days out**. Sell 10 delta 50 $85 puts (as a spread), **15 days out**." Slide 164: OTM options "are under priced as the market makers don't account for the pressure building up… If the out of the money options expire in a few days, they won't catch much traction."
- **Monster Momentum live trading chat, 6/11/2025 06:58 AM** (Mark Lasoff to JC, unchallenged): "RGTI… buying the Daily dip and **giving 37 days**" — the daily-dip entry paired with ~37 DTE.
- **Taylor Horton, Big 3 class slides p.136 and p.159** (bull and bear versions): "**Daily setups = 30+ DTE**."
- Corroborating time rules (JC, Weekly Wires slides p.66, p.125): "If your trade isn't profitable **25% into the expiration**, cut it loose (i.e., if your long call expires in 12 days, and after 3 days it isn't profitable…)"; credit spreads: "NEVER hold till day of expiration… If your target isn't hit by **Wednesday of expiration week**, just exit."

### 30-minute chart — consistent, not JC-verbatim
- **Taylor Horton, Big 3 slides p.136/159:** "2 hour setups = 5-10+ DTE · 1 hour setups = 5-10+ DTE · **30 minute setups = 5-10+ DTE** · 15 minute setups = 5-10+ DTE · 5 minute setups = 2-5+ DTE." Preceded on p.135/158 by "The biggest difference between big time frames and lower time frames is the 'speed' at which the trade unfolds." 5–10+ DTE from a Monday is "this week or next week"; from a Thursday it is next week.
- **JC, Quick Hits Strategy chat 9/24/2022 05:05 PM:** "for working during the day, same idea and can use larger time frame like that **30M chart**, which has tools up to daily and 2 Day. Same exact idea. **Spreads would be a few days to expiration instead of day of**, or day of and set exit orders etc." (SPX/NDX credit-spread context.)
- **JC's Trading Plan (Weekly Wires / Sandbox / Quick Hits folders), p.1:** "I will trade all time frames, my favorites being the **Daily and the 30 minute charts**. I also like the **195 minute** chart." No DTE is attached to the 30-minute chart in the plan.
- **Lorna, Weekly Wires chat 3/5/2022 04:53 PM:** "he likes dailies but will look at other time frames like 195 minutes."

### 2h / 4h chart — not supported as stated
- **Taylor Horton, Big 3 slides p.136/159:** "**4 hour setups = 10-15+ DTE**" (≈ 2–3 weeks, matches) but "**2 hour setups = 5-10+ DTE**" (≈ 1–2 weeks, does not).
- **JC, Sandbox live-trading chat 9/23/2023 03:45 PM**, answering "iron condors outside H2/L2… 2 hour, 4 hour, daily, weekly, or monthly QP and what DTE?": "**2H and 4H 0DTE, daily typically next day expiration. Weekly would be end of that week, monthly would be end of that month expiration.**" That is the QuantPivot-level income trade, not a squeeze, and it pairs 2h/4h with 0DTE.
- JC's decks and chats contain **no** 4-hour chart reference for his own trading; the Squeeze Ultra study defaults to Length 13 intraday / 21 daily and his intermediate frame is 195 min. The 2–3-week expiry for a 2h/4h squeeze appears nowhere in the archive.
- Related but different: Kody (Austin mentorship workbook p.59) uses iron condors "10–14 DTE as wide as the expected move" when there is no squeeze; Sam Shames (True Momentum class p.123) uses delta-70 calls at 45 or 21 DTE regardless of chart timeframe.

### What the library does not settle
- No JC statement maps *every* intraday timeframe to an expiry; the only complete ladder is Taylor's, written for Big 3 (BB 20/2 inside KC 20/1.75), not Squeeze Ultra.
- The 15-days-out "old way" (2018) vs 30–60 days (2026) is a documented drift in JC's own rule; the 30-day cap on spreads ("no need to go further") vs the 60-day allowance on long calls is a Greek-driven distinction he does not explain (long calls carry theta; a 30-day debit spread caps it).
- Consistency with the desk rule `docs/discretionary/MEAN_AND_TIMEFRAME.md` ("DTE ≥ 3× expected hold"): a daily squeeze fire holds ≈ 7–10 bars → ≥ 30 DTE ✔; a 30-minute fire holds ≈ 1–2 sessions → 5–10 DTE ✔; a 195-minute fire holds ≈ 2–4 days → 10–15 DTE, i.e. Taylor's 4h line, not "2–3 weeks" for 2h.
