# A retail quant trading operation — what the evidence says to do (2026-09-07)

Written under the operator's ruling of 2026-09-07 (full autonomy; the sources rule lifted; "use Consensus and quant-brain and determine what to do to start a successful quant trading operation as a retail trader"). Two sources only: **the record** (every measured result in `research/`, 14 studies, 26 counted directional rules, all trial-counted) and **the peer-reviewed literature** reached through the Consensus tool on 2026-09-07 (nine searches; every paper cited by author, year and venue in §8, with its DOI). Where the two disagree, the record is what this desk measured at this desk's costs and the literature is what larger or older samples found; both are stated.

## 0. The plain answer

A retail quant operation can be built, but not on the thing this desk has been trying to build it on. The literature and the record agree on four points:

1. **Directional signals from public technical indicators do not survive tests that count the search.** The record: 26 rules, none. The literature: once the universe of rules tried is accounted for, technical rules on the S&P 500 and the Dow are not profitable, and what profitability exists in younger markets diminishes drastically over time and is not persistent out of sample [Sullivan–Timmermann–White 1999; Hsu–Kuan 2005; Ready 2002; Park–Irwin 2007; Park–Irwin 2010; Rink 2023].
2. **Retail traders as a group lose, and the losses are traceable to trading itself**: aggressive orders, attention stocks, options buying, overtrading. Individuals in Taiwan lose 3.8 percentage points a year in aggregate; the most active US households earned 11.4% against a market of 17.9%; 97% of Brazilian futures day traders who persisted lost money; individual option traders lose more than equity traders and do so for gambling and timing reasons [Barber–Lee–Liu–Odean 2009; Barber–Odean 2000; Chague–De-Losso–Giovannetti 2020; Bauer–Cosemans–Eichholtz 2009; Barber–Huang–Odean–Schwarz 2022]. A small minority has persistent skill and it is identifiable from track records [Barber–Lee–Liu–Odean 2004; Jordan–Diltz 2003; Locke–Mann 2005] — which is an argument for the journal, not for the indicators.
3. **What survives is structural, slow and cheap to hold**: the equity premium accrues overnight and not during the session [Cooper–Cliff–Gulen 2008; Liu–Tse 2017; Lou–Polk–Skouras 2019]; scaling exposure down when volatility is high raises the Sharpe ratio of the market and of every factor [Moreira–Muir 2017]; managing momentum's risk removes its crashes and doubles its Sharpe [Barroso–Santa-Clara 2015]; liquidity provision through short-term reversal survives costs only when done in large caps with low turnover and industry-neutral construction [de Groot–Huij–Zhou 2012; Blitz et al. 2023, 2024; Medhat–Schmeling 2021], which is the same asymmetry the record found on every two-sided rule.
4. **Published edges decay** — 26% lower out of sample, 58% lower after publication, and the decline is largest for the strongest in-sample returns and smallest in illiquid, high-idiosyncratic-risk names that funds cannot scale into [McLean–Pontiff 2016; Sadka–Sadka 2005; Falck–Rej–Thesmar 2021]. The retail operator's one structural advantage is being too small to move those names.

So the operation is not "find the indicator". It is: harvest the slow premia with cost discipline and volatility-managed sizing, run the counted research line on the few short-horizon effects that the literature says survive for a small trader, measure the operator's own discretion in a journal, and stop everything the literature says loses.

## 1. What the record has measured (the desk's own evidence, at the desk's costs)

