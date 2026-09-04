# Verification — book distillations (decision theory / game theory / quiz bank) — 2026-09-04

Adversarial check of four distillations against their paged source text (`/tmp/books/<book>/pages.txt`, "=== PAGE n ===" = PDF index). Method per `VERIFY_BRIEF.md`: read each notes file completely, list every checkable item (formula + symbol definitions, decision-driving numbers, quotations, attributions, cites), open the cited page ±2, re-derive formulas and recompute worked numbers (SciPy), search the file for distinctive phrases before calling anything unsupported. Verdicts: CONFIRMED / WRONG / MISCITED / UNSUPPORTED / UNVERIFIABLE. Fixes applied in place with minimal edits; nothing rewritten that could not be faulted.

Files checked:
- `domains/portfolio-and-ml/books/chen-ankenman-mathematics-of-poker.md` ← `/tmp/books/math-of-poker/pages.txt` (367 pp., text layer; printed page = PDF index)
- `domains/portfolio-and-ml/books/jaynes-probability-theory-partial.md` ← `/tmp/books/jaynes-partial/pages.txt` (95 pp.; partial — Ch. 1–3 only)
- `domains/portfolio-and-ml/books/crack-2014-heard-on-the-street.md` ← `/tmp/books/crack-hots/pages.txt` (280 pp., OCR'd)
- `domains/portfolio-and-ml/books/osborne-rubinstein-1994-game-theory-map.md` ← `/tmp/books/osborne-rubinstein/pages.txt` (368 pp.)

Summary:

| Notes file | Items checked | Confirmed | Corrected | Deleted | Re-tagged ⟨synthesis⟩ | [OCR uncertain] / ⟨recon⟩ |
|---|---|---|---|---|---|---|
| chen-ankenman-mathematics-of-poker.md | 128 | 123 | 2 (1 quote, 1 wording) | 0 | 3 | 0 |
| jaynes-probability-theory-partial.md | 112 | 107 | 4 (1 beyond-partial claim, 1 TOC page, 2 quotes) | 0 | 1 | 0 |
| crack-2014-heard-on-the-street.md | 48 (file is 49 lines; every checkable item taken) | 46 | 2 cites | 0 | 0 | 1 ⟨recon⟩ added |
| osborne-rubinstein-1994-game-theory-map.md | 54 | 47 | 6 (5 unsupported-result details in the index map, 1 misquote) | 1 (centipede/chain-store names) | 1 | 0 |

---

## 1. Chen & Ankenman *The Mathematics of Poker* — 128 checks: 123 CONFIRMED, 0 WRONG numbers, 2 quote/wording fixes, 3 attribution re-tags

**High-risk block first (Part IV, the sizing doctrine's formulas).** Every displayed equation in Ch. 22–25 is destroyed in the text layer, so each formula was re-derived from the surrounding derivation and checked against the book's own worked numbers.

| # | Claim (as in notes) | Cited | Verdict | Evidence |
|---|---|---|---|---|
| 1 | RoR model assumptions; credited to Chen and Weideman on rec.gambling.poker | p.274 | CONFIRMED | p.274 verbatim |
| 2 | Properties 1–6, incl. R(a+b) = R(a)R(b) (22.1), p^{B/v} argument, R(B) = ⟨R(B+x)⟩ | p.274–277 | CONFIRMED | p.274–277 |
| 3 | f(x) = ln R(x) linear ⇒ R(x) = e^{−αx}, α = −ln R(1) | p.276–277 | CONFIRMED | p.276–277 |
| 4 | ⟨e^{−αx}⟩ = 1 (22.2); g(0)=1, g′(0)<0, g″>0, g→∞; unique positive root | p.278–279 | CONFIRMED (book prints g″ = ⟨−x²e^{−αx}⟩, a typo; notes give the correct sign) | p.278–279 |
| 5 | "α = 0 is the root to use only when EV ≤ 0" | p.278 | **WORDING → FIXED** | Book says "For games with EV < 0, this is the correct solution to use". Changed to EV < 0 with the zero case tagged ⟨synthesis⟩ |
| 6 | Die game R(1) = 1/2, α = ln 2 | p.276–278 | CONFIRMED | p.276, p.278 |
| 7 | Sit-and-go distribution, α ≈ 0.000632, RoR table 72.9 % … 0.2 %, half-bankroll ≈ $1,100 | p.280–281 | CONFIRMED; α re-solves 0.000606 (R(1000) 54.6 % vs 53.2 %) as the notes' errata paragraph states | p.280–281; SciPy |
| 8 | "The risk of ruin of a bankroll that is maintained at a particular level … is 1, or a 100% chance" | p.281 | CONFIRMED verbatim | p.281 |
| 9 | Half-bankroll (ln 2)/α; book prints "a was about 0.00632" | p.281 | CONFIRMED (erratum correctly noted) | p.281 |
| 10 | Normal case α = 2µ/σ², R(b) = exp(−2µb/σ²) (22.4) | p.282–284 | CONFIRMED | p.283 "0 = a OR 2µ/σ² = a"; p.284 |
| 11 | Tournament: EV 0, variance 99, skew ≈ +9.84; 2 %-winner normal R(100) = e^{−200/197} = 36.2 %; direct α ≈ 0.01683, 18.6 % | p.284–285 | CONFIRMED; σ = 14.036 printed where the distribution gives 14.0 exactly; direct α re-solves 0.01615 (19.9 %) — both errata already in the notes | p.284–285; SciPy (skew 9.849) |
| 12 | Limit ring 12-point distribution, mean 0.02, var 10.80; normal 32.89 % vs direct α 0.00378, 32.17 % | p.285–286 | CONFIRMED (recomputed 32.68 %/32.11 % from the printed table — the book's own figures reproduce to its rounding) | p.285–286 |
| 13 | No-limit 0/±1/±50, mean 0.12, var 50.27; 9.19 % vs α 0.004789, 9.12 % | p.286–287 | CONFIRMED exactly | p.286–287; SciPy |
| 14 | Summary table: limit/NL → normal, tournaments → direct | p.287 | CONFIRMED | p.287 |
| 15 | Ch. 23 opening: s converges fast, w does not "because the magnitude of s is high relative to w" | p.288 | CONFIRMED | p.288 |
| 16 | µ=1, σ=12, 100 h: 68 % in 0–2 bets/hr; R(200) = 1 vs e^{−800/144} = 0.387 %; 0.8 vs 1.0 → 10.84 % vs 6.22 % | p.288 | CONFIRMED | p.288 |
| 17 | Flat-prior caveat; "particularly true where the observed mean is very high, when Bayesian analysis would dampen the observation"; bias "fairly small" | p.289 | CONFIRMED | p.289 |
| 18 | **RoRU = R(w,b)·exp(2b²σ_w²/σ⁴)·Φ((w − 2bσ_w²/σ²)/σ_w) + Φ(−w/σ_w)** (23.1); u = 2bσ_w²/σ² − w; σ_w = s/√N | p.289–291 | CONFIRMED — reproduces 3.67 %/0.98 % and 17.25 %/6.22 % to four figures and equals direct numerical integration (0.036656) | p.289–291; SciPy |
| 19 | Four-piece reading of 23.1; last term = losing-win-rate mass at R = 1 | p.291 | CONFIRMED | p.291 |
| 20 | Figures 23.1–23.2 (b = 100, 300; σ = 10); RoRU < 100 % for negative observed w | p.292 | CONFIRMED | p.292 |
| 21 | Four reasons for overestimated win rates; "very close to a universal property of poker players"; "1 big bet per hour" platitude | p.293 | CONFIRMED | p.293 |
| 22 | Taxes "by 30% or more"; bankroll = amount willing to lose; $12,000 → 150 bets; salary deducted from win rate; "Countless pros …" | p.294 | CONFIRMED | p.294 |
| 23 | 40,000 hands, 2.5/18, b = 300: RoRU 3.67 % vs 0.98 %, "2.69%", "almost three standard errors"; 1.5 → 17.25 %/6.22 %, "less than two standard deviations above zero" | p.294–295 | CONFIRMED | p.294–295 |
| 24 | Asymmetry sentence | p.295 | **QUOTE → FIXED** | Book: "causes you underestimate" (missing "to"); notes had silently inserted "to". Now "[to]" |
| 25 | Virtual bankroll ($300,000 salary); conditions change → RoR "slightly higher" | p.295 | CONFIRMED | p.295 |
| 26 | U(x) = ln x "maximizes the growth rate per trial"; median/mean-time/log-normal properties | p.297–298 | CONFIRMED | p.297–298 |
| 27 | 51.5 %/48.5 %, $5,000 → x = $150, 3 %, $154.50, 3 % of $4,850; "this is the case for all even-money bets" | p.298 | CONFIRMED | p.298 |
| 28 | Kelly RoR zero with infinite subdivision; discrete limits; "5% chance of failing" entrepreneur; "most players do not like to move back down" | p.298–299 | CONFIRMED | p.298–299 |
| 29 | Kelly utility ⟨ln(B+x)⟩ − ln B; die game U′(B) = 0 → B = 3 | p.299–300 | CONFIRMED | p.299–300 |
| 30 | Taylor: U ≈ µ/B − (µ²+σ²)/(2B²); 2c = µ₁+µ₂+(σ₁²−σ₂²)/(µ₁−µ₂); 24.1 c ≈ (σ₁²−σ₂²)/(2(µ₁−µ₂)) | p.300–301 | CONFIRMED (structure legible: "2cµ1 − µ1² − σ1² = 2cµ2 − µ2² − σ2²") | p.301 |
| 31 | Worked cutoff: 2c = 60+35+(800²−400²)/25 = 19,295, book prints "c = $19,295"; true c = $9,647.50; 24.1 gives $9,600 | p.301 | CONFIRMED (erratum correctly caught) | p.301; arithmetic |
| 32 | Formula fails when outcomes ≈ bankroll (500-buy-in tournaments) | p.302 | CONFIRMED | p.302 |
| 33 | **B* = (µ²+σ²)/µ** presented in §0 and cross-chapter synthesis as what Ch. 24 "derives" | §0, synthesis | **ATTRIBUTION → RE-TAGGED ⟨synthesis⟩** | Book maximizes U over B only for the die game (B = 3); the general closed form is one differentiation of the p.301 quadratic. Already tagged in Ch. 24 Applicability; now tagged in §0 and the synthesis too |
| 34 | c = (k+1)B*/2; e^{−2k} at k·σ²/µ (13.5 %/1.8 %/0.03 %) | Ch. 24 Applicability | CONFIRMED as tagged synthesis (algebra checks) | — |
| 35 | Sharpe µ/σ (25.1); A/B $10/$100 → $70.7, 0.10 → 0.14; 80/20 with C → $9, $82.46, 0.1091 | p.303 | CONFIRMED | p.303 |
| 36 | Swap: 162a − 288(1−a) = 0, a = 0.64, swap 36 % | p.303–304 | CONFIRMED | p.304 |
| 37 | 25.2/25.3 a₁ = σ₂²/(σ₂²+s₁²), a₂ = s₁²/(σ₂²+s₁²), s₁ = σ₁w₂/w₁ | p.304 | CONFIRMED (derivation line "2σ2² = 2a1s1² + 2a1σ2²" legible) | p.304 |
| 38 | "Playing different game types is not diversification" — half-time analogy; two $10–20 tables | p.305 | CONFIRMED | p.305 |
| 39 | Backing = "call" option at strike zero; N($4,000, $6,000) | p.305–306 | CONFIRMED | p.305–306 |
| 40 | 25.6 ⟨wins⟩ = (σ/√(2π))e^{−w²/2σ²} + wΦ(w/σ); 25.7 with threshold a | p.306–307 | CONFIRMED — reproduces $4,906.72, $4,878.24, $4,393.65 | p.307; SciPy |
| 41 | Backer's share printed $1,547.64 for $1,546.64; 55.8 % | p.307 | CONFIRMED (2453.36/4393.65 = 0.5584) | p.307 |
| 42 | Tier table $71.00 … $334.33, total $2,271.93, player $1,374.19, 60.4 %; tier 5 prints $746.02 for $746.92 | p.308 | CONFIRMED (SciPy tier 5 = 746.92; printed tiers sum to 2,271.04 vs printed total 2,271.93) | p.308 |
| 43 | QQ vs AA incentive, "about 18% of his split of $1,000"; salary reduces incentive | p.308–309 | CONFIRMED | p.309 |
| 44 | w = $15 vs $20, σ = $200: 75 % vs 81.3 % | p.309 | CONFIRMED (SciPy 0.8134) | p.309 |
| 45 | §0: Property 2 → zero-EV rule has R = 1 (Applicability, Disagreements (i)) | p.274 | **ATTRIBUTION → CLARIFIED** | Property 2 is stated for *negative* expectation; zero EV follows from Property 4 + the α = 0 root. Both places now say so, tagged ⟨synthesis⟩ |

Part I, Ch. 10, 14, 30, front/back matter (all CONFIRMED): 1.1–1.11 and their pages; 1/221 and 33/3,920; $0.50 and −$5/36 with the "−$11" erratum [p.21]; Las Vegas and odds quotes [p.22–23]; 2.1–2.8 pages; D2 game 6.806/2.61/36.89/−0.9035/18.31 %/42.83 %/3.54 % and exact 18.04/40.46/4.44 [p.29–30]; 55.17 % [p.31]; AK–AQ 23.815 and "Φ(−23.815) to equal exactly zero" [p.32]; LLN table [p.33]; 16,900-hand example, 273 BB, 1.61, (−0.46, 2.76), [−2.07, 4.37] [p.35–37]; CI interpretation [p.37]; 3–4 BB/100 [p.37]; screening 29.63 %/34.5 %/41.2 % [p.38–40]; maniac 47.1 %/"nearly 87%" [p.41]; prior table and posteriors 36.25/34.54/17.72/3.87; 35.40/33.84/11.03; 58.37/33.42 [p.42–44]; regression-to-the-mean paragraph [p.45]; nemesis definitions and Nash statement [p.102]; Odds and Evens, Roshambo, Roshambo-S {1/2,1/4,1/4} and the "bluff less" line [p.103–105]; dominance, safety scissors, sub-game reduction quote [p.105–107]; Cops and Robbers 1/3 [p.108]; Ch. 14 f(s) = ys/(1+s), the y = 3/5 fold-everything result, s² + 2s − 1 = 0, √2 − 1 with the "0.114" erratum, bluff 1 − 1/√2, x₀ = 6/7, 6/(7(1+s)), 3/(7(1+s)²) [p.146–154]; Ch. 30 58.3 %, "more than 75%", the aggression-cost sentence, "announce your strategy", T3,600/200–400/1,200, "reading your own hand", T8s passage, "worth the price of this book per day", "early harbinger" [p.359–364]; foreword's seven cashes [p.6]; recommended reading list [p.365]; TOC page ranges for all 30 chapters [p.4].

Eval spot-checks (`evals/math-of-poker.md` not opened; the notes' Q pointers are structural only).

**Confidence: HIGH.** No number, formula or symbol definition in the file is wrong against the source; every erratum the distiller flagged is a real erratum. The two attribution re-tags (B*, zero-EV ruin) matter only for who gets credit — the algebra is right. **Safe to cite in `docs/TEXTBOOK_DOCTRINE.md`**, including the RoRU formula next to Chan's half-Kelly rule.

---

## 2. Jaynes *Probability Theory* (partial, Ch. 1–3) — 112 checks: 107 CONFIRMED, 1 beyond-partial claim fixed, 1 TOC page fixed, 2 quotes fixed, 1 re-tag

The specific risk named in the brief — claims about chapters beyond PDF 95 — was checked line by line. The notes are careful: every mention of Ch. 4–22 is either flagged "absent" or cited to the Contents pages. One slip found (row 6 below).

| # | Claim | Cited | Verdict | Evidence |
|---|---|---|---|---|
| 1 | Page map: PDF 2 = i (Bretthorst, May 2002); 3–10 = ii–ix; 11–19 = x–xviii (Jaynes, July 1996); body = PDF − 19; 39 and 95 blank | header | CONFIRMED | p.2, p.11, p.19, p.20 "1", p.39 "20", p.95 "76" |
| 2 | "Not in the partial" list with printed pages (Ch. 4 77–105; Ch. 6 133–175; Ch. 9; 11–12; 16–17; 18; 20) | header | CONFIRMED against TOC | p.3–9 |
| 3 | Preface quotes: "uniquely valid principles of logic in general…"; "imaginary distinction…"; footnote "optimal processing of incomplete information" | p.11 (x) | CONFIRMED verbatim | p.11 |
| 4 | Lineage/dates: Jeffreys 1939, Cox 1946, Shannon 1948, Pólya 1954; Stanford 1956; 1957–1970; Socony-Mobil 1958 No. 4 | p.11–12 | CONFIRMED | p.11–12 (footnote ‡ on p.12) |
| 5 | Kolmogorov "could hardly be more different…"; "fully half of probability theory … not present at all" | p.12 (xi) | CONFIRMED | p.12 |
| 6 | Open questions: Ch. 4/6 "carry the machinery — the binary hypothesis test in decibels, the Jeffreys prior, the rule of succession" | — | **BEYOND-PARTIAL → FIXED** | "in decibels" appears nowhere in pp.1–95 (only "Testing Binary Hypotheses with Binary Data" in the TOC); the rule of succession is Ch. 18 (TOC p.8, 496), not Ch. 4/6. Rewritten to the TOC titles with [p.3–4, 8] cites |
| 7 | Open questions: Ch. 9 "('Comparison of Psi and Chi-Squared,' 261–271)" | — | **MISCITED → FIXED** | TOC p.6: Significance Tests 261, Comparison of Psi and Chi-Squared 267, Chi-Squared Test 269 |
| 8 | Infinite-set paradoxes (1), (2); "(0, 1)"; Gauss/Kronecker/Poincaré vs Cantor/Hilbert/Bourbaki | p.13 (xii) | CONFIRMED | p.13 |
| 9 | Frequentist "presuppose conditions …"; "ad hoc devices (such as unbiased estimators, confidence intervals, tail-area significance tests)"; "always generate inconsistencies or absurd results when applied to extreme cases" | p.14 (xiii) | CONFIRMED | p.14 |
| 10 | Exploratory phase; MaxEnt "the appropriate (safest) tool"; "predicts only observable facts … parameters which may exist only in our imagination" | p.14–15 | CONFIRMED | p.14–15 |
| 11 | "cannot be removed by any amount of new data"; "If we hope to detect any phenomenon…"; econometric detrending "mutilated … destroyed irreversibly" | p.17 (xvi) | CONFIRMED | p.17 |
| 12 | (A) likelihood displays evidence fully; (B) nuisance parameters eliminated | p.18 (xvii) | CONFIRMED | p.18 |
| 13 | Adjunct books Bretthorst 1988 (#48), Buck & Macaulay 1991, Sivia 1996; MAXENT since 1981 | p.15 | CONFIRMED | p.15 |
| 14 | Syllogisms 1–1 … 1–5; rain/clouds; Simon & Rescher 1966 | p.21–22 | CONFIRMED | p.21–22 |
| 15 | Policeman prior ("several times every night to every policeman") | p.22 | CONFIRMED | p.22 |
| 16 | 10,000 observations / 100 hypotheses | p.24 | CONFIRMED | p.24 |
| 17 | Beethoven/Berlioz; "most primitive axiom"; Boole 1854 p.286 → 1857 | p.25–26 | CONFIRMED | p.25–26 |
| 18 | 2ⁿ points, 2^M functions; 16; 4,294,967,296 / …295; {AND,OR,NOT}, {AND,NOT}, NAND, NOR, quad NAND gate | p.29–31 | CONFIRMED | p.29–31 |
| 19 | Implication truth table; "an unfortunate choice of word" | p.27–28 | CONFIRMED | p.27–28 |
| 20 | Mind Projection Fallacy quotes; Turkish; multiple-valued logics "only examples of the Mind Projection Fallacy…" | p.36–38 | CONFIRMED | p.36, p.38 |
| 21 | Desiderata (I)–(IIIc) quotations and equation numbers 1–28 … 1–39c; structural/interface | p.32–34 | CONFIRMED | p.32–34 |
| 22 | von Neumann Princeton 1948 quote | p.23 | CONFIRMED | p.23 |
| 23 | Cox: (2–1), impossibility of F[(A|C),(B|C)] (eye colours), Tribus eleven forms, Abel 1826, Aczél 98 refs / pp.256–267, Cox 1961 | p.41–42 | CONFIRMED | p.41–42 |
| 24 | (2–10)…(2–28) chain, r = 1, product rule | p.42–44 | CONFIRMED | p.43–44 |
| 25 | Certainty w = 1 (2–32); 0 or +∞; convention 0 ≤ w ≤ 1 via w₂ = 1/w₁ | p.44–45 | CONFIRMED | p.44–45 |
| 26 | Sum rule derivation (2–36)…(2–58), Cox 1946, (2–60), p ≡ wᵐ, (2–63)/(2–64) | p.45–48 | CONFIRMED | p.45–48 |
| 27 | "Different m give 'no freedom that we did not have already'" | p.48 | **QUOTE → FIXED** | Book: "does not give us any freedom that we did not have already" |
| 28 | 2¹⁶ = 65,536; (2–66); Exercise 2.2 (2–67) | p.49–50 | CONFIRMED | p.49–50 |
| 29 | (2–71), (2–73), (2–74), (2–76), (2–77), (2–78)/(2–79) | p.50–51 | CONFIRMED | p.50–51 |
| 30 | Policeman quantified: "a large increase in the plausibility of A can occur only when p(B|C) is very small … no policeman has ever seen an innocent person behaving that way. On the other hand …" | p.51 (32) | CONFIRMED verbatim | p.51 |
| 31 | (2–82)–(2–86); indifference (2–88)–(2–95); "first 'baby' version of the group invariance principle"; Keynes 1921 | p.52–55 | CONFIRMED | p.52–55 |
| 32 | "It is p that is rigidly fixed by the data, not x"; "not because it is more 'correct,' but because it is more convenient"; Kelvin | p.55–56 | CONFIRMED | p.55–56 |
| 33 | Urn 4, 6, 7 black → 3/10 (2–98); M/N (2–99); Bernoulli 1713; Laplace 1812 quote | p.56–57 | CONFIRMED | p.56–57 |
| 34 | Exercise 2.3 bounds; notation P/f/p; finite sets policy quote | p.57 | CONFIRMED | p.57 |
| 35 | "Subjective"/"objective" — "The robot—or anyone else who is given the same information and reasons according to the desiderata" | p.58 | CONFIRMED | p.58 |
| 36 | Gödel: contradiction implies all; program "will crash"; "a valuable diagnostic tool"; "'undecidability' merely signifies that a problem is one that calls for inference rather than deduction" | p.59–60 | CONFIRMED | p.59–60 |
| 37 | Consistency "has never been found" to fail "from correct application of our rules" | p.60–61 | **QUOTE → FIXED** | Book: "no inconsistency has ever been found from correct application of our rules" |
| 38 | Venn: "(2–104) explains and justifies the Venn diagram"; penguins "idle"; Kolmogorov 1933; Appendix A four axioms; "carriers of incomplete information"; "ill posed"/"generalized inverse" | p.61–63 | CONFIRMED | p.61–63 |
| 39 | (3–8) boy/dog quote; "we are justified in using only those relations that can be deduced from the rules of probability theory" | p.65 | CONFIRMED | p.65 |
| 40 | (3–11), (3–12) with Γ convention, (3–15), (3–18), (3–22), (3–23)–(3–25) generating function, c = N − M − n + 1 | p.65–68 | CONFIRMED | p.65–68 |
| 41 | r₀ = (n+1)(M+1)/(N+2) (3–26), r̂ = INT(r₀); "our first crude example of a physical prediction" | p.68 | CONFIRMED | p.68 |
| 42 | Tables 3.1/3.2 values 0.000593, 0.211413, 0.259334, 0.370333, 0.629667; Table 3.3 0.206715, 0.259334, 0.216111, 0.616700 | p.69–70 | CONFIRMED | p.69–70 |
| 43 | Median ± interquartile; 2 : 1 hexiles, 4 : 1 deciles | p.69 | CONFIRMED | p.69 |
| 44 | (3–29), (3–30), (3–31) symmetries | p.70 | CONFIRMED | p.70 |
| 45 | (3–35), (3–37): "The robot's probability for red at any draw, if it does not know the result of any other draw, is always the same" | p.71 | CONFIRMED | p.71 |
| 46 | Penrose 1979; (3–38), (3–40); "the results of later draws have precisely the same relevance as do the results of earlier ones" | p.72 | CONFIRMED | p.72 |
| 47 | Popper footnote "could not possibly be more mistaken … incomplete knowledge is the only working material a scientist has" | p.72–73 fn | CONFIRMED | p.73 fn |
| 48 | Forward/backward; archaeology, Holmes, band 600 m; exchangeable | p.73–74 | CONFIRMED | p.73–74 |
| 49 | (3–45)–(3–48) | p.74 | CONFIRMED | p.74 |
| 50 | (3–49)–(3–56); (3–57) = 2/5; (3–58) 1/2, 1/3; (3–59); "Most people guess at first…"; (3–60), (3–61) = 5/6; (3–62) = 2/3; (3–64) = 1/5; (3–71) = 4/5 | p.75–78 | CONFIRMED | p.75–78 |
| 51 | (3–72) "When F is unknown, the probability for red is the expectation of F"; "thousands of far more complicated situations" | p.78 | CONFIRMED | p.78 |
| 52 | (3–73), (3–74), (3–75), Vandermonde (3–79); binomial (3–86), (3–87); multinomial (3–88)/(3–89) | p.78–82 | CONFIRMED | p.78–82 |
| 53 | Fig. 3.1 description (N = 15, 30, 100; f = 0.4; n = 10; peak r = 4; N = 15 zero for r = 0, r > 6; "When N > 100 …") | p.81 | CONFIRMED | p.81 |
| 54 | Exercise 3.4: Σ(−1)^{k+1}/k! → 1 − 1/e = 0.632 | p.82 | CONFIRMED | p.82 |
| 55 | Sermon: three-step "clever trick"; "randomization … a euphemism whose real meaning is: deliberately throwing away relevant information…"; shaking/MPF quote; "no human is able to exert any willful influence" | p.83–84 | CONFIRMED verbatim | p.83–84 |
| 56 | Limit theorems "valid properties of the abstract mathematical model"; "no limit theorem is directly applicable in the real world"; "identity of probability and limiting frequency" | p.84–85 | CONFIRMED | p.84–85 |
| 57 | (3–93)–(3–99); ε = 10⁻² → n < 100; "are nevertheless observed to happen" | p.85–86 | CONFIRMED | p.85–86 |
| 58 | (3–101)–(3–118): matrix 𝐌, C(λ), λ₁ = 1, λ₂ = ε + δ, eigenvectors, S, S⁻¹, (3–118) | p.86–88 | CONFIRMED | p.86–88 |
| 59 | (3–119)–(3–125); "the underlying correlations are still at work and the limiting distribution is not exchangeable" | p.88–89 | CONFIRMED | p.88–89 |
| 60 | (3–128)–(3–130); "baby" version / Markovian approximation / "autoregressive model of first order"; backward inference "almost always missed"; Exercise 3.6 | p.89–90 | CONFIRMED | p.90 |
| 61 | Magic condition (3–131)–(3–137), ε ≃ q/n, δ ≃ p/n | p.90–91 | CONFIRMED | p.90–91 |
| 62 | Comments: urn apt for radioactive counts/survey/QC; "the price of a commodity … so farfetched as to be dangerously misleading"; "figment of our imagination"; "strict independence of successive draws"; "missed opportunities"; identical-but-unknown urns | p.91–92 | CONFIRMED verbatim | p.91–92 |
| 63 | Look ahead: "What do you know about the hypothesis H after seeing the data D?" / "What did you know about H before seeing D?" | p.93–94 | CONFIRMED | p.94 |
| 64 | Applicability ⟨note⟩ that λ₂ = ε + δ is the lag-1 autocorrelation | Ch. 3 | RE-TAGGED ⟨synthesis⟩ (correct for the two-state chain, but not the book's statement) | — |

**Confidence: HIGH for Ch. 1–3 and the Preface.** Formulas and their equation numbers are exact; quotations are verbatim after two small fixes. The one substantive defect was a detail ("in decibels") imported from knowledge of the unread Ch. 4 — now removed; the notes otherwise scrupulously confine themselves to the partial and to the Contents. **Safe to cite in `docs/TEXTBOOK_DOCTRINE.md` for the product/sum rule, the p(B|C) argument, (3–72) and the ε-correlation bound; not for anything about hypothesis testing, priors or significance tests (absent chapters).**

---

## 3. Crack *Heard on The Street* (15th ed., 2014) — 48 checks: 46 CONFIRMED, 2 MISCITED (fixed), 0 WRONG

OCR is heavy on displayed maths, so each formula's *text* context was used as the check; worked numbers are printed in prose and legible.

| # | Claim | Cited | Verdict | Evidence |
|---|---|---|---|---|
| 1 | Printed = PDF − 13 in the body (Ch. 1 PDF 22 = 9; App. B PDF 124 = 111); chapter/appendix start pages 22/36/46/50/58/70/124/190/208/248 | map | CONFIRMED | page headers; footers "112" on PDF 125 etc. |
| 2 | 185+ quantitative questions; 140 non-quantitative | §0, map | CONFIRMED | p.8 (preface) |
| 3 | ATQ — yes/no first | p.17–19 (4–6) | CONFIRMED | p.17–19 |
| 4 | Difficulty marks (**)/(***)/one star | p.34 (21) | **MISCITED → FIXED to p.15 (2)** | p.15 (Introduction, footer "2"); p.34 is Q1.65–1.68 |
| 5 | Q2.1 zero vol: $4.75, F = S(t)e^{r(T−t)}, hedge Δ = +1 | p.124–125 | CONFIRMED | p.124–125 |
| 6 | Γ closed form; → 0 at both extremes; "infinite gamma" at kink; short-dated away-from-money lowest | p.125–128 | CONFIRMED in words; formula illegible in OCR → **⟨recon⟩ tag added** (the header promised such tags but none existed) | p.126 |
| 7 | Θ exceptions: deep-ITM European call with high dividend, deep-ITM European put "decay upward" | p.125 | CONFIRMED | p.125 |
| 8 | ATM delta slightly > 0.5 (ln = 0, d₁ > 0); with dividends e^{−ρ(T−t)}N(d₁) indeterminate | p.129 | CONFIRMED | p.129 |
| 9 | Parity S + p = c + Xe^{−r(T−t)} + D | p.132 | CONFIRMED | p.132 |
| 10 | Q2.3 lognormal, median S(t)e^{−σ²(T−t)/2} below strike; payoff/probability products match | p.128 | CONFIRMED | p.128 + fn |
| 11 | Barrier deltas Δ_up-and-out ≤ Δ_std ≤ Δ_down-and-out by steepness | p.135–136 | CONFIRMED | p.136 |
| 12 | Q2.13 variance ratio (Lo–MacKinlay), Lo–Wang σ estimation | p.136–137 | CONFIRMED | p.136–137 |
| 13 | Q2.18 15 % → 30 % | p.144 | CONFIRMED | p.144 |
| 14 | c ≈ σS√((T−t)/2π) ≈ 0.4σS√(T−t); puts and calls; 1/√(2π) ≈ 0.4; √0.25 = 0.5, √0.5 = 0.7 | p.147–148 | CONFIRMED | p.147 |
| 15 | S = 100, σ = 0.40, 0.25 yr → $8 vs $7.97 | p.148 | CONFIRMED | p.148 |
| 16 | √T: +40–50 % on doubling; deep OTM 2–4× | p.148–149 | CONFIRMED | p.148–149 |
| 17 | SD of price $10 → call ≈ $4 not $5 | p.149 | CONFIRMED | p.149 |
| 18 | IV 20 → 25 for one day of 100 ≈ half-day extension ≈ +0.25 % ATM | p.150 | CONFIRMED | p.150 |
| 19 | Eurodollar future vs forward: long forward / short future | p.151–152 | CONFIRMED | p.151–152 |
| 20 | MBS short prepayment call, negative convexity "compression to par", prefer positive convexity in a rally | p.152–153 | CONFIRMED | p.153 |
| 21 | Q2.31 "$0.75 is a clear upper bound by no-arbitrage"; indefinite short-roll caveat | p.157 | CONFIRMED | p.157 |
| 22 | Perpetual instrument independent of vol; proofs for r = 0 and r > ½σ²; band 0 < r < ½σ² without Shreve-notation proof | p.159 (146) | **MISCITED → FIXED to p.159–160 (146–147)** | the sentence "In the case 0 < r < ½σ² … I do not have a formal proof using Shreve's notation" is on p.160 |
| 23 | Smile: σ = σ(S(t), t); pre-1987 smiles, post-1987 skews/smirks; leptokurtosis; sign of vol/price correlation | p.166 | CONFIRMED | p.166 |
| 24 | Historical σ: 30 prices → T = 29 returns, divide by 28 | p.174 | CONFIRMED | p.174 |
| 25 | Swap curve below corporate zero curve (default needs distress AND positive value) → price above par | p.175–176 | CONFIRMED | p.175–176 |
| 26 | Implied > historical (Xu–Tayler FX, Fleming equity) | p.176 | CONFIRMED | p.176 |
| 27 | Q2.51: X_c = 110, X_p = 90.9090…, σ = 50 %, T = 1; r = 12.5 % → $20.95 vs $9.56; r = 0 → 33.0 %/52.4 %, $16.10 vs $14.63, exactly 10 % | p.176–177 | CONFIRMED | p.177 |
| 28 | Q2.52 PDE Θ + ½σ²S²Γ + rSΔ − rV = 0, r(SΔ − V) offsets, Θ/Γ opposite signs, two exceptions | p.177–178 | CONFIRMED | p.177–178 |
| 29 | Q3.2 10 % → 20 % | p.191 | CONFIRMED | p.191 |
| 30 | Table C.1 duration/convexity summary | p.201 (188) | CONFIRMED | p.201 |
| 31 | Q3.18 insider announcement reduces volume (Glosten–Milgrom) | p.206 | CONFIRMED | p.206 |
| 32 | Q4.4 die game: stop 5–6 after roll one, 4–6 after roll two, $4.67; max-of-three $4.96 dominates | p.211–213 | CONFIRMED | p.212–213 |
| 33 | Q1.46 card game: "analogous to locating an optimal stock price exercise boundary for an American-style option"; ½, 2/3, 0.85, 1.00; 52-card 2.6244755489 | p.111–113 | CONFIRMED (Table A.7: 0.500000000000, 0.666666666667, 0.850000000000, 1.000000000000, 2.624?75548904 — OCR drops one digit but the notes' value is consistent) | p.111, p.113 |
| 34 | Monty Hall 2/3, Table D.5; ignorant audience member → 50/50 indifferent | p.219–221 | CONFIRMED | p.220–221 |
| 35 | 999 pennies + 1 two-headed, 10 heads → ≈ 1/2; 2⁻¹⁰ ≈ 1/1000 intuition | p.224 | CONFIRMED (book gives ≈ 1/2; 1024/2023 is the exact fraction implied) | p.224 |
| 36 | Screening 0.5 %/100 %/7 % → 0.005/0.07465 = 6.70 % | p.230 | CONFIRMED (0.06698) | p.230 |
| 37 | Two children: told G → 1/3 (4.37); see G → 1/2 (4.38); P(told G|B∩G) = 1 vs P(see G|B∩G) = ½ | p.241, 244 | CONFIRMED | p.241, p.244 |
| 38 | Q4.27 WLLN; Q4.29 √N margin | cross-refs | CONFIRMED | p.227, p.228 |
| 39 | §0/"What it does not contain": no Kelly, no ruin, no sizing | §0 | CONFIRMED — grep for "Kelly", "risk of ruin", "bankroll" in the source returns nothing relevant | — |

**Confidence: HIGH.** Every number and every answer sampled appears as stated; the two errors were page cites. The notes are appropriately modest in §0 ("Nothing here changes a playbook rule — everything here is a quiz item"). **Safe to cite in `docs/TEXTBOOK_DOCTRINE.md` as a quiz/calibration source only** — it must not be cited for sizing, ruin or validation, and the notes say so.

---

## 4. Osborne & Rubinstein *A Course in Game Theory* (map) — 54 checks: 47 CONFIRMED, 6 corrected, 1 deleted

The brief's concern — chapter numbers/titles, and whether the map asserts results it never read — was the focus.

| # | Claim | Cited | Verdict | Evidence |
|---|---|---|---|---|
| 1 | Pagination: preface PDF = roman value (PDF 11 = xi); body PDF = printed + 16 (PDF 17 = 1, 27 = 11) | header | CONFIRMED | p.11, p.17, p.27 |
| 2 | Preface: ~28 meetings of 90 minutes; basic course Ch. 2, 3, 6, 11, 12, 13 | p.11 (xi) | CONFIRMED | p.11 |
| 3 | "a bag of analytical tools"; stays in "pure" theory | p.17, 19 | CONFIRMED | p.17, p.19 |
| 4 | Rational choice A, C, g, ⪰; a* ∈ B maximizing | p.20 (4) | CONFIRMED | p.20 |
| 5 | Steady-state vs deductive interpretations; vN–M/Savage | p.21 (5) | CONFIRMED | p.21 |
| 6 | Chess "trivial" via Props 22.2 and 99.2 | p.22 (6) | CONFIRMED | p.22 |
| 7 | Def 11.1 strategic game | p.27 | CONFIRMED | p.27 |
| 8 | Def 14.1 Nash equilibrium; (15.1) best response | p.30–31 | CONFIRMED | p.30–31 |
| 9 | BoS, PD, Hawk–Dove, Matching Pennies "has no Nash equilibrium" | p.31–34 | CONFIRMED | p.33–34 ("The game Matching Pennies has no Nash equilibrium") |
| 10 | Prop 20.3 (Kakutani): compact convex, continuous quasi-concave; "does not apply to any game in which some player has finitely many actions" | p.35–36 | CONFIRMED | p.36 |
| 11 | Def 21.1 strictly competitive; Def 21.2 maxminimizer; Prop 22.2 (a)(b)(c); same payoff; interchangeable | p.37–39 | CONFIRMED | p.37–39 |
| 12 | Def 25.1 Bayesian game (finite Ω, Tᵢ, τᵢ, pᵢ with pᵢ(τᵢ⁻¹(tᵢ)) > 0, preferences over lotteries on A×Ω) | p.41 | CONFIRMED | p.41 |
| 13 | Def 26.1 NE of a Bayesian game via players (i, tᵢ) | p.42 | CONFIRMED | p.42 |
| 14 | Bayesian second-price auction: bidding valuation weakly dominant for every type | p.43–44 | CONFIRMED | p.43 Example 27.1 |
| 15 | Prop 33.1 every finite game has a mixed NE (via Prop 20.3 on the mixed extension) | p.49 | CONFIRMED | p.49 |
| 16 | Lemma 33.2 support indifference | p.49 | CONFIRMED | p.49 |
| 17 | BoS mixed equilibrium: player 1 Bach 2/3, player 2 Bach 1/3 | p.50 | CONFIRMED ((2/3,1/3),(1/3,2/3)) | p.50 |
| 18 | Five interpretations, "ar"/"mjo" marked; Harsanyi 1973 purification, "almost every" | p.53–60 | CONFIRMED | p.53–60 |
| 19 | Def 45.1 correlated equilibrium; Prop 45.3 (contains mixed NE); Prop 46.2 convex combinations | p.61–62 | CONFIRMED | p.61–62 |
| 20 | Example 46.3: payoffs (6,6)/(2,7)/(7,2)/(0,0); NE (2,7), (7,2), (4⅔,4⅔); correlated (5,5) outside the hull | p.63 | CONFIRMED | p.63 |
| 21 | Def 49.1 ESS; Hawk–Dove ESS (1 − 1/c, 1/c) for c > 1, pure H for c < 1 | p.65–66 | CONFIRMED | p.65–66 |
| 22 | Ch. 4–15 titles and PDF/printed ranges | map | CONFIRMED against Contents (p.5–9); Ch. 9 title corrected to the exact "Complexity Considerations in Repeated Games", Ch. 4/6/11/14 titles expanded to the exact wording | p.5–9 |
| 23 | Ch. 5 "agree to disagree impossibility under a common prior" | map | CONFIRMED via List of Results Prop 75.1 [p.330]; now cited | p.330 |
| 24 | Ch. 6 "centipede, chain-store" | map | **UNSUPPORTED → DELETED** | Neither name appears in the TOC (§6.5 "Two Notable Finite Horizon Games") or the List of Results; replaced with the TOC wording |
| 25 | Ch. 7 "unique SPE split set by the players' discount rates (patience wins)"; "converges to Ch. 15" | map | **UNSUPPORTED AS WRITTEN → RE-SOURCED** | Props 122.1 (unique SPE outcome under A1–A4), 126.1 ("worse off the more impatient"), 310.3 (risk-of-breakdown variant converges to the Nash solution) [p.331, 335]; now quoted from the List of Results with cites |
| 26 | Ch. 8 folk theorems | map | CONFIRMED via Props 144.3–160.1 [p.331–333]; cited | p.331–333 |
| 27 | Ch. 9 "equilibria favor simplicity" | map | **UNSUPPORTED → REPLACED** | The listed result is structural (Prop 171.1: introductory phase then cycling phase); the "favor simplicity" reading kept only as ⟨synthesis; not read⟩ |
| 28 | Ch. 10 "impossibility results" | map | CONFIRMED via Gibbard–Satterthwaite Prop 181.2 [p.333]; cited | p.333 |
| 29 | Ch. 11 "mixed vs. behavioral strategies, Kuhn's theorem" | map | **MISLABELLED → FIXED** | The book names Prop 99.2 (Ch. 6, SPE existence) "Kuhn's theorem" [p.331]; the Ch. 11 result is Prop 214.1 (mixed ↔ behavioral under perfect recall) [p.333]. Both now stated correctly |
| 30 | Ch. 12 PBE, trembling hand | map | CONFIRMED via Cor 253.2, Prop 234.1 [p.334]; cited | p.334 |
| 31 | Ch. 13 core "convergence to competitive equilibrium in large markets" | map | CONFIRMED via Prop 273.1 (with its stated conditions) [p.334]; cited | p.334 |
| 32 | Ch. 14 Shapley value | map | CONFIRMED via Props 291.3, 293.1 [p.335]; cited | p.335 |
| 33 | Ch. 15 axioms "(Pareto efficiency, symmetry, IIA, invariance)"; equals Ch. 7 outcome as frictions vanish | map | **PARTLY UNSUPPORTED → FIXED** | List of Results Prop 307.2 names three axioms: Pareto efficiency, symmetry, IIA — "invariance" is not among them; removed. Convergence claim re-sourced to Prop 310.3 (risk-of-breakdown variant) |
| 34 | Ch. 2 Applicability quotes Chen–Ankenman as "every finite multiplayer game has at least one Nash equilibrium" | Ch. 2 | **MISQUOTE → FIXED** | The poker book says "all multiplayer games with finite payout matrices have at least one such equilibrium" [Math. of Poker p.102]; now quoted verbatim with cite |
| 35 | Back matter "read for structure/pagination check only" | map | CORRECTED — the List of Results [p.329–335] is now declared as the source of every result statement in the map | — |

**Confidence: HIGH for Ch. 1–3 (every definition, proposition number, example and number checked matches); MEDIUM for the Ch. 4–15 map, now honest about its basis** — every result there is quoted from the book's own informal "List of Results" with a proposition number and page, and the map carries a warning that none of those chapters was read. **Safe to cite in `docs/TEXTBOOK_DOCTRINE.md` for vocabulary and Ch. 1–3 definitions; any Ch. 4–15 result must be looked up at the cited proposition before it is relied on.**

---

## Table of every correction

| File | Notes said | Page says | [p.N] | Action |
|---|---|---|---|---|
| chen-ankenman | "α = 0 is the root to use only when EV ≤ 0" | "For games with EV < 0, this is the correct solution to use" | p.278 | Changed to EV < 0; zero-EV case tagged ⟨synthesis⟩ |
| chen-ankenman | "causes you to underestimate your risk of ruin by a lot" (quoted) | "causes you underestimate your risk of ruin by a lot" | p.295 | "[to]" bracketed |
| chen-ankenman | §0: Ch. 24 derives B* = (µ²+σ²)/µ | Ch. 24 derives the quadratic and solves the die game (B = 3) only | p.299–301 | Re-tagged ⟨synthesis⟩ in §0 and in the cross-chapter synthesis |
| chen-ankenman | "Property 2 … a zero-expectancy rule has R = 1"; "(i) the 50 %/1R cell (zero EV) violates Property 2" | Property 2 is for negative expectation; Property 4 requires positive expectation for R < 1 | p.274–275 | Clarified and tagged ⟨synthesis⟩ in both places |
| jaynes | Ch. 4/6 carry "the binary hypothesis test in decibels, the Jeffreys prior, the rule of succession" | Partial contains no "decibels"; rule of succession is Ch. 18 (TOC) | p.3–4, 8 | Rewritten to TOC titles with cites |
| jaynes | Ch. 9 "('Comparison of Psi and Chi-Squared,' 261–271)" | Significance Tests 261; Comparison of Psi and Chi-Squared 267; Chi-Squared Test 269 | p.6 | Fixed |
| jaynes | Different m give "no freedom that we did not have already" | "does not give us any freedom that we did not have already" | p.48 | Quote made verbatim |
| jaynes | Consistency "has never been found" to fail "from correct application of our rules" | "no inconsistency has ever been found from correct application of our rules" | p.60 | Quote made verbatim |
| jaynes | ⟨note⟩ λ₂ = ε + δ is the lag-1 autocorrelation | Not in the book | — | Re-tagged ⟨synthesis⟩ |
| crack | Difficulty marks [p.34 (21)] | Marks defined in the Introduction | p.15 (2) | Cite fixed |
| crack | Band 0 < r < ½σ² without formal proof [p.159 (146)] | Sentence is on the next page | p.159–160 (146–147) | Cite fixed |
| crack | Header: formulas "marked ⟨recon⟩ where … not legible" — no tag present | Γ display is illegible in the OCR | p.126 | ⟨recon⟩ added to Γ; header sentence corrected |
| osborne-rubinstein | Ch. 6 "centipede, chain-store" | TOC §6.5 "Two Notable Finite Horizon Games"; names not in text read | p.6 | Deleted; TOC wording substituted |
| osborne-rubinstein | Ch. 7 "patience wins", "converges to Ch. 15 as frictions vanish" | Props 126.1, 122.1, 310.3 (List of Results) | p.331, 335 | Re-sourced and cited |
| osborne-rubinstein | Ch. 9 "equilibria favor simplicity" | Prop 171.1 is structural (introductory + cycling phase) | p.332 | Replaced; interpretation tagged ⟨synthesis; not read⟩ |
| osborne-rubinstein | Ch. 11 "Kuhn's theorem" | Book's "Kuhn's theorem" is Prop 99.2 (Ch. 6); Ch. 11 result is Prop 214.1 | p.331, 333 | Fixed in both entries |
| osborne-rubinstein | Ch. 15 axioms "(Pareto efficiency, symmetry, IIA, invariance)" | Prop 307.2: Pareto efficiency, symmetry, IIA | p.335 | "invariance" removed |
| osborne-rubinstein | Chen–Ankenman quoted as "every finite multiplayer game has at least one Nash equilibrium" | "all multiplayer games with finite payout matrices have at least one such equilibrium" | Math. of Poker p.102 | Quote corrected |
| osborne-rubinstein | Ch. 9 title "Complexity in Repeated Games"; List of Results "read for structure only" | "Complexity Considerations in Repeated Games"; List of Results now the declared source of the map's results | p.7, p.329–335 | Titles made exact; header and back-matter line updated |

## Open questions (not resolved, stated rather than dropped)

- **Chen–Ankenman, Purdy comparison cells** [Ch. 22 Applicability]: the sentence "the same cells at 8 % give 8.7 % (his 19/25) and at the 40 % discrete Kelly 61 % (his 25/25)" compares infinite-horizon α-formula ruin with counts from Purdy's 25-path simulation in `courses/austin-mentorship-q4-2022.md`. The α-side numbers reproduce (8.7 %, 61 %); the Purdy counts are outside this audit's sources and were not checked.
- **Chen–Ankenman, sit-and-go equation sign**: the text layer prints the losing term as "0.62e^{−a(215)}" (p.280); the notes read it as e^{+215α}, which is what the model requires and what reproduces the printed α. Whether the book itself carries the sign typo or the OCR dropped it cannot be told from the text layer.
- **Jaynes, Fig. 3.1**: the figure survives only as a scatter; its caption and the describing paragraph (p.81) were verified, the curves themselves cannot be.
- **Crack, Table A.7 52-card value**: OCR prints "2.624?75548904" (one glyph dropped); the notes' 2.6244755489 is consistent but the missing digit is unverifiable from the text layer.
- **Osborne–Rubinstein Ch. 4–15**: the map's result statements now come from the book's informal List of Results, which explicitly omits conditions; anything load-bearing must be read at the proposition.

## Verdicts

- `chen-ankenman-mathematics-of-poker.md` — **HIGH; safe to cite in TEXTBOOK_DOCTRINE**, including RoRU and its symbol definitions beside Chan's half-Kelly.
- `jaynes-probability-theory-partial.md` — **HIGH for what it covers; safe to cite for Ch. 1–3 and Preface claims only**; the partial nature is now stated without any leakage from unread chapters.
- `crack-2014-heard-on-the-street.md` — **HIGH; safe to cite as a quiz/calibration source**, never as a sizing or validation source (and it says so).
- `osborne-rubinstein-1994-game-theory-map.md` — **HIGH for Ch. 1–3, MEDIUM for the Ch. 4–15 map**; safe to cite for definitions and vocabulary; Ch. 4–15 results only with a proposition lookup.
