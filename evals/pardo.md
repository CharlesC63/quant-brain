# Evals — Pardo, *Design, Testing, and Optimization of Trading Systems* (Wiley, 1992; 1st edition of the 2008 *Evaluation and Optimization of Trading Strategies*)
Source notes: `domains/backtesting-and-validation/books/pardo-evaluation-optimization.md`. Page tags: [p.N] = PDF page index of `/tmp/books/pardo/pages.txt`; printed page = N − 10. Format: question → answer → citation.

## Ch. 1 — On Optimization

1. **What is the one distinction the book exists to make, and in what terms does Pardo make it?**
   → Optimization is *correct* testing; overfitting is *incorrect* testing. "This book makes a clear distinction between optimization, which is correct testing, and overfitting, which is incorrect testing." → [p.12 (2)]

2. **Which two quantities can never be judged in isolation, and how are they to be measured?**
   → Profit and risk — "these two poles of trading performance … can only be judged with respect to each other," and "can only be measured through exhaustive computerized testing." → [p.12–13 (2–3)]

3. **What are the two reasons to test a strategy?**
   → (1) To see if it works; (2) to arrive at a reliable measurement of its profit potential and its risk — "it is the size of the risk that tells the trader how much it is going to cost to achieve this profit." → [p.13 (3)]

4. **Name the three functions Pardo assigns to optimization once trading has begun.**
   → Maintain peak performance as markets change (trends, volatility, liquidity); provide the measurements needed to judge real-time performance; adapt the strategy to different markets and to the trader's capital, time, profit requirement and risk preference. → [p.13–14 (3–4)]

5. **What does Pardo say about a strategy with no variables, and what ends the optimization process in his chapter map?**
   → "If the trading strategy has no variables, then it will not require optimization"; the process "is completed with an exhaustive walk-forward analysis that judges trading performance exclusively on the basis of out-of-sample trading." → [p.15 (5)]

## Ch. 2 — Trading System Development

6. **List the seven steps of development in order and the property of the sequence.**
   → Formulate; write the rules in definitive form; test; optimize; trade; monitor and compare real-time with test performance; improve and refine. "Each of these steps depends on the success of the preceding one," with feedback from later steps to earlier ones (Figure 2-1, "The Path to Knowledge"). → [p.17–19 (7–9)]

7. **Describe the preliminary test batch used on the 5/40-day MA crossover and the rule of thumb for interpreting it.**
   → 5 markets (cattle, soybeans, S&P 500, Swiss francs, T-bonds) × 5 two-year periods 1981–90 = 24 tests (S&P has 4). Every test > $10,000 → a winning system; every test losing > $10,000/yr → worthless; mixed → proceed to optimization "except when the majority of tests are large losses." → [p.26–27 (16–17)]

8. **Specify the worked walk-forward: windows, data, scan, first-window result, number of tests, and the WFE printed.**
   → Optimization window 4 years, trading window 6 months, 12 tests, 9½ years of S&P futures 7/1/82–1/20/92; buy and sell breakout % each scanned 0–750 step 50; first window 7/2/82–6/30/86 top model 50 %/100 % made $36,670 and lost $1,135 on 7/1/86–12/31/86; Figure 2-5 prints WFE 115.93 % (annualized ≈ $34.5k WF vs ≈ $29.8k optimization [OCR uncertain]). → [p.32–34 (22–24)]

9. **State the three pass criteria for a walk-forward analysis as first given in Ch. 2, and the concentration rule that invalidates one.**
   → Overall profitability; walk-forward efficiency ≥ 50 %; ≥ 50 % of walk-forward tests profitable. Invalidated "by any unusually large win, winning run, or winning time period that contributes more than 50 % of net profit." → [p.34 (24)]

10. **What seven elements make up the performance profile kept for both test and real-time trading, and what is the rule when they diverge?**
    → Frequency and duration of trading; maximum drawdown; maximum run-up; size and length of the average losing trade; count/duration/$ of the average losing run; size and length of the average winning trade; count/duration/$ of the average winning run. "Any deviation of real-time performance from test performance either must be satisfactorily explained or trading the system must be stopped." → [p.36 (26)]

## Ch. 3 — Trading System Structure

11. **Reproduce the consistency arithmetic and its point.**
    → Avg win $1,000, avg loss $500, 45 % wins, 100 trades → $45,000 − $27,500 = $17,500. With 45 % wins but unknown loss size, the same 100 trades could net +$34,000 (avg loss $200) or −$37,500 (avg loss $1,500): "Knowing nothing at all about risk means knowing nothing about the value of the system." → [p.41–42 (31–32)]

