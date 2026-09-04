# Quiz bank — Crack, *Heard on The Street* (15th ed., 2014)
Notes: `domains/portfolio-and-ml/books/crack-2014-heard-on-the-street.md` · source `/tmp/books/crack-hots/pages.txt` (paged OCR, 280 PDF pages, all read) · page tags **[p.N] = PDF page index; printed page in parentheses (printed = PDF − 13 in the body)** · written 2026-09-04.

**80 questions**, every one paraphrased in my own words from the book's question or answer text — the book's wording is never reproduced beyond short quoted phrases inside the answers. Each answer is the book's answer, with its exact numbers. Selected for relevance to options trading, probability, risk and statistics; grouped by theme.

**Legend.** `D1` = should be instant, `D2` = one to three minutes of work, `D3` = the book's own `(**)`/`(***)` tier or a multi-step derivation. `Trains:` names the desk topic. `↔` marks a cross-reference to another book in the KB.

**OCR caveat.** Every displayed formula in the source is degraded. Formulae marked ⟨recon⟩ were reconstructed from the surrounding derivation and checked for internal consistency (dimensional analysis and limiting cases); their *numbers* are as printed. Where a printed number itself is doubtful it is flagged inline.

**Scope note.** This book contains **no Kelly criterion and no risk-of-ruin material**. Questions tagged `Trains: bet sizing / risk aversion` are the Kelly-adjacent items — EV, variance-of-payoff comparison, risk premium as a function of bet size, replication of a bet. For Kelly proper the KB sources remain `domains/portfolio-and-ml/books/chen-ankenman-mathematics-of-poker.md` Ch. 22–25 and Chan.

---

## 1. Greeks — delta, gamma, theta, vega (10)

**Q1.** `D1` `Trains: Greeks` Two otherwise identical vanilla options differ only in maturity. Which has the larger gamma — and is the answer the same at every strike?
**A.** It depends on moneyness. At the money, the *shorter*-dated option has the larger gamma, rising without bound at the kink as expiration approaches ("infinite gamma"). Away from the money the relationship reverses: a short-dated deep-ITM call has Δ → 1 and a short-dated deep-OTM call has Δ → 0, both with little variation in Δ, so gamma → 0; there, *longer* maturity means higher gamma. [p.125–128 (112–115)] ↔ Natenberg part 2 Ch. 8 makes the same point verbally; this is the analytic version.

**Q2.** `D2` `Trains: Greeks` Write the gamma of a European call on a stock paying a continuous dividend yield ρ, and use it to show gamma → 0 as S → 0 and as S → ∞.
**A.** `Γ = ∂²c/∂S² = e^{−ρ(T−t)}·n(d₁)/(S·σ·√(T−t))`, with `d₁ = [ln(S/X) + (r − ρ + ½σ²)(T−t)]/(σ√(T−t))` ⟨recon⟩. As S → ∞, d₁ → ∞ so the numerator → 0 while the denominator → ∞ — both push Γ to 0. As S → 0, d₁ → −∞ so `n(d₁)` → 0 again; the S in the denominator pushes the other way, but "the exponentiation of d₁² in the numerator is much more powerful than the linearity of S in the denominator," so Γ → 0. [p.126 (113)]

**Q3.** `D1` `Trains: Greeks` What does "infinite gamma" do to a delta hedge, and what happens if you try to gamma-hedge it with traded options?
**A.** Delta can jump from ½ to 1 or to 0 on a hair's-breadth move in the underlying, so any delta hedge you establish is extremely sensitive — you are not hedged. Gamma-hedging needs many traded options and the position becomes hard to manage. The same problem is *worse* near a knock-out barrier, because there delta can jump from 1 straight to 0, whereas a standard call's delta only jumps from ½ to 0 or ½ to 1. Practical footnote: with a day to expiry you might still replicate a one-day call's convexity with only ~10 three-month calls — "we are not talking infinity here." [p.126–128 (113–115)]

**Q4.** `D1` `Trains: Greeks` Sketch the delta of a European call as a function of S. Why that shape, and what is it at the money?
**A.** A smooth, monotonically increasing curve running from 0 to 1 that looks like a cumulative distribution function — because it *is* one: `Δ = N(d₁)` and `d₁(S)` is increasing in S. At the money (no dividends) it is very slightly above ½. Intuition: hold one share if the call is deep ITM (it will be called), zero shares if deep OTM, about half a share when you don't know. [p.128 (115)]

**Q5.** `D2` `Trains: Greeks` ATM European call, one year, r = 6%, no dividends. Is delta above or below 0.5? Now add a continuous dividend yield of 3% — what changes?
**A.** Without dividends it is *always* above 0.5: struck ATM means `ln(S/X) = 0`, every remaining term in d₁ is positive, so d₁ > 0 and `N(d₁) > 0.5`. With dividends the delta is `e^{−ρ(T−t)}N(d₁)`; in general you cannot say — it depends on σ, because the discount factor pre-multiplies N(d₁). In this particular case ρ = 0.03 is small enough that Δ > 0.5 for any σ. The naive error is to quote N(d₁) and forget the `e^{−ρ(T−t)}` factor. [p.129 (116)]

**Q6.** `D2` `Trains: Greeks` You are **long** a call and delta-hedged. The CEO is arrested; the stock drops $10. Do you buy stock or sell stock?
**A.** You **borrow money and buy stock back**. Delta falls with the stock, so the replicating portfolio needs less stock — but you are *short* the replicating portfolio (you are long the call), so the amount of stock you are short must fall, which means buying. Crack: "Almost every person I have asked has got the answer to this one backwards at first." Method: first ask what the replicating portfolio does, then reverse it if you are short the replicating portfolio. [p.129–130 (116–117)]

**Q7.** `D2` `Trains: Greeks` You sold a one-year call ten months ago and have delta-hedged throughout. It is deep ITM (Δ ≈ 0.90) and the stock drifts gently *down* over the last two months. Are you buying or selling stock?
**A.** Two opposing forces. Time decay pushes an ITM call's delta *up* toward +1 as expiry approaches; the falling stock pushes delta *down*. If the fall is gentle and the option stays ITM, the approach of the expiration date dominates and you **buy** stock into the decline. If the fall is stronger you may sell some stock first, then buy it back as delta rises to +1 at the end. The naive answer ignores the time dimension entirely. [p.138 (125)]

**Q8.** `D2` `Trains: Greeks` Why are theta and gamma normally of opposite sign, and name the two exceptions among plain vanillas.
**A.** From the Black-Scholes PDE, `Θ + ½σ²S²Γ + rSΔ − rV = 0`. The last two terms are `r(SΔ − V)` and largely offset, leaving `Θ + ½σ²S²Γ ≈ 0` — so Θ and Γ are opposite in sign *and* correlated in magnitude (large negative Θ ↔ large positive Γ, e.g. a near-dated ATM call). The two exceptions, both of which "decay upward": a deep-ITM European **call** when the dividend yield is high enough to push its price below intrinsic, and a deep-ITM European **put**, which cannot be exercised early and so trades at a discount to the American. Provided they are not so deep that Γ = 0, such options carry positive Θ *and* positive Γ. [p.177–178 (164–165), p.125 (112)]

**Q9.** `D2` `Trains: Greeks` Rank the deltas of a standard call, an up-and-out call and a down-and-out call. Argue it without differentiating anything.
**A.** `Δ_up-and-out ≤ Δ_standard ≤ Δ_down-and-out`. The standard call dominates either knock-out, so its value curve lies above them. But the down-and-out converges to the standard call at *high* S (unlikely to knock out), so its curve starts lower and finishes together — it must be steeper. The up-and-out converges to the standard call at *low* S and finishes lower — it must be flatter. Slope of value-vs-underlying *is* delta. Consequence: hedging a short down-and-out needs more stock than hedging a short standard call. If knock-out is very likely, the down-and-out's price curve can even turn concave. [p.135–136 (122–123)]

