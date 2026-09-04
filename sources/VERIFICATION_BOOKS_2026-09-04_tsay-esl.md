# Verification — book distillations (Tsay parts 1–2, ESL parts 1–2) — 2026-09-04

Adversarial check of four distillations against their paged source text (`/tmp/books/<book>/pages.txt`, "=== PAGE n ===" = PDF index). Method per `VERIFY_BRIEF.md`: read each notes file in full, list every checkable formula / symbol definition / number / quotation / attribution, open the cited page (±2) and re-derive; grep the whole file for a distinctive phrase before calling anything unsupported. Verdicts: CONFIRMED / WRONG / MISCITED / UNVERIFIABLE. Fixes applied in place with minimal edits. OCR caveat: the Tsay text layer drops some display-equation fragments (e.g. the `− 5.154u_t` term of (3.43) sits on its own line); where a fragment was missing I searched for it explicitly rather than reconstructing.

Files checked:
- `domains/backtesting-and-validation/books/tsay-part1-ch01-03.md` ← `/tmp/books/tsay/pages.txt` (638 pp.)
- `domains/backtesting-and-validation/books/tsay-part2-ch04-05-07.md` ← same
- `domains/portfolio-and-ml/books/esl-part1-ch02-07-08.md` ← `/tmp/books/esl/pages.txt` (764 pp.)
- `domains/portfolio-and-ml/books/esl-part2-ch09-10-15-16.md` ← same

---

## 1. Tsay part 1 (Ch. 1–3) — 112 checks: 103 CONFIRMED, 2 WRONG (fixed), 6 MISCITED (fixed), 1 re-tagged ⟨synthesis⟩, 0 [OCR uncertain]

High-risk items, all re-derived from the page:

