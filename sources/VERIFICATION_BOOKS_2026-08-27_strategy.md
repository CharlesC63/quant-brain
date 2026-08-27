# Verification — book distillations (strategy-design / portfolio-and-ml / backtesting) — 2026-08-27

Adversarial check of four distillations against their paged source text (`/tmp/books/<book>/pages.txt`, "=== PAGE n ===" = PDF index). Method: per notes file, the numeric/formula/procedure claims named in the brief plus four eval answers, each read at the cited page ±2. Verdicts: CONFIRMED / WRONG / MISCITED / UNVERIFIABLE. Fixes applied in place with minimal edits.

Files checked:
- `domains/strategy-design/books/chan-2013-algorithmic-trading.md` ← `/tmp/books/chan2013/pages.txt` (225 pp.) · `evals/chan-2013.md`
- `domains/strategy-design/books/chan-quantitative-trading.md` ← `/tmp/books/chanqt/pages.txt` (220 pp., 1–27 genuine) · `evals/chan-qt.md`
- `domains/portfolio-and-ml/books/mlam-2020.md` ← `/tmp/books/mlam/pages.txt` (150 pp.) · `evals/mlam.md`
- `domains/backtesting-and-validation/books/pardo-evaluation-optimization.md` ← `/tmp/books/pardo/pages.txt` (175 pp.) · `evals/pardo.md`

---

## 1. Chan (2013) *Algorithmic Trading* — 19 checks: 18 CONFIRMED, 1 MISCITED (fixed), 0 WRONG

