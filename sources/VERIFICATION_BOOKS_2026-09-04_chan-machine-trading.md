# Verification — Chan, *Machine Trading* (2017) distillations — 2026-09-04

Adversarial check of the two notes files against the paged source text (`/tmp/books/chan-machine-trading/pages.txt`, 267 pages, "=== PAGE n ===" = PDF index; printed page = PDF − 16 throughout, confirmed at p.17→1, p.135→119, p.251→235 and by the index entries). Method per brief: read each notes file completely, list every checkable claim (numbers, formulas with symbol definitions, thresholds, dates, procedure steps, direct quotations, attributions), open the cited page, verify; search the whole file for distinctive phrases before calling anything unsupported. Verdicts: CONFIRMED / WRONG / MISCITED / UNSUPPORTED / UNVERIFIABLE (claims about other books or desk documents). Fixes applied in place with minimal edits.

Special attention (per brief): what the book says about options strategies and about CPO, the in-sample/out-of-sample status of every Sharpe/CAGR/Calmar/drawdown figure, and the §0 / Applicability framing.

Files checked:
- `domains/strategy-design/books/chan-machine-trading-part1-ch01-04.md` (front matter, Ch. 1–4, Ch. 5 to PDF 168)
- `domains/strategy-design/books/chan-machine-trading-part2-ch05-08.md` (Ch. 5–8, back matter)

---

## Headline finding — CPO

**The book contains no Conditional Parameter Optimization.** A full-text search for "conditional parameter", "parameter optimization", "CPO", "meta-label" returns only two hits for "CPO", both meaning *Commodity Pool Operator* (p.238 (222) text; p.253 index "Commodity Pool Operator (CPO), 222"). The CPO doctrine — a boosted model whose label is the strategy's own next-period return per parameter set, used to pick tomorrow's parameters, never to predict the market; 73 % → 83 % on one GLD strategy — lives only in Chan *Quantitative Trading* 2nd ed. (2021) [CQ p.138–146], and both notes files already cite it there rather than here. What *Machine Trading* supplies is the **prior** for that doctrine, not the method: Ch. 4's evidence that LSBoost on SPY returns overfits without limit (train Sharpe → ≈ 7 over 6,000 iterations while the test Sharpe "remains insignificant at any reasonable number of iterations" [p.113–114 (97–98)]), that K-fold CV and bagging give OOS Sharpe 0.11 and 0.5 [p.109–111 (93–95)], and that "In trading, complexity doesn't pay" [p.131 (115)].

The notes files themselves did **not** misattribute CPO to this book. Two repo-level documents do: `INDEX.md` (line 14, "Chan *Machine Trading* (2 parts — … the CPO doctrine in full)") and `sources/INVENTORY.md` (row 10, "`part2-ch05-08.md` (… the CPO doctrine in full)"). Those files are outside this audit's write scope; both notes files now carry an explicit "does not contain CPO" statement in §0 so that the misattribution cannot be re-derived from the notes. `docs/TEXTBOOK_DOCTRINE.md` line 165 already attributes CPO to CQ and only asks that the doctrine be stated once — consistent with the finding.

**What the book does claim about options strategies** (verified): (i) they are hard to trade algorithmically because of the selection problem across tenors and strikes, not the mathematics [p.135 (119)]; (ii) trade delta-neutral, which means trading volatility and time, and a pure vol bet is rare because net short options is long theta [p.135–136 (119–120)]; (iii) every strategy tested was net short vol or at best vega-neutral, and "It isn't easy to profit from buying options unless one is Nassim Nicholas Taleb" [p.171 (155)]; (iv) the results are "quite tenuous guides" [p.136 (120)] / "only suggestive" [p.172 (156)] because of options' bid-ask spreads, entries were assumed at midprice, and "a sophisticated automated market-making program is necessary" [p.172 (156)]; (v) the one measured fill sensitivity: long CL straddle into the EIA release −$27,110/yr, short into the release −$36,060/yr, both from spread with midprice-limit entry and market exit — "If we always assume executions with market orders, most options strategies won't be profitable" [p.149 (133)]. All of this is faithfully represented in both files.

---

## 1. `chan-machine-trading-part1-ch01-04.md` — 84 checks: 79 CONFIRMED, 1 quote not verbatim (fixed), 2 inference-as-claim (re-tagged), 2 UNVERIFIABLE (other-book cites), 0 MISCITED

