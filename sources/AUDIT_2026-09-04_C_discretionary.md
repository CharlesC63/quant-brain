# Audit C — the discretionary system (2026-09-04)

Lens: the revised discretionary desk (`docs/PROGRAM_REVIEW_2026-09-04.md` §1; `docs/REGIME_PLAYBOOK.md` §§8, 11; `docs/QUANT_DESK_PROGRAM.md` §2) against the Simpler material as distilled, the SpotGamma skill, the ORATS docs and the measured results. Stance adversarial. Every number below is from a cited file.

## 1. Verdict on direction

The direction is right; the execution is not yet honest about what was measured. Retiring the daily squeeze fire as a directional trigger is fully earned: S1b-v2 measured the taught event under the operator's own tier ruling, chart-conformed 44/44, on ≈ 50,000 events, and found P(+1.5 ATR first) 0.352/0.350 against a control of 0.352/0.349 [`research/S1b-v2-squeeze-fire-taught/RESULTS.md`]. But the replacement — "short, defined-risk premium in positive gamma, PCS at or below the Put Wall or an IC inside the walls, 30–45 DTE" [PROGRAM_REVIEW §1 change 1] — is **not the object that was measured**. S4's PREMIUM family is `1 − realized₁₀/implied` on SPY over ten days, with no strike, structure, cost or exit [`research/S4-regime-classifier/HYPOTHESIS.md` run-1 amendment]; the cell behind "squeeze state as a filter" is 63 whole-sample days with a day-block CI [S4 RESULTS]. The desk killed the squeeze with three clustering units and a conformance gate and is promoting its successor on one clustering unit, in-sample, with no template-(o) pass (§0 admits it). The four "squeeze prohibitions" do not touch the error the operator named — forming-bar flicker — and two of them are not measured rules. The desk is being asked to trade a structure no instructor teaches at that strike and tenor, whose sign of expectancy turns on the strike choice the plan leaves open. All of it is fixable inside the freeze at no data cost; as written, §1 would have the operator trading on the evidentiary footing he just abandoned.

## 2. Ranked findings

### F1 — DECISIVE. The default trade is not the measured trade, and its strike decides its sign.

*Plan.* "PCS at/below the Put Wall, IC inside the walls, 30–45 DTE; the regime and the pricing filter are the entry; exit 50% of credit, or a Vol-Trigger/regime flip, or a time stop — no price stop" [PROGRAM_REVIEW §1 change 1, §3 System 1].

*Evidence.* (a) The measured object is a variance-premium proxy: PREMIUM = `1 − realized₁₀/implied`, SPY, 10 days [S4 HYPOTHESIS run-1 amendment]; S2(A′) is the same quantity at 5 days (0.70 vs 0.92) [`research/S2-gex-proxy-regime/RESULTS.md`]. Neither is a PCS or IC P&L; neither has a strike, fill rung or exit. (b) A PCS at the Put Wall is a delta trade, not a variance trade: on 2026-08-25 the SPX Put Wall was 7500 against Zero Gamma 7629 and VT 7700 [`skills/spotgamma/SKILL.md` §1]; on 2026-09-01, 7500 vs close 7631 [`courses/weekly-prep-and-big-picture.md` §8] — a ≈Δ15–25 short strike. ORATS' own engine, in the operator's Otto session, priced the analogous SPY Δ18 25–50-DTE put spread at $0.90 on a $9 width, POP 88.48%, reward:risk 0.111 — "you need roughly an 89% win rate just to break even … a structurally losing bet at these vol levels" [`/tmp/sx2/loose/OratsOttoChat.txt` Step 6 and the correction after it]. The playbook's own register says the same: N12 "a 90% hit rate can be negative expectancy"; N4 "rich: sell Δ50" — the ATM leg, not the wall [REGIME_PLAYBOOK §9 N4, N12; §3.4]. (c) The IC leg is cost-gated by the desk's horizon doc: SPY iron condor h* ≈ 169 days at k = 0.20, net Sharpe "never above ≈ 0.18"; "iron condors are gated behind k ≥ 0.40 or dropped" [`docs/HORIZON_AND_FEASIBILITY.md` §1b, §"Recommendations"]. (d) No instructor teaches the proposed structure: Weekly Wires sells the **ATM** put at weekly/monthly L1, 15–30 DTE [`courses/weekly-wires.md` §3a]; Gambell sells at the gamma/combo level **same-day or 3 DTE** [`simpler-spotgamma-course-notes.md` §B]; Ultra's PCS is ATM 30 DTE [§A]; Sandbox's IC is Thursday→Tuesday [`courses/sandbox-strategy.md` §3]. "Put Wall, 30–45 DTE" is a ⟨synthesis⟩ from QDP §4 candidate 2.

