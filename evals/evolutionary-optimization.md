# Evals — Ni, Cao & Zhang, *Evolutionary Optimization of Trading Strategies* (2008), in Soares, Peng, Meng, Washio & Zhou (eds.), *Applications of Data Mining in E-Business and Finance* (IOS Press, FAIA vol. 177, ISBN 978-1-58603-890-8)
Source notes: `domains/backtesting-and-validation/books/evolutionary-optimization-trading-strategies.md`. Page tags: [p.N] = PDF page index of `/tmp/books/evolutionary-optimization/pages.txt`; printed page = N − 11 for the body (roman front matter as printed). Format: question → answer → citation. The trading chapter (Ch. 1) carries five questions per internal section; every other chapter of the volume carries five.

## Ch. 0 — Editors' Introduction

1. **What is the volume actually titled, who edited it, and where in it does *Evolutionary Optimization of Trading Strategies* sit?**
   → *Applications of Data Mining in E-Business and Finance*, edited by Carlos Soares, Yonghong Peng, Jun Meng, Takashi Washio and Zhi-Hua Zhou, IOS Press 2008, Frontiers in Artificial Intelligence and Applications vol. 177, ISBN 978-1-58603-890-8; the trading chapter by Jiarui Ni, Longbing Cao and Chengqi Zhang (UTS Sydney) occupies printed pp. 11–24 (PDF p.22–35), doi 10.3233/978-1-58603-890-8-11. → [p.2–5 (i–iv), p.10 (ix), p.22 (11)]

2. **List the six CRISP-DM steps the editors use to organise application issues.**
   → Business understanding, data understanding, data preparation, modeling, evaluation, deployment. → [p.13 (2), Fig. 1 p.14 (3)]

3. **What does the editors' introduction say about the CRISP-DM guide's handling of deployment, and what two mechanisms do they say are required after deployment?**
   → The guide's "graceful handing over of responsibilities of the deployment step by the data analyst can be the cause for the failure of a DM project"; because a model "cannot be guaranteed … to function correctly forever, monitoring and maintenance mechanisms must be implemented", possibly automatic relearning (Giuffrida's model is updated daily), plus "gradual integration with suitable live testing". → [p.16 (5)]

4. **How do the editors characterise the evolutionary approach of Ni et al., and what workshop did the papers come from?**
   → An evolutionary computation approach "that favors trading models with higher stability, which is essential for success in this application domain"; extended papers from the Data Mining for Business workshop held with PAKDD 2007 in Nanjing. → [p.13 (2), p.17 (6)]

5. **What inconsistency exists between the editors' reference list and the volume's own pagination for the Ni et al. chapter?**
   → The reference list gives "pages 13–26" (and offsets chapters by a varying amount — +2 for Kaya "27–35" and Sousa "47–52", but +6 for Datta; verified 2026-09-04), while the running heads print the chapter at pp. 11–24. → [p.20 (9) vs p.22 (11)]

## Ch. 1 — Evolutionary Optimization of Trading Strategies (Ni, Cao, Zhang)

### 1a. Framing and problem definition

6. **Write the trading-strategy set Ω as the chapter defines it and name each symbol.**
   → Ω = {r₁,…,r_m} = {(t, b, p, v, i) | t ∈ T, b ∈ B, p ∈ P, v ∈ V, i ∈ I}: T the set of trading-signal times, B = {buy, sell, hold} the behaviours, P and V the prices and volumes matched to the signal times, I the instruments. → [eq. 1, p.23 (12)]

7. **What are the two objectives and the subset condition of an "optimal and actionable" strategy set?**
   → tech_int() → max{tech_int()} and biz_int() → max{biz_int()}, subject to Ω̃ = {e₁,…,e_n} ⊂ Ω with m > n — a strict subset of the candidate set is selected; tech_int and biz_int are "general technical and business interestingness metrics". → [eq. 2–3, p.24 (13)]

8. **Name the six market organisational factors M and the two constraint types in C.**
   → M = {I, A, O, T, R, E}: traded instruments, market participants, order-book forms O = {(t, b, p, v)}, trading session/time frame, market rules, execution system; C = {M, D} — market-microstructure and data constraints, with Σ = {δ_ik | c_i ∈ C, 1 ≤ k ≤ N_i}. → [Table 1, p.25 (14)]

9. **Which data-snooping paper is cited in the chapter's first paragraph, and is any snooping correction applied later?**
   → Sullivan, Timmermann and White, "Data-snooping, technical trading rule performance, and the bootstrap", Journal of Econometrics 1999 (reference [3]); no correction is applied anywhere — results are counts of instruments beating buy-and-hold with no null distribution. → [p.22 (11), p.32 (21), p.34 (23)]