**Q10.** `D3` `Trains: Greeks / expected value` A call trades at c today. Is its expected price tomorrow higher or lower, and how do you reconcile that with negative theta?
**A.** Higher. A call is a leveraged position in the stock, so its beta is the stock's beta times the elasticity `Ω = N(d₁)S/c`. Worked example: $50 stock, β_S = 1.10, six-month ATM European call, r = 0.05, σ = 0.30 → c = 4.817438, Δ = N(d₁) = 0.588589, **β_c = 6.719837**. Reconciling requires **Itô, not a total differential**: `dc = Θdt + ΔdS + ½Γ(dS)²`. With Θ = −5.357262, dt = 1/365, E(dS) ≈ 0.013679, Γ = 0.036681, E[(dS)²] ≈ 0.617039 → `E(dc) = −0.014677 + 0.008051 + 0.011317 = +$0.004691`, i.e. c goes 4.817438 → 4.822129, about +10 bps. The deterministic version (Θdt + ΔdS) gives −$0.006626 and the wrong sign; the missing **gamma term is what pays for the theta**. [p.186–188 (173–175)]

---

## 2. Put-call parity, synthetics and no-arbitrage (7)

**Q11.** `D2` `Trains: put-call parity` ATM call and put, same strike and expiry, r = 0. The call has unlimited upside and the put's is capped, so surely the call is worth more. Reconcile that with put-call parity.
**A.** The terminal distribution is **lognormal and right-skewed**, not symmetric. With r = 0 and S(t) = X, the median of S(T) is `S(t)e^{−σ²(T−t)/2}`, which is *below* the strike — the stock is more likely to finish below X than above. The call has bigger payoffs at lower probabilities; the put has smaller payoffs at higher probabilities; the products are exactly equal, so the two risk-neutral expected payoffs — and hence the two values — coincide, as parity requires. [p.128 (115)]

**Q12.** `D1` `Trains: put-call parity` State put-call parity as the book writes it, and derive the European put price from the call formula.
**A.** `S(t) + p(t) = c(t) + Xe^{−r(T−t)} + D`, D the present value of dividends. Substituting `c(t) = S(t)N(d₁) − e^{−r(T−t)}XN(d₂)` with D = 0 gives `p(t) = e^{−r(T−t)}XN(−d₂) − S(t)N(−d₁)`, using `1 − N(z) = N(−z)`. [p.130–132 (117–119)]

**Q13.** `D3` `Trains: put-call parity / expected value` Which is worth more, a European call 10% out of the money or a European put 10% out of the money?
**A.** The **call**, and it is not a probability story — it is a probability-times-payoff story. Take S = 100, so X_c = 110 and X_p = 100/1.1 = 90.9090…, σ = 50%, T − t = 1. (i) If `r = ½σ²` = 12.5%, the median of S(T) equals S(t) and the two options are **exactly equally likely** to finish ITM — yet the call is worth **$20.95** and the put **$9.56**, more than double. (ii) If r = 0, the call's risk-neutral ITM probability is **33.0%** and the put's **52.4%** — the put is far more likely to pay — yet the call is worth **$16.10** and the put **$14.63** (the call exactly 10% more). Looking only at the probability of finishing ITM misleads you. [p.176–177 (163–164)]

**Q14.** `D2` `Trains: put-call parity / market mechanics` You have inside information that a foreign stock will rise, you may trade stock / forward / future / options, rates are zero, no frictions, and you can only go long. What do you buy?
**A.** A **forward**. Derivatives give more leverage than the stock. A call is expensive because, by put-call-parity reasoning, you are paying for embedded downside protection you do not want. With non-stochastic rates forward and futures prices are equal, so the choice reduces to margin/collateral: if the forward requires none and the future requires a margin deposit, the forward gives more "bang for your buck." [p.186 (173)]

**Q15.** `D2` `Trains: put-call parity` When can a plain-vanilla American call be priced as a European? When can an American put?
**A.** The call, whenever r > 0 and there are no dividends — early exercise is never optimal, so the American feature is worthless and the two values coincide. The put, whenever r = 0 — there is then no incentive to exercise early. Practical caveat: none of that helps if you are short an American option and a retail holder exercises sub-optimally and you get assigned. [p.185 (172)]

**Q16.** `D2` `Trains: Greeks / put-call parity` Draw the time value of a non-dividend American call, `C(t) − max(S − X, 0)`, against S. What is its shape and its right-hand limit?
**A.** A hump with a cusp at S = X (inherited from the kink in intrinsic value), approaching 0 at low S and approaching `X − Xe^{−r(T−t)} = X(1 − e^{−r(T−t)})` at high S — a non-negative constant. Time value shrinks to zero at expiry regardless of S. Since early exercise is never optimal without dividends, C(t) = c(t) here. The economics: exercising early costs you the interest on the strike *and* the option to wait, both of which decay with time to maturity; the only benefit is capturing a dividend, and in practice that outweighs the cost only just before the last ex-dividend date. [p.137–138 (124–125)]

**Q17.** `D2` `Trains: put-call parity / market mechanics` Three graphs: call value against S(T) at expiry, against the futures price F(t,T) before expiry, and against S(t) before expiry. How do they differ?
**A.** Against S(T): the classic kinked payoff, rising with slope 1 from S(T) = X. Against F(t,T): a smooth curve asymptotic to 0 at low F and, at high F, to a line rising with slope `e^{−r(T−t)}` (slightly less than 1) from F = X — by the chain rule `∂c/∂F = (∂c/∂S)(∂S/∂F)`, delta → 1 and `∂S/∂F = e^{−r(T−t)}`. Against S(t): a smooth curve asymptotic at high S to a line of slope 1 starting at `S = Xe^{−r(T−t)}` (= $76.10 for X = 80, r = 0.05, T − t = 1). The two are tied by `F(t,T) = X ⟺ S(t) = Xe^{−r(T−t)}`. Common error: assuming the *pre-expiry* curve is asymptotic to the line from the strike itself. [p.142–143 (129–130)]

---

## 3. Black-Scholes structure and pricing mechanics (9)

**Q18.** `D2` `Trains: Greeks / expected value` Black-Scholes assumptions hold, no dividends, S = $100, r = 5%, one-year ATM call, **σ = 0**. What is it worth and how do you hedge it?
**A.** About **$4.75**, not zero. Zero volatility means zero deviation from the expected path, not a static price; with no risk the stock must earn r, so it drifts to ≈ $105 and the call finishes ITM for certain. Value = `e^{−r(T−t)}max(F − X, 0)` where `F = S(t)e^{r(T−t)}` — so the option has value **iff the forward exceeds the strike**. Hedge: delta = **+1** (it will certainly be exercised). If F < X, delta = 0. [p.124–125 (111–112)]

