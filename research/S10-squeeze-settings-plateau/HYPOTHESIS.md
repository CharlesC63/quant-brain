# S10 — Are the Squeeze Ultra settings the best they can be? The parameter surface of the daily fire against the one outcome the squeeze measures: volatility expansion
Status: **PRE-REGISTERED** · Registered: 2026-09-06 (before any outcome was computed) · Owner: operator · Trial budget: **2 (one per block, the whole surface reported as one trial)** · Family: **squeeze-state (surface-compression), S1's 2 at registration** (the operator may rule it into the squeeze-fire family instead — DG-9) · Queue position: the Simpler track, after S9 (MASTERPLAN T13)

## 0. Why this study exists
The operator asked (2026-09-06) whether the squeeze settings are the best they can be. On the thinkorswim chart they cannot be changed: `indicators/squeeze-ultra.md` §2 hard-wires the length (21 daily, 13 intraday), the 2.0σ Bollinger multiplier and the three Keltner factors, "no user control over lengths or multipliers". With a port they can be varied, and the textbook says how a parameter surface is read: as a **plateau, never a peak** — "a big, round, gradually declining hilltop" eroding 5–10% per step; a spike with collapsing neighbours is rejected; the batch's mean minus one SD must be positive; and a grid is one trial only if it is reported whole, because a selected cell makes the count the number of clusters on the grid [`docs/TEXTBOOK_DOCTRINE.md` §2e: P p.88–89, 93, 112–113, 152–154; M p.120; R2 p.317–318].

The outcome is chosen by what the record says the squeeze is. It is not a direction signal on daily bars (S1b-v2: the fire equals the any-day control at every tier and red-dot count) and it is not a premium trigger (S4 row 4a on spec bands, +0.03 SD). What compression plausibly times is **the release of volatility**, and S1 found that even there the implied-vs-forecast leg (VRP) dominated the coil. So the surface is scored on expansion relative to the universe, and direction is reported across it only as a check that it stays at the control rate everywhere.

**Scope.** Daily bars. The L = 13 intraday indicator is a different object and is not on this surface; the operator's TrendSpider exploration and S5 own it.

## 1. Claim
On the Squeeze Ultra parameter surface — length L, Bollinger multiplier n_BB, and the outer Keltner factor k_out that defines "in squeeze" — the taught daily cell (21, 2.0, 2.0) lies on the plateau of the fire's volatility-expansion effect: its neighbourhood-smoothed score is within the plateau tolerance of the surface maximum, and no other cell's smoothed score exceeds it by a margin whose clustered CI excludes zero. Equivalently: the settings are as good as any on the surface for the only outcome the squeeze measures.