10. **What reasons does the chapter give for choosing evolutionary computing, and what does it say prior work over-emphasised?**
    → Evolutionary computing "is good at high dimension reduction, and generating global optimal or near-optimal solutions in a very efficient manner"; prior work "mainly focused on extracting interesting trading patterns of statistical significance" and on "demonstrating and pushing the use of specific data mining algorithms", so "many interesting trading strategies are found, while few of them are applicable in the market". → [p.23 (12)]

### 1b. The strategy and the genetic algorithm

11. **Write the moving-average and the double-MA signal definitions with every symbol.**
    → M_t(l) = (1/l) Σ_{i=0}^{l−1} P_{t−i}, P the price. With l₁ < l₂: S_t = 1 if M_t(l₁) > M_t(l₂), M_{t−k}(l₁) < M_{t−k}(l₂), and M_{t−i}(l₁) = M_{t−i}(l₂) for all i ∈ {1,…,k−1}; S_t = −1 if M_t(l₁) < M_t(l₂), M_{t−n}(l₁) > M_{t−n}(l₂), and equality for i ∈ {1,…,n−1}; 0 otherwise; k, n arbitrary positive integers; 1 = buy, −1 = sell, 0 = hold. The filtered variant acts only when the gap exceeds a percentage θ. → [eq. 4–5, p.26 (15)]

12. **Give the search-space constraints of Table 2 for the filtered double-MA strategy, and the implied grid size.**
    → l₁ integer, 1 ≤ l₁ ≤ 20; l₂ integer, 4 ≤ l₂ ≤ 50 with l₂ > l₁ + 3; θ real, 0 ≤ θ ≤ 0.04 at precision 10⁻⁴ (the integers are printed with "precision 100"). Derived: 730 feasible (l₁, l₂) pairs × 401 θ values = 292,730 cells — a figure the chapter does not state. → [Table 2, p.28 (17)]

13. **What population size was chosen and why; what crossover and mutation rates; and which GA settings were found "almost irrelevant"?**
    → Population 40 — pilot tests showed execution time proportional to population size and "little or no improvement to the fitness after the population size goes above 40"; crossover rate 0.8 (a larger rate helps business performance but "the improvement is not significant"); mutation rate "is almost irrelevant in this problem" — neither performance nor execution time is evidently affected. → [p.28–29 (17–18)]

14. **State the crossover operator step by step.**
    → Parents M = {m₁,…,m_n}, D = {d₁,…,d_n}; pick one parameter index x from 1…n and β ∼ U(0,1); b_x = m_x − β(m_x − d_x), c_x = d_x + β(m_x − d_x); children C₁ = {m₁,…,b_x,…,m_n}, C₂ = {d₁,…,c_x,…,d_n}; if either violates a constraint, go back to the random draw until two valid children result. → [p.28 (17)]

15. **How much execution time does the evaluation-history cache save, and which two GA facts needed for a trial count are never stated?**
    → About 25–30 %; the termination criterion and the number of generations (hence the number of fitness evaluations) are never given. → [p.27 (16), p.29 (18), p.30 (19)]

### 1c. Empirical study on the ASX (Tests 1–4)

16. **Describe the data set, capital, costs and the in-/out-of-sample split.**
    → 32 securities and 4 indices on the ASX, daily OHLCV from CommSec, June 1996–August 2006 (≈ 2,500 trading days); initial capital AU$10,000 per security, AU$1,000,000 per index; transaction cost 0.2 % of traded value per trade (buy or sell); in-sample 1997–1998 (2 years), out-of-sample 1999–2005 (7 years); "we are only concerned about the profit over the out-of-sample period". → [p.31 (20)]

17. **Define Tests 1–4 and the number of runs behind each reported number.**
    → Test 1: five strategies (MA, BB, KD, RSI, CBO) with "typical settings" from Ashkon.com on the OOS data, once per pair. Test 2: GA optimised on the OOS data itself — "only theoretical values". Test 3: GA on the 2-year in-sample, parameters applied to the 7-year OOS — "reflects exactly how backtesting is used in reality". Test 4: moving window, 2 years in-sample then the following year out-of-sample, repeated. Tests 2–4: 30 runs per (strategy, instrument) pair, the average reported. → [p.31–32 (20–21)]

