"""S10 — the Squeeze Ultra fire, parametrized over the 45-cell surface (L, n_BB, k_out).
Pre-registration: ../HYPOTHESIS.md (2026-09-06). Event: HYPOTHESIS s2 = indicators/squeeze-ultra.md s3 with (L, n_BB, k_out)
in place of (21, 2.0, 2.0); tier ladder k in {0.5, 0.75, 1.0} x k_out.

THE CLASSIFIER IS S1b-v2's, IMPORTED — research/S1b-v2-squeeze-fire-taught/code/s1b2_fire.py — never re-derived.
Every cell is computed by setting that module's constants (L, KC_K, BB_N) for the duration of the call and running its
per_ticker(); the constants are restored afterwards (try/finally). BB_N was exposed as a module constant on 2026-09-06
(identical default 2.0; s1b2_fire.py sha256[:16] 19f8396a08364b30 -> 7824af378755e1b0; its own test-spec passes).
The taught cell (21, 2.0, 2.0) is therefore S1b-v2's event bit for bit (test-spec + event-rates gate, HYPOTHESIS s9).

    python s10_surface.py test-spec
    python s10_surface.py event-rates --panel P --rank R --cells taught|all [--sample N] [--out CSV]
    python s10_surface.py truncate-test --panel P --rank R [--events E]
    python s10_surface.py surface --block train|valid --panel P --rank R --i-have-a-ledger-row [--out-dir D]

FEATURES ONLY outside `surface`: test-spec, event-rates and truncate-test read no outcome column, compute no forward
return, and keep only same-day feature columns of per_ticker()'s output (FEAT below; per_ticker itself also fills
S1b-v2's own forward-outcome columns, which are dropped on return here and never read). Every feature on a
(ticker, trade_date) row uses rows with trade_date <= that date (EMA/SMA/rolling on ascending dates). No weekly
feature is used in S10 (HYPOTHESIS s3 lists tier_max, sqz_len_at_fire, iv_pctile_1y, year, S2 gamma sign).
`surface` is the outcome stage (HYPOTHESIS s4-5); it refuses to run without --i-have-a-ledger-row and never on holdout.

AMBIGUITY (minimal choices where the spec/hypothesis is silent; nothing fitted):
 1. The tier ladder at a cell is KC_K = (0.5*k_out, 0.75*k_out, 1.0*k_out) in float; at k_out = 2.0 this is exactly
    (1.0, 1.5, 2.0). The Keltner/Bollinger/histogram lengths all equal the cell's L (spec s3 uses one L).
 2. The warm-up rule is per_ticker's: tier = -1 wherever any band is NaN (first L-1 bars), never an event. Exposure
    for "fires per name-year" = defined bars (tier >= 0) / 252, as S1b-v2's `rates` — so the exposure differs by a few
    bars per name across L.
 3. "Fires" in the event-rate gate = every fire row on the panel, before universe / earnings / lockout filters —
    that is how S1b-v2's 119,749 (meta.json fires_total) is counted. Universe-filtered, pre-lockout counts are
    printed beside it (fires_univ: in_universe & ~ern_excl & dir != 0).
 4. Outcome (a) [surface only]: forward 10-bar realized vol = sample std (ddof=1) of the 10 close-to-close log
    returns t+1..t+10, annualized by sqrt(252) — S1's `fwd_rv10` convention (research/S1-surface-compression/code/
    s1_pipeline.py); the ratio is over atm_iv_30d at the fire bar; the log ratio is detrended by the same-day median
    over in-universe rows. Outcome (b): |log(close[t+10]/close[t])| / (atm_iv_30d*sqrt(10/252)) — S1's `absret_em`,
    detrended the same way. Outcome (c) is S1b-v2's own triple-barrier column from per_ticker (next-open entry,
    +1.5/-1.0 ATR14, 10 bars), not re-derived.
 5. Cell score = median over its (lockout-applied) fires; "raw score" for the batch mean - 1 SD is that median.
    Smoothing: for each axis, mean of the cell and its existing +-1 neighbours on that axis; the three axis means are
    averaged. Spike: on any axis, BOTH existing neighbours' raw scores are below score*(1-0.10) when score > 0 (a
    cell at score <= 0 cannot be a spike; an edge cell uses its one neighbour).
 6. The (max - taught) contrast CI is a PAIRED cluster bootstrap: clusters (entry-date / ISO-week / month) drawn
    with replacement from the union of both cells' clusters; the same draw feeds both medians. 1000 draws, seed 7.
 7. Valid-block embargo: fires on the first 20 trading days of the valid block are dropped (train outcomes reach into
    them). Train is used as registered, 2016-07-01..2021-12-31; the 20-bar lockout is S1b-v2's `lockout`.
 8. Direction (c) uses fires with dir != 0 only (histogram exactly 0 -> no direction), as S1b-v2's F1 arm.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from contextlib import contextmanager
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
S1B2_DIR = HERE.parents[1] / "S1b-v2-squeeze-fire-taught" / "code"
sys.path.insert(0, str(S1B2_DIR))
import s1b2_fire as s1b2  # noqa: E402  — the classifier, imported, never re-derived

TAUGHT = (21, 2.0, 2.0)
GRID_L = (13, 17, 21, 25, 34)
GRID_NBB = (1.5, 2.0, 2.5)
GRID_KOUT = (1.5, 2.0, 2.5)
CELLS = [(L, n, k) for L in GRID_L for n in GRID_NBB for k in GRID_KOUT]
LADDER = (0.5, 0.75, 1.0)
TAUGHT_FIRES, TAUGHT_RATE = 119_749, 6.72       # HYPOTHESIS s4(d)/s9: the event-rate gate
EMBARGO = 20
PLATEAU_TOL, SPIKE_DROP = 0.90, 0.10            # HYPOTHESIS s5
S1B2_DEFAULTS = (21, (1.0, 1.5, 2.0), 2.0)
# same-day feature columns of per_ticker()'s output — the ONLY columns taken from it outside `surface`
FEAT = ["ticker", "trade_date", "open", "close", "atr14", "tier", "sqz_len", "fire", "downgrade_rb", "sqz_len_at_fire",
        "tier_from", "tier_max", "n_red", "ideal_in_run", "mom", "mom_atr", "stack_bull", "stack_bear", "dvol21", "hv_ratio",
        "atm_iv_30d", "iv_pctile_1y", "term_slope_30_90", "implied_event_move", "event_kink_days"]
NEED = ["ticker", "trade_date", "open", "high", "low", "close", "volume", "hv_20d", "hv_60d", "atm_iv_30d",
        "iv_pctile_1y", "term_slope_30_90", "implied_event_move", "event_kink_days"]   # = s1b2.build's `need`
NONNUM = ["ticker", "trade_date", "fire", "downgrade_rb", "ideal_in_run", "stack_bull", "stack_bear", "tier"]


def ladder(k_out: float) -> tuple:
    return tuple(float(m * k_out) for m in LADDER)


@contextmanager
def cell_constants(L: int, n_bb: float, k_out: float):
    """Set S1b-v2's module constants for one cell; always restore them."""
    saved = (s1b2.L, s1b2.KC_K, s1b2.BB_N)
    s1b2.L, s1b2.KC_K, s1b2.BB_N = int(L), ladder(k_out), float(n_bb)
    try:
        yield
    finally:
        s1b2.L, s1b2.KC_K, s1b2.BB_N = saved


