# Evals — Chan, *Quantitative Trading* (2nd ed., 2021)
Notes: `domains/strategy-design/books/chan-quantitative-trading.md` · sources: Perlego ereader (chapters 1–8, read 2026-09-03) and the 25-page sample PDF (front matter, 2026-08-27) · page tags for Q1–16: PDF page of the sample with printed roman page in parentheses; for Q17 onward: **[p.N] = printed 2nd-edition page** as shown by the reader.

## Front matter (from the sample; still valid)


1. **Q:** What does Chan say is the key to applying AI/ML successfully to finance, and what is his reason?
   **A:** Focus on *metalabeling* — predicting the probability of profit of your own simple trading strategy — not on predicting the market directly. Your own track record is private, whereas millions watch the same public market, so competition and arbitrage make its signal-to-noise ratio very low. [p.18 (xii)]

2. **Q:** According to the 2nd-edition preface, what are the two causes of alpha decay, and which author does he quote on adapting strategies?
   **A:** Competition (too many people trading the same strategy) and, "equally often," regime shift caused by market-structure or macroeconomic changes. He quotes Andrew Lo (2019, *Adaptive Markets*): "Adapt and evolve your strategies, or watch them die." [p.18 (xii)]

3. **Q:** How does Chan characterise the decision to abandon a strategy during a prolonged drawdown?
   **A:** As "the most agonizing decision a quantitative trader needs to make" and "ultimately a discretionary decision" — you judge from market knowledge whether there is a fundamental reason the strategy stopped working. He builds that knowledge with an hour a day on his Twitter feed. [p.19 (xiii)]

4. **Q:** Name the two mathematical additions to Chapter 3 in the 2nd edition.
   **A:** (1) "A mathematically rigorous way to decide how much backtest data and how long a paper trading period is needed"; (2) a referenced technique "that determines how data snooping will affect your live Sharpe ratio." [p.19 (xiii)]

5. **Q:** What novel technique does the revised Example 7.1 present, who demonstrated it, and what does it do?
   **A:** Conditional Parameter Optimization (CPO), demonstrated by Sergei Belov and Radu Ciobanu of PredictNow.ai; it uses machine learning to optimize a strategy's trading parameters based on market regimes. [p.20 (xiv); p.27 (xxi)]

6. **Q:** What did Chan change his mind about regarding loss aversion in Chapter 6, and what does he attribute the change to?
   **A:** He now argues that loss aversion is *not* a behavioral bias (the opposite of his earlier view), attributing this to "a profound mathematical insight that threatens to upend the economics profession." (The insight itself is not named in the front matter.) [p.20 (xiv)]

7. **Q:** Are options strategies covered in this book? Where does Chan send the reader for options backtesting?
   **A:** No — "I did not include options because those are quite complicated to backtest for someone new to algorithmic trading." He refers readers to Chan (2017), *Machine Trading*. [p.24 (xviii)]

8. **Q:** What share of equity trading volume does the preface attribute to quantitative/algorithmic trading, and on what source?
   **A:** "Over 80 percent," citing *The Economist* (October 5, 2019, "March of the Machines"). [p.21 (xv); p.25 (xix)]

9. **Q:** What is Chan's argument for becoming a $100,000 trader before a $100 million one, and which two managers does he cite as having started with their own money?
   **A:** It is "much more logical and sensible" to be profitable at small scale first; independent trading forces focus on simple profitable strategies, cheap order-entry infrastructure, and risk management (personal bankruptcy is possible). He cites Edward Thorp (Princeton-Newport Partners) and Jim Simons (Renaissance Technologies). [p.21–22 (xv–xvi)]

10. **Q:** List the printed page numbers of the eight sections of Chapter 7, "Special Topics."
    **A:** Mean-Reverting versus Momentum Strategies 134; Regime Change and Conditional Parameter Optimization 137; Stationarity and Cointegration 147; Factor Models 160; What Is Your Exit Strategy? 169; Seasonal Trading Strategies 174; High-Frequency Trading Strategies 186; Is it Better to Have a High-Leverage versus a High-Beta Portfolio? 188. [p.15 (ix)]

11. **Q:** What does the Chapter 6 appendix derive, and under what distributional assumption?
    **A:** "A Simple Derivation of the Kelly Formula when Return Distribution Is Gaussian" (printed p. 131). [p.15 (ix)]

