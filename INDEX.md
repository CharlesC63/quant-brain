# quant-brain — INDEX (read this first)

Purpose: persistent, curated knowledge base + skills so Claude carries the same quant/trading understanding into every session. Nothing here is a gate value or a trading decision; it is research vocabulary, specs, base rates, and sources.

| Path | Read when… |
|---|---|
| `docs/PLATFORM_MAP.md` | you need to know what ORATS / SpotGamma / Simpler / TrendSpider / ToS each do and how they connect to the user's three goals |
| `skills/orats/` | any ORATS field, endpoint, CLI, or methodology question (corrected 1.2.0 bundle) |
| `skills/spotgamma/` | any GEX / dealer-positioning / walls / HIRO / TRACE / regime question |
| `skills/trendspider/` | porting thinkscript, TrendSpider scripting, Strategy Tester, Scanner, ML Quant Lab |
| `docs/TEXTBOOK_DOCTRINE.md` | READ BEFORE ANY TRADING OR RESEARCH DECISION: what the nine Tier-1 textbooks say the desk must do, organized by decision (reading the regime, choosing the structure, sizing/adjusting, 0DTE, validating a claim), the six tensions between sources with resolutions, the 21-row Simpler-vs-textbook contradiction register, and what is still missing |
| `domains/options-pricing-greeks/books/` | Natenberg (4 parts): vol as std-dev, Greeks near expiry, the four (gamma,vega) spread families, vertical ATM rule, margin for error, vol forecasting windows/weights, early exercise, collars, index settlement/biases, skew/kurtosis, position analysis, pricing math |
| `domains/backtesting-and-validation/books/` | AFML (2 parts), Aronson (3 parts), DSR + Harvey-Liu-Zhu, Pardo: labeling, sample weights, purged/embargoed CV, CPCV, PSR/DSR/MinBTL, structural breaks, HRP; detrending, data-mining bias, WRC/MCP; multiplicity hurdles; walk-forward/WFE, parameter plateau, sample rules, kill switches |
| `domains/strategy-design/books/` | Chan 2013 (MR vs momentum tests, half-life, Bollinger MR, PEAD, roll-return momentum, Kelly/CPPI, VIX>35 flip); Chan *Quantitative Trading* 2nd ed. (minimum backtest/paper-trading length table, ≤ 5 parameters, truncation look-ahead test, Kelly F* = C⁻¹M with half-Kelly + worst-loss cap and daily rebalancing, stops only for momentum regimes, O-U half-life exits, CPO, cointegration vs correlation, seasonal futures) |
| `domains/portfolio-and-ml/books/` | MLAM 2020: denoising/detoning, ONC clustering, financial labels, MDI/MDA/clustered importance, NCO, false-strategy theorem |
| `evals/` | question banks per book (≈ 515 Q) — use to self-test before relying on a book's claims |
| `sources/VERIFICATION_BOOKS_2026-08-27_*.md` | adversarial spot-checks of the book notes vs page text (280 claims, 4 fixes) |
| `docs/QUANT_DESK_PROGRAM.md` | the build plan: desk → research engine → system design → autonomous system, with the 90-day sequence |
| `docs/REGIME_PLAYBOOK.md` | THE DISCRETIONARY PLAYBOOK: regime taxonomy + morning card, 13-environment master matrix, 11 structure references (calls/puts, CDS/PDS, PCS/CCS, IC, flies, BWB, calendars, stock/futures), decision tree + regime-flip table, bearish and chop playbooks, 0DTE parked, sizing, 23 system cards (Ultra, Big 3, True Momentum, Momo, RAF, Quick Hits, Sandbox, Weekly Wires, Rotation, Voodoo, Layup, VBS, VScore, Small Account, Flow Secrets, Henry flies, Squeeze Intel), regime classifier v0 + router + conflict table |
| `docs/ZERO_DTE_PLAYBOOK.md` | 0DTE on SPX/SPY/QQQ: verdict + base rates, mechanics, six-type day classifier (SpotGamma gamma sign, VIX1D, ORATS contango, $TICK/MAG7, squeeze phase, calendar), structures per day type from the Simpler rules, Simpler-intraday→0DTE map, tool layer (VIX1D EM, VWAP σ, MAG7, HIRO/TRACE), do-not-trade list, S6 tests on the lake, daily card; Appendix A = prior OptionsRR track (not adopted) |
| `docs/REPO_OPS.md` | how the repo is pushed to the Desktop and committed from a session (the mount forbids unlink — lock-file workaround), and what must never be written |
| `sources/data-lake/ORATS_MIRROR_TOPUP.md` | operator runbook: the 49 missing SMV strike days (2026-06-25 → 09-02) + the truncated 2026-06-18, sync/transcode/derive commands, what unblocks S2 part (A) |
| `sources/tos-suite/` | the other session's ToS studies (Regime Detector v10.2, Operative Mean Detector, Timeframe Selector v1.1, VIX1D EM, VWAP σ, MAG7) + README with the v10.2 critique |
| `sources/optionsrr-zero-dte/` | OptionsRR's Jun-2026 0DTE track docs — kept for the data-foundation facts and prior measurements only |
| `docs/discretionary/MEAN_AND_TIMEFRAME.md` | discretionary note: the operative-mean ladder (8/21/50 as a velocity readout), timeframe-by-job table, structure-by-timeframe, velocity gauge; lists the other-session ToS suite still to add |
| `sources/data-lake/LAKE_ACCESS.md` | HOW TO REACH THE DATA: 703 lake layout, `optionsrr` AWS profile + presign recipe, Athena `quant_brain` tables (ivs_c/uf_c/bars_c, top-2,000 names 2015→), the `liquid_chain` universe rule, probed schemas and the ORATS-field → lake-column mapping |
| `docs/SIGNAL_RESEARCH.md` + `research/S1..S6` | original signal research: method, signal families (surface compression, GEX proxy, flow×coil, earnings, microstructure, cross-asset vol), entry/exit design, three pre-registered experiments; `research/CEMETERY.md` for failures |
| `domains/technical-systems/simpler/ATLAS.md` | ONE-STOP map of every Simpler system: primitives, exact squeeze definitions, decision rules + contradictions, claimed stats, repaint register, reproducibility, 25-hypothesis research agenda, glossary |
| `domains/technical-systems/simpler/VERIFIED_CLAIMS.md` | append-only register of operator questions checked against the raw Simpler sources with verbatim citations (VC-1: DTE by chart timeframe) |
| `domains/technical-systems/simpler/indicators/` | 31 clean-room specs of the Simpler thinkscripts (inputs, math, signals, repaint audit, portability, hypotheses) — 2026-09-03 added the Gambell 9×2.9 ATR flip stop + chandelier label, PDH/PDL/PDC, SwingLevelsPRO (100/100, look-ahead by construction), 2Y−FFR HIKE/CUT label, cumulative and comparative $TICK, GRaB candles, FibQueen 8/34 trigger |
| `domains/technical-systems/simpler/courses/` | 18 course distillations (rules, numbers, worked trades, hypotheses, contradictions) |
| `domains/technical-systems/simpler-spotgamma-course-notes.md` | Squeeze Ultra rules as taught, SpotGamma case-study rules, ATR stop, testable hypotheses |
| `sources/orats/DASHBOARD_INDICATOR_CATALOG.md` + `.tsv` | the 752 ORATS Stock Scanner fields, Optimizer presets, 18 scan templates (Low IV30d …), and why the TTM Squeeze has no native ORATS equivalent |
| `sources/squeeze-intel/analysis/REPORT.md` | reverse-engineering of the Squeeze Intel grade on 21 issues |
| `sources/VERIFICATION_2026-08-26.md` | adversarial spot-check of all distillations |
| `templates/` | the spec and course-notes templates every future ingestion must follow |
| `sources/INVENTORY.md` | what source material exists (textbooks, thinkscripts, courses) and what's been ingested |
| `sources/squeeze-intel/SCHEMA.md` | the nightly Squeeze Intel JSON fields and how they map to SpotGamma/ORATS |
| `sources/research/*.md` | raw research notes with URLs (ORATS, SpotGamma, Simpler, browser findings) |
| `sources/orats-skill-verification.md` | claim-by-claim audit of the ORATS skill |

