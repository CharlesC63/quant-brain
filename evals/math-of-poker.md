# Evals — Chen & Ankenman, *The Mathematics of Poker* (ConJelCo, 2006)
Notes: `domains/portfolio-and-ml/books/chen-ankenman-mathematics-of-poker.md` · source `/tmp/books/math-of-poker/pages.txt` (paged OCR, 367 PDF pages) · page tags [p.N] = PDF page index = printed page (identical throughout the body) · written 2026-09-03. Five questions per distilled chapter (1, 2, 3, 10, 14, 22, 23, 24, 25, 30); answers must be reproducible from the book alone. Where the printed figure is a book slip, the answer gives the printed value and the corrected one.

## Ch. 1 — Decisions Under Risk [p.15–23]

1. **Q1.1:** How does the book define the probability of an event, and what does it use as the proxy for utility throughout (until Part IV)?
   **A:** p(x) = lim_{n→∞} (number of occurrences of x)/n over n trials (Eq. 1.1); money won inside the game is used as the proxy for utility, with players assumed "adequately bankrolled" so that their sole purpose is maximizing EV. [p.15–16]

2. **Q1.2:** State the four probability rules 1.2–1.5 and say which two are special cases of which.
   **A:** Mutually exclusive: p(A ∪ B) = p(A) + p(B) (1.2); independent: p(A ∩ B) = p(A)p(B) (1.3); all events: p(A ∪ B) = p(A) + p(B) − p(A ∩ B) (1.4); dependent: p(A ∩ B) = p(A)·p(B|A) (1.5). 1.2 is the special case of 1.4 with p(A ∩ B) = 0; 1.3 is the special case of 1.5 with p(B|A) = p(B). [p.17–18]

3. **Q1.3:** What is the probability that a suited holdem hand flops a flush, and how is it built?
   **A:** (11/50)(10/49)(9/48) = 33/3,920, "a little less than 1 %," by chaining Eq. 1.5 over three dependent draws. [p.19]

4. **Q1.4:** The friend offers +$30 on double sixes and −$1 otherwise. What is the EV, and what does the book say about this bet?
   **A:** ⟨B⟩ = (1/36)(+$30) + (35/36)(−$1) = −$5/36 ≈ −14 cents; "a bad bet and you shouldn't take it" — the same bet "is offered on craps layouts around the world." [p.21]

5. **Q1.5:** What property of expected value does the book call "very important," and what pays for "the free drinks and neon lights of Las Vegas"?
   **A:** Additivity — the EV of six bets in a row is the sum of the six EVs; the casino's profit is "the summation of millions of little coin flips, on each of which the house has a tiny edge." [p.22]

## Ch. 2 — Variance and Sample Outcomes [p.24–33]

6. **Q2.1:** Give the variance formula (2.1) and the N-trial scaling rules (2.4).
   **A:** V_P = Σᵢ pᵢ(xᵢ − ⟨P⟩)²; for N trials V_N = N·V and σ_N = σ√N — variances add, standard deviations do not. [p.25–26]

7. **Q2.2:** For the game D2 (lose 1 on a roll of 1–5, win 6 on a 6) over 200 tosses, what are the mean, standard deviation, and the normal-approximation and exact probabilities of being behind?
   **A:** ⟨D2⟩ = 1/6 per trial, V ≈ 6.806, σ = 2.61; over 200 tosses µ = 33.33, σ = 36.89; z₀ = −0.9035 → Φ = 0.1831, i.e. 18.31 % behind by the normal approximation; direct calculation 18.04 % behind (81.96 % ahead vs 81.69 %). Ahead ≥ 40: 42.83 % vs 40.46 % exact; ahead ≥ 100: 3.54 % vs 4.44 %. [p.29–30]

