# Signal Research from Scratch — signals, entries, exits

*2026-08-27. Chapter of the Quant Desk Program (Layer 2–3). Method first, then the signal families, then entry/exit design as its own research object, then the three pre-registered experiments in `research/`. Every threshold below is a placeholder the operator sets; nothing here is a trading decision.*

## 1. The loop (never shortcut it)

1. **Write the hypothesis before touching data** — `research/<id>/HYPOTHESIS.md` (template in `templates/HYPOTHESIS_TEMPLATE.md`): event definition, universe, timeframe, features frozen at event time, outcome metrics, the number you must beat, the trial budget.
2. **Build the event table** — one row per event with features computed from data available *at that bar's close* (no HTF bar that hasn't closed, no revised OI, no "current" vendor level). Persist it as parquet with a hash of the code that built it.
3. **Base rates before strategies** — forward return distributions at 1/5/10/20 bars, MFE/MAE in ATR-14 units, hit rate to ±1.5/2.5 ATR, time-to-first-inflection; all split by regime (gamma sign, VIX term structure, IV/RV bucket). A signal with no base-rate edge does not get an entry/exit study.
4. **Then a strategy** — entries and exits chosen from §4, costs from §5, and only then an options implementation priced through ORATS (their 75%→53%-of-width fill model as the benchmark, your own convention alongside).
5. **Inference discipline** — block-bootstrap CIs (block = median holding period); trial ledger counts every variant; Deflated Sharpe on the best; Benjamini–Hochberg across a batch; ticker-grouped and time-embargoed CV (the Squeeze Intel grade model dropped R² 0.74 → 0.53 under grouped CV — expect that); one untouched final holdout (last 18 months) opened once. Full checklist with citations: `templates/HYPOTHESIS_TEMPLATE.md §8`.
   - *Walk-forward vs CPCV — resolved 2026-08-27.* Pardo's walk-forward analysis ("the only method that provides an exact picture of postoptimization trading performance" [Pardo p.119 (109) → domains/backtesting-and-validation/books/pardo-evaluation-optimization.md]) and de Prado's objection that it is "a single (historical) path, easily overfit" [AFML p.189 (162) → domains/backtesting-and-validation/books/afml-part2-ch11-22.md] are both kept: the WFA (E, T ≈ 0.10–0.20·E, S = T, ≥ 10 rolls, purged and embargoed at each edge) is the *deployment simulation* and yields the WFE ≥ 0.5 pass line and the re-fit cadence; CPCV's φ[N,k] paths, the DSR at the ledger's independent N, and White's Reality Check / Monte Carlo permutation over the whole batch are the *inference*. The WFA result is itself one ledger trial and is deflated like any other.
   - *Sample rules before any of it.* ≥ 30 trades per cell or window (50+ adequate; SE ≈ 1/√N), ≥ 5 years (10 better) containing at least one bull, one bear and one sideways market, degrees of freedom = signals − rules ≥ 10 × (rules + conditions), ≥ 90% of data points unconsumed by lookbacks; a 15-condition confluence checklist on 33 trades has negative df and is not evidence [Pardo p.64–66 (54–56), p.103 (93), p.111–112 (101–102), p.150 (140) → pardo-evaluation-optimization.md]. Data-mining bias stays on the steep part of the curve below ≈ 600 independent observations [Aronson p.316–317 (300–301) → domains/backtesting-and-validation/books/aronson-part2-ch04-06.md].
6. **Write RESULTS.md, append-only.** Failed hypotheses go to `research/CEMETERY.md` with the reason; they are worth as much as the wins.

## 2. Where original signals live in this stack

The ranking criterion is *how few people can build the same feature*, because OHLCV patterns on liquid names are mined to death (your own OHLCV playbook) and every ORATS field is visible to every ORATS subscriber one at a time. The edge is in joins and in implementation.

