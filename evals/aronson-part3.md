# Evals — Aronson, *Evidence-Based Technical Analysis* (2007), part 3 (ch. 7 second half, ch. 8, ch. 9, appendix)
Source notes: `domains/backtesting-and-validation/books/aronson-part3-ch07-09.md` · paged text `/tmp/books/aronson/part3.txt` · [p.N] = PDF page index (printed page in parentheses). Format: question → expected answer → citation. A pass requires the exact numbers where numbers are given.

## Ch. 7 — Theories of Nonrandom Price Motion (behavioral finance; risk premia)

1. **Q:** What are the two foundational pillars of behavioral finance in Aronson's account, and what does each contribute to predicting inefficiencies?
   **A:** (1) Limits of arbitrage — arbitrage is capital-constrained and risky (no perfect substitutes, noise traders), so mispricings persist; this predicts *that* inefficiencies occur. (2) Limits of human rationality — systematic judgment errors predict *which* departure (under- vs overreaction) occurs in given circumstances. [p.372–373 (356–357)]

2. **Q:** Which cognitive bias does Aronson link to price *trends* and which to price *reversals*, and via what mechanism?
   **A:** Conservatism bias (and anchoring) → underreaction to news → prices drift gradually toward value = trend. Overconfidence/optimism (and the crime of small numbers) → overreaction → overextended prices revert = reversal. [p.374 (358), p.376–377 (360–361)]

3. **Q:** In the Hong–Stein model, how does Aronson describe a trend from the perspective of TA signals, and what causes the eventual reversal?
   **A:** A trend is "a cascade of progressively less sensitive trend-following signals being triggered" (e.g., a very short-term MA crossover, then a medium-term one) as momentum traders react to price and news-watchers ignore price; momentum traders cannot judge how far the news has diffused, so prices overshoot fundamentals and reverse. [p.392–393 (376–377)]

4. **Q:** State the Kestner comparison Aronson cites: systems, universes, period, and the two Sharpe ratios.
   **A:** Five trend-following systems (channel breakout, dual-MA crossover, two momentum versions, MACD vs signal) on 29 commodity futures in 8 sectors vs 31 large-cap stocks in 9 sectors plus 3 stock indices (S&P 500, NASDAQ 100, Russell 2000), 1990-01-01 to 2001-12-31; average Sharpe 0.604 in futures vs 0.046 in stocks. [p.399–400 (383–384); note 106 p.523]

5. **Q:** Describe Cooper's liquidity-premium result: the pattern, the validation method, the universe/period, and the returns.
   **A:** Stocks that declined sharply over the prior two weeks on *declining* volume tend to rise the following week; validated with a walk-forward out-of-sample simulation of long/short portfolios from 300 large-cap stocks over 1978–1993; 44.95% annualized vs 17.91% for buy-and-hold. [p.400–401 (384–385)]

6. **Q:** Under what single condition does market efficiency *necessarily* imply random (unpredictable) prices, and why does Aronson call it implausible?
   **A:** Only when all investors have the same attitude toward risk; implausible because risk attitudes are obviously diverse (too many or too few test pilots, skydivers), and diverse attitudes create risk-transfer trades that pay a premium via systematic price movement. [p.394–395 (378–379)]

7. **Q:** What is the MLM index rule and what is it meant to measure?
   **A:** At each month-end, compare each of 25 futures markets' nearby contract price to its 12-month moving average; hold long the next month if above, short if below. It benchmarks the risk premium earnable by a skill-free trend follower in commodities. [p.398 (382); markets in note 100 p.523]

## Ch. 8 — Case Study of Rule Data Mining for the S&P 500

8. **Q:** Give the case study's rule count, sample period, target series, performance statistic, and significance level.
   **A:** 6,402 rules; November 1, 1980 through July 1, 2005; S&P 500 Index (daily); mean annualized return on *detrended* S&P 500 data; α = 0.05. [p.405 (389), p.409–410 (393–394)]

9. **Q:** How is detrending performed and what bias does it remove?
   **A:** Subtract the S&P 500's average daily price change over the back-test period from each day's change so the series has zero mean change; it removes the benefit/penalty a rule with a long- or short-position bias would earn from the market's net trend, which has nothing to do with predictive power. Appendix proof: Corrected = Σ_long(R_i − E_raw) − Σ_short(R_i − E_raw). [p.407–408 (391–392); p.491–492 (475–476)]

