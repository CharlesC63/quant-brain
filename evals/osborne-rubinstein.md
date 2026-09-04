# Evals — Osborne & Rubinstein, *A Course in Game Theory* (MIT Press, 1994)
Notes: `domains/portfolio-and-ml/books/osborne-rubinstein-1994-game-theory-map.md` · source `/tmp/books/osborne-rubinstein/pages.txt` (368 PDF pages) · page tags [p.N (M)] = PDF page index N, printed page M · written 2026-09-03. Ten questions total across the three chapters read in full (Ch. 1 Introduction, Ch. 2 Nash Equilibrium, Ch. 3 Mixed, Correlated, and Evolutionary Equilibrium); answers reproducible from the book alone.

## Ch. 1 — Introduction [p.17–26 (1–10)]

1. **Q1.1:** Per the Preface, roughly how many class meetings — and of what length — does the book's one-semester graduate course comprise?
   **A:** About 28 meetings, each of 90 minutes. [p.11 (xi)]

2. **Q1.2:** Which six chapters, according to the Preface, could make up "a basic course"?
   **A:** Chapters 2, 3, 6, 11, 12, and 13. [p.11 (xi)]

3. **Q1.3:** Chapter 1 says results proved later in the book (identified by two proposition numbers) imply that chess is a "trivial game" for rational players. Which two propositions, and what does the chapter say this implies is possible even though it cannot currently be executed?
   **A:** Propositions 22.2 and 99.2; they imply an algorithm exists that defines a pair of equilibrium strategies guaranteeing each player at least the equilibrium outcome — but it is currently impossible to run the algorithm, and even a proven winning strategy for White might not be implementable by a human. [p.22 (6)]

## Ch. 2 — Nash Equilibrium [p.27–46 (11–30)]

4. **Q2.1:** State Definition 11.1's three components of a strategic game.
   **A:** (i) a finite set N of players; (ii) for each player i ∈ N a nonempty set A_i of actions available to i; (iii) for each player i ∈ N a preference relation ⪰_i over the set of outcomes A = ×_{j∈N} A_j. [p.27 (11)]

5. **Q2.2:** How many Nash equilibria does the game "Matching Pennies" (Example 17.1) have?
   **A:** None — the book states directly, "The game Matching Pennies has no Nash equilibrium." [p.33 (17)]

6. **Q2.3:** In the Chapter 2 Hawk–Dove example (Figure 17.2), what payoff does a Hawk receive when matched against a Dove, and what does the Dove receive in that encounter?
   **A:** The Hawk receives 4 and the Dove receives 1 (the two equilibria are (Dove, Hawk) and (Hawk, Dove)). [p.33 (17)]

7. **Q2.4:** In the Bayesian second-price sealed-bid auction (Example 27.1), what single action is shown to be a weakly dominant action for every type of every player?
   **A:** Bidding one's own valuation, i.e., a*(i, v_i) = v_i for all i and v_i ∈ V. [p.43–44 (27–28)]

## Ch. 3 — Mixed, Correlated, and Evolutionary Equilibrium [p.47–68 (31–52)]

8. **Q3.1:** In BoS's unique nondegenerate mixed strategy Nash equilibrium, with what probability does player 1 choose Bach, and with what probability does player 2 choose Bach?
   **A:** Player 1 chooses Bach with probability 2/3 (Stravinsky 1/3); player 2 chooses Bach with probability 1/3 (Stravinsky 2/3) — i.e. the equilibrium is ((2/3, 1/3), (1/3, 2/3)). [p.50 (34)]

9. **Q3.2:** Example 46.3 constructs a correlated equilibrium of the game with payoff matrix (6,6)/(2,7) top row and (7,2)/(0,0) bottom row. What payoff profile does this correlated equilibrium yield, and how does it compare to the game's three Nash equilibrium payoff profiles (2,7), (7,2), and (4⅔, 4⅔)?
   **A:** The correlated equilibrium yields payoff profile (5, 5), which lies outside the convex hull of the three Nash equilibrium payoff profiles. [p.63 (47)]

10. **Q3.3:** In the Hawk–Dove evolutionary game (Example 49.2) with fight-cost parameter c, what is the unique evolutionarily stable strategy (ESS) when c > 1, and what is it when c < 1?
    **A:** When c > 1, the unique ESS is the mixed strategy (1 − 1/c, 1/c) — dove with probability 1 − 1/c, hawk with probability 1/c. When c < 1, the unique ESS is the pure strategy Hawk. [p.66 (50)]