**Q19.** `D2` `Trains: Greeks / expected value` Explain N(d₁) and N(d₂) in the Black-Scholes call formula — three different readings.
**A.** (i) *Sensitivity*: `N(d₁) = Δ = ∂c/∂S`. (ii) *Replication*: N(d₁) is the number of shares held in the continuously rebalanced replicating portfolio and `e^{−r(T−t)}XN(d₂)` is the borrowing in it — the borrowing is always ≤ the stock leg, which is the same statement as "the call has non-negative value." (iii) *Expected benefit and cost*: `S(t)N(d₁)` is the discounted risk-neutral expected benefit of owning the call (< S(t) because the call's payoff is dominated by owning the stock outright), and `e^{−r(T−t)}XN(d₂)` is the discounted expected cost, where **N(d₂) is the risk-neutral probability the call finishes in the money**, X is what you pay if it does, and `e^{−r(T−t)}` discounts it. [p.130–132 (117–119)]

**Q20.** `D1` `Trains: expected value` Why is the *riskless* rate used to derive Black-Scholes rather than the stock's required return? Explain with no mathematics.
**A.** The option must cost the same as a portfolio that replicates it, or there is free money. That argument is pure no-arbitrage, so it holds whatever anyone's risk preferences are — which means you are free to *assume* everyone is risk-neutral to make the arithmetic easy. In such an economy every traded security's required return, expected growth rate and discount rate is the riskless rate. The resulting price is immune to the assumption. [p.176 (163)]

**Q21.** `D2` `Trains: expected value` Stock at $100 goes to $130 with probability 0.80 or $70 with probability 0.20 in a year; r = 0; no dividends. What is a one-year $110 European call worth?
**A.** **$10**, not $16. The real-world expected payoff *is* $16 (0.80 × $20), but the correct discount rate is a leveraged version of the stock's discount rate and you were not given it. Use risk-neutral valuation: `S = e^{−r}[π*Su + (1 − π*)Sd]` → `100 = π*·130 + (1 − π*)·70` → **π* = 0.50**, so `c = 0.50 × $20 = $10`. The stated 0.80/0.20 are irrelevant. [p.178 (165)]

**Q22.** `D2` `Trains: expected value / Greeks` Valuing a call by Monte-Carlo: simulate the call's own GBM, or the underlying's?
**A.** The **underlying's**, then evaluate the payoffs. Simulating the call directly is very hard because the call's instantaneous volatility changes whenever its leverage changes — and leverage changes whenever the stock moves, and even when it does not, through time decay. [p.152 (139)]

**Q23.** `D2` `Trains: Greeks` What is wrong with hedging a short call by buying one share whenever S rises above the strike and selling it whenever S falls below?
**A.** It is the "stop-loss strategy" and it fails on two counts. You cannot transact *at* the strike: near it you don't know which way it will cross, so you must wait for the crossing, which means buying slightly above and selling slightly below every time — and the tighter you try to time it, the more often you trade. Transactions costs eat you alive. Second, the timing of the cash flows to the option and to the "hedge" do not match, so it is not a hedge in the first place. [p.153–154 (140–141)]

**Q24.** `D2` `Trains: Greeks` When can hedging an option position *increase* your risk?
**A.** When you are forced to buy short-dated options and hedge them. To hedge a long option you short the stock; if the underlying then drifts up to the strike and the options (puts or calls) expire worthless, you lose on the options *and* on the short stock. Hedging left you worse off than not hedging. [p.173 (160)]

**Q25.** `D2` `Trains: Greeks / market mechanics` You have written a put and can neither short the stock nor use any options. How do you hedge?
**A.** Short something correlated with the stock's returns. Single-stock futures exist on about **1,000** leading US stocks — but that still leaves roughly **4,000** listed and **5,000** OTC US names without them. Fall back on index futures (an imperfect hedge, sized by the stock's beta or return-correlation to the index), the stock of a close competitor, or, for commodity-driven names, commodity futures. [p.173 (160)]

**Q26.** `D3` `Trains: Greeks / expected value` When can a jump process be hedged by the Black-Scholes/Merton no-arbitrage argument, and when does it break down?
**A.** A **pure Poisson jump with a fixed (non-random) jump amplitude** can be perfectly hedged — it is essentially the binomial model with a random *arrival time*, and you do not need to know *when* the jump comes to hedge it. A **jump diffusion** with σ > 0 and var(Y) > 0 cannot: the reason is linearity — Black-Scholes works because the option price is instantaneously a linear function of the stock price and portfolio building is a linear operation, and that breaks when the jump term has positive variance. You can still price it via an *equilibrium* (instantaneous CAPM) argument if jump risk is diversifiable, giving Merton's infinite sum over n jumps of Poisson weights times Black-Scholes values. Hedging with the Black-Scholes delta then earns more than the fair return most of the time and takes a large loss when news arrives. [p.138–142 (125–129)]

---

## 4. Volatility — scaling, estimation, smile (6)

**Q27.** `D1` `Trains: variance / compounding` You use σ = 15% for a one-year option. What σ do you use for the four-year option if one time unit = four years?
**A.** **30%.** Variance of continuously compounded returns grows *linearly* in time under an arithmetic Brownian motion in log price, so four-year σ² = 4 × one-year σ², and four-year σ = 2 × one-year σ. (If r ≠ 0 you must also scale r by four.) "If it takes you more than five seconds to answer this, you are in trouble." The same rule answers the standalone question "annual σ is 10%, what is the four-year σ?" → **20%**. [p.144 (131), p.191 (178)]

**Q28.** `D2` `Trains: variance / regression pitfalls` You have 30 days of representative prices. How do you compute the historical σ² for Black-Scholes?
**A.** Two things matter: **use logarithms and divide by T − 1**. Compute continuously compounded returns `x_t = ln(1 + R_t) = ln(P_t/P_{t−1})` — 30 prices give **T = 29** returns — then take the sample mean and the sample variance dividing by **T − 1 = 28**, for an unbiased small-sample estimator. Crack keeps the mean in, though he notes some drop it since daily mean returns are tiny relative to volatility. [p.174 (161)]

**Q29.** `D1` `Trains: variance / regression pitfalls` Implied or historical standard deviation as a forecast of future volatility?
**A.** **Implied.** "Today is the first day of the rest of the life of a traded option" — implied vol is a market-consensus forecast over the option's *remaining* life, whereas historical vol describes the past. Confirmed empirically for FX (Xu and Tayler [1995]) and for equity indices (Fleming [1998]). [p.176 (163)]

**Q30.** `D3` `Trains: regression pitfalls / variance` You have daily, weekly and monthly return series for the same index. Theory says σ²_wk = 5σ²_d, σ²_mo = 20σ²_d and σ²_mo = 4σ²_wk. You find σ²_mo > 4σ²_wk, σ²_mo > 20σ²_d and σ²_wk > 5σ²_d, all highly significant. How do you price a one-month call?
**A.** Your observation is a **variance-ratio test rejecting the random walk** (Lo and MacKinlay [1988]) — directly contrary to the Black-Scholes assumptions, and consistent with the finding that some indices are positively autocorrelated at weekly intervals. Predictability affects both the theoretical value and the estimate of σ. The fix (Lo and Wang [1995]) defines a new diffusion whose drift captures the autocorrelation; the **drift now matters for pricing**, which it does not in Black-Scholes/Merton. The final formula keeps the Black-Scholes *form* — what changes is how σ is estimated, and an increase in autocorrelation can raise *or* lower σ depending on the drift specification. [p.136–137 (123–124)]

**Q31.** `D2` `Trains: Greeks / regression pitfalls` Why do implied volatilities plotted against strike form a smile?
**A.** Under Black-Scholes they should plot flat. They don't because prices are set by supply and demand, and traders implicitly assume `σ = σ(S(t), t)` rather than a constant. Non-constant volatility means the terminal distribution is no longer lognormal: alternating quiet and active periods produce peaked, fat-tailed return distributions (**leptokurtosis**), and fat tails raise the chance of away-from-the-money payoffs, producing the smile. Historically: **smiles before the Crash of 1987, skews and smirks after**. Stochastic-volatility models formalise it; whether the smile is symmetric or skewed left or right depends on the **sign of the correlation between volatility changes and price changes**. A related deviation is the term structure of implied volatility across maturities. [p.166 (153)]

