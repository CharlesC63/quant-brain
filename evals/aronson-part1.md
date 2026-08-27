# Evals — Aronson, *Evidence-Based Technical Analysis* (2007), part 1 (PDF pp. 1–190: Introduction, ch. 1–3, start of ch. 4)
Companion to `domains/backtesting-and-validation/books/aronson-part1-ch01-04.md`. Format: question → expected answer → citation [PDF page (printed page)]. A correct answer must contain the bolded elements; numbers must be exact.

## Introduction [p.17–27]
1. **Q:** What test decides whether a TA claim is even a candidate for belief, and what does it require?
   **A:** The **discernible-difference test** (Hall): the state of affairs if the claim is true must be **recognizably different** from the state of affairs if it is false; most popular TA forecasts fail because they are too vague to ever be shown wrong. [p.19 (3)]
2. **Q:** Define knowledge as Aronson uses it, and give the example of a true belief that is not knowledge.
   **A:** **Justified true belief** — cognitive content, true (or probably true), and believed on sound inference from solid evidence. A prehistoric person who believed the sun's motion was due to the earth's rotation held a true belief without justification, hence not knowledge. [p.20 (4)]
3. **Q:** Why is subjective TA "worse than wrong"?
   **A:** A wrong statement at least has cognitive content that can be tested; subjective TA's propositions are **empty claims** that cannot be confirmed or contradicted, so they are **insulated from empirical challenge** and must be taken on faith. [p.21–23 (5–7)]
4. **Q:** In what sense is a profitable back test "necessary but not sufficient"?
   **A:** A rule with predictive power should back-test profitably, but a profitable back test can also arise from **luck** or from the **upward bias of data mining**; separating these requires statistical inference. [p.22 (6)]
5. **Q:** What does Part Two of the book test, and on what data?
   **A:** Approximately **6,400 (6,402) binary long/short rules** on the **S&P 500** over **25 years** of history, evaluated with tests designed for data-mining bias. [p.27 (11), p.37 (21)]

## Ch. 1 — Objective Rules and Their Evaluation [p.31–47]
6. **Q:** State the programmability criterion.
   **A:** A method is objective **if and only if** it can be implemented as a **computer program that produces unambiguous market positions** (long, short, or neutral); anything that cannot be so reduced is by default subjective. [p.32 (16)]
7. **Q:** What is a rule, and what is a signal?
   **A:** A rule is a **function** transforming one or more input time series into an output time series of recommended positions (+1 long, −1 short, 0 neutral); a signal is a **change in the output value**. [p.32 (16)]
8. **Q:** What are the two factors, unrelated to predictive power, that drive the unwanted component of back-test return?
   **A:** (1) the rule's **long/short position bias** (time spent +1 vs −1) and (2) the market's **net trend** (average daily change) over the test period; if either is zero the unwanted component vanishes. [p.39–40 (23–24)]
9. **Q:** Write the expected-return formula for a non-predictive rule, and compute it for the book's two examples.
   **A:** `ER = [p(L) × ADC] − [p(S) × ADC]`, p(S) = 1 − p(L), ADC = average daily change. S&P 500 1976–2004 (~7,000 days) had ADC = **+0.035%/day** (+9.21897% annualized); a 90%-long random rule → **0.028%/day = 7.31%/yr**; a 60%-long random rule → **0.007%/day = 1.78%/yr**. [p.41–43 (25–27)]
10. **Q:** What is the detrending procedure, and what must the detrended series NOT be used for?
    **A:** Compute the market's average daily (log) change over the test window and **subtract it from every day's change**, so the expected return of any non-predictive rule is zero regardless of position bias. The detrended data is used **only to compute rule returns**; signals are generated from the actual (raw) series. [p.43–44 (27–28)]
11. **Q:** Give the detrended daily rule-return equation assuming close-based signals.
    **A:** `R_0 = POS_0 × [log(O_{+2}/O_{+1}) − ALR]` where POS_0 is the position as of the close of day 0, O_{+1} and O_{+2} are the next two days' opens (execution at the **next open**, never the signal close), and ALR is the average log return over the back test. [p.45–46 (29–30)]
12. **Q:** Why does Aronson omit trading costs, and when must they be included?
    **A:** His aim is to find rules with **predictive information**, and costs "can obscure the value of a rule that reverses frequently"; costs (commissions and slippage from spread and impact) must be included if the rule is to be used **stand-alone for trading**. [p.47 (31)]

## Ch. 2 — The Illusory Validity of Subjective TA [p.49–117]
13. **Q:** How many variables can the unaided mind evaluate configurally, and how many combinations must be evaluated to choose among five indicators?
    **A:** At most **three** configural factors (conscious memory holds 7 ± 2 chunks); five indicators imply **26 combinations** (10 pairs, 10 triplets, 5 quadruplets, 1 quintuplet); 3 binary variables have 8 configurations but a linear sum only 4 values. [p.58–60 (42–44)]
14. **Q:** Which two forecasting professions are well calibrated, and why?
    **A:** **Meteorologists and horse-race handicappers**: they face similar problems every day, make **explicit falsifiable probabilistic predictions**, and get **swift, precise feedback**. [p.63 (47)]
