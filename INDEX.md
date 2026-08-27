# quant-brain — INDEX (read this first)

Purpose: persistent, curated knowledge base + skills so Claude carries the same quant/trading understanding into every session. Nothing here is a gate value or a trading decision; it is research vocabulary, specs, base rates, and sources.

| Path | Read when… |
|---|---|
| `docs/PLATFORM_MAP.md` | you need to know what ORATS / SpotGamma / Simpler / TrendSpider / ToS each do and how they connect to the user's three goals |
| `skills/orats/` | any ORATS field, endpoint, CLI, or methodology question (corrected 1.2.0 bundle) |
| `skills/spotgamma/` | any GEX / dealer-positioning / walls / HIRO / TRACE / regime question |
| `skills/trendspider/` | porting thinkscript, TrendSpider scripting, Strategy Tester, Scanner, ML Quant Lab |
| `docs/QUANT_DESK_PROGRAM.md` | the build plan: desk → research engine → system design → autonomous system, with the 90-day sequence |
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

Next to build: `domains/backtesting-and-validation/` (AFML, DSR, Harvey-Liu-Zhu), `domains/options-pricing-greeks/` (Natenberg, MLAM), `skills/squeeze-systems`, `skills/thinkscript-port`, `skills/research-critique`, `evals/` question bank. First book: Chan 2013 (proof-of-loop).
