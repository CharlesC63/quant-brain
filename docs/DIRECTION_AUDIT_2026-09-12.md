# Direction audit — 2026-09-12 (late) · Are we heading where the first prompt pointed?

*The first prompt: "Please perform a deep research using consensus, quant-brain text and other material to determine how to develop a retail trader full automated quantitative trading system using options. This system should operate like a full hedge fund where llm 'quants' would research signals and backtest and validate the data for paper trading and live trading on either alpaca or TastyTrade. Please do not hesitate to recommend external services. I am currently subscribed to ORATS, SpotGamma and TrendSpider." Audited on the night S15 passed the paper gate, against the record as it stands (`MASTERPLAN.md`, `RETAIL_QUANT_OPERATION_2026-09-07.md`, `LLM_QUANT_OPERATION_2026-09-12.md`, `TOOLING_2026-09-12.md`, `DATA_AUDIT_2026-09-12.md`, 21 studies). One new computation: the candidate's return on capital at retail position limits (§3), on the recorded Run 4 table, descriptive, no trial.*

## Verdict

**The direction is right and the sequencing is now wrong.** The research half of the prompt has been built to a standard the literature itself asks for, and it did the one thing a research line must do: it killed the ideas the desk came in with and caught its own errors five times. The execution half — the paper rung, the broker wiring, the fill simulator — is where the prompt's words "automated", "paper trading" and "live trading" live, and it is unbuilt. That was defensible while nothing had passed; tonight something did, and the paper quarter cannot start because the rung it needs does not exist. The word "options" in the prompt is the other problem: every options structure this desk measured is dead or unreachable at retail fills on this lake, the one survivor is an equity pair, and the two options lines the literature says survive are behind a data purchase the plan itself gated on exactly the event that happened tonight. **Three decisions are now the operator's, and the audit ends with them.**

## 1. The prompt, term by term

