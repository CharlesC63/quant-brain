# The "Operative Mean" — Deep Research Report & thinkScript Design Plan

**Date:** 2026-07-07 · **For:** daily-chart swing trading of momentum stocks (SNDK/MU-type runners)
**Method:** 5 parallel research angles (practitioner methodology, academic evidence, detection methods, adversarial/skeptic, thinkScript feasibility) + Consensus academic search + algorithm sanity simulation.

---

## 1. The question and the short answer

You use the 21 EMA as "the mean," but in strong runs (SNDK, MU) price rides the 8 EMA and never touches the 21. Which is the right mean, and can an indicator detect it?

**Short answer:** Your observation matches a remarkably consistent practitioner consensus — the operative mean is a **ladder that shifts with trend velocity** (8/10 EMA in "power trends," 21 EMA in normal uptrends, 50 SMA in slower/position-grade trends). The best-documented objective definition of "the fast mean is in control" is IBD's Power Trend trigger (daily **lows** above the 21 EMA for 10 straight days). But the skeptical evidence is also strong: no MA length is statistically special, and "bounces" off an MA are largely an artifact of trend autocorrelation. The correct design is therefore a **trend-velocity regime detector that names the currently-descriptive mean** — used for trailing stops, add-on timing, and extension measurement — not a predictor that "the 8 EMA will hold." That indicator does not exist off-the-shelf in thinkScript; the design below is buildable with your existing patterns.

---

## 2. What practitioners actually do (the consensus ladder)

| Source | Documented rule | Status |
|---|---|---|
| **Qullamaggie** (qullamaggie.com, primary) | Leaders "surf the rising 10- and 20-day, sometimes the 50-day MA." Trail with **10- or 20-day depending on how fast the stock is**; exit on **first CLOSE below the 10-day** (fast names) or 20/50 (slower/longer holds) | Documented, primary source |
| **IBD Power Trend** (Webster/IBD Market School) | Power Trend ON when: daily **low > 21-EMA for ≥10 consecutive days** AND 21-EMA > 50-SMA for ≥5 days AND 50-SMA rising (on an up close). OFF when 21-EMA crosses back below 50-SMA | Documented, exact — the cleanest "fast mean in control" trigger found |
| **Minervini** | Trend Template on 50/150/200 SMA; 10-day/21-day as pullback & trailing levels in active advances, 50-day the line strong leaders ride for big moves | Books (template); 10/21 usage consistent but from secondary sources |
| **Raschke** ("Holy Grail," Street Smarts) | **ADX(14) > 30 rising**, then buy the retrace to the **20-EMA** — her only MA on every timeframe; "a proxy for regression to the mean in a trending market… little value in a range" | Documented (book + her site) |
| **Scott Redler (T3)** | 8-day EMA = very-short-term trend, 21-day = short-term; posture switches when they break | Documented (free eBook) |
| **Brian Shannon** | The true mean of a run is the **Anchored VWAP** from the event that started it; 5-day MA as short-term gate | Documented (Alphatrends) |

Notes: the generic "ride the 9 EMA" is unattributed lore — no canonical author. Nobody publishes per-stock stats like "% of days above the 10-day defines the regime"; the two crisp published thresholds are IBD's 10-day-lows rule and Qullamaggie's first-close-below exit. These two anchor the design.

## 3. What the evidence says

**Trend information in MAs is real, strongest exactly in your kind of stock.** The canonical study found MA rules predictive on 90 years of Dow data (Brock, Lakonishok & LeBaron 1992). MA timing works best on **high-volatility stocks** — abnormal returns of 8.4–18.7%/yr rising with volatility decile (Han, Yang & Zhou 2013) — and momentum runners like MU/SNDK are precisely high-vol names. MA rules survived data-snooping-adjusted tests in some markets [1], add value in an asset-allocation framework [8], and MA-distance predicts cross-sectional returns via anchoring (Avramov et al. 2021).