18. **Reproduce the P_i > P_BH rows of Table 3 (counts of 36 instruments).**
    → P₁ > P_BH: MA 4, CBO 3, BB 3, RSI 0, KD 4. P₂ > P_BH: 28, 27, 23, 33, 35. P₃ > P_BH: 8, 3, 2, 1, 2. P₄ > P_BH: 4, 4, 1, 1, 3. → [Table 3, p.32 (21)]

19. **Reproduce the P_i > P_j rows of Table 3.**
    → P₂ > P₁: 36 for all five strategies. P₃ > P₁: MA 25, CBO 27, BB 25, RSI 35, KD 29. P₄ > P₁: 22, 26, 21, 36, 36. P₄ > P₃: 14, 19, 16, 24, 17. → [Table 3, p.32 (21)]

20. **What are the authors' first, third and fifth conclusions from Table 3?**
    → (1) Typical settings "are rather poor … we can not rely on the typical settings given by the professional traders or the trading software." (3) Test 2's superiority "is practically not achievable … Theoretically, there is an optimal setting, while practically it does not exist beforehand." (5) "There is no apparent difference between the result of Test 3 and that of Test 4" — the change of in-/out-of-sample lengths "show[s] no effect". → [p.32 (21)]

### 1d. Business-performance stabilisation

21. **Write the stabilised fitness function with every symbol, and the quantity it maximises.**
    → For P = (p₁,…,p_n) build 2n disturbed settings P_i¹ = (…, p_i(1+δ), …) and P_i² = (…, p_i(1−δ), …), δ the disturbance factor; W and W_i^j the final wealths of P and of the disturbed settings; D_max = max{|W_i^j − W| : i = 1…n, j = 1,2}; C the initial wealth; F = (1 − D_max/C) + W/C. Since F = 1 + (W − D_max)/C, the GA maximises W − D_max. The value of δ is never given. → [p.33 (22)]

22. **Reproduce Table 4.**
    → P₃* > P₃: MA 17, CBO 18, BB 14, RSI 19, KD 13. P₄* > P₄: MA 19, CBO 19, BB 24, RSI 19, KD 18 (of 36 instruments). → [Table 4, p.34 (23)]

23. **What are the average effects of the stabilised fitness on Tests 3 and 4, and how do the authors describe the Test 3 effect?**
    → Test 4* is on average 1.1 % better than Test 4 per strategy–security pair and "equal to or better … for all five trading strategies"; Test 3* is 0.46 % worse than Test 3; "the effect on Test 3 is chaotic". → [p.33–34 (22–23)]

24. **How do the authors explain the different effects on Tests 3 and 4?**
    → In Test 3 the 7-year out-of-sample period "is too long compared with the 2 years' in-sample length, and no optimal parameter settings can keep working well for such a long period"; in Test 4 the out-of-sample length is 1 year per 2-year in-sample, so "the stability of the parameter setting can be kept much better". → [p.34 (23)]

25. **Why does the chapter say in-sample optima fail out of sample, and what is its final verdict and stated future work?**
    → The best in-sample setting "may get over optimized and is so fragile that any small disturbance to the trading data may result in a big performance degradation" as market conditions evolve; verdict: "Experimental results show that this approach is promising"; future work: "solutions with more stable performance during the out-of-sample period". → [p.33 (22), p.34 (23)]

## Ch. 2 — SVM for Credit Risk Modeling (Kaya, Gurgen, Okay)

26. **Describe the German credit data set and the SVM hyper-parameters used.**
    → UCI German credit: 1,000 instances (300 bad, 700 good), 20 attributes (7 numerical, 13 categorical); RBF kernel K(x_i, x_j) = exp(−γ‖x_i − x_j‖²) with C = 32.768 and γ = 0.000120703125 from LIBSVM's grid.py. → [p.38 (27)]

27. **What accuracies did SVM and logistic regression reach under 10-fold CV, and what did the authors conclude?**
    → SVM 75.8 %, LR 75.6 %; "we used only one data set and this is not enough to draw a general conclusion"; logistic regression "always has the advantage of transparency … and is still preferable in case of slight improvements". → [Table 1, p.38–39 (27–28)]

28. **Reproduce Table 2 (critical vs non-critical region) and state how ε was chosen and on which partition.**
    → ε = 0.4 "by trial and error"; training 490 good/210 bad, validation 210 good/90 bad. Critical region: 35 false, 27 true, 62 total, accuracy 43.5 %, error 56.5 %; non-critical: 37/201/238, 84.5 %/15.5 %; overall 72/228/300, 76.0 %/24.0 %; rejecting 20.7 % (62 of 300) yields 84.5 % on the rest. → [p.40 (29)]

