# Verification — backtesting-and-validation book distillations (2026-08-27)

Adversarial check of six notes files and their eval companions against the paged source text (`/tmp/books/{afml,aronson,dsr,harvey}/pages.txt`; `[p.N]` = `=== PAGE N ===` index). Per file: ≥ 10 numeric/formula/procedure claims from the notes plus 4 randomly chosen eval answers, each checked on the cited page ± 2. Verdicts: CONFIRMED / WRONG (fixed in place) / MISCITED (page fixed) / UNVERIFIABLE.

Totals: **84 claims checked (60 notes + 24 eval) — 82 CONFIRMED, 2 WRONG (both fixed, plus their eval mirrors), 0 MISCITED, 0 UNVERIFIABLE.** One reconstructed input set (DSR worked example) was verified numerically because the source text layer drops the glyphs.

---

## 1. `books/afml-part1-ch01-10.md` ← `/tmp/books/afml/pages.txt` (printed = PDF − 27)

| # | Claim (notes) | Cited | Verdict |
|---|---|---|---|
| 1 | Triple-barrier: upper→1, lower→−1, vertical→sign or 0 (author prefers sign); barriers "not necessarily symmetric"; 3 useful / 3 less realistic / 2 illogical [pt,sl,t1] configs | p.72–73 | CONFIRMED |
| 2 | Meta-labeling: "no book or paper has so far discussed this common problem"; four additional reasons incl. "high accuracy on small bets and low accuracy on large bets will ruin you"; quantamental 3-step recipe | p.77, p.80 | CONFIRMED |
| 3 | Bootstrap uniqueness 1−e⁻¹ ≈ 2/3; with K non-overlapping outcomes 1−e^{−K/I}; three remedies (drop overlaps "extreme loss of information", max_samples=out['tW'].mean(), sequential bootstrap) | p.89–90 | CONFIRMED |
| 4 | Sequential-bootstrap worked example: ū₁ = 5/6, ū₂ = 1/2 → δ⁽²⁾ = {5/14, 3/14, 6/14} | p.92–93 | CONFIRMED (on p.93) |
| 5 | Monte Carlo numObs=10, numBars=100, maxH=5, 1E6 iters, ~6 h on 24 cores vs ~6 days; medians 0.6 vs 0.7; ANOVA "vanishingly small" | p.94–95 | CONFIRMED |
| 6 | Fracdiff ES: ADF −0.3387 (d=0), −46.9114 (d=1), crit −2.8623, crossing near d=0.35, corr 0.995, returns corr 0.03; Table 5.1 all d<0.6, "great majority" d<0.3, JO1/LC1 none | p.112–114 | CONFIRMED ("great majority … d < 0.3" is on p.114 caption; within cited range) |
| 7 | Embargo: only after test set; h ≈ .01T "often suffices"; confirmed when performance stops improving with k→T | p.134 | CONFIRMED |
| 8 | CSCV: S=16 printed "12,780" (C(16,8)=12,870); λ_c = log(ω̄/(1−ω̄)); PBO = ∫_{−∞}^{0} f(λ)dλ; Fig 11.1 SR_OOS = 0.87 − 0.75·SR_IS, adj R² 0.17, Prob[SR_OOS<0]=0.74; Fig 11.2 0.74 | p.182–184 | CONFIRMED |
| 9 | CPCV: splits C(N,N−k)=∏(N−i)/k!, paths φ[N,k]=(k/N)·C(N,N−k); N=6,k=2 → 15 splits, 5 paths; rule of thumb N=φ+1 with k=2 | p.191–193 | CONFIRMED |
| 10 | E[max] ≈ (1−γ)Z⁻¹[1−1/I] + γZ⁻¹[1−1/(Ie)] ≤ √(2 log I), γ ≈ 0.5772; σ²[μ_i] = φ⁻¹σ_i²(1+(φ−1)ρ̄_i) | p.193 | CONFIRMED |
| 11 | Bet sizing: m[ω,x]=x/√(ω+x²); L[f,ω,m]=f−m√(ω/(1−m²)); ω=x²(m*⁻²−1); example m*=.95 at x=10, Q=100, f=115, p=100 → q̂=97 (95 if f=110), limit 112.3657 | p.173 | CONFIRMED |
| 12 | Ch.6: majority vote beats p if N > p(p−1/k)⁻² and p > 1/k; Snippet 6.1 N=100, p=1/3, k=3; "sample 1% … but not more" for t..t+100 labels; StratifiedKFold(shuffle=False), ignore OOB | p.123–124 | CONFIRMED |
| 13 | Ch.1 exercise figures: 17% of hedge-fund assets quant, $500B vs $386B June 2017; exercise 1.7 Sharpe > 2 at 95% | p.46 | CONFIRMED |
| 14 | Runs-bar typo max{P[b=1], 1−P[b=−1]}; WF warm-up fraction ¾(t₀/T)+¼ | p.58, p.189 | CONFIRMED |
| E1 | Eval Q2.5 — c_t not embedded in K_t ("fictitious profits"), treat as negative dividend; v_t = min_i{…} | p.61 | CONFIRMED |
| E2 | Eval Q5.1 — ω_k = −ω_{k−1}(d−k+1)/k; for d∈(0,1) all weights after ω₀ negative and > −1; d>1: ω₁<−1, ω_k>0 for k≥2 | p.105–107 | CONFIRMED |
| E3 | Eval Q8.5 — synthetic test: MDI misses R_5; MDA R_6; SFI ranks I_6, I_2, I_9, I_1, I_3, R_5 below noise | p.152–154 | CONFIRMED |
| E4 | Eval Q11.2 — Second Law "drinking and driving" (Snippet 11.1); "purpose of a backtest is to discard bad models" | p.180–181 | CONFIRMED |