Conventions: every claim carries a source tag; `[UNVERIFIED]` means exactly that; vendor statistics are hypotheses until re-derived on our own data; Simpler source code is never stored — only specs.

Textbook status (2026-09-03): Tier 1 = 9/9 distilled and verified (Chan *Quantitative Trading* ingested 2026-09-03 from Perlego; Ch. 3–8 verified against the raw text). Tier 2 (Crack, Carter, Chan *Machine Trading*, OHLCV playbook, …) not yet distilled — Crack and the OHLCV playbook are already OCR'd.

Research status: **Data freeze 2026-09-03** — lake edge 2026-06-24 is the research edge until the system proves out (QDP §7); S2 part (A) parked. **S4 run 1 2026-09-03** — neither the v0 router nor Regime Detector v10.2 beats "always sell premium"; four measured regime rules replace the routing column in REGIME_PLAYBOOK §11. **S2 run 2026-09-03** — 19-year dealer-gamma regime label built and validated internally (negative gamma: 2.3× next-day |move|, realized/implied 0.92 vs 0.70; momentum works only in positive gamma); table in `research/S2-gex-proxy-regime/data/`. **S1b run 2026-09-03** — the daily squeeze fire has no directional edge over unconditional momentum-direction entry (train + valid); claim in CEMETERY. **S1 run 2026-09-02** — hurdle not met on train and valid (VRP dominates; compression predicts slightly *less* 10-day expansion); claim in CEMETERY, base rates in REGIME_PLAYBOOK §9; follow-ups (fire event, 20–40d horizon, direction) to register. S2–S6 not yet run.

Next to build: Tier 2 distillation, `skills/squeeze-systems`, `skills/thinkscript-port`, `skills/research-critique`; then run S1 (surface compression) on ORATS EOD as the proof-of-loop experiment.