| # | Claim (as in notes) | Cited | Verdict | Source evidence |
|---|---|---|---|---|
| 1 | OU dy = (λy + μ)dt + dε (2.5); E(y(t)) = y₀e^{λt} − (μ/λ)(1 − e^{λt}) (2.6); half-life = −log(2)/λ; look-back = small multiple of half-life; λ > 0 → don't trade MR | p.64–65 | CONFIRMED | p.64 eq. 2.5; p.65 eq. 2.6 and "half-life of decay equals to −log(2)/λ", "setting the look-back to equal a small multiple of the half-life is close to optimal" |
| 2 | Half-life regression `ols(deltaY,[ylag ones])`, halflife = −log(2)/β(1); USD.CAD ≈ 115 days | p.66 | CONFIRMED | p.66 code and "The result is about 115 days" |
| 3 | USD.CAD ADF −1.84 vs 10 % crit −2.594; Hurst H = 0.49 "weakly mean reverting"; VR pValue 0.367, h = 0 | p.62–64 | CONFIRMED | p.62 (−1.840744; crit −3.458/−2.871/−2.594); p.63 H = 0.49; p.64 pValue 0.367281 |
| 4 | EWA–EWC CADF −3.64 vs 5 % crit −3.359; Johansen trace 19.983 vs 99 % crit 19.935; EWA–EWC–IGE eigenvalues 0.0112/0.0087/0.0030, eigenvector (−1.0460, 0.7600, 0.2233), half-life 23 vs 115; APR 12.6 %, Sharpe 1.4 | p.72–78 | CONFIRMED | p.72 (−3.64346635; −3.880/−3.359/−3.038); p.74 trace row; p.75 eig/evec; p.76 "23 days … 115 days"; p.78 "APR = 12.6 percent with a Sharpe ratio of 1.4" |
| 5 | Hurst/VR vs lag-correlation grid: TU Table 6.1 cells (60,10) 0.17/0.017; (60,25) 0.26/0.023; (250,10) 0.18/0.019; (250,25) 0.27/0.024; (250,60) 0.42/0.022; (250,120) 0.51/0.062; H = 0.44 | p.154–155 | CONFIRMED | p.155 table: 0.1718/0.0169, 0.2592/0.0228, 0.1784/0.0185, 0.2719/0.0238, 0.4245/0.0217, 0.5112/0.0617 |
| 6 | Bollinger MR: enter |z| > entryZscore, exit at exitZscore (0 = mean, −entryZ = flip); shorter look-back/smaller thresholds → more trades, "generally higher profits"; GLD–USO entryZ 1/exitZ 0: APR 17.8 %, Sharpe 0.96; `longsEntry = z < −entryZ; longsExit = z ≥ −exitZ` | p.88–90 | CONFIRMED | p.88 text; p.89 code (`longsEntry=zScore < -entryZscore; longsExit=zScore >= -exitZscore`); p.90 "APR = 17.8 percent, and Sharpe ratio of 0.96" |
| 7 | Buy-on-gap rules 1–4 (open − prior low < −1 × 90-day C2C sd; open > 20-day MA; buy 10 lowest; exit close); APR 8.7 %, Sharpe 1.5, May 11 2006 – Apr 24 2012; survivorship-biased S&P 500; author's live version lacked rule 2, faded from 2009; short mirror APR 46 %, Sharpe 1.27; "signal noise" / ARCA pre-open | p.111–113 | CONFIRMED | p.111 rules; p.112 code + "8.7 percent … 1.5 from May 11, 2006, to April 24, 2012"; p.113 "does not include rule 2 … 2009 onward", "APR is 46 percent and the Sharpe ratio is 1.27", signal noise |
| 8 | PEAD: enter at open if |C2O return| ≥ 0.5 × 90-day sd of C2O, exit close; APR 6.7 %, Sharpe 1.5, Jan 3 2011 – Apr 24 2012; divisor 30 (mild look-ahead); ×4 leverage ≈ 27 %; overnight returns negative on average | p.176–180 | CONFIRMED | p.179 code (`retC2O >= 0.5*stdC2O`, `/30`) and result; p.180 "at least four times … close to 27 percent", "overnight returns are negative on average" |
| 9 | PEAD bullet quoted the drift "used to last several days … now lasts barely until the market closes" under [p.176–180] | p.176–180 | **MISCITED → FIXED** | The sentence is on **p.171 (153)** (Ch. 6 momentum pros/cons): "price momentum driven by earnings announcements used to last several days. Now it lasts barely until the market closes." p.180 says only that older studies showed PEAD "lasted more than a day". Edit: tag moved to [p.171 (153)] in the Ch. 7 PEAD bullet. |
| 10 | Roll-return momentum: lagged roll return > 3 % annualized threshold → TU APR 2.5 %, Sharpe 2.1, DD 1.1 %, Jan 2 2009 – Aug 13 2012; corn fails "despite having the largest roll return"; CL MR+momentum (< 30 days ago, > 40 days ago) APR 12 %, Sharpe 1.1; MR filter adds IBX, KT, SXF, US, CD, NG, W | p.158 | CONFIRMED | p.158 verbatim |
| 11 | Leveraged ETF close effect: buy DRN if return prior close → 15 min before close > +2 % (sell < −2 %), exit at close; APR 15 %, Sharpe 1.8, Oct 12 2011 – Oct 25 2012; AUM $19B Jan 2009; 1 % SPX move ≈ 17 % of MOC volume (Cheng & Madhavan) | p.181–182 | CONFIRMED | p.181–182 verbatim |
| 12 | Kelly f = m/s² (8.1); estimation-error asymmetry → half-Kelly; "best viewed as an upper bound"; Russell 1000/2000 Kelly ≈ 1.8 vs 3× ETFs | p.190–191 | CONFIRMED | p.190 eq. 8.1 and text; p.190–191 Russell/Direxion |
| 13 | F = C⁻¹M (8.2); g = FᵀCF/2 (8.3); Ex 8.2: 30 %/26 % and 60 %/35 %, Kelly 4.4 and 4.9, g = 2.1; F_max = 2 → 0.95/1.05 gives g = 0.82, all-in on strategy 2 gives 0.96 | p.191–193 | CONFIRMED | p.191 eq. 8.2; p.192 "4.4 and 4.9 … g = FᵀCF/2 = 2.1"; p.193 "0.95 and 1.05 … 0.82 … optimized g is 0.96" |
| 14 | g(f) = ⟨log(1 + fR)⟩ (8.5); text layer prints Gaussian case as "fm − f²m²/2" (notes flag as typo for f²s²/2); `pearsrnd` 100,000 draws; AUD/CAD Kelly 18.4, MC optimum ≈ 19, ruin above 1/0.0331 = 30.2; historical optimization also 18.4 | p.193–196 | CONFIRMED | p.193 "g(f) = fm − f²m²/2"; p.194 "Kelly leverage is 18.4 … 100,000 random returns"; p.195 "optimal f of 19 … 1/0.0331 = 30.2" |
| 15 | Max DD vs leverage: f = 19.2 → −0.999; 9.6 → −0.963; ÷7 → ≈ 2.7 → ≈ −0.5; historical returns ÷1.5 (13) for DD < −0.49 | p.197–198 | CONFIRMED | p.197–198 verbatim |
| 16 | CPPI: trade D at Kelly f, 1 − D in cash, reset at HWM; growth 0.002484 vs 0.002525/day (D = 0.5); DD < 0.5 vs 0.9 for half-Kelly; Box 8.6 update `g += log(1 + r·D·f·(1+dd)); dd = min(0,(1+dd)(1+r)−1)`; single-strategy only; gaps → OTM options | p.198–200 | CONFIRMED | p.199 numbers + Box 8.6; p.200 single-strategy and gap caveats |
| 17 | VIX > 35 prior day: buy-on-gap 8.7 %/1.5 → 17.2 %/1.4; FSTX gap 13 %/1.4 → 2.6 %/0.16; TED 457 bp; ONN/OFF 7 months history | p.202–203 | CONFIRMED | p.202–203 verbatim |
| 18 | VX in contango ~¾ of the time, average roll ≈ −50 %/yr (Simon & Campasano); VIX ADF-stationary, back-adjusted VX not | p.140 | CONFIRMED | p.140 "contango around three fourths of the time … annualized –50 percent" |
| 19 | Ex 8.1 constant leverage: $100K at f = 5 → lose $10K → sell $40K more | p.188–189 | CONFIRMED | p.188–189 ("liquidate a further $40K") |

