# Source Inventory — Research_Text library

Library root: `~/Library/Mobile Documents/com~apple~CloudDocs/Projects/Research_Text`
Inventoried: 2026-08-25. 33 files → 26 unique sources after removing 5 `- Copy` duplicates and 2 samples of books already held in full.

Status legend: **text** = extracts cleanly · **OCR** = scanned, needs OCR before ingestion · **weak** = partial text layer, verify per chapter.

## Tier 1 — ingest first (directly load-bearing for OptionsRR research discipline + core mentor curriculum)

| # | Source | Domain(s) | Pages | Extract | Notes |
|---|--------|-----------|-------|---------|-------|
| 1 | Chan — *Algorithmic Trading: Winning Strategies and Their Rationale* (2013) | backtesting, mean-reversion/momentum, OHLCV systems | 225 | text | **INGESTED 2026-08-27** → `domains/strategy-design/books/chan-2013-algorithmic-trading.md`, `evals/chan-2013.md` (40 Q); verified (`sources/VERIFICATION_BOOKS_2026-08-27_strategy.md`). |
| 2 | López de Prado — *Advances in Financial Machine Learning* | backtesting-and-validation (purged CV, DSR, meta-labeling, bet sizing) | 393 | weak | **INGESTED 2026-08-27** → `domains/backtesting-and-validation/books/afml-part1-ch01-10.md`, `afml-part2-ch11-22.md`; `evals/afml-part1.md` (63 Q), `evals/afml-part2.md` (54 Q); verified (`…_validation.md`). TOC sample `e01_…` is redundant. |
| 3 | Bailey & López de Prado — *Deflated Sharpe Ratio* (paper) | multiplicity / validation | 22 | text | **INGESTED 2026-08-27** → `domains/backtesting-and-validation/books/multiplicity-dsr-harvey-liu-zhu.md`, `evals/multiplicity.md`; verified. |
| 4 | Harvey, Liu, Zhu — *…and the Cross-Section of Expected Returns* | multiplicity, t-stat hurdles | 64 | text | **INGESTED 2026-08-27** (same notes file as #3); verified. |
| 5 | Aronson — *Evidence-Based Technical Analysis* (2007) | validation, data-mining bias, TA claims testing | 544 | text | **INGESTED 2026-08-27** → `aronson-part1-ch01-04.md`, `aronson-part2-ch04-06.md`, `aronson-part3-ch07-09.md`; evals 38/25/25 Q; verified. |
| 6 | Natenberg — *Option Volatility & Pricing* (2nd ed., 1994) | options-pricing-greeks, vol trading | 475 | OCR'd 2026-08-27 | **INGESTED 2026-08-27** → `domains/options-pricing-greeks/books/natenberg-part{1..4}-*.md`; evals 30/25/15/23 Q; verified (`…_natenberg.md`, 112/119 confirmed, 6 OCR-unverifiable figures flagged in the notes). OCR'd copy delivered back to Research_Text as `*_ocr.pdf`. |
| 7 | Chan — *Quantitative Trading: How to Build Your Own Algorithmic Trading Business* (2nd ed., 2021) | business of quant, backtesting basics, Kelly, execution, exits, CPO | 232 (printed) | Perlego ereader 2026-09-03 | **INGESTED 2026-09-03** from the operator's Perlego subscription (chapters 1–8 in full; prefaces from the 25-page sample) → `domains/strategy-design/books/chan-quantitative-trading.md`, `evals/chan-qt.md` (59 Q). Raw text kept transient, not in the repo. The local "full" PDF (`chanqt.pdf`, 220 pp.) remains a **placeholder** (filler beyond p. 27) — do not cite it; the 25-page sample `L-0016903735` is the only genuine local file. Verified 2026-09-03 for Ch. 3–8 (see notes §1). |
| 8 | Pardo — *Design, Testing, and Optimization of Trading Systems* (1st ed., Wiley 1992 — not the 2008 *Evaluation and Optimization*; same WFA/WFE rules, different pagination) | walk-forward, optimization, robustness | 175 | OCR'd 2026-08-27 | **INGESTED 2026-08-27** → `domains/backtesting-and-validation/books/pardo-evaluation-optimization.md`, `evals/pardo.md` (50 Q); verified. |
| 9 | López de Prado — *Machine Learning for Asset Managers* (Cambridge Elements, 2020) | denoising/detoning, ONC clustering, financial labels, MDA/clustered feature importance, HRP/NCO, backtest overfitting | 150 | text (OCR'd) | **INGESTED 2026-08-27** → `domains/portfolio-and-ml/books/mlam-2020.md`, `evals/mlam.md` (44 Q); verified. File: `Machine Learning for Asset Managers - Lopez de Prado 2020 (OCR).pdf`. |

## Tier 2 — ingest second (broadens the base; strong mentor value) — **COMPLETE 2026-09-04, 9/9**

| # | Source | Domain(s) | Pages | Extract | Notes |
|---|--------|-----------|-------|---------|-------|
| 9 | Kaufman — *Trading Systems and Methods* (TSaM) | technical-systems encyclopedia | 1232 | text | **INGESTED 2026-09-04** (3 parts, chapter-selected — not a read-through) → `domains/technical-systems/books/kaufman-tsam-part1-ch02-07-08-09.md` (basic concepts, regression, trend systems, momentum/oscillators), `part2-ch16-21-23-map.md` (day trading, testing/optimization, risk control + a chapter map for on-demand reads), `part3-ch10-12-19-20.md` (volatility systems, spreads/arbitrage, seasonality, cycles); `evals/kaufman-tsam-part{1,2,3}.md`. |
| 10 | Chan — *Machine Trading* (2017) | ML strategies, options, execution | 267 | text | **INGESTED 2026-09-04** → `domains/strategy-design/books/chan-machine-trading-part1-ch01-04.md` (backtesting pitfalls, factor models, time-series/cross-sectional ML), `part2-ch05-08.md` (options strategies, intraday MR, algorithmic execution; **not** a CPO source — verified 2026-09-04, "CPO" there means Commodity Pool Operator); `evals/chan-machine-trading-part{1,2}.md`. |
| 11 | Tsay — *Analysis of Financial Time Series* (2nd ed.) | time-series stats, GARCH, vol models | 638 | text | **INGESTED 2026-09-04** → `domains/backtesting-and-validation/books/tsay-part1-ch01-03.md` (returns/stationarity/ACF, AR-MA-ARIMA + unit root, the conditional-heteroskedastic family), `tsay-part2-ch04-05-07.md` (nonlinear models, high-frequency microstructure, extreme values/VaR); `evals/tsay-part{1,2}.md`. |
| 12 | Hastie, Tibshirani, Friedman — *Elements of Statistical Learning* | ML foundations | 764 | text | **INGESTED 2026-09-04** (chapter-selected as planned) → `domains/portfolio-and-ml/books/esl-part1-ch02-07-08.md` (supervised learning, model assessment/selection, bootstrap), `esl-part2-ch09-10-15-16.md` (additive models/trees, boosting, random forests, ensembles); `evals/esl-part{1,2}.md`. |
| 13 | Jaynes — *Probability Theory: The Logic of Science* (partial, 95 pp) | probabilistic reasoning | 95 | text | **INGESTED 2026-09-04** (partial source, so partial notes) → `domains/portfolio-and-ml/books/jaynes-probability-theory-partial.md`, `evals/jaynes-partial.md`. |
| 14 | Chen & Ankenman — *The Mathematics of Poker* | EV, variance, bankroll/Kelly | 367 | text | **INGESTED 2026-09-04** → `domains/portfolio-and-ml/books/chen-ankenman-mathematics-of-poker.md`, `evals/math-of-poker.md`. Pairs with AFML ch. 10 and Chan QT ch. 6 (Kelly). |
| 15 | Fama — *Efficient Capital Markets II* (1991) | market structure, EMH | 43 | text | **INGESTED 2026-09-04** → `domains/strategy-design/books/fama-1991-efficient-markets-ii.md` (the joint-hypothesis problem — the baseline every quant-brain null is written against). No separate eval file; folded into `evals/short-papers.md`. |
| 16 | *Evolutionary Optimization of Trading Strategies* | optimization / overfitting risk | 157 | text | **INGESTED 2026-09-04** → `domains/backtesting-and-validation/books/evolutionary-optimization-trading-strategies.md`, `evals/evolutionary-optimization.md`. Read critically as planned — the notes record where it is a cautionary source rather than a method source. |
| 17 | *Finding Edge in OHLCV Data — Quant Team Playbook* | OHLCV edge synthesis | 4 | OCR'd 2026-08-27 | **INGESTED 2026-09-04** → `domains/strategy-design/books/ohlcv-edge-playbook.md`. Own synthesized doc — treated as a hypothesis list, not a source of fact. |

## Tier 3 — selective or deferred — **7/9 ingested 2026-09-04**; #25 (Goodrich, out of scope) and #26 (Zuckerman, 38-page sample) deliberately not ingested

| # | Source | Domain(s) | Pages | Extract | Notes |
|---|--------|-----------|-------|---------|-------|
| 18 | Miner — *High Probability Trading Strategies* (2008) | discretionary TA setups | 290 | text | **INGESTED 2026-09-04** → `domains/technical-systems/books/miner-2008-high-probability-trading.md`, `evals/miner-hpts.md`. Mined for testable hypotheses as planned; the notes label it a hypothesis source, not a methodology source. |
| 19 | Carter — *Mastering the Trade* (2006 / 2nd ed. 2012) | discretionary intraday setups | 213 / 4029* | text (1st ed.) | **INGESTED 2026-09-04** from the 2006 1st edition → `domains/technical-systems/books/carter-2006-mastering-the-trade.md`, `evals/carter-mtt-2006.md`. *The 2nd-ed. page count is a scan artifact; the 1st ed. extracted cleanly, so no OCR was needed and the 2nd ed. was not ingested. |
| 20 | Van Der Post — *Next-Gen Algorithmic Trading* | tooling overview | 260 | text | **INGESTED 2026-09-04** → `domains/strategy-design/books/vanderpost-next-gen-algorithmic-trading.md`, `evals/next-gen-algo.md`. Low density as expected — the notes are short and say so. |
| 21 | Koskinen — *DRL trading with GTrXL* (MSc thesis, 2025) | deep RL | 67 | text | **INGESTED 2026-09-04** → `domains/portfolio-and-ml/books/koskinen-2025-drl-gtrxl.md`. No eval bank (single thesis); folded into `evals/short-papers.md`. |
| 22 | Landsgesell & Knoll — *Distributional Regression with Tabular Foundation Models* (arXiv 2603.08206) | probabilistic prediction, proper scoring rules | 20 | text | **INGESTED 2026-09-04** → `domains/portfolio-and-ml/books/landsgesell-knoll-2026-distributional-regression.md`; folded into `evals/short-papers.md`. |
| 23 | Crack — *Heard on the Street* | interview quant puzzles | 280 | OCR'd 2026-08-27 | **INGESTED 2026-09-04** → `domains/portfolio-and-ml/books/crack-2014-heard-on-the-street.md`, `evals/crack-hots-quizbank.md`. Quiz-bank source only, as planned. |
| 24 | Osborne & Rubinstein — *A Course in Game Theory* | game theory | 368 | text | **INGESTED 2026-09-04 as a map, not a read-through** → `domains/portfolio-and-ml/books/osborne-rubinstein-1994-game-theory-map.md` (which chapter answers which question), `evals/osborne-rubinstein.md`. Full chapters still deferred until a microstructure thread needs them. |
| 25 | Goodrich et al. — *Data Structures & Algorithms in Python* | CS fundamentals | 770 | text | Out of scope for the brain; keep as manifest only. |
| 26 | Zuckerman — *The Man Who Solved the Market* (38-page sample) | history | 38 | text | Sample only; no ingest. |

## Files to drop / dedupe
- `* - Copy.pdf` ×5 (Tsay, Koskinen, Osborne-Rubinstein, TSaM, and one more) — exact duplicates.
- ~~`L-0016903735-pdf.pdf` — 25-page sample of Chan *Quantitative Trading* (full copy held).~~ **KEEP** — the "full copy" PDF is a placeholder; the book was ingested from Perlego instead (see Tier 1 #7).
- `e01_978-1-119-48208-6_01.pdf` — AFML front matter/TOC (full copy held).

## OCR queue (run in cloud workspace with tesseract/ocrmypdf before ingestion)
~~Natenberg · Pardo · Crack · OHLCV playbook~~ (OCR'd 2026-08-27; `*_ocr.pdf` copies delivered) · ~~Carter (one edition)~~ — **not needed**: the 2006 1st edition has a clean text layer; the 2nd-ed. scan was dropped. ~~spot-check AFML~~ (text layer adequate for parts 1–2). **Queue empty as of 2026-09-04.**

**OCR lesson learned (2026-09-04).** Two Simpler slide decks came back from `ocrmypdf --skip-text` with a *bad* text layer already in place (83–183 chars/page) — `--skip-text` honours the existing layer and silently produces unusable output. A second pass with `--redo-ocr` fixed both (1,248–3,605 chars/page). **Always check chars/page after OCR; if it is under ~400 on a slide deck, re-run with `--redo-ocr`.**

## Textbook status (2026-09-04) — Tiers 1–3
**Tier 1: 9/9. Tier 2: 9/9. Tier 3: 7/9** (two deliberate exclusions). **35 book-notes files across five domain folders; 32 eval banks (≈ 700 Q).** The 2026-09-04 batch was run as 14 parallel distillation agents against `/tmp/books/AGENT_BRIEF2.md`; a 429 credit rate-limit killed 9 of them mid-task and they were relaunched in two batches of six. **Both follow-ups done 2026-09-04:** six verification reports (`sources/VERIFICATION_BOOKS_2026-09-04_{chan-machine-trading,kaufman,tsay-esl,carter-miner,decision-theory,papers}.md`, ≈ 1,900 items, corrections applied in place) and the Tier-2/3 addendum as `docs/TEXTBOOK_DOCTRINE.md` §6.

## Tier 1 status (2026-08-27)
8 of 9 sources distilled, evaluated and adversarially verified (280 claims checked, 4 corrections applied — reports in `sources/VERIFICATION_BOOKS_2026-08-27_*.md`). Cross-source synthesis: `docs/TEXTBOOK_DOCTRINE.md`. Playbooks and research files updated with citations the same day. Outstanding as of 2026-08-27: Chan *Quantitative Trading* (#7, placeholder source). **Update 2026-09-03:** #7 ingested from Perlego (9/9 distilled); a subagent verification pass over Ch. 3–8 (≈ 185 claims, 5 corrected, 1 re-tagged, 6 softened) is recorded in the notes' §1; Ch. 1–2 were not re-verified (raw text not retained).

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

## SimplerX intake 2026-09-03 → distilled 2026-09-04
**Studies — 10 new, all spec'd 2026-09-03** (`domains/technical-systems/simpler/indicators/`): `ST_ATRSTOPwALERT_HGSTUDY.ts` + `ST_MultiATRLabelSTUDY.ts` → `hg-atr-trailing-stops.md`; `PreviousDayHLCSTUDY.ts` + `ST_SwingLevelsPROSTUDY-2.ts` + `HikeOrCutSTUDY.ts` → `levels-and-macro-labels.md`; `ST_CumulativeTickSTUDY.ts` + `ST_ComparativeTICKSTUDY.ts` (Day Trading Futures folder) → `cumulative-tick.md`; `ST_GRaBCandlesPremiumSTUDY.ts` (same folder) + `FibQueen_EMA_TriggerSTUDY.ts` (Timing Mastery) → `grab-candles-fibqueen-ema.md`; `ST_DarvasBoxSTUDY.ts` = alias noted in `darvas-quantpivots-multicross.md`. Re-exports `SamCloudSTUDY.ts` (FastLength 21 — operator edit), `ST_Multi_MASTUDY-2.ts` (Purdy 2020 = Shames 2026 body), `IVPercentileSTUDY.ts`, `ST_KeyTimeMarkersSTUDY.ts` (identical) noted in `sam-cloud-multi-ma.md`. Loose `.ts` count now 69.

**Course folders — ALL DISTILLED 2026-09-04** (7 folders → `domains/technical-systems/simpler/courses/`; converted with `pdftotext -layout` / python-pptx / striprtf, then one distillation agent per folder against `/tmp/sx2/AGENT_BRIEF.md`):
| Folder | Output | Note |
|---|---|---|
| `Timing Mastery Live/` (253 files: 27 pdf, 166 gif, 40 mp4, 9 chart zips) | `timing-mastery-fibonacci.md` | Danielle Shay's Fibonacci course; the 8/34 trigger manual is here and pairs with `indicators/grab-candles-fibqueen-ema.md`. The 166 gifs and 40 mp4s are not ingested. |
| `10x Formula Live/` (26 mp4, 8 pdf, 6 txt) | `10x-formula.md` | Chat logs mined for rules/numbers only. |
| `Day Trading Futures Strategy plus Live Trading/` (18 mp4, 4 pdf, 4 txt, 4 ts — Rokop) | `day-trading-futures-strategy.md` | The 4 `.ts` were spec'd separately into `indicators/cumulative-tick.md` and `grab-candles-fibqueen-ema.md`. |
| `Multi Squeeze Pro Class ELITE/` (2 pptx, pdf, txt) | `multi-squeeze-pro-class.md` | Slide decks tagged `[TAG sN]` per the brief. |
| `Scanner Watchlist & Stock Building Sessions/` (3 pdf, 3 txt) | dated addendum in `scanner-watchlist-building.md` | New material only; the 2026-08-26 distillation stands. |
| `True Momentum Pro System/` (4 pdf incl. the 2026 class deck + Q2 2026 FAQ, `Weekly Score Sheet.xlsm`, `Bull and Bear scan share`) | dated addendum in `true-momentum-pro.md` | Same — additive, not a rewrite. |
| `MTTU/`, `Live Austin Mentorship Q4 2022/`, `Mastering the Trade Psychology Class/` | — | Checked for new PDFs as planned; none found beyond the 2026-08-26 zips. |
Videos are still not ingested (no transcripts). Course-notes count: **18 → 25**.

**Loose documents — ALL DISTILLED 2026-09-04** (≈ 40 files → four grouped notes, since most are too short to carry a file each):
- `weekly-prep-and-big-picture.md` — the 7 Weekly Prep decks (1.4.26, 1.12.26, 1.26.26, 04.14.26, 04.20.26, 04.27.26, 05.04.26), Big Picture (Aug 2025, Nov 2025, Feb 2026), `Q3 2024 JC State of The Markets.pdf`, `Daily Briefing 8_31_26 - 9_04_26.pdf` + `JC's Daily Briefing.html`, `MTT May 22 2025.pdf`. **This is the week-by-week record of the taught regime read — the intended cross-check on `docs/REGIME_PLAYBOOK.md` §11.**
- `fly-notes-and-hg-sg-webinar-2024.md` — `Intro to Flys.rtf`, `intermediate fly notes.rtf`, `Advanced Flys 3.25.26.rtf`, `11_21_24_HG_SG_Webinar.pdf`, `Gamma.rtf`, `M7 Index.rtf`.
- `desk-documents-2026.md` — `Traders Cheat Sheet.rtf`, `Neil's Shorthand Document.docx`, `Sneaky Setup.txt`, `Central Room Introduction - Shared Charts.pdf`, `New Member Orientation - How to Read Simpler Alerts.pdf`, `Make 2026 Your Best Trading Year Yet!.pdf`, `Trading Plan Session .pdf`, `SMALL ACCOUNT TRADING PLAN FILLABLE.pdf`, `2% weekly.xlsx`, `Blank Trade Spreadsheet.xlsx`, `10x.docx`, `MathematicsOfThreeTradingRules.pdf`.
- The three 0DTE PDFs (`Initial Balance Explanation and Breach Trade.pdf`, `Opening TICK Gap Fade Trade.pdf`, `12.30 and 1.00 Trades (1).pdf`) went to `docs/ZERO_DTE_PLAYBOOK.md` inputs; `Henry's ATR Trailing Stop Slides 2026.pdf` went to `indicators/hg-atr-trailing-stops.md` (its own deck, as flagged).
- Reference-only, catalogued but not distilled (symbol lists, no rules): `Country ETFs.pdf`, `TSLA etfs.pdf`, `Futures, Micros, ETFs and related symbols.pdf`, `TS symbol list.txt`, `t_bill_purchase_workflow_v2.pdf`.

**SimplerX intake 2026-09-04 (second batch — the operator's ORATS/horizon research docs):**
- `OratsOttoChat.txt` — an ORATS Otto support/chat transcript. Distilled into `docs/HORIZON_AND_FEASIBILITY.md` (data-model and methodology answers) and used to correct `skills/orats/references/methodology.md`.
- `retail-quant-timeframe-optionsrr.pplx` — a Perplexity research doc the operator ran to work out **what horizon a retail algo can actually trade**, given it cannot compete with an HFT firm. This is the primary input to `docs/HORIZON_AND_FEASIBILITY.md`: SR_net(h) = (k − c/(σ_d√h))·√(252/h), the Carver floor h* = 9c²/(k²σ_d²), and the costs ≤ ⅓-of-gross-Sharpe rule.
- The OptionsRR SESSION-31 **audit artifact** (`claude.ai/code/artifact/3a1e165d-…`) — the sister project's own account of why no strategy has passed yet. Reconciled line-by-line against S1–S4 in `docs/HORIZON_AND_FEASIBILITY.md`; its DECISIVE finding F01 drove `research/S1b-squeeze-fire/HYPOTHESIS.md` **Amendment 1 (2026-09-04)**, which *wrongly* cleared S1b; **Amendment 2** the same day found the same defect at the same magnitude (S1b captured 1.67% of true fires vs the audit's 1.92%) and withdrew the claim as untested — successor `research/S1b-v2-squeeze-fire-taught/`.

**ORATS University (https://orats.com/university) — DISTILLED 2026-09-04** from the live site (previously only catalogued): `sources/orats/UNIVERSITY_100_200.md` and `UNIVERSITY_300_400.md`. The 100/200 agent found several corrections to `skills/orats/references/methodology.md` and `sources/orats-skill-verification.md`; those are recorded in the files themselves.

**Squeeze Intel:** five issues added (08-27, 08-28, 08-31, 09-01, 09-02) → archive = 26 issues 2026-07-27 → 09-02 (08-26 not captured).

---

# Squeeze Intel nightly JSON — 26 issues (2026-07-27 … 09-02; 21 at first analysis), schemas 1.0.0/1.1.0/1.2.0/1.3.0 → `sources/squeeze-intel/raw/`, `SCHEMA.md`, `analysis/REPORT.md` (grade model R² 0.74 in-sample / 0.53 grouped-CV; pc_vol dominant; er_days ≤ 2 → F deterministic; GEO walls = SpotGamma). Operator keeps adding nightly files.