| The ask | What exists | Verdict |
|---|---|---|
| Deep research with Consensus and the library | Two plans (2026-09-07: what to trade; 2026-09-12: how to run the shop) on ≈ 70 cited papers plus 35 textbooks; the tooling survey; the horizon research | **Done.** |
| LLM quants that research, backtest and validate | Layer 2: the template (a)–(o), arm × block trial ledger, family counts, three fill rungs, three cluster units, spec conformance with negative cases, a registry that makes look-ahead inexpressible, the Critic seat in a fresh context, pre-commit hooks that refuse a commit without them | **Built, and better than most published agent systems** [the blueprint §2's five findings]. Caveat in §2.3 below. |
| "using options" | 21 studies; every options object dead or unreachable at retail fills (squeeze family 36 trials; straddle sorts −20 to −25 % a month at half spread; pre-earnings straddle 15 % of premium per round trip; gamma-gated and conditioned index premium wrong-signed or ≈ 0 after 2021); the survivor is short stock + long SPY | **Not delivered, for a measured reason.** The options book is empty and the record says why. |
| Paper trading | No paper trade has ever been placed; the brokers' paper environments are unusable as evidence (fills ignore liquidity; the sandbox has no quotes); the blueprint's own fill simulator (week 5) is not built | **Not started.** Now on the critical path. |
| Live trading | Layer 4 dormant by design; no broker wired; no risk YAML; no kill switch in code | **Correctly not started.** Nothing has earned money. |
| Alpaca or tastytrade | Decided: Alpaca for the systematic book (index options via API since 2026-09-02 at $0.50 a contract; equities and multi-leg in paper and live), tastytrade for the discretionary desk and the borrow check | **Done on paper**; no account is wired. |
| External services | Recommended and priced: Alpaca options data (≈ $99/mo), QuantConnect LEAN as the second engine, Massive, Theta Data under DG-6, AWS; the MCP servers that matter | **Done.** ≈ $300–800 a month incremental if all are taken (blueprint §7.5). |
| ORATS, SpotGamma, TrendSpider | ORATS: the lake's IV surface, the announcement recovery, the straddle surveys, the S7/S21 quotes — earning its keep. SpotGamma: the desk built its own gamma label from chains; SpotGamma's live label is wired into nothing measured, and the label is dead as a trade gate (S7, S2(B)). TrendSpider: designated conformance oracle and intraday testbed (T14); never used; the S9 chart gate is still PENDING | **One of three is in the loop.** |

## 2. Where the direction is right

**2.1 The doctrine matches the literature the prompt asked for.** The 2025–2026 evidence on LLM quants says: never let the model trade, count every trial it runs, make leakage structurally impossible, seal the statistical gate, and treat the model's memory of history as contamination. Every one of those is in the repository as code or as an enforced rule, not as a prompt instruction. In Gençay's suite every LLM-discovered strategy failed certification while passive premia passed; this record found the same thing on its own lake before reading that paper.

**2.2 The process caught its own errors.** S1b coded the wrong event and was withdrawn as untested; S15 Run 1 measured the expiry-day gap and was charged and corrected; tonight's audit found the tercile mislabel, the missing embargo and the split misreads, and every recorded number that changed was corrected in the file that carried it. A research line that cannot find its own mistakes is the one the literature warns about; this one does.

**2.3 The one survivor came out of the asymmetry the record found, not out of a course.** Long side negative and short side positive on every two-sided rule (S12–S14) led to S15; S15 replicated three times, the last on corrected data with the embargo honoured; the borrow was measured rather than assumed. That is the prompt's "research signals and validate" done honestly.

## 3. Where it has drifted or is behind

**3.1 The options premise.** The prompt asked for an options system. What the desk's own numbers say: at retail fills on this lake, single-name option structures pay 15–25 % of premium per round trip, and index premium is ≈ 0 after 2021. The two lines the literature says survive for a small trader — overnight index option selling (Muravyev and Ni) and characteristic-sorted delta-hedged writing (Cao, Han, Tong and Zhan) — need opening option quotes and better fills than the lake holds, which is a purchase under DG-6. **The blueprint tied DG-6 to a sleeve passing DG-11. That happened tonight.** So the "options" question is no longer blocked by the plan's own rule; it is the operator's call, with the price (Theta Data ≈ $0–80 a month, Alpaca options data ≈ $99) in §7.5 of the blueprint.

**3.2 The execution layers are unbuilt and now on the critical path.** Weeks 5–12 of the build order — the fill simulator on live NBBO, the LEAN harness, the risk YAML, the journal table, the Reader seat, the paper quarter — have not started. The Critic (week 4) was built tonight by the orchestrator. Until the simulator exists the paper admission is a permission with nothing to run on.

**3.3 The seat model is only half real.** The blueprint's three seats exist as a skill and two briefs. In practice one LLM session (this one) registered, implemented, ran, read and ruled on S15 Run 4 under the delegation — the same context proposing and evaluating, which is the failure mode the blueprint names. The mitigations held (ledger row and amendment committed before the run; the gate written before the numbers; the hooks), but **the Critic has not yet reviewed S15 Run 4**, the first result with consequences. It should, in a fresh context, before any paper trade.

**3.4 Nobody computed what the candidate is worth at retail scale.** The record measures edge per bet. On the recorded Run 4 table (descriptive; no trial): 1,396 bets a year, 8.8 per entry day, held 21 bars; taking every bet means **122 concurrent short-and-hedge pairs on average, 384 at the peak**. Capped books drawn at random within each day, 200 seeds, annualised as mean per bet × 12 turns, on capital at Reg T's ≈ 2 × notional (short 150 % + hedge 50 %):

| concurrent cap | bets / year | mean per bet | 5th–95th across seeds | annual on capital | P(three-year mean < 0) |
|---|---|---|---|---|---|
| 10 | 110 | +44 bp | [−24, +120] | +2.7 % [−1.5, +7.2] | 0.14 |
| 20 | 214 | +52 bp | [+11, +95] | +3.1 % [+0.6, +5.7] | 0.01 |
| 40 | 400 | +86 bp | [+63, +112] | +5.2 % [+3.8, +6.7] | 0.00 |
| 80 | 675 | +76 bp | [+64, +88] | +4.6 % [+3.8, +5.3] | 0.00 |
| 120 | 886 | +94 bp | [+83, +105] | +5.6 % [+5.0, +6.3] | 0.00 |

Before the hedge's own spread (≈ 1 bp a side, inside the rung), before financing (a cash account holding the margin pays none), before slippage at the open (the paper quarter's question). **Reading:** the edge is real and it is a breadth edge — at ten positions it is noise, at forty or more it is a steady 4–6 % a year on capital with a peak-to-trough that the record has not yet computed at the portfolio level. Against that, the operation's incremental cost of ≈ $300–800 a month is 3.6–9.6 % a year on a $100,000 account and 1.4–3.8 % on $250,000. **The candidate alone does not pay for the full stack at a small account.** It pays for the cheap version of it (Alpaca, commission-free equities, the simulator, one data plan) and it earns a place as ballast in a book that needs more than one sleeve.