def cell_per_ticker(g: pd.DataFrame, cell: tuple, extra: tuple = ()) -> pd.DataFrame:
    """S1b-v2's per_ticker at one cell, restricted to feature columns (+ `extra`, used only by `surface`)."""
    with cell_constants(*cell):
        r = s1b2.per_ticker(g)
    return r[FEAT + list(extra)]


def load_panel(panel_path: Path, rank_path: Path, sample: int = 0, seed: int = 7, end_cut: int = 0):
    """Exactly s1b2.build's input handling: columns, optional ticker sample (seed 7), optional end truncation, top-1500 rank."""
    panel = pd.read_parquet(panel_path, columns=NEED)
    panel["trade_date"] = pd.to_datetime(panel["trade_date"])
    if sample:
        rng = np.random.default_rng(seed)
        keep_t = rng.choice(np.sort(panel["ticker"].unique()), size=sample, replace=False)
        panel = panel[panel["ticker"].isin(keep_t)]
    if end_cut:
        days = np.sort(panel["trade_date"].unique())
        panel = panel[panel["trade_date"] <= days[-end_cut - 1]]
    top = set(pd.read_parquet(rank_path).sort_values("n_rows", ascending=False)["ticker"].head(s1b2.UNIV_TOP))
    return panel, top


def build_cell(panel: pd.DataFrame, cell: tuple, top: set, extra: tuple = (), verbose: bool = False) -> pd.DataFrame:
    """The event table at one cell: per_ticker per name, then s1b2.build's universe / earnings / direction columns."""
    parts = []
    for i, (_, g) in enumerate(panel.groupby("ticker", sort=False)):
        f = cell_per_ticker(g, cell, extra)
        num = f.columns.difference(NONNUM)
        f[num] = f[num].astype("float32")
        parts.append(f)
        if verbose and i % 250 == 0:
            print("  tickers done:", i, flush=True)
    df = pd.concat(parts, ignore_index=True)
    df["in_universe"] = (df["close"] >= s1b2.MIN_CLOSE) & (df["dvol21"] >= s1b2.MIN_DVOL) & df["ticker"].isin(top)
    df["ern_excl"] = (df["event_kink_days"].fillna(999) <= (s1b2.TB_H + 5)) & (df["implied_event_move"].fillna(0) >= 0.03)
    df["dir"] = np.sign(df["mom"]).astype("float32")
    return df


