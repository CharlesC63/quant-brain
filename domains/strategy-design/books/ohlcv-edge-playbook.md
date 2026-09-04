# *Finding Edge in OHLCV Data — A Quant Team Playbook* (operator's synthesized 4-page document, undated; "synthesized from five specialist briefings") — distilled notes
Source: `/tmp/books/ohlcv-playbook/pages.txt` (inventory tier 2 / #17; OCR of a 4-page PDF, no printed page numbers) · PDF pages 1–4 read in full · distilled 2026-09-03 · every claim tagged [p.N]. OCR reconstructions of garbled formulas are marked [OCR].

## 0. What this book is for us

The document is the operator's own summary of what "quants actually look" at in OHLCV, organized as five families (momentum/reversal, volatility/range, volume/flow, ML/regime, backtesting/costs) and a seven-step "unified stack" [p.1, 4]. It is not a source of evidence — it names ≈ 25 sources inline and quotes their numbers without samples, periods or standard errors, and the "~80 cited sources" and the underlying briefings ("quant1–quant5") that it says are "saved alongside this file" are not in the repo [p.4] — so every line below is a *claim* to be sorted against what the desk has measured. The exercise is worth doing because several of its claims are the premises of `docs/SIGNAL_RESEARCH.md` §2 (family A "the TTM Squeeze is a price-band proxy," family C flow cross-confirmation, family E intraday) and of `docs/REGIME_PLAYBOOK.md` rows 4a/6, and because the S1, S1b, S2 and S4 runs have now tested a handful of them directly. §2 transcribes the claims; §3 is the register (supported / contradicted / untested) against `research/S1-surface-compression/RESULTS.md`, `S1b-squeeze-fire/RESULTS.md`, `S2-gex-proxy-regime/RESULTS.md` and `S4-regime-classifier/RESULTS.md`; the Applicability and Disagreements blocks follow the template.

## 1. Transcription — every rule and claim, with page tags

### Core thesis [p.1]
- **Thesis.** "OHLCV is the most-watched dataset on the planet, so raw alpha generation from it is hard and decaying." The durable edge is (1) better transforms of the four prices and one volume number, (2) regime-conditioning and meta-labeling "to know when a weak signal works," (3) "brutal backtest/cost discipline so you only deploy what survives reality" [p.1].

### Family 1 — Momentum & mean reversion ("the return dimension") [p.1–2]
- C1.1 Time-series momentum: the sign of the trailing 12-month return predicts the next month "across 58 futures" (Moskowitz, Ooi & Pedersen 2012) [p.1].
- C1.2 "The alpha lives in the volatility scaling" w_t = (σ*/σ_t)·sign(r) [OCR: printed "w = (o*/o;) - sign(r)"], "not the sign itself — scaled monthly alpha 1.08 % vs 0.39 % unscaled (Alpha Architect)" [p.1].
- C1.3 "Optimal lookback is regime-dependent: shorter in stress, longer in calm (Baltas & Kosowski)" [p.1].
- C1.4 Cross-sectional momentum: 12-1 month ranking, skip the most recent month "to avoid reversal contamination," long–short deciles (Jegadeesh & Titman 1993) [p.1].
- C1.5 Residual/idiosyncratic momentum (rank on residuals from a 3-factor regression) "strips beta-loading, cuts crash risk, and survives where raw CSMOM has faded (Blitz, Huij & Martens 2011)" [p.1].
- C1.6 Momentum crashes: "the short leg becomes high-beta after drawdowns, embedding a short call on the market; crashes are partly forecastable from vol + past market return (Daniel & Moskowitz 2016)" [p.1].
- C1.7 Overnight/intraday split: r_cc = r_co + r_oc [OCR: "roc = rco + Toc"]; "~100 % of momentum profits accrue overnight (Lou, Polk & Skouras)" [p.1].
- C1.8 "Overnight-to-intraday reversal is ~5x stronger than close-to-close reversal but execution-limited at the open" [p.1].
- C1.9 "The overnight drift earns ~2.6 % annualized on S&P futures, concentrated 2–3 AM ET (NY Fed)" [p.1].
- C1.10 "First 30-min return predicts last 30-min return (β positive, t ~ 7.5 pooled, stronger on high-vol days) (Gao et al.)" [OCR: "B*positive"] [p.1].
- C1.11 "Returns and volume are U-shaped through the day" [p.1].
- C1.12 "Gap-fill rates: 77.8 % for gaps < 0.3×ATR, dropping to 8.2 % for gaps > 1.2×ATR — small gaps fade, large gaps trend (TradingStats NQ)" [p.1].
- C1.13 Internal Bar Strength IBS = (Close − Low)/(High − Low), "a within-bar mean-reversion classifier (buy < 0.2, sell > 0.8) (Alvarez); algebraically it's Stochastic %K / Williams %R" [p.1–2].
- C1.14 "Range expansion (TR > 1.5–2x ATR) flags breakout regimes; NR7/inside-bar contraction precedes expansion" [p.2].

### Family 2 — Volatility & range ("the most under-exploited dimension") [p.2]
- C2.1 "The four prices contain far more vol information than close-to-close uses" [p.2].
- C2.2 Efficiency hierarchy of range estimators (efficiency vs close-to-close / handles drift / handles overnight gaps): Parkinson 1980 ~5.2× / no / no; Garman–Klass 1980 ~7.4× / no / no; Rogers–Satchell 1991 ~6–7× / yes / no; Yang–Zhang 2000 up to 14× / yes / yes [p.2].
- C2.3 Yang–Zhang σ²_YZ = σ²_overnight + k·σ²_open-to-close + (1 − k)·σ²_RS [OCR: "63-7 =6G? ght + ké2,, + (1 — k)6%,,"; k unstated] "is the practical ceiling for daily bars — a 20-bar YZ window has roughly the informational content of a 140-bar CC window" [p.2].
- C2.4 Build daily RV proxies from YZ and model with HAR-RV (1d/5d/22d lags, near-unit-root persistence) (Corsi 2009) [p.2].
- C2.5 "The variance risk premium (IV − RV, structurally +3–5 vol pts on SPX) is your bridge to options: sell premium when HAR-forecast RV < IV and term structure is in contango; buy vol when RV > IV" [p.2].
- C2.6 "This gives you a daily VRP read from nothing but OHLCV + an options chain — no tick data" [p.2].
- C2.7 Microstructure from bars: Corwin–Schultz (1-day vs 2-day high–low) and Abdi–Ranaldo (close vs mid-range) effective-spread estimators; Amihud illiquidity = |return|/dollar-volume; "rising spread estimators + falling volume = microstructure stress → cut size" [p.2].
- C2.8 "ATR position sizing, Bollinger-inside-Keltner squeeze, NR7 compression into known catalysts (FOMC/earnings) = cheap long-gamma setups" [p.2].
- C2.9 Volatility targeting w_t = σ*/σ_t "lifts equity-momentum Sharpe ~0.2–0.3 by deleveraging into crashes" [p.2].

### Family 3 — Volume, liquidity & order-flow proxies ("the conviction dimension") [p.2–3]
- C3.1 "Volume is conviction weight, not direction. A breakout on 3x ADV ≠ one on 0.7x ADV" [OCR: "#" for ≠] [p.2].
- C3.2 Constructions: OBV divergence (price up, OBV down = distribution), Chaikin Money Flow, "VWAP-deviation mean reversion (works only when ADX < 20 — mandatory regime filter)," Relative Volume by same time-of-day bucket ("RVOL > 2 = 'in play'"), Money Flow Index [p.2].
- C3.3 Liquidity premium: Amihud ILLIQ; "illiquid-minus-liquid earns ~0.80 %/month but is capacity-constrained (~$50–200M)"; apply a dollar-volume floor; "capacity ≈ 5–10 % of ADV" [p.2].
- C3.4 Order flow without ticks: Lee–Ready tick rule "~72–77 % accuracy on bars"; Bulk Volume Classification (fractional buy/sell via Student-t CDF); "VPIN over 50 equal-dollar buckets as an adverse-selection regime filter — it flagged the 2010 Flash Crash 90 min early (Easley, López de Prado & O'Hara 2012)" [p.2–3].
- C3.5 Information bars (AFML): sample by dollars/volume/imbalance; "dollar bars produce near-Gaussian, more IID, more homoskedastic returns — superior inputs for ML; dollar imbalance bars detect informed flow (López de Prado 2018, Ch. 2). This is the single highest-leverage preprocessing change for an ML pipeline" [p.3].
- C3.6 "Dark-pool prints (> 0.5 % ADV at/above VWAP, clustering 3+ days) + an unusual options sweep in the same 48h window lifts directional accuracy from ~52 % to ~65–70 % on 5-day forward returns — exactly the Unusual Whales / flow cross-confirmation play" [p.3].

### Family 4 — ML, feature engineering & regime detection ("AFML core") [p.3]
- C4.1 "The edge here is alpha preservation, not alpha discovery" [p.3].
- C4.2 Fractional differentiation: find the minimal d* that passes ADF while keeping memory; "E-mini S&P stationary near d* ~ 0.35 with ~0.995 correlation to the price (vs ~0.03 for log-returns). Reflexive use of returns is systematic over-differencing (Hudson & Thames)" [p.3].
- C4.3 Event sampling: symmetric CUSUM filter "cuts training set 60–80 %, keeps the signal" [p.3].
- C4.4 Triple-barrier labeling + meta-labeling: "primary model calls direction; secondary ML model predicts P(primary is right) and that probability becomes the Kelly-style sizing multiplier. Improves precision at the cost of recall — the right trade for asymmetric options payoffs" [p.3].
- C4.5 Sample weights by average uniqueness "to kill redundancy from overlapping labels" [p.3].
- C4.6 Cross-validation that doesn't leak: Purged K-Fold with embargo, then Combinatorial Purged CV "to get a distribution of Sharpes, feeding the Deflated Sharpe Ratio and PBO" [p.3].
- C4.7 Regime detection: Gaussian HMM (temporal persistence), GMM (soft vol-regime probabilities), PELT/BOCPD change-points, SADF for bubbles/explosiveness; "feed regime posteriors as meta-features so the model learns 'this signal works in regime A, not B'" [p.3].
- C4.8 Feature importance: "cross MDI/MDA/SFT; trust only features ranking top-half on all three" [p.3].
- C4.9 "Realistic expectation: equity momentum gross Sharpe ~0.3–0.7 and decaying; intraday mean-reversion net 0.5–1.0 but capacity-constrained. Use the ML layer to filter and size, not to manufacture edge" [p.3].

### Family 5 — Backtesting rigor, costs & execution ("what kills paper edge") [p.3–4]
- C5.1 "Most OHLCV edges evaporate not in live trading but retroactively, once you fix the data" [p.3].
- C5.2 Data integrity: survivorship bias ("delisted tickers — can fabricate 1.5–3 %/yr"), look-ahead bias, "the close-print problem (you cannot fill at the close at backtest volume — use next open and still budget gap risk)," split/dividend adjustment errors, bad ticks [p.3].
- C5.3 Statistical validity: "With 1,000 noise trials, expected max Sharpe ≈ 3.26. Require Deflated Sharpe > 0.95 and PBO < 0.10 (Bailey & López de Prado). Count every trial including aborted ones. Legitimate edge is a parameter plateau, not a spike" [p.4].
- C5.4 Cost realism: square-root impact I = Y·σ·√(Q/V) [OCR: "I = Yo.,/Q/V"; Y a constant, σ daily vol, Q order size, V daily volume] — "doubling size raises impact ~2.83x, not 2x (Almgren–Chriss)" [p.4]. (Arithmetic note: per-share impact rises by √2 ≈ 1.41× when Q doubles; total cost Q·I rises by 2^{1.5} ≈ 2.83× — the document conflates the two.)
- C5.5 "High-turnover signals (short-term reversal, gap) die after costs: across 14 OHLCV signal families on liquid futures, gross edge of 0.07–1.50 pts is fully consumed by a 2-pt round-trip friction (arXiv:2605.04004)" [p.4].
- C5.6 "Don't forget borrow costs on shorts" [p.4].
- C5.7 Execution & expectations: "Honest net Sharpe for OHLCV-only: ~0.4–0.8 long-only momentum, ~0.2–0.6 long-short at scale. Anything claiming net > 1.5 at real AUM is a flaw or trivially small" [p.4].
- C5.8 "Budget 30–50 % paper-to-live Sharpe degradation. Test across regimes (2008, 2020, 2022); minimum credible window 15–20 years" [p.4].
- C5.9 Live-capital discipline: "Size at 20–25 % Kelly via vol targeting (half-Kelly keeps ~75 % of growth with far less drawdown)" [p.4].
- C5.10 "Strategy-level drawdown trigger at 2x expected max DD → cut size 50 %; portfolio trigger at 3x → minimum book. Monitor live vs paper with a rolling 60-day z-test — a sustained 2σ miss is decay, not a dip to trade through" [OCR: "20 miss"] [p.4].

### The unified stack [p.4]
- U1 Preprocess: dollar/imbalance bars instead of time bars. U2 Transform: fractionally difference price, volume, ATR, IV/RV spread. U3 Estimate state: Yang–Zhang RV, HAR-RV forecast, VRP, Amihud/Corwin–Schultz, VPIN, HMM/GMM regime label. U4 Signal: "a simple primary rule (TSMOM / IBS reversal / gap-fade / VWAP-revert) chosen by detected regime." U5 Filter & size: meta-label the primary with regime + flow + vol features; P(correct) → fractional-Kelly, vol-targeted position. U6 Validate: purged/embargoed CV → CPCV → DSR & PBO. U7 Execute & monitor: achievable fills, ADV capacity, 60-day decay z-test [p.4].
- U8 "Where the realistic edge concentrates for you: (a) range-based vol estimation + VRP timing feeding your options book; (b) flow/dark-pool cross-confirmation (your Unusual Whales/ORATS stack); (c) the AFML meta-labeling + regime layer wrapped around signals you already trade — measured by whether DSR actually improves" [p.4].

## 2. Formulas / definitions (as printed; the document defines no symbols — the definitions below are ours, from the standard forms)
- Vol-scaled TSMOM weight w_t = (σ*/σ_t)·sign(r_{t−12m,t}), σ* target vol, σ_t current vol estimate [p.1] [OCR].
- Close-to-close decomposition r_cc = r_co + r_oc (close-to-open + open-to-close) [p.1] [OCR].
- IBS = (C − L)/(H − L) [p.1].
- Yang–Zhang σ²_YZ = σ²_o + k·σ²_c + (1 − k)·σ²_RS, σ²_o overnight (open vs prior close) variance, σ²_c open-to-close variance, σ²_RS Rogers–Satchell; k unstated [p.2] [OCR].
- Vol-target weight w_t = σ*/σ_t [p.2].
- Amihud ILLIQ = |r_t|/(P_t·V_t) [p.2].
- Square-root impact I = Y·σ·√(Q/V) [p.4] [OCR].
- Everything else is named, not written (HAR-RV, Corwin–Schultz, VPIN, CUSUM, fractional differencing, DSR, PBO) — the exact forms are in `afml-part1-ch01-10.md` Ch. 2, 5 and `afml-part2-ch11-22.md` Ch. 19, and in `multiplicity-dsr-harvey-liu-zhu.md`.

## 3. Verification register — each claim against the measured S-files
Status key: **supported** = a desk measurement agrees in sign and rough size; **contradicted** = a desk measurement disagrees; **untested** = no desk measurement exists (a KB *source* may still agree — noted); **partly** = split.

| # | Claim (short) | Desk evidence | Status |
|---|---|---|---|
| C0 | Raw OHLCV alpha is hard and decaying | S1b: the most-taught daily OHLCV pattern (TTM squeeze fire) has expectancy ≈ 0 before costs on ≈ 1,100 liquid names over 8½ years, identical to unconditional control [S1b Reading 1] | **supported** |
| C1.1–C1.2 | 12-month TSMOM; vol scaling is the alpha | No 12-month lookback tested; S1b's "bull-momentum entry on any day ≈ +48 bp raw / 10 d" is drift, not momentum | **untested** |
| C1.3 | Optimal lookback shorter in stress | S2 exploratory: momentum-following earns +6.4 bp/10 d in positive gamma and −7.3 bp in negative gamma, 9/9 years [S2 Exploratory] — stress regimes *reverse* the sign at a 10-day horizon rather than shorten the lookback | **partly** (direction of the regime effect consistent; the lookback claim untested) |
| C1.4–C1.6 | CSMOM 12-1, residual momentum, crash forecastability | Nothing cross-sectional run | **untested** |
| C1.7–C1.9 | Overnight/intraday split, ~100 % overnight, 2.6 %/yr S&P drift at 2–3 AM ET | Needs the minute lake (S6 unrun); Fama's standard for such seasonals (clear the spread; replicate on pre-discovery data) [`fama-1991…` p.13] is unmet | **untested** |
| C1.10 | First 30 min predicts last 30 min, t ≈ 7.5 | S6 unrun; the 0DTE playbook cites a gamma-conditioned version (β 6.63 on negative-gamma days vs 0.82 positive) as a vendor/academic claim [`ZERO_DTE_PLAYBOOK.md` §0], unmeasured | **untested** |
| C1.11 | U-shaped intraday returns/volume | S6 unrun | **untested** |
| C1.12 | Gap fill 77.8 % (< 0.3 ATR) → 8.2 % (> 1.2 ATR) on NQ | S6 unrun. KB source conflict: Chan 2013 finds index-futures gaps *continue* at a 0.1-σ threshold (FSTX APR 13 %, Sharpe 1.4) and stock gaps revert with a trend filter [`chan-2013-algorithmic-trading.md` Chan p.174–175 (156–157), p.111–113 (93–95)] — the small-gap-fades claim and Chan's small-gap-continues result cannot both hold on the same instrument class | **untested** (sources disagree) |
| C1.13 | IBS < 0.2 buy / > 0.8 sell | Not run | **untested** |
| C1.14 | NR7/inside-bar contraction precedes expansion; TR > 1.5–2 ATR flags breakouts | S1: the realized-coil arm (hv_5d/hv_60d bottom quintile) and the BB/KC arm both realize *less* subsequent 10-day vol than the universe (0.83 vs 0.835 of implied); within events a tighter coil → less expansion (Spearman +0.07, prior was −) [S1 Reading 2] | **contradicted** at 10 days (other horizons untested) |
| C2.1–C2.3 | Range estimators 5.2×/7.4×/6–7×/14×; 20-bar YZ ≈ 140-bar CC | No efficiency comparison run; the lake's ORATS HVs are Parkinson-family [`natenberg-part4…` App. B p.453] and S1 used them without a CC control | **untested** |
| C2.4 | HAR-RV forecast | S1's forecast leg was a pure-HV horizon-matched blend, not HAR | **untested** |
| C2.5a | VRP structurally positive (+3–5 vol pts SPX) | S1: realized₁₀/implied₃₀ = 0.83–0.88 at the median over 2.2 M ticker-days; every arm and every year below 1.0 [S1 Reading 1]; S2 A′: SPY 5-day realized/implied 0.70 (positive gamma) / 0.92 (negative) [S2 A′] | **supported** (sign, pervasiveness; magnitude in vol points on SPX not measured) |
| C2.5b | Sell premium when contango | S1: term-structure sign split shows no difference (0.877/0.882 K1, 0.865/0.867 K2) at 10 days on single names [S1 Splits]; S4 row 13: backwardation/VIX > 30 → PREMIUM −0.19 [−0.52, −0.01] at the index [S4 table] | **partly** (avoid backwardation supported at the index; contango as a positive selector unsupported on single names) |
| C2.5c | Buy vol when RV > IV | S1: no cell in the coil × cheap grid has median realized > implied; "cheap + coiled" is still 0.87–0.94 [S1 Reading 1] — as a base rate the condition is rarely met | **contradicted** as a standing rule (no measured cell where long premium is bought below realized) |
| C2.5d | VRP timed by regime | S2: 0.70 vs 0.92 by gamma sign, inside every IV quintile but the lowest; S4: PREMIUM +0.11 [+0.06, +0.16] in row 1, +0.22 [+0.11, +0.31] in row 4a, +0.14 in BullVol; nil in negative gamma [S2 A′; S4 table] | **supported** — but the working regime variable is dealer gamma, which the playbook never mentions |
| C2.7 | Spread/illiquidity estimators as a size cut | Not run | **untested** |
| C2.8 | BB-inside-KC squeeze / NR7 into catalysts = cheap long gamma | S1: squeeze state does not predict expansion; S4 row 4a: tier-2 squeeze in positive gamma is a *premium-selling* state (+0.22 SD) [S1 Reading 2; S4 Reading 1]. The "into known catalysts" variant is excluded by S1's earnings filter | **contradicted** (non-catalyst version); catalyst version **untested** |
| C2.9 | Vol targeting adds 0.2–0.3 Sharpe to momentum | Not run | **untested** |
| C3.1–C3.3 | Volume as conviction; RVOL > 2; ILLIQ premium 0.80 %/mo | S1b feature priors carried no volume feature; nothing run | **untested** |
| C3.2 (ADX) | VWAP reversion "only when ADX < 20" | Intraday VWAP untested. Index daily analogue: S4 row 6 (+gamma, flat stack, ADX < 20, VIX < 20, n = 91) resolved *down* over 10 days — LONG −0.32 [−0.64, −0.08], SHORT +0.32, FADE +0.15 (n.s.); "the IC edge is nil here" [S4 table] | **partly contradicted** (the ADX < 20 "range" state is not a reversion state at the daily index horizon; intraday untested) |
| C3.4 | Tick rule 72–77 %, BVC, VPIN 90 min early | Not run; AFML Ch. 19–20 give the constructions [`afml-part2…` p.309, 374] | **untested** |
| C3.5 | Dollar bars: highest-leverage preprocessing | Every S-file runs on daily time bars; no bar-type comparison exists | **untested** |
| C3.6 | Dark pool + sweep → 52 % to 65–70 % 5-day accuracy | Family C unrun; no dark-pool data in the lake. Fama's scale for a public-information effect (WSJ column ≈ 1.7 %/day) [`fama-1991…` p.31] makes 65–70 % directional accuracy an extraordinary claim | **untested** |
| C4.2 | d* ≈ 0.35, ρ ≈ 0.995 (E-mini) | Matches AFML's own table exactly [`afml-part1…` p.112 (85)]; not measured on desk features (the AFML notes flag S4's level features for an FFD test) | **untested** on the desk (source-consistent) |
| C4.3 | CUSUM cuts the set 60–80 % | S1 used a 20-day lockout, not CUSUM; the AFML notes recommend the swap | **untested** |
| C4.4 | Triple barrier + meta-label; precision over recall | Triple barrier (+1.5/−1 ATR) is the S1b/S2 scoring device; no meta-model trained yet | **untested** (framework adopted) |
| C4.5–C4.6 | Uniqueness weights; purged K-fold → CPCV → DSR/PBO | Doctrine in `SIGNAL_RESEARCH.md` §1; S1–S4 used day-block bootstrap CIs and a train/valid split; no CPCV, DSR or PBO computed on any S-file yet; holdout closed | **untested** (adopted, not yet executed) |
| C4.7 | HMM/GMM/SADF regimes; "signal works in A not B" | S4 tested rule tables only, not HMM/GMM; the *principle* is what S2 found (momentum sign flips with gamma regime, 9/9 years) and what S4 found for premium (works in positive gamma, not negative) [S2 Exploratory; S4 Reading 1] | **partly** (principle supported with a regime variable the playbook lacks; the named methods untested) |
| C4.8 | Cross MDI/MDA/SFT | Not run | **untested** |
| C4.9 | Momentum gross Sharpe 0.3–0.7 decaying; ML to filter and size | No Sharpe reported in any S-file; S1b ≈ 0 expectancy is at the low end | **untested** (consistent) |
| C5.1–C5.2 | Survivorship 1.5–3 %/yr; next-open fills | Method adopted (per-day universe, next-open entry in S1b) — no bias magnitude measured | **untested** (adopted) |
| C5.3 | 3.26 for 1,000 trials; DSR > 0.95; PBO < 0.10; plateau | Identical to AFML/MLAM [`afml-part2…` p.193 (166); `mlam-2020.md` p.117] and Pardo; doctrine, not yet applied to a selected cell | **untested** (source-consistent) |
| C5.4 | √-impact; 2.83× on doubling | Not run; arithmetic conflates per-share and total cost (§1) | **untested** |
| C5.5 | 14 OHLCV families die to 2-pt friction | S1b: zero gross expectancy on the daily squeeze fire "so after spreads it is negative" [S1b Reading 1] — the same conclusion for one family, without the paper's numbers | **supported** in spirit for one family; the cited paper unverified |
| C5.7–C5.8 | Net Sharpe 0.4–0.8; > 1.5 is a flaw; 30–50 % live decay; 15–20 years minimum | Nothing live. Window: S1/S1b use 2016-07 → 2024-12 (8½ years) + a closed 2025-01 → 2026-06 holdout; S2's label spans 19 years; S4 10 years — the desk meets the 15–20-year bar only on the S2 label. Chan 2013: "half of its backtest value" live [`chan-2013…` Chan p.25 (7)]; Pardo: ≥ 5 years with three market types [P p.150] | **untested** (window claim: the desk is below the playbook's own floor on S1/S1b/S4) |
| C5.9 | 20–25 % Kelly; half-Kelly keeps ~75 % of growth | Doctrine says half-Kelly as the cap [C p.190–191; CQ p.122]; the playbook is more conservative; the 75 % figure is the standard half-Kelly growth ratio (g(f/2) = ¾·g(f*)) | **untested** (source-consistent) |
| C5.10 | DD triggers 2×/3×; 60-day z-test | 2×/3× matches Pardo's system stop-loss [P p.159–161] already in QDP §5; the z-test is Pardo's 50–150 % profile band in another form | **untested** (source-consistent) |
| U1–U7 | The stack | No end-to-end run | **untested** |
| U8(a) | Range vol + VRP timing feeds the options book | VRP timing by gamma regime — supported; compression timing — contradicted (C2.8) | **partly** |
| U8(b) | Flow/dark-pool cross-confirmation | Unrun | **untested** |
| U8(c) | Meta-label + regime layer "measured by whether DSR improves" | The measurement rule is right; no DSR computed yet | **untested** |

