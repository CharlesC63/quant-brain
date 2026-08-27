# ThinkScript Study Suite — Complete Audit Report

**Date:** 2026-07-07 · **Scope:** all 9 current-version studies (v10.1 regime, Sector v4, S&P/NASDAQ/MAG7 pressure, gamma levels, VIX1D EM, VWAP σ, prior-day levels)

**Method:** (1) semantic diff of every uploaded `.ts` against the handoff-embedded code; (2) automated static scans — case-insensitive identifier collisions, NumberFormat constants, unseeded recursive `def`s, plot NaN-gating, clone-block wiring; (3) numeric replay of the math in Python (KAMA seeding, ER bounds, percentile ceiling, EM annualization, VWAP variance identity, z-composite scale); (4) line-by-line manual logic review; (5) external verification of the VIX1D annualization convention and TOS breadth symbols.

---

## Verdict

The suite is in good shape. **One real code bug** (Study 1 KAMA seeding — violates your own gotcha #4), **one hard operational requirement** that isn't enforced (Study 1 needs ≥252 daily bars or crisis/elevated states are mathematically unreachable), and **one convention decision to make** (Study 7's √252 vs √365 — ±20% band width). Everything else verified clean or is a documented edge case.

| # | Study | Verdict |
|---|-------|---------|
| 1 | Regime Detector v10.1 | ⚠️ 1 bug (KAMA seed), 1 requirement (history), 1 guard nit |
| 2 | Sector Momentum v4 | ✅ clean (all 6 clone blocks verified) |
| 3 | S&P Aggregate TICK | ✅ clean (RTH-only caveat is real — mechanism below) |
| 4 | NASDAQ Aggregate TICK | ✅ clean (differs from #3 only in symbols/labels — verified) |
| 5 | MAG7 Pressure | ✅ code clean (wiring 1–8 verified) · ⚠️ stale cap-weight defaults |
| 6 | Manual Gamma Levels | ✅ clean |
| 7 | 0DTE Expected Move | ⚠️ annualization convention (input exists; know which you're using) |
| 8 | VWAP + Sigma Bands | ✅ clean (ETH-anchor + WEEK-reset notes; 1 dead line) |
| 9 | Prior-Day/ON/PM Levels | ✅ clean (timezone + half-day edge cases) |

Uploaded files are **code-identical** to the handoff for all 9 studies. Only differences: your `.ts` files use ▲/▼/σ glyphs where the handoff uses ASCII `^`/`v`/`sd` (the handoff's documented pasting-safety swap), plus whitespace.

---

## HIGH — fix before trusting

### H1. Study 1: KAMA never seeds — `IsNaN(kama[1])` is dead code

```
def kama = if IsNaN(kama[1]) then spy else kama[1] + sc * (spy - kama[1]);
```

This is exactly gotcha #4 from your own list: an unseeded recursive `def` initializes to **0, not NaN**, so the `IsNaN` branch never fires and KAMA starts near 0 and converges upward. Numeric replay (SPY ≈ 620):

| bar | buggy KAMA | correct KAMA | error |
|-----|-----------|--------------|-------|
| 5 | 15.3 | 620.0 | −604.7 |
| 20 | 382.4 | 609.0 | −226.6 |
| 50 | 573.2 | 573.5 | −0.2 |
| 100+ | — | — | ≈0 |

**Impact:** `kamaSlopePct` → `dirUp`/`dirDown` → trend axis → regime are garbage for roughly the first 30–50 daily bars of chart history. The **current-bar** reading is fine on any chart with 200+ bars loaded (which the 200d MA needs anyway), but the left side of the regime histogram — and any backtest you run over it — is wrong.

**Fix (one line):**
```
def kama = CompoundValue(1, kama[1] + sc * (spy - kama[1]), spy);
```

### H2. Study 1: VIX percentile needs ≥252 daily bars — states are unreachable below that, silently

The percentile fold counts missing history as "not ≤ vix", so `vixPctile ≤ availableBars/252`. Replayed ceilings:

| daily bars loaded | max possible pctile | Elevated (>.67) possible? | Crisis-by-VIX (≥.90) possible? |
|---|---|---|---|
| 100 | 0.397 | no | no |
| 169 | 0.671 | barely | no |
| 227 | 0.901 | yes | barely |
| 252+ | 1.000 | yes | yes |

With a 1-year daily chart, the first ~8–11 months of history can **never** print Elevated or Crisis-by-VIX regardless of what VIX did (backwardation crisis still works). The formula itself is correct once the window is full — this is a data-availability requirement with no guard.

**Fix:** load **2+ years** of daily history, and add a warm-up mask/warning:
```
def pctileReady = !IsNaN(vixRaw[vixPercentileLength]);
AddLabel(showLabels and !pctileReady,
    "VIX percentile warming up - load 252+ daily bars", Color.RED);
```

---

## MEDIUM — decisions / conditions of use

### M1. Study 7: √252 vs √365 — rails differ by ~20%

`emPts = dayOpen * (VIX1D/100) * Sqrt(1/252)`. At SPX 6200 / VIX1D 15: EM = **58.6 pts** with 252 vs **48.7 pts** with 365 (ratio 1.204).

Cboe's own expected-move guidance for VIX-family indices divides by √365 (calendar annualization). However, the VIX1D methodology specifically uses **business time** (business years/minutes) rather than the standard VIX's calendar time — which makes √252 defensible *for VIX1D specifically*, and it matches the trader "rule of 16." If you set `volSymbol = VXN` for QQQ, VXN uses the standard calendar-time methodology, so √365 is the more consistent choice there.

**Recommendation:** keep 252 for VIX1D if you like the rule-of-16 fence (know it's the *wider* fence — fewer "outside the EM" signals, more conservative for premium selling), but switch the input to 365 when using VXN. Worth a comment in the code either way. Two related behavior notes: VIX1D doesn't print until ~9:32 ET (rails self-heal on the first real print — code handles it), and Cboe freezes VIX1D at its 3:00 PM value, so the locked morning anchor is the right design.

### M2. Study 1: daily-chart guard passes weekly/monthly

`GetAggregationPeriod() >= AggregationPeriod.DAY` shows no warning on WEEK/MONTH charts where windows would be 200 *weeks*, etc. In practice `close(spy, period=DAY)` on a weekly chart throws TOS's "secondary period" error, so it fails loudly rather than silently — but change the guard to `== AggregationPeriod.DAY` so the label logic matches reality.

### M3. Study 5: MarketCap default weights look stale

Defaults (AAPL 20.1 / MSFT 12.7 / NVDA 22.5 / AMZN 11.8 / GOOGL 19.7 / META 6.6 / TSLA 6.6) sum to exactly 100.0 ✅, but GOOGL at +7 pts over MSFT doesn't match any recent cap ranking — treat them as placeholders and refresh from current caps before using MarketCap mode. Default Equal mode is unaffected.

### M4. Studies 3/4: the RTH-only requirement is real — here's the mechanism

On an extended-hours chart, `tFill` forward-fills a flat value overnight; those flat bars sit inside the 50-bar `Average`/`StDev` window at the next open, compressing σ and **inflating |z| for roughly the first `normLength` bars of each session**. Composite plotting correctly goes blank overnight (raw NaN gates it), but the morning z-scores are hot. Keep these on RTH-only charts as documented.

Also informational: averaging correlated z-scores gives a composite with σ ≤ 1 (≈0.58 if components were uncorrelated; near 1 for these highly-correlated breadth series) — so the ±2σ extreme dots are slightly *conservative*, never over-eager.

### M5. Study 9: timezone and half-day edges

`SecondsFromTime(0930)` etc. use the **chart display timezone** — the study assumes your ToS is set to Eastern. If your ToS timezone is CT/MT/PT, every session boundary shifts. Half days: `isRTH` stays true until 16:00, so on 13:00-close days the ON capture misses the 13:00–16:00 post-market range. Both are edge cases, not daily-driver problems. (Premarket intentionally counts in both ON and PM ranges — matches the "full Globex" comment.)

---

## LOW / cosmetic

- **Study 8:** on an ETH chart, `GetDay()` rolls at the first bar of the calendar day (4:00 AM for equities), so VWAP anchors from premarket, not 9:30 — use an RTH-only chart for classic session VWAP. WEEK mode resets when `GetWeek()` rolls at the year boundary (possible mid-week reset around Jan 1). `def cap = GetAggregationPeriod();` is dead code — delete.
- **Study 1:** `if IsNaN(regime[1])`/`IsNaN(volElevated[1])` branches inside `CompoundValue` can never fire (seed guarantees non-NaN) — harmless dead code. Early-history HYG/LQD gaps set `hygLqd = 0`, polluting the 50d credit MA — label-only impact.
- **Study 5:** count label renders "5.00/7.00 up" (no integer NumberFormat exists in thinkScript — known constraint; harmless).
- **Study 2:** on a flat bar the plot colors GRAY but the label falls to the Dim color — trivial inconsistency.
- **Unicode:** the `.ts` files use ▲/▼/σ in label strings; ToS renders these fine, but some editors mangle them on copy-paste — the handoff's ASCII versions are the safe transport, as already documented.

---

## Verified clean (explicitly checked, no action needed)

- **Zero case-insensitive identifier collisions** in any study (def/plot/input, including script-block locals in MAG7 — `sym`/`c`/`f`/`ok` are properly scoped per script block).
- **All NumberFormat constants valid** (only TWO_DECIMAL_PLACES used).
- **All fold windows exact:** ER denominator = 10 terms (`spy[0]−spy[1]` … `spy[9]−spy[10]`); VIX percentile = 252 prior bars excluding current; realized vol = 21 bars including current, annualized √252 ✓.
- **KAMA smoothing-constant formula** `(er·(fastSC−slowSC)+slowSC)²` correct; ER verified numerically (pure trend → 1.000, pure noise → ~0.10).
- **Hysteresis** (enter .67 + floor 19 / hold .50 + floor 17; crisis immediate, exit needs 3-bar confirm) replayed — no flip-flop path; the VIX-18-in-contango false-crisis case correctly reads NOT crisis in v10.1.
- **VWAP variance identity** E[x²]−E[x]² ≡ volume-weighted variance verified numerically to machine precision; `Max(variance, 0)` correctly guards FP negatives.
- **Sector Momentum v4:** all 6 clone blocks internally consistent (raw/fill/src/spread/base/osc/dir/lbl/plot/label all reference their own index); `basketAvg` includes exactly s1–s6; no future-bar prints (isData gating verified).
- **MAG7:** z/ok/d wiring correct for all 8 names; zsum/wsum weight-z pairs matched 1–7 + conditional 8th; tickRaw/nUp/nTot all 8 terms; weights sum 100.0.
- **NASDAQ vs S&P TICK:** engines byte-equivalent except symbols, input names, and label text (verified by diff).
- **Study 6:** alert operator precedence correct (`crosses` binds tighter than `and`); level plots intentionally ungated (horizontal input levels should extend into expansion); 0-hides-line logic sound.
- **Study 9:** the seven unseeded recursive defs (`pdH`…`pmL`) are the *intentional* masked pattern — every plot gated by its `have*` flag, so no phantom-0 lines; `dHi[1]`-at-rollover idiom correctly captures the full prior daily bar; plot names all differ from def names.
- **Symbols:** `$TICK/Q` (with `$TICKQ` fallback already noted in your file comments), `$UVOL/Q`, `$DVOL/Q`, `$TIKSP`, `$TIKND` all consistent with TOS conventions per community documentation. If a component label ever fails to appear, the per-component `ok` gating means the composite just reweights — by design.

---

## Recommended patch list (priority order)

1. **Study 1:** `def kama = CompoundValue(1, kama[1] + sc * (spy - kama[1]), spy);`
2. **Study 1:** add the percentile warm-up warning label (H2) and always load 2+ years of daily history.
3. **Study 1:** guard `== AggregationPeriod.DAY` instead of `>=`.
4. **Study 7:** decide 252 vs 365 per symbol (252 fine for VIX1D rule-of-16; use 365 with VXN); add a comment documenting the choice.
5. **Study 5:** refresh MarketCap weights (or ignore — Equal is default).
6. **Study 8:** delete dead `def cap` line.

None of the findings change today's live readings on your standard setups (daily chart with 2y history for #1, RTH intraday charts for #3/4/5, ET timezone for #9) — they matter for chart-history accuracy, backtests, and non-default configurations.
