# Chan — *Quantitative Trading: How to Build Your Own Algorithmic Trading Business*, 2nd ed. (Wiley, 2021) — distilled notes [SOURCE DEFECTIVE: front matter only]
Source: `/tmp/books/chanqt/pages.txt` (from `/tmp/books/chanqt.pdf`; inventory tier 1 / #7) · pages covered: **1–27 genuine, 28–220 blank filler** · distilled 2026-08-27 · every claim tagged [p.N] (PDF page index from the paged text, plus printed page in parentheses when visible)

> **STATUS: NOT DISTILLED — the file is not the book.** Only the front matter (title, copyright, contents, both prefaces, acknowledgments; PDF pp. 1–27 = printed i–xxi) is present. PDF pages 28–220 render blank and carry an invisible word-salad text layer (mixed English/Hungarian filler, zero occurrences of *Sharpe, Kelly, backtest, cointegration, MATLAB, leverage, portfolio* across 193 pages). Nothing below §2 may be cited as the book's content. Re-run this distillation when a genuine copy is obtained. Until then, keep applying REGIME_PLAYBOOK §11.5: "textbooks named, contents not yet ingested — do not quote them until distilled."

## 0. What this book is for us

This is the book the program named as the second pillar (with AFML) to read *before* pre-registering System 1 [QDP §7.5], and the natural source for three placeholders the program leaves to the operator: (a) fractional-Kelly sizing "on the measured edge, capped" [QDP §4; REGIME_PLAYBOOK §8], (b) how long each autonomy rung and paper-trading period must run before promotion (currently "≥ 4 weeks", a placeholder) [QDP §5], and (c) the semiautomated → fully automated execution architecture and the paper-vs-live divergence checklist that Layer 4 needs [QDP §5]. Its Chapter 7 (regime change / Conditional Parameter Optimization, stationarity/cointegration, exits, seasonality, factor models, high-frequency, leverage vs beta) maps onto S3 (exit ladder), S4 (regime classifier), S6 (0DTE), and REGIME_PLAYBOOK §1e (calendar axis). One thing the front matter settles already: the book **excludes options** from its backtesting coverage and refers options backtesting to Chan (2017) *Machine Trading* [p.24 (xviii)] — inventory tier 2 #10 — so the options-overlay questions in QDP §3 will not be answered here even once a real copy is ingested.

## 1. Source audit (what the file actually contains)

| PDF pages | Content | Evidence |
|---|---|---|
| 1–4 | Spam cover sheets: "Turn Your Study Notes Into Cash", "Similar Ebooks & Learning Resources – Instant Download Post-Payment", lists of unrelated *Trading For Dummies* titles | [p.1–4] |
| 5–12 | Half-title, Wiley series page, title page (2nd ed.), copyright (© 2021, ISBN 9781119800064 hb / 9781119800088 ePDF), dedication | [p.7–11] |
| 13–16 | Contents (printed vii–x) | [p.13–16] |
| 17–20 | Preface to the 2nd Edition (xi–xiv), dated implicitly 2020–21 | [p.17–20] |
| 21–25 | Preface (xv–xix), signed October 2020 | [p.21–25] |
| 27 | Acknowledgments (xxi) | [p.27] |
| 28–220 | **Blank pages with hidden filler text** — no body chapters, no figures, no code | rendered p.50 and p.121 blank at 60 dpi; `pdfinfo`: Creator "LibreOffice Writer 7.6.4.1", Author "Benjamin Russell", created 2024-12-17, keywords "analysis, software, revenue"; 0 embedded images on any page |

Consequence for `sources/INVENTORY.md`: row #7 says the full copy is held and the 25-page sample `L-0016903735-pdf.pdf` can be dropped. The "full copy" is effectively that sample padded to 220 pages. **Do not drop the sample; the full copy must be re-sourced.** (Sibling extractions in `/tmp/books/` — chan2013, afml, aronson, dsr, harvey, mlam — spot-check as genuine; only this one is defective.)

## 2. What the genuine pages establish (citable)

### 2a. Chapter map with printed page numbers [p.13–16 (vii–x)]

| Ch. | Title (printed pp.) | Sections that matter to us | Our layer / doc |
|---|---|---|---|
| 1 | The Whats, Whos, and Whys of Quantitative Trading (1–9) | Who can become a quant trader (2); business case (4): scalability (5), demand on time (5), nonnecessity of marketing (7); the way forward (8) | QDP §1 framing |
| 2 | Fishing for Ideas (11–31) | Strategy that suits you: working hours (14), programming skills (15), trading capital (15), goal (19); plausible strategies and pitfalls: benchmark comparison and consistency (20), depth and length of drawdown (23), transaction costs (24), survivorship bias (26), performance change over the years (27), data-snooping bias (28), "fly under the radar" of institutions (30) | SIGNAL_RESEARCH §1 loop; QDP §3 statistics |
| 3 | Backtesting (33–79) | Platforms: Excel (34), MATLAB (34), Python (36), R (38), QuantConnect (40), Blueshift (40); historical databases: split/dividend adjustment (41), survivorship-bias-free data (44), use of high/low data (46); **performance measurement (47–56)**; pitfalls: look-ahead bias (58), data-snooping bias (59–71); transaction costs (72); strategy refinement (77) | Layer 2 research engine (QDP §3); OptionsRR charter |
| 4 | Setting Up Your Business (81–91) | Retail vs proprietary (81); choosing a brokerage or prop firm (85); physical infrastructure (87) | QDP §7.2 broker decision |
| 5 | Execution Systems (93–107) | What an automated system can do (93); semiautomated (95) vs fully automated (98); minimizing transaction costs (101); paper trading as the test (103); why actual performance diverges from expectations (104) | **Layer 4 (QDP §5)** autonomy ladder, paper-first, slippage-band kill switch |
| 6 | Money and Risk Management (109–132) | Optimal capital allocation and leverage (109–119); risk management (120): model risk (124), software risk (125), natural-disaster risk (125); psychological preparedness (125); **Appendix: derivation of the Kelly formula when returns are Gaussian (131)** | **REGIME_PLAYBOOK §8** sizing; QDP §5 kill switches |
| 7 | Special Topics (133–192) | Mean-reverting vs momentum (134); regime change and Conditional Parameter Optimization (137–146); stationarity and cointegration (147–159); factor models (160–168); exit strategy (169–173); seasonal strategies (174–185); high-frequency strategies (186–187); high-leverage vs high-beta portfolio (188–189) | S4 (regime), S3 (exits), S6/0DTE (HF), REGIME_PLAYBOOK §1e (calendar), §8 (leverage) |
| 8 | Conclusion (193–198) | Next steps (197) | — |
| App. | A Quick Survey of MATLAB (199–204); Bibliography (205); Index (211) | — | — |

### 2b. Preface to the 2nd Edition — claims [p.17–20 (xi–xiv)]

- Strategies from the 1st edition were traded live by the author and colleagues since 2009 and others were given "true out-of-sample backtests"; "many still work after all these years" [p.17–18 (xi–xii)]. No numbers given in the preface.
- The two threats named are "alpha decay" and "the even-more-dreaded 'regime change'"; alpha decay "can be due to competition … but equally often it is due to regime shift caused by market structure or macroeconomic changes." Quoting Lo (2019): "Adapt and evolve your strategies, or watch them die." "The market is not stationary; why should your strategies be?" [p.18 (xii)]
- On ML: "The key to successfully apply AI/ML to finance is to focus on metalabeling – i.e., finding the probability of profit of your own simple basic trading strategy, and not to use it to predict the market directly." Rationale: your own track record is private; the public market is watched by millions, so its signal-to-noise ratio is very low [p.18 (xii)]. Credits López de Prado (2018).
- "The most agonizing decision a quantitative trader needs to make is to decide when to abandon a strategy during a prolonged drawdown, despite repeated efforts to evolve it. It is ultimately a discretionary decision — you have to judge based on your market knowledge whether there is a fundamental reason your strategy stopped working." The author sets aside one hour a day for his Twitter feed to build that market knowledge [p.19 (xiii)].
- Chapter-by-chapter changes in the 2nd edition [p.19–20 (xiii–xiv)]:
  - Ch. 3: MATLAB bug removed; Python/R code; new platforms; "a mathematically rigorous way to decide how much backtest data and how long a paper trading period is needed"; a referenced technique "that determines how data snooping will affect your live Sharpe ratio."
  - Ch. 4: brokers/infrastructure updated; "even the name of the US regulator for brokers has changed."
  - Ch. 5: "It is now much easier than before to build a fully automated trading system."
  - Ch. 6: "New insights on the Kelly formula and its practical impact"; Python/R Kelly allocation code; "a discussion on why loss aversion is not a behavioral bias, which is opposite to what I previously believed. It stems from a profound mathematical insight that threatens to upend the economics profession."
  - Ch. 7: "a novel machine learning technique we invented called Conditional Parameter Optimization that can be used to optimize the trading parameters of a strategy based on market regimes"; high-performance PCA code (>10× faster); Python/R stationarity and cointegration code; "some surprising out-of-sample results on seasonal trading strategies"; clarified time-series vs cross-sectional factors.
  - Ch. 8: "a retail trader can beat the professionals. But a retail trader can also hire a professional to help generate alpha and diversify."
- Acknowledgments: CPO was demonstrated by Sergei Belov and Radu Ciobanu (PredictNow.ai) in Example 7.1; Example 7.4 carries the high-performance PCA code [p.27 (xxi)].

### 2c. Original Preface — claims [p.21–25 (xv–xix)]

- "Quantitative or algorithmic trading now accounts for over 80 percent of the equity trading volume (Economist, 2019)" [p.21 (xv)].
- Thesis: "it is much more logical and sensible for someone to become a profitable $100,000 trader before becoming a profitable $100 million trader"; Thorp and Simons began trading their own money [p.21–22 (xv–xvi)].
- Independent trading "forces you to focus on simple but profitable strategies," on "how to build an order entry system that doesn't cost $10,000 of programming resources," and "most importantly … on risk management — after all, your own personal bankruptcy is a possibility here" [p.22 (xvi)].
- Background required: averages, standard deviations, fitting a straight line, basic Excel; explicitly not stochastic calculus or neural networks. Tools: MATLAB (author's favorite; "costs about as much as Microsoft Office"), Python, R — all three used for every example [p.23 (xvii)].
- Scope: not an encyclopedia and "not even about specific profitable strategies"; it teaches how to find one, "the characteristics of a good strategy," how to backtest so it "will remain profitable in the future," "a systematic way to scale up or wind down your strategies depending on their real-life profitability," execution nuts and bolts, risk management, and psychological pitfalls [p.23–24 (xvii–xviii)].
- Examples are statistical arbitrage in stocks; data sources for stocks, futures, FX are discussed; **"I did not include options because those are quite complicated to backtest for someone new to algorithmic trading. If you are really keen on learning that, please read Chan (2017)"** [p.24 (xviii)].
- Chapter order = the order of steps to set up the business: strategy (2) → backtest (3) → business/infrastructure (4) → automated execution (5) → money and risk (6) → advanced concepts (7) → conclusion (8) [p.24 (xviii)]. Code at epchan.com/book; the password is in a later chapter (i.e. not recoverable from this file) [p.25 (xix)].

## 3. Per chapter — stubs pending a genuine copy

Each stub records what the front matter says the chapter contains, the questions it must answer for our docs, and where the answer will be wired. No claim below is the book's content.

### Ch. 1 — The Whats, Whos, and Whys of Quantitative Trading [printed 1–9; body NOT PRESENT]
- **Known from front matter:** business case = scalability, low demand on time, no marketing needed [p.13 (vii)]; 2nd ed. adds "fully automated trading and marketing your strategies to investors" and "a scare episode during Covid-19" [p.19 (xiii)].
- **Must answer on re-ingest:** what the Covid-19 episode says about drawdown control and strategy abandonment (feeds REGIME_PLAYBOOK §9 "portfolio stop" contradiction: 5% weekly NLV vs 15% from peak).
- Eval questions: PENDING (0/5).

### Ch. 2 — Fishing for Ideas [printed 11–31; body NOT PRESENT]
- **Known:** the seven screening questions — benchmark and consistency; drawdown depth and length; transaction costs; survivorship bias; performance change over years; data-snooping bias; institutional radar [p.13–14 (vii–viii)]; fit to working hours, programming skill, capital, goal [p.13 (vii)].
- **Must answer:** the Sharpe threshold the author uses for "worth pursuing" and how consistency is defined; the drawdown-duration language to import into the trial-ledger fields; the capital-vs-strategy-type table (bears on QDP §7.4 universe decision and REGIME_PLAYBOOK §8 small-account rules).
- **Applicability (planned):** the seven questions become the mandatory header of every `research/*/HYPOTHESIS.md`; "performance change over the years" = our rolling-window drift monitor [QDP §5 journal step].
- Eval questions: PENDING (0/5).

### Ch. 3 — Backtesting [printed 33–79; body NOT PRESENT]
- **Known:** performance measurement (47–56); look-ahead and data-snooping bias (58–71); transaction costs (72); strategy refinement (77) [p.14 (viii)]; 2nd ed. adds a rigorous rule for backtest length and paper-trading duration and references a method for the effect of data snooping on live Sharpe [p.19 (xiii)].
- **Must answer:** (1) the exact Sharpe / max-drawdown / drawdown-duration definitions and annualization convention; (2) the backtest-length and paper-trading-duration rule — this directly replaces the "≥ 4 weeks per rung" placeholder in QDP §5; (3) the data-snooping → live-Sharpe technique (expected to be the same family as DSR/Harvey-Liu-Zhu already in tier 1 #3–4 — check for agreement); (4) the split/dividend and survivorship data rules for the Massive OHLCV lake [QDP §3 data plan]; (5) the caution on using high/low data (relevant to ATR-based MFE/MAE event studies in QDP §3 and S3, which use intrabar highs/lows).
- **Applicability (planned):** OptionsRR charter (pre-registration, trial ledger, embargoed OOS); SIGNAL_RESEARCH §1 loop; every S1–S6 file's cost model.
- Eval questions: PENDING (0/5).

### Ch. 4 — Setting Up Your Business [printed 81–91; body NOT PRESENT]
- **Known:** retail vs proprietary structure; brokerage vs prop firm; physical infrastructure [p.14 (viii)]; regulator renamed [p.19 (xiii)].
- **Must answer:** the broker-selection criteria (API, latency, cost) to score Schwab Trader API vs IBKR for QDP §7.2; colocation/VPS guidance for the 06:30–16:30 scheduled pipeline in QDP §5.
- Eval questions: PENDING (0/5).

### Ch. 5 — Execution Systems [printed 93–107; body NOT PRESENT]
- **Known:** semiautomated (95) vs fully automated (98); minimizing transaction costs (101); paper trading (103); why actual performance diverges (104) [p.15 (ix)]; 2nd ed.: fully automated is "much easier than before" [p.20 (xiv)].
- **Must answer:** the divergence checklist (expected: look-ahead, survivorship, snooping, slippage/market impact, execution latency, borrow) — each item becomes a QDP §5 kill-switch or journal drift metric; whether Chan's semiautomated design matches our "read-only → notify → journal → paper-execute → live" ladder or skips rungs; his paper-trading duration rule (ties to Ch. 3 item 2).
- **Applicability (planned):** QDP §5 architecture and the "any fill outside the expected-slippage band" kill switch.
- Eval questions: PENDING (0/5).

### Ch. 6 — Money and Risk Management [printed 109–132; body NOT PRESENT]
- **Known:** optimal capital allocation and leverage (109–119); model/software/natural-disaster risk; psychological preparedness; Kelly derivation for Gaussian returns (131) [p.15 (ix)]; 2nd ed.: "new insights on the Kelly formula and its practical impact," Python/R allocation code, and the claim that loss aversion is not a behavioral bias [p.20 (xiv)].
- **Must answer, with the book's symbols kept exact:** (1) the Kelly optimal-leverage formula for Gaussian returns and the compounded growth rate at that leverage; (2) the multi-strategy allocation (covariance form); (3) the recommended fraction of Kelly and why; (4) the drawdown-control rule (how leverage is cut as equity falls and restored as it recovers) — the candidate replacement for REGIME_PLAYBOOK §8 "portfolio stops" and the QDP §5 "drawdown from peak" kill switch; (5) the loss-aversion argument (which mathematical insight; expected to bear on the trade-psychology course's "courage to abandon" items [courses/trade-psychology.md §1 #9–10]).
- **Disagreement to adjudicate on re-ingest:** ATLAS §4 records Purdy's claim that Kelly "(40% at W=60%, R=2) ruins 25/25" and that 5%/trade is ruin-free only above ~63% win at 1:1 [ATLAS.md L155; courses/austin-mentorship-q4-2022.md §5]. Chan's continuous-return Kelly (leverage, not fraction-of-bankroll-per-bet) is a different object from Purdy's discrete win/loss Kelly; both citations must be placed side by side before either enters §8.
- **Applicability (planned):** REGIME_PLAYBOOK §8 row "Per-trade risk" (2% default) and row "Portfolio stops"; QDP §4 "fractional Kelly on the measured edge, capped."
- Eval questions: PENDING (0/5).

### Ch. 7 — Special Topics in Quantitative Trading [printed 133–192; body NOT PRESENT]
- **Known:** eight sections [p.15 (ix)]; CPO invented by the author's team, Example 7.1 [p.20 (xiv); p.27 (xxi)]; PCA Example 7.4 [p.27 (xxi)]; seasonal results are "surprising" out of sample; time-series vs cross-sectional factors clarified [p.20 (xiv)].
- **Must answer:** (1) mean-reversion vs momentum — the diagnostic he uses and the regime dependence (our squeeze fires are momentum breakouts; Quick Hits snap-backs are mean reversion — REGIME_PLAYBOOK §10.2 vs §10.11); (2) CPO — inputs, target, and how it differs from fitting parameters per regime label (candidate method for S4 after the deterministic v0 is validated; would be the first ML in the loop and must obey the LLM/ML boundary in QDP §5); (3) stationarity and cointegration tests (ADF, Johansen or otherwise) with the exact statistics — needed if S2's GEX proxy or any pairs idea is pursued; (4) exit strategy — his holding-period logic vs our ATR ladder (S3); (5) seasonality — which effects survived OOS (REGIME_PLAYBOOK §1e calendar axis, OPEX rules); (6) high-frequency — what he says is and is not feasible for a retail trader (bounds S6/0DTE ambitions); (7) high-leverage vs high-beta — the argument and its condition (REGIME_PLAYBOOK §8 leverage rows).
- Eval questions: PENDING (0/5).

### Ch. 8 — Conclusion [printed 193–198; body NOT PRESENT]
- **Known:** conclusions unchanged; retail can beat professionals and can also hire one [p.20 (xiv)].
- Eval questions: PENDING (0/5).

## Cross-chapter synthesis (what can be said now)

Three statements in the prefaces are already decision-relevant and citable. First, the abandonment decision during a prolonged drawdown is, in the author's own words, "ultimately a discretionary decision" informed by market knowledge [p.19 (xiii)] — which means our QDP §5 drawdown kill switch is a hard stop, not a strategy-retirement rule; retirement needs a separate, human, journaled judgement, consistent with the operator-decides principle in QDP §0. Second, alpha decay is attributed as often to regime shift as to competition [p.18 (xii)]; that is the premise of S4 and of REGIME_PLAYBOOK §11, and it argues for running the regime classifier as a monitor on live systems, not only as an entry filter. Third, the ML stance is metalabeling — model the probability that *your own* signal pays, never the market [p.18 (xii)] — which matches SIGNAL_RESEARCH §4.3's meta-label question and forbids the "predict SPX direction" class of experiment. The 2nd edition also promises a rigorous rule for backtest length and paper-trading duration [p.19 (xiii)]; that single item is the most valuable thing to recover, because it replaces an operator placeholder in QDP §5 with a derivation.

## Open questions / what the book does not settle

- Everything in §3 marked "Must answer" — unresolved because the body is absent.
- Even a genuine copy will not cover options backtesting [p.24 (xviii)]; the options-overlay method for QDP §3 must come from Chan (2017) *Machine Trading* (inventory tier 2 #10) and Natenberg.
- Whether the book's data-snooping-to-live-Sharpe method agrees with the DSR paper (tier 1 #3) — check on re-ingest.
- Action for the operator: re-source the PDF; correct `sources/INVENTORY.md` row #7 and the "drop `L-0016903735-pdf.pdf`" line; then re-run this distillation with the same output paths.