Tally: 4 supported (C0, C2.5a, C2.5d, C5.5-in-spirit), 3 contradicted (C1.14, C2.5c, C2.8), 5 partly, the rest untested.

## 4. Applicability
- **Regime classifier (S4).** The playbook's regime vocabulary (HMM/GMM vol states, ADX < 20 ranges, SADF) omits the one axis the desk has measured to matter — dealer gamma sign (S2 A′: 2.3× next-day |move|, realized/implied 0.92 vs 0.70) — and S4 row 6 shows its ADX < 20 "range" state resolving directionally. Replace C3.2's ADX filter and C4.7's HMM with the S2 label as the first regime axis; keep HMM/GMM as candidates for the *vol* axis (`REGIME_PLAYBOOK.md` §11.5 names Tsay for that).
- **Playbook rules.** C2.8 is the premise of `REGIME_PLAYBOOK.md` row 4a ("squeeze → long gamma") and of `SIGNAL_RESEARCH.md` family A; S1 and S4 reverse it — the squeeze state is a short-premium state. Row 4a's measured replacement (PREMIUM +0.22) is already in §11; this document's line should be read as retired.
- **Indicator specs.** C2.2–C2.3 are the case for adding a Yang–Zhang HV to the indicator library next to `orHv` (Parkinson-family) and `clsHv`; the 20-bar ≈ 140-bar claim is testable on the lake in a day and would change S1's coil definition (hv_5d) if true.
- **Research method (S1–S6).** C4.2–C4.8 and C5.3 are the KB's existing doctrine restated without pages; the only additions are C4.8's "top-half on all three" rule (MDI/MDA/SFT), which is stricter than MLAM's clustered MDA alone [M p.87–93], and C5.10's rolling 60-day z-test as a live-decay monitor — both worth adopting as written. C5.8's 15–20-year floor is above Pardo's 5 and below nothing in the KB; S1/S1b/S4 do not meet it, and the 2007–2016 extension S4 already lists is the remedy.
- **0DTE (S6).** C1.7–C1.12 are S6's hypothesis list (overnight drift, first/last 30 minutes, U-shape, gap fill by ATR multiple). C1.12's ATR-bucketed fill rates are the right *form* for the type-E gap-and-fade card; Chan's opposite sign at 0.1 σ [C p.174–175] means the S6 pre-registration must test both signs and report by gap size.
- **Costs.** C5.4–C5.5 are the reason `SIGNAL_RESEARCH.md` §5 applies costs before any base rate; the S1b zero-gross-edge result is the first desk confirmation.

