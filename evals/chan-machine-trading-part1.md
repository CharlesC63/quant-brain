# Evals — Chan, *Machine Trading* (Wiley, 2017), part 1: front matter, Ch. 1–4, Ch. 5 to PDF p.168
Notes: `domains/strategy-design/books/chan-machine-trading-part1-ch01-04.md` · source `/tmp/books/chan-machine-trading/pages.txt` · page tags **[p.N (printed)]** with N = PDF page index of the paged text and printed page = N − 16 in the body (roman numerals in the front matter). Questions are answerable only from the book and carry its exact numbers.

## Preface

1. **Q:** Where does the book's software live, and what are the userid and password?
   **A:** epchan.com/book3; the userid and password are both `calmar` (embedded in Box 1.1). Some data used in the examples are under licensing restrictions and are not downloadable. [p.13 (xi); p.32 (16)]

2. **Q:** What does Chan say about the trading strategies presented in the book as "shrink-wrapped products"?
   **A:** They must not be treated as ready to deploy; "nobody should trade someone else's strategies without a thorough, independent backtest," and "Most, if not all, the strategies I describe contain hidden biases in one way or another, waiting for you to unearth and eliminate." [p.12 (x)]

## Ch. 1 — The Basics of Algorithmic Trading

1. **Q:** Which two vendors does Chan name for *daily options data*, what property do both share, and why does he say the closing bid–ask quote matters?
   **A:** ORATS.com and ivolatility.com; "Both offerings are survivorship-bias-free" (OptionMetrics via WRDS is the institutional alternative). They include the bid–ask at the close because OTM or long-tenor options trade infrequently, so "the last trade price of the day may be very different from the bid-ask quotes at the close, and is not indicative of the price we can actually trade at or near the close." They also carry Greeks, implied volatilities and an interpolated IV surface. [p.20 (4)]

2. **Q:** Name the five performance metrics Chan wants from a backtest, define the Calmar ratio exactly as he does, and state his minimum.
   **A:** CAGR, Sharpe ratio, Calmar ratio, maximum drawdown, maximum drawdown duration. Calmar = CAGR ÷ |maximum drawdown over the most recent three years| (MAR uses the whole history and so grows with backtest length). "I prefer to trade strategies that have a backtest Calmar ratio of at least 1." [p.28–30 (12–14)]

3. **Q:** In the Kelly example, what daily mean and standard deviation of excess returns are assumed, what leverage does Kelly recommend, and what single day would have wiped out that leverage?
   **A:** Mean ≈ 0.05 %, s.d. ≈ 1 % (close to SPY minus the risk-free rate) → Kelly leverage 5; a −20 % day, "close to the actual return of SPY on Black Monday, October 19, 1987," wipes out a 5× long SPY book. His practical rule: lower leverage until the backtest maximum drawdown over a period including several financial crises is comfortable. [p.29 (13)]

4. **Q:** What is equation 1.1, and what three quantities converge in Table 1.2 as N grows from 100 to 1,000,000?
   **A:** μ ≈ m − s²/2, μ = mean log return, m = mean net return, s = s.d. of net (≈ log) return; exact in the continuous limit. Table 1.2: at N = 100, m = 2.00e-2, μ = 2.99e-4, m − s²/2 = −6.41e-4; at N = 10,000, 2.24e-4, 2.30e-5, 2.28e-5; at N = 1,000,000, 4.66e-6, 2.65e-6, 2.65e-6 — m − s²/2 → μ. [p.31–32 (15–16)]

5. **Q:** What are the tangency and minimum-variance weights found in Box 1.2, for which ETFs, and why does Chan say many investors now prefer minimum variance?
   **A:** ETFs EWC, EWG, EWJ, EWQ, EWU, EWY (no shorts, weights sum to 1). Tangency F = (0.45, 0.26, 0.00, 0.00, 0.00, 0.29); minimum variance F = (0.38, 0.00, 0.60, 0.00, 0.01, 0.00). Because "past returns are not a good predictor of future returns" while covariances are easier to predict and their estimates improve with sample size (Ang 2014), plus the low-volatility anomaly (Baker et al. 2011). [p.35 (19); p.37–38 (21–22)]

## Ch. 2 — Factor Models

1. **Q:** How did the Fama–French three-factor model do at predicting next-day SPX stock returns in Example 2.1 — data, split, in-sample and out-of-sample?
   **A:** CRSP close mid-quotes, 3 Jan 2007–31 Dec 2013, first half as trainset, long top 50 / short bottom 50 predicted returns; in-sample CAGR 242 %, Sharpe 3.7; out of sample it "generated negative returns" — "not terribly useful for short-term predictions." [p.47–48 (31–32)]