Eval spot-checks (`evals/chan-2013.md`):

| Q | Answer content | Verdict | Page |
|---|---|---|---|
| Q1 | Gaussian test stat = Sharpe·√n; critical values 1.282 / 1.645 / 2.326 / 3.091 | CONFIRMED | p.35 Table 1.1 |
| Q2 | Three nulls; TU example 2.93 > 2.326; 1,166/10,000; 0/100,000 | CONFIRMED (2.93 is printed on p.36, inside the cited p.34–40 range) | p.36, p.38, p.39 |
| Q22 | AUD/CAD Johansen strategy APR 11 %, Sharpe 1.6, Dec 18 2009 – Apr 26 2012; AUD.CAD with rollover 6.2 %/0.54; 3× Wednesday rollover, Thursday for USD.CAD/USD.MXN | CONFIRMED | p.130, p.133, p.131 |
| Q24 | CL 12-month log spread half-life 36 days, APR 8.3 %/Sharpe 1.3; VX back/front ratio APR 17.7 %/1.5 from Oct 27 2008 | CONFIRMED | p.142–143, p.145 |
| Q38 | DD-vs-leverage numbers and CPPI | CONFIRMED | p.197–199 |

**Template audit (chan-2013)** — headers present per chapter (Thesis / Key claims / Formulas / Procedures / Evidence / Applicability / Disagreements):
- Ch. 1: all present (+ "When not to backtest", "Eval questions" pointer).
- Ch. 2, Ch. 3: all present.
- Ch. 4: **missing "Formulas"** (eq. 4.1 lives inside Key claims).
- Ch. 5: **missing "Evidence"**.
- Ch. 6: **missing "Evidence"**.
- Ch. 7: **missing "Formulas"** (no equations in the chapter; a "None" line would close the template).
- Ch. 8: **missing "Procedures" and "Evidence"** (Box 8.6 and the Monte Carlo recipe are under Formulas/Key claims).
- Cross-chapter synthesis: present. Open questions: present.
Listed only; not rewritten.