12. **Q:** In what order does the book present the steps of setting up a quant trading business?
    **A:** Find a viable strategy (Ch. 2) → backtest it (Ch. 3) → set up business and technology infrastructure (Ch. 4) → build an automated execution system (Ch. 5) → manage money and risk (Ch. 6) → advanced concepts (Ch. 7) → conclusions on niche and growth (Ch. 8). [p.24 (xviii)]

13. **Q:** Which seven "pitfall" questions does Chapter 2 pose about a plausible strategy (from the contents)?
    **A:** How does it compare with a benchmark and how consistent are its returns; how deep and long is the drawdown; how will transaction costs affect it; does the data suffer from survivorship bias; how did performance change over the years; does it suffer from data-snooping bias; does it "fly under the radar" of institutional money managers. [p.13–14 (vii–viii)]

14. **Q:** What claim does the 2nd-edition preface make about the strategies from the 1st edition, and what evidence does it cite?
    **A:** That "many still work after all these years"; evidence is that the author and colleagues traded some live since 2009 and ran "true out-of-sample backtests" on others. No figures are given. [p.17–18 (xi–xii)]

15. **Q:** Which three languages carry code for every example in the 2nd edition, and which is the author's favorite?
    **A:** MATLAB, Python, and R; MATLAB is his favorite ("costs about as much as Microsoft Office"; Python and R are free). [p.19 (xiii); p.23 (xvii)]

## Source-integrity eval (for anyone re-running the distillation)

16. **Q:** How can you tell within one minute whether a copy of this book is the defective spam PDF?
    **A:** The defective copy has 220 pages, `pdfinfo` Creator "LibreOffice Writer 7.6.4.1" / Author "Benjamin Russell" / created 2024-12-17, opens with "Turn Your Study Notes Into Cash" and "Similar Ebooks" pages, and from PDF p. 28 on the pages render blank while the text layer is English/Hungarian word salad with zero hits for "Sharpe", "Kelly", or "backtest". A genuine copy has body text beginning at printed p. 1 (PDF p. ≈ 27–28). [p.1–4; p.28–220]

## Ch. 1 — The Whats, Whos, and Whys

17. **Q:** How does Chan define quantitative trading, and where does technical analysis fit?
    **A:** Trading strictly on algorithmic buy/sell decisions that have been backtested on history; technical analysis qualifies only when it can be fully encoded as rules. [p.1]

18. **Q:** What lesson does Chan draw from his own institutional years about model complexity?
    **A:** Sophisticated methods lost money; profitability came only with "the simplest but still quantitative strategies" — "Make everything as simple as possible. But not simpler." [p.2]

19. **Q:** Give the leverage figures he uses to argue that quant trading is scalable, and the caveat.
    **A:** Prop firms ≈ ×40 intraday on $50k; futures ×10+ (an ES contract margins ≈ $12,000 on ≈ $167,500 notional); but it is "not a get-rich-quick scheme" and overleverage is the danger. [p.5]

20. **Q:** What does he say happens when the trader manually overrides the system, and what was his own daily time budget once automated?
    **A:** The more one overrides, the worse the performance; his routine was ≈ 2 hours before the open and ½ hour at the close, later fully autonomous with alarms. [p.5–6]

21. **Q:** How long did his first independent strategy take from idea to live trading, on what capital, and how did month one go?
    **A:** About three months, on $100k; profitable in the first month. [p.8]

## Ch. 2 — Fishing for Ideas

22. **Q:** State the Sharpe-ratio rules of thumb Chan gives for judging a strategy.
    **A:** Sharpe < 1 is not suitable as a stand-alone strategy; a strategy profitable almost every month has Sharpe > 2; almost every day, > 3. [p.23]

23. **Q:** Why is "a higher return beats a higher Sharpe" wrong, in his SAC anecdote?
    **A:** Because leverage converts Sharpe into return: the higher-Sharpe strategy can be levered to exceed the higher-return one at equal risk; long-run growth comes from the highest-Sharpe strategy given leverage, not from raw return or buy-and-hold. [p.19, 21]

24. **Q:** Give his transaction-cost base rates and the ES Bollinger example.
    **A:** ≈ 5 bp per one-way trade on S&P 500 stocks, ≈ 1 bp on ES; a 5-minute Bollinger-band mean-reversion strategy on ES has Sharpe ≈ 3 before and ≈ −3 after a 1 bp cost. [p.25–26]

25. **Q:** Why does he say more history is not automatically better, and what does he recommend judging on?
    **A:** Financial series are non-stationary: competition, tighter spreads, survivorship inflating early years, and regime shifts (decimalization, the short-sale rule, the subprime crisis) make old backtests unrealistic; judge on the most recent few years. [p.27]

