# Timeframe Selection — Addendum v2 (expanded)

**Date:** 2026-07-07 · **Supersedes:** Operative_Mean_Timeframes_Addendum.md
**For:** a directional squeeze trader (Simpler Trading / TTM Squeeze school) also running the Operative Mean Detector and the 0DTE/regime study suite.
**Method:** deep research — 3 parallel research agents (horizon evidence, Carter/Simpler squeeze doctrine, ToS mechanics) + Consensus academic search (microstructure noise, volatility clustering) + prior TSM findings.

---

## 1. The direct answer: which timeframe should you trade?

**There is no "best timeframe regardless of regime" — but the evidence is monotonic and one-directional: net directional edge per trade improves as the timeframe lengthens.** Four independent lines of evidence:

1. **Signal-to-noise mathematics.** Expected drift scales with time (t); noise scales with √t. The Sharpe of any fixed directional edge therefore grows like √t — drift is statistically undetectable on short bars no matter how good your indicator is. This is arithmetic, not opinion.
2. **Microstructure noise floor.** Below roughly 5-minute sampling, measured price variation is substantially bid-ask bounce and microstructure noise, not tradable signal — the volatility-signature literature ([How Often to Sample… in the Presence of Microstructure Noise](https://consensus.app/papers/details/e64655d356a95cbe9068f6ae7f814e42/?utm_source=claude_desktop), Aït-Sahalia et al. 2005, RFS; [Microstructure Noise, Realized Variance, and Optimal Sampling](https://consensus.app/papers/details/272709a655d55238811b953e0e1efbda/?utm_source=claude_desktop), Bandi & Russell 2008, REStud; [Realized Variance and Market Microstructure Noise](https://consensus.app/papers/details/8c7e809e86a257eea5d44f5d1f95f57b/?utm_source=claude_desktop), Hansen & Lunde 2006). Liu, Patton & Sheppard's famous result: across ~400 estimators, nothing reliably beats plain 5-minute sampling — below that is mostly noise.
3. **Realized day-trader outcomes (census data, not surveys).** Brazil futures 2013–2015: of 19,646 who began day trading, **97% of those persisting 300+ sessions lost money**; 1.1% out-earned minimum wage (Chague & De-Losso). Taiwan, all trades 1992–2006: **<1% of ~450k day traders/year are predictably profitable net of fees** (Barber, Lee, Liu & Odean). No comparable catastrophic statistics exist for daily/weekly swing horizons.
4. **Trend persistence lives at weeks-to-months.** Time-series momentum is documented at 1–12 month horizons across assets and a century of data (Moskowitz/Ooi/Pedersen; Hurst et al.). The only well-documented *intraday* directional pattern is narrow: first half-hour predicts last half-hour on SPY (Gao, Han, Li & Zhou 2018, JFE) — a specific open/close effect, not a general intraday trend edge.

**Practical translation for you:** the *directional thesis* should be owned by the **daily chart, filtered by the weekly**. Intraday charts (30m/1h) are for *positioning within* that thesis; sub-15min is for *execution only*. "Which timeframe is best" is answered by the market only in one sense: **where the actionable setup is right now** — which timeframes are squeezing, which just fired, and whether they agree with the higher-timeframe direction. That's a dashboard question, and it's exactly what the Squeeze Timeframe Selector (separate design doc) answers.

One regime nuance: intraday predictability improves on high-volatility days (Gao et al.'s R² doubles on volatile days), so elevated-VIX regimes make the short timeframes *relatively* more attractive — but no study shows them beating daily net of costs even then.

## 2. What the squeeze school itself says (documented vs lore)

- **Carter's documented chart set** is monthly / daily / 195-min / 78-min, entries near the 21 EMA; his documented favorites for squeeze trades are the **daily and 30-minute**, with daily/weekly fires the most reliable and 30m/1h for day trades (Simpler Trading's own documentation; StockCharts ChartSchool). The **"8–10 bars" post-fire move duration** and "exit on two histogram bars of the new color" are documented methodology.
- **Stacked squeezes** (Simpler's Multi-Squeeze doctrine): "the strongest squeezes happen when a long-term squeeze (weekly/daily) is backstopped by shorter-term squeezes (2hr, 1hr)" — more stacked timeframes = higher probability of a directional cascade. Documented product doctrine, but **no quantified rules published** — treat the stack count as a confidence input, not an edge guarantee.
- **"The 30-minute is the institutional timeframe"** — could not be attributed to Carter or Simpler in any documented source; it's unattributed forum lore. The 30m chart's genuine virtue is mechanical: it's the cleanest equity intraday aggregation (13 equal bars per RTH session).
- **Parameters:** the canonical TTM Squeeze is BB(20, 2.0) inside Keltner(20, 1.5); Squeeze Pro's three tiers use Keltner 2.0× (low compression), 1.5× (mid), 1.0× (high) — your Squeeze Ultra's tier logic matches. Your script's **13-intraday/21-daily length switch has no documented Carter source** — it's a Simpler-style variation; keep it if it's what you've validated, but know it isn't canon.
- **Why squeezes exist at all** (academic backing): volatility clusters and persists — calm begets calm until regime change, and high-vol clusters are stronger and last longer than low-vol ones ([Intraday periodicity and volatility persistence](https://consensus.app/papers/details/4f97e1cb35135df0a745e4165f27a884/?utm_source=claude_desktop), Andersen & Bollerslev 1997; [Is Volatility Clustering of Asset Returns Asymmetric](https://consensus.app/papers/details/b7122138f75b58d492440330595ccbc8/?utm_source=claude_desktop), Ning et al. 2015). Contraction→expansion is real physics; *direction* of the expansion is the part with far weaker evidence — which is why your momentum/EMA-stack filters matter more than the squeeze dots.

## 3. THE CORRECT CHART, per bucket (ToS-specific)

### Weekly — the filter
| Setting | Spec |
|---|---|
| Chart | Weekly bars, **5+ years** history (regime context; 52-week windows) |
| Session | Official bars (RTH by construction) |
| Squeeze params | Length 21 (your script's ≥DAY branch). Note a weekly bar is incomplete until Friday close — a mid-week "fire" can un-fire; act on completed bars |
| Companion studies | Operative Mean Detector (powerBars 6, pctLookback 13, confirmBars 2) |
| Role | Direction filter for daily trades (Elder screen 1); weekly squeeze fires = position-trade events, multi-month moves |

### Daily — the thesis owner
| Setting | Spec |
|---|---|
| Chart | Daily bars, **2+ years** (252+ bars: regime detector percentile; 200d MA) |
| Session | Official bars |
| Squeeze params | Length 21 (your script) or canonical 20; Carter's 8–10 bar move rule applies here |
| Companion studies | Regime Detector v10.2 · Sector Momentum v4 · Operative Mean Detector (defaults) · daily squeeze |
| Role | **Primary directional timeframe** — all four evidence lines favor it; costs are negligible relative to move size |

### 4hr / 2hr — the bridge (use 195m instead, if equities)
| Setting | Spec |
|---|---|
| Chart | Equities: ToS 4h bars are **uneven** (9:30–13:30 = 240m, then 13:30–16:00 = 150m); 2h leaves a 30-min final stub. **Better: Carter's 195-min custom timeframe** = exactly 2 equal half-day bars (ToS supports custom intraday intervals in chart settings; Simpler publishes the how-to). Futures (/ES): 2h/4h align cleanly from the 18:00 ET Globex open — use ETH there |
| Session | Equities: **RTH only**; futures: ETH |
| Squeeze params | Your script gives Length 13 on any intraday chart — on 195m that's ~6.5 days of data per window; Carter's 195m squeeze convention is the standard 20/21. Consider making the length input manual on 195m |
| Companion studies | Operative Mean Detector (demoteBufferATR 0.75) · weekly-anchored VWAP optional |
| Role | Swing entries inside a daily thesis; the classic stacked-squeeze middle layer. Caveat: thinkScript **secondary aggregations cannot reference custom TFs**, so 195m participates in dashboards only as the chart's own timeframe |

### 1hr — day-to-swing hybrid
| Setting | Spec |
|---|---|
| Chart | 1h bars: 7 bars/day, final bar only 30 min (15:30–16:00) — accept the stub |
| Session | RTH only |
| Squeeze params | Length 13 (your script's intraday branch) |
| Companion studies | OMD (demoteBufferATR 0.75, confirmBars 4-5) · daily 8/21 EMA via MTF overlay as anchor |
| Role | Elder pairing: **weekly filter → daily thesis → 1h entry**, or **daily filter → 1h trade → 15m trigger** |

### 30min / 15min — the day-trade layer
| Setting | Spec |
|---|---|
| Chart | **30m is the cleanest intraday equity aggregation: 13 equal bars per session** (this, not "institutions," is its real virtue — the institutional claim is unattributed lore). 15m = 26 equal bars |
| Session | **RTH only, mandatory** — overnight gaps and thin ETH bars distort EMAs, StDev, and ATR |
| Squeeze params | Length 13; treat squeeze/momentum readings in the **first 30–60 min with suspicion** — intraday volatility is U-shaped (open/close spikes, lunch trough; Andersen & Bollerslev 1997), so early-session bands are measuring a different volatility regime |
| Companion studies | VWAP Sigma Bands · Manual Gamma Levels · Expected Move (VIX1D) — the 0DTE toolkit becomes primary context here |
| Role | Day trades in the direction of the daily/weekly thesis; Carter's documented day-trade timeframe. Remember the census data: this is the horizon where the average participant loses — the edge must come from the higher-TF alignment, not the 30m chart alone |

### <15min (5m / 1m) — execution only
| Setting | Spec |
|---|---|
| Chart | 5m RTH for entries; 1m for fills/tape only |
| Session | RTH only |
| The mean | **VWAP / anchored VWAP**, not EMAs — institutional execution anchors live here; your VWAP Sigma Bands + gamma levels + EM rails are the right stack |
| Squeeze | A 5m squeeze is an *entry-timing trigger* for a thesis owned by ≥30m/daily (Elder's third screen) — never a standalone directional signal: below ~5-min sampling, variation is substantially microstructure noise, and cost-per-trade vs expected-move-per-bar is at its worst |
| Role | Entries, exits, 0DTE execution |

### Cross-cutting chart hygiene
Chart aggregation must be ≤ every timeframe a dashboard scores (secondary aggregations can only look **up**). DAY+ aggregations always return official RTH values even on ETH charts — mixing them mid-session on an ETH chart can diverge from what chart bars imply. Warm-up matters at every level: a 21-length squeeze needs ~21+ bars *of that timeframe* before its bands mean anything (21 weeks on weekly ≈ 5 months; 21×30m ≈ 1.6 days). And one discipline rule from Elder worth keeping verbatim: pick ONE timeframe to trade, filter with the one ~5× higher, trigger with the one ~5× lower — owning a thesis on three timeframes simultaneously is how directional traders end up flat-and-chopped.

## 4. Confidence table

| Claim | Confidence |
|---|---|
| Directional edge per trade rises with timeframe (math + microstructure + census outcomes) | **High** |
| Sub-5min variation substantially noise; sub-15m = execution layer | **High** (canonical literature) |
| Day-trading census outcomes (97% Brazil losers; <1% Taiwan persistent winners) | **High** (full-population data) |
| Daily/weekly = most reliable squeeze fires; 30m/1h = day-trade layer | Medium-High (documented Carter/Simpler doctrine; no independent backtest) |
| Stacked squeezes → larger expected moves | Medium (documented doctrine, mechanism plausible via vol clustering; unquantified) |
| "8–10 bars" post-fire duration | Medium (documented rule of thumb; vendor-grade evidence only) |
| "30-min institutional timeframe" | **Lore** (unattributed) |
| 13-intraday/21-daily squeeze lengths | Uncanonical variation (no documented source) |
| Vendor win-rates (62–72% daily fires etc.) | Low (unpublished methodology) |

## 5. Sources

**Academic (Consensus):** [How Often to Sample a Continuous-Time Process in the Presence of Market Microstructure Noise](https://consensus.app/papers/details/e64655d356a95cbe9068f6ae7f814e42/?utm_source=claude_desktop) (Aït-Sahalia, Mykland & Zhang 2005, RFS) · [Microstructure Noise, Realized Variance, and Optimal Sampling](https://consensus.app/papers/details/272709a655d55238811b953e0e1efbda/?utm_source=claude_desktop) (Bandi & Russell 2008, REStud) · [Realized Variance and Market Microstructure Noise](https://consensus.app/papers/details/8c7e809e86a257eea5d44f5d1f95f57b/?utm_source=claude_desktop) (Hansen & Lunde 2006, JBES) · [Realized volatility forecasting and market microstructure noise](https://consensus.app/papers/details/ca5d2a855d5353fa8bdba09fbb2a3cfc/?utm_source=claude_desktop) (Andersen et al. 2010, J. Econometrics) · [Intraday periodicity and volatility persistence in financial markets](https://consensus.app/papers/details/4f97e1cb35135df0a745e4165f27a884/?utm_source=claude_desktop) (Andersen & Bollerslev 1997, JEF) · [Is Volatility Clustering of Asset Returns Asymmetric](https://consensus.app/papers/details/b7122138f75b58d492440330595ccbc8/?utm_source=claude_desktop) (Ning, Xu & Wirjanto 2015, JBF) · [Time Series Momentum](https://consensus.app/papers/details/1e4090b52b0e50cc9e781c24971f060a/?utm_source=claude_desktop) (Moskowitz, Ooi & Pedersen 2012, JFE)

**Web (academic):** [Chague & De-Losso, "Day Trading for a Living?" (SSRN)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3423101) · [Barber, Lee, Liu & Odean, "Cross-Section of Speculator Skill" (PDF)](https://faculty.haas.berkeley.edu/odean/papers/day%20traders/The%20Cross-Section%20of%20Speculator%20Skill.pdf) · [Liu, Patton & Sheppard, "Does anything beat 5-minute RV?" (PDF)](https://public.econ.duke.edu/~ap172/Liu_Patton_Sheppard_JoE_2015.pdf) · [Gao, Han, Li & Zhou, "Market Intraday Momentum" (SSRN)](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2440866)

**Practitioner:** [Simpler Trading — John Carter's ThinkOrSwim setup (chart set, custom TFs)](https://www.simplertrading.com/blog/getting-started/johns-charts) · [Simpler Trading — About Multi-Squeeze Pro (stacked doctrine)](https://intercom.help/simpler-trading/en/articles/3999973-about-multi-squeeze-pro) · [StockCharts ChartSchool — TTM Squeeze (8-10 bar rule, parameters)](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/ttm-squeeze) · [Carter, "The Squeeze" primer (PDF)](https://www.barchart.com/media/education/pdf/The%20Squeeze%20by%20John%20Carter.pdf) · [Elder Triple Screen (factor-of-5 formulation)](https://tradingstrategyguides.com/alexander-elder-trading-strategy-the-triple-screen/) · [Volatility Box TTM research (vendor stats — flagged)](https://volatilitybox.com/research/ttm-squeeze-indicator/)

**ToS mechanics:** [thinkScript secondary aggregation reference (Ch. 11)](https://toslc.thinkorswim.com/center/reference/thinkScript/tutorials/Advanced/Chapter-11---Referencing-Secondary-Aggregation) · [AggregationPeriod constants (exact list — no 65/195m in script)](https://toslc.thinkorswim.com/center/reference/thinkScript/Constants/AggregationPeriod) · [TTM_Squeeze built-in reference](https://toslc.thinkorswim.com/center/reference/Tech-Indicators/studies-library/T-U/TTM-Squeeze) · [useThinkScript MTF Squeeze threads: 350](https://usethinkscript.com/threads/multiple-time-frame-mtf-squeeze-indicator-for-thinkorswim.350/), [9282](https://usethinkscript.com/threads/multi-time-frame-mtf-squeeze-pro-labels-for-thinkorswim.9282/), [3166](https://usethinkscript.com/threads/mtf-ttm_squeeze-histogram-with-triggers-for-thinkorswim.3166/)