def cell_rate_row(df: pd.DataFrame, cell: tuple) -> dict:
    """Pre-outcome event statistics of one cell (HYPOTHESIS s9(3)); same-day quantities only."""
    defined = df["tier"] >= 0
    ny = float(defined.sum()) / 252.0
    f = df["fire"]
    fu = f & df["in_universe"] & ~df["ern_excl"] & (df["dir"] != 0)
    return {"L": cell[0], "n_bb": cell[1], "k_out": cell[2], "fires": int(f.sum()), "name_years": round(ny, 1),
            "fires_per_ny": round(f.sum() / ny, 3) if ny else np.nan, "fires_univ": int(fu.sum()),
            "downgrades_rb": int(df["downgrade_rb"].sum()),
            "share_in_sqz": round(float((df.loc[defined, "tier"] >= 1).mean()), 4),
            "share_tier3": round(float((df.loc[defined, "tier"] == 3).mean()), 4),
            "med_sqz_len_at_fire": float(df.loc[f, "sqz_len_at_fire"].median()) if f.any() else np.nan,
            "from_black_share": round(float((df.loc[f, "tier_max"] == 1).mean()), 3) if f.any() else np.nan}


# ----------------------------------------------------------------------------------------------------------------------
def event_rates(panel_path: Path, rank_path: Path, cells: str, sample: int, seed: int, out: Path | None) -> None:
    t0 = time.time()
    panel, top = load_panel(panel_path, rank_path, sample=sample, seed=seed)
    print(f"panel rows={len(panel):,} tickers={panel['ticker'].nunique()} sample={sample or 'full'} seed={seed}  [{time.time()-t0:.0f}s]")
    grid = [TAUGHT] if cells == "taught" else CELLS
    rows = []
    for cell in grid:
        t1 = time.time()
        df = build_cell(panel, cell, top, verbose=(cells == "taught"))
        row = cell_rate_row(df, cell); row["secs"] = round(time.time() - t1, 1); rows.append(row)
        print(f"  cell L={cell[0]:>2} n_bb={cell[1]:.1f} k_out={cell[2]:.1f}: fires={row['fires']:>8,}  {row['fires_per_ny']:.3f}/name-year  "
              f"univ={row['fires_univ']:>7,}  in_sqz={row['share_in_sqz']:.3f}  [{row['secs']}s]", flush=True)
        if cell == TAUGHT and not sample:
            ok = row["fires"] == TAUGHT_FIRES
            print(f"EVENT-RATE GATE (HYPOTHESIS s9): taught cell fires={row['fires']:,} vs S1b-v2 {TAUGHT_FIRES:,} -> {'PASS' if ok else 'FAIL — HALT'}; "
                  f"{row['fires_per_ny']:.2f} per name-year vs {TAUGHT_RATE}")
        del df
    res = pd.DataFrame(rows)
    t_row = res[(res["L"] == TAUGHT[0]) & (res["n_bb"] == TAUGHT[1]) & (res["k_out"] == TAUGHT[2])]
    if len(t_row):
        res["ratio_to_taught"] = (res["fires_per_ny"] / float(t_row["fires_per_ny"].iloc[0])).round(3)
    pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)
    print(res.to_string(index=False))
    if out:
        res.to_csv(out, index=False); print("written", out)
    print(f"event-rates done in {time.time()-t0:.0f}s")


# ----------------------------------------------------------------------------------------------------------------------
def truncate_test(panel_path: Path, rank_path: Path, events_path: Path | None, sample: int = 100, cut: int = 60, seed: int = 7) -> None:
    """Template (l): the taught cell on `sample` names, rebuilt with the last `cut` trading days of input dropped; surviving
    rows must be identical (fire, tier, sqz_len, mom). Also cross-checks the full build against S1b-v2's stored event
    table on those names (feature columns only) — HYPOTHESIS s9(2) 'on 100 sampled tickers of the real one'."""
    t0 = time.time()
    full_p, top = load_panel(panel_path, rank_path, sample=sample, seed=seed)
    cut_p, _ = load_panel(panel_path, rank_path, sample=sample, seed=seed, end_cut=cut)
    a = build_cell(full_p, TAUGHT, top); b = build_cell(cut_p, TAUGHT, top)
    cols = ["ticker", "trade_date", "fire", "tier", "sqz_len", "mom"]
    a = a[a["trade_date"] <= b["trade_date"].max()]
    m = a[cols].merge(b[cols], on=["ticker", "trade_date"], suffixes=("_full", "_cut"))
    bad = m[(m["fire_full"] != m["fire_cut"]) | (m["tier_full"] != m["tier_cut"]) | (m["sqz_len_full"] != m["sqz_len_cut"])
            | ((m["mom_full"] - m["mom_cut"]).abs() > 1e-6 * (1 + m["mom_full"].abs()))]
    print(f"truncate-test: {len(m):,} overlapping bars on {m['ticker'].nunique()} tickers, cut={cut} days, full rows={len(a):,} cut rows={len(b):,}; "
          f"fires full={int(a['fire'].sum()):,} cut={int(b['fire'].sum()):,}; mismatches={len(bad)} -> {'PASS' if len(bad)==0 else 'FAIL'}")
    if len(bad):
        print(bad.head(20).to_string())
    if events_path is not None and events_path.exists():
        e = pd.read_parquet(events_path, columns=["ticker", "trade_date", "fire", "tier", "sqz_len", "mom"])   # feature columns only
        e["trade_date"] = pd.to_datetime(e["trade_date"])
        e = e[e["ticker"].isin(a["ticker"].unique())]
        a2 = build_cell(full_p, TAUGHT, top)[cols]
        mm = a2.merge(e, on=["ticker", "trade_date"], suffixes=("_s10", "_s1b2"))
        bad2 = mm[(mm["fire_s10"] != mm["fire_s1b2"]) | (mm["tier_s10"] != mm["tier_s1b2"]) | (mm["sqz_len_s10"] != mm["sqz_len_s1b2"])
                  | ((mm["mom_s10"] - mm["mom_s1b2"]).abs() > 1e-4 * (1 + mm["mom_s10"].abs()))]
        print(f"taught-cell vs S1b-v2 stored events on {mm['ticker'].nunique()} sampled tickers: {len(mm):,} rows, fires s10={int(mm['fire_s10'].sum()):,} "
              f"s1b2={int(mm['fire_s1b2'].sum()):,}, mismatches={len(bad2)} -> {'PASS' if len(bad2)==0 else 'FAIL'}")
        if len(bad2):
            print(bad2.head(20).to_string())
    print(f"truncate-test done in {time.time()-t0:.0f}s")


