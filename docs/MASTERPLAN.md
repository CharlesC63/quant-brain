# MASTERPLAN — the single source of truth for the quant-brain program

*Written 2026-09-05, after S7. This document **supersedes** the sequencing sections of every earlier plan: `QUANT_DESK_PROGRAM.md` §6, `PROGRAM_REVIEW_2026-09-04.md` §5, and `PROGRAM_AUDIT_2026-09-04.md` "Corrected direction". Those files remain as the record of how the plan got here; this one says where it is going. When the plan changes, this file changes, with a dated entry in §8. `CLAUDE.md` §4 is the short form and must agree with this file.*

## 1. The goal, in one paragraph

Charles trades options discretionarily on thinkorswim with Simpler Trading's squeeze systems, SpotGamma and ORATS. The program has three tracks that share one evidence base: **(A) a discretionary desk** that trades only what has been measured or is explicitly labelled unmeasured; **(B) a signal-research engine** that pre-registers claims, measures them on the frozen 703 lake, and buries what fails; and **(C) an automated system**, which exists only once (B) has produced a rule that clears its registered hurdle, survives a refutation holdout, reconciles on paper, and runs small-live under the amended proof gate (`QUANT_DESK_PROGRAM.md` §7, 2026-09-05). **Done** for the program means: one such system trading small and live, with the desk's discretionary rules restricted to what the same evidence supports. Nothing is bought, promoted or scaled on a vendor's claim, an instructor's claim, or an in-sample table.

## 2. System design — the four layers, as they stand today

```
Layer 4  AUTONOMOUS SYSTEM   ── no system exists to run. Mechanics designed (QDP §5), gate amended (QDP §7). Dormant.
Layer 3  SYSTEM DESIGN       ── NO CANDIDATE. Ideal-Squeeze Momentum retired (S1b-v2); Gamma-Regime Premium retired (S7).
Layer 2  RESEARCH ENGINE     ── running. Frozen lake 2007→2026-06; 10 studies; template (a)–(o); 3 rungs; 3 cluster units.
Layer 1  THE DESK            ── running, discretionary, with NO measured default trade. Journal is the forward evidence.
Layer 0  KNOWLEDGE BASE      ── done. 35 books, 25 courses, 31 specs, ORATS, horizon research. No further ingestion.
```

Each layer consumes only what the layer below has verified. The design is unchanged from `QUANT_DESK_PROGRAM.md` §1 and is still right; what has changed is that **the evidence emptied Layer 3.** Both candidate systems the program was built around have now been measured and retired — the squeeze fire on the taught event with the operator's own chart confirming the encoding, and gamma-gated premium in dollars with the gate running the wrong way. That is the engine working. It also means the honest description of the program today is: *a desk with a measured vocabulary and no measured trade, and a research engine with one registered candidate left.*

**What each layer must do next.**
- **Layer 1** keeps running on the four things the evidence supports: the regime read as a *realized-volatility* statement (not an entry rule), the four squeeze prohibitions with closed-bars-only as rule 0, the system cards labelled contradicted / measurable / unmeasurable, and the journal graded on plan adherence. Its trade selection is discretionary and *labelled* discretionary. On intraday charts in negative gamma it is in undetermined territory until S5 arm (D) runs.
- **Layer 2** runs the queue in §5. Every registration obeys `templates/HYPOTHESIS_TEMPLATE.md` (a)–(o); the trial families and counts are in `CLAUDE.md` §3.
- **Layer 3** is repopulated only by a study that passes. The next candidate is S8.
- **Layer 4** stays dormant. Building it before a system exists is the OptionsRR pattern the audit warned against.

## 3. The evidence ledger — what is dead, what is alive (details in the files)

| Object | Status | File |
|---|---|---|
| Daily squeeze *state* → vol expansion | dead — VRP dominates | S1 |
| Daily squeeze *fire* as taught (tier → 0, L = 21, chart-conformed 44 dates) | dead — P(+1.5 ATR first) 0.35 = control | S1b-v2 |
| Daily fire by gamma regime | dead, reversed | S2(B)-v2 |
| 13-row router, Regime Detector v10.2 | dead | S4 |
| Playbook rule (ii) (squeeze in positive gamma → premium) | dead — increment +0.03 SD on spec bands | CONFORMANCE_2026-09-05 |
| **Gamma-gated index put-spread selling** | **dead, wrong sign** — gate cost −0.044/unit risk/trade 2016–21, nothing 2022–24 | **S7** |
| Unconditional index premium | ballast at best — ≈ 0 at realistic fills after 2021 | S7 |
| Dealer-gamma label 2007→2026 | **alive**, reproducible (v2; 95.1% agreement with frozen v1); a realized-vol regime; sign undetermined on ≈ 18% of days | S2 A′, Amendment 3 |
| Three S4 rules, re-scoped as realized-vol statements | alive as statements, not as trades | S4, playbook §11 |
| Base rate: any momentum-direction entry, +1.5/−1 ATR | 0.35 / 0.57, every regime and squeeze state | S1b-v2, S2 |
| 195m / 78m / 30m anything | **unmeasured** | S5 (unparked) |
| Cross-sectional single-name options anomalies | **registered, unrun** — the operator's own recommended core | S8 |