## 5. Disagreements
- **With the desk's measurements:** C1.14, C2.5c, C2.8 (register above) — compression does not precede expansion at 10 days, there is no measured "RV > IV" cell, and the squeeze is not a long-gamma setup [S1; S4].
- **With Chan 2013:** C1.12 (index gaps fade when small) vs Chan's FSTX gap *momentum* at a 0.1-σ threshold [`chan-2013…` Chan p.174–175]; C5.9 (20–25 % Kelly) vs Chan's half-Kelly upper bound [C p.190–191] — the playbook is the more conservative and gives no derivation.
- **With Fama 1991:** C1.9, C1.10, C3.6 quote intraday seasonals and a 65–70 % flow accuracy without spread, sample or replication; Fama's standard [`fama-1991…` p.12–13, 31] makes them hypotheses at the size of the bid–ask spread until shown otherwise.
- **With AFML:** C3.5 and C4.2–C4.6 are AFML verbatim and correctly attributed; but the playbook's U4 ("a simple primary rule … chosen by detected regime") plus U5 (meta-label) is AFML's architecture, whereas C1.12/C1.13/C3.2 present the primary rules as *known* edges — AFML would call each a hypothesis with a trial cost [A1 p.140].
- **With Landsgesell–Knoll:** U8(c) measures the meta-layer "by whether DSR actually improves"; DSR is a portfolio Sharpe deflation, not a proper score of the meta-model's probabilities [`landsgesell-knoll-2026…` p.4–5]; both are needed.
- **Internal:** C5.4's "2.83×" conflates per-share impact (1.41×) with total cost; the OCR loses k in C2.3 and the exact YZ form; the ≈ 80 sources and the five briefings are asserted, not present [p.4].

