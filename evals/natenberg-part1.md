# Evals — Natenberg, *Option Volatility & Pricing* (2nd ed., 1994), part 1: Ch. 1–6
Source notes: `domains/options-pricing-greeks/books/natenberg-part1-ch01-06.md`. Page tags: [p.N] = PDF page index of `/tmp/books/natenberg/part1.txt`, printed page in parentheses. Format: question → answer → citation.

## Ch. 1 — The Language of Options

1. **Gold is 435. A 400 call trades at 50. Give the intrinsic value, the time value, and the name for an option whose premium is intrinsic only.**
   → Intrinsic 35 (buy at 400, sell at 435), time value 15 (50 − 35); an option with no time value "is trading at parity". Intrinsic can never be below zero, but a *European* option can carry negative time value and trade below parity. → [p.19–20 (6–7)]

2. **Which exchange-traded options were European when the book was written, and why does the distinction matter for our SPX 0DTE choice?**
   → "All U.S. exchange traded stock and futures options are American"; the footnote excepts index options such as the CBOE S&P 500 and AMEX Major Market, and some PHLX currency options. European exercise removes the early-assignment path — the reason the 0DTE playbook defaults to SPXW over SPY. → [p.19 (6)]

3. **Define stock-type vs futures-type settlement and state the cash-flow trap Natenberg warns about for a futures hedge.**
   → Stock-type: full immediate payment, P&L unrealized until liquidation; futures-type: no initial payment, P&L realized daily via variation. All U.S. exchange-traded options (stock, futures, index, FX) are stock-type settled, so a futures position hedged with options can receive a cash variation call while the offsetting option gain "are only paper profits". → [p.23–24 (10–11)]

4. **Distinguish a margin call from a variation call.**
   → Margin call: good-faith deposit to cover *future* obligations; funds still belong to the trader and can earn interest; may be met with securities. Variation call: *current* realized losses; must be met in cash, deducted immediately; securities on deposit may be sold to meet it. → [p.24 (11)]

5. **With a stock at $74 and $5 strikes, which options are "at-the-money", and what does Natenberg say about their time premium and activity?**
   → The 75 call and 75 put — the strikes closest to the underlying (strictly an ATM option is also OTM, having no intrinsic value). The ATM option "has the greatest amount of time premium and is usually traded very actively". → [p.20–21 (7–8)]

## Ch. 2 — Elementary Strategies

6. **State Natenberg's three rules for drawing an expiration P&L graph.**
   → (1) The graph bends only at exercise prices — compute P&L at each strike and connect with straight lines. (2) If long and short equal numbers of calls (puts), the downside (upside) risk or reward equals the total debit or credit paid. (3) Above the highest strike all calls are ITM, so the position acts like net long/short underlying equal to the net calls; below the lowest strike, likewise for puts. → [p.36–37 (23–24)]

7. **From the chapter's price table (underlying 99.00; 100 call 2.70, 100 put 3.70, 95 put 1.55, 105 call 1.15), give the breakevens of the long 100 straddle and of the short 95/105 strangle, and the strangle's maximum profit.**
   → Straddle costs 6.40 → breakevens 93.60 and 106.40. Strangle credit 2.70 → max profit 2.70 anywhere in 95–105; losses below 92.30 or above 107.70. "In return for a reduced risk, we must be satisfied with a reduced profit potential." → [p.33–34 (20–21)]

8. **Long one 95 call at 5.50, short three 105 calls at 1.15: give the net debit, the P&L at 105, and the position's behaviour above 105.**
   → Debit 2.05 (−5.50 + 3 × 1.15); at 105 the 95 call is worth 10.00 → +7.95; above 105 all calls are ITM and the position is short two underlying — loses 2 points per point rise. → [p.37–38 (24–25)]

9. **What position does "long one 100 call at 2.70, short one 100 put at 3.70" mimic, and what is the difference from the real thing?**
   → A long underlying position "regardless of where the underlying contract is at expiration"; the only difference is that the option position "will create a credit of one point". Similarly a long 90 put plus long underlying mimics a long 90 call. → [p.42–44 (29–31)]

10. **Why does Natenberg say limited/unlimited risk is not the deciding consideration between buying and selling options?**
    → Because "almost any trade in a stock or commodity market carries with it unlimited risk" and traders take those anyway; what matters is the *probability* of the outcomes — a trade that doubles your money or busts you, with the bust at one in a million, is one "most traders would probably make". → [p.31–32 (18–19)]