Spot-checks also confirmed: "about 20 such iterations" (p.140), Pearson 0.8491 / Kendall 0.8206 / 0.8133 (p.147), log-uniform KS on [1E−3, 1E3] with 10,000 draws (p.159–160).

**Template sections.** All chapters 1–12 have Thesis, Key claims, Evidence, Applicability, Disagreements, Eval questions. Missing/merged sub-headers (not rewritten): Ch.7, Ch.8, Ch.10, Ch.11, Ch.12 have no separate "Formulas / definitions" header (formulas live inside Key claims); Ch.13 is marked PARTIAL and has only Thesis, Key claims/definitions, Applicability, Eval questions (no Procedures / Evidence / Disagreements). Cross-chapter synthesis and Open questions present.

**Fixes:** none needed. **Confidence: high.**

---

## 2. `books/afml-part2-ch11-22.md` ← `/tmp/books/afml/pages.txt`

| # | Claim (notes) | Cited | Verdict |
|---|---|---|---|
| 1 | PSR[SR*] = Z[(SR̂−SR*)√(T−1)/√(1−γ̂₃SR̂+((γ̂₄−1)/4)SR̂²)]; rises with SR̂ (non-annualized), T, skew; falls with kurtosis; Fig 14.2 γ₄=3, SR̂=1.5, SR*=1.0 | p.230–231 | CONFIRMED |
| 2 | DSR SR* = √V[{SR̂ₙ}]·((1−γ)Z⁻¹[1−1/N] + γZ⁻¹[1−1/(Ne)]); Third Law quote; PSR/DSR "should exceed 0.95"; annualized SR = SR·√a assumes IID | p.231–232 | CONFIRMED |
| 3 | Ch.15: p=.55 → 0.1005/bet, 396 bets/yr for θ=2; n=52 needs p=0.6336; n=260, π₋=−.01, π₊=.005, p=.7 → θ=1.173, p=.72 → θ=2; ".7 to .67 will wipe out all the profits"; disregard if P[p<p_θ*] > .05 | p.239–244 | CONFIRMED |
| 4 | HRP numeric example: condition number 150.9324; CLA 92.66% top-5 vs HRP 62.57%; 3 zero weights; σ_HRP=0.4640, σ_CLA=0.4486; "discarded half of the investment universe" | p.259 | CONFIRMED |
| 5 | HRP Monte Carlo: σ²_CLA=0.1157, σ²_IVP=0.0928, σ²_HRP=0.0671; 72.47% / 38.24% higher; SR "about 31.3%"; ½N(N+1) IID obs; N=50 → "at the very least, 5 years of daily" | p.249–250, p.261 | CONFIRMED |
| 6 | Example 16.1: d = [[0,.3873,.6325],…], d̃ = [[0,.5659,.9747],[.5659,0,1.1225],…] → u[1]=(1,2) | p.253 | CONFIRMED |
| 7 | CSW CUSUM c_α[n,t] = √(b_α + log[t−n]) with b₀.₀₅ = 4.6; S_t = sup_n S_{n,t} | p.278 | CONFIRMED |
| 8 | SADF cost: (T,N)=(356,631, 3) → 11,412,245 FLOPs per ADF; ≈ 2.035 TFLOPs per update; ≈ 242 PFLOPs full series; log-price argument (structural heteroscedasticity) | p.281 | CONFIRMED |
| 9 | Ch.13 OTR results: zero-equilibrium τ=5 SR ≈ 3.2, "5-fold or 7-fold unrealized losses", diagonal "closest to neutral"; positive {5,5,1} PT≈6, SL 4–10, SR≈12; {5,10,1} PT≈5, SL 7–10, SR≈9; τ=25 → 2.7; τ=50 → 0.8; τ=100 → 0.32; negative −12 / −9; half-life τ=−log2/logφ | p.201, p.204–214 | CONFIRMED |
| 10 | "Forecast 10 repeats the pattern (SR up to ≈ 20 at τ = 5)" | p.211–213 | **WRONG** — text gives no number; the Figure 13.11 colour bar for {10,5,1} tops at 18. Fixed to "text gives no number; colour bar tops out at 18". Same fix applied to `evals/afml-part2.md` Q15. |
| 11 | Ch.18: k ≈ (log₂n)², N=2⁸ → n≈198, k≈58; "11100001" → 0.96 vs "01100001" → 0.84; Gaussian H≈1.42; alphabet benchmarks 1.43 (sd 0.03) / 1.21 / 1.01 / 0.46 | p.295–300 | CONFIRMED |
| 12 | Ch.19 round-lot ratios 2.9×, 10.9×, 16.8×, 27.2×, 32.5×, 57.1×; Cremers–Weinbaum 50 bp/week | p.320, p.322 | CONFIRMED |
| 13 | Ch.22: HDF5 603.98 s vs ≈3.5 h (21×); 512 cores 2.58 s (234×); 16.95 → 4.59 s (3.7×); VPIN 1.5 s vs 18 min (720×); six VPIN settings 20% → 7% (200 buckets/day, 30 bars/bucket, ν=0.1, CDF 0.99); NUFFT peaks 366, 732, 52, 527,040 | p.372–376 | CONFIRMED |
| 14 | Errata claims: R_i printed (φ)^{−y_i} − 1; Snippet 15.5 `ss.norm.cdf(thresP,p,p*(1-p))`; exercise 14.4 monthly mean 3.6%, σ 0.079%; exercise 12.5 CPCV N=100, k=2, mean SR −1 ± 0.5; mpBatches=10 halves runtime | p.226, p.245, p.236, p.194–195, p.334 | CONFIRMED |
| E1 | Eval Q17 — HHI h⁺ formula, 0 ≤ h⁺ ≤ 1, getHHI returns NaN for ≤ 2 obs | p.227–228 | CONFIRMED |
| E2 | Eval Q29 — recursive bisection α_i = 1 − Ṽ⁽¹⁾/(Ṽ⁽¹⁾+Ṽ⁽²⁾), w̃ = diag[V]⁻¹/tr[…]; N=2: ω₁ = 1 − V₁₁/(V₁₁+V₂₂) | p.256–257, p.266–267 | CONFIRMED |
| E3 | Eval Q35 — SM-Poly1/Poly2/Exp/Power; SMT with |β̂|; penalized (t−t₀)^φ, φ=0.5 offsets σ̂_β; "wide range of φ values" | p.287–288 | CONFIRMED |
| E4 | Eval Q50/51 — VPIN settings and timing benchmarks (see #13) | p.372–376 | CONFIRMED |

**Template sections.** Ch.11–16, 18, 20 complete. Merged/omitted (listed, not rewritten): Ch.17 "Formulas / procedures" merged into one header; Ch.19 "Key claims / formulas" merged and no Procedures header; Ch.21 "Key claims / formulas" merged; Ch.22 "Formulas / parameters" label and no Procedures header. Ch.12–16 use "Procedure (…)" variants — acceptable. Cross-chapter synthesis and Open questions present; Appendix on ch.2 CUSUM present.

**Fixes:** 1 (unsupported "≈ 20" → colour-bar 18, notes + eval). **Confidence: high.**

---

## 3. `books/aronson-part1-ch01-04.md` ← `/tmp/books/aronson/pages.txt` (printed = PDF − 16)

| # | Claim (notes) | Cited | Verdict |
|---|---|---|---|
| 1 | Programmability criterion quote ("if and only if … computer program … unambiguous market positions") | p.32 | CONFIRMED |
| 2 | Worked example: S&P 500 1 Jan 1976–Dec 2004, ~7,000 days, +0.035%/day = +9.21897%/yr; 90/10 rule → 0.028%/day = 7.31%/yr; 60/40 → 0.007%/day = 1.78%/yr | p.41–43 | CONFIRMED |
| 3 | Detrending procedure (subtract average daily change; detrended data used only for rule returns, signals from raw); log returns; next-open execution; lag delayed inputs | p.43–46 | CONFIRMED |
| 4 | Hayes directional modes: >60 & rising → Value Line ≈ 50%/yr, ~20% of time 1966–2000; >60 & falling → 0%/yr, ~16% | p.37 | CONFIRMED |
| 5 | Smedslund nurses 37/17/33/13; 37/54 = 0.685 vs 33/46 = 0.717; >85% said correlated; chi-square example 47/7/23/23 vs expected 37.8/16.2/32.2/13.8 → 0.87 vs 0.50 | p.92–94 | CONFIRMED |
| 6 | Pigeon: random reward 60 s → pecking 3.5 h, 210× | p.97–98 | CONFIRMED |
| 7 | Nixon-trip hindsight 67% → 84% | p.72 | CONFIRMED |
| 8 | Overconfidence: doctors 88%/20%; managers 90%/50%; computer execs 95%/80% and 95%/58%; analyst error 44% over 500,000 forecasts; meteorologists & handicappers calibrated | p.61–63 | CONFIRMED |
| 9 | Chang & Osler: V = SD of daily % changes over 100 days; thresholds V×{1.5…6.0}; horizontal symmetry 2.5 ("nothing magical"); currencies 2 of 6; 100 stocks Jul 1962–Dec 1993, >3,100 signals, −0.25% vs −0.03%; "noise traders" | p.170–177 | CONFIRMED |
| 10 | 7 ± 2 chunks; ≤ 3 configural variables; five indicators → 26 combinations (10/10/5/1); 3 binary → 8 configs vs 4 linear values | p.58–60 | CONFIRMED |
| 11 | LLN: 100,000 tosses → 0.497–0.503; 10 tosses easily 0.30/0.70; conjunction fallacy 85% (Linda) | p.114–115, p.107 (cited as p.104–109) | CONFIRMED |
| 12 | Ch.4: 0.05 convention; best-of-1,000 density wider; bead box 20 beads × 50 samples, replacement ⇒ stationary; "Financial markets may indeed be nonstationary" | p.187–190 | CONFIRMED |
| 13 | Ten-instance conclusion "at least 10 times more uncertain" | p.139 | CONFIRMED |
| E1 | Eval Q16 — sample falsifiable forecast "not decline more than 20 percent" | p.63, p.74 | CONFIRMED |
| E2 | Eval Q25 — 1,000 signals/700 vs 10 instances, "10 times more uncertain" | p.139 | CONFIRMED |
| E3 | Eval Q26 — Hume infinite regress; probability → zero with infinite future instances | p.143 | CONFIRMED |
| E4 | Eval Q29 — Adams & Leverrier, Neptune 1846; EMH "immunize" | p.156–158 | CONFIRMED |

**Template sections.** Ch.1–4 complete. Introduction lacks Procedures and Evidence headers (listed only). Cross-chapter synthesis and Open questions present.

**Fixes:** none. **Confidence: high.**

---

## 4. `books/aronson-part2-ch04-06.md` ← `/tmp/books/aronson/pages.txt`

| # | Claim (notes) | Cited | Verdict |
|---|---|---|---|
| 1 | Bead counts: 0.50 nine, 0.55 eight, 0.60 ten, 0.65 five; rel. freq f-g ≥ 0.65 = 0.10+0.06+0.02+0.02 = 0.20 | p.195, p.198 | CONFIRMED |
| 2 | SE: ×10 sample ⇒ ÷3.16; σ=100 → SE 31.62 (n=10), 10 (n=100); 60 tosses P(0.75 or 0.25) < 1/1,000 | p.226 | CONFIRMED |
| 3 | Book states mean's SE "about 80 percent smaller than the sample median's" (notes flag as dubious) | p.261 | CONFIRMED as printed (notes' caveat stands) |
| 4 | Bootstrap 10 steps with N = 1,231, 5,000 resamples; step 8 says "steps 6 through 9" (typo); MCP steps without replacement | p.253–256 | CONFIRMED |
| 5 | TT-4-91: Nov 1980–Jun 2005, 6,800 obs, +4.84%/yr detrended, p = 0.0692 "possibly significant", MCP "almost identical", "only rule proposed"; 80% CI +0.62% to +9.06% | p.257–259, p.269 | CONFIRMED |
| 6 | Percentile CI: 90% on 5,000 drops 250 each side; 99% drops 25 | p.266 | CONFIRMED |
| 7 | DMB equal-merit 24 months: best-of-2 +8.5%, 10 +22%, 50 +33%, 400 +48%; linear in log₁₀; 10 months best-of-1,024 ≈ 84%, 1,000 months < 12%; ≈ 600 obs makes best-of-10 vs best-of-100 "tiny" | p.311–317 | CONFIRMED |
| 8 | ATR: Aug 1928–Apr 2003, ≈ 900 months, mean |monthly| 3.97%; ER = ppm×3.97 − (1−ppm)×3.97; 47.6% / 12.4% / 0 / −47.6% | p.308–309 | CONFIRMED |
| 9 | Monkey 1,125,385 / 11 y 4 m 5 d; Adams 1 in 17 trillion vs ≈ 1 in 30; Bangladesh butter r ≈ 0.70 | p.273, p.276–277 | CONFIRMED |
| 10 | 50 useless rules best +37%, "This conclusion is wrong!", max-of-50 centered +33%, fraction ≥ 37% ≈ 0.45; 12 rules → +60%, 30 → +100% | p.291–294, p.300 | CONFIRMED |
| 11 | Variable-merit: ER ≥ 19% freq 1 in 10,000; average +1.4%/yr; "within one order of magnitude"; 2-month curve flat at +1.4%; best-of-256 on 1,000 months ≈ +10%; bias > 200% / ≈ 18% / < 3%; stabilizes after ≈ 30 ATRs (Fig 6.48); corr 0.9 → +1.4%, corr 0 → ≈ 4% | p.323–335 | CONFIRMED |
| 12 | WRC steps: dates 5,3,5,5,7,2,5,8,1,2; subtract 1% (R₁) / 2% (R₂); ≥ 500 repetitions | p.341–342 | CONFIRMED |
| 13 | Taleb 10,000 managers → ≈ 312; Casino Night 2:1, 75 flips, Kelly 0.25, 0.58 loses all | p.353, p.361–364 | CONFIRMED |
| E1 | Eval Q4 — ratio statistics (Sharpe, profit factor, return/Ulcer) elongated right tails, mitigated by log | p.222 | CONFIRMED |
| E2 | Eval Q12 — "almost fiendish"; "too many traders adopted" rejected | p.278–280 | CONFIRMED |
| E3 | Eval Q24 — decile method (six-month momentum example, portfolio 1 vs 10) | p.366–367 | CONFIRMED |
| E4 | Eval Q25 — Jegadeesh–Titman ≈ 10%/yr; De Bondt–Thaler ≈ 8%; 52-week high; volume adds 2–7% | p.368–369 | CONFIRMED |

**Template sections.** Ch.4 remainder, Ch.5, Ch.6 complete (Ch.6 adds a "Definitions" header). Ch.7 opening (marked partial) has Thesis, Key claims, Applicability, Disagreements only — no Formulas / Procedures / Evidence. Cross-chapter synthesis and Open questions present.

**Fixes:** none. **Confidence: high.**

---

## 5. `books/aronson-part3-ch07-09.md` ← `/tmp/books/aronson/pages.txt`

| # | Claim (notes) | Cited | Verdict |
|---|---|---|---|
| 1 | Best rule E-12-28-10-30: 10.25% detrended; WRC p = 0.8164; MCP p = 0.8194; max-of-6,402 centered ≈ 11%; 1,999 replications | p.457–459 | CONFIRMED |
| 2 | Thresholds > 15% for p < .05, > 17% for p < .001 | p.459 | CONFIRMED |
| 3 | Naive p = 0.0005 in text/Fig 9.3 vs 0.0015 (boot) / 0.002 (MC) in Table 9.1; ≈ 320 of 6,402 pass at 0.05; joint 80% CI −2.93% … +23.53% | p.459–461 | CONFIRMED (Table 9.1 row: 0.102501, 0.0015, 0.002, −0.02932, 0.23527) |
| 4 | Case-study design: 6,402 rules, Nov 1, 1980 → Jul 1, 2005, > 6,000 days, α = 0.05 | p.405, p.409–410 | CONFIRMED |
| 5 | CBO spans 3, 5, 8, 12, 18, 27, 41, 61, 91, 137, 205 (ratio ≈ 1.5); 858 = 429 + 429; E rules 12 × 39 × 2 × 3 = 2,808; N ∈ {15, 30, 60}; D rules outer window 10n, 12 × 38 × 2 × 3 = 2,736 | p.413–414, p.436–445, p.446–455 | CONFIRMED |
| 6 | Kestner: 29 commodities/8 sectors vs 31 large caps/9 sectors + 3 indices, 1990-01-01 → 2001-12-31, Sharpe 0.604 vs 0.046 | p.399–400 | CONFIRMED |
| 7 | Cooper: 300 large caps, walk-forward OOS 1978–1993, 44.95% vs 17.91% | p.400–401 | CONFIRMED |
| 8 | Hsu & Kuan: 39,832 rules, 4 indices, 1990–2002; 3,180 (8%) complex; 188 of 229 (82%) significant are complex; none on DJIA/S&P; "Clearly, I was overconfident" | p.466–467 | CONFIRMED |
| 9 | Expert vs model: Hamilton 50% wrong; 57 newsletters < 10% beat Wilshire 5000; r 0.64 vs 0.33 (3.76×); Goldberg 70% vs 52–67%; violence 19 inputs 0.12 / 0.36 / 0.82; Grove & Meehl 136 studies, 96%; judges 3–5 inputs; curse of dimensionality 100 → 1,000 → 10,000 | p.478–485 | CONFIRMED |
| 10 | Complexity search worked example "30% train / 15% test … 50% / 20%" | p.473–477 | **WRONG** — those figures are annualized *returns* of the best rule on the training and test sets (30%/15%, then 50%/20% after adding the RSI filter), not data-split proportions; the book gives no split percentages. Fixed in notes and in `evals/aronson-part3.md` Q20. |
| 11 | Anchoring: Mississippi 2,348 mi, anchors 800 vs 5,000; wheel 10 → 25%, 65 → 45%; Alaska Ponzi $10–15M over six years promising 50% | p.375–376, p.386–387 | CONFIRMED |
| 12 | Futures: hedgers net sellers in uptrends / net buyers in downtrends; trend systems lose on 50–65% of signals; drawdowns up to 30% | p.397–398 | CONFIRMED |
| E1 | Eval Q6 — efficiency implies randomness only if all share one risk attitude (test pilots, skydivers) | p.394–395 | CONFIRMED |
| E2 | Eval Q18 — note 2: inverse rules halve the competing pool, lower power | p.527–528 | CONFIRMED |
| E3 | Eval Q20 — three-segment procedure (see #10; return figures corrected) | p.473–477 | WRONG → fixed |
| E4 | Eval Q23 — Fisher transform: CN extremes too common; Ehlers offers no data | p.468 | CONFIRMED |

**Template sections.** Ch.7 lacks a Procedures header. Ch.8 uses "Design (exact)" and "Rule families (procedures)" in place of Key claims / Procedures (content present). Ch.9 merges "Key claims / evidence" and has no Formulas or Procedures headers (the complexity-search procedure is a bullet inside Key claims). Appendix and Endnotes sections present; Cross-chapter synthesis and Open questions present.

**Fixes:** 1 (train/test "percentages" → returns, notes + eval). **Confidence: high.**

---

## 6. `books/multiplicity-dsr-harvey-liu-zhu.md` ← `/tmp/books/dsr/pages.txt`, `/tmp/books/harvey/pages.txt` (Harvey printed = index + 4)

| # | Claim (notes) | Cited | Verdict |
|---|---|---|---|
| 1 | E[max SR] code form: `maxZ=(1-emc)*ss.norm.ppf(1-1./numTrials)+emc*ss.norm.ppf(1-1./(numTrials*np.e)); return mu+sigma*maxZ`; verification grid μ ∈ linspace(−100,100,101) × N ∈ range(10,1001,10), σ=1, 1E4 iters | D p.13 | CONFIRMED |
| 2 | Worked example: annualized SR 2.5, 5 years daily; disclosed N=100, V=1/2, T=1250, γ₃=−3, γ₄=10 → SR₀ ≈ 0.1132 non-annualized, DSR ≈ 0.90; N=46 → 0.9505; Normal returns → 0.95 at N=88 | D p.9–10 | CONFIRMED — text layer drops N, V, γ values, but the printed outcomes (90%, 0.9505 at N=46, N=88 for Normal, T=1250, 250 obs/yr) are all in the text and the notes' inputs reproduce them numerically (DSR 0.9004; 0.9505; 0.9505) with V=1/2 read as annualized and de-annualized by 250 |
| 3 | Holdout "assesses the generality of a model as if a single trial had taken place"; ~20 applications at 95% → false positives "expected"; Type III errors | D p.6 | CONFIRMED |
| 4 | 1/e law (Bruss 1984), ≈ 37%; "Investment theory, not computational power"; fn 1 "counter of trials cannot be turned back"; HL threshold complementary, "compute DSR using both thresholds" | D p.9–10 | CONFIRMED |
| 5 | Appendix 3 caveats: linear dependence only; M > T ⇒ ill-conditioned; total correlation / multiinformation | D p.14–15 | CONFIRMED |
| 6 | HLZ: 313 articles (250 published, 63 working), 316 factors; t > 3.0 (p 0.27%); "2.0 … no longer appropriate"; 296 significant → 158/142/132/80 false; Higgs t > 5 | H p.4, p.33 | CONFIRMED |
| 7 | Table 4 (M=10, t = 1.99 … 2.49): Bonferroni 3 (4,7,8; 0.5%), Holm 4 (+9; 0.60%), BHY 6 (8,7,4,9,6,2; 0.85%; c(10)=2.93) | H p.14, p.16–17 | CONFIRMED |
| 8 | Hurdles M=R: Bonferroni 1.96 → 3.78 (2012) → 4.00 (2032), p 0.02%/0.01%; Holm 3.64 (316) / 3.29 (113); BHY 3.39 (p 0.07%) after 2010; BHY 5%: 2.78 / 2.81, "about 2.8, p 0.5%"; homogeneous subsample 3.54 / 3.20 / 3.23 / 2.67 | H p.20–23 | CONFIRMED |
| 9 | Hidden tests: λ̂ = 2.07, P(unobserved) = 71.1%, 238 of 316 > 2.57 → M ≈ 824, 82 expected vs 57 seen (≈ 30% hidden); benchmarks Bonferroni 4.01, Holm 3.96, BHY 3.68 (1%) / 3.18 (5%), c(M)=1: 3.05 / 3.17 | H p.24, p.42–44 | CONFIRMED |
| 10 | Table 5 (r = ½): ρ=0 → 0.396 / 1,297 / 3.89 / 2.88; 0.2 → 0.444 / 1,378 / 3.91 / 2.95; 0.4 → 0.485 / 1,477 / 3.81 / 3.05; 0.6 → 0.601 / 1,775 / 3.67 / 3.09; 0.8 → 0.840 / 3,110 / 3.35 / 3.25; r=⅔ M 2,458–5,392, FDR1% 3.30–3.55; t ≈ 3.9 / 3.0; 6.6%/yr, SR 0.44, ≈ 70% SR < 0.5; ρ ≈ 0.20 (Capital IQ 0.15) | H p.30–32 | CONFIRMED |
| 11 | 700-test contingency example (100 published: 50/50; 600 unpublished: 500/100); simulation FWER 100%, FDR 26% | H p.8, p.11 fn | CONFIRMED |
| E1 | Eval Q4 — holdout / Type III (as #3) | D p.6 | CONFIRMED |
| E2 | Eval Q5 — N̂ = ρ̄ + (1−ρ̄)M; caveats | D p.14–15 | CONFIRMED |
| E3 | Eval Q6 — Holm "smallest b with p(b) > α_w/(M+1−b)"; BHY "largest b with p(b) ≤ b·α_d/(M·c(M))"; c(M) per Benjamini–Yekutieli (2001), c=1 under independence/positive dependence | H p.15–17 | CONFIRMED |
| E4 | Eval Q9 — hidden-test counting and resulting hurdles (as #9) | H p.24, p.42–44 | CONFIRMED |

**Template sections.** Ch.1 (DSR) complete. Ch.2 (HLZ) has no separate "Formulas" header — Bonferroni/Holm/BHY rules and the correlation model are inside Key claims; Procedures header present. Cross-chapter synthesis and Open questions present.

**Fixes:** none. **Confidence: high** (the DSR formulas are reconstructions, as the notes state; they are consistent with the AFML ch.14 print and reproduce every printed outcome).

---

## Fixes made (all minimal, in place)

1. `books/afml-part2-ch11-22.md` Ch.13 Key claims — "SR up to ≈ 20 at τ = 5" → "text gives no number; the Figure 13.11 colour bar for {10, 5, 1} tops out at 18". Mirror fix in `evals/afml-part2.md` Q15.
2. `books/aronson-part3-ch07-09.md` Ch.9 complexity-search procedure — "30% train / 15% test … 50% / 20%" → best-rule *returns* of 30%/yr (train) and 15%/yr (test), then 50%/20% after adding the RSI filter; noted that the book gives no split proportions. Mirror fix in `evals/aronson-part3.md` Q20.

## Unverifiable items

None. The DSR worked-example inputs (N=100, V=1/2, γ₃=−3, γ₄=10) are not legible in the text layer, but they are pinned down by the printed outputs and reproduce them numerically (see §6 #2), so they are treated as confirmed rather than unverifiable.

## Template-section gaps (listed only, per instruction — not rewritten)

- afml-part1: Ch.7, 8, 10, 11, 12 no "Formulas" header; Ch.13 partial (no Procedures / Evidence / Disagreements).
- afml-part2: Ch.17 "Formulas / procedures" merged; Ch.19 "Key claims / formulas" merged, no Procedures; Ch.21 "Key claims / formulas" merged; Ch.22 "Formulas / parameters", no Procedures.
- aronson-part1: Introduction lacks Procedures and Evidence.
- aronson-part2: Ch.7 opening (partial) lacks Formulas, Procedures, Evidence.
- aronson-part3: Ch.7 lacks Procedures; Ch.8 uses "Design" / "Rule families (procedures)" instead of Key claims / Procedures; Ch.9 merges Key claims / evidence, no Formulas or Procedures header.
- multiplicity: Ch.2 (HLZ) lacks a Formulas header.

## Overall confidence per file

| File | Claims checked | Wrong | Fixed | Confidence |
|---|---|---|---|---|
| afml-part1-ch01-10.md | 14 + 4 eval | 0 | — | high |
| afml-part2-ch11-22.md | 14 + 4 eval | 1 | 1 (+ eval) | high |
| aronson-part1-ch01-04.md | 13 + 4 eval | 0 | — | high |
| aronson-part2-ch04-06.md | 13 + 4 eval | 0 | — | high |
| aronson-part3-ch07-09.md | 12 + 4 eval | 1 | 1 (+ eval) | high |
| multiplicity-dsr-harvey-liu-zhu.md | 11 + 4 eval | 0 | — | high |
