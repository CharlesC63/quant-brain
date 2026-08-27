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
| `domains/strategy-design/books/` | Chan 2013 (MR vs momentum tests, half-life, Bollinger MR, PEAD, roll-return momentum, Kelly/CPPI, VIX>35 flip); Chan *Quantitative Trading* is a STUB (source PDF is a placeholder) |
| `domains/portfolio-and-ml/books/` | MLAM 2020: denoising/detoning, ONC clustering, financial labels, MDI/MDA/clustered importance, NCO, false-strategy theorem |
| `evals/` | question banks per book (≈ 470 Q) — use to self-test before relying on a book's claims |
| `sources/VERIFICATION_BOOKS_2026-08-27_*.md` | adversarial spot-checks of the book notes vs page text (280 claims, 4 fixes) |
| `docs/QUANT_DESK_PROGRAM.md` | the build plan: desk → research engine → system design → autonomous system, with the 90-day sequence |
| `docs/REGIME_PLAYBOOK.md` | THE DISCRETIONARY PLAYBOOK: regime taxonomy + morning card, 13-environment master matrix, 11 structure references (calls/puts, CDS/PDS, PCS/CCS, IC, flies, BWB, calendars, stock/futures), decision tree + regime-flip table, bearish and chop playbooks, 0DTE parked, sizing, 23 system cards (Ultra, Big 3, True Momentum, Momo, RAF, Quick Hits, Sandbox, Weekly Wires, Rotation, Voodoo, Layup, VBS, VScore, Small Account, Flow Secrets, Henry flies, Squeeze Intel), regime classifier v0 + router + conflict table |
| `docs/ZERO_DTE_PLAYBOOK.md` | 0DTE on SPX/SPY/QQQ: verdict + base rates, mechanics, six-type day classifier (SpotGamma gamma sign, VIX1D, ORATS contango, $TICK/MAG7, squeeze phase, calendar), structures per day type from the Simpler rules, Simpler-intraday→0DTE map, tool layer (VIX1D EM, VWAP σ, MAG7, HIRO/TRACE), do-not-trade list, S6 tests on the lake, daily card; Appendix A = prior OptionsRR track (not adopted) |
| `sources/tos-suite/` | the other session's ToS studies (Regime Detector v10.2, Operative Mean Detector, Timeframe Selector v1.1, VIX1D EM, VWAP σ, MAG7) + README with the v10.2 critique |
| `sources/optionsrr-zero-dte/` | OptionsRR's Jun-2026 0DTE track docs — kept for the data-foundation facts and prior measurements only |
| `docs/discretionary/MEAN_AND_TIMEFRAME.md` | discretionary note: the operative-mean ladder (8/21/50 as a velocity readout), timeframe-by-job table, structure-by-timeframe, velocity gauge; lists the other-session ToS suite still to add |
| `docs/SIGNAL_RESEARCH.md` + `research/S1..S6` | original signal research: method, signal families (surface compression, GEX proxy, flow×coil, earnings, microstructure, cross-asset vol), entry/exit design, three pre-registered experiments; `research/CEMETERY.md` for failures |
| `domains/technical-systems/simpler/ATLAS.md` | ONE-STOP map of every Simpler system: primitives, exact squeeze definitions, decision rules + contradictions, claimed stats, repaint register, reproducibility, 25-hypothesis research agenda, glossary |
| `domains/technical-systems/simpler/indicators/` | 27 clean-room specs of the Simpler thinkscripts (inputs, math, signals, repaint audit, portability, hypotheses) |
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

Textbook status (2026-08-27): Tier 1 = 8/9 distilled + verified (Chan *Quantitative Trading* pending a genuine PDF). Tier 2 (Crack, Carter, Chan *Machine Trading*, OHLCV playbook, …) not yet distilled — Crack and the OHLCV playbook are already OCR'd.

Next to build: Tier 2 distillation, `skills/squeeze-systems`, `skills/thinkscript-port`, `skills/research-critique`; then run S1 (surface compression) on ORATS EOD as the proof-of-loop experiment.