29. **Give the cascade classification rule and the Table 3 accuracies.**
    → c = 1 if w·φ(x) + b ≥ ε; −1 if w·φ(x) + b ≤ −ε; otherwise reject and forward to logistic regression. Cascade SVM-LR 80.3 %, SVM 76.0 %, LR 78.7 % on the 300-instance validation partition. → [p.40–41 (29–30)]

30. **State the five-step PD-from-SVM methodology and its final formula.**
    → (1) Sort training instances by SVM output o = w·φ(x) + b; (2) split into k equal buckets; (3) bucket default rate DR_{B_i} = Σ_{x_j∈B_i} y_j / N_i; (4) bucket mean output O_{B_i} = Σ (w·φ(x_j) + b)/N_i; (5) regress ln(DR) on O → ln(PD) = a·o + b, so PD = e^{a·o+b}, on the assumption that PD decreases exponentially with output. → [eq. 13–15, p.42–43 (31–32)]

## Ch. 3 — Data Mining in the Evaluation of Client Credibility (Dong-Peng, Jin-Lin, Lun, Chao)

31. **Which two algorithms and which tool are combined, and what is the claimed relationship between them?**
    → C4.5 and Apriori in WEKA; "if we assign a fixed attribute as the target attribute, the association rules can become classification rules … classification rules are special instances of association rules". → [p.46 (35), p.50 (39)]

32. **Define support and confidence as the chapter does.**
    → Support of X→Y = the proportion of transactions containing both X and Y, P(X ∪ Y); confidence = the proportion of transactions containing X that also contain Y, P(Y | X); rules are kept if both exceed minsupport and minconfidence. → [p.49 (38)]

33. **How was the decision tree validated and selected?**
    → Ten-fold cross-validation — "split the data randomly into 10 folds, and iteratively make each set to be the test data" — then "select the results that have the highest accuracy as the resulting decision tree". → [p.51 (40)]

34. **Which attributes appear in the ten-row illustrative data table?**
    → Sex (Male/Female), age band (<30, 30–50, >50), marital status (Single/Married) and credibility (High/Low) — nine High rows and one Low (Male, <30, Married). → [Table 1, p.50 (39)]

35. **List three of the credibility rules the chapter reports.**
    → Stable professions (public officials, employees of well-benefited enterprises) → higher credibility; employer-provided housing → higher; professional posts (engineers, economists, chartered accountants, outstanding teachers) → favoured; junior college ≈ bachelor's degree but not for higher degrees; documented stable income with growth prospects → higher; existing accounts/cards with regular cash flow → higher. → [p.52–53 (41–42)]

## Ch. 4 — Tripartite Scorecard for the Pay/No Pay Decision (Sousa, da Costa)

36. **Describe the sample, labels, windows and split.**
    → 187,733 records from the leading Portuguese retail bank, SAS Enterprise Miner; good = the DDA cured within 30 days; three-month observation window before the decision month, 30-day performance window after; 47 characteristics; 70 % training, 20 % validation, 10 % test; 18 % defaulter / 82 % non-defaulter preserved. → [p.57 (46)]

37. **Give the loss-matrix parameters and the resulting cost asymmetry.**
    → Normalised p_c = 0.28, M = 0.22, f⁺ = 0.44, f⁻ = 0.34; misclassifying a defaulter costs 18 (cheques) or 10 (other transactions); the matrix weights customers wrongly predicted as non-defaulters 1:49. → [p.58 (47)]

38. **State the optimal-cutoff formula for a general loss matrix and the two thresholds obtained.**
    → Compare l₁p_d + l₃(1 − p_d) (predict defaulter) with l₂p_d + l₄(1 − p_d) (predict non-defaulter); cutoff = (1 + (l₂ − l₄)/(l₃ − l₁))⁻¹; 0.5 for the equal-loss matrix, 0.02 for the estimated matrix. → [p.58–59 (47–48)]

39. **Reproduce the loss-minimising and error-minimising rows for the decision tree and the two naïve baselines.**
    → Loss-minimising: tree loss 0.697, specificity 28.4 %, sensitivity 98.8 %, error 58.9 %; Naïve 1 (refuse all) 0.820/0 %/100 %/82.0 %; Naïve 2 (accept all) 8.820/100 %/0 %/18.0 %. Error-minimising: tree 0.083/97.8 %/64.5 %/8.3 %; Naïve 2 0.180/100 %/0 %/18.0 %. → [Table 1, p.59 (48)]