15. **Q:** Quote two of the overconfidence statistics.
    **A:** Any two of: doctors **88% confident / 20% correct** on pneumonia; chemical-company managers **90% confident / 50% right**; computer executives **95% / 80%** on general facts and **95% / 58%** on their own company; analysts' average earnings-forecast error **44%** on over **500,000** forecasts. [p.62 (46)]
16. **Q:** What are the two ways a real-time forecast can be made falsifiable, and what is Aronson's sample forecast?
    **A:** Specify (1) the **outcomes that would constitute a forecast error**, or (2) the **evaluation procedure and when it will be applied**. Example: "The S&P 500 will be higher twelve months from today, and will not decline more than 20 percent from current levels within that time." [p.63, p.74 (47, 58)]
17. **Q:** Describe the Nixon-China hindsight study result.
    **A:** Two weeks after the 1972 trip, **67%** of students recalled their pre-trip predictions as more accurate than they were; after several months the figure rose to **84%**; warnings about hindsight bias do not reduce it. [p.72 (56)]
18. **Q:** What is "pattern renaming," with the book's example?
    **A:** Obscuring a prediction error by relabeling the failed pattern as a successful instance of a different one: an **upside breakout that fails is renamed a successful bull trap**. Objective definitions and predefined evaluation criteria prevent it. [p.80–81 (64–65)]
19. **Q:** Give the Smedslund nurses' cell counts and show why there is no correlation.
    **A:** Symptom & disease **37**, symptom & no disease **17**, no symptom & disease **33**, neither **13**. P(disease | symptom) = 37/54 = **0.685**; P(disease | no symptom) = 33/46 = **0.717** — essentially equal, yet over **85%** of nurses said the symptom predicted the disease because they attended only to the upper-left (confirmatory) cell. The proper test is **chi-square** on all four cells. [p.92–93 (76–77)]
20. **Q:** What three characteristics make a subjective method most immune to contradicting evidence?
    **A:** (1) an **elaborate causal explanation / compelling story**, (2) **high retrofit power**, (3) **no ability to generate falsifiable predictions** — e.g., Elliott Wave, Hurst cycles, astrology, Gann. [p.85 (69)]
21. **Q:** What did the random-reinforcement pigeon experiment show, and what is its TA analogue?
    **A:** Random reinforcement for **60 seconds** produced pecking that persisted **3.5 hours** after rewards stopped — **210×** the reinforcement period; belief in an illusory TA correlation is randomly reinforced by chance successes and is therefore extremely resistant to extinction. [p.97 (81)]
22. **Q:** State the five-step flawed chain of reasoning behind visual chart analysis and identify the broken link.
    **A:** (1) random data should look random (formless), (2) this stereotype should show in **all samples regardless of size**, (3) a small sample doesn't match it, (4) so the data is nonrandom, (5) so look for predictive patterns. The flaw is step 2 — **sample-size neglect**, a violation of the Law of Large Numbers (100,000 tosses give 0.497–0.503 heads; 10 tosses easily give 0.30 or 0.70). [p.112–115 (96–99)]
23. **Q:** Distinguish the clustering illusion from the gambler's fallacy.
    **A:** Both stem from expecting random sequences to alternate more and streak less than they do. The **clustering illusion** (prior: process is nonrandom) reads a streak as a trend with momentum; the **gambler's fallacy** (prior: process is random) expects a reversal after a streak. On a truly random process both are wrong — random walks have no memory. [p.115–116 (99–100)]

## Ch. 3 — The Scientific Method and TA [p.119–179]
24. **Q:** Which forms of the conditional syllogism are valid, which are fallacies, and which fallacy do TA articles commit?
    **A:** Valid: **affirming the antecedent** and **denying the consequent**. Invalid: **affirming the consequent** and **denying the antecedent**. TA articles commit affirming the consequent: "If rule X has predictive power, then it back-tests profitably; the back test was profitable; therefore X has predictive power." [p.133–135 (117–119)]
25. **Q:** How does Aronson quantify the effect of sample size on an inductive conclusion?
    **A:** A 0.7 success rate from **1,000** signals vs from **10** signals: the 10-instance conclusion is "at least **10 times** more uncertain." He also warns that a long/neutral rule tested only in rising markets is unrepresentative and profitable even without skill. [p.139 (123)]
26. **Q:** What is Hume's problem, and why does the probabilistic rescue of induction fail?
    **A:** No amount of observation compels a general conclusion, and any rule of induction would itself need justification by a prior induction — an **infinite regress**. The probabilistic rescue fails because P(A predicts B) = (times A followed by B) / (all instances of A), and with an **infinite number of future instances** the ratio is zero however many past observations exist. [p.143 (127)]
27. **Q:** Explain Popper's "necessary but not sufficient" with the black swan, and name the fallacy confirmatory evidence tempts.
    **A:** Four legs are necessary for a dog but not sufficient; white swans never prove "all swans are white," while **one non-white swan** falsifies it. Confirmatory evidence tempts **affirming the consequent**; falsification uses **denying the consequent**, a valid form. [p.147–148 (131–132)]