**But the timing edge is fragile net of costs and out-of-sample.** BLL's best rules failed in the subsequent decade once data-snooping was accounted for (Sullivan, Timmermann & White 1999; Ready 2002 [11]); transaction costs erase much of it (Yu et al. 2012 [10]; Zakamulin 2014). Critically for you: applying the HYZ methodology to **individual stocks** (not portfolios) gives *inconclusive* results — single-stock returns are too noisy for simple MA rules [3]. And MA profitability varies by firm type — highest in high-information-uncertainty stages [17].

**The skeptic case (Adam Grimes) is the most important input to the design.** His tests: (a) returns above vs below the 200-SMA are not statistically different, and no MA length is special (200 ≈ 193 ≈ 204); (b) the apparent "bounce at the MA" edge is **fully reproduced with no MA at all** — fading any close below the prior day's low gives nearly identical results across ~600 stocks; the "support" is generic short-term mean reversion, not the line. A randomly chosen MA period produced the same stats as any watched one.

**Why the watched lengths still matter:** Osler (2000, 2003) showed with actual dealer order data that stops/take-profits cluster at focal levels, making widely-watched levels partially self-fulfilling. 8/10, 21, 50 are *the* watched daily lengths — so they're reasonable Schelling points even if not physically special. Academic regime work supports the adaptive framing: combining an adaptive MA with regime models segments markets by volatility+trend better than volatility alone [2], and adaptive-MA parameter choice is a real bias-variance tradeoff [8-econ].

**Synthesis — the correct mental model:** *Which MA price "rides" is a readout of trend velocity, not a cause.* A stock compounding 1%/day with shallow pullbacks mathematically cannot touch its 21 EMA — the 8 EMA hugging price is a **description** of that speed. So the indicator's job is regime classification ("how fast is this trend, which trailing line currently describes it"), and its trading uses are: trailing-stop selection (Qullamaggie exit), pullback-entry zone location, extension measurement (distance from the operative mean in ATRs), and regime-change alerts (a demotion from 8→21 is itself information: the trend is decelerating). It should NOT be pitched to yourself as "this line will hold" — Grimes killed that claim.

---

## 4. Design plan — "Operative Mean Detector" (upper/overlay study)

### 4.1 Architecture

Three engines in one study, mirroring how your Regime Detector is built (state machine + hysteresis + diagnostic labels):

1. **Regime state machine** (rule-based, practitioner-anchored) → names the operative mean: POWER (8 EMA) / TREND (21 EMA) / POSITION (50 SMA) / NO-MEAN (below 50, downtrend or chop).
2. **Respect scorer** (empirical, novel — no published thinkScript precedent found) → rolling stats per candidate MA, displayed as labels so you can SEE why the state is what it is, and audit it on any symbol.
3. **Extension gauge** → (close − operativeMean)/ATR(14): the statistically meaningful "how stretched" number; entry quality at the mean, not chase quality.

### 4.2 Inputs

| Input | Default | Notes |
|---|---|---|
| fastLength / fastType | 8 / EMA | candidate "power" mean (set 10 for Qullamaggie-style) |
| midLength / midType | 21 / EMA | the default mean |
| slowLength / slowType | 50 / SMA | position-grade mean |
| powerDays | 10 | consecutive days with **low > mid EMA** to qualify POWER (IBD rule) |
| pctAboveLookback | 21 | window for % closes above each MA |
| pctAbovePower | 0.85 | min % closes above fast MA for POWER |
| touchBandATR | 0.25 | MA ± this×ATR counts as a "touch" |
| demoteBufferATR | 0.50 | demote only on close below MA − buffer (prevents twitch; see 4.6) |
| confirmBars | 3 | dwell before any promotion (asymmetric: demotions act faster) |
| atrLength | 14 | extension gauge |
| showGhostMAs / showStats / showBubbles / alertsOn | yes | display toggles |

### 4.3 State machine (exact rules)

Definitions: `stacked = fast > mid > slow`; `consecPowerDays` = consecutive bars with `low > midMA`; `pctAboveFast` = fraction of last 21 closes above fast MA; all MAs computed on close.