**3.5 Two subscriptions carry no measured role.** SpotGamma's live label was never wired to anything the record trusts and the gamma regime is dead as a trade gate; TrendSpider was designated the conformance oracle and never run. Both may still serve the discretionary desk, which has no measured default trade. That is a spend decision, not a research one.

**3.6 The cost of rigour showed up as a complaint and was right to be refused.** On 2026-09-07 the operator asked whether the tests were too strict. The literature's answer and the record's agree: rules that fail the counted test lose money live, and a 73 % median backtest-to-live deterioration is the published base rate. The strictness is the product. What was missing was not a lower bar but a faster path from a pass to a fill — which is §3.2.

## 4. What the audit changes

Nothing in the record is re-cut. Three things are now decisions rather than build items, and they are the operator's:

1. **DG-6, the data purchase.** The plan's condition is met. Buy opening option quotes (Theta Data, own 3.12 venv, ≈ $0–80 a month) and the Alpaca options data plan (≈ $99) to open the two options lines — or do not, and accept that the book is an equity-pair book with index premium as ballast. This is the "using options" decision.
2. **Account size and the stack.** With §3.4's arithmetic in hand: the candidate needs breadth (forty or more concurrent small pairs) to be reliable and earns 4–6 % a year on capital before slippage; the full stack costs 1.4–9.6 % a year depending on the account. Choose the stack the account can carry. The minimum that keeps the record honest is Alpaca (free), the fill simulator, and one options data plan.
3. **SpotGamma and TrendSpider.** Keep for the discretionary desk or stop. Neither feeds the automated line today.

Under the delegation, the build order is: the fill simulator on live NBBO (blueprint week 5) → the Critic's fresh-context review of S15 Run 4 → the portfolio-level drawdown and margin computation for the capped book (descriptive, on the Run 4 table) → the paper quarter with the journal as the reconciliation record → then LEAN and the risk YAML only if the paper fills sit inside the rung. No new registration is owed; the roster manifest pull and the pandas repairs stay on the list.

## 5. What would change this verdict

A paper quarter whose achievable fills sit outside the 5 bp rung kills the candidate and returns the operation to journal-only, as the kill criteria say. A DG-6 purchase that opens an options line with an interval clear of zero at the measured rung would make the prompt's "options" word true again. A second sleeve with a low correlation to the first is what would make the stack's cost worth carrying at any account size.

## Postscript — later the same night: the mirror holds every name's minute bars
On the operator's prompt to check the 703 lake, `massive/us_stocks_sip/minute_aggs_v1/` turned out to hold 1-minute bars for every listed name and ETF from 2016-07-05 to 2026-07-02 (`LAKE_ACCESS.md`, "Single-name and ETF minute bars"), which §3.2 and the earlier record said did not exist. Two things in this audit move. **The S15 fill question no longer needs a paper quarter to be asked:** the achievable price in the first minutes after the open on every one of Run 4's 4,064 entry mornings can be read from the lake, registered before it is read (S15 Amendment 4; a re-read at a measured fill is a counted trial, directional 32, because it changes the return series), and it is the cheapest, most decisive next step the record has — cheaper than the simulator and answerable through Athena. **The build order changes accordingly:** the historical fill calibration first, the fill simulator second (still needed for live), the Critic's review of Run 4 in between. §4's three decisions are unchanged; DG-6 still governs opening option quotes, which the mirror does not hold.