8. **Q2.3:** A player wins 0.015 bets/hand with σ = 2 bets/hand and plays 300-hand sessions. How often does he have a winning session?
   **A:** µ₃₀₀ = 4.5 bets, σ₃₀₀ = 2√300 = 34.6; z₀ = −0.1299, Φ = 44.83 %, so a winning session 55.17 % of the time. [p.30–31]

9. **Q2.4:** A player claims AK vs AQ all-in preflop ran 50–50 over 2,000 instances. How many standard deviations is that, and what does the book conclude?
   **A:** AK wins 73.5 %; per-confrontation V = 0.1948, σ = 0.4413; over 2,000: µ = 1,470, σ = 19.737; z = (1,000 − 1,470)/19.737 = −23.815 — the spreadsheet returns Φ = 0 exactly; the player was exaggerating, lying, or subject to "perception bias" (not noticing the expected result). [p.31–32]

10. **Q2.5:** At $75 per 100 hands with variance $6,400 per hand, what are the 95.5 % interval endpoints at 100, 25,000, 50,000 and 1,000,000 hands?
    **A:** 100: (−$1,525.00, $1,675.00); 25,000: (−$6,548.22, $44,048.22); 50,000: ($1,722.91, $73,277.09) — the first size with a positive lower endpoint; 1,000,000: ($590,000, $910,000), σ = $80,000. [p.33]

## Ch. 3 — Estimating Parameters and Bayes' Theorem [p.34–45]

11. **Q3.1:** For the player with 16,900 hands at 1.15 BB/100 and s = 2.1 BB/hand, what are the standard deviation per 100 hands and the 95 % confidence interval?
    **A:** σ_N = 2.1·√16,900 = 273 BB per 16,900 hands = 1.61 BB/100; interval [−2.07, 4.37] BB/100 (µ ± 2σ_N containing 1.15). [p.36–37]

12. **Q3.2:** What is the correct reading of that confidence interval according to the book?
    **A:** Not "the true rate is 95 % likely to lie in it" — it is the set of population means for which the observed value would fall inside the 95 % band; classical statistics makes no probability statements about parameters. [p.37]

13. **Q3.3:** Medical screening: 80 % sensitivity, 10 % false positives, 5 % prevalence. What is P(condition | positive), and what does it become with 100 % sensitivity, or with false positives cut to 6 %?
    **A:** 0.8·0.05/(0.8·0.05 + 0.1·0.95) ≈ 29.63 % (4,000 of 13,500 positives per 100,000); 34.5 % with perfect sensitivity; 41.2 % with 6 % false positives. [p.38–40]

14. **Q3.4:** With the book's prior over win rates (mean −1 BB/100), what is the posterior for the 1.15 BB/100 player over 16,900 hands, and what does it become at 100,000 hands?
    **A:** −1 BB/100: 36.25 %, 0: 34.54 %, +1: 17.72 %, +2: 3.87 %, +3: 0.29 % (−2: 6.65 %, −3: 0.66 %); posterior mode −1 — "nearly as likely to be a losing player who has gotten lucky." At 100,000 hands: +1: 58.37 %, 0: 33.42 %, +2: 6.60 %, −1: 1.57 %. [p.43–44]

15. **Q3.5:** A new player is 10 % likely a maniac (raises 80 % from the cutoff) and 90 % likely tight (raises 10 %). After he raises his first hand, what is P(maniac)? After two?
    **A:** 0.8·0.1/(0.8·0.1 + 0.1·0.9) ≈ 47.1 %; after two raises "nearly 87 %." [p.41]

## Ch. 10 — Game Theory [p.100–109]

16. **Q10.1:** Define the nemesis and the book's definition of an optimal strategy and an optimal strategy pair.
    **A:** The nemesis "always knows your strategy and always plays the maximally exploitive strategy against it"; an optimal strategy has maximum EV against the nemesis; "an optimal strategy pair consists of two strategies that maximally exploit each other" (neither can improve unilaterally). [p.102]