2. **Q:** In Example 2.2, what were the regression R², the number of size-independent factors, and the out-of-sample CAGR, Sharpe and max drawdown; and what happened with all 112 factors?
   **A:** R² = 0.015 on 27 size-independent Sharadar factor loadings; OOS CAGR 12.3 %, Sharpe 1.7, max drawdown 7.6 % (hold 63 trading days). With all 112 factors (including size-scaled) the trainset R² rose to 0.961 (adjusted 0.671) and train CAGR to 48 %, but the model "fell apart completely on the test set" with negative CAGR — "severe overfitting." [p.51–53 (35–37)]

3. **Q:** Write the three implied-moment definitions of Bali, Hu and Murray (2015) as Chan gives them, and state the published and the replicated returns.
   **A:** Vol = [CIV(0.5) + PIV(−0.5)]/2; Skew = CIV(0.25) − PIV(−0.25); Kurt = CIV(0.25) + PIV(−0.25) − CIV(0.5) − PIV(−0.5), with 30-day tenor and CIV/PIV the call/put IV at the bracketed delta. Triple sort (skew, then kurtosis, then vol; top/bottom 30 % each), monthly hold: 9.68 %/yr unlevered on all optionable US stocks 1999–2012. Chan's replication on 743 SPX stocks 2007–2013 (OptionMetrics surface): "almost exactly zero return" — no predictive power on large caps. [p.57–61 (41–45)]

4. **Q:** What is the Cremers–Weinbaum put–call volatility spread VS, what holding period and return does Chan quote, and what happened in the last three years of that sample?
   **A:** VS(t,s) = Σⱼ wⱼ(t,s)[IVⱼ^call(t,s) − IVⱼ^put(t,s)] over all strikes and expirations j, weights wⱼ = average open interest of the option pair. Long top quintile / short bottom quintile at the close, hold one week: unlevered CAGR ≈ 12.4 % (1,500–2,300 US stocks, 1996–2005); in the last three years of the data set the CAGR fell to 3.7 %. [p.61–62 (45–46)]

5. **Q:** Contrast the two short-interest measures and the two liquidity results in the chapter, with numbers.
   **A:** Short-interest ratio (borrowed ÷ shares outstanding) sorted daily on SPX (12 Jan 2007–31 Dec 2013): long-low/short-high is negative; the reverse earns 2.2 %. Days-to-cover (borrowed ÷ 20-day average volume): 5.8 % CAGR, Sharpe 1.1, but the sign "seems to have reversed" since 2012. Liquidity: Ibbotson (2014) least-minus-most-liquid quartile of the top 3,500 stocks, annual rebalance, 7.27 % CAGR 1972–2013; Chan's daily SPX version (21-day volume ÷ shares outstanding, 50 least vs 50 most liquid, 1 Feb 2007–31 Dec 2013) is negative, and the reverse earns 8.4 % — "completely opposite." [p.63–65 (47–49)]

## Ch. 3 — Time-Series Analysis

1. **Q:** What AR(1) coefficient (with standard error) does Chan estimate for one-minute AUD.USD, on what dates, and why midprices?
   **A:** φ = 0.99997 with standard error 0.00001, on one-minute midprice bars from 24 July 2007 to 3 August 2015 — "very weakly stationary" but "very close to a random walk." Midprices rather than trade prices are used "to reduce bid–ask bounce, which tends to produce phantom mean-reversion that cannot really be traded on." [p.76 (60)]

2. **Q:** What lag orders did BIC select for AR(p) and ARMA(p,q) on AUD.USD, and what were the out-of-sample annualized returns of each trading rule?
   **A:** AR(p): p = 10 (search up to 60 lags); ARMA: p = 2, q = 5 (10 × 9 grid). Out of sample (12 Aug 2014–3 Aug 2015), buying when the forecast exceeds the mid and selling when below: AR(10) 158 % annualized (requires midprice execution with limit orders); ARMA(2,5) 60 % — "The added complexity of using moving average has not paid off." [p.77–81 (61–65)]

3. **Q:** Which five stocks form the VAR example, what lag did BIC choose, what is the sector-neutral weighting formula, and what out-of-sample return and Sharpe resulted?
   **A:** AAPL, EMC, HPQ, NTAP, SNDK (S&P 500 computer-hardware group as of 3 Jan 2007), CRSP close mids 2007–2013, six years training; BIC picks p = 1 ("typical result for most industry groups"). wᵢ = (rᵢ − ⟨r⟩)/Σⱼ|rⱼ − ⟨r⟩|, rᵢ the predicted return and ⟨r⟩ the group mean (sign +1, unlike the −1 of Chan 2013 eq. 4.1). Out of sample in 2013: 48 % annualized, Sharpe 0.9. [p.83–85 (67–69)]