10. **Q:** List the three rule themes, the operator each uses, and the exact rule counts that sum to 6,402.
    **A:** Trend rules via the channel-breakout operator: 39 series × 11 look-backs = 429 traditional + 429 inverse = 858. Extreme/transition rules via channel normalization of a 4-day LWMA: 12 types × 39 series × 2 threshold displacements × 3 look-backs = 2,808. Divergence rules via double channel normalization: 12 types × 38 companions × 2 × 3 = 2,736. Total 6,402. [p.436 (420), p.445 (429), p.455 (439)]

11. **Q:** What were the 11 channel-breakout look-back spans and how were they chosen? What were the E-rule threshold displacements and CN look-backs?
    **A:** 3, 5, 8, 12, 18, 27, 41, 61, 91, 137, 205 days, separated by a factor of ≈ 1.5. E rules: displacements 10 and 20 from 50 (thresholds 60/40 and 70/30); CN look-backs 15, 30, 60 days; "chosen without optimization on the basis of intuition." [p.414 (398), p.436 (420), p.445 (429)]

12. **Q:** Write the channel-normalization formula and the double-normalized divergence indicator, with the outer look-back rule.
    **A:** CN_t = (S_t − S_min,n)/(S_max,n − S_min,n) × 100, where S_min,n/S_max,n are the min/max over the last n days. Divergence = CN{ CN(companion, n) − CN(S&P 500, n), 10n } — the outer normalization uses 10× the inner look-back (60 → 600 days) so all 38 pairs share a comparable 0–100 range. [p.418 (402), p.453–454 (437–438)]

13. **Q:** Why was double channel normalization needed, and what limitation of the divergence indicator remained?
    **A:** Companion series differ in co-movement with the S&P, so the raw difference CN(comp) − CN(SPX) has pair-specific fluctuation ranges and a single threshold could not serve all pairs. Remaining limitation: negatively correlated pairs register zero (apparent "in phase") when their normalized values cross; cointegration/error-correction would fix this but was not used. [p.450–454 (434–438)]

14. **Q:** What execution assumption and what "data snooping" precaution did the study take, and why couldn't Zweig's double 9:1 rule be included?
    **A:** Entries/exits at the open of the day following a signal; no series with reporting lags or revisions. No rule from prior research was included; Zweig's rule (ratio threshold 9, 2 instances, within 3 months) cannot be scored because the number of parameter combinations he searched is unknown. [p.406 (390), p.464–465 (448–449)]

15. **Q:** What is the lag of a simple moving average and of a linearly weighted moving average of span n, and what smoothing filter did the E rules use?
    **A:** SMA lag = (n − 1)/2 (11-day → 5 days); LWMA lag = (n − 1)/3 (10-day → 3 days vs 4.5). E rules smoothed every input with a 4-day LWMA: (4P_t + 3P_{t−1} + 2P_{t−2} + P_{t−3})/10. [p.415–417 (399–401)]

## Ch. 9 — Case-Study Results and the Future of TA

16. **Q:** Name the best rule, define it, and give its return and its bias-corrected p-values.
    **A:** E-12-28-10-30: type 12 on input 28 (10-day MA of the up/down-volume ratio), thresholds 60/40, 30-day CN — short while the indicator is above the upper threshold, long at all other times. Mean annualized return 10.25% on detrended data; White's Reality Check p = 0.8164; Monte-Carlo permutation p = 0.8194. [p.457–458 (441–442); note 1 p.527]

17. **Q:** Where were the max-of-6,402 sampling distributions centered, what return would have been needed for significance, and how many rules would a naive test have passed?
    **A:** Centered at approximately 11% annualized (1,999 bootstrap replications); > 15% needed for p < 0.05 and > 17% for p < 0.001; an ordinary single-rule test gives the best rule p ≈ 0.0005 and would have passed about 320 of the 6,402 rules at 0.05 — exactly the chance expectation. [p.458–460 (442–444)]