40. **How were the tripartite cutoffs set, and what did the chosen model deliver?**
    → Low cutoff raised from 0.0 until p₃ (defaulters approved) = 0.025; high cutoff lowered from 1.0 until p₄ (non-defaulters refused) = 0.050. Decision tree: cutoffs 7.0 %/23.7 %, specificity 93.2 %, sensitivity 80.2 %, approved defaulters 4.9 %, error 8.0 %, automation 86.6 % — chosen for ≈ 87 % automation (vs 79 % for the incumbent scorecards) with approved defaulters accepted up to 5 %; ≈ 15 % of decisions go to human review. → [p.60 (49)]

## Ch. 5 — Apriori for On-line Advertising (Giuffrida, Cantone, Tribulato)

41. **How is the "market basket" defined, and how is a rule applied at serve time?**
    → Basket = the set of banners a single user has clicked; item = a banner. For each eligible banner B with a rule A₁…A_n → B whose antecedents the user has clicked and B not yet clicked, pick B with probability conf(R) × decay(B), the decay modelling wear-out with impression count. → [p.65–66 (54–55)]

42. **Define the two lifts and explain why the panel design is claimed to be unbiased.**
    → Banner lift = CTR(B) among users who clicked A (C_A) ÷ CTR(B) among all others (C_¬A); overall lift = CTR(execution panel) ÷ CTR(test panel), with users randomly split and both panels run "in parallel during the same time period", which removes "any error due to time based banner CTR change". → [p.67–68 (56–57)]

43. **For rule 31 → 189, give the baseline CTR, the day-8 figures and the whole-period lift.**
    → CTR(189) among all users 3.47 %, "pretty much constant" through the month; days 1–7 untreated (0–4 chance impressions, 0 clicks); day 8: 659 impressions, 82 clicks, 12.4 %, lift 3.58; whole-period lift 2.76. → [p.68–69 (57–58), Table 2]

44. **Reproduce Table 3 (five banners on another site over fifteen days).**
    → 52976: 0.151 % vs 0.073 %, lift 2.06; 75436: 1.195 % vs 0.869 %, 1.38; 64931: 8.025 % vs 1.634 %, 4.91; 53586: 2.759 % vs 1.618 %, 1.71; 75926: 4.498 % vs 0.938 %, 4.80. → [Table 3, p.70 (59)]

45. **What overall improvement was reached and at which minimum-support value; what data volume was used?**
    → +45 % in total clicks at minimum support 50, beyond which the improvement flattens; ≈ 30 M log lines per day collected, a ≈ 60 M-line one-month click-only sample used. → [p.68 (57), p.70 (59)]

## Ch. 6 — PLSA for Corporate Blogs (Tsai, Chen, Chan)

46. **Name the three probabilities of the PLSA aspect model and the three-step generative scheme.**
    → P(b_i) a keyword occurrence in blog entry b_i; P(w_j | z_k) keyword given latent class; P(z_k | d_i) latent class given entry. Scheme: select b_i with P(b_i), pick z_k with P(z_k | b_i), generate w_j with P(w_j | z_k); fitted by EM. → [p.77 (66)]

47. **Describe the corpus.**
    → 1,269 corporate-blog entries from 86 companies (Microsoft, eBay, Samsung, Dell, Amazon, Sony, Google, Apple, Palm, Yahoo top the list), collected April–September 2006; categories Company 20.9 %, Finance 27.4 %, Marketing 21.2 %, Product 30.5 %. → [p.78–79 (67–68)]

48. **Write the similarity measure of the search system.**
    → cos θ_j = d_jᵀq / (‖d_j‖₂ ‖q‖₂), θ_j the angle between query vector q and document vector d_j; results ranked by similarity with a positive threshold. → [eq. 1, p.80 (69)]

49. **What were the top and tenth similarities for the "Dell" query?**
    → 1st "Jeff Clarke on Dell's OptiPlex 745 and More" 0.724232; 10th "Un-concreting the Cow Path" 0.565244. → [Fig. 3, p.81 (70)]

50. **Give the three highest-probability keywords for the Finance and Product topics.**
    → Finance: save 0.015760, money 0.014106, debt 0.007432. Product: mobile 0.013204, battery 0.008454, device 0.008264. → [Tables 5 and 7, p.82 (71)]

## Ch. 7 — A Quantitative Method for RSS Based Applications (Yuan, Jiang, Wu)

51. **What awareness statistics for RSS are quoted?**
    → 12 % of Internet users are aware of RSS and 4 % have knowingly used it. → [p.86 (75)]