12. **Define entry, exit, reversal and risk rules as the book does.**
    → Entry initiates a new long or short position (only with no position); exit closes a current position (only with a position); reversal closes and opens the opposite position; a risk rule "limits the amount of capital that can be lost on the day of entry, and on subsequent days." → [p.42–43 (32–33)]

13. **Give the definitions of maximum losing run, maximum drawdown and required capital, and Pardo's view on whether risk stops help.**
    → Maximum losing run = the series of losing trades with the largest dollar value; maximum drawdown = largest equity drawdown from the previous equity high before a new high; required capital = maximum drawdown + margin + a safety factor. "Some trading systems actually perform better without risk stops. Most do not. Determining this is an empirical question." → [p.44–45 (34–35)]

14. **What are the two trailing-stop variants and how is the choice settled?**
    → (1) Trail set only after a minimum profit threshold is reached (to reduce whipsaws); (2) trail from the first day of the trade. "Which is the most effective in a system is an empirical question answered by testing." → [p.46–47 (36–37)]

15. **What is the "filter per day" and what does it illustrate? Also give the trade-size formula with its example.**
    → The absurd extreme of entry filters — a filter for each day gives "fantastic profit in testing and random performance in real-time trading"; overfitting likelihood rises with the number of filters. Trade size = fixed % of account ÷ risk per contract: ($100,000 × 0.05)/$1,000 = 5 contracts. → [p.48–49 (38–39)]

## Ch. 4 — The Rules of Simulation

16. **Quantify the transaction-cost example for a slow and an active system.**
    → $90/trade ($40 commission + $50 slippage). Slow: 10 trades over 4 years, $20,000 → $19,100 (−4.5 %). Active: 200 trades/yr, $10,000 → −$8,000 ("a 180 % change"). → [p.53 (43)]

17. **State the worst-case rules for fills at the open, for stop vs limit order checks, and for an entry plus contingent stop inside one daily bar.**
    → Orders filled on the open take the worst side of the opening range; a stop is filled if the high (buy) or low (sell) merely equals it, a limit only if price trades through it; when an entry and its risk stop both lie within the day's range, assume "that if the stop is within the daily range, it is filled" — intricate sequences need tick or 5-minute data. → [p.54–55 (44–45)]

18. **Write the standard-error formula and the table, and the sample-size guidance around it.**
    → Standard Error = 1/√(N + 1): N = 10 → 30.14 %, 30 → 18 %, 100 → 10 % (so a $200 average win is $140–260 / $164–236 / $190–210). "You cannot get statistical significance without enough trades"; under 10 trades requires "extreme prudence." → [p.64–65 (54–55)]

19. **Define degrees of freedom for test design and the two minimum rules.**
    → df = Number of signals − Number of rules (the hindsight seasonal system with 20 rules and 10 trades has zero df); Minimum df = 10 × (Rules + Conditions); a 30-day moving average must be tested on ≥ 300 days ("a factor of 10"), and extra OHL fields add nothing. → [p.65–66 (55–56)]

20. **What is the shelf-life rule for the trading window, and what are the six market types with their regression slopes?**
    → Trading window = 1/8 to 1/4 of the test window (24-month test → trade forward 3–6 months). Bull 25–50°; roaring bull 50–70°; bear 25–50°; panic bear 50–70° or steeper; cyclic (range oscillation, tradable); congested (no trend, no volatility, "a black hole for profits"). → [p.67–69 (57–59)]

## Ch. 5 — Search and Judgment

21. **Compute the grid-search cost that motivates search methods, and the prioritized step search count for the same problem.**
    → MA1 (8) × MA2 (20) × VB1 (21) × VB2 (21) = 70,560 tests = 19.6 h at 1 s each; finer 15 × 49 × 51 × 51 = 1,911,735 tests = 531 h = 22.13 days. Prioritized step search: 15 + 49 + 51 + 51 = 166 tests, scanning one variable at a time with the others at constants (midpoints 53 and 250). → [p.75–77 (65–67)]