17. **Q10.2:** What two properties do optimal strategies of zero-sum two-player games have when mixed strategies are allowed?
    **A:** They always exist; and if an optimal strategy mixes, every mixed alternative has equal expectation against the opponent's optimal strategy — no "loss leaders." [p.102]

18. **Q10.3:** In Roshambo-S (winning with scissors pays 2), what is the optimal strategy and what general lesson is drawn?
    **A:** From c − b = a − 2c = 2b − a: a = 2b = 2c → {rock 1/2, paper 1/4, scissors 1/4} — increasing the bonus for scissors makes the optimal player use scissors *less*; in poker, "when the pot is larger, we bluff less." [p.105]

19. **Q10.4:** Define dominated and strictly dominated strategies and state the reduction rule.
    **A:** S' dominates S if ⟨S'⟩ ≥ ⟨S⟩ against all opponent strategies with strict inequality for at least one; strictly dominated if strictly better against all. "A game G can be reduced to a sub-game G' by removing dominated strategic options from both sides. An optimal strategy pair for G' will be an optimal strategy pair for G." [p.105–107]

20. **Q10.5:** In Cops and Robbers, how often does the cop patrol and the robber rob at the optimum, and which games can contain mixed optimal strategies?
    **A:** Cop patrols 1/3 (from 1 − 2x = x), robber robs 1/3; only games with hidden information or sequential play. [p.101, 108]

## Ch. 14 — No-Limit Bet Sizing [p.146–154]

21. **Q14.1:** In the half-street no-limit clairvoyance game, what is α as a function of the bet s, what is Y's expectation f(s), and what does it imply for bet size?
    **A:** α = s/(1 + s); f(s) = ys − ys²/(1 + s) = ys/(1 + s), which increases without bound in s, so Y bets his whole stack. [p.146–147]

22. **Q14.2:** With y = 3/5 winners and 5-pot stacks, why is "X folds 5/6 and calls 1/6" wrong, and what is X's optimal play?
    **A:** Under that pair Y earns 1/2 a pot (5 units × 1/6 × 3/5 on value bets); if X folds everything Y earns only 2/5 (his bluffs take the pot), so X improves by folding all hands — and this remains X's optimal play even if Y bets 1 % of the pot, because Y could bet small with winners and jam with bluffs. [p.147–148]

23. **Q14.3:** In the no-limit AKQ game, what fraction of kings does X call with at bet size s, what is f(s), and what is the optimal s?
    **A:** X calls with total frequency 1/(1 + s); kings called = (1 − s)/(1 + s); f(s) = s(1 − s)/(6(1 + s)); f'(s) = 0 → s² + 2s − 1 = 0 → s = √2 − 1 ≈ 0.414 (printed "0.114"), the "golden mean of poker," r (Eq. 14.1). [p.150–151]

24. **Q14.4:** State the full solution of the no-limit AKQ game in words.
    **A:** Bet √2 − 1 of the pot ("a little more than 41 %") with every nut hand, bluff with frequency (1 − 1/√2) of the bluffing hands; the opponent calls with all his nuts and enough in-between hands that his total calling frequency is 1/√2. [p.151]

25. **Q14.5:** In the half-street no-limit [0,1] game, give x(s), y(s) and x₀.
    **A:** x(s) = x₀/(1 + s) (Eq. 14.2); y(s) = x₀/(2(1 + s)²); the bluffing region integrates to x₀/6, so x₀ + x₀/6 = 1, x₀ = 6/7; hence x(s) = 6/(7(1 + s)), y(s) = 3/(7(1 + s)²), and Y bluffs with 1/7 of his hands. [p.152–154]

## Ch. 22 — Risk of Ruin [p.274–287]

26. **Q22.1:** List the six properties of the risk-of-ruin function R(b).
    **A:** (1) No negative outcome → R = 0. (2) Negative expectation → R = 1 for all b. (3) Any negative outcome → R > 0 (the loss can recur B/v times, probability p^{B/v}). (4) Positive expectation and bounded losses → R < 1. (5) R(a + b) = R(a)R(b) (Eq. 22.1). (6) R(B) = ⟨R(B + x)⟩ for one play. [p.274–277]

