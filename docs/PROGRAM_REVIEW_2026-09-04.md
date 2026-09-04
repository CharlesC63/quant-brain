# Program review — 2026-09-04: the three plans against the evidence

> **Audited the same day and found wanting — see `docs/PROGRAM_AUDIT_2026-09-04.md`.** §§1–2 largely stand; §3 (System 1 as specified), §5 (the sequence) and the "four measured rules" framing are superseded. Known stale statements here: the squeeze-family count (26, not 19), "VRP inside every IV quintile" (absent in the lowest), "lake covers 2007→ in full" (bars start 2016-07), "chart-conformed 44/44" (a precision check with scoped recall), "0.35/0.57 in every regime" (0.317 in negative gamma).

*Written after the S1b correction, the S1b-v2 and S2(B)-v2 runs, the Tier-2/3 verification pass, and the operator's chart-conformance gate. It reviews the three plans the desk is running — the discretionary system (`docs/REGIME_PLAYBOOK.md`, QDP §2), the signal-research program (`docs/SIGNAL_RESEARCH.md`, `research/`), and the automated-trading plan (QDP §§4–6) — against what has actually been measured, and proposes the re-sequenced program in §5. Every gate value and go-live decision remains the operator's. The knowledge base proposes.*

## 0. The evidence in one table