26. **Q:** Under what three conditions does he think AI/ML can work in trading, and what is the "private target"?
    **A:** Non-reflexive targets (earnings/NFP surprises), carefully engineered point-in-time features, and private targets — predicting whether *your own* signal will be profitable ("metalabeling") rather than the market's return. [p.29]

## Ch. 3 — Backtesting

27. **Q:** Reproduce the minimum backtest length table and say what else it applies to.
    **A:** For 95% confidence that the true Sharpe ≥ 0: backtest Sharpe 1 needs 681 observations (2.71 years daily); backtest Sharpe ≥ 2 needs 174 (0.69 years). For true Sharpe ≥ 1: backtest Sharpe ≥ 1.5 and 2,739 observations (10.87 years). The same numbers set the minimum out-of-sample test set and the minimum paper-trading length (Bailey & López de Prado 2012). [p.60–61]

28. **Q:** What is his parameter-count rule of thumb, and which non-parameter choices also snoop?
    **A:** No more than five parameters (thresholds, holding period, lookbacks all count); qualitative choices made by repeated backtesting — open vs close, overnight or not, cap tier — snoop too, which the Deflated Sharpe Ratio discounts. [p.60]

29. **Q:** Describe the look-ahead test in Example 3.6.
    **A:** Save the positions; truncate the last 60 days (`cutoff = 60`), rerun, and compare — if any earlier position changes, "Program has look-forward-bias!" The GLD–GDX program passed. [p.70–71]

30. **Q:** What is the rule for adding or removing conditions, and what follows once the parameter set is minimal?
    **A:** Remove conditions and parameters one at a time and keep only those whose removal hurts the *test* set; never add conditions or adjust parameters to improve the test set (that makes it a training set). Then, if small perturbations leave the out-of-sample result intact, divide capital across neighbouring parameter values so live performance tracks the backtest. [p.71–72]

31. **Q:** What happened to the Khandani–Lo one-day reversal on the S&P 500 in 2006 before and after costs, and what refinement rescued it?
    **A:** Sharpe 0.25 before costs (vs 4.47 claimed, which came from small/micro caps), −3.19 after 5 bp one-way costs; executing at the open instead of the close made both pre- and post-cost Sharpe "very positive" (Example 3.8). [p.72–78]

## Ch. 4 — Setting Up Your Business

32. **Q:** Why does Box 4.1 recommend incorporating before trading, and which event does it cite?
    **A:** A retail account carries unlimited personal liability — brokers demand the negative equity after a levered blow-up, as they did after the January 2015 Swiss-franc unpeg; an LLC or S-corp limits the loss to the deposit. [p.82–83]

33. **Q:** Rank the broker-selection criteria as Chan gives them.
    **A:** Total transaction cost (execution speed and dark-pool access can outweigh commissions), product range (futures, FX), an API ("without an API, high-frequency quantitative trading is impossible"), a paper-trading account and replay simulator, and — for prop firms — financial strength, broker-dealer registration and FINRA BrokerCheck disclosures. [p.85–86]

34. **Q:** What execution-price evidence does he give for choosing a more expensive broker?
    **A:** Goldman's REDIPlus/Sigma X routing improved his fills by "more than a few cents per share" over Interactive Brokers market orders — enough to offset the higher commission (IB has since added routing options). [p.85]

35. **Q:** What does the starting infrastructure cost, and what is the upgrade path?
    **A:** A PC, high-speed internet and a UPS — at most a couple of thousand dollars and ≈ $100/month; later a VPS with direct broker connectivity (a few hundred dollars a month) for latency and resilience to household outages. [p.88]

36. **Q:** What is his view on newsfeeds and TV, and which study does he cite?
    **A:** A TV tuned to CNBC/CNN is unnecessary *as long as* you subscribe to a professional real-time newsfeed (Thomson Reuters/Dow Jones plans from $100–200 a month; Bloomberg > $2,000); and more information is not more profit — Mauboussin's cited study found horse-racing handicappers less accurate when given more information. [p.88]

## Ch. 5 — Execution Systems

37. **Q:** What is the one advantage of a semiautomated system over a fully automated one, and the example given?
    **A:** The ability to sanity-check orders before they go to the broker — Knight Capital's $440 million software error on 1 August 2012. [p.98]