| # | Claim (as in notes) | Cited | Verdict | Evidence |
|---|---|---|---|---|
| 1 | GARCH(m,s) (3.13) with α₀>0, αᵢ≥0, βⱼ≥0, Σ(αᵢ+βᵢ)<1; ARMA form (3.14); E(a²)=α₀/[1−Σ(α+β)] | p.139 | CONFIRMED | p.139 verbatim |
| 2 | GARCH(1,1) kurtosis 3[1−(α₁+β₁)²]/[1−(α₁+β₁)²−2α₁²] iff 1−2α₁²−(α₁+β₁)²>0 | p.139 | CONFIRMED | p.139 |
| 3 | Forecast recursion σ²_h(ℓ)=α₀+(α₁+β₁)σ²_h(ℓ−1) (3.16), closed form, limit α₀/(1−α₁−β₁) | p.140 | CONFIRMED | p.140 |
| 4 | IGARCH σ²_h(ℓ)=σ²_h(1)+(ℓ−1)α₀ (3.21); RiskMetrics = α₀=0 case; "strictly stationary, but not weakly stationary" | p.147–148 | CONFIRMED | p.147–148 |
| 5 | EGARCH g(ε)=θε+γ[|ε|−E|ε|] (3.23); E|ε|=√(2/π); Student-t E|ε| formula; (3.24)–(3.26), α*=(1−α)α₀−√(2/π)γ; S-Plus form (3.27) | p.149–150 | CONFIRMED | p.149–150 |
| 6 | EGARCH forecast recursion with ω=(1−α₁)α₀−γ√(2/π) and the Φ(θ+γ)/Φ(γ−θ) terms | p.153–154 | CONFIRMED | p.154 |
| 7 | TGARCH/GJR (3.33), N_{t−i} indicator, "other threshold values can also be used" | p.155 | CONFIRMED | p.155 |
| 8 | IBM EGARCH ratio e^{0.318}=1.374 ("37.4% higher"); TGARCH 1.312 vs EGARCH 1.264 | p.152, 156 | CONFIRMED | p.152, 156 |
| 9 | Nelson Table 3.3 (all 11 parameters and SEs, 6,408 obs) | p.151 | CONFIRMED | p.151 |
| 10 | Intel ARCH(1) 0.0126+0.3526a²; t-df 6.16 (1.65); Q(12)=29.91 (0.0029) | p.135–137 | CONFIRMED | p.136–137 |
| 11 | S&P GARCH(1,1) (3.18) 0.000086/0.1216/0.8511; SEs; unconditional 0.00314; Table 3.1 | p.143–145 | CONFIRMED | p.143–145 |
| 12 | Book prints α̂₁+β̂₁=0.9772 | p.144 | CONFIRMED as printed — **but the printed coefficients sum to 0.9727**; the notes' derived kurtosis (line 215) silently used 0.9727 | note added (see fixes) |
| 13 | Two-pass estimates β̂₁=0.8456, α̂₁=0.1127 | p.147 | CONFIRMED | p.147 |
| 14 | GARCH-M c=1.09 (SE 0.818) not significant | p.148 | CONFIRMED | p.148 |
| 15 | Engle LM F formula, SSR₀/SSR₁, "asymptotically χ²_m" as printed; Intel F≈43.5 | p.126–127 | CONFIRMED | p.127 |
| 16 | ARCH(1) moments: Var=α₀/(1−α₁); m₄=3α₀²(1+α₁)/[(1−α₁)(1−3α₁²)]; kurtosis 3(1−α₁²)/(1−3α₁²) | p.130 | CONFIRMED | p.130 |
| 17 | Student-t density (3.7), log-likelihood (3.8) + the (T−m)[…] term; GED (3.9) with λ | p.133 | CONFIRMED | p.133 |
| 18 | Garman–Klass σ̂²₀…σ̂²₆ with coefficients 0.17/0.83, 0.5/[2ln2−1]≈0.386, 0.12/0.88; Eff ≈ 2, 5.2, 6.2, 7.4, 8.4 for i=1,2,3,5,6; Parkinson = σ̂²₂ with f=0 | p.169 | CONFIRMED | p.169 |
| 19 | Yang–Zhang σ̂²_yz=σ̂²_o+kσ̂²_c+(1−k)σ̂²_rs; σ̂²_rs=(1/n)Σ[u(u−c)+d(d−c)]; k=0.34/[1.34+(n+1)/(n−1)] | p.169–170 | CONFIRMED | p.169–170 |
| 20 | Kurtosis §3.16: E(σ⁴) formula; K_a general; K_a^{(g)}=6α₁²/[1−2α₁²−(α₁+β₁)²]; Tiao identity with 5/6 and 1/6; ARCH(1) case; t-case K=6/(v−4) | p.170–172 | CONFIRMED | p.170–172 |
| 21 | Summer dummy: (3.43) prints −5.154, prose prints −5.514 twice, −0.615=4.539−5.514 | p.162–163 | CONFIRMED (grep: `− 5.154ut` at line 8594; `−5.514` at 8610, 8626–8627) | notes' arithmetic resolution stands |
| 22 | Summer/other medians 64.3 vs 68.8 ≈ 93% ("7% reduction"); (3.46) γ p=0.0039; Table 3.4 | p.163–164 | CONFIRMED | p.163–164 |
| 23 | Realized-vol quotes: overnight "seriously underestimate", "3–15 minutes", RV_t, ln(RV) ARIMA(0,1,q) | p.166–168 | CONFIRMED | p.166–168 |
| 24 | ADF (2.40), ADF-test=(β̂−1)/std(β̂), c_t choices; "another nonstandard asymptotic distribution" | p.94 | CONFIRMED | p.94 |
| 25 | DF statistic and σ̂²_e formula | p.93 | CONFIRMED | p.93 |
| 26 | GDP ADF −1.131, p=0.7038, β̂=0.9994, p=10 | p.95 | CONFIRMED | p.95 |
| 27 | S&P ADF −0.9648, p=0.9469, p=14, AIC AR(13); constant t=1.0316, time t=0.4871 | p.96 | MISCITED → fixed: t-values are on **p.97** | edit |
| 28 | HAC demo 104.63 → 46.73 → 40.08; Newey–West ℓ=int[4(T/100)^{2/9}]; HC/HAC sandwiches; Bartlett weights | p.112 | CONFIRMED | p.112–113 |
| 29 | Applicability: "for T=2,434 SPY days that is ℓ = 5" | — | **WRONG** → fixed: 4×24.34^{2/9}=8.13 → ℓ=8 | arithmetic |
| 30 | Fractional differencing ψ_k, π_k, ρ_k, ρ₁=d/(1−d), ρ_k≈[(−d)!/(d−1)!]k^{2d−1}, φ_{k,k}=d/(k−d), f(ω)~ω^{−2d} | p.114–115 | CONFIRMED | p.114–115 |
| 31 | Half-life printed k=ln(0.5/|φ₁|) | p.74 | CONFIRMED as printed (erratum flag stands) | p.74 |
| 32 | AIC/BIC (2.16), AIC(ℓ)=ln σ̃²+2ℓ/T, BIC=ln σ̃²+ℓ lnT/T; Table 2.1 PACF/AIC | p.66–67 | CONFIRMED | p.66–67 |
| 33 | Ljung–Box (2.3), m≈ln(T); Bartlett; t-ratio; Box–Pierce | p.51–52 | CONFIRMED | p.51–52 |
| 34 | AR(2) cycle k=2π/cos⁻¹[φ₁/(2√(−φ₂))]; GNP 10.83 quarters, factors (1+0.52B)(1−0.87B+0.27B²), −0.3231 | p.62–64 | CONFIRMED | p.62–64 |
| 35 | VW AR(3) fit, SEs, Q(12)=16.9 p=0.050 (9 df), 10.53%/yr, $1350 | p.68–69 | CONFIRMED; R²=0.0258 is on p.71 → cite extended | edit |
| 36 | Interest-rate regression (2.44)/(2.45)/(2.47) coefficients, SEs, R², DW 1.6158 | p.105–110 | CONFIRMED; DW is on p.113 → cite extended; (2.45) SEs 0.0015/0.0075 added | edit |
| 37 | "the two interest rates are not cointegrated" | p.106 | MISCITED → p.105 & p.107 (p.106 is a figure page) | edit |
| 38 | Airline model ACF ρ₁, ρ_s, ρ_{s−1}=ρ_{s+1}=θΘ/[(1+θ²)(1+Θ²)]; (2.42) ρ_{s+1}=0 | p.100–101 | CONFIRMED | p.100–101 |
| 39 | J&J airline fit, 76/8 holdout; Decile-1 January cancellation | p.101–103 | CONFIRMED | p.101–103 |
| 40 | Table 1.2 (all 30 cells quoted), Example 1.2 skewness t=3.23, SCA output | p.35–37 | CONFIRMED | p.36–37 |
| 41 | Sample moments (1.10)–(1.13), JB, N(0,6/T), N(0,24/T) | p.34–35 | CONFIRMED | p.34–35 |
| 42 | Lognormal identities (1.17) and inverse; mixture; Cauchy | p.39–41 | CONFIRMED | p.39–41 |
| 43 | Tick-size history and decimal pilot dates | p.39 | CONFIRMED | p.39 |
| 44 | Preface: website URL | p.20 | MISCITED → p.21 (xviii) | edit |
| 45 | SV model (3.39), moments incl. printed 3exp(2µ_h²+2σ_h²), corr formula | p.159–160 | CONFIRMED; Disagreements cite [p.160] → p.159 | edit |
| 46 | CHARMA (3.35)–(3.37), fitted Ω, refined 3-lag model, RCA (3.38) | p.156–158 | CONFIRMED | p.156–158 |
| 47 | "Yang–Zhang … is drift-robust by construction" | p.169 | Not stated by Tsay (he says only "a robust estimator") → re-tagged ⟨synthesis⟩ | edit |