| object | verdict | file |
|---|---|---|
| Daily squeeze: state, fire, settings, the desk's early entry | dead at 5 bp; the fire equals the any-day control (0.352 vs 0.352); the early entry −22 bp per bet on the operator's own exit | S1, S1b-v2, S10, S12 |
| 14 Simpler rules + 12 non-Simpler triggers, two counted batches | none passes; best +30 bp (DSR 0.16) and +51 bp (DSR 0.00) | S13, S14 |
| the universal asymmetry | long side negative, short side positive on every two-sided rule; post-earnings down-gaps +151 bp per bet over 21 bars | S12–S14 |
| cross-sectional straddle sorts, delta-hedged | dead on cost: −20 to −25%/month at 50% of the spread | S8 |
| pre-earnings long straddle | unreachable: 15% of premium per round trip vs a 3% edge | S11 |
| gamma-gated index premium | wrong sign on train, ≈ 0 after 2021 | S7 |
| the overnight/intraday split (descriptive) | SPY +4.8 bp per night vs +1.0 per session, 2016–2021; IWM +8.4 vs −3.8 | S14 RESULTS |
| the operator's discretion | unmeasured; no journal entry | T7 |

## 2. What the literature says, effect by effect, with the retail reading

**Post-earnings drift.** Real and old [Bernard–Thomas 1989], concentrated in illiquid names where costs eat 70–100% of the paper profit [Chordia et al. 2009; Ng–Rusticus–Verdi 2008; Bhushan 1994], no alpha after costs in a fund-style simulation [Zhang et al. 2014], profitable after costs for an *incremental* investor trading at actual quotes [Battalio–Mendenhall 2011], gone above $200M of capital [Sadka–Sadka 2005], decreasing over time [Chen 2025], with the loss/profit version robust to costs at 21%/yr [Balakrishnan et al. 2010]. **Retail reading:** the effect lives exactly where a small trader can go and a fund cannot; the record's +151 bp on down-gap shorts is the same phenomenon. Worth one registered trial with borrow priced; the prior is a modest, decaying edge, not a Sharpe of two.

**Overnight versus intraday.** The US equity premium of the last decades is an overnight premium; session returns are near zero or negative for indices, ETFs and futures, and overnight volatility is lower [Cooper–Cliff–Gulen 2008; Liu–Tse 2017; Knuteson 2020]. Anomaly profits are earned either entirely overnight or entirely intraday, momentum overnight [Lou–Polk–Skouras 2019]. **For an options desk the sharpest fact is Muravyev–Ni 2020:** delta-hedged S&P 500 option returns are −1% overnight and +0.3% intraday because option prices ignore that volatility is much higher intraday than overnight; the option seller's premium is earned at night [confirmed on Nifty by Bhat 2024]. **Retail reading:** holding the index overnight and being flat intraday is a beta-timing rule with fifty years of evidence and ETF-level costs; selling index options at the close and covering at the open is its option analogue, testable now on the SPX chain the lake already holds.

**Volatility-managed exposure.** Taking less risk when realized volatility is high raises the Sharpe ratio of the market, value, momentum and other factors and yields large utility gains, contrary to the intuition that crises pay [Moreira–Muir 2017]; applied to momentum it removes crashes and doubles the Sharpe [Barroso–Santa-Clara 2015; Hanauer–Windmüller 2019; Dierkes–Krupski 2021]. **Retail reading:** the single most implementable finding in the literature for a defined-risk desk: size every position by trailing realized volatility, and never add into a volatility spike. It is a sizing rule, not a signal, so it does not consume a trial; it is registered as the operation's default sizing.

**Short-term reversal, done right.** Naive reversal is bid-ask bounce and illiquidity [Conrad–Gultekin–Kaul 1997; Avramov–Chordia–Goyal 2006]; restricted to large caps with turnover-aware construction it earns 30–50 bp per week net [de Groot–Huij–Zhou 2012]; the residual and industry-neutral versions survive post-publication and in liquid global universes [Blitz et al. 2012, 2023, 2024]; among high-turnover stocks the sign flips to short-term momentum [Medhat–Schmeling 2021]; real institutional costs are a tenth of the academic estimates but reversal is the most cost-constrained style [Frazzini–Israel–Moskowitz 2012]. **Retail reading:** the record's asymmetry (momentum-signal names underperform the universe for weeks) is this effect seen from the short side. A registered, industry-neutral, large-cap, weekly reversal with the 25% and 50% rungs is the second candidate; its edge is liquidity provision, which is what a small patient trader can sell.