- **→ POWER (8):** currently TREND, and `consecPowerDays ≥ powerDays` AND `pctAboveFast ≥ 0.85` AND `stacked` AND mid-MA slope up. (IBD Power Trend trigger + quality filter.) Requires `confirmBars` dwell.
- **POWER → TREND (21):** close < fastMA − demoteBufferATR×ATR for 2 consecutive closes, OR any close < midMA. Immediate (no dwell) — demotions are risk events.
- **TREND → POSITION (50):** 2 consecutive closes < midMA − demoteBufferATR×ATR, OR mid slope negative while close < mid.
- **POSITION → NO-MEAN:** 2 consecutive closes < slowMA. Also NO-MEAN whenever `close < slow` and `slow` slope down (Minervini template violated).
- **Promotions** (NO-MEAN→POSITION→TREND): 2 consecutive closes back above the relevant MA with that MA's slope up, plus `confirmBars` dwell. Skipping states on promotion is not allowed (must re-qualify stepwise); skipping downward is allowed (crash gaps).

This asymmetry (fast demote / slow promote) is the same hysteresis philosophy as your v10.x vol gate, and directly addresses flip-flop risk.

### 4.4 Respect scorer (the audit panel)

Per candidate MA over `pctAboveLookback` bars, computed with `Sum()` (no fold needed):

- `pctAbove` = Sum(close > MA, n)/n — the regime's fingerprint (SNDK in its run: pctAbove(8) ≈ 90%+).
- `touches` = Sum(low ≤ MA + 0.25·ATR AND close was above MA prior bar, n) — how often it's tested.
- `holdRate` = of those touches, fraction where close ≥ MA within 2 bars (recursive counter) — did tests hold?
- `daysSinceTouch(mid)` — your literal SNDK observation, quantified ("hasn't touched the 21 in 34 days").

Labels: `MEAN: 8 EMA (POWER, 14d)` · `Ext +1.8 ATR` · `8: 92%^ | 21: 100% | 50: 100%` · `21EMA last touch 34d ago`. The stats panel is also the **calibration instrument**: run it on SNDK/MU/NVDA history in ToS and tune thresholds against what your eye says the mean was (see §5 — this replaces any external backtest data source).

### 4.5 Plots, alerts, key thinkScript patterns