52. **Define the initial semantic-distance matrix entries.**
    → e_{i,j} = 0 if i = j; 1 if an rdfs:subClassOf link joins concepts i and j; 2 if an owl:ObjectProperty joins them; X (to be computed) otherwise; e_{i,j} = e_{j,i}; indirect distances by Distance(A, B) = min_i{Distance(A, Parent(A)_i) + Distance(Parent(A)_i, B)}. → [p.89 (78)]

53. **Write the feature-vector element and the recommended steepness.**
    → s_i = e^{α·Dis(e_i, root)} if concept e_i appears in the instance, 0 otherwise; α "is often selected to be −7/MAX(Dis) because e⁻⁷ ≈ 0 when Dis reaches its maximum". → [eq. 3, p.90 (79)]

54. **State the utility used to filter RSS items.**
    → U_i = |VI_s ∧ VI_p| / |VI_s| ≥ ρ, where ∧ takes the componentwise minimum, |·| is the sum of components, VI_s the subscriber's and VI_p the feed's individual-independent vectors, and ρ ∈ [0,1] a vigilance parameter; U = 1 is a perfect match. → [eq. 6, p.92 (81)]

55. **In the job-hunting example, how large is the concept list, and what utility vector did user0 obtain?**
    → 70 concepts (a 70×70 distance matrix), α = 1; user0 (CPLD/FPGA/Verilog hardware engineer): [0.0, 0.0, 0.0, 0.0, 0.0, 0.475, 0.475, 0.175] over jobs J0–J7, so J5 and J6 are the matches. → [p.92–94 (81–83)]

## Ch. 8 — Comparing Negotiation Strategies Based on Offers (Mashayekhy, Nematbakhsh, Ladani)

56. **Write the time-dependent offer function and classify it by β.**
    → φ_a(t) = (t/T^a)^{1/β}, 0 ≤ φ ≤ 1, T^a the agent's deadline; o_j^t = min_j^a + φ_a(t)(max_j^a − min_j^a) when U_j^a is decreasing, min_j^a + (1 − φ_a(t))(max_j^a − min_j^a) when increasing; Boulware if β < 1, Linear if β = 1, Conceder if β > 1. → [eq. 3–4, p.102 (91)]

57. **Give the relative and absolute tit-for-tat formulas.**
    → Relative TFT: P = (o_j^{t−2δ} / o_j^{t−2δ+2}) · o_j^{t−1}; absolute TFT: P = o_j^{t−1} + o_j^{t−2δ} − o_j^{t−2δ+2}; δ > 1 steps ago; the offer is clipped to [min_j^a, max_j^a]. → [eq. 5–7, p.102–103 (91–92)]

58. **Define the extended Levenshtein distance between sessions and its operation costs.**
    → eld(S, R) = min{cost(Op_j) | Op_j transforms session S into R}, cost(Op_j) = Σ_i cost(op_i); operations ins(O), del(O), update(O, O′); cost(ins(O)) = distance(O′, O) with O′ the previous offer, deletion the same (which makes eld symmetric), cost(update(O, O′)) = V·distance(O, O′); computed by dynamic programming. → [eq. 9–13, p.103–104 (92–93)]

59. **Describe the experiment and the buyer strategy mix.**
    → 2,500 simulated single-issue (price) sessions; buyers: relative TFT 15.4 %, random absolute TFT 19.6 %, average TFT 17.6 %, Boulware 15.8 %, Linear 15.4 %, Conceder 16.2 %; only "accepted" sessions and buyer offers used; k-medoids with k = 6. → [p.105–107 (94–96)]

60. **Reproduce Table 3 (most common strategy per cluster).**
    → Cluster 1 relative TFT 98 %; 2 random absolute TFT 100 %; 3 average TFT 90 %; 4 Boulware 88 %; 5 Linear 89 %; 6 Conceder 100 % — cluster 5's impurity is Boulware with β ≅ 1. → [Table 3, p.107 (96)]

## Ch. 9 — Business Interestingness in Actionable Knowledge Discovery (Luo, Cao, Luo, Zhang, Wang)

61. **Write the Phase 1–4 definitions of actionability.**
    → Phase 1: ∀x ∈ X, ∃e: x.tech_obj(e) → x.act(e); Phase 2: tech_obj ∧ tech_subj → act; Phase 3: tech_obj ∧ tech_subj ∧ biz_obj → act; Phase 4: tech_obj ∧ tech_subj ∧ biz_obj ∧ biz_subj → act; in general act(e) = tech_int(e) ∧ biz_int(e). → [Def. 1–5, p.112–114 (101–103)]

