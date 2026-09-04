# Evals — Jaynes, *Probability Theory: The Logic of Science* (ed. Bretthorst, 1995/2002 manuscript; partial: front matter + Ch. 1–3)
Source notes: `domains/portfolio-and-ml/books/jaynes-probability-theory-partial.md`. Page tags: [p.N (printed)] = PDF page index of `/tmp/books/jaynes-partial/pages.txt`; printed page = N − 19 for body chapters (Ch. 1 PDF 20–38 = printed 1–19, Ch. 2 PDF 40–63 = printed 21–44, Ch. 3 PDF 64–94 = printed 45–75). Format: question → answer → citation. OCR caveat carried over from the notes: the text layer drops the negation bar over propositions (Ā prints as A); answers below restore the bar.

## Ch. 1 — Plausible Reasoning

1. **State the two strong syllogisms of deductive reasoning and the weak "policeman's syllogism" that the whole chapter is building toward, exactly as Jaynes writes them.**
   → Strong: (1–1) "If A is true, then B is true / A is true / Therefore, B is true"; (1–2) "If A is true, then B is true / B is false / Therefore, A is false." Weak (policeman's, 1–5): "If A is true, then B becomes more plausible / B is true / Therefore, A becomes more plausible." → [p.21–22 (2–3)]

2. **Give the three basic desiderata verbatim, as numbered (I), (II), (IIIa), (IIIb), (IIIc).**
   → (I) "Degrees of Plausibility are represented by real numbers." (II) "Qualitative Correspondence with common sense." (IIIa) "If a conclusion can be reasoned out in more than one way, then every possible way must lead to the same result." (IIIb) "The robot always takes into account all of the evidence it has relevant to a question. It does not arbitrarily ignore some of the information, basing its conclusions only on what remains. In other words, the robot is completely non-ideological." (IIIc) "The robot always represents equivalent states of knowledge by equivalent plausibility assignments. That is, if in two problems the robot's state of knowledge is the same (except perhaps for the labeling of the propositions), then it must assign the same plausibilities in both." → [p.32–34 (13–15)]

3. **Define the Mind Projection Fallacy in Jaynes's own words, and give the English/Turkish example he uses to illustrate it.**
   → "Common language ... has an almost universal tendency to disguise epistemological statements by putting them into a grammatical form which suggests to the unwary an ontological statement. ... To interpret the first kind of statement in the ontological sense is to assert that one's own private thoughts and sensations are realities existing externally in Nature. We call this the 'Mind Projection Fallacy.'" The example: "The room is noisy" (epistemological, a personal perception) versus "There is noise in the room" (ontological, asserting physical existence) — in Turkish these are rendered by different words, so a visitor who uses the wrong one "will not be understood." → [p.36 (17)]

4. **What does the footnote to the Beethoven/Berlioz example say the theory might eventually do, and what does it name as the tool for doing it?**
   → It flags that the robot is at present restricted to Aristotelian (true-or-false) propositions like "Beethoven and Berlioz never met," while a proposition like "Beethoven's music has a better sustained quality ... than that of Berlioz" is not permissible; the footnote adds: "After our theory is developed, it will be of interest to see whether the present restriction to Aristotelian propositions such as A can be relaxed, so that the robot might help us also with more vague propositions like B (see Chapter 18 on the Ap-distribution)." (Chapter 18 itself is absent from this partial.) → [p.25 (6)]

5. **What does formal implication A ⇒ B actually assert, why does Jaynes call "implication" an "unfortunate choice of word," and what concrete example shows a false proposition can imply a non-contradictory one?**
   → A ⇒ B means only that A and AB have the same truth value: it is false only if A is true and B is false — "in all other cases A ⇒ B is true." A false proposition implies every proposition (since if A is false, A = AB̄ and A = AB are both true), yet "the proposition: 'Beethoven outlived Berlioz' is false but hardly logically contradictory (for Beethoven did outlive many people who were the same age as Berlioz)." Jaynes: "it appears to us that 'implication' is an unfortunate choice of word and this is not sufficiently emphasized in conventional expositions of logic." → [p.27–28 (8–9)]

## Ch. 2 — The Quantitative Rules

6. **Write the product rule and the sum rule exactly as Jaynes states them in Eqs. (2–63)–(2–64).**
   → p(AB|C) = p(A|C)p(B|AC) = p(B|C)p(A|BC) (2–63); p(A|B) + p(Ā|B) = 1 (2–64). → [p.48 (29)]

7. **What function did Cox's associativity equation force S(x) ≡ w(Ā|B) to be, and what does the resulting sum rule for w say?**
   → S(x) = (1 − xᵐ)^{1/m}, 0 ≤ x ≤ 1, 0 < m < ∞ (2–58) — "the most general function satisfying the functional equation (2–45) and the left boundary condition S(0) = 1." This gives wᵐ(A|B) + wᵐ(Ā|B) = 1 (2–60); since m is arbitrary, defining p(x) ≡ wᵐ(x) yields the product and sum rules in their final form with no further freedom. → [p.48 (29)]

8. **How does deductive logic emerge as the limiting case of the product rule, and what do Eqs. (2–71) say?**
   → Letting C ≡ "A ⇒ B," the product rule in the forms p(B|AC) = p(AB|C)/p(A|C) and p(A|BC) = p(AB|C)/p(B|C) (2–70), combined with p(AB|C) = p(A|C) and p(AB̄|C) = 0 from the implication, reduces to p(B|AC) = 1, p(A|B̄C) = 0 (2–71). "Aristotelian deductive logic is the limiting form of our rules for plausible reasoning, as the robot becomes more and more certain of its conclusions." → [p.50–51 (31–32)]

9. **State Bayes' theorem as Jaynes writes it in Eq. (2–73), and what does he conclude determines whether evidence B elevates A "almost to certainty" versus having a negligible effect?**
   → p(A|BC) = p(A|C)·p(B|AC)/p(B|C) (2–73). "Since p(B|AC) cannot be greater than unity, a large increase in the plausibility of A can occur only when p(B|C) is very small. ... On the other hand, if knowing that A is true can make only a negligible increase in the plausibility of B, then observing B can in turn make only a negligible increase in the plausibility of A." → [p.50–51 (31–32)]

10. **Reproduce the Principle of Indifference's numeric conclusion (2–95), the ten-ball urn example with its answer, and the Laplace quotation Jaynes cites for it.**
    → From n! equivalent relabeling problems, p(Aᵢ|B)ᵢ = 1/n for all i (2–95). Urn of ten balls, numbers 4, 6, 7 black, rest white: p(Black|B) = 3/10 (2–98); in general p(A|B) = M/N (2–99). Laplace (1812), *Théorie analytique des probabilités*: "The Probability for an event is the ratio of the number of cases favorable to it, to the number of all cases possible when nothing leads us to expect that any one of these cases should occur more than any other, which renders them, for us, equally possible." → [p.55–57 (36–38)]

## Ch. 3 — Elementary Sampling Theory

11. **Write the hypergeometric distribution formula (3–22), and reproduce the h(4), h(5), H(4), H(5) entries of Table 3.1 (N, M, n = 100, 10, 50).**
    → h(r|N, M, n) = C(M, r)·C(N − M, n − r)/C(N, n) (3–22). Table 3.1: h(4) = 0.211413, h(5) = 0.259334, H(4) = 0.370333, H(5) = 0.629667. → [p.65, 69 (46, 50)]

12. **What does Jaynes say about "verifying" P(R₁|B) = M/N (Eq. 3–8) by experiment, and what analogy does he use?**
    → "The probability assignments (3–8), (3–9) are not assertions of any physical property of the urn or its contents; they are a description of the state of knowledge of the robot prior to the drawing. ... It is therefore illogical to speak of 'verifying' (3–8) by performing experiments with the urn; that would be like trying to verify a boy's love for his dog by performing experiments on the dog." → [p.65 (46)]

13. **Give the N = 2, M = 1 example that shows later draws are as relevant as earlier ones, and the general result (3–40) it illustrates.**
    → Urn with one red and one white ball: P(R₁|B) = 1/2, but on learning red occurs on the second draw, P(R₁|R₂B) = 0 (3–38). In general, since P(Rⱼ|B) = P(Rₖ|B) = M/N for all j, k, the product rule gives P(Rⱼ|RₖB) = P(Rₖ|RⱼB) for all j, k (3–40): "the results of later draws have precisely the same relevance as do the results of earlier ones." → [p.72 (53)]

14. **When the fraction of red balls is unknown, what does Jaynes say P(R₁|B) equals, and what is the worked numeric chain (4, 2, 3, 1, k=1 urn) that motivates it?**
    → "When F is unknown, the probability for red is the expectation of F": P(R₁|B) = ⟨F⟩ ≡ E(F) (3–72). Worked example, N = 4, M = 2, n = 3, k = 1: P(R₁|R₂ + R₃, B) = 2/5 (3–57), versus P(R₁|B) = 1/2 and P(R₁|R₂B) = 1/3 (3–58); P(Rlater|B) = 5/6, computed three independent ways (3–60, 3–61); ⟨M⟩ = 1·(2/5) + 1·(2/5) + 0·(1/5) = 4/5 (3–71). → [p.76–78 (57–59)]

15. **Define "randomization" as Jaynes uses the term, and state the numeric bound he gives for when the IID ("randomized") approximation can be trusted under a small forward correlation ε.**
    → Randomization is "a euphemism whose real meaning is: deliberately throwing away relevant information when it becomes too complicated for us to handle" — shaking the urn "does not affect Nature's workings in any way; it only ensures that no human is able to exert any willful influence on the result." For the correlated model P(Rₖ|Rₖ₋₁C) = p + ε, P(Rₖ|Wₖ₋₁C) = p − δ (3–93), with p = 1/2, ε = δ the sequence probability picks up a factor exp{2ε[(c − c′) + (w − w′)]} (3–99): "if ε = 10⁻², the randomized approximation can be trusted reasonably well as long as n < 100; beyond that, we might delude ourselves." → [p.83–86 (64–67)]