| # | Claim (as in notes) | Cited | Verdict | Source evidence |
|---|---|---|---|---|
| 1 | Third and "most advanced" book; chapter aims list | p.11–12 | CONFIRMED | p.11 "the third and the most advanced to date"; bullets match |
| 2 | Basic options familiarity assumed for Ch. 5 only | p.12 | CONFIRMED | p.12 "(except for the chapter on options …)" |
| 3 | MATLAB Home $150, toolboxes $45; R "no match … in terms of performance and user-friendliness" | p.12–13 | CONFIRMED | p.12–13 verbatim |
| 4 | Roger Hunter "never failed to find software bugs in my codes" | p.13 | CONFIRMED | p.13 |
| 5 | userid/password `calmar`; licensed data not downloadable | p.32; p.13, p.153 | CONFIRMED | p.32 Box 1.1; p.13; p.153 "data files are not available for download" |
| 6 | Preface "Most, if not all, the strategies I describe contain hidden biases…" | p.12 | CONFIRMED | p.12 verbatim |
| 7 | "the best way to ensure we are trading the exact same model that we have backtested" | p.17 | CONFIRMED | p.17 |
| 8 | CSI delisted for a fee; "may have look-ahead bias embedded" | p.18 | CONFIRMED | p.18 |
| 9 | CRSP BBO at close; "The best open and close prices to use are the auction prices from the primary exchange"; no BBO at open | p.19 | CONFIRMED | p.19 |
| 10 | Bloomberg primary-exchange close, fastest obscure news | p.19 | CONFIRMED | p.19 |
| 11 | Endnote 1: index composition history needed | p.40 | CONFIRMED | p.40 endnote 1 |
| 12 | ORATS/ivolatility survivorship-bias-free; OptionMetrics via WRDS; bid-ask at close; "the last trade price of the day may be very different…"; IV surface | p.20 | CONFIRMED | p.20 verbatim |
| 13 | QuantGo intraday cheaper; EOD from ticks "a trivial programming exercise" | p.20 | CONFIRMED | p.20 |
| 14 | Sentiment vendors differ; AcquireMedia unsigned impact "may be suitable for options traders" | p.21 | CONFIRMED | p.21 |
| 15 | Feeds > 25 ms (eSignal, IQFeed, CQG, Interactive Data, Bloomberg); < 10 ms (S&P Capital IQ/QuantHouse, SR Labs, Thomson Reuters) | p.22 | CONFIRMED | p.22 |
| 16 | Table 1.1 rankings (MATLAB 1 on ease/IDE/speed/connectivity/support; R slowest, uncompilable; Python 2) | p.23–24 | CONFIRMED | p.23 text; p.24 table |
| 17 | QTS: Quantopian look-ahead check; CTO "independently build[s] a system in C# …" | p.24–25 | CONFIRMED | p.24–25 |
| 18 | PFOF ≈ a penny/share; DMA IB, Lime; SIPC $250,000 cash, $500,000 combined; nothing for futures; sweep | p.26–27, p.41 | CONFIRMED | p.26; p.41 endnote 5; p.27 sweep |
| 19 | CLS 2002, 18 central banks; EURCHF ≈ 10 % in seconds, 29 % in a day; LLC/S-corp/LP | p.27–28 | CONFIRMED | p.27–28 |
| 20 | Five metrics; 1.01²⁵² − 1 = 1,127 % vs 252 %; leverage 1; $100/$100/$1 → 0.5 % | p.28 | CONFIRMED | p.28 |
| 21 | Sharpe Gaussian; max DD "is a much better measure of tail risks", asymmetric; Calmar = CAGR ÷ |max DD over most recent three years|; MAR whole history; "I prefer to trade strategies that have a backtest Calmar ratio of at least 1" | p.29–30 | CONFIRMED | p.29–30 verbatim |
| 22 | Kelly = mean excess ÷ variance; "typically too high to be of practical use"; 0.05 %/1 % → 5; −20 % Black Monday 19 Oct 1987 | p.29 | CONFIRMED | p.29 |
| 23 | Quote "lower the leverage until you are comfortable with…" | p.29 | **NOT VERBATIM → FIXED** | p.29 reads "I would recommend lowering the leverage until you are comfortable with the maximum drawdown in the backtest over a period that includes several financial crises." Quote re-cut to the verbatim clause. |
| 24 | Markowitz one-period = Kelly infinite horizon; F* = C⁻¹M; tangency C⁻¹M/(1ᵀC⁻¹M); max growth S*²/2 | p.35–37 | CONFIRMED | p.35–36 |
| 25 | "Past returns are not a good predictor of future returns"; covariances improve with sample size (Ang 2014); SPLV, ACWV, EEMV, USMV; Baker et al. 2011 | p.37–38 | CONFIRMED | p.37–38 |
| 26 | Risk parity contagion; All Weather $70 B lost 7 % in 2015; "volatility isn't what we should be afraid of—tail risk is"; "target the same maximum drawdown for each component" | p.38 | CONFIRMED | p.38 |
| 27 | Net/log return definitions; (1.1) μ ≈ m − s²/2, s = s.d. of net ≈ log return; Itô | p.30–31 | CONFIRMED | p.30–31 |
| 28 | FᵀM, FᵀCF definitions | p.32 | CONFIRMED | p.32 |
| 29 | quadprog mapping H = 2C, f = 0, A = −I, b = 0, Aeq = [M; 1ᵀ], beq = [m; 1] | p.34 | CONFIRMED | p.34 text + code |
| 30 | Lagrangian (1.2)–(1.5), λ = 0, CF = (FᵀCF)/(FᵀM)·M (1.6) | p.36–37 | CONFIRMED | p.36–37 |
| 31 | Endnote 7 risk-free zero since 2008 | p.41 | CONFIRMED | p.41 |
| 32 | Box 1.1 r = 1/N + 2/√N·randn; Table 1.2 all nine values | p.31–32 | CONFIRMED | p.31 code; p.32 table (2.00e-2/2.99e-4/2.00e-1/−6.41e-04; 2.24e-4/2.30e-5/2.00e-2/2.28e-05; 4.66e-6/2.65e-6/2.00e-3/2.65e-06) |
| 33 | Box 1.2 ETFs; tangency F = (0.45, 0.26, 0, 0, 0, 0.29); min-var F = (0.38, 0, 0.60, 0, 0.01, 0) | p.33–35 | CONFIRMED | p.33; p.35 |
| 34 | Ch. 2 thesis: factor risk "cannot be diversified away"; insurance-industry quote | p.43–44 | CONFIRMED | p.44 verbatim |
| 35 | "exposed to the volatility risk factor—they do poorly when volatility increases … true for practically any options you trade"; serially and cross-sectionally correlated | p.43 | CONFIRMED | p.43 (two sentences joined by ellipsis) |
| 36 | HML ≈ 900 %, UMD ≈ 3,000 % 1965–2011 (Ang 2014); loadings dimensionless | p.45–47 | CONFIRMED | p.45; p.47 |
| 37 | Example 2.1: CRSP mids 3 Jan 2007–31 Dec 2013, first half trains, top/bottom 50; IS CAGR 242 %, Sharpe 3.7; negative OOS; "not terribly useful for short-term predictions" | p.47–48 | CONFIRMED | p.47–48 |
| 38 | Pool quarters as T×S rows; ≈ 500 too few; only announcement days | p.49–51 | CONFIRMED | p.51 |
| 39 | Example 2.2: 27 ratios, Table 2.1; R² 0.015; OOS CAGR 12.3 %, Sharpe 1.7, max DD 7.6 %; 63 days | p.51–52 | CONFIRMED | p.50 table; p.52 |
| 40 | 112 factors: train R² 0.961 (adj 0.671), train CAGR 48 %, negative OOS, "severe overfitting" | p.53 | CONFIRMED | p.53 |
| 41 | Two-factor: ROE(i,s) = 1 + X(i,s)/Book(i−1,s); OOS 9.3 %/1 Jul 2010–2013; ROE alone 20.2 %/1.3; SPY-hedged ≈ 0; quintile −9.2 %; 4.3 % top-98th-pct; SML > 5 %; Kaplan "useless for predicting returns of SPX stocks" | p.53–57 | CONFIRMED | p.53–57 |
| 42 | Implied moments (Bali–Hu–Murray): ±0.5/±0.25 deltas, 30-day; triple sort 30 %; 9.68 %; 1999–2012; Sinclair 2016 tenor-independence | p.57–59 | CONFIRMED | p.57–59 |
| 43 | Example 2.4: 743 names 2007–2013, OptionMetrics surface; "almost exactly zero"; "these factors have no predictive power on large-cap stocks at all" | p.59–61 | CONFIRMED | p.59; p.61 |
| 44 | Vol/Skew/Kurt formulas with CIV/PIV | p.58 | CONFIRMED | p.58 |
| 45 | An et al. 2013: ≈ 1 %/month, > 6 % CAGR, 1,000–2,300 stocks 1996–2011 | p.61 | CONFIRMED | p.61 |
| 46 | VS formula (weights = average open interest); quintiles weekly ≈ 12.4 %; 1996–2005; 3.7 % last three years | p.61–62 | CONFIRMED | p.62 |
| 47 | Smirk: 16 bp/week → 4.2 %; put moneyness 0.80–0.95 (closest 0.95), call 0.95–1.05; tenor 10–60 days; Tuesday-to-Tuesday | p.62–63 | CONFIRMED | p.62–63 |
| 48 | Chang 2009: 3.6 %, 1996–2007, weaker second half | p.63 | CONFIRMED | p.63 |
| 49 | SIR long-low/short-high negative 12 Jan 2007–31 Dec 2013 (reverse 2.2 %); DTC 5.8 %/1.1, reversed since 2012 | p.63–64 | CONFIRMED | p.64 |
| 50 | Ibbotson 7.27 % 1972–2013 annual rebalance; Chan daily SPX 1 Feb 2007–31 Dec 2013 negative, reversed 8.4 %; "completely opposite" | p.64–65 | CONFIRMED | p.64–65 |
| 51 | PCA: 252-day window, 5 factors, > 300 names, exclude last day, top/bottom 50; 15.6 %/1.4; first eigenvector all positive; "recomputed anew in a rolling window and never gets old" | p.65–69, p.72 | CONFIRMED | p.66–69; p.72 |
| 52 | Ranking "immune" to high-leverage points; "often gives us a better trading model than … a regression model"; sort order in trainset; sort within groups | p.69–70 | CONFIRMED | p.69–70 |
| 53 | Ch. 2 refers to stepwise regression "in Chapter 5" (twice) | p.69–71 | CONFIRMED | p.69 "in Chapter 5"; p.70–71 "Chapter 5 on Artificial Intelligence" |
| 54 | (2.1)/(2.2) with α(s) vs α(t) | p.45–46, p.51 | CONFIRMED | p.45–46; p.51; endnote 5 p.73 |
| 55 | Lyons "essentially zero"; "the first technique one should try…"; "overfitting is a constant danger"; constraints lag 1 / zero cross-correlation | p.75, p.96 | CONFIRMED | p.75; p.96 |
| 56 | AR(1) AUD.USD 24 Jul 2007–3 Aug 2015: φ = 0.99997 ± 0.00001; bid-ask bounce quote | p.76 | CONFIRMED | p.76 |
| 57 | AR(10) Table 3.1 all 11 coefficients; OOS 12 Aug 2014–3 Aug 2015 158 %; midprice quote | p.77–79 | CONFIRMED | p.78 table; p.78–79 |
| 58 | ARMA(2,5) Table 3.2 coefficients; "strong mean reversion"; 158 → 60 %; "added complexity … has not paid off" | p.79–81 | CONFIRMED | p.81 |
| 59 | Log AUD.USD ARIMA gives p = 1, q = 9; Y vs ΔY model flexibility | p.82–83 | CONFIRMED | p.82–83 |
| 60 | VAR(1) on AAPL/EMC/HPQ/NTAP/SNDK, six years train, p = 1 "a typical result for most industry groups"; 48 %/0.9; (3.4) sign +1 vs Chan 2013 −1 | p.83–85 | CONFIRMED | p.83; p.85 |
| 61 | VEC(0) Table 3.4: negative diagonals except NTAP +0.0066; q = p − 1 | p.85–86 | CONFIRMED | p.85–86 |
| 62 | SSM (3.6)/(3.7) dimensions A m×m, B m×k, C n×m, D n×h; hidden-MA quote; "50 unknown parameters"; Table 3.5; 0.1 %; overfitting quote | p.87–90 | CONFIRMED | p.87–90 |
| 63 | EWA–EWC: train 26 Apr 2006–9 Apr 2012 (1,250); B = [−0.01 0.02; 0.41 −0.32]; cov [0.00055 −0.011; −0.011 0.27]; D = −0.08, D² = 0.0059; vs 0.0001/0.001 in Chan 2013; entry/exit at ±√Q; "regime change … or more likely … overfitting … B" | p.92–96 | CONFIRMED | p.92–94; p.96 |
| 64 | Exercise 3.6 asks for 26.2 %/2.4; Exercise 3.2 calls it "an AR(1)" | p.96–97 | CONFIRMED | p.96–97 |
| 65 | Ch. 4 thesis quotes (physicists; "quite limited (unless we use tick data)"; "No such luck…"; "let AI surprise us!"; "In trading, complexity doesn't pay") | p.99–100, p.131 | CONFIRMED | verbatim |
| 66 | Train 22 Dec 2004–15 Sep 2009, test 16 Sep 2009–2 Jun 2014; LR 34.3 %/1.4 → 0.4 %/0.1 "no better than random" | p.102–103 | CONFIRMED | p.103 |
| 67 | Stepwise: ret2 only; 43.5 %/1.6; 10.6 %/0.7; "close to achieving statistical significance (the threshold for that is a Sharpe ratio of 1)"; negative coefficient | p.103–105 | CONFIRMED | p.104–105 |
| 68 | Tree rules ret2 < 1.53 % & ret1 < −1.39 % (0.0047136); ret2 ≥ 1.53 % (−0.004527); 28.8 %/1.5; 3.9 %/0.5; all leaves 73 %/−7.2 % "a clear symptom of overfitting" | p.105–108 | CONFIRMED | p.106–108 |
| 69 | CV K = 5 (not 10, "quite small by machine learning standards"; K = 2 too few); best tree 0.6 %/0.11, seed-dependent | p.108–109 | CONFIRMED | p.109 |
| 70 | Bagging 7.2 %/0.5; "Increasing K will actually degrade…"; default ⅓ predictors; 'all' → 1.5 %/0.2 | p.109–112 | CONFIRMED | p.111–112 |
| 71 | Boosting "does not seem to alleviate overfitting"; Fig. 4.7; CV worsens | p.112–114 | CONFIRMED | p.113–114 |
| 72 | GDI = 1 − p₊² − p₋²; classification tree 4.8 %/0.4 | p.114–115 | CONFIRMED | p.114–115 |
| 73 | SVM 13.3 %/0.8; "genuinely linear … Linear models avoid overfitting…"; worse in-sample; polynomial no better; RBF "slightly improved" | p.115–117 | CONFIRMED | p.116 |
| 74 | HMM T, E matrices; pemis = EᵀTᵀ·pstates; 10 restarts; not online; 8.7 % train / 1 % test; naming quote; "more complicated time-series model…"; endnote 7 | p.117–121, p.133 | CONFIRMED | p.118–120; p.133 |
| 75 | NN: 0.6/0.4/0 split; 1 neuron 19 %/−4 %; [1,1] no better; [2,2] 20 %/5 % seed-sensitive; Table 4.1 (9 pairs); Table 4.2 (9 pairs); both conclusion quotes; deep-learning caveat | p.121–125 | CONFIRMED | p.123–125, all 18 table values match |
| 76 | Normalization: retNᵢ = retᵢ/vol1; RSI needs none; 2.3 %/0.9; Aug 2011; unnormalized −0.7 %/−0.4 | p.125–127 | CONFIRMED | p.125–127 |
| 77 | Table 4.4 seven factors; "based on data from January 3, 2007, to December 31, 2013"; OOS 4 %/1.1; divide by 63 | p.127–130 | CONFIRMED | p.129–130 |
| 78 | 1,000 rows × 4; 654,583 → ≈ 10,000 × 27; "always better"; Domingos quote | p.131, p.133 | CONFIRMED | p.131; endnote 13 |
| 79 | Ch. 5 (first half) — all figures shared with part 2: see §2 rows 1–33; every one CONFIRMED at the same pages | p.135–168 | CONFIRMED | — |
| 80 | §0 item (3) ML survivors: SVM 0.8, stepwise 0.7, bagged 0.5, one neuron | p.115–117, p.131 | CONFIRMED | as above |
| 81 | §0: "GARCH predicts the sign … 59–67 % … VXX moves the other way 65 % of days" | p.143–145 | CONFIRMED | p.143 list; p.145 "35 percent" |
| 82 | Evidence line: "gamma scalping on the same one year" | p.154–156 | **INFERENCE → RE-TAGGED** | Book gives "the total annual P&L" [p.155] but never states the gamma-scalp data window; now "⟨synthesis⟩ presumably the same LO tick files as Example 5.3" |
| 83 | Applicability: "CPO escapes only because its target is private" and §0 "S4 run-2 CPO candidate" | — | **FRAMING → CLARIFIED** | Not a claim about the book, but the book has no CPO; §0 now states this explicitly (see Headline) |
| 84 | Chan 2013 / CQ 2021 / AFML / Pardo cross-references | — | UNVERIFIABLE here | other books' page cites not in scope |