## 4. Process rules the plan depends on (binding; see `CLAUDE.md`)
Sources of intelligence = this repo + OptionsRR only. Register before outcomes; append-only records; arm × block trial counting per family; template item (o) before any outcome; three fill rungs; three cluster units; daily-horizon results are never quoted as intraday; holdouts opened once by the operator with a ledger row; the knowledge base proposes, the operator decides.

## 5. Tasks — ordered, with dependencies, owner, and what "done" means

| ID | Task | Why | Depends on | Owner | Done when | Status |
|---|---|---|---|---|---|---|
| **T0** | Confirm this masterplan and the withdrawal of the premium default | Everything below assumes it | — | Operator | Says so | open |
| **T1** | Rebuild the research lake on the Mac (`bash scripts/bootstrap_lake.sh`) | The data lived only in the cloud sandbox | AWS profile `optionsrr` | Claude Code | Panel hash reported; v1 label reproduces 33,461/33,464; `lake/` populated | **done 2026-09-05** — panel 4,528,291 rows / 1,975 tickers (local byte hash 5093886e8c141c09 vs cloud c6cc09a0330afd5a, writer-dependent; content fingerprint d9d6485ebeaea1e7 on both machines via `scripts/content_fingerprint.py`); v1 label 33,461/33,464; v2 label identical on 33,463 rows; S1b-v2 fires 119,749 reproduced; single-part inputs verbatim at their recorded hashes — `sources/data-lake/LAKE_ACCESS.md` "Local rebuild" |
| **T2** | **S8 gate**: implement the IV−HV sort and replicate the Goyal–Saretto sign and magnitude on train at mid, using only the priors already in `HORIZON_AND_FEASIBILITY.md` | The blocking conformance gate of the last candidate; no new literature | T1 | Claude Code | Q5−Q1 inside the registered band [+3%, +30%]/mo, or a halt | **HALTED 2026-09-05** — EW Q5−Q1 at mid gross **+0.07%/mo** (t 0.04, 62 train months; VW +0.77%), quintiles non-monotone (Q1 6.0 / Q3 10.7 / Q5 6.1%); panel and construction verified (straddle return tracks RV/IV at 0.86; March-2020 straddles +325% AAPL, +786% SPY); the registered P1 (`iv_rv_gap_30d` = IV − 20-day HV) is not Goyal–Saretto's log(HV_12m/IV) (Spearman −0.21, rank autocorrelation −0.03 vs 0.53). Trial 1 charged. **DG-7 (operator): re-register P1 as log(HV_252/IV_30) and re-run as trial 2, or stop S8.** `research/S8-cross-sectional-options/RESULTS.md` Run 1 |
| **T3** | S8 train, then validation, unchanged | The core line | T2 passes | Claude Code | RESULTS written; CEMETERY or a Layer-3 candidate | blocked on DG-7 |
| **T4** | S5 arm (D) — does the gamma effect invert intraday? Extract `I:SPX` from the index 1-minute mirror (2023→2026-06), aggregate to 15m/30m/78m, measure continuation by regime at intraday vs daily horizons | A safety question for the desk's intraday decisions; cheap; a sign test, no MinBTL problem | T1; operator-run extraction (≈ 106 GB of daily CSVs read on the Mac, `I:SPX` rows kept) | Operator runs the pull; Claude Code the rest | Sign at intraday vs daily with CIs; playbook §11 scope note updated | open |
| **T5** | S5 arms (A) and (B) — the timeframe ladder and lower-timeframe trigger into a daily hold | The desk trades 195m/78m; nothing there is measured | T4 data; **ToS bar-grid conformance** against operator screenshots (the S1b lesson) | Claude Code + operator screenshots | Ordering claim tested at three rungs; (B) contrast with three cluster units; MinBTL caveat stated | open |
| **T6** | S4-ext 2007–2015, registered as the gamma family's once-opened holdout | The only virgin data for the label; decides whether the bear-side statements survive 2008/2011 | T1 | Claude Code; operator opens the holdout | RESULTS; rules confirmed or struck | open, lower priority now that no trade conditions on the gate |
| **T7** | Desk hygiene, ongoing: journal every session graded on plan adherence; prohibitions in force; cards labelled | The only forward evidence the freeze allows | — | Operator | Journal entries exist and are read at each review | ongoing |
| **T8** | Operator's own one-name-year chart count at ±15% (the registered gate, never performed as written) | Closes a scope note in the record | — | Operator | One name-year counted; gate file updated | open, low |
| **T9** | S7 SPX robustness with SPXW merged | Only if index premium is ever revisited; cannot flip a wrong-signed contrast | T3 fails *and* the operator asks | Claude Code | — | deferred |
| **T10** | S6 (0DTE), narrowed to credit-side defined-risk arms + counter-arm (d), run last | Runs against an external "closed" verdict; a null is confirmation | T3–T5 done | Claude Code | — | last |
| **T11** | Layer 4 read-only brief, then paper rung | Only once a system exists | A study passing T3 or T5 | Claude Code; operator's risk numbers | Reconciliation clean for a quarter | **not started, by design** |

