# The LLM-run retail options operation. A blueprint (2026-09-12)

Written under the operator's request of 2026-09-12 ("determine how to develop a retail trader full automated quantitative trading system using options ... operate like a full hedge fund where LLM quants would research signals and backtest and validate the data for paper trading and live trading on either Alpaca or TastyTrade"). I read the record first (`docs/MASTERPLAN.md`, `docs/RETAIL_QUANT_OPERATION_2026-09-07.md`, `docs/QUANT_DESK_PROGRAM.md` §5, `docs/HORIZON_AND_FEASIBILITY.md`, `docs/PLATFORM_MAP.md`, `templates/HYPOTHESIS_TEMPLATE.md`), then nine Consensus searches and two alphaXiv sweeps on the 2025–2026 LLM-quant literature and the options-strategy literature, then the broker, data and engine vendors' own pages. Every outside claim carries its author, year and venue and sits in §10. Where the literature and the record disagree I say so. Nothing here is a gate value. Every number that sets a gate, a size or a go-live is the operator's.

This document does not replace the 2026-09-07 plan. That plan says what to trade. This one says how to run the shop that finds, tests and executes it, with the LLM in the roles where the evidence says it earns its keep and out of the roles where it loses money.

## 0. The plain answer

Yes, a retail trader can run a fully automated options operation with LLM quants, and the design is not exotic. It is the discipline this repo already enforces by hand, made structural in software, wired to a broker API, and staffed by LLM agents in exactly three roles. Reader (turn the library and the literature into registered hypotheses with written priors). Implementer (write the event code, the spec test and the run script against a validated tool registry). Critic (an adversarial reviewer in a fresh context that never saw the run). Everything that touches an outcome, a size, an order or a kill switch is deterministic code the LLM cannot call without a ledger row, and the LLM never emits a trade.

Five findings from the 2025–2026 literature drive that shape, and each one is a reason the operation looks the way it does.

1. LLMs used as direct trading agents are unstable and their reported Sharpes are not deployment evidence. They flip actions between adjacent steps even under deterministic decoding, their reported advantages deteriorate on twenty years and a hundred symbols, and their timing is wrong in both directions (too timid in bulls, too aggressive in bears) [Zhang et al. 2026, AlphaForgeBench, Li et al. 2025, FINSABER, Ye et al. 2026, The Alpha Illusion]. So the LLM is a researcher, never an executor.
2. Autonomy inflates the trial count. An agent that proposes, backtests and refines in a loop runs dozens of implicit backtests before a human sees a number, and if the reported result is not deflated by that search the agent's productivity is a bias amplifier. The fix is a trial ledger that every evaluation writes into by construction, so the Deflated Sharpe Ratio is indexed to the agent's own search [Gençay 2026]. This repo's arm-by-block accounting is that ledger. It needs to become a database the run function writes to before it returns a number.
3. Deflation does not catch leakage. A planted look-ahead oracle with a Sharpe of 35 passed DSR 1.00 and PBO, so leakage-safety has to be structural. The agent composes strategies only through registry-validated tools whose feature space excludes look-ahead, and a text instruction to "avoid look-ahead" is a weak guardrail [Gençay 2026]. In the same suite every LLM-discovered strategy across two frontier models, 100-candidate searches and five repeated runs failed certification while passive premia passed with intervals excluding zero. Prompting the model to be careful is not a control. The tool surface is.
4. A discovery system is itself a research process that can get lucky once, so it has to be backtested as a system, re-executed at a sequence of historical decision dates under the information available then, not scored on a single output [Pan, Ding and Giesecke 2026, Agentic Empirical Asset Pricing, principles P1–P3]. The reference architecture there separates generator (hypothesis and code) from a sealed statistical gate (nine independent criteria in SEADS, a t ≥ 3 floor with a live Bonferroni bound on the cumulative candidate count) and treats the gate's verdict as evidence rather than the generator's opinion of itself. Same thing here. The critic never sees the run, and the gate is code.
5. Memorisation is a look-ahead channel. An LLM trained through 2024 already encodes how 2023 moved, in-sample accuracy rises with contamination while out-of-sample accuracy falls, and multi-agent trading systems are poisonable through any text channel they ingest [Roy et al. 2026, MemGuard-Alpha, "Summoning the Oracle" 2026, "Poisoning Agentic Alpha" 2026]. So the LLM never touches an outcome series, never reads a return before registration, and every external text (news, vendor pages, forum posts) is data, never instruction.

The result is an operation with four layers, the same four as the plan, where the LLM lives in Layer 2 and the desk's money lives behind three deterministic gates. Whether the options book has anything to hold is a separate question, and §5 answers it from the record and the literature together. Today the honest answer is that the book is empty. The S21 run of the same night (§5, the postscript) killed both of the index-premium refinements the literature offered, so the unconditional S7 put spread runs through the paper quarter as the reconciliation vehicle only, with no money, and the operation's first year is the research line, the build order and the journal.

## 1. What was already settled, and what this pass adds

The record has fourteen studies, thirty counted directional rules and six family counts, and every squeeze object, the cross-sectional straddle sorts, the pre-earnings straddle, gamma-gated index premium, the ETF trend book and the overnight index hold are dead or blocked on this lake (`CLAUDE.md` §4, MASTERPLAN §3). The post-earnings short replicated out of sample and waits on a measured borrow. The 2026-09-07 plan set the thesis (capacity niches, holding period of five days to three months, overnight session, vol-managed sizing, process as the product, the operator as a candidate signal) and the S15–S20 program. QDP §5 wrote the autonomous-system architecture with the LLM out of the trade loop, the kill switches from Pardo and Chan, and the paper-versus-backtest reconciliation as the first kill switch.

What this pass adds is the missing middle. Nobody had written down how LLM quants run the research line without turning it into a data-snooping engine, which broker can actually carry an options book in 2026, what the paper rung has to be given what the brokers' sandboxes really do, and what it costs per month. Those are §§3, 6, 7 and 8.

## 2. What the literature says about LLM quants, finding by finding

**Direct LLM trading agents.** The named systems (FinMem, FinAgent, TradingAgents, QuantAgent, FinCon) report headline Sharpes that would matter on a desk, and the audits say the numbers cannot yet be separated from temporal contamination, unmodelled frictions, short-window Sharpe uncertainty and narrative fitting [Ye et al. 2026]. When LLMs emit trades directly they show extreme run-to-run variance and irrational action flipping, attributed to stateless autoregression and the continuous-to-discrete action mapping, which is why AlphaForgeBench reframes the LLM as a quantitative researcher producing executable factors and lets deterministic code trade them [Zhang et al. 2026]. FINSABER ran the published LLM timing strategies over two decades and a hundred-plus symbols and the advantages deteriorated [Li et al. 2025]. Thirty studies were audited for execution assumptions and architecture was reported more consistently than the assumptions a reader needs to judge the result [Yao and Zheng 2026]. A survey of agent papers found a median test window of 1.3 years [Ding et al. 2024]. Read together with the record's own finding that the daily rules are edgeless, the conclusion is that there is no LLM in the trade loop, ever.

**LLM factor and strategy mining.** The alpha-mining line (AlphaAgent, RD-Agent(Q), QuantaAlpha, Chain-of-Alpha, CogAlpha, Hubble, AlphaCrafter, FactorEngine) reports IC gains and excess returns on A-share and S&P universes [Tang et al. 2025, Li et al. 2025, Han et al. 2026, Shi et al. 2026, Yuan et al. 2026]. The useful design ideas transfer. AST-based originality checks against the existing factor set so the agent does not restate one idea a hundred ways, hypothesis-to-factor semantic alignment so a factor must match its stated economic rationale, complexity caps, family-aware diversity, a domain-specific operator language with an execution sandbox rather than free code, and structured search memory of which edit motifs failed [Tang et al. 2025, Shi et al. 2026, Hubble, Yu et al. 2026, AlphaMemo]. The audits say the reported numbers rarely carry multiple-testing correction indexed to the search and the evaluation is often a single static split [Zhang et al. 2025 survey, Pan, Ding and Giesecke 2026]. One paper shows that an admitted set from a "rigorous" system had an effective independent count of 3.5 factors among 94 nominal admits because one ingredient was held fixed and the second varied across a long list [Pan, Ding and Giesecke 2026, Appendix]. That is the S13 assembly line's failure mode in a different costume, and the reason family accounting counts arms, not names.

