# Advances in Financial Machine Learning — Marcos López de Prado (Wiley, 2018) — distilled notes [part 1 of 2]
Source: `/tmp/books/afml/part1.txt` (inventory #2, text layer "weak" — prose clean, display math garbled; formulas below reconstructed from the code snippets, per the author's own rule "in case of doubt, always follow the code" [p.44 (17)]) · pages covered: PDF 1–200 = printed i–173 = ch. 1–12 complete + ch. 13 through §13.5.1 step 2 (the assignment named ch. 1–10; ch. 11–13 fall inside the page range and are included) · distilled 2026-08-27 · every claim tagged [p.N] = PDF page index, printed page in parentheses (printed = PDF − 27).

## 0. What this book is for us
AFML is the methodological spine of `docs/SIGNAL_RESEARCH.md` §1 and every `research/S*/HYPOTHESIS.md`: it supplies the exact objects those files name — the triple-barrier label (S3 exit grid, S5/S6 outcomes), meta-labeling (S2-B, S4 router, any "should we take this fire?" question), uniqueness-weighted / sequential-bootstrap sampling (overlapping 10-bar outcomes across a 550-name universe), purged-and-embargoed CV (the SI grade model's R² 0.74 → 0.53 collapse under grouped CV is the leakage story of ch. 7), feature importance before any backtest (ch. 8), log-loss/F1 scoring for tuning (ch. 9), probability-to-size translation and limit-price ladders (ch. 10 vs the Ultra GTC ladder and the 2% rule), the seven sins and PBO (ch. 11 vs ATLAS §5 claimed statistics), and CPCV path distributions (ch. 12 vs our single-path train/validate/holdout design). It bears on the regime classifier (S4 is a meta-model), on the exit rules in REGIME_PLAYBOOK and ATLAS §4 (fixed ATR partials are barrier configurations), and on the 0DTE §7 tests (credit targets/stops are P&L-space barriers, ch. 13). It does **not** supply trading signals; the author is explicit that the book withholds strategies [p.34 (7)].

---

## Per chapter

### Ch. 1 — Financial Machine Learning as a Distinct Subject [p.30–47 (3–20)]
- **Thesis.** Financial ML is a discipline apart from standard ML because datasets are short, low signal-to-noise, non-IID and unrepeatable; off-the-shelf ML imported from academia or Silicon Valley "will lose money" [p.31 (4)]. The one failure mode behind failed quant projects is the "Sisyphus paradigm" (each PhD asked to produce a strategy in six months → false positives or crowded factor tilts) versus the "meta-strategy paradigm" of a research factory with specialised stations [p.31–32 (4–5)].
- **Key claims.**
  - Production chain: data curators → feature analysts → strategists → backtesters → deployment → portfolio oversight; feature analysts "collect and catalogue libraries of findings," they do not develop strategies [p.34 (7)]; backtest results "are communicated to management and not shared with anyone else" so they cannot feed back into research [p.35 (8)].
  - A strategy must name "the economic mechanism that causes an agent to lose money to us"; "features may be discovered by a black box, but the strategy is developed in a white box" [p.34 (7)].
  - Strategy lifecycle (cursus honorum): 1 embargo (run on data after the backtest end date), 2 paper trading on a live feed, 3 graduation (real position), 4 re-allocation (concave allocation over time), 5 decommission; run new versions in parallel with old [p.35–36 (8–9)].
  - Table 1.2 pitfalls → solutions: chronological sampling → volume clock (ch. 2); integer differentiation → fracdiff (ch. 5); fixed-time-horizon labels → triple barrier (ch. 3); learning side and size together → meta-labeling (ch. 3); non-IID weighting → uniqueness weighting/sequential bootstrap (ch. 4); CV leakage → purging/embargo (ch. 7, 9); walk-forward backtesting → CPCV (ch. 11–12); backtest overfitting → synthetic data + deflated Sharpe (ch. 10–16) [p.40 (13)].
  - "Overfitting is unethical … when done knowingly, outright scientific fraud"; the industry "only pays for out-of-sample returns" [p.39 (12)]. Backtest overfitting is finance's "P versus NP" [p.44 (17)].
  - Exercise 1.7 states the book's prior: a published strategy with backtested Sharpe > 2 at 95% confidence, reproducible on the authors' data, is "likely to be false" because of undisclosed trials [p.46 (19)].
- **Formulas / definitions.** None beyond definitions above.
- **Procedures.** The five-stage lifecycle [p.35–36 (8–9)].
- **Evidence quoted.** Anecdotal (author's two decades); Institutional Investor figures in exercises (17% of hedge-fund assets quant; $500B vs $386B a year earlier, June 2017) [p.46 (19)]. No out-of-sample evidence in this chapter.
- **Applicability.**
  - Research method (S1–S6): the "record every trial; backtest last" ethic is already `SIGNAL_RESEARCH.md` §1; the lifecycle maps to `QUANT_DESK_PROGRAM` desk → research → system → autonomous, and to S6's "paper protocol N ≥ 30 per rule … before size".
  - Playbook rules: the "economic mechanism" test should be a required line in every HYPOTHESIS.md §1 (S1 has it implicitly — vol-of-vol mispricing; S2/S4 do not).
  - Regime classifier: S4 is a strategist-station object built on feature-analyst findings (S1, S2); AFML says do not let backtest results (S3/S5 P&L) re-tune it — it counts trials, which S4 §7 already states.
- **Disagreements.** The Simpler ecosystem is a Sisyphus factory in AFML's terms: rules revised after seeing results (Big 3 target ×2.0 → "+2–3 ATR" → ×3.0, 2022→2024 [ATLAS §4 exit ladder]) with no trial count. AFML [p.39 (12), p.46 (19)] would classify ATLAS §5's "70%+ … very achievable" and the 27W/6L record as selection-biased until a trial ledger exists.
- **Eval questions.** → `evals/afml-part1.md` Q1.1–1.5.

---

### Ch. 2 — Financial Data Structures [p.50–69 (23–42)]
- **Thesis.** Do not consume someone else's processed dataset; build bars as a subordinated process of activity (tick/volume/dollar, or information-driven imbalance/runs bars), collapse multi-product series into a synthetic $1 "ETF", and sample training examples at events (CUSUM) rather than on the clock [p.50 (23), p.65 (38)].
- **Key claims.**
  - Fundamental data is indexed by vendors (Bloomberg) to the period end, "often by 1.5 months" before release; backfilled/reinstated values leak; "a substantial number of findings in those papers cannot be reproduced" once aligned [p.50–51 (23–24)].
  - Time bars "should be avoided": markets do not process information at constant intervals (open hour ≫ noon), so time bars oversample quiet periods and undersample active ones; time-sampled returns show serial correlation, heteroscedasticity, non-normality — "GARCH models were developed, in part, to deal with the heteroscedasticity associated with incorrect sampling" [p.53 (26)].
  - Tick bars → closer to IID Gaussian (Mandelbrot & Taylor 1967; Ané & Geman 2000); beware auction prints counted as one tick [p.54 (27)]. Volume bars better still (Clark 1973) [p.54 (27)]. Dollar bars most stable in bars/day across years and robust to buybacks/issuance (Figure 2.1) [p.55 (28)].
  - The CUSUM filter "will require a full run of length h" to fire, so "multiple events are not triggered by gRaw hovering around a threshold level, which is a flaw suffered by popular market signals such as Bollinger bands" [p.67 (40)].
  - Rolled futures prices can go negative (Cotton #2, Natural Gas in contango sell-offs); use rolled prices for PnL, raw prices for sizing/capital [p.64 (37)].
- **Formulas / definitions.**
  - Tick rule: b_t = b_{t−1} if Δp_t = 0, else |Δp_t|/Δp_t ∈ {−1, 1}; b_0 = b_T of the prior bar [p.56 (29)].
  - Tick imbalance bar: θ_T = Σ_{t=1..T} b_t; E_0[θ_T] = E_0[T](2P[b_t=1] − 1); T* = argmin_T {|θ_T| ≥ E_0[T]·|2P[b_t=1] − 1|}; E_0[T] and (2P−1) estimated as EWMAs of prior bars' T and b_t [p.56–57 (29–30)].
  - Volume/dollar imbalance bar: θ_T = Σ b_t v_t; E_0[θ_T] = E_0[T](2v⁺ − E_0[v_t]) with v⁺ = P[b_t=1]E_0[v_t|b_t=1]; T* = argmin_T {|θ_T| ≥ E_0[T]|2v⁺ − E_0[v_t]|} [p.57 (30)].
  - Tick runs bar: θ_T = max{Σ_{b_t=1} b_t, −Σ_{b_t=−1} b_t}; E_0[θ_T] = E_0[T]·max{P[b_t=1], 1 − P[b_t=1]} (runs counted without offsetting, "sequence breaks" allowed) [p.58 (31)]. Volume/dollar runs bars: θ_T = max{Σ_{b_t=1} b_t v_t, −Σ_{b_t=−1} b_t v_t}; E_0[θ_T] = E_0[T]·max{P[b_t=1]E_0[v_t|b_t=1], (1−P[b_t=1])E_0[v_t|b_t=−1]} [p.59 (32)].
  - ETF trick ($1 basket value K_t; o, p = raw open/close; φ = USD per point; d = carry/dividend; ω = allocation vector rebalanced on bars B): h_{i,t} = ω_{i,t}K_t / (o_{i,t+1} φ_{i,t} Σ_i|ω_{i,t}|) if t ∈ B, else h_{i,t−1}; δ_{i,t} = p_{i,t} − o_{i,t} if (t−1) ∈ B, else Δp_{i,t}; K_t = K_{t−1} + Σ_i h_{i,t−1} φ_{i,t}(δ_{i,t} + d_{i,t}), K_0 = 1. Rebalance cost c_t = Σ_i(|h_{i,t−1}|p_{i,t} + |h_{i,t}|o_{i,t+1}) φ_{i,t} τ_i for t ∈ B (charge as a negative dividend, never embed in K); spread cost c̃_t = Σ_i |h_{i,t−1}| p_{i,t} φ_{i,t} τ_i; tradeable units v_t = min_i{v_{i,t}/|h_{i,t−1}|} [p.60–61 (33–34)].
  - PCA weights: VW = WΛ (eigenvalues descending); risk of component n R_n = [W′ω]_n² Λ_{n,n} σ⁻²; for a target risk distribution R, β_n = σ√(R_n/Λ_{n,n}), ω = Wβ [p.62 (35)].
  - Symmetric CUSUM: S⁺_t = max{0, S⁺_{t−1} + y_t − E_{t−1}[y_t]}, S⁻_t = min{0, S⁻_{t−1} + y_t − E_{t−1}[y_t]}, S_0 = 0; event when S⁺_t > h or S⁻_t < −h, then reset to 0; implementation uses E_{t−1}[y_t] = y_{t−1} [p.66 (39)].
- **Procedures / pseudocode.**
  - `pcaWeights(cov, riskDist=None, riskTarget=1)`: eigh(cov); sort descending; if riskDist None → all risk on the smallest-eigenvalue component; loads = riskTarget·√(riskDist/eVal); w = eVec·loads [p.63 (36)].
  - `rollGaps(series, matchEnd=True)`: rollDates = first bar of each new contract; gap at each roll = open(new contract, roll bar) − close(old contract, bar before roll); gaps = cumsum; if matchEnd subtract last gap (backward roll so the end matches raw); rolled = raw − gaps [p.64 (37)]. Non-negative version: returns r = Δrolled_close / raw_close_{t−1}; rPrices = cumprod(1 + r) [p.64 (37)].
  - `getTEvents(gRaw, h)`: diff = gRaw.diff(); loop: sPos = max(0, sPos + diff), sNeg = min(0, sNeg + diff); if sNeg < −h → reset sNeg, record event; elif sPos > h → reset sPos, record event [p.66 (39)].
- **Evidence quoted.** Figure 2.1 (E-mini S&P bars/day by method, no numbers in text) [p.55 (28)]; Figure 2.2 risk per PC (inverse-variance vs PCA portfolio) [p.62–63 (35–36)]. No out-of-sample tests.
- **Applicability.**
  - Indicator specs / S5: every Simpler indicator and the Timeframe Selector run on time bars, which AFML says to avoid; S5's "compensated-length caveat (7/4/2 bars per RTH day)" and "195m aggregation mismatch" are exactly the oversampling problem. For S5/S6 the 1-min Massive lake permits volume or dollar bars as a declared variant; do not add them silently (trial budget).
  - S1 event definition: the "one event per name per 20 days" rule is a crude anti-hover device; a CUSUM on the coil ratio (h = its rolling σ) is the AFML alternative and removes threshold hovering [p.67 (40)]. The TTM squeeze itself (BB inside KC) is a Bollinger-type hovering signal — expect flicker at the boundary (ATLAS §6 "intrabar drift of tier").
  - S6 / 0DTE: I:SPX and SPY are cash indices — no roll; if ES is ever used for the ORB/$TICK tests, apply `rollGaps` and size on raw prices.
  - Data hygiene: ORATS EOD 3:46 PM snapshot vs ToS 4:00 close, SpotGamma next-morning levels, `wksNextErn` revisions — the fundamental-data misalignment warning applies verbatim (S2/S4 "no revised OI, no 'current' vendor level").
- **Disagreements.** ATLAS §4 rules are all time-bar ("8–10 bars on any timeframe") — AFML [p.53 (26)] says statistical properties of such bars are poor; not a contradiction of a specific number, but any bars-count rule inherits time-bar heteroscedasticity. Minor book typo: runs-bar expectation printed as max{P[b_t=1], 1 − P[b_t=−1]} on [p.58 (31)] — should read 1 − P[b_t=1] (as in the preceding line).
- **Eval questions.** → Q2.1–2.5.

---

### Ch. 3 — Labeling [p.70–84 (43–57)]
- **Thesis.** The fixed-time-horizon label (sign of the h-bar return vs a constant threshold τ) is wrong for finance: constant τ ignores volatility, time bars are heteroscedastic, and it ignores the path — "every investment strategy has stop-loss limits … it is simply unrealistic to build a strategy that profits from positions that would have been stopped-out" [p.71 (44)]. Label instead by the first of three barriers touched (profit, stop, expiry), with widths in vol units; and when a primary model already gives the side, learn only size with **meta-labels** ∈ {0, 1} [p.72 (45), p.77–78 (50–51)].
- **Key claims.**
  - Fixed horizon: y_i = −1 if r < −τ, 0 if |r| ≤ τ, 1 if r > τ, r_{t_{i,0}, t_{i,0}+h} = p_{t_{i,0}+h}/p_{t_{i,0}} − 1; with τ = 1E−2 and bar vol ranging 1E−4 (night) to 1E−2 (open) "the large majority of labels will be 0" [p.70–71 (43–44)].
  - Triple barrier: upper touched first → 1; lower first → −1; vertical first → sign of return or 0 (author prefers sign) [p.72 (45)]; horizontal barriers "not necessarily symmetric"; path-dependent over [t_{i,0}, t_{i,0}+h]; t_{i,1} = first-touch time [p.72 (45)].
  - Barrier configurations [pt, sl, t1]: useful [1,1,1], [0,1,1], [1,1,0]; less realistic [0,0,1] (= fixed horizon), [1,0,1], [1,0,0] ("locked on a losing position for years"); illogical [0,1,0], [0,0,0] [p.73 (46)].
  - Learning side and size together requires symmetric barriers (side unknown → pt and sl indistinguishable) [p.75 (48)].
  - Meta-labeling: primary model gives side; secondary model learns P(take the bet); labels {0,1}; "no book or paper has so far discussed this common problem" [p.77 (50)]. Use it to raise F1: build a high-recall primary, then filter false positives [p.79–80 (52–53)]. Four further benefits: ML on top of a white box; overfitting limited because ML decides size not side; separate long/short models; "achieving high accuracy on small bets and low accuracy on large bets will ruin you" [p.80 (53)]. Works on any primary — econometric, technical rule, fundamental, or "forecasts generated by a human, solely based on his intuition," with features from market data to PM sleep/stress [p.81 (54)].
  - Drop labels with < minPct (default 5%) share unless only two classes remain; sklearn bug #8566 is another reason [p.81–82 (54–55)].
- **Formulas / definitions.** Daily vol target: σ_{t} = EWM-std (span0 = 100) of one-day returns close_t/close_{t−1 day} − 1, "reindexed to close" so intraday points get a daily σ [p.71 (44)]. Barrier widths: upper = ptSl[0]·trgt, lower = −ptSl[1]·trgt, in return units; 0 disables [p.72 (45)].
- **Procedures / pseudocode.**
  - `getDailyVol(close, span0=100)`: for each timestamp find the index of the bar one day earlier (searchsorted); daily return = close_t / close_{prev-day} − 1; return ewm(span=span0).std() [p.71 (44)].
  - `applyPtSlOnT1(close, events, ptSl, molecule)`: for each event (loc, t1): path = close[loc:t1]; ret = (path/close[loc] − 1)·side; out.sl = first index where ret < −ptSl[1]·trgt; out.pt = first index where ret > ptSl[0]·trgt [p.72–73 (45–46)].
  - `getEvents(close, tEvents, ptSl, trgt, minRet, numThreads, t1=False, side=None)`: trgt = trgt.loc[tEvents], keep trgt > minRet; if no t1 → NaT (no vertical barrier); if side is None → side = +1 and symmetric ptSl = [ptSl[0], ptSl[0]] else side from primary and ptSl[:2]; events = {t1, trgt, side}; run applyPtSlOnT1 in parallel; events.t1 = row-wise min of (sl, pt, t1) (pd.min ignores NaN); drop side if it was synthetic [p.75 (48), p.77–78 (50–51)]. (Book typo: Snippet 3.6 passes `close=inst['Close']`.)
  - Vertical barrier: t1 = index of the first bar at or after tEvent + numDays; drop those past the end [p.76 (49)].
  - `getBins(events, close)`: ret = close[t1]/close[t0] − 1 (prices bfilled onto the union of t0 and t1); if side present: ret *= side and bin = 1 if ret > 0 else 0; else bin = sign(ret) [p.76–78 (49–51)].
  - `dropLabels(events, minPct=.05)`: loop: value_counts(normalize); stop if min share > minPct or < 3 classes; else drop the rarest class [p.81 (54)].
  - Quantamental recipe: (1) primary forecasts → meta-labels (asymmetric barriers allowed); (2) refit on the same training set with meta-labels; (3) combine sides from model 1 with sizes from model 2 [p.80 (53)].
- **Evidence quoted.** None empirical; exercises specify ptSl = [1,1] symmetric with numDays = 1 (3.1), ptSl = [1,2] trend-following meta-labels (3.4), ptSl = [0,2] mean-reversion meta-labels (3.5) [p.82 (55)]. No out-of-sample.
- **Applicability.**
  - **S3 exit ladder** — this chapter is its formal language. Entry = first idealBull release bar close (the primary model). Each grid cell (T ∈ {1.0…4.0} ATR, S ∈ {0.5,1,1.5} ATR, N ∈ {5,10,20} bars) is a [1,1,1] configuration with trgt = ATR-14 in price terms (AFML uses EWM daily σ, span 100 — record both; ATR-14 is a Wilder mean of true range, not a σ). The taught ⅓@1.5 / ⅓@2.5 / rest-on-inflection scheme is not a single barrier: it is the sum of three labels [1.5,S,N], [2.5,S,N], and a non-price barrier (histogram inflection) — score it as a portfolio of three getBins outputs, and report the momentum-inflection exit as a separate barrier type that AFML does not cover. The "trailing multiplier M on ATR(9)" cell is a moving lower barrier — outside Snippet 3.2; implement as a path loop with a recomputed sl. S3's "no cell's CI excludes 0 → entry has no edge" is AFML's [0,1,1]/[1,1,1] check on the primary model's precision.
  - **S5**: "hit rate to 1.5/2.5 ATR with −1 ATR stop" = [1,1,?] — add the vertical barrier explicitly (bars-to-target has a median target of [5,10] so N = 10 or 20); label vertical-touch as sign of return (author's preference) and report the 0-variant.
  - **S1**: outcomes (a)/(b) are fixed-horizon variance labels, appropriate for a base-rate study (AFML allows [0,0,1] on volume/dollar bars); the directional test in S2-B "P(+1.5 ATR before −1 ATR)" is [1,1,1] with N = 10.
  - **S2-B, S4 (meta-labeling)**: "ideal fire fired, should we take it given gamma regime/wall distance/iv30d÷orFcst20d?" is exactly the meta-label problem — primary = the Ultra/Big 3/TM system giving side; secondary = classifier on the frozen features with label 1 iff the [1,1,1] return > 0. S4's router is a multi-primary meta-model; train it with F1 (ch. 9) not accuracy, and never let it learn side.
  - **S6**: 0DTE structures' targets (50%/200% of credit, 70% of width) and stops ($2 on a $10-wide) are barriers in P&L space, the ch. 13 π̄/π pair; the day-type gate is a meta-label on the structure's primary rule.
  - **Discretionary playbook**: §3.8 licenses meta-labeling the operator's own regime-playbook calls from the trade journal (features: morning-card inputs, time of day, sleep) — the cheapest "quantamental" step available.
- **Disagreements.**
  - Simpler stops are conditional, not distances: "Are the conditions that got me into this trade still true?" and "No hard stop distance" [simpler-spotgamma-course-notes §A stops, §gaps] — AFML [p.71 (44)] says labels/strategies without a stop barrier are unrealistic ([1,0,0], [1,0,1] "less realistic" [p.73 (46)]). S3 must impose S even when replicating the taught scheme.
  - Squeeze Stats Ultra measures "avg post-squeeze run (bars until first histogram inflection)" and unsigned "% move" with no stop [SG-notes §A stats tool; ATLAS §5 row "Stats Ultra"] — a no-stop, event-to-inflection label; AFML would call the 2.02%/7-bar SPX figures upper bounds on realisable moves.
  - Squeeze Intel's fixed 3.8%-below-close limit fills [ATLAS §6 last row] vs AFML's vol-scaled trgt: fixed % thresholds "aim too high when τ ≫ σ, too low when τ ≪ σ" [p.71 (44)].
- **Eval questions.** → Q3.1–3.5.

---

### Ch. 4 — Sample Weights [p.86–100 (59–73)]
- **Thesis.** Triple-barrier labels overlap in time (t_{i,1} > t_{j,0}), so they are not IID; restricting horizons to avoid overlap is "a terrible solution" [p.87 (60)]. Instead measure each label's uniqueness, sample by a sequential bootstrap that penalises overlap, weight by uniquely-attributed absolute log-return, decay old observations along cumulative uniqueness, and balance classes [p.87–99 (60–72)].
- **Key claims.**
  - Blood-tube analogy: tube 10 contains patients 1–10; "the spillage pattern is non-deterministic and unknown" [p.87 (60)].
  - Standard bootstrap draws (1 − e⁻¹) ≈ 2/3 unique items; with only K ≤ I non-overlapping outcomes the unique fraction is 1 − e^{−K/I} ≤ 1 − e⁻¹, so IID bootstrapping oversamples; in-bag observations become redundant and "very similar to out-of-bag observations," inflating OOB accuracy [p.89–90 (62–63)].
  - Three remedies: (1) drop overlaps (not advised — "extreme loss of information"); (2) set `max_samples = out['tW'].mean()` in BaggingClassifier (RF lacks this — bag many trees instead); (3) sequential bootstrap (best) [p.90 (63)].
  - Monte Carlo (numObs = 10, numBars = 100, maxH = 5, 1E6 iterations, ~6 h on 24 cores vs ~6 days serial): median average uniqueness 0.6 standard vs 0.7 sequential; ANOVA difference "vanishingly small probability" [p.94–95 (67–68)].
  - Weight labels by attributed |return|; drop "neutral" labels — a 0 is implied by a low-confidence ±1 prediction [p.96 (69)].
  - Time decay along cumulative uniqueness, not clock time, "because a chronological decay would reduce weights too fast in the presence of redundant observations" [p.97 (70)].
  - Class weights: default `class_weight='balanced'` (or `'balanced_subsample'` in bagging); rare-event example: flash crash of May 6, 2010; weights not summing to J act as regularisation; sklearn bug #4324 [p.98–99 (71–72)].
- **Formulas / definitions.**
  - Concurrency: 1_{t,i} = 1 iff [t_{i,0}, t_{i,1}] overlaps [t−1, t]; c_t = Σ_i 1_{t,i} [p.87 (60)].
  - Uniqueness: u_{t,i} = 1_{t,i}/c_t; average uniqueness ū_i = Σ_t u_{t,i} / Σ_t 1_{t,i} = reciprocal of the harmonic mean of c_t over the label's life [p.88 (61)].
  - Sequential bootstrap: δ^{(1)}_i = 1/I; given draws φ, u^{(2)}_{t,j} = 1_{t,j} / (1 + Σ_{k∈φ} 1_{t,k}); ū^{(2)}_j = its average over j's life; δ^{(2)}_j = ū^{(2)}_j / Σ_k ū^{(2)}_k; repeat I times [p.90–91 (63–64)].
  - Return-attribution weight: w̃_i = |Σ_{t=t_{i,0}}^{t_{i,1}} r_{t−1,t}/c_t| (log returns), w_i = w̃_i · I / Σ_j w̃_j so Σ w_i = I [p.96 (69)].
  - Time decay d[x] = max{0, a + bx} on x = cumulative ū ∈ [0, Σ_i ū_i]; d[Σū] = 1 ⇒ a = 1 − bΣū; for c ∈ [0,1]: d[0] = c ⇒ b = (1−c)/Σū; for c ∈ (−1,0): d[−cΣū] = 0 ⇒ b = 1/((c+1)Σū); c = 1 no decay, 0 < c < 1 linear to c, c = 0 linear to zero, c < 0 oldest fraction erased, c > 1 weights rise with age [p.97–98 (70–71)].
- **Procedures / pseudocode.**
  - `mpNumCoEvents(closeIdx, t1, molecule)`: fill open t1 with last bar; keep events ending ≥ molecule[0] and starting ≤ max t1 in molecule; count = 0 over bars; for each (tIn, tOut): count[tIn:tOut] += 1 [p.87–88 (60–61)].
  - `mpSampleTW(t1, numCoEvents, molecule)`: for each event: tW = mean(1/numCoEvents[tIn:tOut]) [p.89 (62)]. Note: tW uses future t1 but only on the training set — no leakage [p.89 (62)].
  - `getIndMatrix(barIx, t1)`: binary bars × events matrix, 1 over [t0, t1] [p.91 (64)]. `getAvgUniqueness(indM)`: c = row sums; u = indM/c; avgU = mean of u over u > 0 per column [p.92 (65)]. `seqBootstrap(indM, sLength)`: while len(phi) < sLength: for each candidate i compute avgU of column i given indM[phi + [i]]; prob = avgU/avgU.sum(); draw [p.92 (65)]. Worked example: labels on r_{0,3}, r_{2,4}, r_{4,6}; first draw = 2 → ū_1 = 5/6, ū_2 = 1/2, ū_3 = 1 → δ^{(2)} = {5/14, 3/14, 6/14} [p.92–93 (65–66)].
  - `mpSampleW(t1, numCoEvents, close, molecule)`: ret = log(close).diff(); w = |Σ ret[tIn:tOut]/numCoEvents[tIn:tOut]|; then w *= N/Σw [p.96 (69)].
  - `getTimeDecay(tW, clfLastW=1)`: clfW = cumsum of tW sorted by time; slope = (1 − clfLastW)/clfW[−1] if clfLastW ≥ 0 else 1/((clfLastW+1)clfW[−1]); const = 1 − slope·clfW[−1]; clfW = const + slope·clfW; clip at 0 [p.97 (70)].
- **Evidence quoted.** Figure 4.1 uniqueness histogram; Monte Carlo 0.6 vs 0.7 medians [p.95 (68)]; Figure 4.3 decay curves for c ∈ {1, .75, .5, 0, −.25, −.5} over 2006–2016 [p.98 (71)]. Synthetic only.
- **Applicability.**
  - Research method (all S*): every 10-bar outcome on a daily event table overlaps its neighbours; per name the S1 rule "one event per 20 days" makes ū_i ≈ 1 within a name, but **across names** events cluster (2008, 2020, OPEX weeks) and share the same index return — AFML's c_t must be computed on the stacked table (ch. 8 stacking) so a 2020-03 cluster of 200 fires does not count as 200 observations. S1's kill criterion "effect present only in 2008/2020" is this concern stated as a robustness check; the fix is uniqueness weights plus the 10-day block bootstrap already specified.
  - S3/S5: sequential bootstrap for CI construction on the exit grid (block bootstrap by holding period is the SIGNAL_RESEARCH default; either is acceptable, report which).
  - S4 classifier: if v1 is ML, use `class_weight='balanced_subsample'`, `max_samples = mean ū`, and time-decay with c ∈ [0.5, 1] declared in advance (each c is a trial).
  - Regime playbook: AFML's time decay along uniqueness is the principled version of "recent regime matters more".
- **Disagreements.** Simpler course statistics (Stats Ultra counts of 37 squeezes, 27 long) treat every fire as one independent observation; AFML [p.89 (62)] says overlapping fires on correlated names/timeframes are fractional observations — the Multi-Squeeze/Triple-Squeeze stacks (stock + sector + index in the same week) are near-duplicates, not confirmations, for inference purposes (they may still be a feature).
- **Eval questions.** → Q4.1–4.5.

---

### Ch. 5 — Fractionally Differentiated Features [p.102–117 (75–90)]
- **Thesis.** Returns (d = 1) are stationary but memory-less; prices (d = 0) have memory but are non-stationary; the minimum d that passes ADF preserves almost all memory. "Virtually all finance papers … have over-differentiated the series" [p.112 (85)].
- **Key claims.**
  - Stationarity is "necessary, non-sufficient" for ML; over-differentiation may be "one reason why the literature has been so biased in favor of the efficient markets hypothesis" [p.103 (76)].
  - Literature since Hosking [1981]: eight articles, nine authors [p.103 (76)].
  - E-mini S&P 500 log-prices (daily, ETF-trick rolled): ADF −0.3387 at d = 0, −46.9114 at d = 1; 95% critical value −2.8623; crosses near **d = 0.35** where correlation with the original series is still **0.995**; returns correlate 0.03 with prices [p.112 (85)].
  - Table 5.1 (87 liquid futures; 42 rows printed here, rest continue in part 2): all stationary at d < 0.6, "the great majority … at d < 0.3"; orange juice (JO1) and live cattle (LC1) need none [p.112–114 (85–87)].
  - Recipe: cumsum the feature (guarantees some differentiation is needed), compute FFD(d) for d ∈ [0,1], pick the minimum d with ADF p < 5%, use FFD(d) as the feature [p.115 (88)].
- **Formulas / definitions.** (1 − B)^d = Σ_{k≥0} C(d,k)(−B)^k = 1 − dB + d(d−1)/2! B² − d(d−1)(d−2)/3! B³ + …; X̃_t = Σ_k ω_k X_{t−k}; ω_0 = 1, ω_k = −ω_{k−1}(d − k + 1)/k; for d ∈ (0,1): −1 < ω_k < 0 ∀k > 0; ω_k → 0⁻ if int[d] even, 0⁺ if odd; for d > 1, ω_1 < −1 and ω_k > 0 for k ≥ 2 [p.104–107 (77–80)]. Expanding-window weight loss λ_l = Σ_{j=T−l}^{T} |ω_j| / Σ_{i=0}^{T−1} |ω_i|; drop the first l* points where λ > τ (e.g. τ = 0.01) [p.107 (80)]. FFD: keep ω_k for k ≤ l* where |ω_{l*}| ≥ τ > |ω_{l*+1}| (τ = 1E−5), constant window ⇒ no negative drift; result is "a driftless blend of level plus noise," non-Gaussian (skew, kurtosis) but stationary [p.109–110 (82–83)].
- **Procedures / pseudocode.** `getWeights(d, size)`: w = [1]; for k in 1..size−1: w.append(−w[−1]/k·(d−k+1)); reverse [p.106–107 (79–80)]. `fracDiff(series, d, thres=.01)`: weights for full length; skip = count of cumulative |w| share > thres; for iloc ≥ skip: value = w[−(iloc+1):]ᵀ · series[:loc] (ffill NaNs) [p.109 (82)]. `fracDiff_FFD(series, d, thres=1e−5)`: w = getWeights_FFD(d, thres) (weights truncated at |w| < thres); width = len(w) − 1; value_t = wᵀ · series[t−width : t] [p.110–111 (83–84)]. `plotMinFFD()`: for d in linspace(0,1,11): FFD on daily log close; corr with original; adfuller(maxlag=1, regression='c', autolag=None); record 5% critical value [p.112 (85)].
- **Evidence quoted.** Figure 5.3 (d = .4, τ = 1 vs 1E−2, expanding: strong negative drift), Figure 5.4 (FFD d = .4, τ = 1E−5, 1998–2014 ES 1E4-trade bars), Figure 5.5 and Table 5.1 as above. In-sample stationarity tests only.
- **Applicability.**
  - Research method: S1/S2 features are ratios (`orHv5d/orHv90d`, `orFcst20d/exErnIv30d`) or percentiles — already near-stationary; but level features on S4's morning card (`contango`, `ivPct1y`, VIX1D, GEX notional, Zero-Gamma distance in points) should be FFD-tested; record d* per feature in the HYPOTHESIS "features frozen" table.
  - Indicator specs: EMA stacks and Keltner distances are integer-differenced or level features by construction — AFML would test "distance to 21 EMA in ATR" at d ∈ [0,1] before using it in S4/S5 classifiers.
  - S5 velocity label ATR(5)/ATR(50) is a ratio — fine.
- **Disagreements.** None with KB sources; the Simpler material never states stationarity assumptions.
- **Eval questions.** → Q5.1–5.5.

---

### Ch. 6 — Ensemble Methods [p.120–129 (93–102)]
- **Thesis.** Bagging reduces variance only to the extent bagged estimators are decorrelated (ρ̄ < 1); redundant (non-IID) samples make ρ̄ ≈ 1 and inflate out-of-bag accuracy; in finance bagging beats boosting because overfitting, not underfitting, is the binding problem [p.121–128 (94–101)].
- **Key claims.**
  - Error = bias² + variance + noise (irreducible σ²_ε) [p.121–122 (94–95)].
  - Bagged variance V[(1/N)Σφ_i] = σ̄²(ρ̄ + (1−ρ̄)/N) → σ̄² as ρ̄ → 1; sequential bootstrap lowers ρ̄ [p.122 (95)].
  - Majority vote of N classifiers with accuracy p beats p if N > p(p − 1/k)⁻² and p > 1/k; bagging "cannot improve the accuracy of poor classifiers (p ≪ 1/k)" [p.123 (96)]. Snippet 6.1: N = 100, p = 1/3, k = 3 [p.123 (96)].
  - If each label spans t..t+100, "sample 1% of the observations per bagged estimator, but not more" [p.124 (97)]; use `StratifiedKFold(n_splits=k, shuffle=False)` and ignore OOB; prefer low k [p.124–125 (97–98)].
  - RF fixes: lower `max_features`; `min_weight_fraction_leaf` ≈ 5% so OOB converges to k-fold accuracy; BaggingClassifier over DecisionTree or over RF(n_estimators=1, bootstrap=False) with `max_samples = avgU`; replace bootstrap with sequential bootstrap; fit on PCA of features; `class_weight='balanced_subsample'` [p.125–126 (98–99)].
  - Boosting (AdaBoost): sequential, discards weak learners below threshold (50% binary), reweights misclassified, weighted-average forecast; reduces bias and variance "at the cost of greater risk of overfitting" [p.126–128 (99–101)]. Bagging for scalability: SVM with `max_iter` ≈ 1E5 or higher `tol` inside a bag [p.128 (101)].
- **Formulas / definitions.** P[X > N/k] = 1 − Σ_{i=0}^{⌊N/k⌋} C(N,i) p^i (1−p)^{N−i} [p.123 (96)]; σ̄² = N⁻¹Σσ_i²; ρ̄ = (σ̄²N(N−1))⁻¹Σ_{j≠i}σ_iσ_jρ_{i,j} [p.122 (95)].
- **Procedures.** Snippet 6.2 three RF set-ups: `RandomForestClassifier(n_estimators=1000, class_weight='balanced_subsample', criterion='entropy')`; `BaggingClassifier(DecisionTreeClassifier(criterion='entropy', max_features='auto', class_weight='balanced'), n_estimators=1000, max_samples=avgU)`; `BaggingClassifier(RandomForestClassifier(n_estimators=1, criterion='entropy', bootstrap=False, class_weight='balanced_subsample'), n_estimators=1000, max_samples=avgU, max_features=1.)` [p.126 (99)].
- **Evidence quoted.** Figures 6.1–6.2 (analytic curves, N ∈ [5,30], ρ̄ ∈ [0,1]) [p.122–124 (95–97)]. No market data.
- **Applicability.** S4 v1 / SI grade replication: bagged trees with `max_samples = mean ū`, no OOB reporting; the SI report's tree (depth 3, grouped-CV accuracy 0.59 vs majority 0.47 [SI-REPORT §(b)]) should be re-run bagged with uniqueness sampling before the grade is trusted. Any TrendSpider ML Quant Lab output (boosted, fixed R:R labels per SIGNAL_RESEARCH §2) is on the wrong side of AFML's bagging-vs-boosting call — idea screen only.
- **Disagreements.** None direct.
- **Eval questions.** → Q6.1–6.5.

---

### Ch. 7 — Cross-Validation in Finance [p.130–138 (103–111)]
- **Thesis.** k-fold CV fails in finance for two reasons: observations are not IID (leakage of overlapping labels between train and test), and the test set is reused during development (selection bias, deferred to ch. 11–13). Fix the first with **purging** (drop training labels concurrent with test labels) and **embargo** (drop training observations immediately after the test set) [p.131–134 (104–107)].
- **Key claims.**
  - "It is almost certain that those [published k-fold] results are wrong" [p.131 (104)]. Leakage: X_t ≈ X_{t+1} (serial correlation) and Y_t ≈ Y_{t+1} (overlapping labels) → a classifier trained on (X_t, Y_t) predicts Y_{t+1} "even if X is an irrelevant feature" [p.132 (105)]. Leakage needs (X_i,Y_i) ≈ (X_j,Y_j); X_i ≈ X_j alone is not leakage if the Y's are independent [p.132 (105)].
  - Two defences: drop training i whose Y_i uses information used by test Y_j; avoid overfitting (early stopping, bagging with max_samples = ū, sequential bootstrap) [p.132 (105)].
  - Overlap conditions (train i, test j): t_{j,0} ≤ t_{i,0} ≤ t_{j,1}; or t_{j,0} ≤ t_{i,1} ≤ t_{j,1}; or t_{i,0} ≤ t_{j,0} ≤ t_{j,1} ≤ t_{i,1} [p.133 (106)].
  - Diagnostic: under leakage "performance improves merely by increasing k → T"; after purging, performance rises with k up to some k* then flattens [p.133–134 (106–107)].
  - Embargo only after the test set (training labels ending before t_{j,0} are legitimate); implement as Y_j = f[[t_{j,0}, t_{j,1} + h]] before purging; "a small value h ≈ .01T often suffices," confirmed when performance stops improving with k [p.134 (107)].
  - Purge and embargo "whenever we produce a train/test split, whether it is for hyper-parameter fitting, backtesting, or performance evaluation" [p.136 (109)].
  - sklearn bugs: scoring functions unaware of `classes_` (#6231); `cross_val_score` passes weights to fit but not to log_loss (#9144) → use `cvScore` [p.137 (110)].
- **Procedures / pseudocode.**
  - `getTrainTimes(t1, testTimes)`: for each test interval (i, j): drop train rows starting in [i, j], ending in [i, j], or enveloping [i, j] [p.133 (106)]. Contiguous test set → pass a single (start, end) pair.
  - `getEmbargoTimes(times, pctEmbargo)`: step = int(len·pct); mbrg[t] = times[t + step] (last `step` bars map to the final time); build testTimes = Series(mbrg[dt1], index=[dt0]) then purge, then testTimes = t1.loc[dt0:dt1].index [p.135 (108)].
  - `PurgedKFold(n_splits=3, t1, pctEmbargo=0)`: requires X.index == t1.index; shuffle = False; mbrg = int(len·pctEmbargo); test blocks = np.array_split of the index; for each block (i, j): t0 = t1.index[i]; test = indices[i:j]; maxT1Idx = position of max t1 of test labels; left train = observations with t1 ≤ t0; right train = indices[maxT1Idx + mbrg:] if any; yield (train, test) [p.136 (109)].
  - `cvScore(clf, X, y, sample_weight, scoring, t1, cv, cvGen, pctEmbargo)`: for each purged split fit with train weights; score = −log_loss(y_test, predict_proba, sample_weight=test weights, labels=clf.classes_) or weighted accuracy [p.137–138 (110–111)].
- **Evidence quoted.** Figures 7.1–7.3 schematic only. Exercises ask for 10-fold with vs without shuffle, and purged with 1% embargo, expecting lower and "more realistic" scores [p.138 (111)].
- **Applicability.**
  - **All S1–S6 holdouts**: the train/validate/holdout splits must be purged at each boundary by the label length (10 or 20 bars) and embargoed. S1 embargo = 20 days on a ~3,800-day training block is 0.5% of T (< AFML's 1% ≈ 38 days) but ≥ 2× the label horizon — acceptable if purging is also done (it currently is not stated); write both into §8 of each HYPOTHESIS.
  - **Ticker-grouped CV is not enough**: SI's grouped-CV (R² 0.74 → 0.53) removes per-name leakage but not same-date cross-sectional leakage (all names share the day's index return); AFML's purge is by time. Use grouped-by-ticker **and** purged-by-date folds (PurgedKFold on the stacked table's dates).
  - **S4 classifier v0**: routing accuracy must be scored on purged folds; the "no-information baseline" and the "both halves" test are a 2-fold purged CV — declare the embargo (≥ 10 bars).
  - **S2-A proxy validation** is forward-only (no CV issue); S2-B/S3/S5 grids: each cell's CI from purged folds, not from in-sample bootstrap alone.
  - Repaint register (ATLAS §6): HTF leakage is a within-row leakage problem that CV cannot detect — fix in the event table first.
- **Disagreements.** Simpler/TrendSpider Strategy Tester and Squeeze Stats Ultra produce single-pass in-sample statistics with no held-out fold at all [ATLAS §7 rows "Squeeze Stats Ultra"; §5 flag T]; AFML [p.131 (104)] would not accept even a shuffled k-fold on them.
- **Eval questions.** → Q7.1–7.5.

---

### Ch. 8 — Feature Importance [p.140–155 (113–128)]
- **Thesis.** "Backtesting is not a research tool. Feature importance is." (Marcos' First Law) [p.141 (114)]. Repeating the data → model → backtest loop on the same data is a false-discovery machine: "It typically takes about 20 such iterations to discover a (false) investment strategy" at the 5% level [p.140 (113)]. Measure importance with MDI, MDA, SFI on purged CV, ideally on orthogonalised features and stacked across instruments.
- **Key claims.**
  - Substitution effects = ML multicollinearity; mitigate with PCA on raw features [p.141 (114)].
  - **MDI** (in-sample, tree-only): set `max_features=1` to avoid masking, replace 0 importances with NaN, importances sum to 1, dilutes substitutes (two identical features each get half), biased toward high-cardinality predictors (Strobl 2007; White & Liu 1994) [p.142 (115)].
  - **MDA** (out-of-sample permutation importance): any classifier; any score (F1 for meta-labeling); substitution makes two identical features both look irrelevant; can conclude all features are useless; CV must be purged/embargoed; negative importance = detrimental feature [p.143 (116)].
  - **SFI**: OOS score of each feature alone; no substitution; misses joint/hierarchical effects [p.144–145 (117–118)].
  - Orthogonal features: standardise Z = (X − μ)/σ, Z′ZW = WΛ, P = ZW; keep components explaining ≥ 95% of variance [p.145–146 (118–119)]. PCA ranks without labels, so agreement between PCA rank and MDI/MDA/SFI rank is "confirmatory evidence that the pattern … is not entirely overfit" — Pearson 0.8491 (p < 1E−150), hyperbolic-weighted Kendall's τ 0.8206 in Figure 8.1; Snippet 8.6 example τ = 0.8133 [p.147 (120)].
  - Parallelised (per-instrument λ_{i,j,k}, averaged) vs **stacked** features (all instruments in one (X, y), rolling-standardised); author prefers stacking "whenever a classifier can be fit on a set of instruments" [p.148 (121)].
  - Synthetic test (40 features: 10 informative, 10 redundant, 20 noise; 10,000 obs; bagged trees, 1,000 estimators, 10-fold purged): MDI ranks all informative/redundant above 1/40 except R_5; MDA likewise except R_6 with wider error bars (fix by 100 folds); SFI ranks I_6, I_2, I_9, I_1, I_3, R_5 below noise because of joint effects [p.152–154 (125–127)].
- **Procedures / pseudocode.**
  - `featImpMDI(fit, featNames)`: per-tree `feature_importances_`; replace 0 → NaN; mean and std/√n per feature; normalise mean to sum 1 [p.142–143 (115–116)].
  - `featImpMDA(clf, X, y, cv, sample_weight, t1, pctEmbargo, scoring)`: for each purged fold: fit; base score scr0 (weighted neg-log-loss or accuracy); for each column j: shuffle X_test[j] in place, rescore → scr1[j]; imp = (scr0 − scr1) / (−scr1) for log-loss or /(1 − scr1) for accuracy; mean, std/√folds; also return mean scr0 [p.143–144 (116–117)].
  - `auxFeatImpSFI(featNames, clf, trnsX, cont, scoring, cvGen)`: for each feature: cvScore on that single column; mean, std/√n [p.145 (118)].
  - `orthoFeats(dfX, varThres=.95)`: Z standardise; dot = ZᵀZ; eigh; sort desc; cumulative variance → dim; P = Z·eVec[:, :dim] [p.146 (119)].
  - `featImportance(...)`: DecisionTreeClassifier(entropy, max_features=1, class_weight='balanced', min_weight_fraction_leaf) inside BaggingClassifier(n_estimators=1000, max_features=1., max_samples, oob_score=True); dispatch MDI/MDA/SFI; return (imp, oob, oos) [p.150 (123)].
- **Evidence quoted.** Synthetic only (make_classification, random_state=0) [p.149 (122)].
- **Applicability.**
  - **Research method, all S***: run MDA (F1 for meta-label problems, neg-log-loss otherwise) on the frozen feature set with PurgedKFold **before** any strategy P&L; S1's "≤ 8 features with a prior sign" is the right size for MDA/SFI; publish the MDI/MDA/SFI table in RESULTS.md next to the base rates.
  - **Trial budget calibration**: AFML's "≈ 20 iterations to a 5% false positive" is the reason S1 (≤ 12), S2 (≤ 8) budgets are under 20 and why S3/S5 grids count as one trial; ATLAS §8's 25 hypotheses run as backtests would be one full false-discovery cycle.
  - **S1 kill test "cheap-only control matches the joint condition"** is a substitution-effect test — SFI on `orFcst20d/exErnIv30d` alone vs MDA with both is the formal version.
  - **Stacking**: S1–S5 event tables are stacked across the universe — matches AFML's preference; standardise ORATS features on rolling windows per name so X̃_i ~ X.
  - **PCA-vs-importance concordance** is a cheap overfit check for the S4 morning-card inputs (25 features): report weighted Kendall's τ.
  - Squeeze Intel: the reverse-engineered grade model (OLS R² 0.74; within-ticker Δ regression) is a feature-importance study in AFML's sense — repeat with MDA on purged folds before using `pc_vol`/`iv_hv` as S-features.
- **Disagreements.** ATLAS §8 (research agenda) and ATLAS §7 ("use Strategy Tester") frame hypotheses as backtests; AFML [p.141 (114), p.180 (153)] would insist each is first a feature-importance question ("is idealBull informative about the 10-bar label?") and only then a strategy. TrendSpider ML Quant Lab reports in-sample fits — AFML's "explanatory importance … every feature will have some importance" caveat [p.142 (115)].
- **Eval questions.** → Q8.1–8.5.

---

### Ch. 9 — Hyper-Parameter Tuning with Cross-Validation [p.156–164 (129–137)]
- **Thesis.** Tune inside PurgedKFold (grid or randomised search), score meta-labeling with F1 and everything else with negative log-loss, and sample non-negative parameters log-uniformly [p.156–162 (129–135)].
- **Key claims.**
  - `GridSearchCV` must receive `PurgedKFold` as cv or it "overfits the ML estimator to leaked information" [p.156 (129)].
  - Scoring: `'f1'` when labels are {0,1} (meta-labeling) because an all-negative classifier scores high accuracy/log-loss with zero recall and undefined precision; `'neg_log_loss'` otherwise; relabeling changes F1 but not accuracy/log-loss [p.157 (130)].
  - Randomised search bounds the computational budget and is robust to irrelevant parameters (Bergstra 2011, 2012) [p.158 (131)].
  - Log-uniform: x ~ logU(a,b) iff log x ~ U[log a, log b]; CDF F[x] = (log x − log a)/(log b − log a) on [a,b]; PDF 1/(x log(b/a)); base-invariant; tested with KS on [1E−3, 1E3], 10,000 draws [p.159–160 (132–133)].
  - Why log-loss: accuracy "accounts equally for an erroneous buy prediction with high probability and … with low probability"; "gains from good predictions with low confidence will not suffice to offset the losses from bad predictions with high confidence"; sample-weighted log-loss uses label (side), probability (size), and weight (return) — "the right ML performance metric for hyper-parameter tuning of financial applications" [p.161–162 (134–135)]. Exercise 9.6: if bets are sized equally, accuracy is the appropriate score [p.163 (136)].
- **Formulas / definitions.** L[Y,P] = −N⁻¹ Σ_{n=0}^{N−1} Σ_{k=0}^{K−1} y_{n,k} log p_{n,k}; Y a 1-of-K indicator matrix [p.161 (134)].
- **Procedures / pseudocode.** `clfHyperFit(feat, lbl, t1, pipe_clf, param_grid, cv=3, bagging=[0,None,1.], rndSearchIter=0, n_jobs=−1, pctEmbargo=0, **fit_params)`: scoring = f1 if set(lbl) == {0,1} else neg_log_loss; inner_cv = PurgedKFold(cv, t1, pctEmbargo); gs = GridSearchCV or RandomizedSearchCV(n_iter=rndSearchIter) with iid=False; best_estimator_; optionally wrap in BaggingClassifier(MyPipeline(gs.steps), n_estimators=bagging[0], max_samples=bagging[1], max_features=bagging[2]) and fit with sample_weight [p.157–159 (130–132)]. `MyPipeline.fit` forwards `sample_weight` as `<last_step>__sample_weight` [p.158 (131)]. `logUniform_gen(rv_continuous)._cdf = log(x/a)/log(b/a)` [p.160 (133)].
- **Evidence quoted.** Figure 9.1 (KS-uniform in log scale), Figure 9.2 (log loss vs probability for one hit + one miss at 50% accuracy) [p.160–162 (133–135)]. Synthetic.
- **Applicability.** S4 hurdle "routing accuracy ≥ 1.3 × baseline" is an accuracy metric; AFML prefers log-loss weighted by realised return — add it as the secondary metric (it is what a sized book would earn). S2-B/S3/S5 grids are hyper-parameter searches in AFML's sense (T, S, M, N); a randomised search over the same space is not a smaller trial count — the grid is one declared trial precisely because it is reported whole. ATR multipliers (2.4/2.9/3.4) and Keltner factors are positive scale parameters — log-uniform is the correct prior if ever sampled.
- **Disagreements.** ATLAS §5 "win rate" claims (70%+, 82%) are accuracy statements; AFML [p.161 (134)] says accuracy is not a realistic performance score once bets are sized — the Simpler "5% and bigger on exceptional setups" sizing makes the mismatch acute.
- **Eval questions.** → Q9.1–9.5.

---

### Ch. 10 — Bet Sizing [p.168–176 (141–149)]
- **Thesis.** Accuracy without sizing loses money; size from predicted probabilities (or signal concurrency), average concurrently active bets, discretise to avoid churn, and let size shrink as price approaches the forecast — which yields the order's limit price [p.168–174 (141–147)].
- **Key claims.**
  - Two strategies, same correct forecast (price 1 → .5 → 1.25): sizes [.5, 1, 0] earn +0.5; sizes [1, .5, 0] lose −.125 — "reserve some cash for the possibility that the trading signal strengthens before it weakens" [p.168 (141)].
  - Strategy-independent approaches: (a) fit a mixture of two Gaussians to c_t = c_{t,l} − c_{t,s} (concurrent long minus short bets, from the t1 object) and size m_t = (F[c_t] − F[0])/(1 − F[0]) for c_t ≥ 0, (F[c_t] − F[0])/F[0] for c_t < 0 (e.g. size 0.9 when only 10% probability of a stronger signal); (b) budgeting m_t = c_{t,l}/max_i{c_{i,l}} − c_{t,s}/max_i{c_{i,s}}; (c) meta-labeling probability [p.168–169 (141–142)].
  - From probabilities: H_0: p = 1/2; z = (p − 1/2)/√(p(1−p)) = (2p − 1)/(2√(p(1−p))); m = 2Z[z] − 1 ∈ [−1,1]. Multi-class one-vs-rest: p̃ = max_i p_i, z = (p̃ − 1/‖X‖)/√(p̃(1−p̃)) ≥ 0, m = x·(2Z[z] − 1) with side implied by label x [p.169–170 (142–143)].
  - Average active bets rather than overriding (excess turnover) [p.171 (144)]; discretise m* = round(m/d)·d, cap ±1 [p.172 (145)].
  - Dynamic size: q̂_{i,t} = int[m[ω, f_i − p_t]·Q], m[ω,x] = x/√(ω + x²); as p_t → f_i, q̂ → 0 "because the algorithm wants to realize the gains"; breakeven limit price p̄ = (1/|q̂ − q_t|) Σ_{j=|q_t + sgn(q̂−q_t)|}^{|q̂|} L[f_i, ω, j/Q], L[f, ω, m] = f − m√(ω/(1−m²)); calibrate ω = x²(m*⁻² − 1) from a chosen (x, m*) [p.173 (146)]. Worked numbers: m* = .95 at x = 10 → ω; Q = 100, f = 115, p = 100 → q̂ = 97 (95 if f = 110); limit price 112.3657 between price and forecast [p.173 (146)]. Power alternative m̃ = sgn(x)|x|^ω on x ∈ [−1,1], concave-to-convex for ω > 1 [p.174 (147)].
- **Procedures / pseudocode.** `getSignal(events, stepSize, prob, pred, numClasses, numThreads)`: signal0 = (prob − 1/numClasses)/√(prob(1−prob)); signal0 = pred·(2·norm.cdf(signal0) − 1); if 'side' in events: signal0 *= side (meta-labeling); join t1; avgActiveSignals; discreteSignal(stepSize) [p.170–171 (143–144)]. `mpAvgActiveSignals`: at each change point loc, active = issued ≤ loc and (loc < t1 or t1 NaT); out[loc] = mean(signal of active) else 0 [p.171 (144)]. `discreteSignal(signal0, stepSize)`: round(signal0/stepSize)·stepSize, clip to [−1,1] [p.172 (145)]. `betSize(w,x) = x(w + x²)^−.5`; `getTPos = int(betSize(w, f − mP)·maxPos)`; `invPrice(f,w,m) = f − m√(w/(1−m²))`; `limitPrice(tPos, pos, f, w, maxPos)`: sgn = ±1; lP = mean over j ∈ [|pos+sgn|, |tPos|] of invPrice(f, w, j/maxPos); `getW(x,m) = x²(m⁻² − 1)` [p.174 (147)].
- **Evidence quoted.** Figures 10.1–10.3 analytic; the numerical example above. No market data.
- **Applicability.**
  - **Playbook sizing** (REGIME_PLAYBOOK "risk per trade 2% default"; Simpler 5% "and bigger", Purdy's fixed-fraction ruin table): AFML sizes by confidence and concurrency, not a fixed fraction. Concrete translation: 2% = the m = 1 cap (Q); m from the S2-B/S4 meta-label probability; the multi-system book uses `avgActiveSignals` so three simultaneous fires (Ultra + Big 3 + TM on the same name) are one averaged bet, not three (ATLAS §4 "≤ 8 positions", "6 positions × 15%" become Q and d).
  - **Ultra GTC ladder** (6.20/5.15/4.10 + 3.00 flush [SG-notes §A]) is an ad-hoc version of §10.6's limit-price ladder; AFML derives the rungs from (f_i, ω, Q) — with f_i = the 1.5-ATR target and x in ATR, the ladder and the "add on the flush to −1.5 ATR" [SG-notes stops] both become q̂(p_t) — testable in S3 as a declared variant ("scale-in by divergence").
  - **S3**: partial exits ⅓/⅓ are the mirror of q̂ → 0 as p_t → f_i; the 2.5-ATR "stretch" is a second forecast f_i with lower probability — score the taught ladder against the sigmoid-derived exit path.
  - **S6**: 0DTE "1 contract per $10K, scale in thirds" is budgeting (b); HIRO ≥ +5B and Combo distance are concurrency-type signals — the mixture-of-Gaussians sizing (a) needs history the desk log will accumulate.
- **Disagreements.** Purdy's zero-RoR table [ATLAS §4 sizing; §5 "25 simulations, ±0.5% noise"] and "Kelly (40% at W=60%, R=2) ruins 25/25" are fixed-fraction results; AFML does not use Kelly here and sizes per signal. Both agree that "high accuracy on small bets and low accuracy on large bets will ruin you" [p.80 (53)]; they disagree on whether the fraction should vary with the forecast. Carter's "5% and bigger … 15–20% on exceptional setups" [ATLAS §4] is a discretionary m — AFML would require it to come from a calibrated probability and be discretised.
- **Eval questions.** → Q10.1–10.5.

---

### Ch. 11 — The Dangers of Backtesting [p.178–187 (151–160)]
- **Thesis.** A backtest is "a hypothetical, and by no means an experiment"; even a flawless one is probably a false discovery because experts run thousands; backtesting is a sanity check for discarding models, never a research tool (Second Law: "Backtesting while researching is like drinking and driving") [p.178–181 (151–154)].
- **Key claims.**
  - Seven sins (Luo et al., Deutsche Bank 2014): survivorship, look-ahead, storytelling, data mining/snooping, transaction costs, outliers, shorting [p.179 (152)]; plus non-standard performance computation, hidden risks, unrepresentative periods, ignoring stop-outs/margin calls and funding [p.179 (152)].
  - "The better you become at it, the more likely false discoveries will pop up" [p.180 (153)]. "The purpose of a backtest is to discard bad models, not to improve them … Never backtest until your model has been fully specified. If the backtest fails, start all over" [p.180 (153)].
  - Backtest overfitting = "selection bias on multiple backtests" [p.180 (153)]. Six recommendations: model whole universes not single securities ("if you find mistake X only on security Y … it is likely a false discovery"); bag; do not backtest until research is complete; **record every backtest** so PBO and the deflated Sharpe can be computed; simulate scenarios not history; if it fails, start from scratch [p.181 (154)].
  - Walk-forward "can be easily overfit … a single path of testing that can be repeated over and over until a false positive appears" [p.182 (155)].
  - CSCV/PBO (Bailey et al. 2017a): M is T×N of PnL columns for N trials; split rows into S equal submatrices; all C(S, S/2) combinations (S = 16 → printed "12,780"; C(16,8) = 12,870 — book arithmetic slip); for each c: train J (S/2 blocks), test J̄; n* = argmax_n R_n in-sample; ω̄_c = relative rank of R̄_{n*} OOS; λ_c = log(ω̄_c/(1−ω̄_c)); PBO = ∫_{−∞}^{0} f(λ)dλ [p.182–183 (155–156)]. Figure 11.1: SR_OOS = 0.87 − 0.75·SR_IS, adj R² 0.17, Prob[SR_OOS < 0] = 0.74; Figure 11.2: Prob overfit = 0.74 [p.184 (157)].
- **Procedures.** The CSCV seven steps above [p.183 (156)].
- **Evidence quoted.** Figures 11.1–11.2 (unspecified strategy-selection exercise) [p.184 (157)].
- **Applicability.** `SIGNAL_RESEARCH.md` §1 step 5 (trial ledger, DSR, BH-FDR) and `CEMETERY.md` are this chapter's rules; add PBO on the S3 and S5 grids (the grid's N cells are the N columns of M; S = 16 blocks of the 2010–2022 daily sample) — it answers "is the best cell's rank preserved OOS?" more directly than the DSR. Sin #2 look-ahead is the ATLAS §6 repaint register; sin #1 survivorship is the `delayed-tickers` history in SIGNAL_RESEARCH §3; sin #5 is the ORATS 75%/53% slippage bracket; sin #7 (borrow) matters for any short-side S2-B/S5 result. "Whole universes not single securities" argues against per-name conclusions in S1 splits.
- **Disagreements.** Every ATLAS §5 statistic flagged T or U is a single-path historical simulation with an unknown trial count; AFML's Figure 11.1 (Prob[SR_OOS < 0] = 0.74 for selected best strategies) is the base rate to attach to them until re-derived.
- **Eval questions.** → Q11.1–11.5.

---

### Ch. 12 — Backtesting through Cross-Validation [p.188–195 (161–168)]
- **Thesis.** Walk-forward (WF) tests one path, is biased by the historical sequence, and makes early decisions on little data; CV backtesting tests k scenarios on equal-size training sets; **combinatorial purged CV (CPCV)** generates φ paths and hence a distribution of Sharpe ratios, shrinking the variance that lets researchers select false maxima [p.188–194 (161–167)].
- **Key claims.**
  - WF advantages: historical interpretation; a filtration so no leakage if purged. Embargo is unnecessary in WF (training predates testing); a common WF leakage is t1.index in train while t1.values fall in test [p.188–189 (161–162)].
  - WF pitfalls: single scenario; "it is as easy to overfit a walk-forward backtest as to overfit a walk-backward backtest," and if WF were sound, walk-backward would systematically underperform — it does not; the 2007→2017 S&P example (trains market-neutral through 2009, then long-biased) [p.189 (162)]. With warm-up t_0 of T, half the decisions rest on an average of ¼T + ¾t_0 datapoints, i.e. a fraction ¾(t_0/T) + ¼ of the sample [p.189 (162)].
  - CV backtest: train on everything except the test period (e.g. train 2009–2017, test 2008 — "a strategy ignorant of 2008 subjected to 2008"); k scenarios, equal-size training sets, no warm-up; but a single path, no historical meaning, and leakage possible without purge/embargo [p.190 (163)].
  - CPCV: N groups without shuffling, k test groups per split; splits C(N, N−k) = Π_{i=0}^{k−1}(N−i)/k!; paths φ[N,k] = (k/N)·C(N, N−k) = Π_{i=1}^{k−1}(N−i)/(k−1)!; N = 6, k = 2 → 15 splits, 5 paths (Figures 12.1–12.2); training fraction θ = 1 − k/N; k = 1 → CV; k = 2 → N − 1 paths; rule of thumb N = φ + 1 with k = 2 [p.190–193 (163–166)].
  - Expected maximum of I IID normals: E[max] ≈ (1−γ)Z⁻¹[1 − 1/I] + γZ⁻¹[1 − 1/(I·e)] ≤ √(2 log I), γ ≈ 0.5772; on a martingale with SR noise σ[y_i], the best of I trials shows SR ≈ E[max]·σ[y_i] though the true SR is 0 — hence control I (FWER, FDR, PBO) [p.193 (166)].
  - CPCV variance of the mean SR over φ paths: σ²[μ_i] = φ⁻¹σ_i²(1 + (φ−1)ρ̄_i); φ⁻¹σ_i² ≤ σ²[μ_i] < σ_i²; with ρ̄ ≪ 1 the false-discovery probability becomes negligible; journals could demand CPCV with given (N, k) to defeat overfit submissions [p.193–194 (166–167)].
- **Procedures.** CPCV algorithm: (1) partition T into N groups, sizes ⌊T/N⌋ and the remainder; (2) enumerate C(N, N−k) splits; (3) purge (and embargo where test predates train) with PurgedKFold; (4) fit and forecast on each split; (5) assemble φ[N,k] paths and compute one SR per path → empirical SR distribution [p.192 (165)].
- **Evidence quoted.** Figures 12.1–12.2 (combinatorics only). No market data.
- **Applicability.**
  - **Holdout design (all S*)**: our train → validate → final-holdout is a WF with two steps; AFML's critique (single path, sequence-biased, ¼T + ¾t_0) applies. Keep the untouched final holdout (it is the "embargo" stage of the ch. 1 lifecycle), but replace the single validation pass on 2022–2024 with CPCV on 2007/2010–2024 (e.g. N = 11, k = 2 → 10 paths, θ = 0.82) so S1's "consistent sign in ≥ 70% of years" and S3's plateau become path distributions with a reported σ²[μ].
  - **S6**: 2024-06 → 2025-06 train / 2025-07 → 2026-06 validate is exactly the sequence-bias case (one vol regime then another); CPCV by month-groups (N = 12, k = 2 → 11 paths) plus purge by day.
  - **S2-A proxy validation** is forward-only by construction (no history) — WF is unavoidable there; say so.
  - **Trial accounting**: the E[max] ≤ √(2 log I) bound gives a quick sanity number: with I = 12 (S1 budget) the best null SR ≈ 1.6·σ[y]; with I = 25 (ATLAS §8) ≈ 1.9·σ[y].
- **Disagreements.** `SIGNAL_RESEARCH.md` §1 and `ZERO_DTE_PLAYBOOK` §7 (j) rely on "Pardo's walk-forward" as the validator; AFML [p.189 (162)] rates WF the weakest of the three paradigms. Not a contradiction of a number — a method preference to resolve when Pardo is ingested: use WF for the historical narrative, CPCV for inference.
- **Eval questions.** → Q12.1–12.5.

---

### Ch. 13 — Backtesting on Synthetic Data [p.196–200 (169–173)] — PARTIAL (continues in part 2)
- **Thesis (as far as read).** Trading rules — the exit corridor {π̄ profit-take, π stop-loss} on an existing position — are usually calibrated by historical simulation and therefore overfit; instead estimate the data-generating process (a discrete Ornstein-Uhlenbeck on prices) and derive the optimal trading rule (OTR) numerically, "without requiring a historical simulation" [p.196–199 (169–172)].
- **Key claims / definitions.** Trading rule R := {π, π̄} (Definition 1) [p.198 (171)]; brute-force calibration R* = argmax_{R∈Ω} SR_R, SR_R = E[π_{i,T_i}|R]/σ[π_{i,T_i}|R] (13.1) — "easy to overfit … targets a few outliers" [p.198 (171)]. Definition 2 (overfit rule): R* is overfit if E[SR_{OOS}(R*)] < Me_Ω[E[SR_{OOS}(R)]], the median of alternative rules OOS [p.198 (171)]. O-U: P_{i,t} = (1−φ)E_0[P_{i,T_i}] + φP_{i,t−1} + σε_{i,t}, ε ~ N(0,1), stationary iff φ ∈ (−1,1) (13.2); π_{i,t} = m_i(P_{i,t} − P_{i,0}) is Gaussian with mean m_i((1−φ)E_0[P_{i,T_i}]Σ_{j=0}^{t−1}φ^j − P_{i,0}) and variance m_i²σ²Σ_{j=0}^{t−1}φ^{2j} (13.4) [p.199 (172)]. Algorithm step 1: linearise P_{i,t} = E_0[P_{i,T_i}] + φ(P_{i,t−1} − E_0[P_{i,T_i}]) + ξ_t; OLS φ̂ = cov[Y,X]/cov[X,X], ξ̂ = Y − Z − φ̂X, σ̂ = √cov[ξ̂,ξ̂] (13.7); step 2: mesh π ∈ {−½σ, −σ, …, −10σ} × π̄ ∈ {½σ, σ, …, 10σ} = 20 × 20 rules [p.200 (173)]. Steps 3–5 and results are in part 2 (pp. 201+).
- **Applicability.** S3 is literally this chapter's problem: a fixed entry, an exit corridor (T, S) in ATR = σ units, and a "plateau vs best cell" hurdle. AFML's Definition 2 gives S3 a sharper decision rule — the taught 1.5/2.5 scheme is "not overfit" if its OOS SR is ≥ the median of the grid OOS; and the OTR route (fit φ, σ per event cluster, derive the optimal (π, π̄) analytically) is a zero-trial cross-check for the empirical surface. Read part 2 before running S3.
- **Eval questions.** → Q13.1–13.3.

---

## Cross-chapter synthesis (≤ 400 words)
AFML part 1 is one pipeline, and the KB's research files already trace it in outline: sample events (ch. 2 CUSUM) → label by first barrier touched in vol units (ch. 3) → weight by uniqueness and attributed return (ch. 4) → make features stationary without amnesia (ch. 5) → bag with uniqueness-sized samples (ch. 6) → evaluate on purged, embargoed folds (ch. 7) → learn what is informative before any P&L (ch. 8) → tune on F1/log-loss inside purged folds (ch. 9) → convert probability to size, average concurrent bets, discretise, ladder limit prices (ch. 10) → backtest last, record every trial, estimate PBO (ch. 11) → prefer path distributions (CPCV) to a single walk-forward (ch. 12) → for exit corridors, derive the rule from the process rather than the history (ch. 13).

Three ideas do the most work for this desk. First, **the triple barrier is the common currency** for every taught exit: the Ultra ⅓@1.5/⅓@2.5/inflection ladder, Big 3's ±2–3 ATR, the 0DTE 50%/200%-of-credit exits, and the ATR(9)×2.9 trail are all [pt, sl, t1] configurations, so S3, S5 and S6 can share one labelling function and one hurdle language (AFML's Definition 2: an exit rule is overfit if its OOS Sharpe is below the median of the alternatives). Second, **meta-labeling is the regime classifier**: the Simpler systems are primary models that supply side; SpotGamma/ORATS features decide take-or-pass; S2-B and S4 should be built and scored (F1, return-weighted log-loss) as secondary models, never allowed to learn side, and the same construction can be applied to the operator's discretionary journal. Third, **inference discipline is quantitative, not rhetorical**: ≈ 20 backtest iterations manufacture a 5% false positive; the best of I null trials shows SR ≈ √(2 log I)·σ; 74% of IS-selected strategies had negative OOS Sharpe in the author's example; leakage inflates any un-purged CV, including ticker-grouped CV that is not date-purged. These numbers justify the trial budgets, the block bootstrap, the ledger, and the demand that vendor statistics (ATLAS §5) be treated as hypotheses.

Where the book and the Simpler corpus diverge the divergence is methodological, not numeric: conditional stops vs required stop barriers; fixed-fraction sizing vs probability-derived sizing; win-rate claims vs log-loss; single-pass in-sample stats tools vs purged folds; walk-forward vs CPCV. None of the Simpler numbers (1.5/2.5 ATR, 2.9×, 8–10 bars, 70%) is contradicted by AFML — they are simply unmeasured, and AFML supplies the measuring instruments.

## Open questions / what the book does not settle
- The vertical-barrier length h and the barrier multiples ptSl are hyper-parameters with no guidance beyond examples (1 day, 5 days; [1,1], [1,2], [0,2]) — S3's N ∈ {5,10,20} remains a declared grid.
- Uniqueness and concurrency are defined per instrument; how to count cross-sectional concurrency (200 names firing in the same week) is only implied by "features stacking" (ch. 8) — our stacked event table needs an explicit rule (concurrency by date across names).
- Embargo size: "h ≈ 0.01T often suffices" is a heuristic tested by watching performance vs k; no rule for label horizons much longer than 1% of T.
- The book's ATR-vs-σ question: barriers are in EWM-σ units; Simpler uses Wilder ATR — the conversion factor for a given name/timeframe is empirical.
- Ch. 10 sizing assumes calibrated probabilities from the meta-model; calibration itself is not covered here.
- Whether CPCV paths are "uncorrelated enough" (ρ̄_i) on daily equity data with 10-bar labels is asserted, not measured; we must report ρ̄ across paths.
- Ch. 13's OTR results (steps 3–5, Tables and cases with zero/positive/negative long-run equilibrium) and ch. 14 (DSR, PSR) are in part 2 — S3's hurdle should not be finalised until they are distilled.
- The book is silent on options-specific labels (P&L-space barriers with theta/vega drift) — S6's frozen-smile pricer error band (±6–7.6 pts) has no AFML analogue.