**Intraday index momentum.** The first half-hour return of SPY predicts the last half-hour, stronger on volatile and news days [Gao–Han–Li–Zhou 2018], and the same holds in VIX futures at up to 21.8%/yr after costs [Huang et al. 2022] and in European indices [Ben Dor et al. 2021]; but the SPY predictability disappears out of sample in calendar time and only a threshold rule survives [Rosa 2022]. **Retail reading:** the one intraday effect with index-level costs; needs the minute-bar pull the operator owns; register with Rosa's warning built in as the null.

**Variance risk premium.** Large and negative on the S&P over 1990–2009 [Bondarenko 2011; Carr–Wu 2009], predictable by trading activity with strategies that survive costs [Konstantinidi–Skiadopoulos 2014], attractive to a long-term investor only if payoff, leverage and maturity are designed for it [Dörries–Korn–Power 2024] — and **not significantly different from zero on the S&P over 2006–2020 in a model-free tradable-portfolio measurement** [Heston–Jones–Khorram–Li–Mo 2023], which is what the record found for index premium after 2021 (S7). Single-name delta-hedged writing sorted on characteristics is reported at a Sharpe above two after costs [Cao–Han–Tong–Zhan 2017]; the record found the structure's round trip costs 20–25% of premium in this universe at retail spreads (S8). **Retail reading:** the index premium is a shrinking, crash-prone ballast, to be harvested only overnight-biased and vol-managed if at all; single-name premium selling is a cost problem at retail spreads.

**Technical analysis.** See §0(1). The one nuance: rules retain some power in younger, less efficient markets and in emerging markets, and lose it as ETFs arrive and markets mature [Hsu–Kuan 2005; Hsu–Taylor–Wang 2010; Rink 2023]. The desk trades the most efficient market on earth.

**Retail behaviour.** See §0(2). The two findings that matter operationally: losses come from aggressive (marketable) orders and from attention-driven names [Barber et al. 2009, 2021, 2022]; and skill, where it exists, persists and shows in the record of trades [Barber et al. 2004; Locke–Mann 2005].

## 3. The thesis: where a retail quant edge can live

1. **Capacity niches.** Effects that persist post-publication are in illiquid, high-idiosyncratic-risk names and small events that funds cannot scale into [McLean–Pontiff 2016; Sadka–Sadka 2005]. A retail book of tens of thousands of dollars is invisible there. That is the one structural advantage; everything else is a disadvantage.
2. **Holding period.** Every survivor in the horizon research sits in the 5-day to 3-month band; the one-day rules die on the spread in the record (S14 T2, T3, T4) and in the literature (Conrad et al.). Turnover is the cost; the operation trades weekly or slower.
3. **Session structure.** Overnight is where the equity premium and the option premium live; intraday is where retail loses (Barber; Fong et al.). Positions are held across the close, not opened at it.
4. **Sizing by volatility, not by conviction.** Moreira–Muir and Barroso–Santa-Clara are the only free lunch in the literature that is a rule rather than a signal.
5. **Process is the product.** The record's method (register, count, purge, three rungs, three cluster units, deflate, one holdout) is exactly what the multiple-testing literature demands [Sullivan et al. 1999; Falck et al. 2021; Linnainmaa–Roberts 2016]. It found nothing in the indicators because there was nothing; it is the reason the operation can trust a survivor when one appears.
6. **The operator is a candidate signal.** A persistent minority of discretionary traders has skill [Barber et al. 2004]; it is measurable only from a journal, and the doctrine's meta-labelling is built for exactly that.

## 4. The operation

