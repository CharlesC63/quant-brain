# Source Inventory — Research_Text library

Library root: `~/Library/Mobile Documents/com~apple~CloudDocs/Projects/Research_Text`
Inventoried: 2026-08-25. 33 files → 26 unique sources after removing 5 `- Copy` duplicates and 2 samples of books already held in full.

Status legend: **text** = extracts cleanly · **OCR** = scanned, needs OCR before ingestion · **weak** = partial text layer, verify per chapter.

## Tier 1 — ingest first (directly load-bearing for OptionsRR research discipline + core mentor curriculum)

| # | Source | Domain(s) | Pages | Extract | Notes |
|---|--------|-----------|-------|---------|-------|
| 1 | Chan — *Algorithmic Trading: Winning Strategies and Their Rationale* (2013) | backtesting, mean-reversion/momentum, OHLCV systems | 225 | text | **Proof-of-loop candidate.** Clean text, tightly scoped, maps onto the 7 operator systems. |
| 2 | López de Prado — *Advances in Financial Machine Learning* | backtesting-and-validation (purged CV, DSR, meta-labeling, bet sizing) | 393 | weak | The repo's methodological spine; evals can be checked against existing repo code. Verify text layer chapter by chapter. TOC sample `e01_…` is redundant. |
| 3 | Bailey & López de Prado — *Deflated Sharpe Ratio* (paper) | multiplicity / validation | 22 | text | Short; ingest alongside AFML ch. 14. |
| 4 | Harvey, Liu, Zhu — *…and the Cross-Section of Expected Returns* | multiplicity, t-stat hurdles | 64 | text | Pairs with DSR; justifies the repo's trial-count discipline. |
| 5 | Aronson — *Evidence-Based Technical Analysis* (2007) | validation, data-mining bias, TA claims testing | 544 | text | Large scanned-but-OCR'd file (68 MB). Core for "don't launder heuristics into decisions." |
| 6 | Natenberg — *Option Volatility & Pricing* (1994) | options-pricing-greeks, vol trading | 475 | **OCR** | The options foundation. Needs OCR pass first. |
| 7 | Chan — *Quantitative Trading: How to Build Your Own Algorithmic Trading Business* | business of quant, backtesting basics, Kelly | 220 | text | `L-0016903735` is a 25-page sample of this — drop it. |
| 8 | Pardo — *Design, Testing, and Optimization of Trading Systems* | walk-forward, optimization, robustness | 175 | **OCR** | Walk-forward canon; OCR needed. |
| 9 | López de Prado — *Machine Learning for Asset Managers* (Cambridge Elements, 2020) | denoising/detoning, ONC clustering, financial labels, MDA/clustered feature importance, HRP/NCO, backtest overfitting | 150 | text (OCR'd) | Compact successor to AFML. File: `Machine Learning for Asset Managers - Lopez de Prado 2020 (OCR).pdf`. Prose OCR clean; formulas must be re-read from page images during distillation. |

## Tier 2 — ingest second (broadens the base; strong mentor value)

| # | Source | Domain(s) | Pages | Extract | Notes |
|---|--------|-----------|-------|---------|-------|
| 9 | Kaufman — *Trading Systems and Methods* (TSaM) | technical-systems encyclopedia | 1232 | text | Reference, not read-through. Ingest by chapter on demand (indicator ports). |
| 10 | Chan — *Machine Trading* (2017) | ML strategies, options, execution | 267 | text | |
| 11 | Tsay — *Analysis of Financial Time Series* (2nd ed.) | time-series stats, GARCH, vol models | 638 | text | Mentor-track heavy; ingest vol chapters first. |
| 12 | Hastie, Tibshirani, Friedman — *Elements of Statistical Learning* | ML foundations | 764 | text | Reference; ingest only chapters AFML leans on (CV, boosting, RF). |
| 13 | Jaynes — *Probability Theory: The Logic of Science* (partial, 95 pp) | probabilistic reasoning | 95 | text | Mentor track. |
| 14 | Chen & Ankenman — *The Mathematics of Poker* | EV, variance, bankroll/Kelly | 367 | text | Bet-sizing intuition; pairs with AFML ch. 10. |
| 15 | Fama — *Efficient Capital Markets II* (1991) | market structure, EMH | 43 | text | |
| 16 | *Evolutionary Optimization of Trading Strategies* | optimization / overfitting risk | 157 | text | Read critically — mostly a cautionary source. |
| 17 | *Finding Edge in OHLCV Data — Quant Team Playbook* | OHLCV edge synthesis | 4 | **OCR** | Own synthesized doc; short, OCR trivial. |

## Tier 3 — selective or deferred

| # | Source | Domain(s) | Pages | Extract | Notes |
|---|--------|-----------|-------|---------|-------|
| 18 | Miner — *High Probability Trading Strategies* (2008) | discretionary TA setups | 290 | text | Mine for testable hypotheses only; not a methodology source. |
| 19 | Carter — *Mastering the Trade* (2006 / 2nd ed. 2012) | discretionary intraday setups | 213 / 4029* | **OCR** | *2nd-ed. page count is an artifact of the scan. Same treatment as Miner. Keep one edition. |
| 20 | Van Der Post — *Next-Gen Algorithmic Trading* | tooling overview | 260 | text | Low density; skim for anything not already covered. |
| 21 | Koskinen — *DRL trading with GTrXL* (MSc thesis, 2025) | deep RL | 67 | text | Interesting, not fill-relevant. |
| 22 | Landsgesell & Knoll — *Distributional Regression with Tabular Foundation Models* (arXiv 2603.08206) | probabilistic prediction, proper scoring rules | 20 | text | Relevant to calibration evals; quick ingest. |
| 23 | Crack — *Heard on the Street* | interview quant puzzles | 280 | **OCR** | Mentor/quiz bank source only. |
| 24 | Osborne & Rubinstein — *A Course in Game Theory* | game theory | 368 | text | Deferred unless a market-microstructure thread needs it. |
| 25 | Goodrich et al. — *Data Structures & Algorithms in Python* | CS fundamentals | 770 | text | Out of scope for the brain; keep as manifest only. |
| 26 | Zuckerman — *The Man Who Solved the Market* (38-page sample) | history | 38 | text | Sample only; no ingest. |

## Files to drop / dedupe
- `* - Copy.pdf` ×5 (Tsay, Koskinen, Osborne-Rubinstein, TSaM, and one more) — exact duplicates.
- `L-0016903735-pdf.pdf` — 25-page sample of Chan *Quantitative Trading* (full copy held).
- `e01_978-1-119-48208-6_01.pdf` — AFML front matter/TOC (full copy held).

## OCR queue (run in cloud workspace with tesseract/ocrmypdf before ingestion)
Natenberg · Pardo · Crack · Carter (one edition) · OHLCV playbook · spot-check AFML.

## Not in this folder yet
Slides, thinkorswim indicators, and web resources — separate inventory once their locations are provided.

---

# Source Inventory — SimplerX (Desktop/SimplerX), inventoried 2026-08-25

License note: Simpler Trading `.ts` files state sharing/modification is prohibited. The knowledge base stores **specs and clean-room reimplementations**, never the source. Course PDFs are personal study material — distilled notes only.

## Thinkscript studies (66 incl. 8 inside archives; 3 byte-identical `(1)` duplicates) — ALL SPEC'D 2026-08-26 → `domains/technical-systems/simpler/indicators/*.md` (27 clean-room specs; 0 verification errors)
| Priority | System | Files |
|---|---|---|
| 1 | Squeeze Ultra family | `ST_MultiSqueezeUltraSTUDY(1).ts` (ideal-squeeze logic DECODED — see PLATFORM_MAP §1), `ST_SqueezeStatsUltraSTUDY(1).ts`, `ST_MultiHistogramUltraSTUDY(1).ts`, `ST_TripleSqueezeProSTUDY.ts` |
| 1 | True Momentum / SAM Scorecard | `ST_TrueMomentumSTUDY.ts`, `ST_TrueMomentumScoreSTUDY.ts`, `ST_TrueMomentum_ScanSTUDY.ts` |
| 2 | Big 3 | `ST_Big3_SqueezeSTUDY`, `ST_Big3_Squeeze_MTFSTUDY`, `ST_Big3_APlus_SignalsSTUDY`, `ST_Big3_Slingshot_SignalsSTUDY`, `ST_Big3_MA_LinesSTUDY`, `ST_Big3_TargetsSTUDY`, `ST_Big3SqueezeLabelsSTUDY` |
| 2 | Rotation systems | `ST_Squeeze_Rotation{,_Alert,_Scan,_Signals}STUDY`, `ST_Trend_Rotation_Reg{,_Alert,_Scan,_Signals}STUDY`, `ST_Trend_Rotation_SD{,_Alert,_Scan,_Signals}STUDY` |
| 2 | Momentum continuation/reversal | `ST_MomentumContinuationSTUDY(1)`, `ST_MomentumReversalSTUDY(1)`, `ST_MTF_MomentumContinuation{,_ZeroVolume}STUDY`, `ST_MTF_MomentumReversalSTUDY(1)` (TrendSpider ports already exist) |
| 2 | HiLo Elite | `ST_HiLoEliteSTUDY.ts` (26 KB — largest), `ST_HiLoElite_ScanSTUDY.ts` |
| 3 | Voodoo / Micro Voodoo lines | `ST_Micro_Voodoo_LinesSTUDY(1)`, `ST_Micro_Voodoo_Lines_AlternateSTUDY(1)` |
| 3 | Ready Aim Fire / Top Hat / Darvas / QuantPivots / MultiCross | `ST_Ready_Aim_Fire_ProSTUDY`, `ST_RAF_Pro_ScanSTUDY`, `ST_Top_HatSTUDY`, `ST_TopHatScanSTUDY`, `ST_Darvas_SignalsSTUDY`, `ST_QuantPivotsSTUDY`, `ST_MultiCross060518V3STUDY` |
| 3 | Volume / VScore / VWAP | `ST_VScore_EndOfDay`, `ST_VSCORE_Signals`, `ST_VScoreBands_{EndOfDay,Intraday}`, `ST_VProfile_{EndOfDay,Intraday}_041519`, `ST_VWAPMax_092922`, `ST_IntradayVolAvg`, `ST_IntradayVolumePercentCustomColumn`, `RHVolumeLabels_101822` |
| 3 | HTF helpers / Layup | `ST_HTF_EMA`, `ST_HTF_KeltnerChannels_090822`, `ST_HTF_PercentFromEMALabel_090822`, `ST_LayupChannels`, `ST_ChannelPercent_CustomColumn` |
| — | MTTU extras | `MTTU/shared_IVPercentSTUDY.ts`, `MTTU/ST_KeyTimeMarkersSTUDY.ts` |

## Course archives (31 zips, 179 PDFs / 4,271 pages, 43 chat logs, 10 xlsx, 8 .cht) — ALL DISTILLED 2026-08-26 → `domains/technical-systems/simpler/courses/*.md` (18 files) + `simpler-spotgamma-course-notes.md`; synthesized in `domains/technical-systems/simpler/ATLAS.md`; verified in `sources/VERIFICATION_2026-08-26.md` (48 claims, 4 synthesis errors fixed, 0 spec errors)
Remaining, by value for the fill: True Momentum Pro System (4 pdf + 3 ts + xlsm) · Triple Squeeze Pro Workshop (Strategy + Live) · Big 3 Signals Strategy (9 pdf + 5 xlsx) + Big 3 Squeeze Master Class Elite · Options Flow Secrets Elite · Volume Breakout System (8 .cht + 5 pdf) · Scanner Watchlist & Stock Building Sessions · Quick Hits Strategy/Pro/Back to Basics · Monster Momo Strategy + 2 Live Days · Sandbox Strategy + Live · New Micro Voodoo Lines Strategy + Live · Voodoo Masters / Voodoo Lines GPS · Layup Strategies (+ .tsw workspace, pptx) · Weekly Wires 2022 (8 pdf, 2 xlsx, csv) · Small Account Growth 02-2025 / Small Account Futures Elite · Live Austin Mentorship Q4 2022 · Mastering the Trade Psychology · Henry's Butterfly Session · AI Bonus Workshops (36 pdf, 5 md).

## Loose files
`Sat Feb 28 2026 Squeeze Ultra-2.pdf` (workshop deck, distilled) · `FAQ For JC SQ Ultra Q1 2026.pdf` (distilled) · 8 screenshots (Jul 2026, chart setups — not yet reviewed).

---

# Squeeze Intel nightly JSON — 21 issues (2026-07-27 … 08-25), schemas 1.0.0/1.1.0/1.2.0/1.3.0 → `sources/squeeze-intel/raw/`, `SCHEMA.md`, `analysis/REPORT.md` (grade model R² 0.74 in-sample / 0.53 grouped-CV; pc_vol dominant; er_days ≤ 2 → F deterministic; GEO walls = SpotGamma). Operator keeps adding nightly files.