**The critical path is T1 → T2 → T3; T1 is done and T2 halted at its gate (2026-09-05), so the next step is the operator's DG-7.** If S8 fails its gate or its hurdle, the program has no candidate from the ingested library, and the next decision is the operator's (§6, DG-4).

## 6. Decision gates outstanding — the operator's, not the repo's

| ID | Decision | Recommendation |
|---|---|---|
| DG-1 | Accept S7's verdict: the "sell premium in positive gamma" default is withdrawn; the desk has no measured default trade | Yes — the record already says so; this confirms it |
| DG-2 | S8 weighting: dollar-volume-weighted (no market cap in the lake) vs equal-weight only | Equal-weight primary, dollar-volume reported |
| DG-3 | Adopt S7's zero-bid convention repo-wide (mark 0.00, flag, halt at > 1%) | Yes |
| DG-4 | **If S8 fails: what next?** The ingested library then has no unspent candidate with a literature prior. Options: (a) S5 arms A/B as the last squeeze question; (b) revisit index premium unconditionally as ballast with the exit/craft study; (c) go look elsewhere — which requires the operator to lift the sources rule | Decide only when it happens; (a) first |
| DG-5 | Risk numbers (per-trade risk, CPPI fraction, drawdown multiplier, daily loss) | Needed only when a system exists; leave unset |
| DG-6 | Buying data (lifting the freeze) | Only at the amended §7 step (3); not now |

## 7. What would change this plan
S8 passing (Layer 3 gets a candidate; T11 wakes up). S5 arm (D) showing the intraday inversion (the desk's negative-gamma rules flip on intraday charts). S5 arm (B) showing that a 78m trigger adds to a daily hold (the squeeze returns, as a timing tool, on the timeframe the desk uses). The operator lifting the sources rule (new families become possible). Nothing else on the horizon should change it, and a plan that changes for other reasons should say why here.

## 8. Change log
- **2026-09-05** — created after S7. Supersedes QDP §6, REVIEW §5, AUDIT "Corrected direction". Layer 3 empty; critical path T1 → T2 → T3.
- **2026-09-05 (later)** — **T1 done.** Lake rebuilt on the Mac by `scripts/bootstrap_lake.sh` (two passes, exit 0; `python3` there is 3.14.1 / pandas 2.3.3 / pyarrow 23.0.0, not the 3.11 assumed — every rebuild reproduced regardless). Panel: 4,528,291 rows, 1,975 tickers, 2016-07-05 → 2026-07-09; byte hash 5093886e8c141c09 (cloud c6cc09a0330afd5a — writer-dependent, not a data difference: the library-independent content fingerprint `scripts/content_fingerprint.py` is d9d6485ebeaea1e7 on the Mac and in the cloud copy the S-files used). v1 regime label reproduces 33,461/33,464; rebuilt v2 label identical to the frozen copy on all 33,463 rows; S1b-v2 events reproduce fires_total 119,749 exactly; gex_strikes / gamma_profile / s7 puts verbatim at 3b1e8a6141721086 / 7def87e48e2a9a0d / 5516dedae8c97d44. Script defect fixed the same day: it had re-written single-part downloads through pandas, breaking the recorded input-hash chain. Full table: `sources/data-lake/LAKE_ACCESS.md` "Local rebuild". **Next: T2**, the S8 Goyal–Saretto replication gate.
- **2026-09-05 (T2)** — **S8 gate run and halted.** Arm A5 (P1 sort, un-hedged ATM straddle, train, mid, gross): Q5−Q1 **+0.07%/mo**, t 0.04 over 62 months — outside [+3%, +30%]. Diagnosis per item (o)(3): the panel and the straddle construction pass (straddle return vs realized/implied 0.86 month-level; AAPL/SPY March-2020 straddles +325%/+786%); **the predictor fails** — the lake's `iv_rv_gap_30d` is implied minus 20-day realized (rank autocorrelation −0.03, Spearman −0.21 with log HV_252/IV_30) and is not the Goyal–Saretto variable. Cost fact: at 50% of spread the long-short straddle spread is −20.8%/mo (t −11) regardless of signal. Data: Athena `s8_straddle_quotes` (16.3M rows, $0.25); **57 undocumented lake holes 2021–2025** found and recorded in `LAKE_ACCESS.md`. Environment: the Mac's `python3` (3.14 + numpy 1.26.4) corrupts datetime pivots — a 3.11 venv is now the runtime; the gate is identical under both. Cross-sectional family: 1. **New decision gate DG-7** (operator): re-register P1 as log(HV_252/IV_30) → trial 2, or stop S8. T3 blocked on it.