**Honest evaluation of agent output.** Gençay's system is the closest published thing to what this repo does and the results are the calibration. Costs of 1 bp commission, 2 bp spread, square-root impact and 50 bp borrow. Design windows of five and ten years, held-out windows of four and nine years, and the nine-year window was chosen because a Sharpe of 0.7 needs about nine years to certify at conventional levels and four years cannot certify a moderate edge at all. Registry-validated tool calls were valid 99 of 100 times for gpt-4.1 and 80 of 100 for claude-sonnet-5, against 0 of 60 for a JSON-emitting critic without in-loop validation. Every LLM-discovered strategy failed certification against the agent's own recorded trial count, and the failure modes (selection luck, predicted rank degradation, out-of-sample collapse) were each caught by the instrument built for them. A pre-registered hypothesis at N = 1 faces almost no deflation, so the framework rewards hypothesis-driven design over brute search [Gençay 2026]. The AEAP paper adds the outer loop. Re-execute the discovery process at a sequence of historical decision dates with a fixed-length in-sample window and score whether the process adapts rather than got lucky once [Pan, Ding and Giesecke 2026].

**Backtest overfitting, restated for the swarm.** Seven configurations are enough to find a two-year backtest with Sharpe above 1 when the true Sharpe is zero, so the minimum backtest length grows with the number of trials [Bailey et al. 2014, López de Prado 2013]. The Deflated Sharpe Ratio and the probability of backtest overfitting via CSCV are the corrections [Bailey and López de Prado 2014, Bailey et al. 2016]. Across 215 bank alternative-beta strategies the median deterioration from backtest to live Sharpe was 73 % and it was worst for the most complex [Suhonen, Lennkh and Perez 2017]. Across 888 Quantopian algorithms the backtest Sharpe explained less than 2.5 % of out-of-sample variance while drawdown, volatility and hedging features predicted it far better [Wiecki et al. 2016]. The published-anomaly haircut is 26 % out of sample and 58 % post-publication [McLean and Pontiff 2016, in the 2026-09-07 plan]. The repo's 40–50 % Sharpe haircut and the t ≥ 3 floor for real money sit inside that evidence.

**Memorisation and poisoning.** In-sample accuracy of LLM signals rises with training-data contamination (40.8 % to 52.5 %) while out-of-sample accuracy falls (47 % to 42 %), and cross-model disagreement on training cutoffs separates memorised from reasoned signals [Roy et al. 2026]. Backtesting an LLM on history inside its pre-training window is unreliable by construction ["Summoning the Oracle" 2026]. Multi-agent trading systems can be steered by adversarial text across roles and architectures ["Poisoning Agentic Alpha" 2026]. For this desk the consequence is simple. The LLM proposes events and features from doctrine, never from a return series, and it never reads the outcome of a run it registered. The outcome goes to a different agent, in a fresh context, that did not write the hypothesis.

## 3. The operation. Who does what, and what the LLM cannot do

### 3.1 The org chart

A hedge fund has a research desk, a risk desk, an execution desk, an operations desk and a portfolio manager. Here is who fills each seat and the one thing they are forbidden to do.

| Seat | Filled by | Does | Cannot |
|---|---|---|---|
| Portfolio manager | Charles | Rules on gate values, sizing, what to run next, what a chart means, every go-live | Nothing is forbidden. Everything is his. |
| Reader | LLM (Claude Code session, research context) | Turns the library, the record and cited literature into a registered `HYPOTHESIS.md` with items (a)–(o), a written prior in bp per bet at the 50 % rung after the publication haircut, and the family it charges | Read any outcome series, any RESULTS file of the study it registers, or any return computed after registration |
| Implementer | LLM (Claude Code session, code context) | Writes the event code against the tool registry, the `test-spec` command with negative cases, the event-rate report and the chart-conformance sample | Call the outcome function. Change a registered event after registration except by a dated amendment above the outcomes |
| Evaluator | Deterministic code (`research/<S>/code/run.py` through the registry) | Computes outcomes at three rungs and three cluster units, writes the trial ledger row before returning anything, computes PSR, DSR at family N, PBO by CSCV, stationary-bootstrap intervals | Run without a ledger row. Run on the holdout without the operator's row |
| Critic | LLM, fresh context, no memory of the run | Adversarial review of the registration, the code and the RESULTS against the template and the doctrine, in the manner of `docs/PROGRAM_AUDIT_2026-09-04.md` | Propose a re-cut. Its output is a list of defects and a verdict, never a new arm |
| Risk desk | Deterministic code, YAML config with operator-set numbers | Slot cap, correlation cap, earnings exclusion, vol-target sizing, CPPI sub-accounts, daily loss limit, the Pardo profile-drift bands | Be edited by an LLM. Any change is a git commit the operator signs |
| Execution desk | Deterministic code against the broker API | Turns target positions into limit orders at the registered rung, times entries against the underlying's move, logs quote and fill for every leg | Cross the spread by default. Trade a name or structure not on the registered list |
| Operations | Deterministic code plus one LLM role | Ingest, health checks, reconciliation of paper trades to theoretical trades, drift metrics. The LLM writes the morning brief and the journal synthesis with zero verdicts | Hold a credential. Change a gate |

The three LLM seats are separated by context, not by prompt. The Reader and the Implementer can be the same session, the Critic never is. That is the AEAP separation of generator from gate [Pan, Ding and Giesecke 2026] and the Alpha Illusion's "LLMs as auditable information interfaces upstream of independent calibration, risk and execution" [Ye et al. 2026], and it is how the audit of 2026-09-04 was run.

### 3.2 The tool registry (leakage inexpressible)

Today the studies are Python scripts that read the lake directly. Any script can read tomorrow's bar. The registry replaces that with a small typed surface the Implementer composes against, in the manner of Gençay's `add_feature`, `add_node`, `add_signal_term`, `select_strategy`, `finalize` [Gençay 2026]. For this repo the surface is

| Tool | What it does | What it cannot do |
|---|---|---|
| `lake.bars(universe, start, end, adjusted=True)` | Split-adjusted daily bars from the frozen lake, content-fingerprinted | Return a row dated after the study's `asof` |
| `lake.chain(symbol, date)` | The strike chain at the 15:46 snapshot for that date | Return a later date's chain |
| `features.<name>(window, ...)` | The registered feature library (S9's 109 columns, the S2 label, the S4 realised-vol statements, the Simpler specs as clean-room functions) with non-negative shifts only | Reference a feature not in the registry. Shift forward |
| `event.define(condition_graph)` | An event as a graph over registered features, evaluated at bar close | Read the outcome series |
| `exit.grid(...)` | The S3 exit ladder and the 54-cell S12 grid | Be modified per study |
| `cost.rungs()` | mid, 25 %, 50 %, touch, plus commission and borrow at declared rungs | Be overridden below the declared headline |
| `run.outcomes(study_id, arm_id, block)` | The evaluator. Refuses unless `ledger.row(study_id, arm_id, block)` exists and the block is not the holdout | Be called by the Reader's context |
| `ledger.row(...)` | Appends an arm × block row with the family count before any outcome | Be deleted |

S10's "the surface command refuses without a ledger row" (2026-09-06) is the precedent. Generalise it to every study and the ledger becomes complete by construction rather than by diligence, which is what makes DSR at family N honest [Gençay 2026]. A registered leaky family (tomorrow's return, available today) stays in the registry but outside the agent-selectable set, exactly as in E1, so the guardrail can be tested rather than asserted.