**Layer 1 — data (done, frozen).** The lake as it stands: bars to 2026-07-09, strikes and IV to 2026-06-24, the five-name chains, the universe feature table, the macro table, the CBOE mirror. No purchase until a strategy survives validation (the operator's freeze). The one pull still owed is the operator's minute-bar extraction for the intraday line.

**Layer 2 — research (the counted line, unchanged).** Every candidate is a registered study; the family counts run; the holdout is opened once. New under this plan: literature priors are admitted and cited; a study's expected edge is written down before the run, in basis points per bet at the 50% rung, with the post-publication haircut applied to the paper number (McLean–Pontiff: multiply a published gross by 0.4–0.75 before it is a prior).

**Layer 3 — the book (empty today).** A survivor enters the book only after validation, at the 40–50% Sharpe haircut, sized by trailing 21-day realized volatility to a fixed volatility target, defined-risk where the instrument allows, and with a drawdown stop for the strategy as a whole. Until a survivor exists the book is: (a) the overnight index hold, vol-managed, if S16 survives; (b) nothing else. Paper for one quarter before live; live at the smallest size the broker allows for one more; scale only against the journal's measured fills.

**Layer 4 — the journal (starts today).** Every trade, discretionary or systematic, with the state of the chart at entry (the replay's "what the program sees"), the fill against the quote, the exit, and the return against the same-day universe. At fifty trades the fills set the cost rung; at a hundred the operator's calls are meta-labelled.

**Standing prohibitions (from §0(2) and the record):** no single-name day trades; no buying options for direction; no entries on attention names; no marketable orders where a resting order will do; no indicator used as a trigger; no strategy added to the book on a backtest alone.

## 5. The program — what to register, in order, each a counted study

| # | study | source of the prior | prior (after the publication haircut) | instrument, cost rung | trials |
|---|---|---|---|---|---|
| S15 | **Short-only post-earnings drift** — the down-gap continuation, 21 bars, borrow priced | record S14 (+151 bp per bet on train); Chordia 2009, Battalio 2011, Balakrishnan 2010 | +40 to +80 bp per bet at 5 bp + borrow; decaying | single-name stock, 5 bp | 2 |
| S16 | **The overnight index hold, plain and vol-managed** — long SPY/QQQ/IWM close to open, flat intraday; the Moreira–Muir variant scales by trailing realized variance | Cooper 2008, Liu–Tse 2017, Moreira–Muir 2017; record's +4.8 bp/night | overnight ≈ the full equity premium at ≈ 60% of its variance; Sharpe up ×1.3–1.5 with scaling | SPY, 0.5 bp | 2 + 2 |
| S17 | **Industry-neutral large-cap weekly reversal** — long the week's losers, short the winners within industry, top-500 liquid, weekly, turnover-aware | de Groot 2012, Blitz 2012/2023/2024, Medhat–Schmeling 2021; record's asymmetry | +10 to +30 bp per week gross, half after costs at 25% of the spread | stock, 25% and 50% rungs | 2 |
| S18 | **Risk-managed time-series momentum on the ETF set** — sign of the 12-month return, constant-vol scaling, monthly | Barroso 2015, Moreira–Muir 2017, Fan et al. 2018 | Sharpe 0.5–0.8 net on a diversified ETF set; crashes removed | ETFs, 0.5 bp | 2 |
| S19 | **Overnight index option selling** — sell SPX premium at the close, cover at the open, delta-hedged or defined-risk | Muravyev–Ni 2020, Bhat 2024; Heston 2023 as the null | ≈ 1% of option value per night gross on the paper's sample; the null says zero in 2006–2020 | SPX chain (in the lake), index spreads | 2 |
| S20 | **Intraday index momentum with Rosa's threshold** — first half-hour → last half-hour on SPY, VIX futures if data | Gao 2018, Huang 2022, Rosa 2022 | positive only above a signal threshold; zero unconditionally out of sample | needs the minute-bar pull | 2 |

**Note of 2026-09-07 (late):** the S15 row's "+151 bp per bet on train" was S14's T5 short side, which coded the S11 expiry field as the announcement; the announcement gap itself (S15 Run 2) is +84 bp at 5 bp + 3 % borrow, t 2.2, relative to the universe (raw −10 bp). S15 and S16 were run the same night: both fail their registered train hurdles (S15 on the t ≥ 3 floor alone; S16 on SPY's Sharpe against buy-and-hold and the vol-managed interval) — `research/S15-post-earnings-short/RESULTS.md`, `research/S16-overnight-index-hold/RESULTS.md`; DG-11 in MASTERPLAN §6.

Each is registered with its HYPOTHESIS, counted on the directional or premium family it belongs to, run on train, frozen, and confirmed once on validation; survivors go to Layer 3 at the haircut. Nothing else is registered until these are read. **Expected outcome, stated now:** one or two survivors at most, of the slow kind (S16, S18), with the short-horizon ones (S15, S17, S19) more likely to die on the spread than to live.

## 6. Kill criteria for the operation itself

- If no study of S15–S20 survives validation, the operation has no systematic book and becomes a journal-only desk for twelve months; the research line closes rather than lowering its bar.
- If a survivor's live fills over a quarter sit outside the rung it was validated at, it is withdrawn.
- If the journal shows the operator's discretionary calls below the same-day universe after fifty trades, discretionary size goes to the minimum until it recovers.

## 7. Immediate actions (2026-09-07, under the delegation)

1. Register and run S15 and S16 tonight; write the results whatever they say.
2. Register S17 and S18 next; run when the feature-table conventions for weekly rebalancing are written.
3. S19 after the chain-based option-leg engine exists; S20 after the minute-bar pull.
4. The journal opens with the next trade.

## 8. References (Consensus, 2026-09-07; author, year, venue, DOI)

- Avramov, Chordia & Goyal (2006), *Journal of Finance*, "Liquidity and Autocorrelations in Individual Stock Returns", DOI 10.1111/j.1540-6261.2006.01060.x — https://consensus.app/papers/details/6ef75ae4f36a5c369ac299559abd7bc9/
- Balakrishnan, Bartov & Faurel (2010), *Journal of Accounting and Economics*, "Post Loss/Profit Announcement Drift", DOI 10.1016/j.jacceco.2009.12.002 — https://consensus.app/papers/details/c7e4ce7347e957cba19eb1453114ef47/
- Barber & Odean (2000), *Journal of Finance*, "Trading is Hazardous to Your Wealth", DOI 10.2139/ssrn.219228 — https://consensus.app/papers/details/12e96ab59da5549fb9e335518a573d4f/
- Barber, Lee, Liu & Odean (2004), "Do Individual Day Traders Make Money? Evidence from Taiwan" — https://consensus.app/papers/details/1cd4e3e7f6475964b9ab9a229ba96356/
- Barber, Lee, Liu & Odean (2009), *Review of Financial Studies*, "Just How Much Do Individual Investors Lose by Trading", DOI 10.1093/rfs/hhn046 — https://consensus.app/papers/details/79a38a12b0e35de593843a329a89e5f5/
- Barber, Lin & Odean (2021), *JFQA*, "Resolving a Paradox: Retail Trades Positively Predict Returns but Are Not Profitable", DOI 10.1017/s0022109023000601 — https://consensus.app/papers/details/af65d134e5735e44b193af7371aec699/
- Barber, Huang, Odean & Schwarz (2022), *Journal of Finance*, "Attention-Induced Trading and Returns: Evidence from Robinhood Users", DOI 10.1111/jofi.13183 — https://consensus.app/papers/details/dfd99290694e5455ac56d735ab260133/
- Barroso & Santa-Clara (2015), *Journal of Financial Economics*, "Momentum has its moments", DOI 10.1016/j.jfineco.2014.11.010 — https://consensus.app/papers/details/895719e7b0f95a1d85d82450cf01db88/
- Battalio & Mendenhall (2011), *The Financial Review*, "Post-Earnings Announcement Drift: Bounds on Profitability for the Marginal Investor", DOI 10.1111/j.1540-6288.2011.00310.x — https://consensus.app/papers/details/909d13b6ab1b5a63839ef3302f406cbb/
- Bauer, Cosemans & Eichholtz (2009), *Journal of Banking and Finance*, "Option trading and individual investor performance", DOI 10.1016/j.jbankfin.2008.11.005 — https://consensus.app/papers/details/827dd97de71b5364a967f7cd7c8b31c8/
- Ben Dor et al. (2021), *Journal of Portfolio Management*, "Overnight Return Momentum: Evidence from European Markets", DOI 10.3905/jpm.2021.1.247 — https://consensus.app/papers/details/60e0d52232de5303bf69638bef9e36b0/
- Bernard & Thomas (1989), *Journal of Accounting Research*, "Post-Earnings-Announcement Drift: Delayed Price Response or Risk Premium", DOI 10.2307/2491062 — https://consensus.app/papers/details/7f18dcb1f1f455049839e779e63bc8c6/
- Bhat (2024), *Journal of Futures Markets*, "The asymmetry in day and night option returns: Evidence from an emerging market", DOI 10.1002/fut.22512 — https://consensus.app/papers/details/4947e075c76750ad899061bbdbb29c7b/
- Bhushan (1994), *Journal of Accounting and Economics*, "An informational efficiency perspective on the post-earnings announcement drift", DOI 10.1016/0165-4101(94)90018-3 — https://consensus.app/papers/details/93c831fca87e5e1392385b831212defe/
- Blitz, Huij, Lansdorp & Verbeek (2012), "Short-Term Residual Reversal", DOI 10.2139/ssrn.1911449 — https://consensus.app/papers/details/076c47ca969c53c0a19052611ec7cd06/
- Blitz et al. (2023), *Financial Analysts Journal*, "Beyond Fama-French Factors: Alpha from Short-Term Signals", DOI 10.1080/0015198x.2023.2173492 — https://consensus.app/papers/details/8224f9ab57af5f26b9944c855a356503/
- Blitz et al. (2024), "Reversing the Trend of Short-Term Reversal", DOI 10.2139/ssrn.4575689 — https://consensus.app/papers/details/f107d2da60e1551d936dd40073f63d32/
- Bondarenko (2011), *Journal of Econometrics*, "Variance Trading and Market Price of Variance Risk", DOI 10.2139/ssrn.1943254 — https://consensus.app/papers/details/480b15c9f2345990b9d7bb30b913da12/
- Cao, Han, Tong & Zhan (2017), *Review of Financial Studies*, "Option Return Predictability", DOI 10.2139/ssrn.2698267 — https://consensus.app/papers/details/0dafce41f1e3521b8590bb0b342400f7/
- Carr & Wu (2009), *Review of Financial Studies*, "Variance Risk Premiums", DOI 10.1093/rfs/hhn038 — https://consensus.app/papers/details/aa330c81450d5cf6b34212059cd0fbb0/
- Chague, De-Losso & Giovannetti (2020), "Day Trading for a Living?", DOI 10.2139/ssrn.3423101 — https://consensus.app/papers/details/47f9946a48b05bda915e5c0e266a0b1d/
- Chen (2025), *Advances in Economics, Management and Political Sciences*, "A Review on the Post-Earnings Announcement Drifts", DOI 10.54254/2754-1169/2025.22875 — https://consensus.app/papers/details/2af4e06d76c651eeafe97123fe0a8fa2/
- Chordia, Goyal, Sadka, Sadka & Shivakumar (2009), *Financial Analysts Journal*, "Liquidity and the Post-Earnings-Announcement Drift", DOI 10.2469/faj.v65.n4.3 — https://consensus.app/papers/details/f634803a74d552d7aae1f38cab128c3f/
- Conrad, Gultekin & Kaul (1997), *Journal of Business & Economic Statistics*, "Profitability of Short-Term Contrarian Strategies", DOI 10.1080/07350015.1997.10524715 — https://consensus.app/papers/details/42e733e96364546398a4b787cceeccb0/
- Cooper, Cliff & Gulen (2008), "Return Differences between Trading and Non-Trading Hours: Like Night and Day", DOI 10.2139/ssrn.1004081 — https://consensus.app/papers/details/eab109fb989c523690d579705a6bc543/
- de Groot, Huij & Zhou (2012), *Journal of Banking & Finance*, "Another look at trading costs and short-term reversal profits", DOI 10.1016/j.jbankfin.2011.07.015 — https://consensus.app/papers/details/b4ab56f854405a1b8a779495f7fd9201/
- Dierkes & Krupski (2021), *Journal of Empirical Finance*, "Isolating momentum crashes", DOI 10.1016/j.jempfin.2021.12.001 — https://consensus.app/papers/details/a41752e62b4e5b84ae6bae3fc2ab5165/
- Dörries, Korn & Power (2024), *Journal of Portfolio Management*, "How Should the Long-Term Investor Harvest Variance Risk Premiums?", DOI 10.3905/jpm.2024.1.600 — https://consensus.app/papers/details/e694440b629f5d899b9e91a86c4f9494/
- Falck, Rej & Thesmar (2021), "Why and How Systematic Strategies Decay", DOI 10.2139/ssrn.3845928 — https://consensus.app/papers/details/1b9cab4f5e2e563ab43e1dedeeeea958/
- Fan, Li & Liu (2018), *Research in International Business and Finance*, "Risk adjusted momentum strategies", DOI 10.1016/j.ribaf.2017.12.004 — https://consensus.app/papers/details/4e12d9c51f5b58be9848c67d384d0454/
- Frazzini, Israel & Moskowitz (2012), "Trading Costs of Asset Pricing Anomalies", DOI 10.2139/ssrn.2294498 — https://consensus.app/papers/details/e6cee44c314c5c0aa8e74b1abee0d672/
- Gao, Han, Li & Zhou (2018), *Journal of Financial Economics*, "Market intraday momentum", DOI 10.1016/j.jfineco.2018.05.009 — https://consensus.app/papers/details/62dcc4d7c8e156d7979fbafdfa47429b/
- Hanauer & Windmüller (2019), "Enhanced Momentum Strategies", DOI 10.2139/ssrn.3437919 — https://consensus.app/papers/details/3c6091cade8151d49cc3aed4d3bbfd94/
- Heston, Jones, Khorram, Li & Mo (2023), "Exploring the Variance Risk Premium Across Assets", DOI 10.2139/ssrn.4373509 — https://consensus.app/papers/details/db0fd9754cf65b46b571efc32881aee5/
- Hsu & Kuan (2005), *Journal of Financial Econometrics*, "Reexamining the Profitability of Technical Analysis with Data Snooping Checks", DOI 10.1093/jjfinec/nbi026 — https://consensus.app/papers/details/cfdd70da7c2858a6a70b641eccce11d4/
- Hsu, Hsu & Kuan (2010), *Journal of Empirical Finance*, "Testing the Predictive Ability of Technical Analysis Using a New Stepwise Test Without Data Snooping Bias", DOI 10.1016/j.jempfin.2010.01.001 — https://consensus.app/papers/details/7923a12c2b515dd899d89f3d60634cc8/
- Huang, Li et al. (2022), *Journal of Banking & Finance*, "Intraday Momentum in the VIX Futures Market", DOI 10.1016/j.jbankfin.2022.106746 — https://consensus.app/papers/details/da927571094b555a89274cdf813c5164/
- Jordan & Diltz (2003), *Financial Analysts Journal*, "The Profitability of Day Traders", DOI 10.2469/faj.v59.n6.2578 — https://consensus.app/papers/details/23569f1a32585282af54ff3a5d9022f9/
- Knuteson (2020), "Strikingly Suspicious Overnight and Intraday Returns", DOI 10.2139/ssrn.3705017 — https://consensus.app/papers/details/53828d23ee8b5f9185e44d1f3287d065/
- Konstantinidi & Skiadopoulos (2014), *Journal of Banking and Finance*, "How Does the Market Variance Risk Premium Vary Over Time?", DOI 10.1016/j.jbankfin.2015.10.006 — https://consensus.app/papers/details/7d167ab454fd55999099bfb776f25b9f/
- Linnainmaa & Roberts (2016), "The History of the Cross Section of Stock Returns", DOI 10.2139/ssrn.2897719 — https://consensus.app/papers/details/fcb63d7d028f57888e571238d0098ade/
- Liu & Tse (2017), *International Review of Economics & Finance*, "Overnight returns of stock indexes: Evidence from ETFs and futures", DOI 10.1016/j.iref.2017.01.005 — https://consensus.app/papers/details/3dbecb68a23657899a66bc17981c7113/
- Locke & Mann (2005), *Journal of Financial Economics*, "Professional trader discipline and trade disposition", DOI 10.1016/j.jfineco.2004.01.004 — https://consensus.app/papers/details/daf81e6a28ef544989b76a1a4c7511bd/
- Lou, Polk & Skouras (2019), *Journal of Financial Economics*, "A tug of war: Overnight versus intraday expected returns", DOI 10.1016/j.jfineco.2019.03.011 — https://consensus.app/papers/details/3e0d7e5c015d5bebbca0e0cabd521347/
- McLean & Pontiff (2016), *Journal of Finance*, "Does Academic Research Destroy Stock Return Predictability", DOI 10.1111/jofi.12365 — https://consensus.app/papers/details/91c15861c4fc5b96bc84c44174fcd8ec/
- Medhat & Schmeling (2021), *Review of Financial Studies*, "Short-term Momentum", DOI 10.1093/rfs/hhab055 — https://consensus.app/papers/details/eb955f80e3b45272aecb2f881480a5f8/
- Moreira & Muir (2017), *Journal of Finance*, "Volatility-Managed Portfolios", DOI 10.1111/jofi.12513 — https://consensus.app/papers/details/a589969cb06858b8b654a0c6f054fb32/
- Muravyev & Ni (2020), *Journal of Financial Economics*, "Why Do Option Returns Change Sign from Day to Night", DOI 10.2139/ssrn.2820264 — https://consensus.app/papers/details/2c7c375ac43a5dcd83dc4563422f1ce9/
- Ng, Rusticus & Verdi (2008), *Journal of Accounting Research*, "Implications of Transaction Costs for the Post-Earnings Announcement Drift", DOI 10.1111/j.1475-679x.2008.00290.x — https://consensus.app/papers/details/de0bf4fd19eb51e99a335ee071112ba3/
- Park & Irwin (2007), *Journal of Economic Surveys*, "What Do We Know About the Profitability of Technical Analysis", DOI 10.1111/j.1467-6419.2007.00519.x — https://consensus.app/papers/details/a5d45906f24751c5997dbd1a0e40b481/
- Park & Irwin (2010), *Journal of Futures Markets*, "A reality check on technical trading rule profits in the U.S. futures markets", DOI 10.1002/fut.20435 — https://consensus.app/papers/details/01072afb700b5954aa91232dbdb94432/
- Ready (2002), *Financial Management*, "Profits from Technical Trading Rules", DOI 10.2139/ssrn.64168 — https://consensus.app/papers/details/42faf211d9c65f6a967b6dccab164370/
- Rink (2023), *Financial Markets and Portfolio Management*, "The predictive ability of technical trading rules", DOI 10.1007/s11408-023-00433-2 — https://consensus.app/papers/details/dc658aa14639547291e61a9687a50ed8/
- Rosa (2022), *Journal of Futures Markets*, "Understanding intraday momentum strategies", DOI 10.1002/fut.22375 — https://consensus.app/papers/details/83bed7c394255e6c9fae0763898ef141/
- Sadka & Sadka (2005), "The post-earnings-announcement drift and liquidity" — https://consensus.app/papers/details/1c5ecaf96028572781a6dbe124c0a7fa/
- Sullivan, Timmermann & White (1999), *Journal of Finance*, "Data-Snooping, Technical Trading Rule Performance, and the Bootstrap", DOI 10.1111/0022-1082.00163 — https://consensus.app/papers/details/d44e019194235c9e94e158ebd482f2a1/
- Zhang, Cai & Keasey (2014), *Review of Quantitative Finance and Accounting*, "The profitability, costs and systematic risk of the post-earnings-announcement-drift trading strategy", DOI 10.1007/s11156-013-0386-4 — https://consensus.app/papers/details/9b43aec8269b592891cfa3df5859c1c6/