## Cross-chapter synthesis
The document's thesis — OHLCV alpha is decaying, the edge is in transforms, regime conditioning and cost discipline [p.1] — is the one part the desk has confirmed: S1b found nothing in the most-taught OHLCV pattern, S1/S2/S4 found that the only stable base rate is a variance premium that switches on and off with a regime variable (dealer gamma) the document never names. Its family-2 core (C2.5, C2.8) is half right and half wrong in the measured direction: sell premium, yes, but not because the bars compressed — compression predicts *less* expansion, and the squeeze state is a premium-selling state, not a long-gamma one. Its methodological families (4 and 5) are AFML, Pardo and Bailey–López de Prado without page numbers and are already the KB's doctrine; two additions (the three-way importance rule, the 60-day live z-test) are worth keeping. Its intraday and flow claims (C1.7–C1.12, C3.6) are S6/family-C hypotheses with the right *form* (ATR-bucketed gap statistics, time-of-day buckets) and unverified numbers — and one of them (small index gaps fade) contradicts Chan's measured sign. Read the document as the desk's hypothesis inventory, not as evidence; the register in §3 is its state as of 2026-09-03.

Eval questions → `evals/short-papers.md` Q16–Q20.

## Open questions / what the document does not settle
- The five underlying briefings ("quant1–quant5") and the ≈ 80 sources are not in the repo; no claim can be traced to a sample, period or standard error [p.4].
- k in Yang–Zhang, the YZ formula itself, and the exact estimator efficiency basis (variance of the estimator? at what n?) [p.2].
- Whether C1.12's NQ gap-fill rates and Chan's FSTX continuation differ by instrument, threshold definition (ATR vs σ of close-to-close) or period.
- The horizon of C1.14 and C2.8: S1 tested 10 days; the document states no horizon.
- What "regime" means in C1.3/C4.7 — vol state, trend state, or the dealer-gamma state the desk found to matter.