Remaining checks (returns algebra (1.1)–(1.7), Table 1.1 compounding, Table 1.3 rate statistics, AR/MA/ARMA moments and forecasts, MA(9) EW fit, 3M EACF, random-walk properties, trend-stationary contrast, regression-with-errors procedure quote, four-step volatility procedure quote, ARCH weaknesses 1–4, two-pass quote, Table 3.2, model-checking rules, Example 3.6, LMSV d≈0.38, RATS appendix, all §0/Applicability attributions to the book) — all CONFIRMED.

**Confidence: HIGH.** Every formula and symbol definition matches the page. Two genuine errors: the ℓ=5 arithmetic slip (decision-relevant — it sets the HAC lag the S-program is told to use) and the silent 0.9772/0.9727 inconsistency (book typo, now flagged). Safe to cite in `docs/TEXTBOOK_DOCTRINE.md`.

---

## 2. Tsay part 2 (Ch. 4, 5, 7) — 98 checks: 94 CONFIRMED, 2 WRONG (fixed), 2 MISCITED (fixed), 0 [OCR uncertain]

| # | Claim | Cited | Verdict | Evidence |
|---|---|---|---|---|
| 1 | SETAR/MSA forecasting quote; 1/w_i expected duration; open-loop TAR requirements | p.184, 190 | CONFIRMED | verbatim |
| 2 | TAR ergodicity condition φ₁⁽¹⁾<1, φ₁⁽²⁾<1, φ₁⁽¹⁾φ₁⁽²⁾<1; not time-reversible; nonzero mean | p.183–184 | CONFIRMED | p.183–184 |
| 3 | (4.9) printed with minus signs on lag terms | p.184 | CONFIRMED as printed | p.184 |
| 4 | TAR-F Steps 1–5; limiting F(p+1, T−d−m−p); "(e.g., 30)"; nuisance-parameter passage | p.213–215 | CONFIRMED | p.214–215 |
| 5 | Ori-F g=p(p+1)/2, F(g, T−p−g−1); RESET (4.44); LST cubic terms; Keenan | p.212–213 | CONFIRMED | p.212–213 |
| 6 | BDS (4.40)–(4.41) incl. σ_k² and N estimator | p.210–211 | CONFIRMED (structure; OCR fragments consistent) | p.210–211 |
| 7 | Table 4.2 (all 50 cells) and the ew/vw vs IBM verdict | p.216 | CONFIRMED | p.216 |
| 8 | Table 4.3 p-values; (4.52), (4.53) incl. "0.76 and 0.165"; (4.54) transitions 0.084(0.060)/0.126(0.053) | p.220–222 | CONFIRMED | p.220–222 |
| 9 | Table 4.4 (all 45 cells) and the three conclusions | p.223 | CONFIRMED | p.223 |
| 10 | Table 4.1 MSA on GNP, means 0.965/−1.288, durations 3.69/11.31 | p.191–192 | CONFIRMED | p.191–192 |
| 11 | NN examples: MSFE 91.85/91.70/91.74, restart range 89.46–93.65, 8-4-1 49 params, 0.58, 11.28/11 vs 10.53/11, χ²=0.137 p=0.71 | p.205–208, 218–219 | CONFIRMED | p.205–208, 218–219 |
| 12 | 2-3-1 net 13 params, skip-layer 15; Hornik | p.204 | CONFIRMED | p.204 |
| 13 | Kernel/bandwidth: ĥ=1.06sT^{−1/5} / 2.34sT^{−1/5}; CV(h); local linear (4.25) | p.193–197 | CONFIRMED | p.195–197 |
| 14 | IBM TAR-GARCH (4.12)–(4.14) all coefficients, Q-stats, means 0.060/0.033 vs 0.039 | p.186–188 | CONFIRMED | p.186–188 |
| 15 | STAR (4.17) and the 0.002+0.002=0.005 slip | p.189 | CONFIRMED | p.189 |
| 16 | Nonsynchronous (5.1)–(5.8), ρ₁ formula, series identities | p.233–235 | CONFIRMED | p.233–235 |
| 17 | Roll model (5.9)–(5.14), ρ₁=−(S²/4)/(S²/2+σ²) | p.236–237 | CONFIRMED | p.236–237 |
| 18 | Table 5.2 cells and margins; −0.389 | p.240 | CONFIRMED | p.240 |
| 19 | Table 5.4 ordered-probit estimates and t-ratios (all 21) | p.246 | CONFIRMED | p.246 |
| 20 | Table 5.5 ADS estimates; 0.258/0.476; 0.085/0.904; 0.827/0.709/0.556 | p.248–250 | CONFIRMED | p.248–250 |
| 21 | Diurnal (5.32) f₁…f₇ constants; fitted 2.555…+0.073 | p.250–251 | CONFIRMED | p.250–251 |
| 22 | ACD (5.33)–(5.35); EACD(1,1) moments (5.38)–(5.39); condition 1>2γ₁²+ω₁²+2γ₁ω₁ | p.252–254 | CONFIRMED | p.253–254 |
| 23 | Table 5.6 simulation recovery | p.258 | CONFIRMED | p.258 |
| 24 | WACD (5.43): persistence 0.949, 3.31 vs 3.29, hazard remark | p.259 | MISCITED → p.259–260 (two places) | edit |
| 25 | Table 5.7; threshold 3.79; regimes 2,503/1,030; (5.45) and refined model | p.261–262 | CONFIRMED | p.261–262 |
| 26 | PCD (5.46)–(5.53); Example 5.5 all coefficients and sds; 195 vs 194; "0.04 to 0.1" | p.263–267 | CONFIRMED | p.265–267 |
| 27 | VaR definition (7.1), quantile, five factors, dollar conversion | p.313–315 | CONFIRMED | p.313–315 |
| 28 | RiskMetrics (7.2), α≈0.94, σ²[k]=kσ²_{t+1}, √k rule; failure with µ≠0 | p.315–318 | CONFIRMED | p.315–318 |
| 29 | Examples 7.1–7.3 all dollar figures, quantiles (−2.015, 3.3649), $287,200 typo, 15-day $1,039,191 vs $1,114,257 | p.316–323 | CONFIRMED | p.316–323 |
| 30 | (7.10) multiperiod variance formula | p.323 | CONFIRMED | p.323 |
| 31 | Order-statistic (7.11)–(7.12); Intel −4.229%; IBM −0.021603, $365,709 | p.324–325 | CONFIRMED | p.324–325 |
| 32 | GEV (7.16)–(7.19); k sign convention (k<0 Fréchet); α=−1/k; Berman condition | p.327–329 | CONFIRMED | p.327–329 |
| 33 | Pickands/Hill (7.24)–(7.25) and asymptotic variances | p.332 | CONFIRMED | p.332 |
| 34 | Table 7.1, Table 7.2 (all 24 cells), S-Plus gev output | p.333–335 | CONFIRMED | p.333–335 |
| 35 | (7.26)–(7.28); Example 7.6 −3.04969/$304,969/$166,641; −3.40013/$340,013/$184,127 | p.337–339 | CONFIRMED | p.337–339 |
| 36 | Five-method table (15 dollar figures) | p.339–340 | CONFIRMED | p.339–340 |
| 37 | Applicability: "EVT … second-highest at 0.1%, and the t₅ GARCH is the lowest at 5%" | p.339–341 | **WRONG** → fixed: at 0.1% EVT ($666,590) is the middle of the five (the empirical quantile $780,712 is second-highest); at 5% EVT, not t₅, is the lowest of all five | edit |
| 38 | α-root rule VaR(ℓ)=ℓ^{−k}VaR; 30^{0.335}=3.125 → $575,397 | p.341 | CONFIRMED | p.341 |
| 39 | Return level L_{n,g}; −4.4835% | p.342 | CONFIRMED | p.342 |
| 40 | GPD (7.32)–(7.33); threshold stability; mean-excess linearity; "about 3%"; ≈5% exceedances | p.343–346 | CONFIRMED | p.343–346 |
| 41 | 2-D Poisson (7.35)–(7.37); Table 7.3 (all 36 numbers); 310/9190≈3.4% | p.347–349 | CONFIRMED | p.347–349 |
| 42 | (7.38), (7.39); Example 7.8 (12 dollar figures); ψ(η)=0.77873; riskmeasures output; ES (7.40) | p.349–353 | CONFIRMED | p.349–353 |
| 43 | (7.41)–(7.45); explanatory variables x₁…x₅; GARCH 0.04565/0.0807/0.9031; Table 7.4 (all 20 cells) | p.353–358 | CONFIRMED | p.353–358 |
| 44 | Conditional VaR 31 Dec / 30 Dec 1998 parameter values and dollar figures | p.359 | CONFIRMED | p.359 |
| 45 | Applicability: "conditional model raised the VaR by ~35%" | p.350, 359 | **WRONG** (arithmetic) → 303,756/219,106=1.39, 497,425/361,119=1.38 → "~38%" | edit |
| 46 | ES/VaR 1.43 and 1.40; 7% low at 0.1%; 1.64×/1.40×/1.53× spans; 53% t₅ vs Gaussian; √30/3.125=1.75 | derived | CONFIRMED (re-computed) | — |