**Confidence: HIGH.** Every number, formula, symbol definition and table value checked matches the source; one quote was slightly paraphrased inside quotation marks, one data-window inference was presented as fact, and the §0 framing needed an explicit "no CPO here" line. Safe to cite in `docs/TEXTBOOK_DOCTRINE.md` for the options-backtest mechanics, the ML-overfitting evidence, and the factor/allocation material; must not be cited for CPO.

---

## 2. `chan-machine-trading-part2-ch05-08.md` — 88 checks: 82 CONFIRMED, 1 quote not verbatim (fixed), 1 quote mangled (fixed), 1 UNSUPPORTED evidence claim (rewritten), 1 inference (re-tagged), 2 UNVERIFIABLE (other-book cites), 0 MISCITED

| # | Claim (as in notes) | Cited | Verdict | Source evidence |
|---|---|---|---|---|
| 1 | Thesis: selection problem; "if you are interested in being exposed to delta, you might as well just buy (or short) stocks instead"; delta-neutral = vol and time; net short options is long theta | p.135–136 | CONFIRMED | p.135–136 |
| 2 | "Every backtest … is 'a tenuous guide'" | p.136, p.172 | **NOT VERBATIM → FIXED** | p.136 reads "quite tenuous guides to whether the strategies will be profitable in live trading"; p.172 gives the spread reason. Rewritten with the verbatim phrases. |
| 3 | Ang 2014 p.219 hedge funds short options; "if nothing bad happens"; VXX "inconveniently misses the 2008 financial crisis"; Kelly-levered comparison | p.136–137 | CONFIRMED | p.136–137 |
| 4 | **Table 5.1**: 2.15×SPY CAGR 7.2 %, DD −86.3 %, Calmar 0.084; −0.88×VX 17.8 %, −91.8 %, 0.19; 5 Apr 2004–19 Aug 2015; "dizzying drawdowns" quote | p.138 | CONFIRMED | p.138 table and text; Calmar labelled "since inception" |
| 5 | Kelly f = mean/var; printed 0.868334700884036 (VX) and 2.152202064271893 (SPY); roll 7 trading days before expiry; `ret_VX(idx) = −ret(idx,c)`; `startIdx = max(endIdx+1, …)` | p.138–139 | CONFIRMED | p.138–139 code |
| 6 | VX–ES 0.3906:1, roll return ≤ −10 % / ≥ +10 %; Calmar 0.55 "an improvement … but not by much" | p.139 | CONFIRMED | p.139 |
| 7 | VX settles 16:15 ET, ES 16:00 ET; lagged signal; CME switch 18 Nov 2012; "may not extend to other strategies" | p.139–140 | CONFIRMED | p.139–140 |
| 8 | Fixed ratio from regression before June 2010; over/under-hedge direction; Kalman XIV/SPY Calmar 0.97 (30 Nov 2010–19 Aug 2015) vs 0.41; XIV shares per SPY declining from 2011 | p.140–142 | CONFIRMED | p.140–141 |
| 9 | GARCH "the tried and true"; MLE in-sample; (5.1) with r_t = log return, ε white noise, σ_t² conditional variance; MATLAB vs Ruppert convention | p.142–144 | CONFIRMED | p.142–144 |
| 10 | OOS accuracy list SPY 66 / USO 67 / GLD 59 / AAPL 60 / EURUSD 62, 30 Nov 2010–11 Mar 2016 | p.143 | CONFIRMED | p.143 |
| 11 | "it is easy to trade on price prediction, but hard to trade on volatility prediction"; "The sign of change in VXX has negative correlation with the sign of change in realized volatility"; theta behind negative roll; VIX 23–37 days no theta | p.143–144 | CONFIRMED | p.143–144 |
| 12 | Example 5.2: GARCH(1,2) by BIC on 10×9 grid, train 21 Dec 2005–5 Dec 2011; 72 % train / 69 % test (6 Dec 2011–25 Nov 2015) | p.144–145 | CONFIRMED | p.144–145 |
| 13 | |return| vs VXX same direction 35 % (21 Dec 2005–25 Nov 2015) "far less likely than random!"; 43 % on negative-return days; "realized volatility actually moves in the opposite direction to VXX on a daily basis!" | p.145 | CONFIRMED | p.145 |
| 14 | **RV(t+1) − RV(t)**: short VXX at close on predicted rise, one day; CAGR 81 %, Calmar 1.9 "on the test set" | p.145–146 | CONFIRMED | p.145 "On the test set used in the GARCH model above" |
| 15 | **RV(t+1) − VIX(t)**: Ahmad 2005 (no short recommended); CAGR 41.7 % 30 Nov 2010–11 Mar 2016; Calmar 0.5; "deteriorated sharply since March 2014"; GARCH "much lower volatility than VIX" in "the two financial crises" | p.146–148 | CONFIRMED (crisis names) | Names came from Figure 5.6 labels "US Treasury debt rating downgrade" and "Oil and Chinese stock market crash" [p.147]; cite added |
| 16 | Evidence line: GARCH accuracy + RV(t+1)−RV(t) "are the only out-of-sample numbers in the chapter" | p.143–146 | **UNSUPPORTED → REWRITTEN** | The 41.7 % strategy is quoted over the same 30 Nov 2010–11 Mar 2016 window the book labels "out-of-sample" for the accuracy list [p.143], and the fit behind either is not described; the book never says the 41.7 % is in-sample. Evidence line now states exactly which results carry a declared split (72/69 % and the 81 %/1.9 "test set" run), which are labelled OOS without a described fit (the five-instrument list, the 41.7 %), and which are single-pass full-window (Table 5.1 with whole-period Kelly, VX–ES/XIV–SPY Calmars, CL dollars, dispersion 19 %, IV 1.1 %/day). |
| 17 | EIA report Wed 10:30 ET, holiday weeks Thu 11:00; long straddle 9:00 a.m. → 1 min after: −$27,110/yr; short −$36,060; spread 1.2 %; midprice-limit entry / market exit; "If we always assume executions with market orders, most options strategies won't be profitable"; CME straddle single unit | p.149–150 | CONFIRMED | p.149–150 verbatim |
| 18 | Short straddle 9:00 a.m. day after → 10:29 a.m. next Wed: +$13,270, DD ≈ $4,050, "very flimsy evidence"; 5 % OTM strangle $10,640 / $3,410; exit before API (Tue 4:30 p.m.) $9,750 / $2,950 | p.150 | CONFIRMED | p.150 |
| 19 | NOPA noon ET 15th (OZS/ZS); BLS "every Thursday at 8:30 a.m. ET" (as printed); earnings; refinements IV/HV, theta, stop/profit cap | p.150–151 | CONFIRMED | p.150–151 (BLS line is the book's error, flagged in both files) |
| 20 | Example 5.3: CL expires ≈ 22nd; LO 3 business days earlier; Table 5.2 all 13 rows (J12 20120319/20120301–20120305 … J13 20130319/20130206–20130227); ≈ two-week tenor "should be treated as a parameter to be optimized"; entry/exit times free parameters; Nanex 25 ms | p.151–152 | CONFIRMED | p.151–152, table matches row by row |
| 21 | Steps (a)–(d): ATM from CL mid at 9:00 Thu; two option files; last quote among equal stamps; most recent quote before entry/exit; three entry fills; cover at ask; skip holiday weeks; $ = 1,000 × points | p.152–153 | CONFIRMED | p.152–153 |
| 22 | Gamma scalping: two reasons long options fail; MR strategy + long straddle hedge (Ang 2014 Ch. 4); "is typically a drag on profits"; static +vega/−theta; path-dependent; bounded risk; "If the underlying's price changes little…" | p.153–154 | CONFIRMED | p.153–154 |
| 23 | CL: long straddle 9:00 a.m. Thu → 2:30 p.m. Fri; strike = mean; 1 % levels, N contracts; N = 1 negative; 5 % OTM strangle $6,370 / DD $9,400 "An improvement, though still not a great Calmar ratio"; loss capped 4 % ≈ $4,000 at $100 | p.154–155 | CONFIRMED | p.155 |
| 24 | Bollinger/HV spacing; delta spacing ±0.45…±0.25 with ±0.25 legs; IV/HV-below-threshold "naturally opposite"; futures evening scalping | p.155–156 | CONFIRMED | p.155–156 |
| 25 | Example 5.4 code (`pos_Fut_S(retFut_bid > entryThreshold) = −1` … `pos_Fut(end) = 0`; mid entry, bid/ask exit) | p.156–157 | CONFIRMED | p.157 |
| 26 | Dispersion: "there is no vice versa"; index options overpriced (hedging, structured products; Bennett 2014); short implied correlation; tail dependence; "quite similar to that of a short VXX position"; vega- or theta-neutral | p.158–159 | CONFIRMED | p.158–159 |
| 27 | **Example 5.5 result**: 50 highest-theta straddles; midprice, no commissions; CAGR 19 % (P&L ÷ gross option market value), Calmar 0.4, max DD 51 %, 2007 → end 2013; ≈ 86 % of NAV max DD; 2008 and Aug 2011 "caused much of a drawdown" negation | p.159 | CONFIRMED | p.159 verbatim |
| 28 | Daily close rebalance is "the main challenge"; delta-hedge with stock/SPY cheaper | p.160 | CONFIRMED | p.160 |
| 29 | Chain filter: nearest expiry ≥ 28 calendar days; smallest |Δ_C + Δ_P| ≤ 0.25; as few as 1; index straddle required; no carry-over; CRSP + Ivy DB; `cusip_89235610.mat`, `20040102.mat` | p.160–161 | CONFIRMED | p.160–161 |
| 30 | T×M per stock, 1×M index; ATMidx(10,2,1) = 101 → 20080117, CUSIP 438516106, column 101; four T×N arrays | p.161 | CONFIRMED | p.161 |
| 31 | Code: bid > 0 ∧ ask > 0 at t and t+1 for stocks only ("Ensure we can exit position day after entry!"); duplicates resolved by contract existing at t−1; `maxNetDelta` | p.162–164 | CONFIRMED | p.162–164 |
| 32 | pos = 1/(cl_unadj·100); index pos = −totVega_stk/totVega_spx; AAPL 3.8 % / $500 / $3.80 alternative; pnl and mktVal loops; `dailyret = pnl./backshift(1, mktVal)`; files `SPX_200701_201308` | p.164–167 | CONFIRMED | p.164–167 |
| 33 | No dividend/split adjustment; call ex-date drop a real loss; selling before ex-date not modelled | p.167–168 | CONFIRMED | p.167–168 |
| 34 | Cross-sectional IV: cheapness = IV; time-series reversion unusual because of decay; "a low implied volatility may indeed increase later on, but this doesn't mean that the option's price will increase" | p.168–169 | CONFIRMED | p.168 |
| 35 | Strategy: SPX universe, ≥ 28 days, lowest-IV call / highest-IV put, 50/50, one-day hold; put-call parity mirror; daily return 1.1 % 2007 → end 2013, midprice, no commissions, "astounding"; embedded leverage; "illustrates that cross-sectional mean reversion of implied volatility does occur regularly" | p.169–170 | CONFIRMED | p.169–170 |
| 36 | Leverage L = Δ·S/P; Fig. 5.9 AAPL 2013-08-30 → 2013-09-27; `computeLeverage.m`; not delta-neutral (short SPY); short vega | p.169–171 | CONFIRMED | p.169–171 |
| 37 | Summary: Taleb quote; 20 % day = 20 % YTD; "spend most of their time shorting options (Chan, 2015)" = interview with Sinclair; all net short vol / vega-neutral | p.171 | CONFIRMED | p.171; bibliography p.244 "Chan, Ernest. 2015. 'Interview with Euan Sinclair.'" |
| 38 | "only suggestive"; "over 1.2 percent"; "often an art rather than science"; "a sophisticated automated market-making program is necessary" | p.172 | CONFIRMED | p.172 |
| 39 | Exercises 5.2 (refinements), 5.4–5.6 (delta hedge, long side, vega-neutral) | p.172–173 | CONFIRMED | p.172–173 |
| 40 | Disagreements: "short volatility position … positive vega and negative theta" | p.154 | **MANGLED QUOTE → FIXED** | Actual sentence: "Though the mean reversion part of the strategy is short volatility, at any moment the static portfolio has positive vega and negative theta." Replaced with the verbatim sentence and the correct reading. |
| 41 | Open question: "the CL event and gamma-scalp numbers rest on one year of Nanex data" | p.151 | **INFERENCE → RE-TAGGED** | Gamma-scalp window never stated; now "(the gamma-scalp window is not stated)" and ⟨synthesis⟩ in the Evidence line |
| 42 | Ch. 6 thesis: Sharpe/leverage/black-swan argument; S²/2 endnote 1; "much more onerous"; "Alpha, after all, is ethereal" | p.175, p.213, p.215 | CONFIRMED | verbatim |
| 43 | AAPL ≈ $4 B/day, 189 shares (Cartea et al. Table 4.7); ES ≈ $30 M; "walk the book"; cost list | p.176 | CONFIRMED | p.176 |
| 44 | Three latencies; < 5 ms via Fluid Hosting NY4 / Speedy Trading Servers NJ1 → IB Stamford; sponsored access, microwave/laser, prime broker | p.176–177 | CONFIRMED | p.176–177 |
| 45 | IB 250 ms stocks/futures, 10 ms stock options, 5 ms FX; sub-10 ms vendors "a few thousand dollars per month"; ITCH; SIP 0.5 ms slower (Ding 2014) | p.178, p.182 | CONFIRMED | p.178; p.182 |
| 46 | Compiled ≥ 10× (Aruoba & Fernández-Villaverde 2014); Mex/Numba/Cython within 2×; R cannot | p.178 | CONFIRMED | p.178 |
| 47 | Latency: MR → queue position + adverse selection; momentum → slippage | p.179 | CONFIRMED | p.179 |
| 48 | Rebates 1–3 mils (1 mil = 0.1 ¢); > 50 centers, ≈ 11 exchanges; Rule 611 ≈ 2007; only exchanges display; NBBO from SIP | p.180, p.215 | CONFIRMED | p.180; endnote 6 |
| 49 | Hide-and-light (BATS Hide Not Slide; ARCA Post No Preference Blind); Table 6.1 mechanics; original time stamp; direct feed needed; retail brokers don't offer; IB and Lime pass rebates | p.180–182 | CONFIRMED | p.180–182 |
| 50 | ISO: exempt from routing given simultaneous ISOs to superior protected quotes (SEC Rule 300(30)(ii)); higher priority than hide-and-light; faster; parallel walk | p.183–186 | CONFIRMED | p.183, p.185–186 |
| 51 | Example 6.1 books and fills (L 100 @ 10.02 + 200 @ 10.00; N1 300 @ 10.01 not protected); Wood–Upson–McInish quote | p.185–186 | CONFIRMED | p.185–186 |
| 52 | IOC; market IOC executes only against NBBO-priced quotes at L | p.186–187 | CONFIRMED | p.186–187 |
| 53 | ISO flow more informed (Chakravarty et al. 2009); flash-crash definition ≥ 10 down-ticks / 1.5 s / −0.8 %; 71.49 % by ISOs (Golub et al. 2012) | p.187 | CONFIRMED | p.187 |
| 54 | Box 6.1: BYX 0.18 ¢ add rebate / 0.15 ¢ take fee; BZX 0.20 ¢ add fee / 0.30 ¢ take rebate; "through other means" | p.184 | CONFIRMED | p.184 |
| 55 | Endnote 7: IB Sweep-to-Fill is ISO; IB sends all orders as ISO by default | p.215 | CONFIRMED | p.215 |
| 56 | Dark pools > 40; Sigma X, POSIT, formerly IEX (exchange 17 Jun 2016); midprice, side/size; price protection; pro rata 500/1,000; FINRA ADF | p.187–188, p.215 | CONFIRMED | p.187–188; endnotes 8–9 |
| 57 | Three reasons (half spread; no walking; no order flow / "no 'aggressor' side") | p.188 | CONFIRMED | p.188 |
| 58 | Front-running via SIP lag; IEX 350 µs; spoofing sequence; Pipeline/ITG, Barclays, UBS sub-penny; ITG $20 M (endnote 10) | p.189–190, p.215 | CONFIRMED | p.189–190; endnote 10 |
| 59 | Practice: clean pools, rank by adverse selection (Saraiya & Mittal 2009), IOC; "routing to any dark pool often beats sending a market order" | p.190 | CONFIRMED | p.190 |
| 60 | Adverse selection measure (unfilled − filled P&L, 1 s–30 min); "toxic" (Easley–LdP–O'Hara 2012); resting orders only; "take, not make, liquidity" | p.190–191 | CONFIRMED | p.191 |
| 61 | FX: no Reg NMS; last look; HotspotFX UAT vs production "devastated"; turning off widened spreads; hits market/IOC only; LMAX none, HotspotFX/FXall yes | p.191–193 | CONFIRMED | p.192–193 |
| 62 | Backtesting: NBBO/BBO at strategy frequency; "quite inaccurate" half-spread; 6× AAPL spread (endnote 11); level 2; ITCH for queue (lobsterdata, no modifiers); Lime Strategy Studio; Quantitative Brokers (endnote 15) | p.193–194, p.216 | CONFIRMED | p.193–194; endnotes 11, 12, 15 |
| 63 | Vendors: CQG 1-minute, unknown intra-block order, missing ES trades; Algoseek 1 ms misses AAPL auctions and CL days; Nanex 10 levels 25 ms tape; Tickdata BBO 1 ms; Kibot no sizes/aggressor | p.198, p.200 | CONFIRMED | p.198; p.200 |
| 64 | Box 6.2: 60+ centers; MOO/LOO/MOC/LOC at primary auction; AAPL 27 Apr 2010 $262.26 vs $262.04, 8 bp; fictitious MR; Cross flag; 28 Oct 2014 missing | p.198–200 | CONFIRMED | p.199–200 |
| 65 | Box 6.3: ED H2 98.79/98.78 (100), M2 98.56/98.55 (100), H2M2 0.24/0.22; buy 50 @ 0.23 → H2 bid 150, M2 offer 150; spread priority; include implied-out quotes | p.200–201 | CONFIRMED | p.201 |
| 66 | Order flow definition (endnote 17 marketable limit); Lyons 2001 / Cartea; ITCH (Hotspot ≈ 1 s lag); Tag 5797 1 buy / 2 sell; tick/quote/Lee–Ready/BVC; "especially inaccurate" > ⅓ hidden; CME iceberg | p.202–203, p.216 | CONFIRMED | p.202–203; endnotes 13, 17 |
| 67 | BVC (6.1) buy = V·Z(ΔP/σ); sell = −V[1 − Z]; net = V[2Z − 1]; volume bars preferred | p.203–204 | CONFIRMED | p.204 |
| 68 | Strategy rule; thresholds/lookback "optimized in-sample and tested out-of-sample" | p.205 | CONFIRMED | p.205 |
| 69 | **Example 6.3**: ES.Z12, 1 Oct 2012 only; $50/pt, tick $12.50; quote sizes hundreds, trades single/double digits, some days < 3 (Hunsader); ⅓ HFT; threshold 66 ≈ 95th pct; $300 ($4/trade) crossing; $762.50 ($10.17) at mid; fees $0.095 / ≈ $0.16 / $2.47 IB | p.205–208 | CONFIRMED | p.205–208 |
| 70 | BVC variant: 500-contract bars, 100-bar σ, 0.95/0.5; −$3,975 (−$5.8/trade) crossing; +$400 ($0.58) at mid; 25 ms defect | p.208–210 | CONFIRMED | p.209–210 |
| 71 | "the premise of the strategy is sound"; trend-follower must use market orders; BVC worse (Andersen 2013); 1 ms update; sensitivity via regression/Kalman; institutions hide flow | p.210–211 | CONFIRMED | p.211 |
| 72 | Imbalance ρ = (V_B − V_S)/(V_B + V_S); ORCL ≤ 200 s, up to 0.5 over 1 s; BBO sizes suffice; buy imbalance attracts buy market orders → raise asks | p.212 | CONFIRMED | p.212 |
| 73 | Example 6.2 BBO construction: fields, Brian Moore BST, add/cancel/fill logic, `Maximum()`, "Trade size > bid size" log, event-indexed | p.194–197 | CONFIRMED | p.195–197 |
| 74 | Aggressor-tag procedure (Table 6.5; `idx = find(dn ≤ dn(t) − lookback/60/60/24)`; entry/exit blocks; trade-tick-only defect) | p.206–208 | CONFIRMED | p.206–208 |
| 75 | Exercise 6.4 (1 ms / 25 ms updates) | p.214 | CONFIRMED | p.214 |
| 76 | Ch. 7 thesis quotes ("ideal playground"; "predictive techniques that only require prices and volumes as input"; "without the baggage…") | p.217 | CONFIRMED | p.217 |
| 77 | B.Q convention; > 40 exchanges; top five BTC China, BitStamp, Bitfinex, itBit, btc-e; 24/7 | p.218 | CONFIRMED | p.218 |
| 78 | **Table 7.1** all 24 cells (vol, best/worst day with dates, max DD, kurtosis, periods) for BTC.USD/MXN.USD/SPY/HYG; kurtosis linear annualization (endnote 1); 45 % exchange failures; Bitfinex 2 Aug 2016 −20 % (endnote 8) | p.218–219, p.229 | CONFIRMED | p.218 table; p.219; p.229 |
| 79 | AR(16), φ₁ = 0.685 (SE 0.0001), 20 Jan–3 Sep 2014; ADF −3 vs −2.9; test 3 Sep 2014–15 Jan 2015 CAGR 40,000 "Of course not"; ARMA(3,7) CAGR 3.9 | p.219–220 | CONFIRMED | p.219–220 |
| 80 | Bollinger 60 bars, z = 2 "arbitrarily", CAGR 42 % | p.220–222 | CONFIRMED | p.222 |
| 81 | AI: predictors 1/5/10/30/60-min; bagged tree "too high to be realistic"; SVM "quite negative returns for both train and test sets"; 1-neuron ×100 "as astounding as" | p.223 | CONFIRMED | p.223 |
| 82 | Order flow: BitStamp aggressor tags, µs stamps, one month; threshold 90 / exit 0; $0.097/trade, 336 trades Dec 2014, $32.54/coin, ≈ 100 %/yr; spread ≈ $0.12 → $0.06 | p.223–226 | CONFIRMED | p.224; p.226 |
| 83 | Arbitrage: Rule 610 (2005); IBM NYSE/LSE GBP.USD hedge; 2 Feb 2015 7 p.m. EST Bitfinex 239.19–239.48, btc-e 233.232–233.546 → $5.644; 20 bp/side ≈ $1; transfer 1 % ≈ $2; net ≈ $2.6; btc-e credit | p.227–228 | CONFIRMED | p.227–228 |
| 84 | Ch. 8: "Sunk cost is not a rational justification"; > $1 M AI PhD (Markoff & Lohr 2016); Porath 2015 / Kahneman 2011 / Levine 2015; "lasts as long as your cumulative profit is sitting at its high watermark"; Taleb 2014 antifragile; partners were consulting clients, investors readers; airport counters; zero-sum still supplies liquidity | p.231–235 | CONFIRMED | p.231–235 |
| 85 | "Some are, some aren't"; "finite shelf lives"; "may not even work at all out-of-sample"; two killers; "the only occasion when discretion meets algorithmic trading"; "postpone trading a short volatility strategy until the market is calm"; "at least 10 strategies trading live at any moment" | p.235 | CONFIRMED | p.235 |
| 86 | GLD–GDX: first half of 24 May 2006–1 May 2013 trains, negative test; spread "kept increasing from 2011 until 2013"; Fig. 8.1 GLD − 2.21·GDX; "great time to start trading this pair again in 2013"; GLD–USO 20-day Bollinger "continues to have positive returns"; CPPI to zero; Steenbarger quote | p.235–237 | CONFIRMED | p.235–237 |
| 87 | Capital intro list; Quantopian $250 M Steve Cohen; blog → book → consulting → partners; in-person "crucial" for ideas; separate-account pros/cons incl. "'can' doesn't mean 'should'", zero-or-one contract allocation, principal-agent; endnote 1 (6.5 %) | p.238–242 | CONFIRMED | p.238–242 |
| 88 | Back matter: about the author (QTS since 2011, MS/CS, Cornell PhD, IBM Watson); index entries "Order flow, 175, 186–195, 207–208", "Dispersion trading, 120, 142–152", "ORATS.com, daily options data, 4"; Ahmad & Wilmott 2005 title | p.251, p.253–266, p.243 | CONFIRMED | p.251; index lines; bibliography |

Cross-references to `chan-2013-algorithmic-trading.md` (CL roll "10 days", VX–ES APR 6.9 %/Sharpe 1.0), `chan-quantitative-trading.md` (Kelly 2.528, CQ p.25–26/188/122) and Natenberg pages: UNVERIFIABLE here, left untouched.

**Confidence: HIGH.** All 40+ backtest figures (Sharpe, CAGR, Calmar, drawdown, dollar P&L, accuracy percentages) and all table values match the source at the cited pages. Defects were two quotation-mark violations, one evidence statement that asserted an in-/out-of-sample classification the book does not make, and one data-window inference. Safe to cite in `docs/TEXTBOOK_DOCTRINE.md` for the options-backtest procedure (§2e candidate), event-window base rates, the RV-vs-IV sign finding, and the microstructure cost model; must not be cited for CPO.

---

## 3. Corrections applied

| File | Notes said | Page says | Cite | Action |
|---|---|---|---|---|
| part1 Ch. 1 | "lower the leverage until you are comfortable with…" in quotation marks | "I would recommend lowering the leverage until you are comfortable with the maximum drawdown in the backtest over a period that includes several financial crises." | [p.29 (13)] | Quote re-cut to the verbatim clause |
| part1 §0 | "What it is not" listed Greeks, validation, deployable strategies | Book has no "conditional parameter optimization" anywhere; "CPO" = Commodity Pool Operator | [p.238 (222)] | Added an explicit "not a source for CPO" sentence with the CQ pointer and the statement that Ch. 4 supplies the prior, not the method |
| part1 Ch. 5 Evidence | "gamma scalping on the same one year" | Only "the total annual P&L" is stated; no data window given for Example 5.4 | [p.155–156 (139–140)] | Re-tagged ⟨synthesis⟩ |
| part1 Open questions | (nothing on the two SPY GARCH windows) | Five-instrument OOS list "based on data from November 30, 2010, to March 11, 2016"; Example 5.2 trainset ends 5 Dec 2011, test set starts 6 Dec 2011 | [p.143–145 (127–129)] | Added the overlap and the unstated fit as an open question |
| part2 Ch. 5 Thesis | Every backtest is "a tenuous guide" | "quite tenuous guides to whether the strategies will be profitable in live trading"; reason "the especially large bid-ask spreads of options compared to their underlyings" | [p.136 (120)], [p.172 (156)] | Both phrases now verbatim |
| part2 Ch. 5 Key claims | GARCH lower than VIX "during the 2011 downgrade and the 2015 oil/China crashes" (presented as text) | Text says "the two financial crises in this period"; the names are Figure 5.6's labels | [p.146–148 (130–132)] | Quote made verbatim, figure-label source stated; ⟨note⟩ added on the 41.7 % window |
| part2 Ch. 5 Evidence | GARCH accuracy and RV(t+1)−RV(t) "are the only out-of-sample numbers in the chapter" | Book labels the five-instrument list "out-of-sample" without describing the fit and gives the 41.7 % over the same window without a split; it never classifies the 41.7 % as in-sample | [p.143–146 (127–130)] | Rewritten as a three-way classification: declared split / labelled OOS without described fit / single-pass full-window |
| part2 Ch. 5 Evidence | Nanex one year "(Table 5.2 — one year)" applied to gamma scalp implicitly | Gamma-scalp window not stated | [p.155 (139)] | ⟨synthesis⟩ tag added |
| part2 Ch. 5 Evidence / Open questions | Ivy DB "2007 → August 2013" beside results "2007 → end 2013" without comment | Files `SPX_200701_201308` [p.166]; results "from 2007 to the end of 2013" [p.159, p.169] | [p.159 (143)], [p.166 (150)], [p.169 (153)] | Discrepancy now stated in Evidence and listed as an open question |
| part2 Ch. 5 Disagreements | "short volatility position … positive vega and negative theta" in quotation marks | "Though the mean reversion part of the strategy is short volatility, at any moment the static portfolio has positive vega and negative theta." | [p.154 (138)] | Verbatim sentence substituted; reading corrected (the hedge, not the MR leg) |
| part2 Open questions | "the CL event and gamma-scalp numbers rest on one year of Nanex data and 'should be treated as a parameter to be optimized' for tenor, entry and exit times" | Only the tenor is the subject of that quote; entry/exit are "free parameters to be optimized, too"; gamma-scalp window unstated | [p.151 (135)] | Sentence split accordingly |
| part2 §0 | (no statement on CPO) | Book has no CPO; `INDEX.md` and `sources/INVENTORY.md` say this file holds "the CPO doctrine in full" | [p.238 (222)] | Added the "does not contain CPO" statement naming the two repo files that need correcting |

Totals — part1: 84 checked, 79 confirmed, 1 corrected (quote), 2 re-tagged, 1 framing clarification, 0 deleted, 0 `[OCR uncertain]`. part2: 88 checked, 82 confirmed, 2 corrected (quotes), 1 rewritten (unsupported evidence classification), 1 re-tagged, 2 open-question additions, 0 deleted, 0 `[OCR uncertain]`.

---

## 4. In-sample / out-of-sample status of every quoted backtest figure (as the book states it)

| Figure | Where | Status in the book |
|---|---|---|
| Ex. 2.1 CAGR 242 %, Sharpe 3.7 | p.48 | in-sample (first half); OOS "negative" |
| Ex. 2.2 CAGR 12.3 %, Sharpe 1.7, DD 7.6 % | p.52 | out-of-sample (second half) |
| 112-factor CAGR 48 % | p.53 | in-sample; OOS negative |
| ROE+BM 9.3 %/1; ROE 20.2 %/1.3; quintile −9.2 % | p.54–57 | out-of-sample (Jul 2010–2013) |
| Statistical factors 15.6 %/1.4 | p.66, 69 | rolling 252-day fit, next-day prediction — "Out-of-sample" per Fig. 2.4 title |
| DTC 5.8 %/1.1; liquidity reversed 8.4 % | p.64–65 | single pass, no split |
| AR(10) 158 %; ARMA(2,5) 60 % | p.78, 81 | out-of-sample (12 Aug 2014–3 Aug 2015) |
| VAR(1) 48 %/0.9 | p.85 | out-of-sample (2013) |
| SSM moving average; EWA–EWC Kalman | p.90–96 | train vs test shown; test negative |
| All Ch. 4 SPY numbers (0.4/0.1; 10.6/0.7; 3.9/0.5; −7.2; 0.6/0.11; 7.2/0.5; 1.5/0.2; 4.8/0.4; 13.3/0.8; HMM 1 %; NN tables) | p.103–124 | test set 16 Sep 2009–2 Jun 2014, with in-sample companions stated |
| SPX components 2.3 %/0.9; −0.7 %/−0.4 | p.127 | out-of-sample |
| Fundamental stepwise 4 %/1.1 | p.130 | called "out-of-sample" but features selected on 2007–2013 (whole sample) — both notes flag this |
| Table 5.1 (7.2 %/17.8 %; −86.3 %/−91.8 %; 0.084/0.19) | p.138 | single pass, Kelly leverage estimated on the same 2004–2015 window |
| VX–ES Calmar 0.55; XIV–SPY 0.97 vs 0.41 | p.139, 141 | single pass; hedge ratio 0.3906 from pre-June-2010 regression |
| GARCH 72 %/69 % | p.145 | declared train/test |
| GARCH 66/67/59/60/62 % | p.143 | labelled "out-of-sample", fit not described |
| RV(t+1)−RV(t) 81 %, Calmar 1.9 | p.145 | "On the test set used in the GARCH model above" |
| RV(t+1)−VIX(t) 41.7 %, Calmar 0.5 | p.146 | no split stated |
| EIA straddles (−$27,110; −$36,060; +$13,270/$4,050; +$10,640/$3,410; +$9,750/$2,950) | p.149–150 | single pass, one year, "very flimsy evidence" |
| Gamma scalp (negative; +$6,370/$9,400) | p.155 | single pass, window unstated |
| Dispersion 19 %, Calmar 0.4, DD 51 % | p.159 | single pass 2007–2013 |
| IV cross-sectional 1.1 %/day | p.169 | single pass 2007–2013 |
| ES order flow $300/$762.50; BVC −$3,975/$400 | p.207–210 | one day, threshold chosen on that day |
| BTC AR(16) 40,000; ARMA 3.9; Bollinger 42 % | p.219–222 | test set 3 Sep 2014–15 Jan 2015 (Bollinger untrained) |
| BTC order flow $0.097/trade | p.224, 226 | one month, threshold 90 not said to be trained |

Both notes files now represent this classification correctly.

---

## 5. Open questions (not resolvable from the text)

1. The fit behind the five-instrument "out-of-sample" GARCH accuracy list (SPY 66 % etc., 30 Nov 2010–11 Mar 2016) is not described; the window overlaps Example 5.2's trainset (to 5 Dec 2011). Whether it is a rolling re-estimation or a different single split is unknown. Same for the RV(t+1)−VIX(t) 41.7 %.
2. Dispersion / IV cross-sectional results are stated "from 2007 to the end of 2013" while the Ivy DB files loaded are `SPX_200701_201308`; the last four months of 2013 may or may not be in the result.
3. The gamma-scalp backtest window is never stated (only "annual P&L").
4. Chan says the book "discuss[es] that in Chapter 2" for allocation across strategies [p.235]; it is in Chapter 1. Not in the notes; recorded here only.
5. Repo-level (outside write scope): `INDEX.md` line 14 and `sources/INVENTORY.md` row 10 describe `chan-machine-trading-part2-ch05-08.md` as containing "the CPO doctrine in full". It contains none; the maintainer should edit both lines to point CPO at `chan-quantitative-trading.md` [CQ p.138–146].

---

## 6. Verdicts

- `chan-machine-trading-part1-ch01-04.md` — **HIGH confidence; safe to cite** in `docs/TEXTBOOK_DOCTRINE.md` for options-data and options-backtest mechanics, the Ch. 4 ML-overfitting evidence, factor-model method, and the Calmar/Kelly/min-variance rules. Not a CPO source.
- `chan-machine-trading-part2-ch05-08.md` — **HIGH confidence; safe to cite** for the options-backtest procedure (chain filter, bid/mid/ask trio, gross-market-value accounting, no dividend adjustment), the EIA event-window base rates, the RV-vs-VXX sign finding, and the Ch. 6 cost/order-type model. Not a CPO source; the Ch. 5 Evidence line now states which figures carry a declared split.