## 2. Event definition — the fire, parametrized; implements `squeeze-ultra.md` §3 with (L, n_BB, k_out) in place of (21, 2.0, 2.0)
For each cell: `BB_up = EMA_L(close) + n_BB·σ_L(close)` (population σ, as S1b-v2); `shift = EMA_L(TR)`; `KC_up(k) = SMA_L(close) + k·shift` with the tier ladder scaled to the cell, k ∈ {0.5·k_out, 0.75·k_out, k_out} (the spec's 1.0 / 1.5 / 2.0 at k_out = 2.0); tier and in-squeeze as the spec; **fire** = tier → 0 after ≥ 3 in-squeeze bars; direction = histogram sign with the histogram at length L. Universe, earnings exclusion, 20-bar lockout, next-open entry: S1b-v2 §2.
**Grid (45 cells, the parameters under study and nothing else):** L ∈ {13, 17, 21, 25, 34}; n_BB ∈ {1.5, 2.0, 2.5}; k_out ∈ {1.5, 2.0, 2.5}. Coarse by design: Pardo's step is the step at which neighbours are informative, and finer scans around a winner are forbidden.

## 3. Features frozen at the fire
None are fitted. Recorded per fire for the splits: `tier_max`, `sqz_len_at_fire`, `iv_pctile_1y` (prior − for expansion), year, and the S2 gamma label sign.

## 4. Outcomes — per cell
(a) **Expansion score:** log( forward 10-bar realized vol ÷ `atm_iv_30d` at the fire ) minus the same-day universe median of that log ratio (S1's outcome (a), detrended for VRP); the cell's score is the median over its fires, with day-, week- and month-clustered CIs. (b) |10-day close-to-close return| ÷ expected move (`atm_iv_30d`·√(10/252)), detrended the same way. (c) **Direction, reported not claimed:** P(+1.5 ATR₁₄ before −1.0 ATR₁₄, 10 bars) in the histogram direction against the any-day control 0.352 / 0.349. (d) Event rate per cell: fires per name-year — the taught cell must reproduce S1b-v2's **6.72** and **119,749** fires exactly (§9).

## 5. Plateau reading and hurdle
**Smoothing (f):** each cell's score is replaced by the mean of itself and its ±1 neighbours along each axis, averaged over the three axes (edge cells use the neighbours that exist). **Surface exists** ⇔ batch mean − 1 SD of the raw scores > 0 (≈ 67% of cells positive) [P p.112–113]. **Spike** ⇔ a cell whose ±1 neighbours on any axis fall by > 10% of its own score; spikes are never candidates. **On the plateau** ⇔ the taught cell's smoothed score ≥ 0.9 × the maximum smoothed score, *and* the clustered 95% CI of (max − taught) includes zero under all three units.

**Survive** ⇔ the surface exists and the taught cell is on the plateau. Three readings are pre-stated: (i) the surface does not exist → no setting makes the daily squeeze predict expansion beyond VRP; S1's finding generalizes to the whole surface, and the setting question is moot. (ii) the surface exists and the taught cell is on the plateau → the settings are as good as any; nothing to change. (iii) the surface exists and a different plateau beats the taught cell with a CI excluding zero → **reported, not adopted**: moving to it is a fitted parameter with a shelf life, registered separately with a walk-forward re-fit cadence (template (e); P p.124; A2 p.198–199, 219), and charged as K = ONC clusters of the 45 outcome vectors at that time.

**Trial accounting.** One trial per block, the surface reported whole; no cell is selected on either block. Family: squeeze-state (surface-compression) — S1's 2 trials + 2 here = 4 (if the operator rules it into the squeeze-fire family, N is 26 + 2 and the DSR is computed there). **Reachability (j):** at N = 4, E[max] ≈ 1.05 trial-SDs → MinBTL ≈ 1.1 years at SR 1; both blocks clear it. There is no Sharpe here; the deflation applies to the (max − taught) contrast.

## 6. Data & code
S1 panel (`5093886e8c141c09` local; bars, `atm_iv_30d`, `iv_pctile_1y`), the S2 v2 label. **No extraction, no vendor call, no purchase.** Code: `code/s10_surface.py` — the S1b-v2 tier classifier imported from `research/S1b-v2-squeeze-fire-taught/code/s1b2_fire.py` and parametrized, never re-derived (the CONFORMANCE pass rule); `test-spec`, `event-rates`, `truncate-test`, `surface --block`. Hashes into `.meta.json` and the ledger row. Runtime: the 3.11 venv.

## 7. What would kill it
1. The surface does not exist (batch mean − 1 SD ≤ 0) → reading (i), CEMETERY with the count.
2. The expansion effect lives only in 2020, or only at L = 13 — the latter is the intraday indicator's object leaking into daily bars, not a daily setting.
3. Every cell above the taught one is a spike.
4. The event rate at the taught cell does not reproduce 119,749 / 6.72 → the run halts (not a trial) until the classifier is shown to be S1b-v2's.
5. Direction anywhere on the surface ≥ 0.45 P(target first) would be a surprise worth its own registration; it is not a claim here and cannot pass here.

## 8. Blocks and holdout
Train 2016-07 → 2021-12; validation 2022-01 → 2024-12 (20-bar embargo) as a pre-registered confirmation of the reading, nothing selected; holdout 2025-01 → 2026-06 unopened, opened once by the operator with a ledger row.

## 9. Item (o) — spec conformance and event rate before any outcome
(1) Spec: `squeeze-ultra.md` §3; the classifier is S1b-v2's, imported. (2) `code/s10_surface.py test-spec`: at (21, 2.0, 2.0) the tiers, fires and histogram must equal S1b-v2's on a synthetic panel and on 100 sampled tickers of the real one; a negative case — a red → black downgrade is not a fire at any cell; the tier ladder scales with k_out (nesting preserved). (3) **Event-rate gate:** the taught cell reproduces **119,749 fires** on the panel exactly; every cell's fires per name-year are printed before any outcome, so a cell that fires 20× more often than the taught one is read as a different event (the audit's F01 lesson) and is labelled so in RESULTS. (4) Chart conformance is inherited from S1b-v2 at the taught cell; no other cell has a chart.

## 10. Checklist (a)–(o)
**(a)** detrended by the same-day universe median; the universe and the taught cell are the benchmarks. **(b)** one ledger row per block; family count stated. **(c)** the single contrast (max − taught) is the headline; every cell's CI is reported so nothing is selected. **(d)** nothing fitted; no folds. **(e)** none here; a move to a new plateau is a separately registered WFA. **(f)** §5 — the plateau rule is the study. **(g)** ≥ 30 fires per cell per year by construction at every cell (the taught cell has 6.72 per name-year over 1,975 names); ≥ 5 years with a bull, a bear and a sideways market inside train. **(h)** the contrast's null is the clustered bootstrap; no best-of-batch claim is made. **(i)** three clustered CIs side by side. **(j)** §5. **(k)** next-open entry; the outcome is a vol ratio, so costs do not enter (stated). **(l)** truncation test at the taught cell and at two random cells. **(m)** three parameters, the axes. **(n)** not a trade; no exit. **(o)** §9.