27. **Q22.2:** Derive the form of R(b) and the equation that fixes α; what is α for the die game (+1 w.p. 2/3, −1 w.p. 1/3)?
    **A:** From 22.1, ln R is linear, so R(b) = e^{−αb} with α = −ln R(1); from Property 6, e^{−αB} = e^{−αB}⟨e^{−αx}⟩ → ⟨e^{−αx}⟩ = 1 (Eq. 22.2), whose positive root is unique (g(0) = 1, g'(0) < 0, g'' > 0, g → ∞). Die game: (1/3)e^{α} + (2/3)e^{−α} = 1 → e^{−α} = 1/2, α = ln 2, R(1) = 1/2. [p.276–279]

28. **Q22.3:** For the $200 + 15 sit-and-go player (EV $35/tournament), what is α and what are R for bankrolls of $1,000, $3,000, $5,000 and $10,000? What is his half-bankroll?
    **A:** 0.12e^{−785α} + 0.13e^{−385α} + 0.13e^{−185α} + 0.62e^{215α} = 1 → α ≈ 0.000632 (an exact re-solve gives 0.000606); R(1,000) = 53.2 %, R(3,000) = 15.0 %, R(5,000) = 4.3 %, R(10,000) = 0.2 %; half-bankroll (ln 2)/α ≈ $1,100. [p.280–281]

29. **Q22.4:** What is the normal-distribution risk-of-ruin formula, and what happens when it is applied to a 100-player winner-take-all tournament for a 2 %-winner with 100 buy-ins?
    **A:** α = 2µ/σ², R(b) = exp(−2µb/σ²) (Eq. 22.4). Tournament: µ = 1 buy-in, σ = 14.036 (exactly 14.0), normal R(100) = e^{−200/197} ≈ 36.2 %; direct solution of (1/50)e^{−99α} + (49/50)e^{α} = 1 gives α ≈ 0.01683, R(100) = e^{−1.683} = 18.6 % — the normal formula overstates ruin for skew-right games (skew ≈ +9.84 for the average player). [p.283–285]

30. **Q22.5:** What does the book say about a bankroll maintained at a fixed level with profits skimmed, and how close are the normal and direct RoR for the limit and no-limit ring-game distributions?
    **A:** "The risk of ruin of a bankroll that is maintained at a particular level and from which all the profit above that level is taken out of the bankroll is 1." Limit (mean 0.02 SB/hand, variance 10.80, b = 300 SB): normal 32.89 % vs direct α = 0.00378 → 32.17 %. No-limit (mean 0.12 BB/hand, variance 50.27, b = 500): normal 9.19 % vs α = 0.004789 → 9.12 % — kurtosis "has very little effect." [p.281, 285–287]

## Ch. 23 — Risk of Ruin with Uncertain Win Rates [p.288–296]

31. **Q23.1:** With µ = 1 bet/hr, σ = 12 bets/hr and b = 200 bets, what are R at win rates of 0, 0.8, 1 and 2 bets/hr, and what point is being made?
    **A:** R = 1; e^{−320/144} = 10.84 %; e^{−400/144} = 6.22 %; e^{−800/144} = 0.387 % — "a nearly 100 % range of RoR values, all within one standard deviation of the population mean" after a 100-hour sample. [p.288]

32. **Q23.2:** Write the RoRU formula (23.1) and define every symbol.
    **A:** RoRU = R(w, b)·exp(2b²σ_w²/σ⁴)·Φ((w − 2bσ_w²/σ²)/σ_w) + Φ(−w/σ_w), where R(w, b) = exp(−2wb/σ²); w = observed win rate over N hands; σ = s, the observed per-hand standard deviation; σ_w = s/√N, the standard error of w; b = bankroll; Φ = cumulative standard normal. The last term is the probability the true win rate is ≤ 0, at ruin probability 1. [p.289–291]

33. **Q23.3:** For the player with 40,000 hands at 2.5 bets/100, s = 18 bets/100 and b = 300 bets, what are RoRU and simple RoR, and what do they become after deducting 1 bet/100 for living expenses?
    **A:** RoRU 3.67 % vs RoR 0.98 % (difference 2.69 %; nearly three standard errors from zero); at 1.5 bets/100: RoRU 17.25 % vs RoR 6.22 % (less than two standard errors above zero). [p.294–295]

34. **Q23.4:** What four reasons does the book give for players overestimating their win rates, and what is its stated asymmetry?
    **A:** Initial success (survivors of an early upswing keep playing on inflated rates; going pro usually follows an upswing), ego, misinformation (unverifiable forum win rates, the "1 big bet per hour" platitude), changing game conditions. "Slightly overestimating your win rate causes you to underestimate your risk of ruin by a lot, while slightly underestimating it only causes you to overestimate it by a little." [p.293, 295]

35. **Q23.5:** How should bankroll and win rate be defined for a risk-of-ruin calculation, per the book's $20–40 example and its salary rule?
    **A:** Bankroll = the amount you are willing to lose at that game before quitting or stepping down — $12,000 set aside but stopping after $6,000 lost is an effective 150 bets, not 300; win rate = money put *back into the bankroll*, i.e. pay yourself a salary per time unit and subtract it from the win rate (taxes alone can take 30 % or more). [p.294]

## Ch. 24 — The Kelly Criterion and Rational Game Selection [p.297–302]

36. **Q24.1:** What utility function defines Kelly betting, and what three properties of Kelly betting does the book list?
    **A:** U(x) = ln x; it maximizes the median bankroll after a given number of trials, minimizes the mean time to reach a prespecified bankroll, and yields a log-normal distribution of bankrolls. [p.297–298]

37. **Q24.2:** A sports bettor wins 51.5 % at even money with $5,000. How much does he bet, and what does he bet after one win or one loss?
    **A:** Maximize 0.515 ln(5,000 + x) + 0.485 ln(5,000 − x) → x = $150 = 3 % of bankroll ("the case for all even-money bets"); $154.50 after a win, 3 % of $4,850 after a loss. [p.298]

38. **Q24.3:** Under what assumption is Kelly's risk of ruin zero, and what does the book say about typical players' risk aversion?
    **A:** When the bankroll can be subdivided infinitely, so the bet scales down immediately after a loss and up after a win; players "want to have just a 5 % chance of losing their starting stake" whereas "most entrepreneurs … would be ecstatic to learn that they have just a 5 % chance of failing," and cautious players forgo profit by staying at low limits. [p.298–299]

39. **Q24.4:** For the die game (+1 w.p. 2/3, −1 w.p. 1/3), what bankroll maximizes the growth of Kelly utility, and what is the general quadratic approximation of the utility gain?
    **A:** U'(B) = 1/(3(B − 1)) + 2/(3(B + 1)) − 1/B = 0 → B = 3. In general U = ⟨ln(1 + x/B)⟩ ≈ µ/B − (µ² + σ²)/(2B²), valid when B is much larger than every outcome. [p.300–301]

40. **Q24.5:** Give the cutoff-bankroll formula and the $20–40 vs $40–80 result.
    **A:** 2c = µ₁ + µ₂ + (σ₁² − σ₂²)/(µ₁ − µ₂); since µ ≪ σ², c ≈ (σ₁² − σ₂²)/(2(µ₁ − µ₂)) (Eq. 24.1). With $35/hr, σ $400 vs $60/hr, σ $800: 2c = 60 + 35 + (800² − 400²)/25 = 19,295, so c = $9,647.50 (the book prints "c = $19,295"; the approximation gives $9,600) — play $40–80 above c, $20–40 below. [p.301–302]

## Ch. 25 — Portfolio Theory and Backing Agreements [p.303–310]

41. **Q25.1:** Two independent investments each with EV $10 and σ $100: what does a 50/50 split do to the Sharpe ratio, and what does adding a worse investment C (EV $5, σ $100) at 20 % do?
    **A:** Sharpe rises from 0.1 to about 0.14 (σ falls to $100/√2 ≈ $70); the 80/20 A/C portfolio has EV $9, σ = √(80² + 20²) = $82.46, Sharpe 0.1091 > 0.1 — better to mix in the worse investment. [p.303]

42. **Q25.2:** Player A (1 buy-in, σ 9) and player B (1 buy-in, σ 12): what fraction should A swap, and what are the general optimal weights 25.2–25.3?
    **A:** σ_P² = (9a)² + (12(1 − a))² → 162a − 288(1 − a) = 0 → a = 0.64, swap 36 %. Generally, with s₁ = σ₁·w₂/w₁ (scaled to equal means): a₁ = σ₂²/(σ₂² + s₁²), a₂ = s₁²/(σ₂² + s₁²), assuming independence. [p.304]

43. **Q25.3:** Why does playing different types of poker games not reduce variance, and what does?
    **A:** It is time-sharing — "buy a stock, hold it for half the time, and then sell it and buy another" — not holding both at once; simultaneous play does reduce it, e.g. two $10–20 games instead of one $20–40. [p.305]

44. **Q25.4:** Give Eq. 25.6 for the value of the wins and the numbers for the $40/hr, σ $600/hr, 100-hour backing agreement.
    **A:** ⟨wins⟩ = (σ/√(2π))·exp(−w²/(2σ²)) + w·Φ(w/σ); with w = $4,000, σ = $6,000, z = 2/3: $4,906.72, so losses are worth −$906.72; the player's half of the wins is $2,453.36 ("approximately 61 %" of the $4,000 EV) and the backer's share $1,546.64 (printed $1,547.64). The agreement is a call option struck at zero. [p.306–307]

45. **Q25.5:** With a threshold a, what is the option value (Eq. 25.7), and what share above the $4,000 expectation gives the player parity with 50 % from zero?
    **A:** (σ/√(2π))·exp(−(w − a)²/(2σ²)) + w·Φ((w − a)/σ); at a = $1,000 the value is $4,878.24; at a = $4,000 it is $4,393.65, so the player "deserves" 55.8 % of the wins above $4,000 to match $2,453.36. [p.307]

## Ch. 30 — Using Math to Improve Play [p.359–364]

46. **Q30.1:** What are the four areas in which the authors' play is informed by quantitative concepts?
    **A:** Aggression, playing with balance, playing strategically, relying on analysis. [p.359]

47. **Q30.2:** What percentage of hands does the jam-or-fold solution jam at 10-blind stacks, and what asymmetry of mistakes does the book cite?
    **A:** 58.3 %; "the cost of being a little too aggressive is often small compared to the cost of folding a little too much" — folding surrenders the pot, an extra bet costs only the bet. [p.360]

48. **Q30.3:** What thought experiment does the book propose for testing balance, and why is it valid?
    **A:** Pretend you must announce your strategy before each action; the optimal player can announce his entire strategy and the opponent "cannot make use of this information except to avoid making mistakes." [p.362]

49. **Q30.4:** Why does the book prefer jamming all-in to raising to 1,200 with T3,600 at 200–400 blinds?
    **A:** Raising to 1,200 gives at least 2-to-1 to call a reraise, so the player is committed anyway while opponents keep the option to flat-call or jam; jamming keeps "the same number of strategic options, while our opponents have fewer." [p.362]

50. **Q30.5:** How does the book say analysis protects against tilt, with its own example?
    **A:** "If we jam on the button with T8s three tournaments in a row … and get called and lose each time, there is no temptation to back off and play tighter" because the analysis established the play; "it is easier to ward off tilt or self-doubt when you are confident that your play is correct." [p.363]