## Ch. 3 — Introduction to Theoretical Pricing Models

11. **Compute the roulette example: fair price, casino edge, and the theoretical value if the $36 payout is delayed two months at 12% per year.**
    → 38 slots, one pays $36 → expected return 36/38 = $.9474 ≈ 95¢; at a $1 price the house keeps ≈ 5¢. Carry on 95¢ for two months at 1%/month ≈ 2¢ → theoretical value ≈ 93¢; a 1¢ "bonus" (dividend analogue) makes it 94¢. → [p.50–51 (37–38)]

12. **List the five steps Natenberg gives for building a theoretical pricing model.**
    → (1) Propose a series of possible expiry prices; (2) assign a probability to each; (3) maintain an arbitrage-free underlying market; (4) compute the option's expected return from 1–3; (5) deduct the carrying cost. → [p.56 (43)]

13. **In the five-price toy model (80/90/100/110/120, 20% each; 12%/yr, two months), what is the 100 call's expected return and theoretical value? What do they become with probabilities 10/20/40/20/10?**
    → Expected return 20% × 10 + 20% × 20 = $6; less 2% carry ≈ 12¢ → $5.88. Peaked probabilities: $4.00 → $3.92. With 10/20/30/25/15 the underlying's expected return is +$1.50 and the call's +$5.50. → [p.53–54 (40–41)]

14. **Which underlying price should go into the model, and why?**
    → The price at which you can make the *hedging* trade: use the bid when buying calls or selling puts (you will sell the underlying to hedge), the ask when selling calls or buying puts (you will buy it). Last-trade or settlement prices "may not always reflect the present market". → [p.60 (47)]

15. **State the definition of the forward price and its value for a $100 stock with $4 holding cost and a $1 dividend; and for a futures contract.**
    → Forward = current price + expected return that offsets all credits and debits = price + carry − dividends: $104 without the dividend, $103 with it. A futures contract has no carry and no dividend, so its forward is its current price and the expected return is zero. → [p.55–56 (42–43)]

## Ch. 4 — Volatility

16. **Define volatility as Natenberg does, then give the 1/2/3-SD one-year ranges for a futures contract at 100 with 20% volatility and for a non-dividend stock at $100 with 8% rates.**
    → "A one standard deviation price change, in percent, at the end of a one-year period." Futures: 80–120 (≈ 68%), 60–140 (≈ 95%), 40–160 (≈ 99.7%). Stock: the SD is applied to the forward 108 → 1 SD = 21.60 → 86.40–129.60, 64.80–151.20, 43.20–172.80 (text prints 151.30 / 172.90 [OCR or rounding]). → [p.72–73 (60–61)]

17. **Write the √time scaling rule with Natenberg's numbers and compute the daily and weekly 1-SD moves for a $45 stock at 28% volatility. How does this map to our `Expected_Move_VIX1D.ts`?**
    → σ_period ≈ σ_annual / √(periods per year); ≈ 256 trading days → √256 = 16 → daily = σ/16; 52 weeks → √52 ≈ 7.2 → weekly = σ/7.2. $45 at 28%: daily 1.75% × 45 = $.79; weekly 3.89% × 45 = $1.75. Expect ≤ 1 SD two periods in three, ≤ 2 SD nineteen in twenty. Our rail `open × VIX1D/100 × √(1/252)` is the same rule with N = 252 (Cboe business time); √(256/252) = 1.008, immaterial. Natenberg's containment is close-to-close; our rail is open-anchored, so §7(a) must measure both. → [p.77–78 (65–66)]

18. **Why is the Black-Scholes expiry distribution lognormal, and what does that do to the value of a 110 call vs a 90 put on a 100 underlying with no interest?**
    → Percent changes are assumed normal and continuously compounded; continuous compounding of a ±12% rate gives +$127.50 / −$113.08 on $1,000, so prices skew to the upside and are bounded at zero. Hence "the 110 call will always have a greater value than the 90 put" in theory — with the footnote that the marketplace need not agree. → [p.74–76 (62–64)]