| Object | Status | Where |
|---|---|---|
| Squeeze *state* predicts vol expansion | **Dead.** Compression predicts slightly *less* expansion; VRP dominates (0.83–0.94 realized/implied in the coil) | S1 |
| Squeeze *fire* carries direction (daily, taught event, operator's tier ruling, spec band math, chart-conformed 44/44) | **Dead.** +1 / −4 bp adjusted; P(+1.5 ATR first) 0.352 / 0.350 = control 0.352 / 0.349; ideal arm no better; no tier-depth or red-dot-count effect | S1b-v2 |
| Fire conditioned on dealer gamma | **Dead, reversed.** Ideal fires below Zero Gamma hit the target 0.32 vs 0.37 above; bear fires in negative gamma −104 bp raw against the short | S2(B)-v2 |
| Dealer-gamma regime label, 2007→2026 | **Alive — the one measured asset.** Negative gamma: next-day \|move\| 2.3×, realized/implied 0.92 vs 0.70, survives inside every IV quintile; momentum-following +6 bp in positive gamma, −7 bp in negative; the daily horizon *mean-reverts* in negative gamma | S2(A′) |
| Proxy vs SpotGamma agreement | **Parked** by the data freeze (needs post-June strikes) | S2(A) |
| 13-row regime router (v0) and Regime Detector v10.2 | **Dead.** Neither beats "sell premium every day" (return-weighted −0.05 / −0.07 vs +0.05 SD/day) | S4 |
| Four regime rules with CIs | **Alive.** Positive gamma → short premium, don't fade (+0.11 SD); tier-2 squeeze in positive gamma → short premium (+0.22); crisis/backwardation → fade the 5-day move, never short premium (+0.14 to +0.25); negative gamma otherwise → nothing reliable, bear-stack shorts weakly *wrong* | S4, playbook §11 |
| S3 exit ladder, S5 timeframe/velocity, S6 0DTE | **Unstarted.** S6 runs against an external horizon verdict of "closed" | `docs/HORIZON_AND_FEASIBILITY.md` §5a |
| Base rate on any momentum-direction entry | +1.5 ATR before −1 ATR ≈ **0.35 / 0.57** in every regime and squeeze state examined | S1b-v2, S2 |

Two process findings sit beside these. First, **code ≠ spec is systemic**: S1b and the OptionsRR audit both wrote the correct fire definition down and coded a different one, each firing at ≈ 2% of the taught event; template item (o) now requires a spec citation, a unit test with a negative case, and a chart-conformance gate before any outcome is read. S2 and S4 have not yet had that pass. Second, the **squeeze-fire family has spent 19 trials**; any further squeeze registration deflates against that count.

## 1. The discretionary system — what the plan said, what the evidence did to it

**What the plan said.** QDP §2 built the desk around the ideal squeeze: candidates from Squeeze Intel and the scanners, "trade only ideal squeezes," entries on a SpotGamma level with a HIRO reversal, ATR partials at 1.5 / 2.5, a 2.9× ATR trail. `REGIME_PLAYBOOK.md` wrapped that in a 13-environment matrix, 23 system cards and a router.

**What the evidence did.** The trigger at the centre of the desk has no directional content on daily bars — not the state, not the fire, not the ideal filter, not the fire in either gamma regime. The router that was to choose between the 23 cards does not beat a single rule. What survived is a *regime* reading with three states and one default trade: short premium in positive gamma. And the operator's own observation of 2026-09-04 — that the flickering dots are what produce discretionary errors — is exactly what the data predicts: a state display that invites a directional inference the data does not support.

**What changes.**

1. **The default trade of the desk becomes short, defined-risk premium in positive gamma**, not a directional squeeze play. Structure by the taught vocabulary (PCS at/below the Put Wall, IC inside the walls, 30–45 DTE); the regime and the pricing filter (`contango > 0`, IV/RV > 1.1) are the entry; the squeeze *state* is a confirming filter (row 4a: +0.22 SD), never the trigger.
2. **Directional trades are exceptions, not the system.** Only in positive gamma, only with momentum, only defined-risk, sized as the 0.35/0.57 base rate deserves. The QDP §2 line "trade only ideal squeezes" is struck; the fire, if used, times an expression of a view the regime already gave.
3. **In negative gamma the desk fades at levels or stands aside.** No momentum fires, no bear-stack shorts (weakly wrong this decade), size down. In crisis / backwardation: fade the 5-day move, never short premium.
4. **Four squeeze prohibitions go into the playbook as measured rules**, each with its base rate beside it: no entry on a dot state; no fire counted before three dots; no momentum fire in negative gamma; no undefined-risk directional structure on a fire. These are the rules the operator can obey at 3 a.m. with the chart flickering, because the reasoning is on the page.
5. **The 23 system cards and the 13-row matrix stay as vocabulary**, visibly labelled "taught, unmeasured," with §11's four rules as the spine. The playbook's volume currently runs the other way; the labelling fixes that without deleting anything.

**What does not change.** The daily loop's *inputs* — SpotGamma levels, ORATS pricing, the journal — and the plan-adherence grading. The journal becomes more important, not less: it is the only forward evidence the freeze allows.

## 2. Signal research — scorecard, families, and the re-ordered queue

**Scorecard.** Six pre-registered studies were planned; four have run, two of those had to be re-run after the encoding error, and the score is: one live asset (the gamma label), four live rules, and every squeeze claim dead. That is not a failure of the program — it is the program working, at a cost of about a week — but it says where the next trials should not go.

**The six families of `SIGNAL_RESEARCH.md` §2, reviewed.**

| Family | Verdict now |
|---|---|
| A. Surface-state compression | Tested (S1): the coil is not a long-vol setup; it is a premium-selling state. Closed as a *direction* source; folded into the regime filter. |
| B. Dealer-regime proxy | **The one live asset.** Needs the 2007–2016 robustness extension before it carries a system. |
| C. Flow × coil × price of vol | Untested. Squeeze Intel archive grows for free (27+ issues); wait for n ≥ 60 before registering. |
| D. Earnings term structure | **Untested and the strongest unspent candidate.** The horizon doc's literature table has one short-horizon survivor after costs — the 4–10 DTE pre-earnings straddle — and the panel already carries `implied_event_move` and `event_kink_days` on 1,975 names since 2016. Independent of the gamma family, so it diversifies the trial count rather than deepening one family. |
| E. Intraday microstructure | Parked: no minute lake, and the horizon evidence puts the retail floor at five days. |
| F. Cross-asset vol | Untested; second-order. |

**The re-ordered queue.**

1. **S4 extension, 2007–2016.** The only positive findings were measured on 2016–2024 — a decade with one crash and a V-bottom after every dip. The gamma proxy already covers 2007→; the strikes table carries the underlying's price, so SPY needs no new source. This decides whether "sell premium in positive gamma" and "bear shorts are wrong" survive 2008 and 2011 — i.e. whether there is anything to build. Registered as an extension, one trial.
2. **Retroactive template-(o) pass on S2 and S4 code** against their spec files, alongside (1). We know the failure mode; neither has been checked for it.
3. **System 1 as a strategy study** (§3 below). This is where S3 goes: with no squeeze premium for an exit ladder to harvest, the exit question becomes "how a short-premium position is exited by regime," which is System 1's exit rule, not a separate study.
4. **Family D — pre-earnings term structure**, registered on the frozen panel. Second independent family; literature-backed; cheap.
5. **The squeeze as a vol event** — forward realized/implied after the green dot — only if it can be done in one arm. It feeds premium selling rather than competing with it. Everything else squeeze-shaped waits for a minute lake that the freeze does not fund.
6. **S6 narrowed** per the horizon doc §5a (credit-side defined-risk arms plus counter-arm (d)), run last, and explicitly recorded as running against a "closed" verdict so a null reads as confirmation.

**Standing rules added to every registration from here:** three clustered standard errors side by side (entry-date, ISO-week, month — never iid alone); template item (o); results at three fill rungs (mid, 50% of spread, touch); the family trial count named in §5 of the file.

## 3. The automated-trading plan — what survives of Layers 3–4

**The three candidate systems of QDP §4.** Candidate 1, *Ideal-Squeeze Momentum*, is retired: its signal has been measured dead three ways. Candidate 3, the *Squeeze-Intel follower*, stays as a paper-only evaluation log — it costs nothing and its forward data is free. Candidate 2, *Gamma-Regime Premium*, is promoted to **System 1** and is the only thing on the desk with evidence behind every component: the regime (S2), the trade family (S4 rows 1, 4a, BullVol), the pricing filter (VRP inside every IV quintile), and the horizon (days-to-weeks, where the cost math says a retail algo survives).

**System 1, as it should be registered.** Universe: SPX (or SPY — operator's call, §4). Signal: none; entry is a state — positive gamma (spot above proxy Zero Gamma), `contango > 0`, IV/RV₂₀ > 1.1, not OPEX week. Structure: PCS with the short strike at or below the Put Wall analogue, or an IC inside the wall analogues, 30–45 DTE. Exit typed as **mean-reversion** (template (n)): 50% of credit, or a Vol-Trigger / regime flip, or a time stop — no price stop. Sizing: per-system half-Kelly on the trailing six months, capped by the worst-one-day rule, inside a CPPI fraction. Costs at mid / 50% / touch, and the result is the 50% rung. Validation: WFA with WFE ≥ 0.5 and ≥ 10 rolls; DSR at the ledger count; the Chan minimum-length floor; a written Pardo test profile of the 15 statistics for the live comparison. Data: the frozen lake covers 2007-01 → 2026-06-24 in full, so the entire backtest — train, valid, holdout-opened-once — runs inside the freeze.

**Expectations, stated before the run so they cannot be adjusted afterward.** The horizon doc's own table calls index premium selling "ballast, not a profit centre": PUT's Sharpe ≈ 0.5 since 2007, traded SPX puts' information ratio ≈ 0 since 2012. Conditioning on the gamma regime is the desk's claim to do better than the passive benchmark; the honest target is a **net Sharpe of 0.5–0.9 at the 50% fill rung**, and anything above 1.4 is treated as an overfit until proven otherwise.

**A tension in the proof gate that has to be faced now.** QDP §7 step (3) requires a small-live record long enough for the Bailey minimum at the observed Sharpe — 681 daily observations at Sharpe 1. At a realistic Sharpe of 0.7 that is ≈ 1,400 observations, five and a half years; with option-selling's skew and kurtosis, longer. **As written, step (3) cannot be passed by System 1 in any planning horizon.** Two honest options: (a) keep step (3) as the *scaling* gate and accept that small-live runs for years under CPPI, with size governed by the drawdown rule rather than by "proof"; or (b) redefine step (3) around what *can* be observed in a year — paper-vs-backtest reconciliation clean, live trade profile inside Pardo's 50–150% bands on the 15 statistics, and no kill switch tripped — and let P&L confirmation accrue over the years it needs. The recommendation is (b) for promotion to small-live and (a) for anything beyond it. This is an operator decision (§4).

**The freeze and the live regime label.** The S2 proxy needs daily OI, which the freeze does not supply after 2026-06-24. The paper rung therefore runs on **SpotGamma's live Zero Gamma** (on the desk today), and the proxy-vs-SpotGamma agreement that S2(A) was to measure is instead accumulated for free from the Squeeze Intel archive's `gamma_flip` field as it grows. That is a weaker test than (A), and it is recorded as such; it is also the only one the freeze permits.

**Layer 4 mechanics unchanged.** The ladder (read-only → notify → journal → paper → small live), the reconciliation kill switch first, Pardo's profile bands, CPPI, HRP across systems once there are systems — all stand. What changes is that there is now one system to run them on, not three.

## 4. Decisions only the operator can make (new since QDP §7)

1. **Retire Ideal-Squeeze Momentum as a system candidate** and accept short defined-risk premium in positive gamma as the desk's default trade. (Recommended: yes to both.)
2. **Amend QDP §7 step (3)** per §3 above — promotion to small-live on reconciliation + profile bands, scaling on the Bailey minimum. (Recommended: yes.)
3. **SPX or SPY for System 1.** SPX for cash settlement and size; SPY for a smaller account and the same regime label. (No recommendation; depends on account size, which the KB does not hold.)
4. **Run S4-ext before System 1, or in parallel.** Sequential is the honest order — System 1's entry rule is what S4-ext tests. (Recommended: sequential; it is a one-week study.)
5. Risk numbers (per-trade risk, CPPI fraction D, drawdown multiplier, daily loss) — still placeholders, still yours.

## 5. The re-sequenced program (twelve weeks from 2026-09-07)

| Weeks | Deliverable |
|---|---|
| 1–2 | S4-ext 2007–2016 registered and run; template-(o) conformance pass on S2/S4; the four squeeze prohibitions and the "taught, unmeasured" labelling into `REGIME_PLAYBOOK.md`; the desk switches its default trade and starts the journal on that basis |
| 3–6 | System 1 registered under the strategy standard and run on the frozen lake: train 2007→2018, valid 2019→2024, holdout 2025→2026-06 opened once; three fill rungs; WFA; DSR; test profile written |
| 5–8 | Family D (pre-earnings term structure, 4–10 DTE) registered and run on the panel — the second independent line |
| 7–10 | Read-only ATS brief on a schedule using SpotGamma's live label; Squeeze-Intel follower paper log; if System 1 clears its holdout, the paper rung with daily reconciliation |
| 10–12 | Review against the pre-registered bands; small-live decision under the amended §7; data purchase only if System 1 reaches step (3) |

What is *not* on the list, deliberately: further squeeze studies beyond the one-arm vol question; indicator ports the desk no longer needs (Big 3, HiLo, Rotation, RAF — they were build-order items for a system that has been retired); S6 as anything but the narrowed last item; and any new textbook ingestion. The library is done. The next twelve weeks are for measuring the one thing the data has supported and finding out whether it holds in 2008.