28. **Q:** How is the gain in knowledge from falsifying a hypothesis related to its information content, and which EMH version illustrates this?
    **A:** **Inversely**: falsifying a timid, hard-to-falsify hypothesis teaches the most. EMH-weak (efficient only with respect to past price/volume/technical data) is the least informative and hardest to falsify, so its falsification would be the biggest gain; the null hypothesis is the most timid hypothesis of all. [p.153–155 (137–139)]
29. **Q:** Contrast the proper and improper responses to falsification with the book's two cases.
    **A:** Proper: Adams and Leverrier saved Newton's laws by predicting a **new fact** — an eighth planet (Neptune, 1846) — at a specified location. Improper: EMH defenders invented **risk factors after** the studies showing excess returns from price-to-book, PE and TA — **ad hoc hypotheses**, Popper's "falsification immunization," which drains the theory of information content. [p.156–159 (140–143)]
30. **Q:** Lay out the 200-H example: why can't a profitable back test prove it, and how is it proven indirectly?
    **A:** 200-H: upward penetrations of the 200-day MA by the DJIA produce, on average, profitable long positions over three months. "If 200-H, then profitable back test; profitable; therefore 200-H" affirms the consequent. Form **Null-200** (no profits); "If Null-200, then unprofitable back test; the back test was profitable; therefore Null-200 is false," and by the **Law of the Excluded Middle** 200-H is true. [p.161–162 (145–146)]
31. **Q:** Give the Chang & Osler head-and-shoulders parameters: volatility measure, zigzag thresholds, and the three symmetry/completion rules.
    **A:** V = **standard deviation of daily % price changes over the most recent 100 trading days**; 10 zigzag thresholds = V × **{1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0}**. Vertical symmetry (X = midpoint of AB, Y = midpoint of DE): **A > Y, E > X, B < Y, D < X**. Horizontal: head-to-shoulder distance not more than **2.5×** the other. Completion: time from right shoulder E to neckline penetration (D4) **≤** time between shoulders A and E (D3). Entry only after the right shoulder is detected by the zigzag (look-ahead guard). [p.170–176 (154–160)]
32. **Q:** What were C&O's results on stocks, and what benchmark did they use?
    **A:** **100 randomly selected stocks, July 1962–December 1993**, ≈ one signal per stock per year, **> 3,100 signals**; benchmark = the same pattern on **pseudo-price histories** built by randomly reordering actual price changes. Real signals lost ≈ **0.25%** per 10-day hold vs **0.03%** on pseudo data — "head-and-shoulders trading are not profitable"; users are "noise traders." On currencies: profitable in 2 of 6, beaten by a plain zigzag rule, and no value as a filter. [p.176–177 (160–161)]
33. **Q:** Name the four subsets of TA and which ones constitute EBTA.
    **A:** (1) subjective; (2) objective with **unknown** statistical significance; (3) objective and **not** significant ("useless TA," expected to be the majority); (4) objective and significant ("useful TA"). EBTA = **(3) and (4)**. [p.177–179 (161–163)]

## Ch. 4 (opening) — Statistical Analysis [p.181–190]
34. **Q:** What does a p-value tell you, and what does it not tell you, in Aronson's words?
    **A:** It is the probability that a return **this high or higher could have occurred by chance under the condition that the rule has no predictive power** (tail area of the null density). It "tells us **nothing about the probability that either the null hypothesis or the alternative hypothesis is true**"; it speaks to the likelihood of the evidence, not of the hypothesis. [p.184–185 (168–169)]
35. **Q:** What is the conventional significance threshold, and why must it be raised under data mining?
    **A:** **0.05** by scientific convention. Testing many rules increases the chance of a lucky result, so the threshold "must be set higher, perhaps much higher"; the density appropriate for the **best of 1,000 rules** is much wider, and a return that looks significant under the single-rule density is mediocre under it (Figure 4.4). [p.187–188 (171–172)]
36. **Q:** State the probabilistic form of denying the consequent used to challenge the null.
    **A:** "If a rule's expected return is equal to zero or less, then a back test should generate profits reasonably close to zero. The back-tested performance was significantly above zero. Therefore the contention that the rule's expected return is zero or less is **likely** to be false" — likely, not certain, because probabilistic hypotheses cannot be conclusively falsified. [p.186 (170)]
37. **Q:** In the box-of-beads experiment, what are F-G and f-g, the sample size, the number of samples, and what makes the problem stationary?
    **A:** F-G = fraction grey in the whole box (**population**); f-g = fraction grey in a sample. Samples of **20** beads, **50** samples. Beads are **replaced and the box shaken** between draws so F-G stays constant — stationary; without replacement F-G would drift — nonstationary, as "financial markets may indeed be." [p.189–190 (173–174)]
38. **Q:** What is a rule's expected return on detrended data under the null, and why can a useless rule still show profit?
    **A:** **Zero**. Over any finite sample the return of a non-predictive rule deviates from zero by chance (as heads deviate from 0.50 in a small number of tosses); occasionally a useless rule earns significant profits by luck, which is what statistical analysis guards against. [p.183 (167)]