38. **Q:** State the three transaction-cost rules for order sizing.
    **A:** Avoid stocks under $5; keep each order ≤ 1% of average daily volume (a S&P 600 name with 30,000 ADV allows 300 shares); scale capital by the fourth root of market cap so the largest/smallest weight ratio is ≈ 10 rather than 10,000. [p.101–102]

39. **Q:** How is paper trading used to find bugs, and why is data-snooping usually discovered later?
    **A:** Compare the ATS's paper trades and P&L with the backtest's theoretical trades on the same dates — differences not explained by costs and expected delay are bugs. Snooping needs a month or more of honest out-of-sample attention, which traders stop giving to a paper account, so it is usually discovered only after trading small live capital. [p.103–104]

40. **Q:** Give the ordered divergence checklist and the diagnostic for data-snooping.
    **A:** Bugs; ATS trades ≠ backtest trades; costs higher than modeled; illiquid names; then data-snooping and regime shift. Diagnostic: strip rules and parameters — if the backtest collapses the bias was real and the strategy should be dropped; if it holds, the live shortfall may be bad luck. [p.104–105]

41. **Q:** Name the two regulatory regime shifts and the borrowing constraint that inflate historical backtests.
    **A:** Decimalization (9 April 2001) removed the frictions stat-arb profits came from; the plus-tick short-sale rule (eliminated June 2007, replaced by Rule 201 in February 2010) means pre-2007 and post-2009 short-side backtests overstate what was fillable; hard-to-borrow stocks make historical shorts unavailable. [p.105–106]

## Ch. 6 — Money and Risk Management

42. **Q:** Write the Kelly formulas for one strategy and for a portfolio of strategies, with the growth rate at the optimum.
    **A:** f* = m/s² (m = mean one-period simple excess return, s = its standard deviation); F* = C⁻¹M for n strategies (C = covariance matrix, M = mean-excess-return vector); growth g(f) = r + f·m − s²f²/2, and at the optimum g = r + S²/2 with S the Sharpe ratio (portfolio: g = r + FᵀCF/2, S = √(FᵀCF)). Kelly f is time-scale independent. [p.110–113, 131–132]

43. **Q:** Work Example 6.2 (SPY) and explain the rebalancing consequence.
    **A:** Mean 11.23%, s.d. 16.91%, r = 4% → excess 7.231%, Sharpe 0.4275, f* = 2.528, levered g = 13.14% (unlevered 9.8%). On $100k buy $252,800 of SPY; after a −10% day equity is $74,720 and the book must be cut to 2.528 × 74,720 = $188,892 at once — Kelly sells into losses. [p.113, 119]

44. **Q:** What lookback and update frequency does he recommend for re-estimating F*, and why?
    **A:** Recompute the allocation at least daily; re-estimate the trailing mean and s.d. over ≈ six months for ~1-day holding periods, so a strategy that stops working has its leverage driven to zero gradually — the systematic alternative to abruptly shutting a model. [p.119, 124]

45. **Q:** State the fractional-Kelly rule and the worst-loss cap, with the SPY numbers.
    **A:** Trade half-Kelly because of parameter uncertainty and fat tails; then leverage = min(half-Kelly, maximum tolerable one-period equity drawdown ÷ worst historical one-period loss). SPY: Black Monday −20.47% against a 20% tolerance caps leverage ≈ 1, below half-Kelly's 1.26 — "even half-Kelly leverage would not be conservative enough to survive Black Monday." [p.111, 122]

46. **Q:** Why does Box 6.1 say loss aversion is rational, and what is the general rule?
    **A:** Kahneman's coin (lose $100 / win $110) played repeatedly with proportional stakes on $1,000 has per-round mean 0.005 and s.d. 0.105, so the compounded growth rate is ≈ −0.0005125 per round — refusing is correct. Evaluate repeated risks by the time average, not the ensemble average (Peters & Gell-Mann 2016). [p.127]

