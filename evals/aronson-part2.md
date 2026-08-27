# Evals — Aronson, *Evidence-Based Technical Analysis* (2007), part 2 (ch. 4 remainder, ch. 5, ch. 6, ch. 7 opening)
Source notes: `domains/backtesting-and-validation/books/aronson-part2-ch04-06.md`. Page tags are PDF page indices from `/tmp/books/aronson/part2.txt` (printed page = index − 16). Format: question → answer → [p.N].

## Ch. 4 — Statistical Analysis (remainder)

1. In the box-of-beads experiment (50 samples of 20 beads), how often did f-g = 0.60 occur, and what relative frequency did the book assign to f-g ≥ 0.65? → 0.60 occurred 10 times (relative frequency 0.20); f-g ≥ 0.65 had relative frequency 0.10 + 0.06 + 0.02 + 0.02 = 0.20. → [p.195, 198]

2. What does Aronson mean by the "immediate practical future," and why does he need it? → A finite future period over which it is reasonable to expect a useful rule's profitability to persist despite nonstationary markets; it defines the population (all conceivable daily rule returns over that period) — "unless one is willing to assume some persistence in predictive power, all forms of TA are pointless." → [p.202–203]

3. State the classical relationship between sample size and the width of the sampling distribution of the mean, with the book's numbers. → The standard error is inversely proportional to √n: increasing n by a factor of 10 cuts the width by 3.16; with population σ = 100, SE = 31.62 at n = 10 and 10 at n = 100. → [p.226]

4. Which performance statistic does the book use, and why does it avoid Sharpe ratio, profit factor, and return/Ulcer Index? → Annualized average daily return on detrended (zero-centered) market data; ratio statistics have elongated right tails, so the mean's sampling-distribution methods are of limited value for them (mitigated by taking the log of the ratio). → [p.204, 222]

5. Why does Aronson reject the classical (Fisher/Neyman) derivation of the sampling distribution for rule testing? → It assumes the sampling distribution is normal; "If this proves not to be so, the conclusions reached will be inaccurate," so he uses computer-intensive resampling (bootstrap, Monte Carlo permutation) instead. → [p.231]

## Ch. 5 — Hypothesis Tests and Confidence Intervals

6. Why is the null hypothesis, not the alternative, the target of the test? → H_A ("return > 0") makes infinitely many claims and would need infinite tests; H₀ ("return ≤ 0") reduces to the single claim "return = 0," because refuting the most favorable value refutes all lesser ones. → [p.239–240]