**Q32.** `D2` `Trains: Greeks / expected value` For a digital cash-or-nothing call, is vega positive or negative?
**A.** It depends on moneyness, unlike a standard call whose vega is always non-negative. `∂c/∂σ² > 0 if and only if S(t) < X·e^{−(r + σ²/2)(T−t)}` ⟨recon⟩ — a boundary **slightly below the strike**. So: in the money or at the money, more vol is bad (you are just waiting for a fixed payoff); slightly OTM, still bad; well OTM, good. The boundary sits below X rather than at X because raising σ² both spreads the distribution *and* drags its median down, and only far above the median does the spreading effect dominate. At the balancing strike `X = S(t)e^{(r + σ²/2)(T−t)}` the digital is insensitive to instantaneous changes in σ² and is slightly out of the money. [p.133–135 (120–122)]

---

## 5. Mental-math option pricing (5)

**Q33.** `D2` `Trains: Greeks / variance` Price a three-month ATM call on a $100 stock at 40 implied vol, r = 0, no dividends, in ten seconds. Then the put.
**A.** `c(t) ≈ σ·S·√((T−t)/(2π)) ≈ 0.4 · σ · S · √(T−t)` = 0.4 × 0.4 × 100 × 0.5 = **$8**. Black-Scholes proper gives **$7.97**. The **put is the same $8** — with r = 0, ATM and no dividends, put-call parity makes them equal. Memorise `1/√(2π) ≈ 0.4`, `√0.25 = 0.50`, `√0.50 = 0.70`, `√1 = 1`. The approximation is "usually accurate to within a couple of percentage points." [p.147–148 (134–135)] ↔ same constant as Natenberg's expected-move arithmetic, used for the price rather than the move.

**Q34.** `D2` `Trains: Greeks / variance` One-year ATM call, S = $100, r = 0, no dividends, and the standard deviation of the *terminal price* is $10. Is the call nearer $1, $5 or $10?
**A.** Nearer **$5** by the crude route and about **$4** by the better one. Crude: an SD of price is a rough average up-or-down move, so roughly a half-chance of $0 and a half-chance of $10 gives ≈ $5; lognormal skew pulls it down. Better: `c ≈ σ_A√((T−t)/2π) = 0.4 × $10 = $4`. If the SD were $20, double both answers. [p.149 (136)]

**Q35.** `D2` `Trains: Greeks / variance` You quote $100 for a 100-day European call. The client asks for the 200-day. How does the second quote compare?
**A.** For an ATM option, value rises roughly as **√T**, so doubling maturity adds about **40–50%**. But the answer depends on moneyness: sensitivity to maturity falls to zero deep in the money, and rises out of the money — doubling maturity can double, triple or quadruple a deep OTM call ("lottery tickets"). Caveat: with r ≠ 0, a **deep-ITM European put** loses value as maturity extends, since it wants to be exercised now. [p.148–149 (135–136)]

**Q36.** `D3` `Trains: Greeks / variance` A 100-day call has implied vol 20. You know tomorrow's implied will be 25 for one day and then back to 20. What extension of maturity is equivalent?
**A.** About **half a day**, worth about **+0.25%** on an ATM option. Chain: +25% on σ ≈ +50% on σ² for one day out of 100 ≈ multiplying the *average* σ² by 1.005; since σ² and (T − t) both enter under the same square root, multiplying σ² by M is the same as multiplying (T − t) by M, so 1.005 × 100 days = +0.5 days; value rises by ≈ √M − 1 ≈ 0.25%. The σ²/time equivalence is general (variance is linear in time); the "+0.25%" is only for **at-the-money** options — deep ITM, near zero effect; deep OTM, substantially more. [p.150 (137)]

**Q37.** `D2` `Trains: Greeks / variance` Long a $25 straddle for $5 with the underlying at $25. What move do you need?
**A.** Held to maturity, more than **$5 either way** (breakevens $20 and $30). Before maturity a much smaller move can pay. Book's worked case (σ = 0.357, T − t = 0.5, r = 0.02, Black-Scholes): the $25 straddle costs $5.001 (call $2.625 + put $2.376); if the stock jumps immediately to $27 the straddle is worth **$5.502** — an immediate **10% gain**, ignoring costs. [p.150–151 (137–138)]

---

## 6. Exotics — digitals, barriers, powers, perpetuals (5)

**Q38.** `D2` `Trains: Greeks / put-call parity` Price a European cash-or-nothing digital paying H if S(T) > X, and relate it to the vanilla call.
**A.** `H·e^{−r(T−t)}·N(d₂)` — discounted risk-neutral expected payoff, since N(d₂) is the probability of finishing ITM. If H is set equal to X it is exactly the **second term** of the Black-Scholes formula. The **first** term `S(t)N(d₁)` is a long **asset-or-nothing** digital. So a vanilla call = long asset-or-nothing + short X cash-or-nothing($1): `c(t) = da(t) − X·dc(t,$1)`. [p.132 (119), p.167 (154)]

**Q39.** `D2` `Trains: expected value / variance` Gold follows an *arithmetic* Brownian motion, G = $400, r = 0, σ = $60 per annum. Value a digital paying $1,000,000 in six months if gold ≥ $430.
**A.** ≈ **$250,000**. Volatility grows with √t, so six-month σ = `$60/√2 ≈ $42` — **not** $30. With r = 0 there is no drift, so G(T) is centred on $400 with SD ≈ $42, and `P(G(T) ≥ 430) = 1 − N(30/42) = 1 − N(0.714) ≈ 1 − 0.75 = 25%` (using N(0) = 0.50 and N(1) = 0.84). Value = 0.25 × $1m, undiscounted. The naive σ = $30 gives ≈ **$160,000** — a 36% pricing error from one √2. [p.168 (155)]

**Q40.** `D3` `Trains: expected value / market mechanics` IBM is $75. What does it cost to build a security paying exactly $1 the first time IBM touches $100? Rates zero, no dividends, no frictions.
**A.** **$0.75**, not $1. No-arbitrage upper bound: if it traded above $0.75, issue 100 of them, buy one share with $75 of the proceeds, sell the share and pay $100 × $1 if IBM ever touches $100 — a perfectly hedged sale with cash left over. PDE route: guess `V(S,t) = kS + l` and impose V(100) = $1, V(0) = $0 → k = 1/100, l = 0, so `V = S/100` and V($75) = $0.75. Stopping-time route (Shreve) gives the same limit. Crack's caveat: $0.75 is a clean *upper* bound; it is a lower bound only if you assume you can roll a short position indefinitely, which he does not accept for large capital. **The perpetual instrument's value does not depend on volatility; the finitely-lived one does.** Generally `lim P(hit B) = 1 if r ≥ ½σ²`, and `(S/B)^{1 − 2r/σ²} if 0 ≤ r < ½σ²` ⟨recon; equals 0.75 at r = 0⟩. [p.156–160 (143–147)]

**Q41.** `D2` `Trains: put-call parity` Is a double-barrier knock-out worth the same as an up-and-out plus a down-and-out?
**A.** **No** — the pair of single-barrier knock-outs is worth **more**. If the underlying runs one way the double knock-out is dead, but the portfolio of an up-and-out and a down-and-out still contains one live option: it is more versatile, hence more valuable. (The parity that *does* hold is down-and-out + down-and-in = standard call.) Price the double-barrier with a lattice or the Kunitomo–Ikeda infinite series, of which only the leading few terms are usually needed — more when vol is high, maturity long, or the barriers close together. [p.167 (154)]