47. **Q:** When does a stop loss help and when does it hurt, and what diagnostic separates the two?
    **A:** It helps only in a momentum regime (prices will get worse within the trade's life) and hurts in a mean-reverting one (you exit at the worst point, and in a gap it merely realizes the loss). News- or fundamentals-driven moves are momentum; drastic moves without news are liquidity events that revert. [p.123]

## Ch. 7 — Special Topics

48. **Q:** Which two backtest defects inflate mean-reversion strategies specifically, and how does competition affect each strategy type?
    **A:** Bad price quotes (buy the fictitious low, sell the correct next print) and survivorship bias (acquired names would have been shorted, bankrupt ones bought). Competition drives mean-reversion returns to zero and turns residual signals into non-reverting fundamental moves; it shortens the horizon of momentum so late entries lose. [p.135, 137]

49. **Q:** Describe Conditional Parameter Optimization: inputs, label, decision, and the Example 7.1 result.
    **A:** Train a supervised model (random forest / gradient boosting) on rows of (market-condition features, trading-parameter values) with label = the strategy's next-day return; live, feed today's features with every parameter combination and adopt the one with the highest predicted return. GLD on the GLD–GDX spread, 1-minute bars 2006–2020, 5×10×8 grid (400 rows/day), 115 features: three-year out-of-sample cumulative return 73% unconditional vs 83% conditional. [p.138–146]

50. **Q:** What is the difference between cointegration and correlation, and which example shows each?
    **A:** Correlation concerns short-term co-movement of returns; cointegration concerns the long-term boundedness of the price spread. KO–PEP: daily-return correlation 0.485 (p = 0) but not cointegrated (t = −2.14 vs −3.04); the artificial stocks A and B of Figure 7.4 are cointegrated (the spread always returns to ≈ $1) although B "doesn't move in any correlated fashion with stock A." [p.151–157]

51. **Q:** How is the holding period for a mean-reverting trade estimated, and what did GLD–GDX give?
    **A:** Fit dz = θ(z − μ)dt + dW by regressing the daily change in the spread on the lagged spread; half-life = ln 2/θ, estimated from the whole series rather than the few trades. θ = −0.088/day → 7.84 days (prose: "about 10 days"). The mean μ doubles as the target price. [p.170–173]

52. **Q:** Why can a reversal model "never recommend a stop loss," and what is the momentum-model equivalent of a stop?
    **A:** Re-running a reversal model on a losing position produces the same signal, stronger — so its exits are holding period, target or profit cap. A momentum model re-run gives the opposite signal when momentum has changed, so exiting on the latest entry signal is a principled stop without an extra parameter. [p.173–174]

53. **Q:** Which seasonal trades survived out of sample and which did not?
    **A:** Survived: RB gasoline — buy May at the 13 April close, sell at the 25 April close, 19 of 21 years to 2015 (9 out of sample); NG natural gas — buy June at the 25 February close, exit 15 April, 13–14 years but weaker out of sample. Did not: the S&P 600 January effect (−2.4%, −0.7%, +8.8% in 2006–08) and Heston–Sadka year-on-year seasonality (> 13%/yr before 2002 per the paper; −1.3%/yr, Sharpe −0.12 on his S&P 500 file to November 2007, worse over the last five years). [p.175–186]

54. **Q:** Why should one lever a low-beta portfolio rather than hold a high-beta one?
    **A:** Growth at Kelly leverage is proportional to Sharpe², not to return; low-beta portfolios have lower risk and higher Sharpe (the market chronically underprices high beta; Qian's 23/77 at 1.8× vs 60/40). Caveat: fat tails make heavy leverage on nominally low-beta names dangerous. [p.188–189]

## Ch. 8 — Conclusion

55. **Q:** What is "the key to the central mystery" of why independent traders survive when large funds fail?
    **A:** Capacity: profitable low-capacity strategies act as market makers, providing short-term liquidity and taking quick profits, whereas billions must demand liquidity, hold long and absorb regime shifts. [p.194]

56. **Q:** List the other reasons he gives for institutional underperformance.
    **A:** Competition lowers returns and pressures overleverage; complexity invites data-snooping; similar positions cause contagion; management constraints (no long-only, no futures, sector neutrality) each lower the optimum; managers scale up and shut down too fast; other-people's-money asymmetry drives hidden risk (Kerviel, $7.1B). [p.194–196]

57. **Q:** What is the growth path once Kelly has saturated a strategy's capacity?
    **A:** Add strategies (higher-frequency ones need infrastructure and tick data; longer-hold ones need fundamental data and raise capacity), add markets, collaborate, hire consultants or a trader, automate further, use sub-advisors, then take investors or a profit-share seat. [p.197]

58. **Q:** What does he say about alpha decay and the frequency of regime upheavals?
    **A:** Strategies lose potency as more traders catch on, so ongoing research must supply replacements; major upheavals every decade or so cause sudden deaths of some strategies. [p.198]

59. **Q:** What effect did adding sub-advisors have at the author's fund?
    **A:** It "greatly improved the consistency of our returns." [p.197]
