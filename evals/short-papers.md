# Evals — four short sources (Fama 1991; Landsgesell & Knoll 2026; Koskinen 2025; OHLCV Edge Playbook)
Written 2026-09-03 · 5 questions per source · answers must come from the source alone and carry its exact numbers · page tags [p.N (printed)] follow the notes files named under each heading.

## Fama — "Efficient Capital Markets: II" (1991)
Notes: `domains/strategy-design/books/fama-1991-efficient-markets-ii.md` · printed page = PDF page + 1574.

1. **Q:** In Conrad and Kaul (1988), what is the first-order autocorrelation of weekly returns for the largest decile of NYSE stocks (1962–1985), what is it for portfolios including the smallest 40 %, and out to how many lags are the small-stock autocorrelations reliably positive?
   **A:** 0.09 for the largest decile; around 0.3 for the smallest-40 % portfolios; reliably positive out to 4 lags. [p.5 (1579)]

2. **Q:** French and Roll (1986): by what factors is hourly return variance higher during trading hours than (a) weekend non-trading hours and (b) overnight hours during the trading week? What is their upper bound on the transitory (noise-trading) share of daily variance for the average NYSE stock before and after correcting for bid–ask effects, and for the smallest quintile?
   **A:** (a) 72×, (b) 13×. Average NYSE stock: 11.7 % → 4.1 % after the bid–ask correction; smallest quintile 26.9 % → 4.7 %. [p.5–6 (1579–1580)]

3. **Q:** What range of autocorrelations did Fama and French (1988a) find for 3- to 5-year returns on diversified NYSE portfolios over 1926–1985, and what happens to the result when a sub-period is deleted? Which sub-period?
   **A:** Around −0.25 to −0.4; the evidence of strong negative autocorrelation "disappears" when the 1926–1940 period is deleted. [p.7 (1581)]

4. **Q:** According to Fama's conclusions, what fraction of the variance of monthly returns and of 2- to 5-year returns is explained by D/P, E/P and the default spread, and out to what horizon do term spreads and short-rate levels forecast returns? What is the largest figure the introduction gives for the predictable share of 2- to 10-year returns?
   **A:** Less than 5 % of monthly variance; around 25–30 % of 2- to 5-year variance; term spreads and short rates forecast "out to about a year." The introduction cites "as much as 40 %" for 2- to 10-year returns. [p.35 (1609); p.4 (1578)]

5. **Q:** How does the measured abnormal return of mutual funds over 1965–1984 change between Ippolito (1989) and Elton, Gruber, Das and Hlavka (1991), how many funds did Ippolito study, and what did Brinson, Hood and Beebower (1986) find for 91 pension plans over 1974–1983?
   **A:** Ippolito: +0.83 % per year above the Sharpe–Lintner market line (143 funds); Elton et al., using a 3-factor benchmark (S&P 500, non-S&P tilt, bonds): −1.1 % per year on the same period; Brinson et al.: the 91 plans earned 1.1 % per year less than passive bond/stock benchmarks. [p.31–32 (1605–1606)]

## Landsgesell & Knoll — "Distributional Regression with Tabular Foundation Models" (arXiv 2603.08206 v4, 2026)
Notes: `domains/portfolio-and-ml/books/landsgesell-knoll-2026-distributional-regression.md` · printed page = PDF page.

6. **Q:** Write the paper's definition of a proper scoring rule (equation 2) and state what makes it strictly proper.
   **A:** S is proper with respect to a class 𝓟 if E_{y∼Q}[S(Q, y)] ≤ E_{y∼Q}[S(P, y)] for all P, Q ∈ 𝓟, where E_{y∼Q}[S(P, y)] = ∫ S(P, y) dQ(y); strictly proper if equality holds if and only if P = Q. [p.4]

7. **Q:** For what values of d and β does the β-energy score S_β(F, y) = E_F‖X − y‖^β − ½E_F‖X − X′‖^β reduce to the CRPS, and for a Dirac (point-mass) forecast δ_{m̂}, which point estimate minimizes the expected score at β = 1 and at β = 2?
   **A:** d = 1 and β = 1. For a point mass the score reduces to |m̂ − y|^β; β = 1 is minimized by the median of Q (∂/∂m̂ E|m̂ − y| = Pr(y < m̂) − Pr(y > m̂) = 0), β = 2 by the mean E[y] (2(m̂ − E[y]) = 0). [p.5, 8–9]

8. **Q:** Give the Interval Score formula the paper uses and the α it reports.
   **A:** S_α(F, y) = (u − l) + (2/α)(l − y)𝟙{y < l} + (2/α)(y − u)𝟙{y > u}, with [l, u] the α/2 and 1 − α/2 quantiles of F; reported as IS₉₅ with α = 0.05. [p.6]

9. **Q:** From Table 3: what are the mean MAE and CRPS improvements of the β(1.8)-Energy fine-tune over realTabPFNv2.5, which model has the most RMSE wins and with what W/L/T record, and what are TabICLv2's mean CRLS and IS₉₅ improvements?
   **A:** β(1.8)-Energy FT: MAE +4.28 % (± 10.06 %), CRPS +2.76 % (± 6.38 %). CRLS FT has the most RMSE wins: 73/25/2. TabICLv2: CRLS +6.01 %, IS₉₅ +5.14 %. [p.10]