**Confidence: HIGH.** Every number checked matches the source; the single defect was a quote placed in the wrong chapter, now re-tagged.

---

## 2. Chan *Quantitative Trading* 2nd ed. — stub — 16 checks: 16 CONFIRMED, 0 WRONG, 0 MISCITED

Source audit reproduced independently: pp.1–4 spam cover sheets ("Turn Your Study Notes Into Cash", "Similar Ebooks & Learning Resources"), pp.5–27 genuine front matter (p.10 copyright © 2021, ISBN 9781119800064 hb / 9781119800088 ePDF / 9781119800071 ePub), pp.28–220 English/Hungarian word-salad filler with no book content. The stub states the source is incomplete in its title, its Source line, a boxed STATUS paragraph, a §1 audit table, and the §3 chapter headers ("body NOT PRESENT") — the incompleteness is unmistakable.

| # | Claim | Cited | Verdict | Evidence |
|---|---|---|---|---|
| 1 | Contents: Ch. 2 sections/pages (working hours 14, programming 15, capital 15, goal 19; benchmark 20, drawdown 23, costs 24, survivorship 26, change over years 27, snooping 28, radar 30) | p.13–14 | CONFIRMED | p.13–14 contents |
| 2 | Ch. 3: platforms Excel 34 / MATLAB 34 / Python 36 / R 38 / QuantConnect 40 / Blueshift 40; performance measurement 47; look-ahead 58; snooping 59; costs 72; refinement 77 | p.14 | CONFIRMED | p.14 |
| 3 | Ch. 5 sections 93/95/98/101/103/104; Ch. 6 109/120/124/125/125/125, Kelly appendix 131 | p.15 | CONFIRMED | p.15 |
| 4 | Ch. 7 eight sections 134/137/147/160/169/174/186/188 | p.15 | CONFIRMED | p.15 |
| 5 | 1st-ed strategies traded live since 2009, "true out-of-sample backtests", "many still work" | p.17–18 | CONFIRMED | p.17–18 |
| 6 | Alpha decay = competition or "equally often" regime shift; Lo (2019) "Adapt and evolve your strategies, or watch them die"; "The market is not stationary; why should your strategies be?" | p.18 | CONFIRMED | p.18–19 |
| 7 | Metalabeling as the key to AI/ML; private track record vs public market SNR | p.18 | CONFIRMED | p.18 |
| 8 | "most agonizing decision … ultimately a discretionary decision"; one hour a day on Twitter | p.19 | CONFIRMED | p.19 |
| 9 | Chapter-by-chapter 2nd-ed changes incl. Ch. 3 backtest-length/paper-trading rule and snooping→live-Sharpe technique; Ch. 6 loss aversion not a bias; Ch. 7 CPO, PCA >10× faster | p.19–20, p.17 | CONFIRMED | p.19–20; "more than 10x faster" p.17 |
| 10 | Acknowledgments: Belov & Ciobanu, CPO in Example 7.1, PCA in Example 7.4 | p.27 | CONFIRMED | p.27 |
| 11 | "over 80 percent of the equity trading volume (Economist, 2019)" | p.21 | CONFIRMED | p.21; ref p.25 (Oct 5 2019 "March of the Machines") |
| 12 | $100,000 before $100 million; Thorp and Simons started with own money | p.21–22 | CONFIRMED | p.21–22 |
| 13 | Background needed; MATLAB "costs about as much as Microsoft Office"; all three languages | p.23 | CONFIRMED | p.23 |
| 14 | Options excluded → Chan (2017) | p.24 | CONFIRMED | p.24 |
| 15 | Chapter order = steps to set up the business; code at epchan.com/book, password in a later chapter; signed October 2020 | p.24–25 | CONFIRMED | p.24–25 |
| 16 | §1 audit rows (spam pp.1–4; title/copyright pp.5–12; contents 13–16; prefaces 17–25; ack. 27; filler 28–220) | p.1–220 | CONFIRMED | page-length scan: pp.5, 6, 12, 26 empty; 28–220 filler |

