# Squeeze Timeframe Selector — Design Plan (thinkScript, lower study)

**Goal:** one dashboard that shows, for each timeframe (30m · 1h · 2h · 4h · Daily · Weekly), the squeeze tier, momentum direction, and trend quality — then **names the timeframe to trade right now** and counts the stack. It answers "where is the setup," while the Addendum v2 answers "which horizon owns the thesis" (daily/weekly, per the evidence).

## 1. Architecture

Runs as a single `declare lower;` study on a **30m or 15m RTH chart** (chart aggregation must be ≤ every scored timeframe — thinkScript secondary aggregations can only look *up*). Six gated blocks, one per timeframe, each computing three things from `close/high/low(period = X)` series:

1. **Squeeze tier (0–3)** — your Squeeze Ultra logic reimplemented per timeframe: BB(2.0·StDev) vs Keltner bands at 1.0×/1.5×/2.0× ATR-EMA. Tier 3 = high compression (inside 1.0×), 2 = mid, 1 = low, 0 = no squeeze.
2. **Momentum** — the reverse-engineered TTM histogram: `Inertia(price − ((Highest(high,n)+Lowest(low,n))/2 + ExpAverage(close,n))/2, n)`, per-timeframe series; track sign and rising/falling.
3. **Trend quality** — your Ideal Squeeze filter per timeframe: EMA8 > EMA13 > EMA21 with 13/21 sloping up (and the bearish mirror).

Critical implementation decision (from the research): **do NOT call the built-in `TTM_Squeeze(price = close(period=X))`** — the price parameter swaps only the input series while the internal high/low/TrueRange stay on chart aggregation (confirmed community bug; the study is closed-source). Every published working MTF dashboard reimplements BB/KC manually.

## 2. The length-compensation problem (be honest about it)

`StDev(close(period = DAY), 21)` computes over 21 **chart bars** — on a 30m chart that's 21 half-hour steps of a stepwise daily series, not 21 daily bars (your handoff gotcha #3, now in MTF form). The accepted fix is length compensation: `effLen = length × (aggX / chartAgg)` chart bars (e.g., Daily on a 30m RTH chart: 21 × 13 = 273 bars). Two caveats, documented rather than hidden: the stepwise repeated values make StDev/ATR slight underestimates vs true higher-TF values (most published dashboards ship worse — uncompensated); and RTH session ratios differ from calendar ratios (Daily/30m = 13 on RTH equities, not 48 — compute ratios from session bars, expose as inputs). Weekly on a 30m chart = 21 × 65 = 1365 bars ≈ fold/window limits — **Weekly row should compute with reduced length (e.g., 13) or be marked approximate**; alternative is to read Weekly only when the chart is Daily.

Per-timeframe lengths follow your Squeeze Ultra convention: 13 below DAY, 21 at DAY and above (flagged in the addendum as uncanonical-but-yours; input-exposed so you can test 20).

## 3. Scoring and the "TRADE THIS" call

Per timeframe, score 0–100:

| Component | Points | Rationale |
|---|---|---|
| In squeeze, by tier | 10/20/30 (low/mid/high) | compression precedes expansion (vol clustering); high compression = Squeeze Pro's "biggest move" tier |
| Fired within last k bars (tier→0), decaying k=5→1 | up to 25 | the tradeable event; Carter's 8–10 bar window |
| Momentum sign aligned with its own EMA stack, and rising | 15 | your Ideal Squeeze condition, per timeframe |
| Higher-TF agreement (momentum sign matches next timeframe up) | 15 | Elder screen-1 filter; stacked doctrine |
| Timeframe weight (W=15, D=12, 4h=8, 2h=6, 1h=4, 30m=2) | max 15 | the evidence: edge quality rises with horizon |

Master labels: **`TRADE: DAILY (82)`** (highest score; ties go to the higher timeframe), **`STACK: 3 squeezing`** (Simpler stacked-squeeze count), and an Elder pairing label derived from the winner: `filter W · trade D · trigger 1h`. Per-TF label row colored like Squeeze Ultra (orange/red/black tiers, cyan = fired, green + arrow = ideal).

Alerts: new stack ≥ 3; best-timeframe change; any timeframe fires while its trend quality is ideal.

## 4. Feasibility notes (verified against community precedent)

Six secondary aggregations is safe (published dashboards run 10–17). Each aggregation needs its own `def` chain — two different `period=` references cannot be mixed in one expression. Gate every block with `GetAggregationPeriod() <= <that TF>` or the whole study errors on a too-high chart. DAY+ aggregations return official RTH bars even on ETH charts — run the dashboard on RTH charts. Watchlist/scanner columns don't support secondary aggregation: this is a chart study only. Weekly bars are incomplete until Friday close — mark the W row provisional intra-week. Custom timeframes (195m/78m) cannot be referenced as secondary aggregations — 195m participates only as the chart's own timeframe. Expect initial-load lag while higher-TF data backfills. All nine shared handoff gotchas apply (case-insensitive names, seeded recursions, NaN gating, valid NumberFormat constants, warm-up masking).

## 5. Notes on your Squeeze Ultra (spotted while researching)

- `exitedLowSqueeze` requires `squeezeType == 0` while `exitedHigh/MidSqueeze` use `<>` — so a low squeeze that *deepens* into mid/high never alerts "fired" (probably intended), but a high/mid squeeze that *loosens* one tier DOES alert "fired" even though price hasn't released (probably not intended — consider requiring `squeezeType == 0` for all three "fired" alerts).
- `idealSqueeze` only prints on tier **2** (`squeezeType == 2`). A high-compression tier-3 squeeze with a perfect EMA stack — the strongest setup by Squeeze Pro doctrine — never gets the arrow. Consider `squeezeType >= 2`.
- The 13/21 length switch and the `script Squeeze` block compute BB from an **EMA** basis while the Keltner bands use an **SMA** basis (`Upper_BandX = SMA + shift×k`) — mixed bases is unusual (canonical TTM uses one basis for both); it systematically shifts tier boundaries. Worth a deliberate look rather than an accidental inheritance.
- Alerts fire with `Sound.NoSound` — intended for mobile push presumably; note ToS mobile doesn't run study alerts at all (desktop only).

## 6. Validation plan

1. Load the dashboard on a 30m RTH chart of a liquid name; for each timeframe row, open a native chart of that timeframe with your Squeeze Ultra and compare tier/momentum agreement over ~2 weeks. Expect occasional 1-bar timing differences from length compensation; investigate anything systematic.
2. Paper-check the "TRADE:" call against what you would have picked manually for a month.
3. Tune only three things: the fired-decay window k, the timeframe weights, and whether Weekly participates on intraday charts.

**Build estimate:** ~250–300 lines, no novel thinkScript risk beyond the documented StDev approximation. Say the word and I'll build v1.