22. **Write the PROM formula, define its symbols, and reproduce the worked example.**
    → PROM = [AW × (#WT − √#WT) − AL × (#LT + √#LT)] / Margin; #WT wins, #LT losses, AW average win, AL average loss. 25 wins, 15 losses, $25,000 gross profit, $10,000 gross loss, $10,000 margin: naive 150 %; adjusted wins 20, adjusted losses 19, AGP $20,000, AGL $12,667, PROM = 73.3 %. Stricter variants: PROM minus biggest win; PROM minus biggest winning run. → [p.85–87 (75–77)]

23. **Reproduce the neighbour-averaging example and its conclusion.**
    → MA scan 1–15: 6-day peak $12,500 with neighbours −$500 and $3,000 (and −$8,000 / −$13,000 two steps out); 13-day peak $7,000 with neighbours $6,500 and $5,000 ($6,000 / $4,500 two out). Smoothed: (12,500 − 500 + 3,000)/3 = $5,000 vs (7,000 + 6,500 + 5,000)/3 = $6,167 → the 13-day model is "most likely a more robust model." Also: a 1-day step is ≈ 17 % at 6 days but the equivalent step at 13 days is to 11 or 15. → [p.88–90 (78–80)]

24. **What does "the best 1 % are significant" mean for a 1,000-test batch, and what minimum share of profitable tests does Pardo require?**
    → By chance the top 10 are "significant" and the next 40 "marginally significant"; "a robust trading strategy should show many profitable results when the top 50 of the 1,000 tests are eliminated"; at least 20 % of tests should be profitable at a level significant for the market. Examples: 3.7 % profitable = failed; 22.4 % = successful; 67.1 % = robust. → [p.89–90 (79–80)]

25. **Describe the ideal and worst shapes of the test space and the tolerance that defines robustness.**
    → Worst: "a mountain range of extremely narrow and tall profit spikes" (a small parameter shift flips profit to loss). Best: "a big, round, gradually declining hilltop" — "any small or large shift in a model parameter will only erode performance by 5 % or 10 %"; a 2-variable ideal is concentric circles around the top model. → [p.92–93 (82–83)]

## Ch. 6 — Exercises in Testing

26. **What are the four steps of testing and the three characteristics of a robust model?**
    → Verify formulas/rules compute as intended; check that their combination behaves as theory indicates; preliminary profitability; preliminary robustness. Robust = profit over a wide range of variables, of markets, and of market types and conditions (Hite: "we are looking for the hardiest method"). → [p.94–95 (84–85)]

27. **What must preliminary testing produce and verify?**
    → On one market and one data chunk (long enough for every rule to fire at least once, with "reasonable" values): numeric details of every value behind the indicators, rules and trades, plus a trade list; spot-check by hand at least one instance of each calculation, then verify every trade. → [p.95–98 (85–88)]

28. **Give the performance-check horizon by system type and the two expectation rules.**
    → 1 year short-term, 2 years intermediate, 5 years long-term. "Expect an annual profit equal to the margin required to trade the market. Risk should not exceed annual profit." A large loss under conditions ideal for the model (an MA model losing in a strong trend) → abandon. → [p.99–100 (89–90)]

29. **How is the multimarket basket selected, and which baskets are suggested?**
    → ~10 markets that differ (S&P/NYFE/MMI or SF/DM/JPY "offer little diversity"); correlation +1 → reject, negative → include, 0 to +0.5 → include; fundamentals as a check. Basket: coffee, cotton, crude oil, gold, pork bellies, soybeans, S&P 500, sugar, Swiss francs, T-bonds; small basket: coffee, cotton, crude, S&P, T-bonds. → [p.102–103 (92–93)]

30. **What are the minimum and preferred history lengths, the regime requirement, and the segmentation rule?**
    → 10 years per market "very good," 5 years the minimum; "at least one bull, bear, and sideways market"; test as five 2-year divisions of a 10-year span (3–4-year divisions for slow systems) because one chunk "can mask … how did it do period by period." Large losses throughout → "Abandon ship. Unconditionally." → [p.103–106 (93–96)]

## Ch. 7 — Optimizing the Trading System

31. **List the five components of the optimization framework and the rules for scan range and step.**
    → Parameters, their scan ranges, data-sample size, model evaluation type, test-run evaluation criteria. Ranges appropriate to the indicator (1–13 days for a short MA); steps consistent in percentage terms — a 5 % shift at 100 days is 95/105, at 20 days 19/21, so unit steps over-test long lookbacks fivefold and "can inadvertently result in curve fitting." → [p.109–111 (99–101)]

32. **What are the batch-level acceptance rules for an optimization run, and what does the degrees-of-freedom example reject?**
    → Mean of all tests profitable and mean − 1 SD profitable; ≥ 30 % of tests per optimization above the profit floor; top model surrounded by good performers, not a spike; ≥ 30 trades per sample. Example: 200 days with a 50-day MA leaves 150 days; 5 rules producing 5 trades → reject or enlarge. → [p.111–113, 117 (101–103, 107)]

33. **State the window-length rules of thumb for walk-forward testing.**
    → 2 years of data → tradable 3–6 months; 1 year → 1–2 months; 6 months → 2–4 weeks; "the walk-forward trading window should be approximately 10 % to 20 % of the optimization window." Window size can be estimated empirically by running several WFAs with different optimization windows. → [p.120–121 (110–111)]

34. **Reproduce Table 7-1's setup and aggregate results, and compute the aggregate WFE as the book does.**
    → S&P futures, 48-month estimation, 6-month test, 6-month step, buy/sell each 0–300 step 20 (256 candidates), ranked by PROM with floors net P&L > $5,000 and reward/risk > 2.0; nine windows 07/82–06/86 … 07/86–06/90; all nine OOS windows profitable, total $151,105; averages: optimization $83,782, drawdown $10,521, R/R 8.1, walk-forward $16,789, WFE 162 %. Aggregate: AAOP = $745,040/36 yr = $20,945 (the rows actually sum to $754,040 — book typo), AAWFP = $151,105/4.5 yr = $33,579, WFE = 160 %; so $10,000/yr in optimization ⇒ ≈ $16,000/yr expected live. → [p.126–128 (116–118)]

35. **How many walk-forward tests make an analysis reliable, what is the drawdown alarm, and when is the model re-optimized?**
    → "At least 10 walk-forward tests approaches such reliability"; a post-optimization drawdown exceeding 150 % of optimization drawdown "is showing signs of trouble" (risk estimate = 1.5 × average optimization drawdown = $15,782 in the example); re-optimize at the end of every test window ("if the test window is three months, then at the end of every three months of trading"). → [p.123–124, 128 (113–114, 118)]

## Ch. 8 — The Evaluation of Performance

36. **Give the two definitions of maximum drawdown and the required-capital ladder with numbers.**
    → Maximum drawdown = larger of the largest consecutive-losing-trade series or the largest single loss; maximum equity drawdown = largest dip in the equity curve before a new high (may include wins). Required capital: margin $10,000 + drawdown $15,000 = $25,000 minimum; × 2 → $40,000; × 3 → $55,000; margin × 1.5 plus drawdown × 3 → $7,500 + $30,000 = $42,500. → [p.132–134 (122–124)]

37. **Write the reward/risk ratio, return on capital and model efficiency formulas with their examples and thresholds.**
    → RRR = annualized profit / maximum drawdown ($25,000/$5,000 = 5.0; "many trading models offer RRRs of 5:1 and 10:1"). Return on capital = annualized profit / required capital ($25,000/$35,000 = 71.4 %). Model efficiency = net profit / perfect profit ($25,000/$300,000 = 8.33 %); ≥ 5 % on closing prices is good; stable year to year indicates robustness. → [p.134–136 (124–126)]

38. **Which of the four 5-year distribution cases is rejected outright and why?**
    → Case 2: (−15k) / +110k / (−15k) / (−15k) / (−15k) — net $50,000 rests on the single 1987 year; "every other year has a consistent loss of $15,000 … It must be rejected." Case 1 (50k → −25k, drawdowns rising) is a bad sign; case 3 (even, rising profit, falling drawdown) is "very satisfying"; case 4 (improving) demands an explanation of why. → [p.136–139 (126–129)]

39. **What are the distribution rules for profit, trades and runs?**
    → The more even the better; no period disproportionately responsible for profit; profit trend up, drawdown trend down; reject any system with > 50 % of overall profit from one trade; winning and losing runs evenly distributed with small standard deviation. → [p.139 (129)]

40. **How should the maximum drawdown compare with the average losing run, and where should it occur?**
    → Robust if only 20–40 % larger than the average losing run; 300 % is suspect unless caused by a price shock; a maximum drawdown in congested or choppy markets is a positive sign, one during strong clean trends "should call into question the validity of the trading model." → [p.139–140 (129–130)]

## Ch. 9 — The Many Faces of Overfitting

41. **Reproduce the overfit-trader parable with numbers and its moral.**
    → One MA (3–15) on 2 years: $10,000, $5,000 DD, forward 6 months +$2,000. Add a second MA (10–100 step 5; first 1–31 step 2): $25,000, OOS skipped. Add buy and sell volatility bands 0–5 % step 0.25 %: $65,000 with $7,500 DD — "more than 600 % better" — and the 6-month OOS test loses $15,000. He ignored degrees of freedom, scan lengths, sample size and forward testing. → [p.145–146 (135–136)]

42. **List the six causes of overfitting and the four ways a sound model gets overfit in optimization.**
    → Causes: too many rules/conditions (df); data sample too small; incomplete analysis of trading performance; incomplete analysis of optimization results; incorrect optimization methods; lack of post-optimization verification. Ways: too many rules, too small a sample, scanning too many variables, scanning in too fine a step. → [p.147 (137); p.119 (109)]

43. **How are degrees of freedom counted from data, what share must remain, and what does "each rule tested is a df gone" imply?**
    → Each data point used is one df and each rule at least one: 2 years OHLC = 2,080 points; 10-day avg of highs + 50-day avg of lows = 11 + 51 = 62; two averages of closes = 52 (shared points counted once). ≥ 90 % df must remain after rules, indicators and start-up. "Each new rule tested, whether used or rejected, is one of those degrees of freedom gone, never to be recovered" — the 980-combination (49 MAs × 20 stops) search on 1,250 days "must severely reduce your confidence." → [p.148–150 (138–140)]

44. **State the sample-size, single-trade and batch-robustness rules of this chapter.**
    → 50 trades "generally adequate," < 30 demands extra caution; SE = 1/√N: 10 → 31.6 %, 50 → 14.1 %, 100 → 10 %, 300 → 5.7 %. One trade ≤ 30 % of total profit. Robust batch: average of all tests positive, better still positive by 1 SD ("equivalent to 67 % of all tests being profitable"); grouped profitable regions acceptable, erratic results rejected; rule changes must raise the mean without raising the SD. → [p.150–152 (140–142)]

45. **Write the WFE formula, the pass threshold, and the three diagnoses of a 10 % WFE.**
    → WFE = AAWFP / AAOP (average annualized walk-forward profit ÷ average annualized optimization profit). "Good if a walk-forward test produces a profit and a WFE of at least 50 %. The closer … to 100 %, the better" (can exceed 100 % in an accommodating market). WFE 10 % with a small profit: the model is poor; it was over-optimized (df, sample, variables, scan) → redo; or the test window is too small ("cramped") → try other window sizes. → [p.155–156 (145–146)]

## Ch. 10 — The Evaluation of Real-Time Trading

46. **Define the system stop-loss, its safety factors, and the volatility adjustment.**
    → System stop-loss = maximum drawdown × safety factor; example $5,000 × 2 = $10,000 on $30,000; "many professional traders" use 3× ($15,000). Volatility scaling: a $4,000 drawdown at 4-point average daily volatility becomes $6,000 at 6 points. Required capital = margin + system stop-loss ($5,000 + $15,000 = $20,000). → [p.159–161 (149–151)]

47. **How are the system stop-loss and a capital-percentage stop-loss harmonized?**
    → Required capital = system stop-loss ÷ capital stop-loss %: $15,000 / 40 % = $37,500, so a $15,000 loss is simultaneously 3 × drawdown and 40 % of capital. → [p.161 (151)]

48. **List the fifteen test/trade profile statistics.**
    → Annualized profit; trades per year; % winning trades; largest win; average win; length of average win; largest loss; average loss; length of average loss; average winning run; largest winning run; average losing run; largest losing run; maximum equity drawdown; maximum equity run-up — runs recorded by P&L, trade count and duration. → [p.162–163 (152–153)]

49. **Reproduce the two live-vs-test comparisons and their verdicts.**
    → Test profile: $4,000 drawdown in 3 trades, SD $2,000 and 2 trades. Live: 7 straight losses for $8,000 at similar volatility → exceeds $4,000 + $2,000 and 3 + 2 → suspend. Live: 3 losses for $8,000 with volatility doubled → "may be all right," since wins and losses scale with volatility. → [p.163–164 (153–154)]

50. **What is the tolerance band on profile statistics, and the two conditions for continuing to trade?**
    → Any trade-profile statistic < 50 % or > 150 % of its test-profile counterpart, win or loss column, "must be explained." Continue while the system performs according to the test-profile expectation and trading equity stays above the system stop-loss; the three requirements are the test profile, the system stop-loss and the trade profile. → [p.167 (157)]