62. **What is the chapter's example of a subjective business measure in trading, and its stated actionability test for an association trading rule?**
    → "Beat VWAP"; a rule is technically interesting if it satisfies support and confidence, and "if it also beats the expectation of user-specified market index return then it is a generally actionable rule". → [p.111 (100), p.114 (103)]

63. **Define the debt-amount risk of a pattern.**
    → risk(e→$)_amt = Σ_{i∈itemsets containing e} d_amt_i / Σ_{i∈all itemsets} d_amt_i ∈ [0,1]; likewise risk_dur with durations d_dur = end_date − start_date + 1. → [Def. 8–9, p.115 (104)]

64. **Reproduce Table 2 and its data description.**
    → C,R→$: SUP 0.0011, CONF 0.7040, LIFT 19.4, Z-score 92.1, d_amt 22,074 cents, d_dur 1.7 days, risk_amt 0.034, risk_dur 0.007; I,C→$: 0.0011, 0.6222, 17.1, 87.9, 22,872, 1.8, 0.037, 0.008; C,D→$: 0.0125, 0.6229, 17.1, 293.7, 23,784, 1.2, 0.424, 0.058. Data: 15,932,832 activity records, 495,891 customers, 30,546 debts, 1 January–31 March 2006, Australian social security. → [Table 2, p.116 (105)]

65. **What three directions beyond linear weighting are proposed for combining technical and business interestingness?**
    → Fuzzy weighting of individual interestingness measures; multi-objective optimisation over the measures; fuzzy weighting of patterns — mine and rank separately, fuzzify both sets, aggregate and re-rank. → [p.117 (106)]

## Ch. 10 — Deterministic Crowding EA for a KNN Intrusion Detector (de Toro-Negro et al.)

66. **What is a candidate solution, how is fitness defined, and which measure guides the search?**
    → An n-dimensional weight vector with components in [0,1] multiplying the normalised feature vector; fitness = the k-NN classifier's performance; only classification accuracy C = (TP + TN)/(TP + TN + FP + FN) guides the search, sensitivity S = TP/(TP + FN) is reported. → [p.124 (113), p.128–129 (117–118)]

67. **State the deterministic-crowding replacement rule.**
    → After crossover and mutation of parents p₁, p₂ into children c₁, c₂: if Distance(p₁,c₁) + Distance(p₂,c₂) ≤ Distance(p₁,c₂) + Distance(p₂,c₁), c₁ replaces p₁ iff better and c₂ replaces p₂ iff better; otherwise c₁ competes with p₂ and c₂ with p₁; distance measured in the weight (genotype) space. → [Fig. 3 lines 08–12, p.125 (114)]

68. **Describe the data used and the feature subset.**
    → DARPA/KDD-99: 41 features (9 intrinsic, 10–22 content, 23–31 two-second time window, 32–41 100-connection host window), 22 attack types in DoS, R2U, U2R, PROBE; only DoS attacks, only numerical features (6 of the 9 intrinsic; 38 in all), duplicates removed; 500 normal + 500 DoS vectors, evaluated by leave-one-out. → [p.126 (115), Tables 1–2 p.127–128 (116–117), p.129 (118)]

69. **Give the mutation operators, rates and run length.**
    → Uniform w′_j = U(0,1) and Gaussian w′_j ∼ N(μ = w_j, σ = min(1 − w_j, w_j)), each used with probability 0.5; mutation rate 0.6; single-point real-coded crossover; 400 iterations with 50 individuals; accuracies 95–99 %. → [p.129 (118)]

70. **Reproduce the C and S rows of Table 3 and the literature comparison.**
    → Solutions 1–4: C = 97.2, 97.3, 97.2, 94.4 %; S = 98.1, 98.4, 98.1, 99.0 %; feature #12 weighted 0.98 in solution 1 vs 0.04 in solution 2. Literature on the same data: k-means 97.85 %, rule-based 96.9 %, decision trees 97.5 %. → [p.129–130 (118–119)]

## Ch. 11 — FDI and Economic Development in the Yangtze Delta (Wu, Li, Jiang)

71. **Give the OLS regression of GDP on cumulative FDI and its diagnostics.**
    → y_c = 645.08 + 2.12x (hundred million USD), R² = 0.9855, F = 1,017.46, t on x = 31.89764; DW = 0.64 (0.638864) below d_L = 1.13 → first-order serial correlation; LM test → higher-order; White test F = 4.008951 (p = 0.046406), Obs·R² = 6.008049 (p = 0.049587) → heteroscedasticity; Cochrane–Orcutt gives y_c = 257.43 + 2.47x. → [p.134–135 (123–124), Tables 2–3]

