"""S4 row-4a correction — recompute the tier-2 squeeze flag on Squeeze Ultra spec band math.

Registered as a CORRECTION, not a trial: `../HYPOTHESIS.md` run-2 amendment (2026-09-04) —
"a template-(o) pass on the `sqz` column — run 1 used BB(20,2)/KC(20,1.5) SMA band math with tier 2
approximated as `bbkc in [0.667, 1)`, not the Squeeze Ultra spec (L = 21, EMA-basis BB, EMA-smoothed TR;
`indicators/squeeze-ultra.md` §3) — re-labelled with the `s1b2_fire.py` tier classifier; if only the
`sqz` column changes, the re-read of run 1's row 4a is disclosed as a correction, not charged as a trial."

Nothing here re-derives S4 or the tier classifier: `build_features` / `v0_row` are imported from
`s4_classifier.py`, and the tier from `s1b2_fire.per_ticker` (spec §3 verbatim, L = 21). Only the two
squeeze columns are swapped; the inputs, the family outcomes, the window and the CI recipe are identical
between the BEFORE and AFTER columns, so the difference is attributable to the band math alone.

    python s4_row4a_recompute.py run --panel <panel.parquet> --gamma <s2_gamma_regime.parquet> --cboe <cboe_wide.parquet>
    python s4_row4a_recompute.py test-spec
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "S1b-v2-squeeze-fire-taught" / "code"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from s1b2_fire import KC_K, L, bboot, per_ticker           # noqa: E402  the spec tier classifier, imported not re-derived
from s4_classifier import ROW2FAM, build_features, v0_row   # noqa: E402  S4 run 1's own feature build and rule table

FAMS = ["out_LONG", "out_SHORT", "out_PREMIUM", "out_FADE"]
BLOCK = 10          # day-block bootstrap block = the 10-day outcome horizon (S4 run 1 recipe)
NBOOT, SEED = 1000, 7
PANEL_COLS = ["ticker", "trade_date", "open", "high", "low", "close", "volume", "hv_20d", "hv_60d"]


# ------------------------------------------------------------------ the two encodings of the squeeze tier
def spec_tier(panel_path: Path) -> pd.DataFrame:
    """SPY daily Squeeze Ultra tier from `s1b2_fire.per_ticker` — spec §3 verbatim (L = 21, EMA-basis BB,
    SMA-basis Keltner on EMA-smoothed TR). Returns trade_date + tier (0..3, −1 = warm-up)."""
    p = pd.read_parquet(panel_path, columns=PANEL_COLS)
    g = p[p["ticker"] == "SPY"].copy()
    g["trade_date"] = pd.to_datetime(g["trade_date"])
    out = per_ticker(g)[["trade_date", "tier"]].reset_index(drop=True)
    return out


def relabel(s: pd.DataFrame, tier: pd.Series) -> pd.DataFrame:
    """Swap S4 run 1's `sqz_on` / `sqz_tier2` for the spec-tier equivalents and re-run v0_row.

    run 1 : sqz_on = bbkc15 < 1        (BB(20,2σ,SMA) inside KC(20, 1.5·SMA(TR)))
            sqz_tier2 = bbkc15 in [2/3, 1)
    spec  : sqz_on = tier >= 1         (operator ruling 2026-09-04: the black dot IS a squeeze)
            sqz_tier2 = tier == 2      (mid tier: Delta_1.5 <= 0 AND Delta_1.0 > 0)
    """
    d = s.copy()
    d["tier"] = tier.values
    d["sqz_on"] = (d["tier"] >= 1).astype(int)
    d["sqz_tier2"] = (d["tier"] == 2).astype(int)
    d["v0_row"] = d.apply(v0_row, axis=1)
    d["v0_fam"] = d["v0_row"].map(ROW2FAM).fillna("NA")
    return d


# ------------------------------------------------------------------ the row-4a statistic, one recipe both sides
def cell(df: pd.DataFrame, row: int) -> dict:
    """S4 run 1's reported cell: conditional MEAN in daily-SD units over days where all four family
    outcomes are defined (`best_fam` non-null), with a day-block bootstrap 95% CI."""
    r = df.dropna(subset=["best_fam"])
    r = r[r["v0_row"] == row].sort_values("trade_date")
    out = {"row": row, "n": len(r)}
    for c in FAMS:
        lo, hi = bboot(r[c].values, BLOCK, n_boot=NBOOT, seed=SEED, stat=np.mean)
        out[c[4:]] = r[c].mean()
        out[c[4:] + "_ci"] = f"[{lo:+.2f},{hi:+.2f}]"
    out["_dates"] = r["trade_date"]
    return out


def cluster_ci(x: pd.Series, dates: pd.Series, unit: str) -> str:
    """Standing rule (template item (i), `docs/HORIZON_AND_FEASIBILITY.md` §4.5): entry-date, ISO-week and
    month clustered CIs of the SAME statistic, side by side. Diagnostic on the corrected cell, not a new claim."""
    key = {"day": dates.dt.strftime("%Y-%m-%d"), "week": dates.dt.strftime("%G-W%V"), "month": dates.dt.strftime("%Y-%m")}[unit]
    groups = [v.values for _, v in x.groupby(key.values)]
    if len(groups) < 10:
        return f"n/a ({len(groups)} clusters)"
    rng = np.random.default_rng(SEED); G = len(groups); o = np.empty(NBOOT)
    for k in range(NBOOT):
        o[k] = np.nanmean(np.concatenate([groups[i] for i in rng.integers(0, G, size=G)]))
    return f"[{np.percentile(o, 2.5):+.2f},{np.percentile(o, 97.5):+.2f}] ({G} clusters)"


# ------------------------------------------------------------------ conformance gate: the tier classifier itself
def test_spec() -> None:
    """Template item (o)(2) for this recompute: assert that the swapped column really is the spec tier and
    that the run-1 ratio flag is a DIFFERENT object, with negative cases."""
    res = []

    def chk(name, ok, detail=""):
        res.append((bool(ok), name, detail))

    rng = np.random.default_rng(0); n = 400
    vol = np.where((np.arange(n) // 60) % 2 == 0, 0.002, 0.03)
    c = 100 * np.exp(np.cumsum(rng.normal(0, vol)))
    g = pd.DataFrame({"ticker": "T", "trade_date": pd.date_range("2020-01-01", periods=n, freq="B"),
                      "open": c, "high": c * (1 + vol), "low": c * (1 - vol), "close": c,
                      "volume": 1e6, "hv_20d": 0.2, "hv_60d": 0.2, "atm_iv_30d": 0.2,
                      "iv_pctile_1y": 0.5, "term_slope_30_90": 0.0, "implied_event_move": 0.0, "event_kink_days": 999})
    r = per_ticker(g)
    tier = r["tier"]
    ok = tier >= 0

    # spec Delta_k recomputed independently (squeeze-ultra.md §3)
    ema = g["close"].ewm(span=L, adjust=False).mean()
    bb = ema + 2.0 * g["close"].rolling(L).std(ddof=0)
    pc = g["close"].shift(1)
    tr = pd.concat([g["high"] - g["low"], (g["high"] - pc).abs(), (g["low"] - pc).abs()], axis=1).max(axis=1)
    sh = tr.ewm(span=L, adjust=False).mean(); sma = g["close"].rolling(L).mean()
    d = {k: bb - (sma + k * sh) for k in KC_K}

    chk("(1) swapped flag == spec mid tier: Delta_1.5 <= 0 AND Delta_1.0 > 0",
        (((tier == 2) == ((d[1.5] <= 0) & (d[1.0] > 0)))[ok]).all())
    chk("(2) swapped sqz_on == spec squeeze state (tier >= 1 <=> Delta_2.0 <= 0; operator ruling)",
        (((tier >= 1) == (d[2.0] <= 0))[ok]).all())
    chk("(3) L = 21 daily, not 20", L == 21, f"L={L}")
    chk("(4) Bollinger basis is the EMA, not the SMA (spec §3)",
        not np.allclose(ema.dropna().values[-50:], sma.dropna().values[-50:]))

    # run-1's ratio flag, recomputed exactly as s4_classifier does it
    sd20 = g["close"].rolling(20).std(ddof=0); atr20 = tr.rolling(20).mean()
    bbkc15 = (2 * 2.0 * sd20) / (2 * 1.5 * atr20)
    run1_t2 = (bbkc15 < 1.0) & (bbkc15 >= 2.0 / 3.0)
    both = ok & bbkc15.notna()
    chk("(5) NEG: the run-1 ratio flag is NOT the spec mid tier (they must disagree on some bars)",
        not (run1_t2[both] == (tier == 2)[both]).all(),
        f"agreement={float((run1_t2[both] == (tier == 2)[both]).mean()):.3f}")
    chk("(6) NEG: a tier-3 (tightest / orange) bar is NOT a tier-2 event",
        not ((tier == 3) & (tier == 2)).any() and bool(((tier == 3) & ~((tier == 2).astype(bool))).any()))
    chk("(7) NEG: a tier-1 (black) bar is NOT a tier-2 event, though it IS 'in squeeze'",
        (not ((tier == 1) & (tier == 2)).any()) and ((tier == 1) & (tier >= 1)).any())
    chk("(8) NEG: warm-up bars are tier −1 and never satisfy the flag",
        ((tier == -1).sum() > 0) and not ((tier == -1) & (tier == 2)).any())

    npass = sum(1 for o, _, _ in res if o)
    print(f"== s4_row4a_recompute test-spec — {npass}/{len(res)} checks passed  (bars={n}, "
          f"spec tiers={tier[ok].value_counts().sort_index().to_dict()}, run1 tier2 bars={int(run1_t2[both].sum())}, "
          f"spec tier2 bars={int((tier == 2)[both].sum())})")
    for o, name, detail in res:
        print(f"  [{'PASS' if o else 'FAIL'}] {name}" + (f"   → {detail}" if detail else ""))
    if npass != len(res):
        raise SystemExit(1)


# ------------------------------------------------------------------ run
def run(panel: Path, gamma: Path, cboe: Path, out: Path | None) -> None:
    s = build_features(panel, gamma, cboe)
    s["v0_row"] = s.apply(v0_row, axis=1)
    s["v0_fam"] = s["v0_row"].map(ROW2FAM).fillna("NA")
    tier = spec_tier(panel)
    assert len(tier) == len(s) and (tier["trade_date"].values == s["trade_date"].values).all(), "date grids differ"
    t = relabel(s, tier["tier"])

    print(f"== window {s.trade_date.min().date()} → {s.trade_date.max().date()}  ({len(s)} days)")
    print("\n== SPY daily squeeze-state shares — run-1 ratio encoding vs Squeeze Ultra spec (item (o)(3) rate check)")
    defined = t["tier"] >= 0
    print(f"  run 1 : sqz_on {s['sqz_on'].mean():.3f}   tier-2 flag {s['sqz_tier2'].mean():.3f}   "
          f"(n tier-2 days = {int(s['sqz_tier2'].sum())})")
    print(f"  spec  : sqz_on {t.loc[defined,'sqz_on'].mean():.3f}   tier-2 flag {t.loc[defined,'sqz_tier2'].mean():.3f}   "
          f"(n tier-2 days = {int(t['sqz_tier2'].sum())})")
    print(f"  spec tier shares: {t.loc[defined,'tier'].value_counts(normalize=True).sort_index().round(3).to_dict()}")
    a, b = s["sqz_tier2"].astype(bool), t["sqz_tier2"].astype(bool)
    print(f"  overlap: both {int((a & b).sum())}   run-1 only {int((a & ~b).sum())}   spec only {int((~a & b).sum())}   "
          f"Jaccard {(a & b).sum() / max(1, (a | b).sum()):.3f}")

    print("\n== v0 row-4a membership")
    print(f"  run 1 : {int((s['v0_row'] == 4).sum())} days   spec: {int((t['v0_row'] == 4).sum())} days   "
          f"shared: {int(((s['v0_row'] == 4) & (t['v0_row'] == 4)).sum())}")
    print("  rows that moved (run-1 row → spec row), counts:")
    mv = pd.crosstab(s["v0_row"], t["v0_row"])
    print("   ", {f"{i}->{j}": int(v) for (i, j), v in mv.stack().items() if i != j and v > 0})

    print("\n== row 4a — conditional mean in daily-SD units, day-block 95% CI (block 10, 1000 draws, seed 7)")
    hdr = f"{'encoding':<28}{'n':>5}  " + "  ".join(f"{f[4:]:>22}" for f in FAMS)
    print(hdr); print("-" * len(hdr))
    cells = {}
    for name, df in [("run 1 (L=20 SMA ratio)", s), ("spec (L=21 Squeeze Ultra)", t)]:
        c = cell(df, 4); cells[name] = (c, df)
        print(f"{name:<28}{c['n']:>5}  " + "  ".join(f"{c[f[4:]]:+.3f} {c[f[4:]+'_ci']:>14}" for f in FAMS))

    print("\n== the same corrected cell under three clustering units (standing rule, template item (i))")
    for name, (c, df) in cells.items():
        r = df.dropna(subset=["best_fam"]); r = r[r["v0_row"] == 4]
        for fam in ("out_LONG", "out_PREMIUM"):
            line = "  ".join(f"{u}: {cluster_ci(r[fam], r['trade_date'], u)}" for u in ("day", "week", "month"))
            print(f"  {name:<28} {fam[4:]:<8} {line}")

    print("\n== row 1 (the neighbouring cell, reported for context — same statistic)")
    for name, df in [("run 1", s), ("spec ", t)]:
        c = cell(df, 1)
        print(f"  {name} n={c['n']:>5}  " + "  ".join(f"{f[4:]} {c[f[4:]]:+.3f}{c[f[4:]+'_ci']}" for f in FAMS))

    if out:
        keep = ["trade_date", "tier", "sqz_on", "sqz_tier2", "v0_row", "v0_fam"] + FAMS + ["best_fam"]
        t[keep].assign(v0_row_run1=s["v0_row"].values, sqz_tier2_run1=s["sqz_tier2"].values).to_csv(out, index=False)
        print("\nwritten", out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--panel", type=Path, required=True); r.add_argument("--gamma", type=Path, required=True)
    r.add_argument("--cboe", type=Path, required=True); r.add_argument("--out", type=Path, default=None)
    sub.add_parser("test-spec")
    ns = ap.parse_args()
    test_spec() if ns.cmd == "test-spec" else run(ns.panel, ns.gamma, ns.cboe, ns.out)