10. **Q:** What Spearman correlation between Brier-score and log-score forecaster rankings does the paper quote from Merkle and Steyvers (2013), and in the paper's own toy Table 2, what rank does Model B (the "outlier" model) take at β = 0.2, β = 1.073 and β = 2.0?
    **A:** 0.15. Model B ranks 1st at β = 0.2, 2nd at β = 1.073 and 4th at β = 2.0. [p.7–8]

## Koskinen — *Learning a Trading Strategy with Deep Reinforcement Learning and GTrXL Encoding* (MSc thesis, 2025)
Notes: `domains/portfolio-and-ml/books/koskinen-2025-drl-gtrxl.md` · printed page = PDF page − 6.

11. **Q:** Which two stocks, what date range and what data source form the price data; how many rows go to training, validation and testing (with percentages); and how many features does each data point carry?
    **A:** Bank of America (BAC) and Coca-Cola (KO), 2010-01-01 to 2020-01-01, Yahoo Finance via yfinance; 1,932 training rows (76.8 %), 295 validation (11.7 %), 289 testing (11.5 %); 307 features. [p.25 (19); p.28–29 (22–23)]

12. **Q:** What PnL do the two baselines achieve on the training, validation and test sets, and over how many simulations is the Random BSH averaged?
    **A:** Random BSH 41 %, 11.6 %, 14.1 % (averaged over 10,000 simulations); Buy & Hold 58.1 %, 21.9 %, 28.4 %. [p.37 (31)]

13. **Q:** In Trial 2, what standard deviation of training-set returns is used, at what multiples are the stop losses and take profits set, what percentages result, and what are the three trade sizes?
    **A:** σ_training = 2.19 %; stop losses at 1.5σ and 2σ → 3.3 % and 4.4 %; take profits at 2.5σ and 3.5σ → 5.5 % and 7.7 %; trade sizes 23.6 %, 50 % and 78.6 %. [p.43 (37); p.32 (26)]

14. **Q:** What test-set PnL, Sharpe and Sortino does the GTrXL-PPO reach in Trial 4, by how much does it beat B&H, and what is the plain PPO's Trial 4 test PnL?
    **A:** PnL 35.9 %, Sharpe 1.936, Sortino 2.603; beats B&H (28.4 %) by 7.5 percentage points; plain PPO −10.8 %. [p.48 (42)]

15. **Q:** What was the "validation caveat," to what were the SGD iterations reduced in Trial 3 and from what, and by how much could validation and test PnL differ according to the discussion?
    **A:** Ray defaulted the evaluation to the training set, so checkpoints were sometimes selected on training rather than validation performance; SGD iterations were cut from 30 (plain PPO) and 40 (GTrXL-PPO) to 7; validation and test PnL "could have a difference of up to 30 percentage points." [p.50 (44); p.45 (39); p.53 (47)]

## *Finding Edge in OHLCV Data — A Quant Team Playbook* (operator's synthesized document)
Notes: `domains/strategy-design/books/ohlcv-edge-playbook.md` · no printed page numbers.

16. **Q:** Across how many futures does the playbook say the sign of the trailing 12-month return predicts the next month, and what scaled vs unscaled monthly alpha does it quote for volatility-scaled TSMOM?
    **A:** 58 futures (Moskowitz, Ooi & Pedersen 2012); scaled monthly alpha 1.08 % vs 0.39 % unscaled (Alpha Architect). [p.1]

17. **Q:** What gap-fill rates does the playbook give for small and large gaps, in what ATR multiples, and on which instrument?
    **A:** 77.8 % for gaps < 0.3× ATR, dropping to 8.2 % for gaps > 1.2× ATR — "small gaps fade, large gaps trend" — on NQ (TradingStats). [p.1]

18. **Q:** List the four range-based volatility estimators in the playbook's efficiency table with their stated efficiency versus close-to-close, and state the claimed equivalence between a Yang–Zhang window and a close-to-close window.
    **A:** Parkinson 1980 ~5.2×; Garman–Klass 1980 ~7.4×; Rogers–Satchell 1991 ~6–7× (handles drift); Yang–Zhang 2000 up to 14× (handles drift and overnight gaps). A 20-bar YZ window ≈ the informational content of a 140-bar close-to-close window. [p.2]

19. **Q:** What expected maximum Sharpe does the playbook cite for 1,000 noise trials, what Deflated Sharpe and PBO thresholds does it require, and what does it say happens to gross edges of 0.07–1.50 points across 14 OHLCV signal families under a 2-point round-trip friction?
    **A:** ≈ 3.26; Deflated Sharpe > 0.95 and PBO < 0.10; the gross edge is "fully consumed" (arXiv:2605.04004). [p.4]

20. **Q:** State the playbook's live-capital rules: the Kelly fraction and the growth retained at half-Kelly, the strategy-level and portfolio-level drawdown triggers with their actions, and the live-vs-paper decay test.
    **A:** Size at 20–25 % Kelly via vol targeting (half-Kelly keeps ~75 % of growth); strategy trigger at 2× expected max drawdown → cut size 50 %; portfolio trigger at 3× → minimum book; a rolling 60-day z-test of live vs paper, where a sustained 2σ miss "is decay, not a dip to trade through." [p.4]