**Confidence: HIGH.** All book numbers match; the two errors are in the notes' own arithmetic/ordering commentary on the five-method table, not in what is attributed to Tsay. Safe to cite.

---

## 3. ESL part 1 (Ch. 2, 7, 8) — 71 checks: 71 CONFIRMED, 0 WRONG, 0 MISCITED

| # | Claim | Cited | Verdict |
|---|---|---|---|
| 1 | (7.9) Err(x₀)=σ²_ε+Bias²+Var; (7.10) k-NN; (7.11)–(7.12) linear with h(x₀)=X(XᵀX)⁻¹x₀ and (p/N)σ² | p.242–243 | CONFIRMED |
| 2 | (7.13)–(7.14) model vs estimation bias; "estimation bias is zero" for OLS | p.243 | CONFIRMED |
| 3 | Optimism (7.18)–(7.24): ω=(2/N)ΣCov(ŷᵢ,yᵢ); ΣCov=dσ²_ε; "harder we fit…" | p.247–249 | CONFIRMED |
| 4 | C_p (7.26); AIC (7.27)–(7.30); "does not hold in general for 0–1 loss (Efron, 1986)"; adaptive-selection caveat | p.249–250 | CONFIRMED |
| 5 | df(S)=trace(S) (7.32); df(ŷ)=ΣCov/σ² (7.33); weight-decay (7.34) | p.251–252 | CONFIRMED |
| 6 | BIC (7.35)–(7.36); N>e²≈7.4; consistency vs AIC; Laplace (7.40); posterior weights (7.41) | p.252–254 | CONFIRMED |
| 7 | MDL (7.42)–(7.45); Shannon bound | p.254–255 | CONFIRMED |
| 8 | VC: p+1; lines shatter 3 not 4; sin(αx) infinite; bounds (7.46)–(7.47) with a₁,a₂,c; SRM; "often very loose" | p.256–258 | CONFIRMED |
| 9 | CV (7.48)–(7.49); K choice quotes; 200/160 vs 50/40; "five- or tenfold … good compromise" | p.260–262 | CONFIRMED |
| 10 | One-SE rule; p=9 vs 10; GCV (7.52); 1/(1−x)²≈1+2x | p.263–264 | CONFIRMED |
| 11 | §7.10.2: N=50, p=5,000, 100 screened, 1-NN, 3% over 50 simulations; correlations ≈0.28; unsupervised-screening qualification; "blunder … top rank journals" | p.264–266 | CONFIRMED |
| 12 | §7.10.3: N=20, p=500, predictor 436, 2 of 4, ≈50%; "reporting the estimated standard error" | p.266–268 | CONFIRMED |
| 13 | Bootstrap (7.53)–(7.61): 0.632, 0.184, LOO-bootstrap, .632 (Breiman .316), γ̂, R̂, ŵ=.632/(1−.368R̂) | p.268–271 | CONFIRMED |
| 14 | 38/37/51/30% vs 1/4/0/4%; trees under by 10%; "only a separate test set" | p.272–273 | CONFIRMED |
| 15 | §7.12: 10-fold vs N-fold; negative correlation "curious phenomenon"; Err vs Err_T conclusion | p.273–276 | CONFIRMED |
| 16 | Ex. 7.2 (7.62)–(7.63) "it pays to increase the variance"; Ex. 7.5 (7.65); Ex. 7.6 N/k | p.276–278 | CONFIRMED |
| 17 | Ch. 2: e₁₀(0.01)=0.63, e₁₀(0.1)=0.80; d(p,N) (2.24), 0.52; N^{1/p}; 1000 points, e^{−8‖x‖²}, >99% beyond 0.5; (2.27)–(2.28); "all bets are off"; Ex. 2.4 3.1 SD; Ex. 2.9 | p.41–46, 58–60 | CONFIRMED |
| 18 | Ch. 2 quotes p.51–52 ("passing through the training points", "transferred to the choice of constraint"); N/k p.34; 10,000 test p.36; Voronoi p.33 | — | CONFIRMED |
| 19 | Ch. 8: bagging (8.51); (8.52) "never increases MSE"; 0.6→1.0 example; averaging probabilities (0.75 example); Wisdom of Crowds (50/10/4/15/50 sims, "doubles"); Fig. 8.12 0.166 vs 0.065; "2.4 children" | p.301–307 | CONFIRMED |
| 20 | (8.53)–(8.60) BMA, frequentist weights, stacking, bumping quotes; XOR 20 bootstraps | p.307–311 | CONFIRMED |
| 21 | "poor man's Bayes posterior"; adaptive-knots quote; "essentially only hold for the Gaussian"; Table 8.2 π̂ path; final mixture estimates; σ̂²>0.5 restarts | p.286–294, 291 | CONFIRMED |