### 3.3 The evaluation gate, as code

The gate the repo already writes in prose becomes a function with these criteria, evaluated in this order because the cheap ones reject most candidates.

1. Spec conformance. `test-spec` passes with at least one negative case, the event rate is reported, and where a chart exists the conformance sample is filed (template item (o)).
2. Three rungs and three cluster units, headline at 50 % of the quoted spread, never iid alone (CLAUDE.md §3).
3. PSR ≥ 0.95 and DSR ≥ 0.95 at the family's running N with the trial variance filled at run time (template §5).
4. PBO by CSCV on the arm matrix of the family's design-window returns, reported beside DSR [Bailey et al. 2016].
5. The paper gate (DG-11) for paper admission, the full gate (t ≥ 3, DSR at family N) for money.
6. The outer loop. Before any sleeve reaches paper, re-run its discovery at three earlier decision dates on a fixed-length window and report whether it would have been admitted then [Pan, Ding and Giesecke 2026, P2]. A sleeve that would only have been found in the last window is a single lucky draw.

### 3.4 The Critic's brief

The Critic is a fresh Claude Code session given the registration, the code, the RESULTS and the template, never the conversation that produced them. Its task is the four-lens audit (methodology, direction, desk, consistency) and its output is a defect list with a verdict. It is asked, in this order, whether the event implements the spec it cites, whether the pass branch was reachable on the span used, whether any outcome was computed before the ledger row, whether the family count is right, whether the three rungs and three units are present, whether the prior was written before the run, and whether the writing quotes a daily result as if it covered intraday. It does not propose arms. That rule exists because a critic that proposes is a second generator, and two generators against one gate doubles the search.

### 3.5 The Reader's brief

The Reader gets the library, the record and the Consensus tool. It writes the HYPOTHESIS with the prior in basis points per bet at the headline rung after the McLean–Pontiff haircut, names the family and its running count, and states what kills it. It is forbidden the outcome series. Its productivity is capped by the family count, not by tokens. Under the current gates every registration costs the family a trial and raises the deflation threshold for everything after it, so the Reader's job is to register fewer, better-grounded hypotheses, each with a stated economic mechanism the literature supports. The alpha-mining literature's originality and alignment checks apply here as a rule of thumb. A new hypothesis must differ in mechanism, not in parameter, from every open and dead one in the family, and the Critic checks that.

## 4. The LLM as a signal, and where it earns its keep

The literature is not uniformly negative. Three uses survive honest evaluation and each one has a place here.

1. Reading. Turning doctrine, filings and papers into testable events is what the models are good at, and the fine-grained task decomposition that improved risk-adjusted returns in a leakage-controlled Japanese-equity test was a decomposition of analysis, not of execution [Miyazaki et al. 2026]. The Reader seat is that.
2. Code. The benchmarks say frontier models can scaffold a backtester and generate executable strategies, and the failures are in operationalising trading logic and API semantics rather than syntax [Srivastava et al. 2025, Market-Bench, Khoroshilov et al. 2026, QuantCode-Bench, Wang et al. 2026, BacktestBench]. That is why the Implementer writes against a registry with typed schemas and in-loop validation rather than free code, and why `test-spec` with negative cases is mandatory.
3. Critique. The alpha-mining work uses an LLM judge for hypothesis-factor alignment and an LLM reviewer for expression pruning, and the effect is fewer, more interpretable candidates [Tang et al. 2025, Chen et al. 2026]. The Critic seat is that, with the additional rule that it never proposes.

Where the LLM does not earn its keep is anywhere a number is produced or a decision is taken. Not sizing, not gates, not orders, not the morning verdict. QDP §5 already says this. The literature since then has only strengthened it.

## 5. The options book. What it can hold on this evidence

The operator asked for an options operation. The record and the literature together say what an options book can hold at retail fills, and it is less than the course material promises.

