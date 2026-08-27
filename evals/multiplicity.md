# Evals — multiplicity (Bailey & López de Prado, *Deflated Sharpe Ratio* 2014; Harvey, Liu & Zhu, *…and the Cross-Section of Expected Returns* 2016)
Source notes: `domains/backtesting-and-validation/books/multiplicity-dsr-harvey-liu-zhu.md`. Page tags: [D p.N] = DSR paged index (= printed page); [H p.N (printed)] = HLZ paged index, printed page in parentheses. Format: question → answer → citation.

## Ch. 1 — Deflated Sharpe Ratio

1. **Write the expected maximum Sharpe ratio of N independent trials and name every symbol.**
   → E[max{SR̂ₙ}] ≈ E[{SR̂ₙ}] + √V[{SR̂ₙ}] · [(1−γ)·Z⁻¹(1 − 1/N) + γ·Z⁻¹(1 − 1/(N·e))], where E[{SR̂ₙ}], V[{SR̂ₙ}] are the mean and variance of the trials' estimated Sharpes, N the number of *independent* trials, γ ≈ 0.5772 (Euler–Mascheroni), Z⁻¹ the inverse standard-normal CDF, e Euler's number. Code: `maxZ=(1-emc)*ss.norm.ppf(1-1./numTrials)+emc*ss.norm.ppf(1-1./(numTrials*np.e))`. AFML later calls this the False Strategy Theorem. → [D p.7, p.12–13]

2. **Write the DSR and list the five variables that deflate a plain Sharpe ratio.**
   → DSR = Z[(SR̂ − SR₀)·√(T−1) / √(1 − γ̂₃·SR̂ + ((γ̂₄−1)/4)·SR̂²)], with SR₀ = √V[{SR̂ₙ}]·[(1−γ)Z⁻¹(1−1/N) + γZ⁻¹(1−1/(N·e))]; all quantities per-period (non-annualized). Five deflators: skewness γ̂₃, kurtosis γ̂₄ (Normal = 3), sample length T, variance of trial Sharpes V[{SR̂ₙ}], number of independent trials N. → [D p.8–9]

3. **The worked example: inputs, result, and the two counterfactuals.**
   → Annualized SR̂ = 2.5 over 5 years of daily data (T = 1250), N = 100, V[{SR̂ₙ}] = 1/2, γ̂₃ = −3, γ̂₄ = 10 → SR₀ ≈ 0.1132 (non-annualized, 250 obs/yr), DSR ≈ 0.90 → rejected at 95%. At N = 46 DSR = 0.9505 (passes); with Normal returns (γ̂₃ = 0, γ̂₄ = 3) DSR = 0.95 is reached at N = 88. → [D p.9–10]

4. **Why does holdout / k-fold cross-validation not protect against backtest overfitting, and what does it protect against?**
   → It "assesses the generality of a model as if a single trial had taken place"; applied ~20 times at 95% confidence, false positives "are expected." It guards against Type III errors (testing hypotheses suggested by the data), not multiplicity. Consequence for us: the Squeeze Intel grouped-CV drop (R² 0.74 → 0.53) is a generalization correction; the multiplicity correction is a separate step. → [D p.6]

5. **You ran M = 12 correlated variants with average pairwise correlation ρ̄ = 0.5. What N goes into the DSR, by the paper's interpolation, and what are the two stated caveats?**
   → N̂ = ρ̄ + (1−ρ̄)·M = 0.5 + 0.5·12 = 6.5 (Eq. 9; ρ̄ = ΣᵢΣⱼ≠ᵢρᵢⱼ/(M(M−1)), bounded in (−1/(M−1), 1]). Caveats: correlation captures only linear dependence, and when M exceeds the sample length T the correlation matrix is ill-conditioned (more correlations than independent pairs) — reduce dimension or use information-theoretic redundancy instead. → [D p.14–15]

## Ch. 2 — Harvey, Liu & Zhu