**Confidence: HIGH.** No defects found in 71 items sampled across all three chapters and both Applicability sections. Safe to cite.

---

## 4. ESL part 2 (Ch. 9, 10, 15, 16) — 66 content checks: 66 CONFIRMED; **cite format systematically WRONG (fixed, 279 tags)**

**Systemic defect.** Every `[p.N (printed)]` tag in the file used N = the *line number* in `/tmp/books/esl/pages.txt` (e.g. `[p.22061 (307)]`, `[p.42620 (591)]`), not the PDF page index the Source line promises. In addition, the parenthetical printed page was off by one in 35 tags (e.g. line 42620 sits on PDF 609 whose running head reads 590, not 591; line 23604 → PDF 351 → 332, not 333). Fix applied by script (`fix_esl2_cites.py`): each line number mapped to the PDF page containing it via the `=== PAGE n ===` markers, ranges collapsed when both ends fall on one page, and the printed page recomputed as PDF − 19 (verified against running heads on p.314, 320, 335, 337, 351, 368, 404, 405, 609, 612, 629, 634, 635). 279 segments converted; zero 4+-digit `p.` numbers remain; section headers (already PDF-indexed) untouched. Backup of the pre-fix file kept in the scratchpad.

Content checks (all against the now-correct pages):

| # | Claim | PDF page | Verdict |
|---|---|---|---|
| 1 | AdaBoost.M1 Algorithm 10.1 (wᵢ=1/N, err_m, α_m=log((1−err)/err), weight update, sign output) | p.358 | CONFIRMED |
| 2 | (10.2) χ²₁₀(0.5)=9.34; 2,000/10,000; 45.8% / 5.8% / 24.7%; "best off-the-shelf" | p.358–359 | CONFIRMED |
| 3 | (10.8)–(10.15): w^{(m)}, β_m=½log[(1−err)/err], α_m=2β_m, "no effect" factor | p.362–363 | CONFIRMED |
| 4 | (10.16) f*=½ log-odds; (10.17); deviance (10.18); "not a proper log-likelihood" | p.364–365 | CONFIRMED |
| 5 | Deviance-vs-exponential robustness quote ("dramatically degrade") | p.367 | CONFIRMED |
| 6 | Trees (10.25)–(10.32) incl. weighted log-odds (10.32) | p.375–376 | CONFIRMED |
| 7 | Gradient boosting (10.33)–(10.38); Table 10.2 incl. δ_m = α-th quantile; "pseudo residuals"; K=2 one tree | p.377–379 | CONFIRMED |
| 8 | Algorithm 10.3 (all four steps); MART/gbm note | p.380 | CONFIRMED |
| 9 | ANOVA (10.40); "no interaction effects of level greater than J−1"; 4≤J≤8, J≃6; oversized-tree passage | p.381–382 | CONFIRMED |
| 10 | Shrinkage (10.41); "ν < 0.1 and then choose M by early stopping"; M* on validation sample | p.383–384 | CONFIRMED |
| 11 | Subsampling η=½; "subsampling without shrinkage does poorly"; four parameters J, M, ν, η | p.384–386 | CONFIRMED |
| 12 | Importance (10.42)–(10.46); squared relevance; shrinkage reduces masking; scale to 100 | p.387 | CONFIRMED |
| 13 | Partial dependence (10.47)–(10.52); "no dependence at all" warning; l≈1,2,3 | p.388–389 | CONFIRMED |
| 14 | California housing J=6, ν=0.1, Huber; AAE 0.31 vs 0.89; R²=0.84/0.85/0.86; "especially for larger data sets" | p.390 | CONFIRMED |
| 15 | Spam GBM 4.5%, GAM 5.5%, CART 8.7%, MARS 5.5%, SE ≈0.6%; McNemar 33 vs 18, p=0.036; J=2 → 4.7% | p.371–372, 404–405 | CONFIRMED |
| 16 | Ch. 9: greedy/prune quotes; min node size 5; Gini worked example (300,100)/(200,400); 2^{q−1}−1 and "severe overfitting"; two-class loss-matrix "no effect"; surrogate splits; instability quote; additive weakness | p.326–332 | CONFIRMED |
| 17 | PRIM: 46 vs 6 vs 29 peels; boxes; "do not appear in PRIM's first box" | p.337–342 | CONFIRMED |
| 18 | MARS c=3 (c=2 additive); GCV (9.20); 2Np basis functions; spam 5.5%, size 60 | p.341–345 | CONFIRMED |
| 19 | Spam GAM 5.5% (caption) vs 5.3% (text); sensitivity 86.3%/specificity 93.4%; SE 0.008; Mann–Whitney; george c-statistic <0.01; ROC 0.95/0.98/0.90 | p.320, 335–336 | CONFIRMED |
| 20 | Ch. 15: (15.1) ρσ²+((1−ρ)/B)σ²; ρ "0.05 or lower"; defaults ⌊√p⌋/1 and ⌊p/3⌋/5; "m=6 much better than ⌊8/3⌋=2" | p.607–611 | CONFIRMED |
| 21 | OOB ≈ N-fold CV; ≈200 trees; permutation importance and surrogate caveat | p.611–612 | CONFIRMED |
| 22 | Spam RF 4.88% vs 4.5% vs 5.4%; "CV chose all 2500 trees"; Wilcoxon p=0.007 | p.609–611 | CONFIRMED |
| 23 | Noise experiment 0.52/0.34/0.25/0.19/0.15; 0.46 with m≈10; "cannot overfit" qualification | p.615–616 | CONFIRMED |
| 24 | (15.5)–(15.10), (15.12), (15.13) 2β̂ⱼ²; Ex. 15.4 n/(2n−1)≈50%; mixture 0.000/0.238, 0.130/0.242, Bayes 0.210 | p.616–623 | CONFIRMED |
| 25 | Ch. 16: boosting≈lasso passage; "excessively greedy"; bet on sparsity quote and 10,000/million/1,000 example; NSR qualification | p.628–630 | CONFIRMED |
| 26 | "Slow to overfit" quote; 240 trees / shrinkage 0.02 / overfits dramatically; L₁-margin path summary; early stopping with validation set | p.632–635 | CONFIRMED |
| 27 | Lasso post-processing ≈40 of 1000 trees; factor ≈100; factor of five; (16.9)–(16.12); Algorithm 16.2 η≤½, ν=0.1, "does not suffer from the potential biases" | p.636–639 | CONFIRMED |
| 28 | Fig. 16.1 caption M=220 vs text M=250; block-correlated simulation (1000 vars, ρ=0.95, blocks of 20, NSR 0.72, N=60); (16.13) σ=1.3 SNR≈2; RuleFit MSE 1.06 | p.628, 632–642 | CONFIRMED |
| 29 | ECOC: 15 bits, 10 classes, Hamming 7, ⌈log₂10⌉=4, δ_k(x); James & Hastie random codes | p.625 | CONFIRMED |