# ----------------------------------------------------------------------------------------------------------------------
def _synthetic(seed: int, n: int = 1000, period: int = 60) -> pd.DataFrame:
    """S1b-v2's test-spec generator (regime-switching vol so the bands cross every tier boundary), longer and seeded."""
    rng = np.random.default_rng(seed)
    vol = np.where((np.arange(n) // period) % 2 == 0, 0.002, 0.03)
    drift = rng.normal(0, 0.0005)
    c = 100 * np.exp(np.cumsum(rng.normal(drift, vol)))
    return pd.DataFrame({"ticker": f"SYN{seed}", "trade_date": pd.date_range("2019-01-01", periods=n, freq="B"), "open": c,
                         "high": c * (1 + vol), "low": c * (1 - vol), "close": c, "volume": 1e6, "hv_20d": 0.2, "hv_60d": 0.2,
                         "atm_iv_30d": 0.2, "iv_pctile_1y": 0.5, "term_slope_30_90": 0.0, "implied_event_move": 0.0, "event_kink_days": 999.0})


def _independent_tier(g: pd.DataFrame, cell: tuple, kc: tuple | None = None) -> tuple[pd.Series, dict]:
    """The spec s3 tier table written out once more, for the assertion only (the module never uses this)."""
    L, n_bb, k_out = cell
    kc = ladder(k_out) if kc is None else kc
    c = g["close"]; ema = c.ewm(span=L, adjust=False).mean(); bb = ema + n_bb * c.rolling(L).std(ddof=0)
    pc = c.shift(1); tr = pd.concat([g["high"] - g["low"], (g["high"] - pc).abs(), (g["low"] - pc).abs()], axis=1).max(axis=1)
    sh = tr.ewm(span=L, adjust=False).mean(); sma = c.rolling(L).mean()
    d = {k: bb - (sma + k * sh) for k in kc}
    tier = pd.Series(np.select([d[kc[0]] <= 0, d[kc[1]] <= 0, d[kc[2]] <= 0], [3, 2, 1], default=0), index=g.index)
    tier[bb.isna() | sh.isna() | sma.isna()] = -1
    return tier, d


def test_spec() -> None:
    fails = 0

    def check(name: str, cond: bool, detail: str = "") -> None:
        nonlocal fails
        fails += (not cond)
        print(f"{'PASS' if cond else 'FAIL'}  {name}" + (f"  [{detail}]" if detail else ""))

    syn = [_synthetic(s) for s in range(8)]
    # --- 1. the taught cell IS S1b-v2 (positive) ; a different cell is NOT (negative: the comparison discriminates)
    same = diff13 = 0; n_bars = 0
    for g in syn:
        ref = s1b2.per_ticker(g)                       # pristine constants
        mine = cell_per_ticker(g, TAUGHT)
        n_bars += len(g)
        eq = ((ref["tier"] == mine["tier"]).all() and (ref["fire"] == mine["fire"]).all() and (ref["sqz_len"] == mine["sqz_len"]).all()
              and np.allclose(ref["mom"].fillna(0), mine["mom"].fillna(0)) and (ref["downgrade_rb"] == mine["downgrade_rb"]).all()
              and ref["tier_max"].fillna(-9).equals(mine["tier_max"].fillna(-9)) and ref["sqz_len_at_fire"].fillna(-9).equals(mine["sqz_len_at_fire"].fillna(-9)))
        same += eq
        other = cell_per_ticker(g, (13, 1.5, 1.5))
        diff13 += int((other["tier"] != ref["tier"]).sum())
    check("taught cell (21,2.0,2.0) tiers/fires/sqz_len/mom/tier_max equal s1b2_fire.per_ticker", same == len(syn), f"{same}/{len(syn)} synthetic names, {n_bars} bars")
    check("NEGATIVE: cell (13,1.5,1.5) tiers differ from S1b-v2's on some bars", diff13 > 0, f"{diff13} differing bars")
    check("s1b2_fire constants restored after every cell call", (s1b2.L, s1b2.KC_K, s1b2.BB_N) == S1B2_DEFAULTS, f"{(s1b2.L, s1b2.KC_K, s1b2.BB_N)}")

    # --- 2. red->black downgrade is never a fire, at every cell; fires need >=3 in-squeeze bars from tier>=1 to tier 0
    n_rb = n_rb_fire = n_naive = n_short = n_short_fire = n_fire = n_bad_fire = 0
    for cell in CELLS:
        for g in syn:
            r = cell_per_ticker(g, cell)
            pt = r["tier"].shift(1).fillna(-1); pl = r["sqz_len"].shift(1).fillna(0)
            rb = (r["tier"] == 1) & (pt >= 2)
            n_rb += int(rb.sum()); n_rb_fire += int((rb & r["fire"]).sum())
            n_naive += int((rb & (r["tier"] < pt) & (pt >= 1)).sum())          # S1b's error: "tier dropped" as an event
            short = (r["tier"] == 0) & (pt >= 1) & (pl < s1b2.MIN_SQZ)          # release after < 3 bars: must NOT fire
            n_short += int(short.sum()); n_short_fire += int((short & r["fire"]).sum())
            n_fire += int(r["fire"].sum())
            n_bad_fire += int((r["fire"] & ~((r["tier"] == 0) & (pt >= 1) & (pl >= s1b2.MIN_SQZ))).sum())
    check("red->black downgrade is not a fire at any of the 45 cells", n_rb > 0 and n_rb_fire == 0, f"{n_rb} downgrade bars, {n_rb_fire} counted as fires")
    check("NEGATIVE: the 'tier dropped' rule (S1b's error) WOULD count those downgrade bars", n_naive > 0, f"{n_naive} bars flagged by the naive rule")
    check("every fire is tier>=1 -> 0 after >= 3 in-squeeze bars (all cells)", n_fire > 0 and n_bad_fire == 0, f"{n_fire} fires, {n_bad_fire} violating")
    check("NEGATIVE: a release after < 3 in-squeeze bars is not a fire (all cells)", n_short > 0 and n_short_fire == 0, f"{n_short} short releases, {n_short_fire} fired")

    # --- 3. the tier ladder nests and scales with k_out at every cell
    n_tab = n_tab_ok = n_nest = n_nest_ok = n_zero = n_zero_ok = 0; n_unscaled_diff = {1.5: 0, 2.5: 0}
    for cell in CELLS:
        kc = ladder(cell[2])
        for g in syn:
            r = cell_per_ticker(g, cell); t_ind, d = _independent_tier(g, cell)
            ok = r["tier"] >= 0
            n_tab += 1; n_tab_ok += int((r["tier"][ok] == t_ind[ok]).all())
            t3 = r["tier"] == 3
            n_nest += 1; n_nest_ok += int((d[kc[1]][t3] <= 0).all() and (d[kc[2]][t3] <= 0).all() and ((r["tier"] >= 2) == (d[kc[1]] <= 0))[ok].all())
            outside = ok & (d[kc[2]] > 0)                                       # negative: outside the widest band -> tier 0
            n_zero += int(outside.sum()); n_zero_ok += int((r["tier"][outside] == 0).sum())
            if cell[2] != 2.0:
                t_un, _ = _independent_tier(g, cell, kc=S1B2_DEFAULTS[1])
                n_unscaled_diff[cell[2]] += int((t_un[ok] != r["tier"][ok]).sum())
    check("tier table equals spec s3 with the cell's (n_bb, 0.5/0.75/1.0 x k_out) at all 45 cells", n_tab_ok == n_tab, f"{n_tab_ok}/{n_tab} name-cells")
    check("ladder nests 3 => 2 => 1 at every k_out", n_nest_ok == n_nest, f"{n_nest_ok}/{n_nest}")
    check("NEGATIVE: a bar outside the k_out band carries tier 0", n_zero > 0 and n_zero_ok == n_zero, f"{n_zero_ok}/{n_zero} bars")
    check("NEGATIVE: at k_out=1.5 and 2.5 the UNscaled ladder (1.0,1.5,2.0) gives different tiers", all(v > 0 for v in n_unscaled_diff.values()), f"{n_unscaled_diff}")

    # --- 4. the histogram is at length L; warm-up is L-1 bars
    g = syn[0]
    m21 = cell_per_ticker(g, TAUGHT)["mom"]; m13 = cell_per_ticker(g, (13, 2.0, 2.0))["mom"]
    e13 = g["close"].ewm(span=13, adjust=False).mean(); dm = (g["high"].rolling(13).max() + g["low"].rolling(13).min()) / 2
    ind13 = s1b2._linreg_last(g["close"] - (dm + e13) / 2, 13)
    check("histogram at L=13 equals LinReg_13(close - (Donchian_13 + EMA_13)/2)", np.allclose(m13.fillna(0), ind13.fillna(0)))
    check("NEGATIVE: histogram at L=13 differs from L=21", not np.allclose(m13.fillna(0), m21.fillna(0)))
    wu = {L: int((cell_per_ticker(g, (L, 2.0, 2.0))["tier"] == -1).sum()) for L in GRID_L}
    check("warm-up: exactly L-1 undefined bars per name at every L", all(wu[L] == L - 1 for L in GRID_L), f"{wu}")
    check("NEGATIVE: bar L is defined (tier >= 0) at every L", all(cell_per_ticker(g, (L, 2.0, 2.0))["tier"].iloc[L - 1] >= 0 for L in GRID_L))
    check("NEGATIVE: ladder(2.0) is exactly S1b-v2's KC_K", ladder(2.0) == S1B2_DEFAULTS[1] and ladder(1.5) != S1B2_DEFAULTS[1], f"{ladder(2.0)} / {ladder(1.5)} / {ladder(2.5)}")
    print(f"test-spec: {'ALL PASS' if fails == 0 else f'{fails} FAIL'}  (45 cells x {len(syn)} synthetic names x 1000 bars)")
    if fails:
        sys.exit(1)


# ----------------------------------------------------------------------------------------------------------------------
# surface — the outcome stage (HYPOTHESIS s4-5). Written; refuses to run without the ledger flag. NOT RUN at authoring.
# ----------------------------------------------------------------------------------------------------------------------
def _outcomes_once(panel: pd.DataFrame) -> pd.DataFrame:
    """Per (ticker, date): S1's forward objects, cell-independent (AMBIGUITY 4). Only called from `surface`."""
    H = s1b2.TB_H
    out = []
    for _, g in panel.groupby("ticker", sort=False):
        g = g.sort_values("trade_date")
        c = g["close"]; lr = np.log(c / c.shift(1)); fwd_lr = lr.shift(-1)
        rv = fwd_lr[::-1].rolling(H, min_periods=H).std(ddof=1)[::-1] * s1b2.ANN
        ret = np.log(c.shift(-H) / c)
        out.append(pd.DataFrame({"ticker": g["ticker"].values, "trade_date": g["trade_date"].values,
                                 "o_logrv": np.log(rv / g["atm_iv_30d"]).values,
                                 "o_absem": (ret.abs() / (g["atm_iv_30d"] * np.sqrt(H / 252))).values}))
    return pd.concat(out, ignore_index=True)


def _paired_cluster_ci(a: pd.DataFrame, b: pd.DataFrame, col: str, unit: str, n_boot: int = 1000, seed: int = 7):
    def key(s):
        d = s["trade_date"]
        return {"day": d.dt.strftime("%Y-%m-%d"), "week": d.dt.strftime("%G-W%V"), "month": d.dt.strftime("%Y-%m")}[unit]
    ga = {k: v.values for k, v in a[col].groupby(key(a).values)}; gb = {k: v.values for k, v in b[col].groupby(key(b).values)}
    keys = sorted(set(ga) | set(gb)); G = len(keys)
    if G < 10:
        return (np.nan, np.nan)
    empty = np.array([], float); rng = np.random.default_rng(seed); out = np.empty(n_boot)
    for i in range(n_boot):
        pick = rng.integers(0, G, size=G)
        xa = np.concatenate([ga.get(keys[j], empty) for j in pick]); xb = np.concatenate([gb.get(keys[j], empty) for j in pick])
        out[i] = np.nanmedian(xa) - np.nanmedian(xb)
    return (float(np.percentile(out, 2.5)), float(np.percentile(out, 97.5)))


def _smooth_and_spikes(raw: dict) -> tuple[dict, dict]:
    axes = (GRID_L, GRID_NBB, GRID_KOUT)
    sm, spike = {}, {}
    for cell in CELLS:
        ax_means, is_spike = [], False
        for ai, ax in enumerate(axes):
            i = ax.index(cell[ai]); nb = []
            for j in (i - 1, i + 1):
                if 0 <= j < len(ax):
                    c2 = list(cell); c2[ai] = ax[j]; nb.append(raw[tuple(c2)])
            ax_means.append(np.nanmean([raw[cell]] + nb))
            if raw[cell] > 0 and nb and all(v < raw[cell] * (1 - SPIKE_DROP) for v in nb):
                is_spike = True
        sm[cell] = float(np.mean(ax_means)); spike[cell] = is_spike
    return sm, spike


def surface(block: str, panel_path: Path, rank_path: Path, ledger_row: bool, out_dir: Path, gamma_path: Path | None) -> None:
    if not ledger_row:
        sys.exit("surface refused: write the S10 TRIAL_LEDGER row first (block, input and code hashes), then pass --i-have-a-ledger-row")
    if block not in ("train", "valid"):
        sys.exit("surface refused: the holdout is opened once, by the operator, with a ledger row — not by this command")
    t0 = time.time()
    d0, d1 = s1b2.BLOCKS[block]
    panel, top = load_panel(panel_path, rank_path)
    days = np.sort(panel["trade_date"].unique())
    start = pd.Timestamp(d0)
    if block == "valid":
        start = pd.Timestamp(days[days >= np.datetime64(start)][EMBARGO])          # AMBIGUITY 7
    print(f"surface block={block} window {start.date()}..{d1}  [{time.time()-t0:.0f}s]")
    oc = _outcomes_once(panel)
    gam = None
    if gamma_path is not None and gamma_path.exists():
        gg = pd.read_parquet(gamma_path, columns=["ticker", "trade_date", "regime"]); gg = gg[gg["ticker"] == "SPX_CPLX"]
        gam = gg[["trade_date", "regime"]].rename(columns={"regime": "gamma_sign"}); gam["trade_date"] = pd.to_datetime(gam["trade_date"])
    fires_by_cell, rows = {}, []
    umed = None
    for ci, cell in enumerate(CELLS):
        df = build_cell(panel, cell, top, extra=("tb",))
        df = df.merge(oc, on=["ticker", "trade_date"], how="left")
        if umed is None:                                                         # cell-independent: universe medians, same day
            u = df[df["in_universe"]]
            umed = u.groupby("trade_date")[["o_logrv", "o_absem"]].median().rename(columns={"o_logrv": "u_logrv", "o_absem": "u_absem"})
        df = df.merge(umed, left_on="trade_date", right_index=True, how="left")
        df = df[(df["trade_date"] >= start) & (df["trade_date"] <= d1)].reset_index(drop=True)
        base = df["in_universe"] & ~df["ern_excl"] & (df["dir"] != 0) & df["fire"]
        sel = s1b2.lockout(df, base)
        f = df[sel].copy()
        f["exp_a"] = f["o_logrv"] - f["u_logrv"]; f["exp_b"] = f["o_absem"] - f["u_absem"]; f["year"] = f["trade_date"].dt.year
        if gam is not None:
            f = f.merge(gam, on="trade_date", how="left")
        f["cell"] = f"{cell[0]}|{cell[1]}|{cell[2]}"
        keep = ["cell", "ticker", "trade_date", "year", "tier_max", "sqz_len_at_fire", "iv_pctile_1y", "dir", "exp_a", "exp_b", "tb"] + (["gamma_sign"] if gam is not None else [])
        fires_by_cell[cell] = f[keep]
        a = f.dropna(subset=["exp_a"]); b = f.dropna(subset=["exp_b"]); t = f.dropna(subset=["tb"])
        r = {"L": cell[0], "n_bb": cell[1], "k_out": cell[2], "n_fires": len(f), "n_names": f["ticker"].nunique(),
             "score_a": float(a["exp_a"].median()) if len(a) else np.nan, "score_b": float(b["exp_b"].median()) if len(b) else np.nan,
             "dir_p_target": float((t["tb"] > 0).mean()) if len(t) else np.nan, "dir_p_stop": float((t["tb"] < 0).mean()) if len(t) else np.nan}
        for unit in ("day", "week", "month"):
            lo, hi = s1b2.cboot(a, "exp_a", unit); r[f"a_ci_{unit}"] = f"[{lo:+.4f},{hi:+.4f}]"
        yrs = a.groupby("year")["exp_a"].median(); r["a_years_pos"] = f"{int((yrs > 0).sum())}/{len(yrs)}"
        rows.append(r)
        print(f"  [{ci+1:>2}/45] L={cell[0]:>2} n_bb={cell[1]:.1f} k_out={cell[2]:.1f} n={len(f):>6,} score_a={r['score_a']:+.4f} score_b={r['score_b']:+.4f} "
              f"dir={r['dir_p_target']:.3f}/{r['dir_p_stop']:.3f}  [{time.time()-t0:.0f}s]", flush=True)
        del df
    res = pd.DataFrame(rows)
    raw = {(r["L"], r["n_bb"], r["k_out"]): r["score_a"] for r in rows}
    sm, spike = _smooth_and_spikes(raw)
    res["smooth_a"] = [sm[(r["L"], r["n_bb"], r["k_out"])] for r in rows]
    res["spike"] = [spike[(r["L"], r["n_bb"], r["k_out"])] for r in rows]
    vals = np.array(list(raw.values()), float)
    exists = bool(np.nanmean(vals) - np.nanstd(vals, ddof=1) > 0)
    cand = {c: v for c, v in sm.items() if not spike[c]}
    best = max(cand, key=cand.get) if cand else max(sm, key=sm.get)
    on_plateau_score = sm[TAUGHT] >= PLATEAU_TOL * sm[best]
    contrast = {}
    for unit in ("day", "week", "month"):
        contrast[unit] = _paired_cluster_ci(fires_by_cell[best].dropna(subset=["exp_a"]), fires_by_cell[TAUGHT].dropna(subset=["exp_a"]), "exp_a", unit)
    ci_incl_zero = all(lo <= 0 <= hi for lo, hi in contrast.values() if not np.isnan(lo))
    reading = ("(i) surface does not exist" if not exists else "(ii) taught cell on the plateau" if (on_plateau_score and ci_incl_zero)
               else "(iii) another plateau beats the taught cell — reported, not adopted")
    summary = {"block": block, "window": [str(start.date()), d1], "batch_mean_a": float(np.nanmean(vals)), "batch_sd_a": float(np.nanstd(vals, ddof=1)),
               "surface_exists": exists, "cells_positive": int((vals > 0).sum()), "spikes": [list(c) for c in CELLS if spike[c]],
               "max_smoothed_cell": list(best), "max_smoothed": sm[best], "taught_smoothed": sm[TAUGHT], "taught_raw": raw[TAUGHT],
               "taught_ge_0.9_max": bool(on_plateau_score), "contrast_max_minus_taught_ci": contrast, "contrast_ci_includes_zero_all_units": bool(ci_incl_zero),
               "reading": reading, "panel_sha256": _sha(panel_path), "s10_code_sha256": _sha(Path(__file__)), "s1b2_code_sha256": _sha(S1B2_DIR / "s1b2_fire.py"),
               "run": str(date.today()), "secs": round(time.time() - t0)}
    out_dir.mkdir(parents=True, exist_ok=True)
    pd.set_option("display.width", 300); pd.set_option("display.max_columns", 40)
    print(res.to_string(index=False, float_format=lambda v: f"{v:.4f}"))
    print(json.dumps(summary, indent=1, default=str))
    res.to_csv(out_dir / f"s10_surface_{block}.csv", index=False)
    allf = pd.concat(fires_by_cell.values(), ignore_index=True)
    allf.to_parquet(out_dir / f"s10_fires_{block}.parquet", index=False)
    splits = []
    for c, f in fires_by_cell.items():
        f = f.assign(sqz_bucket=pd.cut(f["sqz_len_at_fire"], [0, 5, 10, 20, 1e9], labels=["3-5", "6-10", "11-20", ">20"]),
                     ivp_bucket=pd.cut(f["iv_pctile_1y"], [-1e-9, 1 / 3, 2 / 3, 1.0001], labels=["lo", "mid", "hi"]))
        for by in ["year", "tier_max", "sqz_bucket", "ivp_bucket"] + (["gamma_sign"] if gam is not None else []):
            s = f.groupby(by, observed=True)["exp_a"].agg(["median", "count"]).reset_index().rename(columns={by: "level", "median": "score_a", "count": "n"})
            s.insert(0, "split", by); s.insert(0, "cell", f"{c[0]}|{c[1]}|{c[2]}"); splits.append(s)
    pd.concat(splits, ignore_index=True).to_csv(out_dir / f"s10_surface_{block}_splits.csv", index=False)
    (out_dir / f"s10_surface_{block}.json").write_text(json.dumps(summary, indent=1, default=str))
    print("written", out_dir / f"s10_surface_{block}.csv", "and .json / _splits.csv / s10_fires parquet")


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()[:16]


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("test-spec")
    e = sub.add_parser("event-rates"); e.add_argument("--panel", type=Path, required=True); e.add_argument("--rank", type=Path, required=True)
    e.add_argument("--cells", choices=("taught", "all"), default="taught"); e.add_argument("--sample", type=int, default=0); e.add_argument("--seed", type=int, default=7)
    e.add_argument("--out", type=Path, default=None)
    tt = sub.add_parser("truncate-test"); tt.add_argument("--panel", type=Path, required=True); tt.add_argument("--rank", type=Path, required=True)
    tt.add_argument("--events", type=Path, default=None); tt.add_argument("--sample", type=int, default=100); tt.add_argument("--cut", type=int, default=60)
    s = sub.add_parser("surface"); s.add_argument("--block", choices=("train", "valid", "holdout"), required=True)
    s.add_argument("--panel", type=Path, required=True); s.add_argument("--rank", type=Path, required=True); s.add_argument("--gamma", type=Path, default=Path("lake/s2/s2_gamma_regime_v2.parquet"))  # registered S2 split (HYPOTHESIS s3); default set 2026-09-06 so it cannot be silently omitted
    s.add_argument("--i-have-a-ledger-row", action="store_true"); s.add_argument("--out-dir", type=Path, default=HERE)
    ns = ap.parse_args()
    if ns.cmd == "test-spec": test_spec()
    elif ns.cmd == "event-rates": event_rates(ns.panel, ns.rank, ns.cells, ns.sample, ns.seed, ns.out)
    elif ns.cmd == "truncate-test": truncate_test(ns.panel, ns.rank, ns.events, ns.sample, ns.cut)
    else: surface(ns.block, ns.panel, ns.rank, ns.i_have_a_ledger_row, ns.out_dir, ns.gamma)