- **OperativeMean plot** — single line switching between the three series; `AssignValueColor` (magenta=8, yellow=21, gray=50, red-dashed=none). Ghost-plot all three dimmed (SetHiding toggle).
- **Entry band cloud** — operativeMean ± 0.5·ATR (the pullback-buy zone; stop convention 0.5×ATR under the mean per TradingSim's published 20-MA pullback rules).
- **Alerts:** mean-shift (promotion/demotion — demotion = deceleration warning), first touch of operative mean after ≥10 bars untouched (the buyable pullback), first CLOSE below operative mean (Qullamaggie exit).
- Patterns already proven in your suite: switching plot + AssignValueColor; recursive `CompoundValue` counters for consecutive-day counts (no fold needed); `Sum()` for rolling fractions; NaN gating with `!IsNaN(close)`; plot names ≠ def names; all label formats TWO_DECIMAL_PLACES.
- Feasibility confirmed: ToS has `MovAvgAdaptive` (KAMA) built-in — optional 4th "theoretical mean" overlay; ER from your Regime Detector doubles as a continuous trend-speed input if you want a non-discrete confirmation (POWER states should coincide with ER > ~0.3-0.4). ADX available via built-in `DMI`/`ADX` if you prefer Raschke's ADX>30 as an alternative POWER qualifier — expose as a choice input.

### 4.6 Simulation sanity check (already run)

Prototype state machine replayed on synthetic 3-phase price (power +1.2%/day low-vol → normal +0.3%/day → chop): POWER correctly flagged only in phase 1 (70% of bars after the 10-day qualification ramp, 0% false POWER elsewhere); simulated power phase touched the 21 EMA on 0% of bars — reproducing your SNDK observation. Two tuning findings baked into the spec above: **(a)** demotion needs the ATR buffer (raw "2 closes below" was too twitchy in normal-vol uptrends), **(b)** `confirmBars` dwell needed to cut switch count (19 switches/190 bars pre-dwell is too flippy).

### 4.7 Pitfalls checklist (mapped to the shared gotchas)

Case-insensitive names (plot names differ from defs) · no `NumberFormat.NO_DECIMAL_PLACES` · daily-chart study — windows count chart bars, add the `== DAY` guard label like Regime v10.2 · seed all recursive counters via `CompoundValue` (the KAMA-seeding bug class) · gate every plot on `!IsNaN(close)` · `Sum()`/`Average()` NaN until window fills — mask stats labels until `pctAboveLookback` bars exist · percentile-style thresholds paired with absolute conditions (pctAbove AND stacked AND slope), never a lone ratio.

---

## 5. Validation plan (before trusting it)

1. **Replay audit (1 evening):** load on SNDK, MU, NVDA, PLTR (2025–26 runs) + two choppy controls (e.g., XOM, KO). Scroll history: does the OperativeMean line match where your eye says the mean was? The stats labels make disagreements diagnosable (e.g., pctAbovePower too strict → raise/lower).
2. **Threshold tuning:** the three knobs that matter are `powerDays` (10 = IBD; 7 = earlier but noisier), `pctAbovePower` (0.80–0.90), `demoteBufferATR` (0.25–0.75). Tune on 3 tickers, verify on 3 others — never tune and verify on the same chart (Ready's data-snooping warning applies to you too [11]).
3. **Forward check (optional backtest study):** log forward 5/10-day returns after "first touch of operative mean in POWER/TREND" vs random entries on the same symbols — Grimes predicts modest-to-no bounce edge; if he's right you'll still keep the tool for trailing/extension, which doesn't depend on bounce edge.

## 6. Confidence table

| Claim | Confidence |
|---|---|
| Practitioners tier the mean 8-10 → 21 → 50 by trend velocity | **High** (multiple primary sources agree) |
| IBD Power Trend rules as quoted (10-day lows > 21-EMA, etc.) | High (open-source spec + independent writeup; not IBD primary text) |
| MA trend info real; strongest in high-vol stocks | High (peer-reviewed, replicated) |
| MA timing edge on individual stocks net of costs | **Low** — individual-stock evidence inconclusive [3]; design accordingly |
| Any specific MA length is objectively special / "holds" price | **Rejected** (Grimes; no counter-evidence found) |
| Watched levels partially self-fulfilling | Medium-High (Osler: demonstrated for FX round numbers, extrapolated to MAs) |
| Proposed state machine detects the regimes as intended | Medium (simulation-verified logic; needs §5 replay calibration on real charts) |

## 7. Sources

**Academic (Consensus):** [1] [Are moving average trading rules profitable? Evidence from the European stock markets](https://consensus.app/papers/details/907f8d84d3005a9d8de0378cd9ec264d/?utm_source=claude_desktop) (Metghalchi et al., 2012, Applied Economics) · [2] [Improving on the Markov-Switching Regression Model by the Use of an Adaptive Moving Average](https://consensus.app/papers/details/5c497204ded159bf9f4f76d9ef79b973/?utm_source=claude_desktop) (Pomorski et al., 2022) · [3] [Profitability of the Moving Averages Technical Trading Rules in an Emerging Stock Market: A Study of Stocks Listed in Pakistan Stock Exchange](https://consensus.app/papers/details/5cd42f8468dd54978ce90acd6d31f786/?utm_source=claude_desktop) (Arif et al., 2020) · [8] [Technical analysis: An asset allocation perspective on the use of moving averages](https://consensus.app/papers/details/cf9f2cf20c205ed88f14db1aca0d40c2/?utm_source=claude_desktop) (Zhu & Zhou, 2009, JFE) · [10] [Predictive ability and profitability of simple technical trading rules: Recent evidence from Southeast Asian stock markets](https://consensus.app/papers/details/4e062414b7115073bac8f6b95a59ead0/?utm_source=claude_desktop) (Yu et al., 2012) · [11] [Profits from Technical Trading Rules](https://consensus.app/papers/details/42faf211d9c65f6a967b6dccab164370/?utm_source=claude_desktop) (Ready, 2002, Financial Management) · [17] [Profitability of moving-average technical analysis over the firm life cycle](https://consensus.app/papers/details/87ffe7604d635aa7a0340d693512d125/?utm_source=claude_desktop) (Chen et al., 2021, Pacific-Basin Finance Journal) · [8-econ] [An adaptive moving average for macroeconomic monitoring](https://consensus.app/papers/details/3d8f9a97454752159f965c7371c99aa5/?utm_source=claude_desktop) (Goulet Coulombe et al., 2025, Economics Letters)

**Academic (web):** [Brock, Lakonishok & LeBaron 1992, J. Finance](https://onlinelibrary.wiley.com/doi/10.1111/j.1540-6261.1992.tb04681.x) · [Sullivan, Timmermann & White 1999](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=65140) · [Han, Yang & Zhou 2013, JFQA](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1656460) · [Zakamulin 2014](https://link.springer.com/article/10.1057/jam.2014.25) · [Avramov et al. 2021](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3111334) · [Osler 2000, NY Fed](https://www.newyorkfed.org/research/epr/00v06n2/0007osle.html) · [Osler 2003, SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=923370)

**Practitioner:** [Qullamaggie — 3 Timeless Setups](https://qullamaggie.com/my-3-timeless-setups-that-have-made-me-tens-of-millions/) · [IBD PowerTrend spec (TradingView)](https://www.tradingview.com/script/97Wco05D-IBD-PowerTrend/) · [Raschke FAQ](https://lindaraschke.net/faq-terminology-setups/) · [Redler MA eBook (T3)](https://www.t3live.com/blog/wp-content/uploads/2020/01/Scott-Redler-Moving-Averages-eBook.pdf) · [Alphatrends AVWAP](https://alphatrends.net/anchored-vwap/) · [ChartMill: Minervini Trend Template](https://www.chartmill.com/documentation/stock-screener/technical-analysis-trading-strategies/496-Mark-Minervini-Trend-Template-A-Step-by-Step-Guide-for-Beginners) · [TradingSim 20-MA pullback](https://www.tradingsim.com/blog/20-moving-average-pullback) · [StockCharts KAMA](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-overlays/kaufmans-adaptive-moving-average-kama) · [StockCharts GMMA](https://chartschool.stockcharts.com/table-of-contents/trading-strategies-and-models/trading-strategies/moving-average-trading-strategies/guppy-multiple-moving-average-an-ma-ribbon-designed-to-tip-the-markets-hand) · [Best SMA Finder (TradingView)](https://www.tradingview.com/script/WLSrG7cX-Best-SMA-Finder/)

**Skeptic:** [Grimes — Does the 200-day MA work?](https://www.adamhgrimes.com/200-day-moving-average-work/) · [Grimes — Moving averages: digging deeper](https://www.adamhgrimes.com/moving-averages-digging-deeper/) · [Cooper, NAAIM](https://www.naaim.org/wp-content/uploads/2014/04/00K_Tony-Cooper_Simulation-as-a-Stock-Market-Timing-Tool.pdf)

**thinkScript feasibility:** [MovAvgAdaptive (ToS built-in KAMA)](https://toslc.thinkorswim.com/center/reference/Tech-Indicators/studies-library/M-N/MovAvgAdaptive) · [MovingAverage() reference](https://toslc.thinkorswim.com/center/reference/thinkScript/Functions/Tech-Analysis/MovingAverage) · [useThinkScript: stacked 8/21/50](https://usethinkscript.com/threads/stacked-moving-averages-for-thinkorswim.4719/page-4) · [useThinkScript: fold patterns](https://usethinkscript.com/threads/fold-question.11466/)