**What the record measured and killed.** Every daily squeeze object (S1, S1b-v2, S10, S12, S13's squeeze rules). Cross-sectional delta-hedged straddle sorts at 20–25 % of premium per monthly round trip (S8). The pre-earnings straddle at 15.4 % of premium per round trip against a 3 % gross prior (S11). Gamma-gated index put-spread selling, wrong sign 2016–2021 and nothing after (S7). Unconditional index premium ≈ 0 at realistic fills after 2021 (S7). These are the desk's numbers at the desk's costs and they bind.

**What the literature says survives, and at what price.**

| Sleeve | Evidence for | Evidence against, or the cost | Retail reading |
|---|---|---|---|
| Index put-writing and buy-writing (PUT, BXM, WPUT, CNDR) | All six Cboe S&P option-writing indices positive alpha over 35 years [Black and Szado 2022]. PUT Sharpe 0.65 vs 0.49 for the S&P over 32 years, WPUT max drawdown 24 % vs 51 % [Bondarenko 2019]. Options-based funds matched the S&P 2000–2014 at lower risk after fees [Black and Szado 2016]. Two-percent OTM one-month covered calls added about 2 points a year at lower risk 1990–2005 [Hill et al. 2006] | The put returns are not inconsistent with Black–Scholes and simple stochastic-vol models without risk premia [Broadie, Chernov and Johannes 2009], though a later sample rejects that [Chambers, Foy, Liebner and Lu 2014]. The advantage disappears with two-month calls and writing at the bid adds to the losses [Kapadia and Szado 2007, 2012]. The tradable VRP was not different from zero on the S&P 2006–2020 [Heston et al. 2023] and the record found ≈ 0 after 2021 (S7) | Ballast, not a profit centre. A registered structural sleeve at the ORATS cost rungs (75/66/56/53 % of width by leg count plus $1), sized to a vol target, with the expectation written down as Sharpe 0.3–0.5 and a −25 to −35 % drawdown. One trial on the index-premium family (now 6) |
| Conditional writing (sell when VIX is elevated, or size by the term-structure slope) | The premium is higher at elevated VIX and a conditional seller beat both the market and continuous selling 1990–2018 [Malkiel, Saha and Grecu 2018]. VIX term-structure SLOPE predicts straddle and variance-swap returns [Johnson 2017]. A managed short straddle on the term-structure shape reports a variance-risk-adjusted alpha near 20 % [Lehnert 2025]. A PCR-conditioned writer beat VIX-conditioned writing in Taiwan [Lo et al. 2025] | Single-study effects on one index each, undeflated. S7 tested one conditioning variable (gamma sign) and it was wrong-signed | One registered arm per conditioning variable, with the unconditional sleeve as the control, never as a batch. The slope variable first because it has the most independent support |
| Ultra-short index put-writing (0–5 DTE SPXW, far OTM, hybrid Kelly/VIX sizing) | Reported superior risk-adjusted returns 2018–2024 with drawdown control from sizing [Wysocki 2025]. A twelve-month 0DTE iron-condor test was profitable [Perz 2024] | Retail loves 0DTE and the question of whether it should is the paper's title [Beckmeyer, Branger and Gayda 2023]. Pricing-kernel restrictions from 0DTEs leave no feasible pseudo-arbitrage after costs [Chong, Todorov and Zhang 2026, JF]. The record's horizon floor argues against the intraday premise before the data does (HORIZON §5a). Needs opening quotes the lake does not hold (S19 blocked, DG-6) | Parked. The 0DTE playbook stays a discretionary document. No registration until the minute lake exists and S5 arm (D) is read |
| Single-name delta-hedged writing, characteristic-sorted | Sharpe above two after costs in the published sample [Cao, Han, Tong and Zhan 2017]. Delta-hedged returns lower on high-retail names, which is a lottery premium [Choy 2015]. Options on attention names (daily winners and losers) overvalued, 2.9 % a month alpha on the loser-stock portfolio [Choy and Wei 2020] | Dead at this desk's spreads (S8, −20 to −25 % a month at 50 % of spread). The cost floor is 20–25 % of premium per monthly round trip plus 1 % per daily hedge | Dead unless the journal's measured fills come in near mid on liquid names. Then S8 A3 reopens at the measured rung as one trial |
| The post-earnings short (S15) in option form | S15 replicated out of sample (+64 bp per bet, 3/3 years) and is dead only on the declared 3 % borrow. Straddles bought before announcements are profitable conditional on high ex-ante risk premia and unprofitable unconditionally [Liu, Tang and Zhou 2023]. Option traders already incorporate the prior surprise [Govindaraj, Liu and Livnat 2012] | A synthetic short (long put, short call) embeds the borrow through put-call parity, so it does not escape the borrow, it pays it through the spread. Options trading in penny-pilot names eliminated PEAD there [Li 2024] | The borrow check stays the first action (§4a). If it comes in at or under 0.5 %, the stock form is the trade. The option form is a second registration only if the journal shows put spreads filling near mid on liquid names (the "liquid third" reading of S15 was withdrawn by the 2026-09-12 data audit) |
| Overnight index option selling (S19) | Delta-hedged S&P option returns −1 % overnight and +0.3 % intraday [Muravyev and Ni 2020] | No opening quotes in the lake. Buying them is DG-6 under the freeze | Blocked. The one data purchase that opens a new sleeve, priced in §7 |

**The sizing and execution rules that cost no trial.** Scaling exposure by trailing realised variance raises the Sharpe of the market and of every factor [Moreira and Muir 2017] and it is the operation's default for long-beta and directional sleeves. It is not the default for premium sleeves. S21 A2 measured it on the S7 put spread the same night and it lowered the Sharpe by 0.55 and doubled the drawdown, because a short spread's return per unit of capital at risk rises with implied volatility (VIX terciles 0.028, 0.061, 0.186 per trade) and inverse-variance sizing shrinks the trade exactly when it pays. Premium sleeves are sized by a fixed fraction of capital at risk with a drawdown cap. Conventional vol targeting can fail and raise drawdowns in global equities, and adjusting only in the extremes of the volatility distribution is what consistently helped [Bongaerts, Kang and van Dijk 2020], so the rule is conditional, and S16's inverse-variance lead (positive on six of six series) is the desk's own evidence for it. Retail with simple one-sided option positions lose to the rest of the market, and selling volatility is the most successful style for both retail and institutions in account-level data [Hu, Kirilova, Muravyev and Ryu 2023]. Retail prefers weekly options with an average bid-ask spread of 12.6 % and loses on average [Bryzgalova, Pavlova and Sikorskaya 2023]. Payment for order flow is large in single-name options and retail receives worse prices from the designated market makers who pay it [Ernst and Spatt 2022]. Effective spreads are a third smaller than quoted for the average trade and five times smaller for traders who time executions against the underlying's recent move [Muravyev and Pearson 2020]. Those last three are execution rules the deterministic desk can follow. No weeklies unless the sleeve is an index sleeve at index spreads. Resting limit orders inside the quote, placed when the underlying has just moved in the direction that makes the option cheaper to buy or richer to sell. Route where the fill data says fills are best, which the journal measures.

**The honest state of the book.** Nothing measured on this lake is admissible to paper today. The unconditional index put spread was S7's control and it is already measured on both blocks (Sharpe 1.24 on 2016–2021, −0.09 on 2022–2024 at the 50 % rung), so re-registering it would be a re-cut. What the literature offered on top of it was two refinements, a term-structure gate and vol-managed sizing, and S21 tested both on S7's own trade table the night this blueprint was written. **Postscript, 2026-09-12 late.** Both are dead on train. The contango gate is inside zero at every rung and every cluster unit (−0.0045 per unit of risk at half) and the 19 weeks it removes are the ones that paid. The sizing rule is wrong-signed (ΔSharpe −0.55, day and week intervals excluding zero, drawdown −3.8 to −7.8 units). Index-premium family 8, validation unopened, `research/S21-term-structure-index-premium/RESULTS.md`. The one variable that sorts the table monotonically is the level of implied volatility, and a VIX-level gate [Malkiel, Saha and Grecu 2018] is the only candidate left on this family with a written prior. It is not registered. Its question is the drawdown, since it would spend its money in the same stress weeks that produce the full-loss bunches. So the operation is the research line, the build order and the journal, as the 2026-09-07 kill criterion says, and the S7 A1 structure goes through the paper quarter as the reconciliation vehicle with no money.

## 6. Brokers. What each one can carry in September 2026

| | Alpaca | tastytrade | Interactive Brokers (reference) |
|---|---|---|---|
| Equity and ETF options | Yes, API-first, Level 3 multi-leg (`order_class: mleg`) in paper and live. Every short leg must be covered inside the same order. No equity legs in a multi-leg order [Alpaca docs] | Yes, full multi-leg, futures options too [tastytrade docs] | Yes |
| Index options | Live via API from 2026-09-02. SPX, SPXW, VIX, VIXW, DJX, XSP, cash-settled, more promised [Alpaca blog, Finance Magnates]. NDX not listed at launch | Yes, SPX, NDX, RUT and the rest | Yes |
| Commissions | Equity options commission-free with regulatory pass-through, index options $0.50 per contract plus exchange fees [Alpaca] | $1 per contract to open, $0 to close, $10 cap per leg on equity options. Index options $1 to open, $0 to close. Futures options $1.25 each way [tastytrade pricing] | $0.65 per contract, $1 minimum (HORIZON §1) |
| Paper environment | Full paper account with multi-leg and index options. Fills ignore available liquidity (HORIZON §1), so it proves plumbing and expiration logic, not fills | Sandbox with no market data (quote endpoints return 502), synthetic fills (market orders fill at $1, limits under $3 fill at once, limits at $3 or more never fill), resets every 24 hours, separate OAuth credentials [tastytrade sandbox docs] | Paper does not model penny fills (HORIZON §1) |
| Market data | OPRA options quotes and chains with Greeks through the data API, real-time on the paid plan | dxLink streaming quotes and Greeks with the account | Yes, subscription |
| Borrow and locates | Not exposed as a fee schedule | Hard-to-borrow status in the platform, the thinkorswim-style check the S15 row asks for | Stock loan rates by API, the cleanest measured borrow |
| LEAN brokerage plugin | Yes (QuantConnect docs) | Yes (QuantConnect docs, `Lean.Brokerages.tastytrade`) | Yes |

Reading. Alpaca is the API-native choice and, since this month, it can carry an SPX sleeve at $0.50 a contract, which for a four-leg condor at ten contracts a side is $20 a round trip against tastytrade's $40 to open. tastytrade is the better options desk for a human (its platform, its hard-to-borrow display, futures options) and its live API is complete, but its sandbox cannot be a paper rung for an options system because it has no quotes and fills on a rule that has nothing to do with the market. The choice therefore is Alpaca for the systematic book and tastytrade or thinkorswim for the discretionary desk and the borrow check. Neither paper environment models option liquidity, so the paper rung is our own fill simulator (§7.3). Interactive Brokers is the fallback if Alpaca's index-options liquidity or fill quality disappoints in the journal, and the only one of the three with a measured borrow rate by API.

## 7. The stack, service by service

### 7.1 Data

| Layer | Service | What it gives | Cost | Status |
|---|---|---|---|---|
| Research lake (frozen) | The 703 mirror on S3 plus Athena `quant_brain` | EOD strikes and IV 2015 to 2026-06-24, bars to 2026-07-03, index 1-minute bars 2023 to 2026-07, the S-study rebuilds | AWS storage and Athena scans, tens of dollars a month | Done, frozen (QDP §7) |
| ORATS | Dashboard Basic (held) and the Data API tier | The smoothed surface, cores, earnings-effect removal, the backtester as a cross-engine check at 75/66/56/53 % fills, EOD since 2007, 1-minute since 2020 | Dashboard $99 a month held. Data API Delayed about $99–199 a month depending on tier, Live $199, Live-Intraday $399 (PLATFORM_MAP, FlashAlpha 2026). Verify the current sheet | The token sits under another login. Resolve which account carries it (PLATFORM_MAP §3) |
| SpotGamma | Held | Dealer-gamma levels, HIRO, TRACE. No API. The 5,020-symbol daily export is a click | Held | The S2 label reproduces its regime at 95 %. It is a discretionary input and a conformance oracle, not a research feed |
| TrendSpider | Held | Conformance oracle for the Simpler ports, the intraday single-name testbed (T14), webhooks | Held | Never the evidence engine |
| Massive (formerly Polygon) | Options Starter or above | Chains, trades, quotes, Greeks and IV, flat files, EOD free at 5 calls a minute, paid from $29 a month [FlashAlpha 2026] | $29 to $199 a month | The stock and index bars in the lake already come from Massive flat files |
| Theta Data | Free tier, then Standard | Options trade and quote history with a local terminal, the cheapest route to opening quotes for S19 and to intraday chains for S5 (D) | Free to about $80 a month for options history at the individual tiers. Verify | The one purchase that unblocks S19. DG-6 |
| Databento | OPRA Pillar, usage-priced | Full-depth OPRA quotes and trades for the day the journal needs to audit a fill | Pay per query, cents to dollars a day | Not for research under the freeze. For fill audits only |
| Broker data | Alpaca OPRA feed on the paid plan, tastytrade dxLink | Live NBBO for the fill simulator and the execution desk | Alpaca about $99 a month for the options data plan. Verify | Required for the paper rung |

### 7.2 Engines

Keep the study engine the repo has. Python 3.11 in `~/.venvs/quant-brain-py311`, pandas and pyarrow on the frozen lake, one script per study through the registry of §3.2. It is deterministic, it is hashed, and it already implements three rungs and three cluster units. Add three things.

1. A second engine for paper-and-live parity. QuantConnect's LEAN is open source, backtests options with chains and Greeks, and has brokerage plugins for both Alpaca and tastytrade, so the same strategy object runs the paper account and the live account [QuantConnect docs]. Use it as the execution harness only. The evidence stays in the study engine and LEAN's backtest is a reconciliation check, the way QDP §5 already uses ORATS's backtester.
2. A fill simulator (§7.3). No open-source options backtester models fills at a chosen fraction of the live spread with a timing rule against the underlying, and the brokers' paper accounts do not either, so this is written in-house. It is small.
3. A trial-ledger database. Today the ledger is markdown. Make it a SQLite or DuckDB table the evaluator writes to before it returns, with the markdown rendered from it, so the family count is a query and the DSR threshold is computed, never typed.

Open-source candidates I considered and set aside. Optopsy (options-only, EOD, no fill model, thin), Backtrader (options are second-class, the QuantCode-Bench target and its failure modes are documented), vectorbt (fast but not an options engine), NautilusTrader (excellent event-driven core, options support is not where the lake is). None replaces the repo's engine. LEAN is the only one worth adding, and only for the broker side.

### 7.3 The paper rung, since the brokers cannot supply it

The paper rung's purpose in this program is reconciliation, not P&L (QDP §5, Chan). It ends when the system's paper trades match the backtest's theoretical trades line by line with differences explained by modelled costs and delay, and when the operational timing is proven. Both brokers' paper accounts prove plumbing and expiration logic. Neither proves fills. So the paper rung is two things running side by side for one quarter.

Shadow book. Our own simulator takes the live NBBO for every leg at order time from the broker feed, applies the registered rung (headline 50 % of the quoted spread), applies the execution timing rule (the order rests inside the quote and is deemed filled when the NBBO crosses it, with a time-out), and logs quote, deemed fill, and the counterfactual mid and touch. Its trades are diffed nightly against the study engine's theoretical trades.

Broker paper. The same target positions go to Alpaca paper as real multi-leg limit orders so that order construction, margin under the universal spread rule, assignment and expiration handling and the state machine are exercised. Its fills are recorded but never used as evidence, because they ignore liquidity.

At the end of the quarter the journal holds a fill distribution per structure and per name tercile. That distribution sets the cost rung for the small-live rung, and it is the number every dead-on-cost study (S8, S11) has been waiting for.

### 7.4 Orchestration, hosting, monitoring

Orchestration. The research line stays in Claude Code sessions on the Mac against the repo, because that is where the library, the skills and the record are, and because the three LLM seats are three sessions with different contexts. The Claude Agent SDK is the way to make the seats programmatic when the operator wants the Reader and the Critic to run on a schedule, with hooks that block any tool outside the registry and a subagent per seat with its own context [Anthropic Agent SDK docs, 2026]. Nothing in the trade loop calls a model. The trade loop is a Python service on a schedule (0630 ingest, 0700 compute, 0730 risk gates, 0745 orders, 1540 manage, 1630 journal, QDP §5) under systemd or Prefect.

Hosting. An AWS EC2 instance in the same account as the 703 mirror (99.5 % single-instance SLA, HORIZON §1) for the trade loop and the fill simulator, with the Mac as the research machine. Residential broadband is two nines and is fine for the research line and fatal for an intraday loop, which is one more reason the book is weekly or slower. Budget $30–80 a month for a small instance plus storage.

Monitoring. Health checks on every scheduled step with a dead-man's switch (Healthchecks.io or a cron mail), Grafana or a plain dashboard on the profile-drift statistics (the fifteen Pardo statistics with the 50–150 % bands, QDP §5), and a push notification for any kill switch. The kill switches are QDP §5's, unchanged. Daily loss, consecutive-loss suspend, drawdown from peak at two to three times the walk-forward drawdown scaled by range, data staleness, a fill outside the expected-slippage band, and the paper-versus-backtest reconciliation as the first switch at every rung.

Secrets. The broker keys, the ORATS token and the AWS profile live in the OS keychain or Secrets Manager and are read by the trade loop only. No LLM session holds one (CLAUDE.md §2).

### 7.5 What it costs

Incremental to what is held today, roughly. ORATS Data API $99–199, Massive options $29–199, Theta Data $0–80, Alpaca options data about $99, AWS $30–80, Claude usage for three seats on a research cadence $100–300. Call it $350–950 a month on top of the current subscriptions, with the Theta Data and Massive lines optional until DG-6 is ruled. Against that, Alpaca's index options at $0.50 a contract make a ten-lot condor cost $20 a round trip, which at a weekly cadence is about $1,000 a year in commissions before exchange fees. The commission is not the cost. The spread is, and that is what the fill simulator measures.

## 8. Build order, twelve weeks, each step with a gate

| Week | Build | Gate to pass before the next step |
|---|---|---|
| 1 | **Done 2026-09-12 (later).** `qb/ledger.py` parses every ledger, builds `lake/ledger.sqlite`, and `require_row` is called by S15, S16, S18 and S21 before any outcome; `research/FAMILIES.json` carries the charges | Passed: `python -m qb.ledger check` reproduces 36 / 30 / 7 / 8 / 6 / 2 / 0 (straddle reconciled the same night as the alias of cross-sectional; earnings-event at 0) |
| 2 | **Done 2026-09-12 (later), with S16 as the reference instead of S15.** `qb/lake.py`, `qb/features.py`, `qb/plan.py`, `qb/outcomes.py`, `qb/engine.py`; the leaky family registered outside the selectable set; the E1 oracle rejected by validation and, through the sandbox engineer path, posting Sharpe 10.2 | Passed: S16 A1 train reproduces through the registry to 1e-6 bp and 1e-9 on the Sharpe (`qb/tests/test_registry.py`). S15 is an event study on single names with borrow and is ported when the engine gets an event archetype |
| 3 | Done the same night, 2026-09-12. S21 registered as the two literature refinements on S7's fixed structure (the contango gate, inverse-variance sizing), two trials on the index-premium family, run on train. Both dead, the sizing arm wrong-signed. The unconditional S7 A1 structure is the paper-quarter reconciliation vehicle, no money | The Critic reads S21's registration and RESULTS in a fresh session when the seat exists (week 4) |
| 4 | **Done 2026-09-12 (later).** `skills/research-critique/SKILL.md`, the subagent definition (`docs/claude-agents/critic.example.md` → `.claude/agents/critic.md`), two calibration runs on the pre-amendment S1b | **Passed.** With every hint redacted, a fresh-context Critic found the encoding error as F1 BLOCKING with the inequality and the transition inventory (`skills/research-critique/calibration/`). The S21 pass is owed at the next session that has the seat installed |
| 5 | The fill simulator against the Alpaca options feed. Log a week of NBBO on the S21 legs with no orders | The mid, 25 %, 50 % and touch series agree with the lake's snapshot spreads within the study's tolerance |
| 6 | LEAN harness with the Alpaca brokerage plugin in paper. S21 as the strategy object. Alpaca paper account funded | The paper trades reconcile line by line with the study engine's theoretical trades for the week |
| 7–8 | The risk desk as YAML plus code. Vol target, CPPI sub-account, slot cap, the Pardo profile and its bands written from the S21 train profile. The operator sets every number | A synthetic drawdown trips the switch at the written level |
| 9 | The journal as a table with the fill fields (`journal/TEMPLATE.md`), written by the trade loop and by the operator's discretionary trades alike. The borrow check on twenty post-earnings names (§4a action 1) | Fifty rows |
| 10 | The outer loop. Re-run S21's registration at three earlier decision dates with a fixed ten-year window | S21 would have been admitted at all three, or the sleeve does not go to paper |
| 11 | The Reader as a scripted seat with the Consensus tool and the library, producing one registration a fortnight at most, each with a mechanism the Critic must find distinct. **Brief drafted 2026-09-12 (late): `skills/study-registrar/SKILL.md`, the proposal ledger `research/PROPOSALS.md`, the subagent definition `docs/claude-agents/reader.example.md`; the pre-registration read by the Critic is now part of the order (no ledger row before the Critic has read the draft)** | Its first registration passes the Critic without a defect at the "distinct mechanism" test. **Not yet run; the two calibration runs are specified in `skills/study-registrar/calibration/README.md`** |
| 12 | Paper quarter starts. S21 in the shadow book and in Alpaca paper. S15 reopens as directional 31 if the borrow check came in at or under 0.5 % | The DG-11 gate on the paper quarter's fills, read at the end of the quarter, not before |

After the quarter, the ladder is the one QDP §5 wrote and Chan justified. Paper for reconciliation, then small live at a size whose worst historical day is tolerable, because data-snooping bias is usually discovered only with real money at small size, then Kelly-scaled size against the journal. The Bailey minimum track record applies to the live series (174 daily observations at a backtest Sharpe of 2, 681 at 1), and for an option-selling series with skew −1 and kurtosis 6 the honest number for a true Sharpe of 1 is about ten years (HORIZON §2). So the operation does not "prove" a sleeve by watching it. It proves the process by reconciliation and lets the size follow the journal.

## 9. Kill criteria, and what I would refuse to build

The 2026-09-07 criteria stand. If no study survives validation the operation is journal-only for twelve months. If a survivor's live fills sit outside its validated rung for a quarter it is withdrawn. If the operator's discretionary calls sit below the same-day universe after fifty journal rows, discretionary size goes to the minimum.

Three additions from this pass.

1. If the fill simulator's measured rung on index structures is worse than the ORATS 53–75 % convention, every index-premium result is re-read at the measured rung before anything else is registered, and if S21 dies there the book is empty and stays empty.
2. If the Reader's registrations start differing in parameter rather than mechanism, the Reader seat is stopped, because a registration that restates a dead idea is a trial spent against the whole family.
3. If any LLM seat is found to have read an outcome before its registration, the study is withdrawn as untested and the seat's brief is rewritten, on the model of the S1b withdrawal.

What I would refuse to build, on this evidence. A direct LLM trading agent of any architecture (§2, five papers). An indicator batch or a re-cut of any dead study (CLAUDE.md §4a). A 0DTE sleeve on EOD data. A single-name premium sleeve before the journal's fills exist. A paper rung that trusts the broker's paper fills. Anything that puts a credential in a model's context.

## 10. References

Peer-reviewed and working papers reached through Consensus and alphaXiv on 2026-09-12, with the tool's own links. Vendor pages follow.

**LLM quants and evaluation**

- Gençay (2026), "What survives honest evaluation? Leakage-safe, search-aware assessment of LLM-driven trading strategy discovery", arXiv 2608.27734, https://www.alphaxiv.org/abs/2608.27734
- Pan, Ding and Giesecke (2026), "Agentic Empirical Asset Pricing: Methodological Foundations", arXiv 2609.00731, https://www.alphaxiv.org/abs/2609.00731
- Ye et al. (2026), "The Alpha Illusion: Reported Alpha from LLM Trading Agents Should Not Be Treated as Deployment Evidence", DOI 10.48550/arxiv.2605.16895, https://consensus.app/papers/details/f6c7d99aa5785c1c92c1584a1571d81c/
- Zhang et al. (2026), "AlphaForgeBench: Benchmarking End-to-End Trading Strategy Design with Large Language Models", KDD 2026, DOI 10.1145/3770855.3817500, https://consensus.app/papers/details/8569d666affd52b28ff2406b1621525d/
- Li et al. (2025), "Can LLM-based Financial Investing Strategies Outperform the Market in Long Run?" (FINSABER), KDD 2026, DOI 10.1145/3770854.3785702, https://consensus.app/papers/details/494efe21b1985e04b5f90ecc10f2a53b/
- Yao and Zheng (2026), "Beyond Agent Architecture: Execution Assumptions and Reproducibility in LLM-Based Trading Systems", arXiv 2606.08285, https://www.alphaxiv.org/abs/2606.08285
- Roy et al. (2026), "MemGuard-Alpha: Detecting and Filtering Memorization-Contaminated Signals in LLM-Based Financial Forecasting", DOI 10.48550/arxiv.2603.26797, https://consensus.app/papers/details/b9cd8af00c805d70ac03871e0b4f3b86/
- "Summoning the Oracle to Slay It: Mitigating Look-Ahead Bias in Financial Backtesting with Large Language Models" (2026), arXiv 2605.24564, https://www.alphaxiv.org/abs/2605.24564
- "Poisoning Agentic Alpha: Adversarial Vulnerabilities Across Roles and Architectures in Multi-Agent Trading Systems" (2026), arXiv 2608.24069, https://www.alphaxiv.org/abs/2608.24069
- "Agentic Quantitative Trading: A Survey of Workflows, Systems, and Evaluation" (2026), arXiv 2608.31041, https://www.alphaxiv.org/abs/2608.31041
- Ding et al. (2024), "Large Language Model Agent in Financial Trading: A Survey", DOI 10.1145/3802463.3802475, https://consensus.app/papers/details/b9f8ccbe4254567789509a8dc376e777/
- Fu (2025), "The New Quant: A Survey of Large Language Models in Financial Prediction and Trading", DOI 10.48550/arxiv.2510.05533, https://consensus.app/papers/details/03d51c36137355669813514b8a8af5fe/
- Zhang et al. (2025), "A survey on large language model-based alpha mining", DOI 10.1631/fitee.2500386, https://consensus.app/papers/details/e2122800aa32512897b2f0b22cab53a7/
- Miyazaki et al. (2026), "Toward Expert Investment Teams: A Multi-Agent LLM System with Fine-Grained Trading Tasks", DOI 10.48550/arxiv.2602.23330, https://consensus.app/papers/details/9d8dba51e14654788a7ec809a767c31a/
- Wang et al. (2026), "BacktestBench: Benchmarking Large Language Models for Automated Quantitative Strategy Backtesting", KDD 2026, DOI 10.1145/3770855.3817460, https://consensus.app/papers/details/750042444c36533fb43cf009740a3593/
- Khoroshilov et al. (2026), "QuantCode-Bench", DOI 10.48550/arxiv.2604.15151, https://consensus.app/papers/details/57d30da2435d5feda2c957d2f133f1c3/
- Srivastava et al. (2025), "Market-Bench", DOI 10.48550/arxiv.2512.12264, https://consensus.app/papers/details/8693dac1a7dd5e17b7dfbef88f814252/
- Kang et al. (2026), "QuantEval", DOI 10.48550/arxiv.2601.08689, https://consensus.app/papers/details/56ef5ed1e5465f22a7523876c4ebf918/
- Tang et al. (2025), "AlphaAgent: LLM-Driven Alpha Mining with Regularized Exploration to Counteract Alpha Decay", KDD 2025, DOI 10.1145/3711896.3736838, https://consensus.app/papers/details/365ce696d7a2588e8fac268aa2479a51/
- Li et al. (2025), "R&D-Agent-Quant", DOI 10.48550/arxiv.2505.15155, https://consensus.app/papers/details/ae56fffe4a2c5f3b8e1723ba829988b5/
- Shi et al. (2026), "Hubble: An LLM-Driven Agentic Framework for Safe, Diverse, and Reproducible Alpha Factor Discovery", DOI 10.48550/arxiv.2604.09601, https://consensus.app/papers/details/7ea870b991bd500aafce45d4361c85b1/
- Han et al. (2026), "QuantaAlpha", DOI 10.48550/arxiv.2602.07085, https://consensus.app/papers/details/76ef8923b138523ab2b6226f66a229bd/
- Yuan et al. (2026), "AlphaCrafter", DOI 10.48550/arxiv.2605.05580, https://consensus.app/papers/details/cfc057f3d0f55e1f820efe309bdc290f/
- Yu et al. (2026), "AlphaMemo", DOI 10.48550/arxiv.2606.20625, https://consensus.app/papers/details/ab528db7875a5697a168c419495aba46/
- Li et al. (2026), "AI Trading's Alpha Singularity" (Sealed Joint Search), DOI 10.48550/arxiv.2606.29194, https://consensus.app/papers/details/9c69486a6264585b9b074a5e0200d341/
- Chen et al. (2026), "LLM-Assisted Semantic Pruning for Genetic Programming-Based Alpha Factor Discovery", DOI 10.3390/app16126231, https://consensus.app/papers/details/36b65c825eb2526d928fa98454e7fa6f/
- Lopez-Lira (2025), "Can Large Language Models Trade?", DOI 10.48550/arxiv.2504.10789, https://consensus.app/papers/details/b894705b527a54edac8e989636ba1626/

**Backtest overfitting**

- Bailey and López de Prado (2014), "The Deflated Sharpe Ratio", JPM, DOI 10.3905/jpm.2014.40.5.094, https://consensus.app/papers/details/378afd063fd15487a4fcb21af0850767/
- Bailey, Borwein, López de Prado and Zhu (2016), "The probability of backtest overfitting", DOI 10.2139/ssrn.2326253, https://consensus.app/papers/details/f5ef21e8509b544fba76ccc9aa2de55c/
- López de Prado (2013), "Computing the probability of overfitting in the backtesting and optimization of investment strategies", https://consensus.app/papers/details/dad5b8cfdbad5a0f91a8d052407af09a/
- Harvey and Liu (2015), "Backtesting", JPM, DOI 10.3905/jpm.2015.42.1.013, https://consensus.app/papers/details/26c79e6752075f64842d5bd2e1a67f72/
- Suhonen, Lennkh and Perez (2017), "Quantifying Backtest Overfitting in Alternative Beta Strategies", JPM, DOI 10.3905/jpm.2017.43.2.090, https://consensus.app/papers/details/df15834241b85f16a52df4f546753386/
- Wiecki et al. (2016), "All That Glitters Is Not Gold", Journal of Investing, DOI 10.3905/joi.2016.25.3.069, https://consensus.app/papers/details/cbf1b88914f55668987babb345905af4/
- Arian et al. (2024), "Backtest overfitting in the machine learning era", DOI 10.2139/ssrn.4686376, https://consensus.app/papers/details/74befee8949a5747b0839780019057a5/

**Options strategies, costs and retail behaviour**

- Black and Szado (2022), "35-Year Performance Analysis of Cboe S&P 500 Option-Selling Indices", DOI 10.3905/jbis.2022.1.013, https://consensus.app/papers/details/3ecb54e23eab53a499f32d09b7be787f/
- Black and Szado (2016), "Performance Analysis of Options-Based Equity Mutual Funds, Closed-End Funds, and ETFs", DOI 10.3905/jwm.2016.19.1.051, https://consensus.app/papers/details/4592b6eb31eb569b8f12f3f5fb46a754/
- Bondarenko (2019), "Historical Performance of Put-Writing Strategies", https://consensus.app/papers/details/e1b30c1660bb53f6be3873fc2ccd7f94/
- Hill, Balasubramanian, Gregory and Tierens (2006), "Finding Alpha via Covered Index Writing", FAJ, DOI 10.2469/faj.v62.n5.4281, https://consensus.app/papers/details/a1f2d32d6ceb5e5d876ba42def1ddd04/
- Kapadia and Szado (2007), "The Risk and Return Characteristics of the Buy-Write Strategy on the Russell 2000 Index", DOI 10.3905/jai.2007.682735, https://consensus.app/papers/details/0e242b1941f5554abda1936699841d62/
- Kapadia and Szado (2012), "Fifteen Years of the Russell 2000 Buy-Write", DOI 10.3905/joi.2012.21.4.059, https://consensus.app/papers/details/575e7bf89bcf5ada930de5ad9d7abf83/
- Broadie, Chernov and Johannes (2009), "Understanding Index Option Returns", RFS, DOI 10.2139/ssrn.965739, https://consensus.app/papers/details/e3d219fd2bcf540cac60eca2e930f363/
- Chambers, Foy, Liebner and Lu (2014), "Index Option Returns: Still Puzzling", RFS, DOI 10.1093/rfs/hhu020, https://consensus.app/papers/details/e0ede0d68e76538b9f874e92a2511824/
- Malkiel, Saha and Grecu (2018), "Option Writing: Using VIX to Improve Returns", DOI 10.3905/jod.2018.26.2.038, https://consensus.app/papers/details/782f62ba563954b9ae4453afb7159666/
- Johnson (2017), "Risk Premia and the VIX Term Structure", JFQA, DOI 10.1017/s0022109017000825, https://consensus.app/papers/details/32a3f36bd6b55896aa7e6847ab3a5a98/
- Cheng (2018), "The VIX Premium", RFS, DOI 10.1093/rfs/hhy062, https://consensus.app/papers/details/61b41b710e175be6838dcd85619f7722/
- Lehnert (2025), "Does It Take Two to ConTango?", DOI 10.3905/jod.2025.1.230, https://consensus.app/papers/details/12f52f4856f353679804e2d4d45003c2/
- Lo et al. (2025), "Low risk, high return: Improving option writing performance with put-call ratios in Taiwan", DOI 10.1016/j.pacfin.2025.102687, https://consensus.app/papers/details/801bd33213b05876bddf7b17a4590f8f/
- Wysocki (2025), "Sizing the risk: Kelly, VIX, and hybrid approaches in put-writing on index options", DOI 10.1016/j.knosys.2026.116331, https://consensus.app/papers/details/a0f604a163f95a949ae5aef6e6eaff16/
- Wysocki et al. (2024), "Construction and Hedging of Equity Index Options Portfolios", DOI 10.33138/2957-0506.2024.14.450, https://consensus.app/papers/details/6187b56f6f295b709397d981401b3aa2/
- Bongaerts, Kang and van Dijk (2020), "Conditional Volatility Targeting", FAJ, DOI 10.2139/ssrn.3636727, https://consensus.app/papers/details/46efb31cdd2d526d84cf4d8fa4bf6a90/
- Beckmeyer, Branger and Gayda (2023), "Retail Traders Love 0DTE Options... But Should They?", DOI 10.2139/ssrn.4404704, https://consensus.app/papers/details/d88414615d8354c894a463785caf8efe/
- Chong, Todorov and Zhang (2026), "Do Equity and Options Markets Agree about Volatility?", Journal of Finance, DOI 10.1111/jofi.70070, https://consensus.app/papers/details/3bd76f464b955d75b4c8e9957c767b83/
- Perz (2024), "Profitability of selected 0DTE index options strategies", DOI 10.5171/2024.4452224, https://consensus.app/papers/details/07edc9db87e957b19b08c4c91b59ee3a/
- Cao, Han, Tong and Zhan (2017), "Option Return Predictability", RFS, DOI 10.2139/ssrn.2698267, https://consensus.app/papers/details/0dafce41f1e3521b8590bb0b342400f7/
- Choy (2015), "Retail Clientele and Option Returns", JBF, DOI 10.1016/j.jbankfin.2014.11.004, https://consensus.app/papers/details/3b25f906c37b542dac109486d6721eb0/
- Choy and Wei (2020), "Investor Attention and Option Returns", Management Science, DOI 10.2139/ssrn.3141970, https://consensus.app/papers/details/cc1deb6a834e58b38e323cac0169109d/
- Hu, Kirilova, Muravyev and Ryu (2023), "Who Profits from Trading Options?", Management Science, DOI 10.1287/mnsc.2023.4916, https://consensus.app/papers/details/0ec5eb25539355b687e827efc2e136eb/
- Bryzgalova, Pavlova and Sikorskaya (2023), "Retail Trading in Options and the Rise of the Big Three Wholesalers", DOI 10.2139/ssrn.4065019, https://consensus.app/papers/details/d1fc3cc5c4d85a288e9d16125206f992/
- Ernst and Spatt (2022), "Payment for Order Flow and Asset Choice", DOI 10.2139/ssrn.4068065, https://consensus.app/papers/details/6cbd1291d9305913b9cec545709e4794/
- Muravyev and Pearson (2020), "Options Trading Costs Are Lower than You Think", RFS, DOI 10.1093/rfs/hhaa010, https://consensus.app/papers/details/91e7a7bd6fd75c71a26aed3e79507231/
- Battalio, Shkilko and Van Ness (2019), "Do (Should) Brokers Route Limit Orders to Options Exchanges That Purchase Order Flow?", JFQA, DOI 10.1017/s0022109019001078, https://consensus.app/papers/details/f29363b1db005a0d8630197eb3da07ee/
- Goyenko, Ornthanalai and Tang (2014), "Trading Cost Dynamics of Market Making in Equity Options", https://consensus.app/papers/details/5617b033e8045f448d96442e973fbd8a/
- Bhat (2021), "The Profitability of Volatility Trading on Exchange-traded Dollar-rupee Options", DOI 10.1177/09721509211046169, https://consensus.app/papers/details/223b89b3581656348160697580e1a809/
- Sepp (2013), "When You Hedge Discretely", DOI 10.2139/ssrn.1865998, https://consensus.app/papers/details/0b99a92b556557809860c67e4f5db0a1/
- Liu, Tang and Zhou (2023), "Earnings Announcements: Ex-Ante Risk Premia", DOI 10.2139/ssrn.4342267, https://consensus.app/papers/details/bcba2dc8368452b2b808dfb7caa0c0f1/
- Govindaraj, Liu and Livnat (2012), "What Can We Learn from the Option Market About the Post-Earnings Announcement Drift?", DOI 10.2139/ssrn.2146181, https://consensus.app/papers/details/ac38c65c12ba54a5802eaba4020531c4/
- Chung, Kim and Ryu (2016), "Earnings announcements and option returns", JEF, DOI 10.1016/j.jempfin.2016.07.010, https://consensus.app/papers/details/ba370eba7f01505989ad8afd3d2c236e/
- Li (2024), "Option trading and equity price efficiency", JCF, DOI 10.1016/j.jcorpfin.2024.102630, https://consensus.app/papers/details/cda74e1019ce5e98b25d8ffc31022b8d/
- Eisdorfer, Goyal and Zhdanov (2017), "Maturity Driven Mispricing of Options", JFQA, DOI 10.1017/s002210902100003x, https://consensus.app/papers/details/617e3114fced55fc939ab8b713a89045/
- Eaton, Green, Roseman and Wu (2026), "Retail Option Traders and the Implied Volatility Surface", DOI 10.2139/ssrn.4104788, https://consensus.app/papers/details/cb8beaf997925dacadc7b08cd4c8e18e/
- Muravyev and Ni (2020), Moreira and Muir (2017), Heston et al. (2023), McLean and Pontiff (2016) and the rest of the 2026-09-07 set are cited in `docs/RETAIL_QUANT_OPERATION_2026-09-07.md` §8.

**Vendor and platform pages (read 2026-09-12)**

- Alpaca, "Options Level 3 Trading" (multi-leg), https://docs.alpaca.markets/docs/options-level-3-trading
- Alpaca, "Alpaca Launches Live Trading for Index Options via Trading API" (2026-09-02), https://alpaca.markets/blog/alpaca-launches-index-options-via-trading-api/
- Finance Magnates, "Alpaca Moves Index Options from Paper Trading to Live API Access", https://www.financemagnates.com/institutional-forex/alpaca-moves-index-options-from-paper-trading-to-live-api-access/
- Alpaca, Options, https://alpaca.markets/options
- tastytrade, Sandbox, https://developer.tastytrade.com/docs/sandbox
- tastytrade, Pricing, https://tastytrade.com/pricing/
- tastytrade developer docs (orders, streaming), https://developer.tastytrade.com/
- QuantConnect, LEAN brokerages, Alpaca, https://www.quantconnect.com/docs/v2/lean-cli/live-trading/brokerages/alpaca
- QuantConnect, LEAN brokerages, tastytrade, https://www.quantconnect.com/docs/v2/lean-cli/live-trading/brokerages/tastytrade
- FlashAlpha, "Best Options Data APIs 2026", https://flashalpha.com/articles/best-options-data-apis-2026
- Theta Data pricing, https://www.thetadata.net/pricing
- Databento OPRA, https://databento.com/datasets/OPRA.PILLAR
- Optopsy, https://github.com/michaelchu/optopsy
- NautilusTrader, https://nautilustrader.io/
- Anthropic, Claude Agent SDK production guides (subagents, hooks), https://inference.net/content/claude-agent-sdk-production-guide/