4. **Q:** In the VEC(0) error-correction matrix for the hardware stocks, which diagonal element is not negative and what does Chan conclude?
   **A:** Only NTAP's (+0.0066); the other diagonals (AAPL −0.0082, EMC −0.0291, HPQ −0.0344, SNDK −0.0013) are negative, so "all but NTAP are serially mean reverting, albeit some very weakly." Equation 3.5 is the same as Chan 2013's eq. 2.7 (Johansen), but a cointegrating portfolio is not needed to use VEC for prediction. [p.86 (70)]

5. **Q:** What noise parameters did maximum likelihood estimate for the EWA–EWC Kalman hedge-ratio model, how do they compare with Chan 2013, and how did the strategy fare out of sample?
   **A:** B = [−0.01 0.02; 0.41 −0.32] (state-noise covariance [0.00055 −0.011; −0.011 0.27]) and D = −0.08, i.e. measurement variance D² = 0.0059 — versus the 2013 book's assumed uncorrelated state variances ≈ 0.0001 and measurement variance 0.001; trainset 26 Apr 2006–9 Apr 2012 (1,250 days). The test-set equity is flat to negative (≈ −0.035) and flattened even late in training — "a result of regime change ... or more likely, a result of overfitting the noise covariance matrix B." [p.92–96 (76–80)]

## Ch. 4 — Artificial Intelligence Techniques

1. **Q:** On the SPY next-day-return problem, what did multiple regression and stepwise regression each produce in and out of sample, which predictor did stepwise keep, and what sign did its coefficient have?
   **A:** Predictors: past 1-, 2-, 5-, 20-day returns; train 22 Dec 2004–15 Sep 2009, test 16 Sep 2009–2 Jun 2014. Multiple regression: train CAGR 34.3 %, Sharpe 1.4; test 0.4 %, Sharpe 0.1. Stepwise regression kept only ret2: train 43.5 %/1.6; test 10.6 %/0.7 ("close to achieving statistical significance (the threshold for that is a Sharpe ratio of 1)"). The ret2 coefficient is negative — the two-day return mean-reverts. [p.102–105 (86–89)]

2. **Q:** Why K = 5 folds rather than MATLAB's default 10, and what did cross-validation, bagging, and "use all predictors at every node" give out of sample?
   **A:** The trainset is "quite small by machine learning standards"; with 10 folds the held-out subset is too small and the CV accuracy too noisy, while K = 2 gives too few models. Cross-validated best tree: test CAGR 0.6 %, Sharpe 0.11 (seed-dependent). Bagging with K = 5 (`TreeBagger`, default ⅓ of predictors per split = random forest): 7.2 %, Sharpe 0.5; increasing K "will actually degrade out-of-sample performance." Setting NumPredictorsToSample to 'all': 1.5 %, Sharpe 0.2. [p.108–112 (92–96)]

3. **Q:** What did Chan find about boosting, and what were the out-of-sample results of the classification tree and the linear SVM?
   **A:** LSBoost "does not seem to alleviate overfitting": the trainset Sharpe rises rapidly with iterations while the test Sharpe "remains insignificant at any reasonable number of iterations" (Fig. 4.7, to 6,000 iterations), and cross-validating the best tree per iteration worsens it. Classification tree (Gini, 5-fold CV): test CAGR 4.8 %, Sharpe 0.4. SVM (linear kernel, 5-fold CV): test CAGR 13.3 %, Sharpe 0.8, no recent deterioration, worse in-sample — "Linear models avoid overfitting"; a polynomial kernel did not help, a radial-basis kernel "slightly improved" it. [p.112–117 (96–101)]

4. **Q:** Give the HMM transition and emission matrices estimated on SPY, the train and test CAGR, and Chan's endnote on regimes.
   **A:** T = [0.60 0.40; 0.75 0.25] (bull stays bull 0.60; bear → bull 0.75); E = [0.19 0.81; 0.97 0.03] (bull emits a down day 19 %; bear emits a down day 97 %). Prediction pemis(t+1) = Eᵀ·Tᵀ·pstates(t), not an online algorithm. Train CAGR 8.7 %, test CAGR 1 %. Endnote 7: "ultimately we are only interested in expected returns. The regimes are just theoretical constructs, and so are regime shifts." [p.118–121 (102–105); p.133 (117)]