| Family | Features (source) | Why it is under-mined | Depth |
|---|---|---|---|
| **A. Surface-state compression** | `orHv5d/orHv90d`, `clsHvXern20d_ratioTo50dAvg` (realized coil) × `orFcst20d/exErnIv30d` (forecast vs implied) × `slopepctile`, `slope_ratioTo20dAvg` (skew flattening) × `contango` (ORATS cores/summaries) | The TTM Squeeze is a price-band proxy for exactly this; ORATS measures the object directly, and none of its 18 templates combine realized coil with implied cheapness | EOD 2007→ |
| **B. Dealer-regime proxy** | Net gamma by strike rebuilt from ORATS `hist-eod-strikes` OI under the index convention → Zero Gamma, Call/Put Wall analogues; validated forward against SpotGamma's real export | SpotGamma has no backfill; a rebuilt proxy gives 18 years of regime labels and a research asset nobody sells | EOD 2007→ (proxy), 2026-08→ (true) |
| **C. Flow × coil × price of vol** | `cVolu/avgOptVolu20d`, `pVolu/…`, `oi`, `borrow30`, `ivEarnReturn` (ORATS) + Squeeze Intel `pc_vol`, `flow` tags + SpotGamma HIRO screenshots (manual) | Squeeze Intel's grade is *driven* by put/call volume yet publishes no evidence; the three-way intersection is untested | EOD 2007→ (ORATS), 2026-07→ (SI) |
| **D. Earnings term structure** | `impliedEarningsMove` vs `ernMv1–12`, `fcstErnEffct/impliedIee`, `ernStraPct1–12`, `impErnMv90d` | Best retail earnings dataset that exists; small-cap pre-earnings straddle mispricing is documented and still live | EOD 2007→ |
| **E. Intraday microstructure** | ES/SPX 1-min (Massive), key-times-of-day, opening range, 14:00–15:30 pin-vs-pop window, SpotGamma 0DTE GEX (manual) | Simpler teaches these as folklore; nobody in that ecosystem has measured them | 1-min 2020→ |
| **F. Cross-asset vol** | `ivEtfRatio`, `etfIvHvXernRatio`, `correlEtf1m/1y`, `beta1m/1y`, `ivSpyRatio` (ORATS) | Sector-relative vol dislocations; pairs with Triple Squeeze (stock + sector + index) which is taught but never quantified | EOD 2007→ |

Skip as signal *sources*: pure price patterns on liquid large caps; TrendSpider's ML Quant Lab (fixed-R:R labels on price features overfit; use it only as a five-minute idea screen); Squeeze Intel grades (a labeled dataset, not a signal).

## 3. Signal construction rules