7. List the ten steps of the single-rule bootstrap (White's Reality Check form) and the two features the bootstrap theorem requires. → (1) mean daily return; (2) zero-center by subtracting it; (3) bucket; (4) draw one at random; (5) replace and stir; (6) repeat N−1 times → resample of N; (7) mean of the resample; (8) repeat 5,000 times; (9) form the distribution; (10) p = fraction of resampled means ≥ observed mean. Requirements: sampling with replacement and each resample of exactly the original N observations. → [p.253–254, 257]

8. How does the Monte Carlo permutation method's null hypothesis differ from the bootstrap's, and what data does each need? → Bootstrap H₀: the population of rule returns has expected value ≤ 0 (needs the rule's daily returns). MCP H₀: the rule's +1/−1 outputs are randomly paired with future market changes (needs the output series and the market's detrended one-day-forward changes, paired without replacement). MCP cannot produce confidence intervals. → [p.251, 256, 264–266]

9. Give the TT-4-91 results: rule definition, sample, return, bootstrap p-value, 80% CI. → 91-day channel breakout on the Dow Jones Transportation Index (input series 4) signalling S&P 500 longs/shorts, Nov 1980–Jun 2005, 6,800 observations; +4.84%/yr on detrended data; 5,000 resamples give p = 0.0692 ("possibly significant"; MCP almost identical); 80% CI +0.62% to +9.06%. → [p.257–259, 269]

10. How is a bootstrap percentile confidence interval cut, and when can a test and a CI disagree? → Remove the top and bottom x% of the ranked resampled means, x = (100 − CI)/2 (90% CI on 5,000 resamples: drop 250 each side; 99%: 25 each side). Test and CI can conflict when the sampling distribution is skewed (test uses the right tail, CI the left); the CLT keeps the mean's distribution symmetric for large N. → [p.266–268]

## Ch. 6 — Data-Mining Bias

11. Define the data-mining bias exactly, and state why any particular mined result cannot be called biased. → The expected (long-run average over many mining ventures) difference between the observed performance of the best rule and its expected performance; statistical statements hold over many instances, so an individual result may or may not be inflated. → [p.272, 288]

12. Aronson lists explanations for out-of-sample deterioration; which does he reject and why, and what is his account? → Rejects pure random variation (OOS would then be better as often as worse), "market dynamics changed at go-live" (fiendishly coincidental), and "too many traders adopted it" (implausible for any one rule). His account: randomness plus the selection logic of picking the best — a fall from an unrealistic expectation, not a real decline. → [p.278–280, 288]

13. Name the five factors that determine the magnitude of the data-mining bias and the direction of each. → (1) number of rules back-tested (more → larger); (2) number of observations used to compute the performance statistic (more → smaller; "may be the most important"); (3) correlation among rule returns (lower → larger); (4) presence of positive outlier returns (present → larger, diluted by observations); (5) variation in expected returns among rules (lower → larger). → [p.304, 315]

14. Give the equal-merit ATR results for best-of-2, 10, 50, 400 on 24-month histories, and the functional shape. → Bias +8.5%, +22%, +33%, +48% per year respectively; nearly linear in log₁₀ of the number of rules. → [p.311–313]

15. How much does sample size change the bias for the best of 1,024 ATRs, and at what sample size do best-of-10 and best-of-100 become nearly the same? → ≈ 84%/yr with 10 months of data vs < 12% with 1,000 months; at ≈ 600 monthly observations the difference between best-of-10 and best-of-100 "becomes tiny." → [p.314, 317]

16. What did the variable-merit experiments show about whether data mining works? → With 2 months per rule the expected return of the selected rule stays at the universe average +1.4%/yr regardless of how many rules are tested (no better than random pick); with 100 or 1,000 months it rises — best-of-256 on 1,000 months has expected return ≈ +10%/yr; bias with 2 / 100 / 1,000 months for best-of-256 is > 200% / ≈ 18% / < 3% per year; with 100 months the bias stabilizes after ≈ 30 rules. → [p.325–330]

17. Write the Markowitz–Xu correction and define each term. → H′ = R + B(H − R): H′ = bias-adjusted expected return of the best rule, R = average return of all rules tested, H = observed performance of the best rule, B ∈ [0, 1] shrinkage factor (from dispersion of daily returns around the grand mean, dispersion of rule means, number of rules, number of intervals); "best used as a rough guideline." → [p.339–340]

18. Walk through White's Reality Check for the best of N rules, including the zero-centering rule. → Number the dates; sample dates with replacement, exactly history-length times (e.g. 5,3,5,5,7,2,5,8,1,2); build each rule's pseudo-track record from the same dates; subtract each rule's own mean daily return from its returns (1% from R₁, 2% from R₂); average each rule's adjusted returns; keep the maximum; repeat ≥ 500 times; the p-value is the fraction of maxima exceeding the best rule's observed mean. Requires the interval returns of every rule tested. → [p.341–343]

19. In the data-mining Monte Carlo permutation, why must the same date-pairing be used for all rules, and why is no re-centering needed? → The shared permutation preserves the correlation structure among rules (factor 3); the MC distribution's mean is by construction the return of a useless rule in that venture, so p-values are read directly from it. It cannot yield confidence intervals. → [p.343–344]

20. What is Hansen's criticism of WRC/MCP, what did Masters' simulations find, and what does Romano–Wolf add? → Power is lost (more Type II error) when the universe contains rules worse than the benchmark (e.g. inverse rules — about half of Part Two's); Masters found the concern justified only when a negative-ER rule has extremely large variance, otherwise both methods are reasonably resistant; Romano–Wolf's modification enhances the power of WRC and appears to enhance MCP and was used in Part Two. The book gives no SPA or Romano–Wolf algorithm. → [p.345–346]

## Ch. 7 (opening) — Theories of Nonrandom Price Motion

21. Why does Aronson say popular TA's cornerstone premise is self-contradictory? → If price already reflected all information, a pattern's predictive implication would already be in the price, so price could carry no predictive information; the premise is also the EMH's own. → [p.349]

22. What is the Taleb no-skill manager calculation? → With P(beat market) = 0.5 and 10,000 managers, after five years ≈ 312 will have beaten the market five years in a row. → [p.353]

23. Describe the Casino Night game and its Kelly numbers. → Fair coin, win pays twice the bet, loss costs the bet, 75 flips; Kelly-optimal fraction 0.25; betting 0.58 of capital per flip is likely to lose everything despite positive expectancy. → [p.363–364]

24. What is the cross-sectional decile method used in predictability studies? → Rank all stocks on an indicator at a date, form 10 equal-count portfolios, hold long portfolio 1 and short portfolio 10 for one period (one month on monthly data), repeat over many months; predictive power = average return of portfolio 1 minus portfolio 10. → [p.366–367]

25. Cite the momentum evidence the book gives against weak-form EMH with magnitudes. → Jegadeesh–Titman: 6–12-month momentum, top-minus-bottom decile held 6 months ≈ 10%/yr; De Bondt–Thaler: 3–5-year losers minus winners ≈ 8%/yr over the next 3 years, not explained by risk; 52-week-high proximity gives larger, non-reversing momentum (anchoring); adding volume raises momentum returns by 2–7%/yr. → [p.368–369]