Eval spot-checks (`evals/chan-qt.md`): Q1 (metalabeling, p.18) CONFIRMED; Q7 (options → Chan 2017, p.24) CONFIRMED; Q8 (80 %, Economist Oct 5 2019, p.21/p.25) CONFIRMED; Q10 (Ch. 7 section pages, p.15) CONFIRMED.

**Confidence: HIGH for what is claimed** (front matter only). The stub cites nothing from the missing body. The `pdfinfo` metadata line (Creator/Author/date) in §1 and eval Q16 cannot be checked from the text layer — UNVERIFIABLE, not load-bearing.

---

## 3. López de Prado (2020) *Machine Learning for Asset Managers* — 22 checks: 20 CONFIRMED, 1 UNVERIFIABLE, 1 N/A, 0 WRONG, 0 MISCITED

Note: the brief's item "the seven reasons ML funds fail / the meta-strategy paradigm" is AFML (2018) ch. 1 material; it does not appear in MLAM (grep: no "meta-strategy", no "reasons … fail") and the notes correctly do not claim it. Marked N/A.

| # | Claim | Cited | Verdict | Evidence |
|---|---|---|---|---|
| 1 | Flash-crash anecdote: ~12:30 ET flatten, ~14:30 ET ~10 % plunge, 75,000 E-mini contracts | p.8–9 | CONFIRMED | p.8 "around 12:30 … around 14:30 ET"; p.9 "75,000 E-mini" |
| 2 | Web of Science 2018-11-26: 89 of 13,772 (0.65 %); biology 10.05 %; analytical chemistry 15.34 % | p.20–21 | CONFIRMED | p.20–21 |
| 3 | MP PDF f[λ] = (T/N)·√((λ₊−λ)(λ−λ₋))/(2πλσ²), λ± = σ²(1 ± √(N/T))²; noise = [0, λ₊] | p.30 | CONFIRMED (structure) | OCR garbles the display equation but the fragments ("λ₊ = σ²(1+√N/T)²", "eigenvalues λ ∈ [0, λ₊] with noise") match; notes state formulas were re-read from page images |
| 4 | Fit on 1000-col/100-factor matrix: nFacts0 = 100; σ² ≈ 0.6768 → 32.32 % signal | p.34 | CONFIRMED | p.34 |
| 5 | Min-variance RMSE 4.95E-03 / 3.45E-03 / 1.99E-03 / 1.70E-03; −59.85 % / −30.22 % / −65.63 %; max-Sharpe 9.48E-01 / 2.77E-01 / 5.27E-02 / 5.17E-02; −94.44 % / −70.77 % | p.40–42 | CONFIRMED | p.41 table + text; p.42 table + text |
| 6 | Distance metrics: NMI examples corr ≈ 1 (0.9999)/NMI 0.89; 0.995 for y = 10x + e; |x| case corr −0.008, NMI ≈ 0.64 | p.54–56 | CONFIRMED | p.54 "0.995"; p.55 figure "corr=0.9999 nmi=0.8907"; p.56 "0.64", figure "corr=-0.008" |
| 7 | ONC Monte Carlo: N ∈ {20,40,80,160}, M = 2, K = 3,6,… up to N/2, 1,000 draws; ratio ≈ 1 | p.68–69 | CONFIRMED | p.68 text; "0.98–1.06" are the y-axis labels of Fig 4.4 on p.69 (figure reading, not a printed statistic) |
| 8 | Fixed-horizon label three faults; triple-barrier; trend-scanning t-value | p.72–75 | CONFIRMED | p.72–75 |
| 9 | Meta-labeling example precision 60 %/recall 90 % → 70 %/70 %, higher F1 | p.75 | CONFIRMED | p.75 |
| 10 | Bet size m = 2Z[z] − 1; ensemble m = 2t_{n−1}[t] − 1 | p.76–77 | CONFIRMED | p.76 "m = 2Z[z] − 1"; p.77 "m = 2t_{n−1}[t] − 1" |
| 11 | Logit p-values: only I_1, R_29, R_27, I_3 significant; noise ranked 9, 11, 14, 18, 26; fourteen least-important not noise | p.82 | CONFIRMED | p.82 |
| 12 | MDA definition (shuffle one feature, CV score before/after; unbounded; k-fold average) | p.87 | CONFIRMED | p.87 |
| 13 | Snippet 6.3 line `imp = (scr0 − scr1)/(−scr1)` | p.88 | UNVERIFIABLE | Code snippets are not in the OCR text layer; the formula matches the published snippet but cannot be confirmed from `pages.txt` |
| 14 | NegAL and PWA definitions; PWA = accuracy when all p_n = 1; punishes confident errors more than accuracy, less than log-loss; joint work with Cohn, Lock, Zeng | p.88–89 | CONFIRMED | p.88–89 |
| 15 | NCO RMSE: 7.95E-03 / 8.89E-03 vs 4.21E-03 / 6.74E-03; 52.98 % / −47.02 %; LW +11.81 %; shrink+NCO −15.30 %; max-Sharpe 7.02E-02 / 6.54E-02 vs 3.17E-02 / 5.72E-02; −54.83 %; −18.52 % | p.107–109 | CONFIRMED | p.107–109 |
| 16 | FDR example θ = 1/99, α = .05, β = .2 → ≈ 58 positives, ≈ 50 false, FDR 86.09 % | p.112 | CONFIRMED | p.112 "86.09% (roughly 50/58)" |
| 17 | False Strategy theorem: E[max] of K = 1,000 noise trials = 3.26; theorem error ≈ +0.7 % max, std < 0.5 % | p.117–119 | CONFIRMED | p.117, p.118, p.119 |
| 18 | E[K] from ONC: 6,385 backtests → 4 clusters, "conservative estimate" | p.120–121 | CONFIRMED | p.120 |
| 19 | FWER example: ŜR 0.0791, skew −3, kurt 10, T = 1,250 → ẑ ≈ 2.4978, α ≈ 0.0062; E[K] = 10 → α_K ≈ 0.0608; 0.0261 if Normal; annualized ≈ 1.25 | p.124 | CONFIRMED | p.124 |
| 20 | Power example: SR* ≈ 0.0632, θ ≈ 1.9982, β ≈ 0.6913, β_K ≈ 0.0249, > 97.5 % detected | p.126 | CONFIRMED | p.126 |
| 21 | "Seven reasons ML funds fail / meta-strategy paradigm" | — | N/A | AFML content; not in this book, not claimed in the notes |
| 22 | Cross-chapter anchors (32 %, 3.26, 86 %) | — | CONFIRMED | derived from #4, #17, #16 |