18. **Q:** Why does Aronson say the test was overly conservative (note 2)?
    **A:** Half the 6,402 rules were inverse rules, guaranteeing half the pool had negative returns and could not compete; the test behaved as if twice as many true competitors existed, lowering both the Type-I error rate and the power. Inverse rules were kept because it was unknown whether the traditional TA interpretation was correct. [p.527–528 (511–512)]

19. **Q:** Summarize Hsu & Kuan (2005) as Aronson reports it.
    **A:** 39,832 simple and complex rules on the Dow Jones, S&P 500, NASDAQ and Russell 2000, 1990–2002, with WRC significance; 3,180 (8%) were complex, but 188 of the 229 significant rules (82%) were complex; no rule, simple or complex, was significant on the DJIA or the S&P 500 — only on NASDAQ and Russell 2000. [p.466–467 (450–451)]

20. **Q:** Describe the three-segment complexity-search procedure and the role of each segment.
    **A:** Inner loop finds best parameters at a fixed complexity on the training set; outer loop raises complexity, re-fits, and scores on the test set; stop when test-set performance peaks and declines (overfit boundary); because repeated visits bias the test set, the chosen rule is scored once on the untouched validation set for an unbiased estimate; the tripart window then slides forward (walk-forward). Example: 2-MA crossover, 100 parameter tests → best rule returns 30%/yr on the training set and 15%/yr on the test set; adding an RSI neutral filter (4 params) → 50%/yr train and 20%/yr test, so complexity is raised again. (Returns, not split proportions — the book gives no train/test/validation percentages.) [p.473–477 (457–461)]

21. **Q:** Give three quantitative expert-vs-model results Aronson cites.
    **A:** Any three of: Camerer/Russo–Schoemaker nine fields — model r = 0.64 vs expert 0.33 (3.76× the information); Goldberg 1968 — model 70% vs experts 52–67%; 1983 violence study with 19 inputs — experts 0.12 (best 0.36) vs model 0.82; Grove & Meehl 1996 — 136 studies, model ≥ expert in 96%; Hulbert — < 10% of 57 newsletters beat the Wilshire 5000, Aug 1987–Aug 1998; Cowles — Hamilton 50% wrong 1902–1929. [p.478–484 (462–468)]

22. **Q:** What does Aronson say is the proper role of the TA expert in the human–computer partnership, and what constraint limits the computer?
    **A:** Propose an information-rich set of candidate inputs (indicator design/preprocessing) and specify the target variable; the computer disposes of weak inputs and combines the rest configurally. The computer is limited by the curse of dimensionality: if 100 observations suffice at 2 dimensions, 1,000 are needed at 3 and 10,000 at 4. [p.481 (465), p.487–489 (471–473)]

23. **Q:** Which extension does Aronson propose for extreme-value indicators and why?
    **A:** Ehlers's Fisher transform of channel-normalized data, because CN's frequency distribution makes extreme values *more* likely than mid-range values — undesirable for an indicator meant to detect rare extremes; the transformed indicator is claimed near-normal, but Ehlers offers no data. [p.468 (452)]

## Mapping questions (book ↔ our KB)

24. **Q:** Which Simpler rule types in `ATLAS.md` fall inside Aronson's tested universe, and what happened to them?
    **A:** Layup Channel% (CN of close over 21/252 days; breakout buys ≥ 90) → CBO trend rules and E type-6 rules; Darvas/HOLB breakouts → CBO; HiLo/RAF/TM 70/30-style extreme states → E rules at 60/40 and 70/30; breadth/volume and cross-index divergences → D rules. On SPX 1980–2005 none of 6,402 survived WRC/MCP; in the in-sample top 100, no SPX price breakout appeared and fade-type E rules on breadth/volume dominated. Not in the universe: BB/KC compression, multi-timeframe stacks, ATR trails, intraday, single stocks, options. [notes §Ch.9, synthesis; p.457–463]

25. **Q:** A Simpler course reports a rule with 82% wins over 33 trades and no benchmark. What is Aronson's minimum standard before that number means anything?
    **A:** Compare against a benchmark — at minimum a rule with no predictive power on detrended (position-bias-corrected) data — with a significance test that accounts for the number of rules examined to find it (WRC/MCP), executed at the next open; absolute performance levels are "uninformative." [p.464 (448), p.465 (449)]