**Confidence: HIGH on content, now HIGH on cites after the fix.** Before the fix the file was *not* safe to cite (every page tag pointed nowhere); it now is.

---

## Fixes made (14 edits + 1 scripted conversion)

| File | Was | Page says | Cite | Action |
|---|---|---|---|---|
| tsay-part1 | website URL cited [p.20 (xvii)] | URL is on the second preface page | p.21 (xviii) | cite fixed |
| tsay-part1 | "not cointegrated" cited [p.106 (81)] | p.106 is Figure 2.17/2.18; text on p.105 and p.107 | p.105, 107 | cite fixed |
| tsay-part1 | VW AR(3) R²=0.0258 under [p.68–69] | 0.0258 is the S-Plus figure on p.71 (SCA prints 0.025 on p.70) | p.71 | cite extended, both figures noted |
| tsay-part1 | S&P ADF constant t=1.0316 / time t=0.4871 under [p.96 (71)] | S-Plus output on p.97 | p.96–97 | cite fixed |
| tsay-part1 | (2.45) DW 1.6158 under [p.105–110] | DW is in the S-Plus output p.113; SEs 0.0015/0.0075 on p.108 | p.113 | cite extended, SEs added |
| tsay-part1 | HAC lag "for T = 2,434 SPY days that is ℓ = 5" | 4(T/100)^{2/9} = 4×24.34^{0.222} = 8.13 | p.112 | **corrected to ℓ = 8** |
| tsay-part1 | "Yang–Zhang … is drift-robust by construction" attributed to the book | Tsay says only "a robust estimator" | p.169 | re-tagged ⟨synthesis⟩ |
| tsay-part1 | SV fourth moment cited [p.160 (135)] | §3.12 is on p.159 | p.159 | cite fixed |
| tsay-part1 | K_a derivation used α₁+β₁=0.9727 while notes elsewhere quote the book's 0.9772 | book prints 0.9772 on p.144 but 0.1216+0.8511=0.9727; 0.000086/(1−0.9727)=0.00315≈printed 0.00314 | p.143–144 | book transposition typo flagged inline |
| tsay-part2 | WACD persistence/expected duration cited [p.259 (234)] ×2 | on p.260 (235) | p.259–260 / p.260 | cites fixed |
| tsay-part2 | "EVT … second-highest at 0.1%, and the t₅ GARCH is the lowest at 5%" | at 0.1% order is Gauss 546,641 < RM 566,443 < EVT 666,590 < empirical 780,712 < t₅ 836,341; at 5% EVT 184,127 is lowest of all five | p.339–340 | **ordering corrected** |
| tsay-part2 | "conditional model raised the VaR by ~35%" | 303,756/219,106 = 1.39; 497,425/361,119 = 1.38 | p.350, 359 | **corrected to ~38%** with the ratios shown |
| esl-part2 | 279 `[p.LINE (printed)]` tags | line numbers, not PDF pages; 35 printed pages off by one | — | **all converted to `[p.PDF (PDF−19)]`** by script |