- **One definition per signal, in code, versioned.** A signal is a function of the event table row, returns {−1, 0, +1} and a strength in [0,1]; no lookahead, no vendor-level lookups that didn't exist that day.
- **Vol-normalize everything.** Distances in ATR-14 or in `exErnIv30d × √(h/252) × price`; returns in units of expected move; never raw %.
- **Feature discipline.** ≤ 8 features per hypothesis; each with a stated prior direction; no data-mined thresholds — thresholds are terciles/quintiles computed on the training block only.
- **Regime as a conditioner, not a feature.** Test each signal inside positive-gamma and negative-gamma states separately (proxy B); a signal that only works in one regime is still a signal — with a switch.
- **Earnings excluded by default** (`wksNextErn`, `er_days`); earnings is family D, not a nuisance.
- **Universe declared** (e.g., S&P 500 + Simpler's 550 + liquid ETFs; `avgOptVolu20d > 5000`, `mwAdj30` below a liquidity ceiling) and frozen per experiment — survivorship handled via `delayed-tickers` history.

## 4. Entries and exits as research objects

Entries and exits are not "the strategy's settings"; each is a hypothesis with its own base rate. The courses assert many of them; almost none are measured.

### 4.1 Entry design — what to test
| Entry type | Taught version | Measurable question |
|---|---|---|
| **Breakout / fire** | first bar out of the squeeze; histogram sign | P(continuation ≥ 1.5 ATR before −1 ATR) at fire vs 1–3 bars later; slippage of chasing vs waiting |
| **Pullback ladder** | GTC limits into the 8/13/21 EMA zone, lowball for a one-day flush; Squeeze Intel limits average 3.8% below close | fill rate vs discount depth; return conditional on fill vs no-fill (selection effect: deeper fills catch failures) |
| **Level + confirmation** | SpotGamma wall/Combo touch + HIRO reversal; QuantPivots H2/L2 | reversal probability at a level *with* vs *without* flow confirmation (proxy: option volume spike that bar); containment rates of weekly QP bands out-of-sample |
| **Time-of-day** | 8:45/9:20/9:40/10:30/2:20/2:40 CT key times; no 0DTE longs after 10:30 | conditional return/variance by 5-min bucket; sign agreement 09:30–10:20 vs 10:20–11:30 |
| **Regime gate** | trade momentum below VT / above Hedge Wall | same entry, two regimes: difference in MFE and hit rate (proxy B, then true SpotGamma) |

Method: for each entry variant, hold the exit fixed (a neutral triple-barrier: +2 ATR / −1 ATR / 10 bars) and compare MFE/MAE distributions and net expectancy after costs. Entry variants are trials — count them.

### 4.2 Exit design — what to test
| Exit type | Taught version | Measurable question |
|---|---|---|
| **Fixed ATR partials** | ⅓ at 1.5 ATR, ⅓ at 2.5 ATR or 1.618 ext, rest on momentum warning (Ultra); +2 vs +3 ATR line (Big 3, contradiction) | optimal-exit surface: expectancy vs target multiple with the same stop; is 1.5/2.5 near the optimum or an artifact of index behavior? |
| **Momentum-inflection exit** | first histogram color change / 2 bars of change; "8–10 bars" rule | bars-to-first-inflection distribution vs the fixed-bar rule; expectancy of exiting on inflection vs on time |
| **Trailing stop** | ATR(9) × 2.9 EMA-modified on 2-min; 3.4 lenient / 2.4 aggressive; Big 3 9×2.4 | multiplier × timeframe grid on the same entries: expectancy, drawdown, trade count — expect a flat plateau, not a peak |
| **Time stop** | 5-day pending TTL; JNJ/ONB "time stop" in the SI ledger | return after N bars if neither target nor stop hit — is holding worth it? |
| **Level-based invalidation** | wall break, Hedge Wall rolling lower, 2 closes below EMA21 | P(target reached after a breach) — if it's near zero the invalidation is cheap insurance; if not, it's noise |
| **Options-specific** | 40% (JC) / 50% (Henry) of credit; 70% of width for debit spreads; exit before earnings | credit-target ladder 30/40/50/60/80% with a fixed stop; debit-spread realized value at 1.5/2.5 ATR vs theoretical |

Method: AFML triple-barrier labeling gives one framework for all of these — vertical barrier (time), upper (target), lower (stop), each in vol units; the *meta-label* question ("given this entry fired, should we take it?") is a second model trained only on entry events. Report the whole exit surface, not the best cell.

### 4.3 What "done" looks like for an entry/exit study
A table: entry variant × exit variant × regime → expectancy (bootstrap CI), hit rate, MFE/MAE, trades/year, turnover; a paragraph naming which cells beat the pre-registered hurdle after DSR; and the cemetery entries for the rest. Plus, since 2026-08-27, the **plateau rule**: the reported cell is the one on a hill, never the peak — every ±1-step neighbour on every axis within 5–10% of it, each cell scored as (P_{k−1} + P_k + P_{k+1})/3, the batch showing mean − 1 SD > 0 (≈ 67% of cells profitable) and ≥ 20–30% of cells above the profit floor; steps declared coarse in percentage terms and never refined around a winner ("isolated areas of success, no matter how profitable … should be considered 'fine tuning'"); the surface shape is printed, and a spike is a rejection, not a result [Pardo p.88–93 (78–83), p.112–114 (102–104), p.152–154 (142–144) → domains/backtesting-and-validation/books/pardo-evaluation-optimization.md]. The best-cell claim, when made, is tested against the max-of-grid null with shared resampling [Aronson p.341–344 (325–328) → domains/backtesting-and-validation/books/aronson-part2-ch04-06.md].

## 5. Costs and implementation

Equities: half-spread + impact model by ADV bucket. Options: ORATS's leg-count slippage (75% single → 53% four-leg of the bid-ask width) as the *optimistic* bound, full bid/ask cross as the conservative one; report both. Never accept a signal whose edge lives inside the gap between those two numbers.

Fill rules (2026-08-27): a close-based signal is filled at the next bar's open, never at the signal close [Aronson p.45–46 (29–30) → domains/backtesting-and-validation/books/aronson-part1-ch01-04.md]; a stop is filled if the bar's high/low merely *equals* it, a limit only if price trades *through* it; when both an exit target and a stop fall inside one bar's range the trade is scored as the stop; fills on the open are at the worse side of the opening range; an active system's costs can flip its sign (Pardo's 200-trades/yr example goes from +$10,000 to −$8,000 at $90/trade), so costs are applied before any base rate is quoted at the strategy stage [Pardo p.52–55 (42–45) → domains/backtesting-and-validation/books/pardo-evaluation-optimization.md]. Sample floors from §1 step 5 (≥ 30 trades, ≥ 5 years, df ≥ 10 × rules) apply to every costed cell.

## 6. Pre-registered experiments (files in `research/`)

- **S1 — Surface-state compression** (`research/S1-surface-compression/HYPOTHESIS.md`): realized coil × cheap forecast-vs-implied predicts forward realized-vol expansion (direction not claimed); the ORATS-native squeeze. **Status 2026-09-02: hurdle not met on train and valid → CEMETERY** (VRP dominates; tighter coil → slightly less expansion).
- **S2 — Dealer-regime proxy** (`research/S2-gex-proxy-regime/HYPOTHESIS.md`): rebuild net gamma from ORATS OI, validate against SpotGamma's export forward, then test the momentum/mean-reversion split on ideal-squeeze fires. **Status: (A′) internal validity strong, 2007→2026 — the one measured asset; (A) parked by the data freeze; (B) run 2 withdrawn (wrong event); (B)-v2 falsified, sign reversed (2026-09-04).**
- **S3 — Exit-ladder surface** (`research/S3-exit-ladder/HYPOTHESIS.md`): on a fixed entry (ideal Ultra fire), map the ATR-target × trailing-multiplier × time-stop surface; test the taught 1.5/2.5 partials and the 2.9× trail against it. **Status: pre-registered, redirected 2026-09-04 — with no squeeze premium to harvest the exit question moves into System 1 (`docs/PROGRAM_REVIEW_2026-09-04.md` §2 item 3).**
- **S1b / S1b-v2 — the squeeze fire** (`research/S1b-squeeze-fire/`, `research/S1b-v2-squeeze-fire-taught/`): S1b (2026-09-03) withdrawn as untested — its code fired on the red→black downgrade; S1b-v2 (2026-09-04) tests the taught green-dot fire: **no directional edge over the momentum-direction control, ideal arm no better → CEMETERY**. Family trial count 26 (arm × block).
- **S4 — Regime classifier** (`research/S4-regime-classifier/`): run 1 (2026-09-03) — the v0 router and Regime Detector v10.2 do not beat "sell premium every day"; four CI-supported rules survive (`docs/REGIME_PLAYBOOK.md` §11). Run 2 = 2007–2016 extension (registered 2026-09-04).
- **S5 — Timeframe × velocity** (`research/S5-timeframe-velocity/`): pre-registered; parked — needs the minute lake the freeze does not fund. *(2026-09-12: the mirror holds it — index 1-minute bars 2023 → 2026-07 and every name's 1-minute bars 2016-07 → 2026-07 under `massive/us_stocks_sip/`; an Athena extraction, not a purchase.)*
- **S6 — 0DTE** (`research/S6-zero-dte/`): pre-registered; narrowed to credit-side arms + counter-arm (d) per `docs/HORIZON_AND_FEASIBILITY.md` §5a; runs last, against an external "closed" verdict.

Trial budgets and hurdles are written in each file as placeholders for the operator.