19. **Underlying 40, assumed volatility 30%; the five settlement changes are +.43, −.06, −.61, +.50, −.28. Run Natenberg's consistency check and state his two possible conclusions.**
    → Daily 1 SD ≈ 30%/16 × 40 = .75; a change > .75 should occur ≈ one day in three (1–2 of 5) but occurred zero times → "not consistent with 30% volatility" (the changes imply 18.8%). Either the week was abnormal and 30% stands, or the input is wrong and should be lowered — keeping a wrong vol "will be assigning the wrong probabilities". Footnote: five days is a very small sample. → [p.79 (67)]

20. **Name the five types of volatility, say which two matter most, give the implied-vol worked example, and map the types to ORATS fields.**
    → Future (the unobservable "right odds"), historical (realized; look-back and interval are the two parameters; interval barely matters; services use daily settlement-to-settlement), forecast (services, horizons matched to expiries), implied (the vol that makes model value = price: futures 98.50, 8%, 105 call 3 months, 16% → .96 vs market 1.34 → 18.5%; with the underlying actually at 99.25 → 17.3%), seasonal (grains: 18% May vs 22% November soybeans in February). "Two of these stand out in importance, the future volatility and the implied volatility." Mapping: `orHvXd` = historical, `orIv`/`iv30d` = implied (ATM-weighted, p.86), `orFcstXd` = forecast; the S1 gate `iv30d/orFcst20d` is Natenberg's "compare the implied volatility … to a volatility forecast". → [p.81–88 (69–76)]

## Ch. 5 — Using an Option's Theoretical Value

21. **Set up the futures hedge: inputs, theoretical value, market price, delta, and the initial position.**
    → June futures 101.35, rate 8%, 10 weeks, known future vol 18.3%; June 100 call theoretical 3.88 (Black model), offered at 3.25, delta 57. Buy 100 calls (+5,700 deltas), sell 57 futures (−5,700) → delta neutral. Week 1: futures 102.26, delta 62 → +500 → sell 5 futures; "the end of one bet, with another about to begin". → [p.92–95 (81–84)]

22. **Give the four P&L components of the futures hedge at expiry and compare the total with the model's prediction.**
    → Original hedge −138.83 (calls sold at 2.54 vs 3.25 paid → −71.00; 57 futures bought back at 102.54 → −67.83); adjustments +205.27; carry on 325.00 for 70 days at 8% → −4.99; interest on variation +1.36. Total +62.81 vs predicted 100 × (3.88 − 3.25) = +63.00. Which components win "is impossible to determine beforehand". → [p.96–98 (85–87)]

23. **What is the break-even volatility of the hedge, what determines it, and what happens if implied re-rates immediately to 18.3%?**
    → The implied vol at the trade price: 3.25 implies 14.6%; above it the adjustment cash flow beats time decay, below it decay wins. If implied rises to 18.3% the call goes to 3.88 and the full 63.00 can be taken at once (futures unchanged at 101.35, since implied vol belongs to options, not the underlying); but re-rating "usually occur[s] gradually" and "there is no guarantee" — implied may even fall (13.5% → 3.06, paper loss −19.00) while the forecast stays right. → [p.100–101 (89–90)]

24. **What does re-hedging frequency do to expected return and to variance, and what does that imply for our unhedged 0DTE credit spreads?**
    → "Adjustments do not in themselves alter the expected return; they simply reduce the possibility of short-term bad luck"; the retail customer who adjusts less has "the same favorable odds" but is "more sensitive to short-term bad luck"; on average both earn the model's edge (ignoring the pro's bid/ask advantage). An unhedged short spread is the retail case: expectancy = implied − realized over the hold, variance high — so small-sample win rates are not evidence and the loss distribution is the statistic (S6 §7). → [p.99 (88)]

25. **Reproduce the stock-option hedge result and name the two components that do not appear in the futures case.**
    → Stock 48½, 8%, 10 weeks, 50¢ dividend in 40 days, vol 32.4%: March 50 call worth 2.17, delta 46, trading at 3 (implied 42.2%) → sell 100 calls, buy 4,600 shares. At expiry (stock 52⅜, calls 2⅜): original hedge +$24,075; adjustments −$13,425; carry on the $193,100 debit −$2,962.63; interest on adjustments −$814.34; dividend on 2,800 shares +$1,400; interest on it +$9.21 → +$8,282.24 vs +$8,300 theoretical. New components: carry on the stock leg itself (stock trades are cash) and the dividend (plus its interest). → [p.101–103 (90–92)]