6. **State the Bonferroni, Holm and BHY rejection rules exactly (M tests, levels α_w for FWER, α_d for FDR) and the adjusted p-values.**
   → Bonferroni: reject if pᵢ ≤ α_w/M; p^Bonf = min[M·pᵢ, 1]. Holm: order p₍₁₎ ≤ … ≤ p₍M₎, k = smallest b with p₍b₎ > α_w/(M+1−b), reject H₍₁₎…H₍k−1₎; p^Holm₍ᵢ₎ = min[max_{j≤i}{(M−j+1)p₍ⱼ₎}, 1]. BHY: k = largest b with p₍b₎ ≤ b·α_d/(M·c(M)), reject H₍₁₎…H₍k₎; p^BHY₍M₎ = p₍M₎, p^BHY₍ᵢ₎ = min[p^BHY₍ᵢ₊₁₎, M·c(M)·p₍ᵢ₎/i]; c(M) = Σ_{j=1}^{M} 1/j for arbitrary dependence (c(M) = 1 only under independence/positive dependence). → [H p.13–17 (17–21)]

7. **In the Table 4 example (M = 10; t = 1.99, 2.63, 2.21, 3.43, 2.17, 2.64, 4.56, 5.34, 2.75, 2.49), how many factors does each procedure discover, and at what p-value cutoff?**
   → Single tests 10; Bonferroni 3 (tests 4, 7, 8; cutoff 0.5%); Holm 4 (adds test 9; cutoff 0.60%); BHY 6 (tests 8, 7, 4, 9, 6, 2; cutoff 0.85%; c(10) = 2.93); all at 5%. → [H p.14 (18), p.16–17 (20–21)]

8. **What are the implied t-statistic hurdles over time when all tried factors are assumed published (M = R), and how does each procedure behave?**
   → With α_w = 5% (Bonferroni/Holm) and α_d = 1% (BHY): Bonferroni rises monotonically from 1.96 (1967) to 3.78 by 2012 and 4.00 by 2032 (single-test p 0.02%/0.01%); Holm tracks just below (3.64 at 316 factors, 3.29 at 113); BHY is non-monotonic and stabilizes at 3.39 (p 0.07%) after 2010 because the law of large numbers pins FDR; BHY at 5% is 2.78 (2012) / 2.81 (2032), giving "a minimum threshold … about 2.8" (p 0.5%). → [H p.20–22 (24–26)]

9. **How do the authors count the trials nobody published, and what hurdles result?**
   → Fit a truncated exponential to published |t| above 2.57: λ̂ = 1/(t̄ − c) = 2.07 → P(unobserved) = 1 − exp(−2.57/2.07) = 71.1%; 238 of 316 factors have t > 2.57 → M ≈ 824 (bootstrap median 817 [731, 947]); ≈ 30% of t in (1.96, 2.57) are hidden. Resulting benchmarks: Bonferroni 4.01, Holm 3.96, BHY 3.68 (1%) / 3.17–3.18 (5%); with c(M) = 1: 3.05 (5%) / 3.17 (1%). The correlation model (ρ ≈ 0.2, M ≈ 1,300–1,800) gives ≈ 3.9 (FWER 5%) and ≈ 3.0 (FDR 1%). Conclusion: a new factor needs t > 3.0 (p ≈ 0.27%); of 296 published significant factors 158/142/132/80 are false under Bonferroni/Holm/BHY(1%)/BHY(5%). → [H p.24 (28), p.30–31 (34–35), p.33 (37), p.42–44 (46–48)]

10. **Our S1 pre-registration says "bootstrap 95% CI excluding 1.0" with a budget of 12 variants. Restate that hurdle in HLZ's terms and give the corrected number.**
    → A 95% CI excluding the null is a single-test t ≈ 1.96 — the cutoff HLZ retire ("a t-statistic of 2.0 is too low", even for theory-derived factors). For M = 12 at 5%: Bonferroni t ≥ 2.87 (p ≤ 0.42%); BHY with c(12) = 3.10 requires p ≤ 0.13% (t ≥ 3.21) for the best variant, relaxing to p ≤ 0.81% (t ≥ 2.65) only if six variants clear; the paper's floor for a fresh, data-mined claim is t > 3.0. Hurdle should read: DSR ≥ 0.95 at N = 12 for the selected variant, BHY (c(M) = Σ1/j) at 5% across the batch. → [H p.3 (7), p.16–17 (20–21), p.33 (37)]; derivation in the notes file, Ch. 2 Applicability.