**Q42.** `D3` `Trains: Greeks` Value a perpetual American put.
**A.** Perpetuity kills time decay, so the Black-Scholes PDE becomes an **ODE**: `½σ²S²V_SS + (r − ρ)SV_S − rV = 0`. Guess V = S^λ; the characteristic equation is a quadratic with roots `λ₁,₂ = [−(r − ρ − ½σ²) ± √((r − ρ − ½σ²)² + 2σ²r)]/σ²` ⟨recon⟩, with λ₁ > 0 and λ₂ < 0 when r > 0. Boundedness forces A₁ = 0, so `V(S) = A₂S^{λ₂}`. Boundary conditions `V(S̄) = X − S̄` and the Samuelson **high-contact** condition `∂V/∂S|_{S̄} = −1` pin the exercise boundary at `S̄ = λ₂X/(λ₂ − 1)` and give `V(S) = (X − S̄)(S/S̄)^{λ₂}`. (Note also: a perpetual *European* call is worth the stock; a perpetual European put is worth zero.) [p.168–171 (155–158)]

---

## 7. Expected value and optimal stopping (6)

**Q43.** `D2` `Trains: expected value` I roll a die at most three times and pay you the number on the last roll; you may stop me after roll one or roll two. What is your strategy and what is the game worth?
**A.** Work **backwards**, exactly as you would price an American option on a tree. Roll three's expected value is $3.50, so after roll two stop on **4, 5 or 6**. That makes the continuation value at roll two `½ × $3.50 + ½ × ($4+$5+$6)/3 = $4.25`, so after roll one stop on **5 or 6**. Game value = `(2/6) × ($5+$6)/2 + (4/6) × $4.25 = $4.67`. The variant where I roll three times and pay you the *maximum* is worth **$4.96** — strictly more, because it dominates: it guarantees the max without risk. [p.211–213 (198–200)]

