# Daily Workflow — ToS Squeeze Trader + SpotGamma + ORATS

Checklist for a discretionary options/futures trader on thinkorswim using TTM Squeeze / Squeeze Ultra, with SpotGamma (Alpha-tier features observed) and ORATS. Times ET unless marked CT (Simpler's key-time markers are CT). Attribution: `[Pless CSn]` = Doug Pless case studies; `[Gambell SGB pN]` = Henry Gambell SpotGamma Bootcamp; `[Carter ULTRA pN]` = Squeeze Ultra deck; `[SG-support …]` / `[SG-site …]` = SpotGamma pages; `[dashboard 2026-08-25]` = observed.

## Pre-market (5:30–9:20 ET)

1. **Read the AM Founder's Note** (arrives 5:30–8:30 ET `[SG-support …/360061735094]`). Extract: net gamma sign / Gamma Index, VT, Zero Gamma, Call Wall, Put Wall, SG 1-Day Move, any expiration concentration note.
2. **Capture and log levels** (needed for the research hooks and for ToS):
   - Market Overview → Index Levels → **Copy All** → paste into the daily log (SPX/SPY/NDX/QQQ/RUT/IWM with /ES offsets) `[dashboard 2026-08-25]`.
   - Equity Hub / Scanners → All Symbols → **Export** (5,020 rows: Key Gamma, Key Delta, Hedge Wall, Call Wall, Put Wall, Options Impact) `[dashboard 2026-08-25]`. Store as `spotgamma_export_YYYY-MM-DD.csv`. Do not share (ToS).
   - Integrations → Thinkorswim → download today's study file → ToS Studies → Create → paste → confirm Expansion Area ≥ 20 bars `[dashboard 2026-08-25]`. Must be redone every day.
   - Optional: TrendSpider → SpotGamma Levels indicator → paste the Copy All text `[dashboard 2026-08-25]`.
3. **Diff levels vs yesterday — this is the bias** `[Pless CS1 s2: "Planning = positions + day-over-day level changes"]`:
   - Call Wall up / Key Gamma up → lean bullish (CS4 TSLA 220→225 "slightly bullish pre-market").
   - Call Wall down, VT down, Absolute Gamma down → lean bearish (CS2 SPY AGS and Call Wall lower, SPX VT lower → short thesis).
   - Put Wall up → bullish; support rising (CS3 META Put Wall 295→317.5).
   - Hedge Wall down on a stock → support weakened (CS3 META 302.5→297.5; NFLX rule "as long as the Hedge Wall doesn't roll lower, it should continue to offer support" `[Gambell SGB p64–71]`).
4. **Set the regime** for each product: spot vs Zero Gamma and VT (index) or vs Hedge Wall (stock). Below VT / negative Gamma Notional → "vol high," expect expansion `[Pless CS1 s19]`; above → expect compression and pins at Large Gamma / Key Gamma.
5. **Expiration check**: Concentration Table — flag expirations with > 20% of gamma or delta expiring today `[SG-support …/15350936322963]`; put-heavy expiring → bullish tilt into the afternoon (CS1: 30.35% of SPY gamma expiring, put-dominated → long ES thesis on OPEX). Key Delta Strike ITM on an expiration day → post-expiration reversal risk `[SG-support …/15297677809683]`.
6. **Vol pricing with ORATS** (see `orats` skill): `orats data delayed-cores --ticker SPX,SPY,<names> --fields iv30d,orFcst20d,impliedMove,slope,wksNextErn,nextErnTod`. Ratio `iv30d/orFcst20d` > 1.15 → prefer credit structures; < 0.85 → debit. Compare SG 1-Day Move to `impliedMove`-scaled 1-day range; note VRP state (SG VRP tab or ORATS `iv30d` vs `orHv20d`).
7. **Squeeze context** (ToS): which timeframes are in squeeze (Multi-Squeeze labels), which are ideal (arrows), where the 8/13/21 EMA buy zone sits relative to the Put Wall / Hedge Wall / Key Gamma `[Carter ULTRA p52–56]`. If the buy zone overlaps a SpotGamma support level, that is the highest-quality confluence. Pre-place GTC limit ladders in the zone `[Carter ULTRA p56]`.
8. **Squeeze Intel cross-check** (if the nightly JSON is available): confirm `cwall`/`pwall` equal today's Export Call/Put Wall (GEO matched 35/29 on 2026-08-24); flag any mismatch as a data-vintage problem before trusting `net_gex`/`gamma_flip`/`magnet` `[dashboard 2026-08-25]` `[UNVERIFIED mapping]`.

## Open and intraday (9:30–16:00 ET)

Key-time markers (CT): 8:45, 9:20, 9:40, 10:30, 12:00, 2:20, 2:40, close `[Gambell SGB p43]`. Convert to ET: 9:45, 10:20, 10:40, 11:30, 13:00, 15:20, 15:40, 16:00.

1. **First 15 minutes: read HIRO, not price.** Sign and slope of the purple line; check green (next-expiry) line to see whether the flow is 0DTE-driven `[SG-support …/28192381417747]`; check red (retail) vs aggregate divergence. Rule: a HIRO reading near +5B on S&P means no short signals `[Gambell SGB p47]`; a large negative reading means no long signals. Real-time HIRO overrides the pre-market bias `[Pless CS4: bullish level shift, but HIRO call selling/put buying → short at the Call Wall]`.
2. **Trade only at levels, and only with confirmation** `[Pless CS1 s2: "Execution = price reaction at levels + order flow + HIRO"]`:
   - Long setup: price into Put Wall / Hedge Wall / Large Gamma support + HIRO turns up (or Flow Alert then flow shuts off and reverses `[SG-support …/28192381417747]`) + CVD/iceberg/stop confirmation if Bookmap is open (CS1 ES at SPX 4340; CS3 META at 317.5 Put Wall after 10:14 Flow Alert).
   - Short setup: price into Call Wall / Key Gamma resistance + HIRO turns down (CS4 TSLA at 225 Call Wall; CS2 short at SPX 4450 VT with put buying on HIRO).
   - Squeeze fire: take it in the direction of the fire if HIRO agrees and the next wall is ≥ 1.5 ATR away; if the next Large Gamma / Key Gamma strike is closer than 1.5 ATR in positive gamma, expect a stall — scale the first third there `[Carter ULTRA p57–67]`.
3. **Structure by regime**:
   - Positive gamma / above VT: Gambell SPX method — sell a put vertical whose short strike sits at the gamma/combo level below spot, or an unbalanced fly for a credit `[Gambell SGB p13]`. Worked example 2024-01-08: HIRO ≈ +5B at 10:04; sold 10× SPX same-day 4750/4725 put vertical @18.00 at 11:00 with SPX ≈ 4725 (max loss 7 vs 18 gain); "Enter full position all at once, looking for a technical reason to prove me wrong (ATR shift). If that doesn't happen, scale out at monetary targets… covering the final half with 60m left"; exits 4.20 / 4.00 / 3.10 / 2.80 / 3.00 / 1.80 as SPX rose toward the 4750 short strike (gamma/combo level); HIRO closed +12B `[Gambell SGB p50–53]`. NFLX 2024-01-09: "Put Wall Breached" alert 3:11 AM but Hedge/Put Wall 475 held → sold 12-Jan 475/465 put vertical @2.90 at 9:31, closed @1.38 at 13:18 `[Gambell SGB p64–71]`.
   - Negative gamma / below VT: debit spreads or ≥30-DTE slightly-ITM calls/puts on the squeeze fire `[Carter ULTRA p52]`; futures with the ATR trail; bear put spreads below VT `[SG-support …/15297954935699]`. No naked premium; no 0DTE credit spreads inside the SG 1-Day Move.
   - Deep-ITM 0DTE SPX credit spreads: only at a Key Gamma / Combo level with HIRO in your favor; accept low POP `[Gambell SGB p15–19]`.
   - Futures scalps on HIRO alerts: buy 3 /ES on alert 8:06:43, sell at Call Wall / Combo L1 8:32:07 (+16.5 pts) `[Gambell SGB p75]`.
4. **Targets = next SpotGamma level**: Combo 1/2, Key Gamma, then the wall (CS1: SPY 436 → SPX 4375 combo → SPY 437; CS4: 220 Key Gamma → 215 Hedge Wall). Index checklist: 1/3 at 1.5 ATR, 1/3 at 2.5 ATR or 1.618 extension, last third on Early In/Out warning `[Carter ULTRA p57–67]`.
5. **Stops**: ATR Trailing Stop (modified, 9, 2.9, EMA) on 2m as primary, 1m early warning, 3m confirmation; 5m 9 × 3.4 = "if this has shifted against my position, I usually shouldn't be involved" `[Gambell SGB p29–40]`. Structural invalidation: wall breached and held, or Hedge Wall rolling lower on the next update. Squeeze rule: "Are the conditions that got me into this trade still true?" `[Carter ULTRA p69–71]`. Risk cap 2% per trade `[MTTU RISK p5]`.
6. **Midday (12:00 CT / 13:00 ET)** is a listed trigger time `[Gambell SGB p43]`; reassess HIRO slope and whether price is on the mean-reverting or trending side of Zero Gamma.
7. **2:00–3:30 ET pin-vs-pop window** `[SG-site https://spotgamma.com/gex/]`: identify the largest 0DTE OI strike (TRACE 0DTE toggle). Net positive gamma there → expect pin: sell premium around it / fade moves away. Net negative → expect pop: do not fade; follow with a trailing stop. TRACE Charm heatmap: price gravitates to where +/− charm meet at EOD `[SG-support …/33608198289043]`.
8. **Last 30 minutes**: in negative gamma, dealers "chase the move" into the close `[SG-site …/gex/]` — that is Baltussen et al.'s last-half-hour momentum window; in positive gamma expect fade toward Key Gamma / Absolute Gamma.

## End of day (16:00–19:00 ET)

1. **PM Founder's Note** (16:00–19:00 ET) — note stated changes for tomorrow; tomorrow's levels only finalize after new OI overnight, so treat PM levels as provisional.
2. **Journal**: for each trade record regime (above/below Zero Gamma and VT), level used, HIRO sign at entry and its 30-day-range percentile, structure, exit reason (target level / ATR flip / wall break). This is the only way to get HIRO into a backtest — no export exists.
3. **Append to the research log** (`spotgamma_export_<date>.csv`, `spotgamma_index_levels_<date>.txt`, OHLC from `orats data hist-eod-dailies`) so SKILL.md §5 hypotheses accumulate a sample.
4. **Weekly (Monday 8:30 ET)**: SG posts top-5 Gamma Squeeze candidates on Discord `[SG-support …/8703166764435]`; cross-check with the ToS scanner for daily/weekly squeezes on those names — a SpotGamma "squeeze candidate" is a short/gamma-squeeze candidate, not a TTM compression; the interesting set is the intersection.
5. **Monthly OPEX week**: pre-OPEX expect sideways/pins; post-OPEX expect expansion ("un-pinning") `[SG-site …/gex/]`; re-check Key Delta Strike ITM status at Friday close for reversal candidates `[SG-support …/15297677809683]`.

## One-page rule summary

| Question | Source | Rule |
|---|---|---|
| Bias? | overnight level diff | walls/Key Gamma up = bullish; down = bearish `[Pless CS1–CS4]` |
| Regime? | spot vs Zero Gamma / VT / Hedge Wall | above = mean reversion + credit; below = momentum + debit `[SG-site …/gamma-exposure-gex/; SG-support …/15297582984723]` |
| Entry? | level + HIRO reversal (+ order flow) | no HIRO confirmation, no trade `[Pless CS1 s2; SG-support …/4420646443539]` |
| Override? | real-time HIRO | HIRO beats the overnight bias `[Pless CS4]`; near +5B = no shorts `[Gambell SGB p47]` |
| Target? | next Combo / Key Gamma / wall | scale 1/3 at 1.5 ATR or first level `[Carter ULTRA p57–67]` |
| Stop? | ATR(9, 2.9, modified, EMA) 2m + wall break / Hedge Wall roll | `[Gambell SGB p29–40, p64–71]` |
| Price the structure? | ORATS `iv30d/orFcst20d`, `impliedMove`, VRP | > 1.15 sell, < 0.85 buy `[orats skill]` |