72. **Write the total-investment model and the long-run squeeze coefficient with its interpretation.**
    → I_t = α + β₁F_t + β₂F_{t−1} + β₃F_{t−2} + β₄I_{t−1} + β₅I_{t−2} + β₆G_{t−1} + β₇G_{t−2} + ε_t, I the investment/GDP ratio, F the FDI/GDP ratio, G the GDP growth rate; β̂ = Σ_{j=1}^{3}β_j / (1 − Σ_{j=4}^{5}β_j); β̂ = 1 parallel, > 1 squeeze-in (crowding in), < 1 squeeze-out. → [eq. 4–5, p.137 (126)]

73. **Reproduce Table 5.**
    → Result 1 (all seven): 2.28, −2.78, −1.48, 0.38, 1.36, 0.22, −0.03; adjusted R² 0.299, F 1.79; β̂ = 2.67. Result 2 (G_{t−1} dropped): 2.45, −2.75, −1.81, 0.43, 1.48, 0.20; adjusted R² 0.665, F 5.63; β̂ = 2.30. → [p.138–139 (127–128)]

74. **What growth figures for the Delta are quoted?**
    → GDP USD 64.195 bn (1990) → 595.652 bn (2006), +827.88 %; actual FDI USD 366 m (1990) → 33.427 bn (2006), > 90-fold; China's 2006 FDI USD 69.47 bn; FDI grew 32.59 %/yr vs GDP 14.94 %; FDI share of fixed-asset investment 1.92 % (1985), 2.27 % (1990), 20.03 % (1994). → [p.132–133 (121–122), p.139 (128)]

75. **Give the Cobb–Douglas estimates.**
    → log(Y/K) = 2.6825 + 0.5689·log(N/K), R² = 0.9147, F = 15.3666; θ = 0.4311, A = 14.6223, so Y = 14.6223 K^{0.4311} N^{0.5689}; employment contribution y_N = 0.5689·n/y by the Solow growth-velocity equation. → [eq. 8–10, p.141 (130)]

## Ch. 12 — Sequence Mining for Resource Demand Forecasting (Datta, Hu, Ray)

76. **Formalise a project as the chapter does.**
    → P_i = (O_{i,1}, O_{i,2}, …, O_{i,T_i}), O_{i,j} ∈ ℝ^D, Σ_{k=1}^{D} O_{i,j}(k) = 1, O_{i,j}(k) ∈ [0,1] the proportion of resource hours in job role k in week j; T_i varies, so each project is a variable-length multivariate sequence on the (D − 1)-simplex. → [p.146 (135)]

77. **Why Dirichlet emissions, why a left-to-right topology, and why semi-Markov?**
    → Proportions live on the simplex → Dirichlet f_d(x | b) = (1/B(b)) Π x_i^{b(i)−1}; phases occur in sequence without repeating → non-ergodic left-to-right HMM with strict start/end and no state skipping; phase durations "may not necessarily follow a geometric distribution" implicit in a first-order HMM → explicit Gamma durations f_g(x | ψ, θ) = x^{ψ−1}e^{−x/θ}/(θ^ψ Γ(ψ)), making it a hidden semi-Markov model. → [eq. 1–3, p.147 (136)]

78. **How are the numbers of states and clusters chosen?**
    → States per HsMM iteratively by the Bayesian Information Criterion; number of clusters by a modified BIC called partition_BIC; a dimension-reduction step keeps informative job roles and lumps the rest into "other". → [p.147–148 (136–137)]

79. **List the four steps of template-based staffing forecast.**
    → (1) Label the new project from the taxonomy via its business attributes; (2) compute phase durations from the Gamma means or scale them to a fixed total duration; (3) estimate hours per phase from experts or a revenue–hours relationship; (4) distribute hours across job roles by the Dirichlet means; aggregate weekly across projects. → [p.149–150 (138–139)]

80. **Summarise the IBM result and the taxonomy-building outcome.**
    → 250 SAP-related IBM GBS projects of ≥ 10 weeks; 66 job roles reduced to 7 modelled + "other"; six clusters; Cluster 1 begins with Package Solution Integration Consultants (dimension 35) then adds a Project Manager (41), Application Developer (4), Application Architect (2) and Business Development Executive (6); Cluster 2 is a roadmap/blueprint type led by a PM. The authors "were unable to find clear relationships between the project attributes … and project staffing patterns", so experts mapped clusters to names such as "Phase 1/Blueprint"; no formal labelling model was built. → [p.150–151 (139–140)]