**Q44.** `D3` `Trains: expected value` 52 cards, 26 red and 26 black, drawn one at a time; red pays +$1, black −$1, you may stop whenever. What is the optimal rule worth?
**A.** **$2.6244755489.** Crack states outright that this is "analogous to locating an optimal stock price exercise boundary for an American-style option," solved by backward recursion `E(r,b) = max{0, (r/(r+b))[1 + E(r−1,b)] + (b/(r+b))[−1 + E(r,b−1)]}`, with E = 0 if r = 0 and E = r if b = 0. Smaller decks: 2 cards → **$0.50**, 4 → **$0.6667**, 6 → **$0.85**, 8 → **$1.00**, 10 → 1.119047619048, 12 → 1.229437229437. Structural facts: the optimal quitting score is a **non-increasing step function of the number of black cards already drawn** (red draws don't move it); the last card you draw under optimal play is always red; the score to quit at can never be negative because drawing the whole deck guarantees zero. [p.111–113 (98–100)] ↔ Chen–Ankenman Ch. 1 EV additivity.

**Q45.** `D2` `Trains: expected value / bet sizing` Toss a fair coin until the first head; if it comes on toss k you are paid $2^k. What is it worth, and what do you quote a client in fifteen seconds?
**A.** Expected payoff is **infinite**: each toss contributes `2^{−k} × $2^k = $1`, summed over all k. This is the St. Petersburg paradox and the practical answer is a truncation. (i) *Utility*: if you cannot distinguish amounts beyond $2⁵⁰ the value collapses to about **$51**. (ii) *Default risk*: a wealthy client defaults above ~$1m, i.e. after ~20 tosses, so the **bid is ≈ $20** with essentially no risk premium for a large bank; the bank itself goes bankrupt at ~$1bn ≈ 2³⁰, so the **ask** is ~$30 of expected value plus a large risk premium for career and shareholder risk — quote something like **($20, $200)**. (iii) *Feasibility*: beyond 50 tosses the payoff exceeds the number of atoms in the universe. [p.190–191 (177–178)]

**Q46.** `D2` `Trains: expected value` Expected number of tosses of a coin with P(head) = p to get two heads in a row? Three in a row? J in a row?
**A.** One head: `E = 1/p` (= 2 for a fair coin). Two: `E = (1 + p)/p²` = **6** for a fair coin. Three: `E = (1 + p + p²)/p³` = **14**. General: `E(N | J heads) = (Σ_{j=0}^{J−1} p^j)/p^J`. Each follows from the same recursion: get the first J−1, then either the next toss completes it (probability p) or you start over. [p.227–228 (214–215)]

**Q47.** `D3` `Trains: expected value / bet sizing` You must turn $100 into $200 if Team A wins a best-of-seven series and $0 if it loses, betting a positive amount on **every individual game**. A wins any game with probability 70%. How do you bet?
**A.** Build a **replication lattice**, exactly as for an option. Mark the boundary nodes: $200 wherever A reaches four wins, $0 wherever B does. Step back through each pair of nodes, choosing the bet that makes the two successor wealths correct. The **first bet is $31.25**. The 70%/30% probabilities are a **red herring** — replication needs no probabilities at all, physical or risk-neutral. (Assumes no interest on wealth.) [p.215–217 (202–204)]

**Q48.** `D2` `Trains: expected value` Down two points, seconds left. 40% from three-point range (instant win); 70% from two-point range (a tie, then a 50/50 overtime). Which shot?
**A.** The **three**. `P(win | 2-pointer) = P(win|tie)·P(tie|2) + 0 = 0.50 × 0.70 = 35%` < 40%. [p.222 (209)]

---

## 8. Bayes and conditional probability (8)

**Q49.** `D2` `Trains: Bayes` A disease affects 0.5% of the population. The test never misses a case but returns a false positive 7% of the time. A random stranger tests positive. Probability they are sick?
**A.** **6.70%.** `P(D|+) = P(+|D)P(D)/[P(+|D)P(D) + P(+|Dᶜ)P(Dᶜ)] = (1 × 0.005)/[(1 × 0.005) + (0.07 × 0.995)] = 0.005/0.07465 = 0.06698`. Get there without algebra first: ~7.5% of all draws test positive but only 0.5% are actually sick, so 0.005/0.075 = 2/3 with the decimal moved = 6.67%. If prevalence were 0.05% the answer falls to **0.7096%**. [p.230 (217)]

**Q50.** `D2` `Trains: Bayes` A jar has 999 fair pennies and one two-headed penny. You draw one, flip it ten times, get ten heads. Probability it is the two-headed coin?
**A.** **1024/2023 ≈ ½.** `P(TH|10H) = (1 × 1/1000)/[(1 × 1/1000) + ((1/2)¹⁰ × 999/1000)]`. Intuition first: the prior on the trick coin is ~1/1000 and a fair coin gives ten heads with probability 2⁻¹⁰ = 1/1024 ≈ 1/1000, so the evidence leaves the two roughly equally likely. [p.224 (211)]

**Q51.** `D3` `Trains: Bayes` Monty Hall. You pick Door 3, the host (who knows, must open an empty door, and picks at random when he has a choice) opens Door 2. Switch?
**A.** **Yes — switching wins with probability 2/3.** One-line intuition: switching wins exactly when your original pick was one of the two empty doors, which is 2/3 by construction. Formally, `P(B₁|H₂) = P(H₂|B₁)P(B₁)/P(H₂)` with `P(H₂|B₁) = 1` (forced), `P(H₂|B₂) = 0`, `P(H₂|B₃) = ½` (free choice), so `P(H₂) = 1·⅓ + 0·⅓ + ½·⅓ = ½` and `P(B₁|H₂) = (1 × ⅓)/½ = 2/3`. Reading: seeing Door 2 empty is a *stronger signal* for Door 1 than for Door 3, because the host was forced in one case and free in the other. [p.219–221 (206–208)]

**Q52.** `D3` `Trains: Bayes` Same show, but a randomly chosen audience member who does **not** know where the prize is opens Door 2 and it happens to be empty. Switch?
**A.** Two readings. If the game is played repeatedly and an empty door is *always* revealed, the audience member must in fact know, so he is wearing the host's hat and the answer is the same — **always switch**. If it is a genuine one-off and an ignorant person just happened to hit an empty door, you cannot argue from repeated play (an ignorant revealer would show the prize a third of the time). He has blindly removed one door from the sample space and you are at **50/50 — indifferent**. [p.221 (208)]

**Q53.** `D2` `Trains: Bayes` "I have two children and one of them is a girl." P(two girls)? Now: a girl answers my door and you correctly infer she is my daughter. P(two girls)?
**A.** **1/3** in the first case (the sample space {GG, GB, BG, BB} loses only BB) and **1/2** in the second (having identified one specific child as a girl, the only randomness left is the other child's gender: {GG, GB}). Bayes isolates the single term that differs: `P(told G | B∩G) = 1` but `P(see G | B∩G) = ½`; everything else in the two derivations is identical. [p.241, 244 (228, 231)]

**Q54.** `D3` `Trains: Bayes / regression pitfalls` A machine makes coins whose head-probability P is drawn uniform on (0,1). You flip one coin once and get a head. What is the conditional distribution of P? What if instead you flip it 1,000 times and get 750 heads?
**A.** One head: `F_{P|H}(p) = ∫₀^p p'dp' / ∫₀¹ p'dp' = (p²/2)/(1/2) = p²`, so the posterior **pdf is 2p** — left-skewed with mean **2/3**, above the ½ prior mean. For 750/1000 the posterior cdf is nearly a **step function at 0.75**, but not exactly: the binomial's normal approximation has `μ(p) = Np` and `σ(p) = √(Np(1−p)) = 13.7` at p = 0.75, so the step is sloped over roughly **p = 0.715 to p = 0.785** — numerically F(0.715) = 0.0075 and F(0.785) = 0.9967. At N = 100,000 the same values are hit at p = 0.7466 and p = 0.7536. [p.225–227 (212–214)] ↔ Chen–Ankenman Ch. 3 makes the same classical-vs-Bayesian point for win rates.

**Q55.** `D2` `Trains: Bayes / expected value` Russian roulette, six chambers, **two contiguous** rounds, barrel spun, trigger pulled, click. Spin again or fire?
**A.** **Do not spin.** The first chamber was empty, so it was not Bullet #1, so the next chamber cannot be Bullet #2 either. Four chambers remain reachable — three empty and one holding Bullet #1 — giving a **1/4** chance of a bullet. Spinning resets you to the unconditional **2/6 = 1/3**. Contiguity is what makes conditioning pay. [p.224 (211)]

**Q56.** `D2` `Trains: Bayes / expected value` Two cards from a 52-card deck. P(both kings)?
**A.** `(4/52)(3/51) = 1/221 ≈ 0.45%`, roughly one chance in 200. Not `(4/52)²`: the events are **dependent**, so you use `P(A∩B) = P(A|B)P(B)`, not the independent product. Equivalently `C(4,2)/C(52,2)`. Crack labours the contrast with two coin tosses, where independence makes the conditional formula collapse to the plain product. [p.218 (205)]

---

## 9. Variance, compounding and geometric probability (4)

**Q57.** `D1` `Trains: variance / compounding` One lily pad doubles daily and covers the pond in 30 days. Start with eight identical pads instead. How long?
**A.** **27 days.** Eight pads have the area a single pad reaches after three days, so they *are* a three-day-old pad; 30 − 3 = 27. Not 30/8 = 3.75. Related: 27 pads of 1 sq ft each on a 6,000 sq ft pond need `N = log(6000/27)/log 2 ≈ 7.8 days` — in your head, 6000/27 ≈ 200, and 2⁷ = 128 < 200 < 256 = 2⁸, so eight days. Crack's aside on the interviewee's suggestion to use "3,000 days": any visible pad doubling daily covers the Earth within 100 days and blots out the universe well before 3,000 — "such is the power of compound growth." [p.87–88 (74–75)]

**Q58.** `D2` `Trains: variance / regression pitfalls` What is the standard deviation of (1, 2, 3, 4, 5)?
**A.** The question is not well posed and you should say so. If it is a **sample** from a data-generating process and you use no small-sample adjustment, `σ̂ = √(10/5) = √2 = 1.4142`; with the N − 1 adjustment, `√(10/4) = √2.5 = 1.5811`. If (1,2,3,4,5) is the **whole sample space** with equal probabilities, the population SD is `√2 ≈ 1.4142`. Footnote worth carrying: dividing by N − 1 gives an unbiased *variance* estimator, but **an unbiased variance estimator does not give an unbiased standard deviation estimator**. [p.223–224 (210–211)]

**Q59.** `D2` `Trains: variance / regression pitfalls` A poll of 1,000 people puts Candidate A at 60%. Margin of error?
**A.** About **±3%**. Fast route: the 95% interval is ≈ 2 standard errors, `SE = √(p(1−p)/N)`, and `p(1−p) ≈ 0.25` for any p near ½ (it is an inverted parabola, flat at 0.50 — at p = 0.60 it is 0.24), so `2√(0.25/N) = 1/√N = 1/√1000 ≈ 3%`. Exact: `SE = √(0.6 × 0.4/1000) = 0.01549`, so `0.60 ± 1.96 × 0.01549 = 0.60 ± 0.0304`. Keep `√1,000 ≈ 30`, `√10,000 = 100`, `√100,000 ≈ 300` and their reciprocals in your head. [p.228–229 (215–216)]

**Q60.** `D2` `Trains: expected value / variance` Break a stick at two random points. P(the pieces form a triangle)? Expected length of the longest piece?
**A.** `P = 1/4`. The condition is that no piece exceeds half the stick; in (x, y) coordinates all breakings fill the triangle {x ≥ 0, y ≥ 0, x + y ≤ 1} and the triangle-forming subset is {x ≤ ½, y ≤ ½, x + y ≥ ½}, one quarter of the area. General n-piece result: `P(n) = 1 − n/2^{n−1}` (so P(4) = ½, and P(n) → 1). Longest piece: `F_L(l) = (3l−1)²` for ⅓ ≤ l ≤ ½ and `1 − 3(1−l)²` for ½ ≤ l ≤ 1, pdf `6(3l−1)` and `6(1−l)`, giving **E(L) = 11/18**; **E(shortest) = 1/9** and **E(middle) = 5/18** (they must sum to 1). [p.237–243 (224–230)]

---

## 10. Betting, bet sizing and risk aversion (5) *(Kelly-adjacent; the book has no Kelly)*

**Q61.** `D1` `Trains: bet sizing / expected value` A bookie offers 10-to-1 on a four-match parlay. Take it?
**A.** **No.** With no special information each match is a coin flip and the four are independent, so `P(win) = (½)⁴ = 1/16` — the true odds are 15-to-1 against and you are being offered 10-to-1. At **25-to-1 it becomes attractive**. Only a risk-seeker takes the 10-to-1. [p.223 (210)]

**Q62.** `D2` `Trains: bet sizing / expected value` A five-section wheel pays $1 on four sections and $5 on the fifth. Cost $1.50 a spin. Play once? Play unlimited?
**A.** Expected payoff `= (4/5)($1) + (1/5)($5) = $1.80`, a $0.30 edge. **Unlimited plays: yes** — repeated play makes you effectively risk-neutral and you expect $0.30 a spin. **One play:** it turns on whether $0.30 of expected gain compensates for risking $0.50 (the $1.50 cost less the $1.00 worst payoff); at these amounts you probably take it, but "if the numbers were larger, say everything multiplied by one billion, and if your job is lost if you lose," you are far more risk-averse and your boss would not want the bet. This is the book's clearest statement that **the risk premium is a function of the size of the bet**. [p.222–223 (209–210)]

**Q63.** `D1` `Trains: bet sizing / variance` Game One: roll a die once, get $1m per pip. Game Two: roll a die a million times, get $1 per pip each time. You are risk-averse. Which?
**A.** **Game Two.** Identical expected payoff of $3.5m, far lower variance; by the Weak Law of Large Numbers the realised payoff in Game Two will be close to the expectation. [p.227 (214)]

**Q64.** `D2` `Trains: bet sizing / variance` A game pays A $3 if both show red, $1 if both show blue, and pays B $2 if the colours differ. Winnings come from outside. Is it better to be A or B?
**A.** With fifty-fifty play both have expected payoff **$1**, so decide on variance: `Var(B) = (2−1)²(½) + (0−1)²(½) = 1`; `Var(A) = (3−1)²(¼) + (1−1)²(¼) + (0−1)²(½) = 1.5`. **A risk-averse player prefers B** — same expected return, less risk. [p.225 (212)]

**Q65.** `D2` `Trains: expected value / variance` Two stocks, equal expected returns, σ₁ = 20%, σ₂ = 30%, ρ = 0.50. What weights minimise risk? Now redo it with **variances** of 10% and 40% and ρ = 0.50.
**A.** First case: `w* = (σ₂² − ρσ₁σ₂)/(σ₁² + σ₂² − 2ρσ₁σ₂) = (0.09 − 0.03)/(0.04 + 0.09 − 0.06) = 6/7 = 0.8571`, giving portfolio σ = **0.1964**. Second case is a trap: σ₁ = √0.10 = 0.3162, σ₂ = √0.40 = 0.6325, and `min(σ₁,σ₂)/max(σ₁,σ₂) = 0.50 = ρ` **exactly** — the knife-edge case, so **put everything into the lower-volatility asset** and accept σ = min(σ₁,σ₂). The five regimes: ρ = −1 → zero-risk portfolio at `w = σ₂/(σ₁+σ₂)`; `−1 < ρ < min/max` → interior solution, no shorting; `ρ = min/max` → all in the low-vol asset; `min/max < ρ < 1` → interior solution **requiring short sales**; ρ = 1 → short the high-vol asset, zero-risk portfolio. "The interviewer is trying to find out whether you know this result." [p.206–207 (193–194)]

---

## 11. Statistics and regression pitfalls (5)

**Q66.** `D1` `Trains: regression pitfalls` Corr(X,Y) = ρ. What is Corr(X+5, Y)? Corr(5X, Y)?
**A.** **ρ in both cases.** Write correlation as covariance over the product of standard deviations: adding a constant changes neither numerator nor denominator; multiplying X by five multiplies both by five. [p.213 (200)]

**Q67.** `D2` `Trains: regression pitfalls / variance` Describe GARCH(1,1) qualitatively, then write it down.
**A.** Stock return variance is not constant through time and high-volatility periods follow high-volatility periods; GARCH captures that clustering. Ignoring it — as plain OLS does — gives faulty inference on α and β, and mis-reads changing variance as non-normality. On a market model: `r_it = α_i + β_i r_mt + u_it`; `u_it | F_{i,t−1} ~ N(0, h_it)`; `h_it = ω_i + δ_i u²_{i,t−1} + γ_i h_{i,t−1}` ⟨recon; the third line's coefficients are OCR-degraded⟩. `F_{i,t−1}` is the information set containing `u_{i,t−1}`, `h_{i,t−1}` and all past returns. There is **no closed form** for the estimates: run OLS for starting values, then maximise the likelihood numerically. Conditional normality is not actually required (Bollerslev [1987]); dropping `h_{i,t−1}` gives ARCH(1). [p.201–202 (188–189)]

**Q68.** `D2` `Trains: regression pitfalls` You plot average returns against estimated betas and the empirical security market line sits *wholly above* the theoretical one, steeper at first and then parallel. What does that mean?
**A.** Stocks are under-priced relative to the CAPM. Two candidate causes: one risk factor but a higher price per unit of beta risk than the CAPM says; or **more than one priced risk factor**. Crack's preferred answer is the second: beta is probably priced but the CAPM does not capture every priced factor. The important caveat is that **neither plot is easy to obtain empirically**, because there is a very tight mathematical relationship between betas and returns (Roll's critique) — you would need the market proxy to be mean-variance inefficient. Ferguson and Shockley (2003): using an equity-only proxy for the world market portfolio creates errors-in-variables in beta, which is why leverage-related variables "explain" returns — many empirical anomalies are consistent with a single-beta CAPM after all. [p.193–194 (180–181)]

**Q69.** `D1` `Trains: regression pitfalls / Bayes` I toss a coin 100 times and get 100 heads. P(next toss is a head)?
**A.** Essentially **one** — you must conclude the coin is not fair. The point is that the model ("fair coin") is the thing the data rejects, not something to condition on. Crack's classroom version: he swaps fair dice for loaded ones and, even at odds of a million to one against, some students keep insisting the dice are fair. [p.250 (237)]

**Q70.** `D2` `Trains: expected value / regression pitfalls` You toss five coins, I toss four. You win if you get strictly more heads. P(you win)?
**A.** **1/2**, with no calculation. Re-frame: we each toss four coins; if you have strictly more you win, if I have strictly more I win, and if we tie your fifth coin decides. Both stages are perfectly symmetric. The long route (the 5×6 joint binomial table) gives the same answer purely by symmetry of the two marginals at p = ½ — cut out the winning cells, rotate them 180°, and they exactly tile the losing cells. [p.209–210 (196–197)]

---

## 12. Market mechanics — rates, futures, swaps, mortgages, microstructure (8)

**Q71.** `D2` `Trains: market mechanics` A six-month Eurodollar **future** at 5% and a six-month Eurodollar **forward** at 5%, both on three-month LIBOR. Which do you prefer, is there a mis-pricing, and which do you go long?
**A.** Contract value marked daily is `$10,000 × [100 − δ/4]` with δ in percentage points (5% → δ = 5.0, not 0.05) ⟨recon from the $1m face convention⟩. Three-month LIBOR typically runs ~40–50 bps above three-month T-bills, so the contract value is highly *negatively* correlated with US rates. Long the future: rates rise → the contract loses and you finance the loss at high rates; rates fall → you gain and reinvest at low rates. Both legs hurt. The forward has no daily cash flows, so **prefer the forward**; equal quotes therefore imply a **mis-pricing**, and you go **long the forward, short the future**. (If the underlying were positively correlated with rates the ranking reverses.) Ted spread reference points: **45.9 bps on 15 June 2009**; **465 bps on 10 October 2008** during the credit crisis, with 3M USD LIBOR at 4.82% and 3M T-bills at 24 bps. [p.151–152 (138–139)]

**Q72.** `D2` `Trains: market mechanics / Greeks` You are long mortgage-backs and expect a bond rally. Do you want positive or negative convexity?
**A.** **Positive.** Positive convexity gives a steeper downward-sloping value-vs-rates curve and therefore a larger gain when rates fall. MBS holders are **short** the borrowers' prepayment call, so as rates fall toward the coupon rate the call dominates and the security acquires **negative convexity** — "compression to par." Caveats: this assumes a *parallel* shift; under a steepening or flattening whether extra convexity helps depends on the twist and on the bonds. Reference size: US MBS outstanding ≈ **$8.9 trillion** as of Q1 2012. Related exposures: prepayment risk (repaid when rates are low, the worst time to reinvest) and extension risk (repaid slowly when rates are high, the best time). [p.152–153 (139–140)]

**Q73.** `D2` `Trains: market mechanics` A top-rated issuer prices its own par bond off the **swap curve** instead of the corporate zero curve. Does it get par, more, or less?
**A.** **Above par.** Default on a swap requires *both* that the counterparty be distressed *and* that the swap have positive value to the non-defaulting side, whereas default on a bond requires only distress — the joint probability is smaller, so swap default risk is lower and the swap curve bootstraps **below** the corporate zero curve at every maturity. Discounting a coupon stream that was set to price at par on the higher curve, using the lower curve, gives a price above par. (Settlement mechanics also place swap default risk *above* Eurodollar futures, which have a triple-A clearing house, and *below* bonds; >65% of plain-vanilla derivatives are collateralised and ≥74% mark to market at least daily.) [p.175–176 (162–163)]

**Q74.** `D1` `Trains: market mechanics` Party A pays LIBOR L to B; B pays 24% − 2L to A. Simplify.
**A.** Subtract L from both legs: B is effectively paying `24% − 3L`, which is **three times (8% − L)**. The deal is **three plain vanilla swaps of LIBOR for 8% fixed**, A paying floating and B paying fixed. [p.171 (158)]

**Q75.** `D2` `Trains: market mechanics / expected value` Twenty traders trade 100 stocks among themselves. The SEC announces that one of them — unidentified — has been trading on inside information. What happens to volume?
**A.** It **falls**. Nobody wants to trade against a better-informed counterparty (Glosten–Milgrom [1985]), and since the insider is not identified *any* trade could be the losing one. Equivalently, traders widen bid-ask spreads to recoup expected adverse-selection losses, and wider spreads mean lower liquidity and lower volume. [p.206 (193)]

**Q76.** `D2` `Trains: market mechanics / variance` Five-year spot 10%, ten-year spot 15%. Implied forward from year 5 to year 10? And why must the exact answer exceed 20%?
**A.** ≈ **20%** by first-order averaging (the unknown must be as far above 15% as 10% is below it); exactly `[1.15¹⁰/1.10⁵]^{1/5} − 1 = **20.227%**`. It must exceed 20% because interest-on-interest compounds better at a constant average rate than at two different rates: `((R₁+R₂)/2)² − R₁R₂ = ¼(R₁ − R₂)² > 0`, so the "plug" rate has to be pushed above the simple-average value to avoid arbitrage. This is the AM ≥ GM ≥ HM inequality; the approximation is exact only for continuously compounded rates. A second instance: one-year 7.15%, two-year 7.60% → forward ≈ **8.05%**, exactly **8.052%**. [p.191–192 (178–179), p.194 (181), p.204–205 (191–192)]

**Q77.** `D3` `Trains: market mechanics / variance` Define duration and convexity, then estimate the price change of a 20-year 7%-annual-coupon $1,000 bond when a flat 10% curve moves ±1%.
**A.** Macaulay duration is the present-value-weighted average time to the bond's cash flows; convexity is the second-order sensitivity. The Taylor expansion is `ΔP/P ≈ −(Δr/(1+r))·D + ((Δr)²/2)·C`, where the multiplier `D/(1+r)` is **modified duration**. Here `P = $744.59`, `D = 10.0018` years, `C = 130.04676`. For Δr = +0.01: `ΔP ≈ −$67.69 + $4.84 = −$62.85` → **$681.74** against an exact **$681.47** (27 cents high; it would have been ~$5 out without the convexity term). For Δr = −0.01: `ΔP ≈ +$67.69 + $4.84 = +$72.53` → **$817.12** against an exact **$817.43**. Two myths to kill: the slope of the price-yield curve is `−DP/(1+r)`, **not** duration, and its curvature is driven almost entirely by **changing price, not changing duration** (a ten-year zero has duration 10 at every yield yet its curve is convex); and "always pay for convexity" only holds under parallel shifts — under a steepening, extra convexity will probably hurt you. [p.196–201 (183–188)]

**Q78.** `D2` `Trains: market mechanics` You expect the yield curve to steepen. What bond position?
**A.** A **zero-net-investment, zero-duration** position: short long-term debt, long short-term debt, **matching both the duration and the price** of the two legs (use very low-coupon short paper and very high-coupon long paper to get there). Your horizon is short and you want to be insensitive to a parallel shift but positively exposed to the steepening. Crack's analogy: like a zero-net-investment equity portfolio that has no well-defined beta but is still market-neutral, this has no well-defined duration but is still insensitive to parallel shifts. Traders credit the strategy to the Salomon bond-arb group; "profits may be slim" now. [p.195 (182)]

---

## 13. Two method drills (2)

**Q79.** `D2` `Trains: expected value` 100,000 couples each keep having children until the first boy. How does the proportion of male children evolve?
**A.** It stays at **50%** forever, and no calculation is needed: at every stage an equal number of male and female babies is expected. Year 1: 50,000 boys and 50,000 girls. Year 2: the 50,000 sonless families add 25,000 and 25,000. And so on. The trap is reasoning that large families are girl-heavy, therefore there are more girls — but there are not many large families (average family size is 2). **A stopping rule cannot change the sex ratio.** [p.74–75 (61–62)]

**Q80.** `D2` `Trains: expected value / bet sizing` N guests get their room keys handed back at random. P(at least one guest gets their own room)?
**A.** **≈ 63%**, i.e. `1 − e^{−1}`. Fast route: for very large N each guest is effectively "first in line", so each has probability 1/N of a match, and `P(no match) ≈ (1 − 1/N)^N → e^{−1}`. Formal route: inclusion-exclusion with `P(A_{j₁} ∩ … ∩ A_{jₘ}) = (N−m)!/N!` gives `Σ_{m=1}^{N}(−1)^{m+1}/m! → 1 − e^{−1}`. Crack's guidance: guess about a half before doing anything. [p.94–96 (81–83)]

---

## Coverage and gaps
- **Distribution (80 items):** Greeks 10 · put-call parity and no-arbitrage 7 · Black-Scholes structure 9 · volatility scaling/estimation/smile 6 · mental-math pricing 5 · exotics 5 · expected value and optimal stopping 6 · Bayes 8 · variance/compounding/geometric probability 4 · betting and risk aversion 5 · statistics and regression pitfalls 5 · market mechanics 8 · method drills 2.
- **Not in this book at all:** Kelly sizing, risk of ruin, drawdown, backtest overfitting, multiplicity, execution, and market microstructure beyond Q75. Do not look for those here — see `chen-ankenman-mathematics-of-poker.md` Ch. 22–25 and the backtesting-and-validation shelf.
- **Read but deliberately excluded:** the pure-logic puzzles with no desk transfer (12-marble and 90-coin weighings, Towers of Hanoi, safe-cracking, the "condom question", mirror reflection, Liouville's theorem, Heron's formula, manhole covers); the interview-technique material ("ATQ", the "pickpocket answer"); very exotic pricing (power calls, product calls, out-in double barriers, Bachelier's arithmetic-BM formula in its general form); and every Chapter 5 soft question. The notes file records the ones worth knowing about even though they are not quizzed.