## Ch. 6 — Option Values and Changing Market Conditions

26. **State Natenberg's summary rules for how delta and gamma move with time and volatility, and turn them into two 0DTE rules.**
    → Delta: ATM ≈ 50/−50; as time passes or the vol input falls, call deltas move away from 50 and put deltas away from −50 (ITM further in, OTM further out); higher vol moves them toward 50. Gamma: greatest ATM; higher vol → ITM/OTM gamma rises, ATM gamma falls; lower vol or shorter time → ITM/OTM gamma falls, "the gamma of an at-the-money option rises, sometimes dramatically". Rules: (a) a short ATM 0DTE strike in the last hour is a maximal-gamma bet — never hold it into the close on a negative-dealer-gamma day; (b) an OTM short's delta drifts *down* on a quiet day (time passing, vol falling), so its risk is the lump gamma of price arriving at the strike, not "accelerating decay". → [p.117 (106), p.129–130 (118–119)]

27. **Give the theta rules, including the exact statement about ATM theta at expiration, and reconcile them with the Simpler claims "almost zero theta 8:30–9:30" and "decay most rapid under 30 days".**
    → Theta = points lost per day; long options −θ, short +θ — opposite in sign and correlated in size with gamma. ATM theta is greatest and "increases as expiration approaches"; "if the option is exactly at-the-money, its theta at the moment of expiration becomes infinitely large"; higher vol → higher theta; American options never have positive theta. So "almost zero theta" in the first hour of a 0DTE (`courses/quick-hits.md §2`) is wrong as stated — the first hour is gamma/delta-dominated, and JC's own EM print decays 27 → 21.28 by 10:00 CT; "decay most rapid under 30 days" (`courses/layup-strategies.md §2`) holds for ATM only — OTM/ITM theta and gamma *fall* into expiration. → [p.122 (111), p.124 (113), p.130 (119)]

28. **Give the vega rules and explain why VIX1D changes matter little to a 0DTE position's vega P&L.**
    → Vega = point change per 1 vol point, positive for calls and puts (vega .15: 3.25 at 20% → 3.40 at 21%). ATM has the largest vega in points, OTM the largest in percent (2.00 → 3.00 = +50% vs .50 → 1.00 = +100% for 15% → 20%); "the vegas of all options decrease as time to expiration grows shorter" (a four-month option > a one-month); ATM vega is roughly constant in vol; "decreasing volatility is similar to decreasing time". At 0 DTE vega is near zero, so an intraday VIX1D move affects the position through gamma/theta realized movement, not as a vega mark — the §2 vol axis is a regime read, not a hedge. → [p.125–128 (114–117), p.130–131 (119–120)]

29. **Delta ≈ probability of finishing ITM — state the caveats Natenberg attaches and the example that makes "delta-10 drama-free" selling a question of expectancy, not hit rate.**
    → |delta| ≈ P(ITM) "only an approximation" (interest and dividends distort it; it is the model's delta under the vol input — raising the vol input turns a 25-delta call into ≈ 35, p.121; the model's ATM is the strike nearest the *forward*, e.g. the 105 call at 12% rates and five months on a $100 stock). "If a trader sells an option with a delta of 10 in the belief that the option will expire worthless nine times out of ten, he may indeed be correct. But if on the tenth time he loses an amount greater than the total premium he took in the nine times … the trade will result in a negative expected return." → [p.113–114 (102–103), p.117–121 (106–110)]

30. **Show the gamma arithmetic in the two worked examples and the additive position-Greek calculation.**
    → (a) Short ten 30-delta calls, gamma 6: delta −300; a 10-point rally adds 60 deltas per call → 90 each → −900, "well beyond his normal risk limits" (the Volume Investors 1985 COMEX collapse is the cautionary case). (b) Pre-open delta +500, gamma +100, expected open +2 → delta +700 → sell 7 underlying, not 5. (c) Greeks add: +5 × 2.5 γ and −2 × 4.0 γ → +4.5; +9 × −.05 θ and −4 × −.08 θ → −.13; theoretical edge = Σ (price − value) × contracts. Elasticity = S × δ / value = 50 × .25 / 2.50 = 5. → [p.116–117 (105–106), p.134 (123), p.137 (126)]