*Why it matters.* The strike decides whether the new default has positive expectancy, and the plan does not decide the strike. S4 supports selling *variance* in positive gamma; the taught vertical that captures variance is the ATM (Δ50/Δ30) spread, a different trade with a different loss distribution from a wall-anchored Δ20 spread.

*What should change.* Register System 1 with the strike as the primary arm — ATM (Weekly Wires) vs Δ30 vs "at the Put Wall analogue" — each with its loss distribution at three fill rungs. Drop the SPY IC arm until k ≥ 0.40 is shown; for SPX re-run the Carver arithmetic on $50-wide costs (vertical h* ≈ 4.3 days [HORIZON §1b]). Until then the desk's default is the *taught* version — ATM PCS at a level above the 21 EMA — labelled "regime-supported, structure unmeasured".

### F2 — DECISIVE. The four prohibitions do not address the named error mode, and two are mislabelled "measured".

*Plan.* "Four squeeze prohibitions go into the playbook as measured rules, each with its base rate beside it: no entry on a dot state; no fire counted before three dots; no momentum fire in negative gamma; no undefined-risk directional structure on a fire. These are the rules the operator can obey at 3 a.m. with the chart flickering" [PROGRAM_REVIEW §1 change 4].

*Evidence.* The error the operator named is flicker, and the library says where it comes from: "the current bar's tier, histogram, arrow and label all recompute intrabar … and can flip until the bar closes" [`indicators/squeeze-ultra.md` §5]; Multi-Squeeze slots paint "completed-HTF values on sub-bars; forming bar flickers" [ATLAS §6]; "arrows on higher TFs can disappear when the HTF bar hasn't closed" [`courses/quick-hits.md` §13]; "dots on the 1 min are not actionable" [quick-hits §3]; "Do not react in front of your indicators!" [weekly-prep §7b #15]. The conformance gate shows the *closed-bar* state is deterministic (44/44) [S1b-v2 gates]. The cure is procedural — closed bars only, HTF strips at HTF close (H12 prices the delay [ATLAS §8 #12]) — and none of the four prohibitions says it.

Prohibition by prohibition: (1) "No entry on a dot state" reverses the *taught* entry — "be positioned when the squeeze fires", GTC ladders into the zone while in squeeze [`simpler-spotgamma-course-notes.md` §A; `courses/multi-squeeze-pro-class.md` §3.1] — on the measured ground that the in-squeeze control is 0.0 bp [S1b-v2]. Right in substance, but as worded it also forbids the one measured positive use of the state (premium, +0.22 [S4 row 4a]); it should read "no *directional* entry". (2) "No fire before three dots" is the *definition* of the taught event; the fire after ≥ 3 dots is precisely what S1b-v2 found edgeless (0.352 = control), so the count protects nothing. It fixes a research-code defect (S1b fired on the red→black downgrade, 97.3% of events [S1b HYPOTHESIS Amendment 2]) the operator's chart never had. Label it a spec rule. (3) "No momentum fire in negative gamma" is measured — 0.317 vs 0.365, bear fires −104 bp raw [S2 Run 4] — **on daily bars at 10 days**. The desk's fires are 4-hour and 78-minute: every swing in the Sept-2026 Daily Briefing was a "4 hour squeeze ideal" [weekly-prep §3]; JC's favourites are daily and 30-minute [`courses/scanner-watchlist-building.md` §2]; S1b-v2 lists intraday fires as open [Reading 5]; and the intraday academic evidence runs the other way (Baltussen: negative-gamma days show intraday momentum [`skills/spotgamma/SKILL.md` §4 #7]). The rule must carry its horizon. (4) "No undefined-risk directional structure" duplicates the standing rule "No naked short options" [REGIME_PLAYBOOK §0]; nothing measured separates defined from undefined risk on fires. It is a risk rule.

*What should change.* Replace the block with: (0) closed bars only, HTF labels at HTF close; (1) no directional entry on a dot state — the state is a premium filter (+0.22, n = 63, in-sample); (2) fire = tier → 0 after ≥ 3 dots [spec]; (3) no *daily* momentum fire in negative gamma [measured]; intraday unmeasured; (4) defined-risk only [risk rule]. Add the taught answer to "fires without follow-through" — scratch on the snap-back into the zone [ULTRA p70] — as "taught, unmeasured (H6)": the operator's error is as much post-fire management as entry, and the prohibitions are silent on it.

### F3 — DECISIVE. The evidentiary standard that killed the squeeze is not the one supporting its successor.

*Plan.* "Four regime rules with CIs — Alive"; "Dealer-gamma regime label — the one measured asset" [PROGRAM_REVIEW §0].

*Evidence.* S1b-v2: three clustering units, spec test, truncation test, chart gate, 32,000/17,894 events [S1b-v2 RESULTS]. S4's four rules: "per-row conditional means with day-block 95% CIs (**whole sample**)" — in-sample; row 4a n = 63 days, backwardation n = 144 [S4 RESULTS]; SPY tier-2 days cluster, so 63 days is a handful of episodes. The walk-forward part of S4 validates only "PREMIUM-always ≈ learned table" (+0.051 vs +0.057 SD/day) — the gamma *conditioning* itself is not walk-forward validated. The review's standing rules now demand three clustered SEs, template (o) and three fill rungs [PROGRAM_REVIEW §2]; none has been applied to S2/S4, as §0 concedes.

*What should change.* Before the desk "switches its default trade" in weeks 1–2 [§5], re-report the S4 rows with week/month clustering and the deflated trial count, run template (o) on S2/S4, and print "n = 63, in-sample" wherever +0.22 is quoted. The switch should follow S4-ext, which §4 calls "the honest order" — yet §5 schedules both in the same fortnight.

### F4 — MATERIAL. The regime-flip exit will churn a 30–45 DTE position.

*Plan.* Exit "50% of credit, or a Vol-Trigger / regime flip, or a time stop — no price stop" [PROGRAM_REVIEW §3].

*Evidence.* The proxy label has P(pos→pos) = 0.89 and a median positive run of 4 days [S2 RESULTS A′]: a flip-exit on a 30–45 DTE spread has an expected hold of ≈ 9 days, median 4, and the flip lands on down days — the exit fires at a loss on the day the label turns. The Carver floor for an SPY $5-wide vertical is ≈ 6 days [HORIZON §1b]. VT and Zero Gamma disagreed by 71 points on 2026-08-25 ("regime is ambiguous between them") [SG-skill §1]. The review types the exit as mean-reversion, and Chan's rule for that family is time or the mean, "never … a stop loss" [REGIME_PLAYBOOK §8] — the flip is a stop in disguise.

*What should change.* Register the flip exit as an arm against "hold to 50%/time stop" and "flip confirmed by N days"; decide whether the label is an *entry* gate (what S4 measured) or an *exit* rule (never measured).

### F5 — MATERIAL. The craft the default trade needs is not specified, and the library disagrees with itself on every element.

*Evidence.* Target: 80% of max (WW slides) / 70% (workbook) / 50% (Sandbox IC, Gambell) / 40% (Sandbox day) [REGIME_PLAYBOOK §9; `courses/weekly-wires.md` §12]. Stop: none for swings ("stops are portfolio (NLV) stops, not position stops" [sandbox §5]) / 50% of max loss (workbook) / 2× credit (day trades). Time stop: Wednesday of expiry week / 3 DTE / "not profitable 25% into the life" [weekly-wires §4]. Adjustment: "roll up to a new ITM PCS" [quick-hits §4], which Natenberg forbids as a size-increasing option adjustment into rich IV [REGIME_PLAYBOOK §9 N7, §8], and which ORATS cannot backtest [`sources/orats/UNIVERSITY_300_400.md` §3d]. Credit: ≥ 25% of width (Sandbox) vs the Otto Δ18 spread at 10%. IV gate: "no IV filter in the course — this is the added gate" [§3.4], with the circularity caveat and the S1 scorecard against realized-to-expiry never run [§11.1]. OPEX skip: untested (SG-skill hook #8). Sizing: margin-for-error in vol points is written [§0] but no card computes it.

*What should change.* All measurable inside the freeze at zero data cost: the ORATS Custom Backtester on the existing login runs EOD 2007→ with per-leg delta/DTE, profit/stop and DTE exits, slippage 75/66/56/53% by leg count [UNIVERSITY_300_400 §3d; Otto chat], and takes the S2 regime dates as a CSV signal (QDP §3). Register one study: strike arm × target {40, 50, 70, 80} × stop {none, 50% of max loss, 2× credit} × time stop {3 DTE, Wed}, regime on/off, three rungs, WFA. That *is* S3 for the new system; the review's queue item 3 folds it away.

### F6 — MATERIAL. Load-bearing pieces of the daily loop remain unmeasured; some are unmeasurable inside the freeze and should say so.

| Loop element (QDP §2) | Measured? | What it takes inside the freeze |
|---|---|---|
| HIRO-reversal entry ("never the level alone") | No; no export, no history [SG-skill §5 #11] | Forward hand log only (workflow-daily EOD #2); hundreds of level events → months; no lake proxy (strikes carry volume, not aggressor side) |
| SpotGamma walls as strike / invalidation | No hold/breach stats published [SG-skill §4 #8]; no backfill | Proxy walls from the S2 OI aggregates 2007→ (S3 already lists "distance to proxy Call Wall"); SG-vs-proxy agreement on the Squeeze Intel `cwall/pwall` archive with **free daily bars**, which the freeze permits [QDP §7 (c)] |
| 2.9× ATR(9) trail, 2-minute | No; the deck teaches the chandelier and trades the close-ratchet study [`courses/desk-documents-2026.md` §F #2] | Daily version: S3 grid {2.4, 2.9, 3.4} now; the 2-minute version needs minute bars — **unmeasurable in the freeze** |
| 1.5 / 2.5 ATR partials | No; 0.35/0.57 on any entry [S1b-v2] | S3 on daily bars, now — the review folds S3 into System 1 and leaves the ladder unrun |
| Squeeze Intel A/B+ picks | No; grade driven by `pc_vol` ρ −0.48, fill look-ahead [ATLAS §3, §6] | H8/H9 with free bars and the `spot` field at n ≥ 60 issues (≈ 6 weeks); model the 3.8% limit |
| $TICK walk-day read | No; ToS-only | Breadth-tick proxy, labelled [ATLAS §7] |
| `contango > 0`, 1.15 gate, OPEX skip | No | ORATS backtester entry filters, now |

*What should change.* Tag each element measured / measurable-now / unmeasurable-in-freeze, and stop listing the last class among "inputs that do not change" [PROGRAM_REVIEW §1]. HIRO and the 2-minute trail are what the desk leans on most and can measure least.

### F7 — MATERIAL. "Taught, unmeasured" is the wrong label for about a third of the 23 cards.

*Plan.* "The 23 system cards and the 13-row matrix stay as vocabulary, visibly labelled 'taught, unmeasured'" [PROGRAM_REVIEW §1 change 5].

*Evidence.* **Contradicted by measurement:** 10.1 Ultra — fire direction, ideal filter and "leads into gamma squeezes" dead or reversed [S1b-v2; S2 Run 4]; 10.2 Pro daily — same, plus "3–5 red dots" and tier depth add nothing (|ρ| < 0.03) [S1b-v2]; 10.4 Big 3 — stack-conditioned fire F2 ≈ F1, bear A+ in negative gamma is the −104 bp case; 10.6 Momo "designed for negative gamma" — reversed at 10 days [S2 exploratory]; 10.12 Sandbox — "IC in all market conditions" dead (crisis PREMIUM −0.19 [S4 row 13]; N2), quiet-range IC edge nil and resolved down (row 6 LONG −0.32); 10.23 Squeeze Intel — long calls on a state that is a premium-selling state; 10.3 and 10.19 — the squeeze component adds nothing, confluence (H4) untested. **Unmeasurable inside the freeze:** 10.11, 10.14, 10.17, 10.18, 10.20 (intraday; the horizon doc argues against the premise), 10.15 (hand anchors), 10.21 (HIRO). **Measurable, unmeasured:** 10.5, 10.7–10.10, 10.16, 10.22 (eight fly hypotheses registered in `courses/fly-notes-and-hg-sg-webinar-2024.md` §11, none run). **Partially supported:** 10.13 Weekly Wires — regime and family match S4 row 1; strike, target, management unmeasured.

*What should change.* Three labels, not one. Retire as *system candidates* — not as vocabulary — the daily-fire directional cards (10.1, 10.2-daily, 10.4 fire, 10.23's long-call default) and strike the Sandbox "all conditions" clause. The review retires "Ideal-Squeeze Momentum" in §3 yet leaves 10.1's (k) row — "Ideal … is the ONLY question" — standing under a "taught, unmeasured" tag; that is the mislabelling it says it is fixing.

### F8 — MATERIAL. The weekly-prep record agrees with the measured rules only by omission, in-sample, and with no power; the disagreements are the informative part.

*Evidence.* The distiller ran the check [`courses/weekly-prep-and-big-picture.md` §9.2]: six of seven Weekly Preps are "consistent with R1 by omission" — they never propose an index fade and never propose selling premium; 1/26 leans against R2; the cycle-dated fades in MTT/BP-AUG/BP-NOV are "the family the desk measured as losing — and the three checkable ones failed as written"; BP-FEB's CCS is "half-right (premium yes, direction no)"; the Aug-2024 week's direction matched R3 while its premium sales did not. Caveats: (i) Jan–May 2026 lies *inside* S4's 2016-07→2026-06 fit window — not independent validation; (ii) each realized column is one 10-day draw; (iii) a bull read in a bull regime is trivially consistent with R1, whose directional content is "long is the drift". What the record does show is *how the instructors use the squeeze live*: as a state/permission filter on 3-day and 4-hour charts ("SPY – 3d sqz remains the most direct signal" [WP-0105]; "no ideal squeeze setup on META … no reason to rush" [DB p2]), with direction from TM scores and levels — structurally the review's own proposal, expressed as sector longs rather than premium. The one instructor rule stable across two years, "buy the dip at VIX 20" [SOTM p7; DB p37], falls in S4's row 7 (weakly premium, no long edge), not the crisis row — untested.

*What should change.* Cite §9.2 as supportive-but-weak and register its two cheap tests (Hadik windows vs the 10-session-extremum null; the VIX-20 dip).

### F9 — MINOR. Measured-adjacent content is discarded with the fire.

The 1.5-ATR "normal range" claim (H7 [`simpler-spotgamma-course-notes.md` §E]) is a range statistic that bears on short-strike placement for the new default and costs one query on daily bars; the multi-timeframe "fuse" (H4 [`courses/multi-squeeze-pro-class.md` §11]) and the fire-as-vol-event are the two squeeze uses S1b-v2 left open [Reading 5]. The review keeps only the last [§2 queue 5]. Keep H7 with System 1; log H4 as a deferred single arm.

### F10 — MINOR. The directional-exception rule is the weakest-evidenced change.

"Directional trades … only in positive gamma, only with momentum" [PROGRAM_REVIEW §1 change 2] rests on S2's unregistered exploratory (+6.4 bp on universe names), while the registered SPY test gives row 1 LONG −0.10 [−0.22, +0.01] [S4 RESULTS]. Single names and the index differ, but the review presents one rule. Label it "exploratory, single-name, unregistered".

## 3. What the plan gets right

- Killing the fire, the ideal filter, the routers and Candidate 1 on the evidence as run; the CEMETERY rows are correctly charged (family count 19) [`research/CEMETERY.md`].
- Keeping the journal as "the only forward evidence the freeze allows" and grading plan adherence [PROGRAM_REVIEW §1; QDP §2 step 6]; the SG-skill's EOD journal spec is the only route to a HIRO sample [`skills/spotgamma/references/workflow-daily.md` EOD #2].
- Running S4-ext before trusting either bear sign — "a decade of V-bottoms" is the right worry [S4 RESULTS Reading 2].
- Naming code≠spec and template item (o); the S1b/OptionsRR coincidence (1.67% / 1.92% capture) is the strongest process finding in the repo.
- The five operator decisions in §4 are the right five; decision 4 should govern §5's timetable.

## 4. Open questions this lens cannot settle

1. **P&L of a PCS at the Put Wall vs ATM, 30–45 DTE, positive gamma, 50% rung?** ORATS custom backtest with the S2 regime as CSV signal (F5) — one week, no purchase.
2. **Does the daily negative-gamma prohibition hold on 4-hour and 78-minute fires?** Needs a minute lake the freeze does not fund (F2).
3. **Do SpotGamma walls and the S2 proxy walls agree, and do walls hold?** Squeeze Intel archive + free daily bars; proxy-wall hold rates 2007→ (F6).
4. **Is row 4a (+0.22, n = 63) an episode effect?** Week/month clustering and the 2007–2016 extension (F3).
5. **Is the regime label an entry gate or an exit rule?** Only a registered arm decides it (F4).
6. **Which instructor's premium craft survives?** The Weekly Wires ATM/L1 rule is the only taught 15–30-DTE PCS with a level and a trend filter [`courses/weekly-wires.md` §3a, §11 H_PCS]; never backtested; the natural first arm.