Eval spot-checks (`evals/mlam.md`): Q3.4 (NMI numbers, p.54–56) CONFIRMED; Q4.5 (ONC MC design, p.68–69) CONFIRMED; Q5.5 (60/90 → 70/70, p.75) CONFIRMED; Q6.2 (logit p-value results, p.82) CONFIRMED.

Template note: Ch. 2–8 use "Formulas / definitions" as the first content header and omit a separate "Key claims" header (Ch. 1 has it); every chapter has Thesis, Procedures, Evidence quoted, Applicability, Disagreements; synthesis and open questions present.

**Confidence: HIGH.** All printed numbers match. Formulas rely on the author's image re-read where OCR is garbled; the fragments visible in the text layer are consistent in every case checked.

---

## 4. Pardo (1992) *Design, Testing, and Optimization of Trading Systems* — 20 checks: 20 CONFIRMED, 0 WRONG, 0 MISCITED

| # | Claim | Cited | Verdict | Evidence |
|---|---|---|---|---|
| 1 | Trading window = 1/8 … 1/4 of the test window; 24-month → 3–6 months | p.67 | CONFIRMED | p.67 "between 1/8 and 1/4 of the test window size … 3 … and 6 months" |
| 2 | WF trading window ≈ 10–20 % of optimization window; 2 yr → 3–6 mo; 1 yr → 1–2 mo; 6 mo → 2–4 wk; window length "estimated empirically" by several WFAs | p.120–121 | CONFIRMED | p.120–121 |
| 3 | Pass criteria: overall profit, WFE ≥ 50 %, ≥ 50 % of WF tests profitable; invalidated by any win/run/period > 50 % of net profit | p.34 | CONFIRMED | p.34 |
| 4 | "good if … WFE of at least 50 %. The closer … to 100 %, the better" | p.156 | CONFIRMED | p.156 |
| 5 | Table 7-1: nine rows of optimization P&L / DD / R/R / WF P&L / WFE; total $151,105; averages $83,782 / $10,521 / 8.1 / $16,789 / 162 %; row-1 R/R prints 1.7, text says 7.7; per-window WFE (20,265/.5)/(47,390/4) = 342 % | p.126–128 | CONFIRMED | p.127 table and text |
| 6 | Aggregate WFE: "$745,040/36 years = $20,945" is a typo — rows sum to $754,040, 754,040/36 = 20,945.6 (745,040/36 would be 20,695.6); WF $151,105/4.5 = $33,579; 160 %; $10,000 → ≈ $16,000 | p.128 | CONFIRMED (typo verified arithmetically) | p.128 |
| 7 | Post-optimization DD > 150 % of optimization DD = trouble; 1.5 × $10,521 = $15,782 | p.128 | CONFIRMED | p.128 |
| 8 | Plateau rule: robust hilltop erodes "by 5 % or 10 %"; spikes = worst case; 2-variable ideal = concentric circles | p.92–93 | CONFIRMED | p.93 |
| 9 | Neighbour smoothing (P_{k−1}+P_k+P_{k+1})/3: (12,500 − 500 + 3,000)/3 = 5,000 vs (7,000 + 6,500 + 5,000)/3 = 6,167 | p.89 | CONFIRMED | p.89 |
| 10 | "at least 30 [trades] per sample, and the more the better" | p.111 | CONFIRMED | p.111 |
| 11 | "Trading simulations should be at least five years"; "Ten years … very good. Five years … minimum"; at least one bull, bear, sideways | p.59, p.103 | CONFIRMED | p.59, p.103 |
| 12 | df = signals − rules; Minimum df = 10 × (Rules + Conditions); 30-day MA needs ≥ 300 days ("a factor of 10"); OHL adds nothing | p.65–66 | CONFIRMED | p.65–66 |
| 13 | Grid 8 × 20 × 21 × 21 = 70,560 tests = 19.6 h; 15 × 49 × 51 × 51 = 1,911,735 = 531 h = 22.13 days; 133 tests = 2.2 min | p.74–76 | CONFIRMED | p.75 (133 tests), p.76 (70,560; 1,911,735) |
| 14 | PROM = [AW × (#WT − √#WT) − AL × (#LT + √#LT)]/Margin; worked 25 W / 15 L / $25,000 / $10,000 / $10,000 margin → 150 % naive; 20 / 19 / $20,000 / $12,667 → 73.3 %; the one-line OCR prints "#LT −" | p.85–87 | CONFIRMED | p.86 (itemized "#LT + √#LT" and 15 + √15 = 19 confirm the plus); p.87 two stricter variants |
| 15 | System stop-loss = max DD × safety factor; example $5,000 × 2 = $10,000 on $30,000; "many professional traders … 3 times" → $15,000; required capital = margin + system stop-loss ($5,000 + $15,000 = $20,000) | p.159–161 | CONFIRMED | p.159–161 |
| 16 | Volatility scaling: $4,000 at 4-pt daily vol → $6,000 at 6 pts | p.160 | CONFIRMED | p.160 |
| 17 | Harmonized: required capital = system stop-loss ÷ capital stop-loss % = $15,000/0.40 = $37,500 | p.161 | CONFIRMED | p.161 |
| 18 | Fifteen profile statistics (annualized profit … maximum equity run-up) | p.162–163 | CONFIRMED | p.162–163 numbered list 1–15 |
| 19 | Trade-profile statistics < 50 % or > 150 % of test profile "must be explained"; summary restates system stop-loss as margin + max equity DD × safety factor | p.167 | CONFIRMED | p.167 |
| 20 | Test-run significance: top 1 % significant / 5 % marginal by chance; ≥ 20 % profitable; examples 3.7 % / 22.4 % / 67.1 % | p.89–90 | CONFIRMED | p.89–90 |

Eval spot-checks (`evals/pardo.md`): Q16 ($90 = $40 + $50; $20,000 → $19,100, 4.5 %; 200 trades → −$8,000, p.53) CONFIRMED; Q28 (1/2/5 years; annual profit = margin; risk ≤ annual profit, p.99–100) CONFIRMED; Q36 (required-capital ladder $25,000 / $40,000 / $55,000 / $42,500 = $7,500 + $30,000, p.133–134 — the book's own inputs shift between $15,000 and $10,000 drawdown across the ladder; the notes reproduce the printed figures faithfully) CONFIRMED; Q44 (SE 31.6 / 14.1 / 10 / 5.7 %; 50 trades adequate; 67 % ⇔ mean − 1 SD > 0, p.150–152) CONFIRMED.

Template audit: every chapter (1–10) carries Thesis, Key claims, Formulas, Procedures, Evidence quoted, Applicability, Disagreements; synthesis and open questions present.

**Confidence: HIGH.** Figure-derived numbers the notes already flag "[OCR uncertain]" (Figure 2-3, 2-5, 6-6/6-7, 10-1–10-4) were not re-checked beyond the flags and remain as flagged.

---

## Fixes made (1)

| File | Change |
|---|---|
| `domains/strategy-design/books/chan-2013-algorithmic-trading.md`, Ch. 7 PEAD bullet | Moved the "used to last several days … now lasts barely until the market closes" quote out of the [p.176–180] tag and re-tagged it [p.171 (153)] (Ch. 6), leaving the PEAD result/overnight/×4 claims under [p.176–180]. No other text changed. |

No WRONG verdicts; no eval answers needed correction.

## Unverifiable items (2)

1. MLAM Snippet 6.3 line `imp = (scr0 − scr1)/(−scr1)` [p.88] — code blocks are absent from the OCR layer (consistent with the published snippet; left as is).
2. Chan-QT §1 / eval Q16 `pdfinfo` metadata (Creator "LibreOffice Writer 7.6.4.1", Author "Benjamin Russell", 2024-12-17) — not recoverable from `pages.txt`; the visible symptoms (spam cover pages, blank filler 28–220) are confirmed.

## Counts

| File | Claims checked | CONFIRMED | WRONG | MISCITED | UNVERIFIABLE | N/A | Evals checked | Fixes |
|---|---|---|---|---|---|---|---|---|
| chan-2013-algorithmic-trading.md | 19 | 18 | 0 | 1 (fixed) | 0 | 0 | 5 (all confirmed) | 1 |
| chan-quantitative-trading.md | 16 | 16 | 0 | 0 | 0 (+1 metadata note) | 0 | 4 (all confirmed) | 0 |
| mlam-2020.md | 22 | 20 | 0 | 0 | 1 | 1 | 4 (all confirmed) | 0 |
| pardo-evaluation-optimization.md | 20 | 20 | 0 | 0 | 0 | 0 | 4 (all confirmed) | 0 |
| **Total** | **77** | **74** | **0** | **1** | **1** | **1** | **17** | **1** |

Overall confidence: HIGH for all four files. Open template gaps listed for chan-2013 (Ch. 4 Formulas; Ch. 5/6 Evidence; Ch. 7 Formulas; Ch. 8 Procedures + Evidence) are structural, not factual.