5. **Q:** What is the effect of volatility normalization when one regression tree is trained on all SPX components, and what does Chan say about sample sizes in the summary?
   **A:** Predictors and response are divided by each stock's past daily-return volatility (retNᵢ = retᵢ/vol1); a cross-validated regression tree then gives OOS CAGR 2.3 %, Sharpe 0.9 (best after the August 2011 downgrade); without normalization, −0.7 % and Sharpe −0.4. Summary: the SPY trainset has "just about 1,000 rows, and a paltry 4 columns"; the SPX-components set ≈ 10,000 non-NaN rows (654,583 raw) × 27 columns, versus "millions of rows and hundreds of predictors" in typical ML; "Start with the simplest technique ... In trading, complexity doesn't pay." [p.125–127 (109–111); p.131 (115); p.133 (117)]

## Ch. 5 — Options Strategies (to p.168)

1. **Q:** Compare Kelly-levered long SPY with short front-month VX in Table 5.1 — leverages, dates, CAGR, max drawdown, Calmar — and the roll rule.
   **A:** 2.15 × SPY vs −0.88 × VX, 5 Apr 2004–19 Aug 2015: CAGR 7.2 % vs 17.8 %; maximum drawdown −86.3 % vs −91.8 %; Calmar (since inception) 0.084 vs 0.19. The front VX contract is rolled seven trading days before expiration. [p.137–139 (121–123)]

2. **Q:** What settlement-time detail forces the VX–ES roll-return signal to be lagged, and how much did a Kalman hedge ratio improve the XIV–SPY version?
   **A:** VX settles at 16:15 ET while ES settles at 16:00 ET (CME moved Globex equity-index settlement from 16:15 to 16:00 ET from 18 Nov 2012), so the current day's VX roll return cannot be the signal — the previous day's is used. The fixed 0.3906 VX:ES ratio (regression before June 2010) over-hedges in backwardation and under-hedges in contango; a Kalman-filter hedge ratio on XIV vs SPY gives Calmar 0.97 (30 Nov 2010–19 Aug 2015) against 0.41 for the fixed-ratio VX–ES over the same period. [p.139–141 (123–125)]

3. **Q:** What GARCH order did BIC pick for SPY, how accurate is the sign forecast of next-day realized-volatility change in and out of sample and across instruments, and how often do |return| and VXX move the same way?
   **A:** GARCH(1,2) (10 × 9 grid; train 21 Dec 2005–5 Dec 2011). Sign agreement 72 % train, 69 % test (6 Dec 2011–25 Nov 2015); OOS 30 Nov 2010–11 Mar 2016: SPY 66 %, USO 67 %, GLD 59 %, AAPL 60 %, EURUSD 62 %. |One-day return| and VXX move in the same direction on only 35 % of days (21 Dec 2005–25 Nov 2015), and 43 % even on negative-return days — so the profitable rule is to *short* VXX at the close for one day when GARCH predicts a rise in realized vol: CAGR 81 %, Calmar 1.9 on the test set. [p.143–146 (127–130)]

4. **Q:** What did the EIA-report straddle backtests lose or make, per straddle per year, under which fill assumptions, and how much data support the short-window result?
   **A:** Long CL straddle at 9:00 a.m. on release day, sold one minute after the 10:30 a.m. ET release: loses ≈ $27,110 per straddle per year; the short loses $36,060 — both from the bid–ask spread (up to 1.2 % even on ATM two-week CL options) with midprice limit entry and market-order exit: "If we always assume executions with market orders, most options strategies won't be profitable." Short straddle at 9:00 a.m. the day after the release, covered at 10:29 a.m. the next Wednesday: +$13,270/yr, max drawdown ≈ $4,050; 5 % OTM strangle +$10,640 / DD $3,410; exiting before the API bulletin +$9,750 / DD $2,950 — all on one year of data, "very flimsy evidence." [p.149–150 (133–134)]

5. **Q:** State the selection and accounting rules of the dispersion backtest (Example 5.5) and its results.
   **A:** Each day pick, per stock, the nearest expiration with tenor ≥ 28 calendar days and the straddle with the smallest |net delta| (≤ 0.25 allowed); require bid > 0 and ask > 0 on day t and t+1 for stock options ("Ensure we can exit position day after entry!"); buy the 50 straddles with the highest (least negative) theta, sized to $1 of underlying each (pos = 1/(price × 100)); short SPX straddles sized so total vega is zero; nothing carried over unless re-selected; P&L mid-to-mid, daily return = P&L ÷ prior-day gross option market value; no dividend or split adjustment of option prices. Result 2007–end 2013 at midprice without commissions: CAGR 19 %, Calmar 0.4, max drawdown 51 %; average annual profit ≈ 86 % of the maximum NAV drawdown; neither 2008 nor August 2011 "caused much of a drawdown." [p.159–168 (143–152)]