No edits to esl-part1.

## Unresolved / open

1. **Tsay p.144 "α̂₁ + β̂₁ = 0.9772"** is inconsistent with the printed coefficients (0.9727). Cannot be resolved from the text layer; flagged in the notes, and every desk derivation should use 0.9727 (the value consistent with the printed unconditional variance).
2. **Tsay (3.43) −5.154 vs prose −5.514**: the equation term is present in the text layer only as a detached line (`− 5.154ut`), found by grep. The notes' resolution (equation right, prose typo) is supported by the arithmetic and is left standing; it is not an [OCR uncertain] case.
3. **ESL part 2 printed-page drift**: 35 parenthetical printed pages were off by one relative to running heads. Recomputed as PDF − 19 and spot-verified on 13 pages; not every one of the 279 tags was individually eyeballed against a running head.
4. Cross-KB claims in the Applicability sections (Chan/AFML/S-program numbers) were not re-verified against their own sources — out of scope for this brief.

## Counts

| File | Checked | CONFIRMED | WRONG | MISCITED | Re-tagged | [OCR uncertain] | Fixes |
|---|---|---|---|---|---|---|---|
| tsay-part1-ch01-03.md | 112 | 103 | 2 | 6 | 1 | 0 | 9 |
| tsay-part2-ch04-05-07.md | 98 | 94 | 2 | 2 | 0 | 0 | 4 |
| esl-part1-ch02-07-08.md | 71 | 71 | 0 | 0 | 0 | 0 | 0 |
| esl-part2-ch09-10-15-16.md | 66 (+279 cite tags) | 66 | 0 (content) | 279 (cite format) | 0 | 0 | 1 scripted |
| **Total** | **347** | **334** | **4** | **287** | **1** | **0** | **14** |

Verdicts: all four files are now safe to cite in `docs/TEXTBOOK_DOCTRINE.md`. The three most decision-relevant errors found: (i) tsay-part1's HAC lag ℓ=5 for T=2,434 (should be 8) — it is the number the S-program is told to use; (ii) tsay-part2's misordering of the five VaR methods at p=0.1% (EVT is not second-highest; the empirical quantile is) — the passage argues which tail method to trust; (iii) esl-part2's line-number cites, which made every one of ~300 page references in the file unresolvable until converted.
