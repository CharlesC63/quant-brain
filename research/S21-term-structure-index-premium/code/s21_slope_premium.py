#!/usr/bin/env python
"""S21 — the term-structure-conditioned and vol-managed index premium, on S7's A1 trade table.

Commands
  test-spec            spec conformance with negative cases; computes no outcome
  run --block train    refuses without a TRIAL_LEDGER.md row whose cid is S21:<block>:v1

Everything at three rungs (mid / half / touch) and three cluster units (entry-date / ISO-week / month).
"""
from __future__ import annotations
import argparse, hashlib, json, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import norm

HERE = Path(__file__).resolve().parent.parent            # research/S21-...
ROOT = HERE.parent.parent                                # repo root
TRADES = ROOT / "research/S7-index-premium-benchmark/data/s7_trades_spy.parquet"
CBOE = ROOT / "research/S4-regime-classifier/data/cboe_wide.parquet"
SPOT = ROOT / "lake/s2/s2_gamma_regime_v2.parquet"
S7_RESULTS = [ROOT / "research/S7-index-premium-benchmark/s7_results_train.csv",
              ROOT / "research/S7-index-premium-benchmark/s7_results_valid.csv"]
BLOCKS = {"train": ("2016-07-01", "2021-12-31"), "valid": ("2022-01-01", "2024-12-31"), "holdout": ("2007-01-01", "2015-12-31")}
RUNGS = ["mid", "half", "touch"]
SIGMA_REF, W_CAP, W_FLOOR, RV_WIN = 0.12, 2.0, 0.25, 21   # SIGMA_REF 0.16 -> 0.12 by Amendment 1 (2026-09-12, before any outcome)
FAMILY_N_AFTER_TRAIN = 8
NBOOT, SEED = 2000, 20260912


def sha16(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()[:16]


# ---------- inputs ----------
def load_trades() -> pd.DataFrame:
    t = pd.read_parquet(TRADES)
    t = t[t["arm"] == "A1"].copy()
    t["entry"] = pd.to_datetime(t["entry"])
    return t.sort_values("entry").reset_index(drop=True)


def load_cboe() -> pd.DataFrame:
    w = pd.read_parquet(CBOE)
    w.index = pd.to_datetime(w.index)
    return w.sort_index()


def load_spot() -> pd.Series:
    s = pd.read_parquet(SPOT, columns=["ticker", "trade_date", "spot"])
    s = s[s["ticker"] == "SPY"].copy()
    s["trade_date"] = pd.to_datetime(s["trade_date"])
    return s.set_index("trade_date")["spot"].sort_index()


def prior_close_signals(entries: pd.Series, cboe: pd.DataFrame, spot: pd.Series, same_day: bool = False) -> pd.DataFrame:
    """Signals dated at the last CBOE/spot close strictly before the entry date (same_day=True is the negative case)."""
    slope = (cboe["VIX3M"] / cboe["VIX"] - 1.0).rename("slope")
    vix = cboe["VIX"].rename("vix")
    r = np.log(spot).diff()
    rv = (252.0 * (r ** 2).rolling(RV_WIN).mean()).rename("rv21")
    sig = pd.concat([slope, vix, rv], axis=1).sort_index()
    idx = sig.index.values
    out = []
    for d in entries:
        d = np.datetime64(d)
        pos = np.searchsorted(idx, d, side="right" if same_day else "left") - 1
        if pos < 0:
            out.append((np.nan, np.nan, np.nan, pd.NaT)); continue
        row = sig.iloc[pos]
        out.append((row["slope"], row["vix"], row["rv21"], sig.index[pos]))
    o = pd.DataFrame(out, columns=["slope", "vix", "rv21", "sig_date"], index=entries.index)
    o["contango"] = o["slope"] > 0
    o["w"] = np.clip(SIGMA_REF ** 2 / o["rv21"], W_FLOOR, W_CAP)
    return o


def block_slice(t: pd.DataFrame, block: str) -> pd.DataFrame:
    a, b = BLOCKS[block]
    return t[(t["entry"] >= a) & (t["entry"] <= b)].copy()


# ---------- statistics ----------
def clusters(df: pd.DataFrame, unit: str) -> np.ndarray:
    if unit == "day":
        return df["entry"].dt.strftime("%Y-%m-%d").values
    if unit == "week":
        iso = df["entry"].dt.isocalendar()
        return (iso["year"].astype(str) + "-" + iso["week"].astype(str)).values
    return df["entry"].dt.strftime("%Y-%m").values


def boot_contrast(df: pd.DataFrame, mask: pd.Series, col: str, unit: str, rng) -> tuple[float, float, float]:
    """gated − uncond mean, cluster bootstrap CI."""
    cl = clusters(df, unit); uniq = np.unique(cl)
    groups = {c: np.where(cl == c)[0] for c in uniq}
    x = df[col].values; m = mask.values.astype(bool)
    point = x[m].mean() - x.mean()
    draws = np.empty(NBOOT)
    for i in range(NBOOT):
        pick = rng.choice(uniq, size=len(uniq), replace=True)
        idx = np.concatenate([groups[c] for c in pick])
        xi, mi = x[idx], m[idx]
        draws[i] = (xi[mi].mean() if mi.any() else np.nan) - xi.mean()
    return point, float(np.nanpercentile(draws, 2.5)), float(np.nanpercentile(draws, 97.5))


def monthly(df: pd.DataFrame, col: str, w: np.ndarray | None = None) -> pd.Series:
    x = df[col].values * (w if w is not None else 1.0)
    return pd.Series(x, index=df["entry"].dt.to_period("M")).groupby(level=0).sum()


def sharpe_m(s: pd.Series) -> float:
    return float(s.mean() / s.std(ddof=1)) if s.std(ddof=1) > 0 else np.nan


def maxdd(s: pd.Series) -> float:
    c = s.cumsum(); return float((c - c.cummax()).min())


def boot_sharpe_diff(df: pd.DataFrame, col: str, w: np.ndarray, unit: str, rng) -> tuple[float, float, float]:
    """Sharpe(sized) − Sharpe(uncond) on monthly aggregation, resampling clusters of trades (day/week) or months."""
    base_m, sized_m = monthly(df, col), monthly(df, col, w)
    point = np.sqrt(12) * (sharpe_m(sized_m) - sharpe_m(base_m))
    draws = np.empty(NBOOT)
    if unit == "month":
        months = base_m.index.values
        for i in range(NBOOT):
            pick = rng.choice(len(months), size=len(months), replace=True)
            draws[i] = np.sqrt(12) * (sharpe_m(sized_m.iloc[pick]) - sharpe_m(base_m.iloc[pick]))
    else:
        cl = clusters(df, unit); uniq = np.unique(cl); groups = {c: np.where(cl == c)[0] for c in uniq}
        for i in range(NBOOT):
            pick = rng.choice(uniq, size=len(uniq), replace=True)
            idx = np.concatenate([groups[c] for c in pick])
            d = df.iloc[idx]
            draws[i] = np.sqrt(12) * (sharpe_m(monthly(d, col, w[idx])) - sharpe_m(monthly(d, col)))
    return float(point), float(np.nanpercentile(draws, 2.5)), float(np.nanpercentile(draws, 97.5))


def psr(s: pd.Series, sr_star: float = 0.0) -> float:
    sr = sharpe_m(s); T = len(s)
    g3 = float(pd.Series(s).skew()); g4 = float(pd.Series(s).kurt()) + 3.0
    den = np.sqrt(max(1e-12, 1 - g3 * sr + (g4 - 1) / 4 * sr ** 2))
    return float(norm.cdf((sr - sr_star) * np.sqrt(T - 1) / den))


def dsr_threshold(n: int, v: float) -> float:
    g = 0.5772156649
    return float(np.sqrt(v) * ((1 - g) * norm.ppf(1 - 1 / n) + g * norm.ppf(1 - 1 / (n * np.e))))


def family_sharpe_variance() -> float:
    """Variance of the index-premium family's recorded monthly Sharpes at the 50 % rung (S7's six uncond/gated series)."""
    rows = pd.concat([pd.read_csv(p) for p in S7_RESULTS])
    r = rows[(rows["rung"] == "half") & (rows["series"].isin(["uncond", "gated"]))]
    return float((r["sharpe"] / np.sqrt(12)).var(ddof=1))


def series_stats(df: pd.DataFrame, col: str, w=None) -> dict:
    x = df[col].values * (w if w is not None else 1.0)
    m = monthly(df, col, w)
    yrs = pd.Series(x, index=df["entry"].dt.year).groupby(level=0).sum()
    return dict(n=int(len(df)), mean=float(x.mean()), median=float(np.median(x)), win=float((x > 0).mean()),
                sharpe=float(np.sqrt(12) * sharpe_m(m)), maxdd=maxdd(m), worst=float(x.min()),
                years_pos=float((yrs > 0).mean()), months=int(len(m)), psr=psr(m))


# ---------- commands ----------
def test_spec() -> None:
    t = load_trades(); cb = load_cboe(); sp = load_spot()
    # (1) environment check: S7's A1 unconditional train means reproduce
    tr = block_slice(t, "train")
    for col, ref in [("ret_mid", 0.1163), ("ret_half", 0.0914), ("ret_touch", 0.0707)]:
        assert abs(tr[col].mean() - ref) < 5e-4, (col, tr[col].mean())
    assert len(tr) == 249, len(tr)
    # (2) hand cases on the CBOE file itself
    assert cb.loc["2017-06-05", "VIX3M"] > cb.loc["2017-06-05", "VIX"], "2017-06-05 should be contango"
    assert cb.loc["2020-03-16", "VIX3M"] < cb.loc["2020-03-16", "VIX"], "2020-03-16 should be backwardation"
    sig = prior_close_signals(t["entry"], cb, sp)
    # (3) prior-close alignment: every signal date is strictly before its entry
    ok = sig["sig_date"].notna()
    assert (pd.to_datetime(sig.loc[ok, "sig_date"]) < t.loc[ok, "entry"]).all(), "signal must come from a prior close"
    # (4) negative case: a same-day signal differs on at least one date per block
    same = prior_close_signals(t["entry"], cb, sp, same_day=True)
    for b in ("train", "valid"):
        i = block_slice(t, b).index
        assert (sig.loc[i, "contango"] != same.loc[i, "contango"]).any(), f"same-day negative case failed on {b}"
    # (5) weight cap and floor, and a hand-computed weight
    assert sig["w"].max() <= W_CAP + 1e-12 and sig["w"].min() >= W_FLOOR - 1e-12
    i0 = sig.index[sig["rv21"].notna()][0]
    assert abs(sig.loc[i0, "w"] - np.clip(SIGMA_REF ** 2 / sig.loc[i0, "rv21"], W_FLOOR, W_CAP)) < 1e-12
    # (6) negative case: a leaked weight (next entry's rv) is not equal to the registered one
    leaked = np.clip(SIGMA_REF ** 2 / sig["rv21"].shift(-1), W_FLOOR, W_CAP)
    assert not np.allclose(leaked.dropna().values, sig["w"].loc[leaked.dropna().index].values), "leak test degenerate"
    # event rates, no outcome touched
    for b in ("train", "valid"):
        i = block_slice(t, b).index
        print(f"{b}: A1 trades {len(i)}, contango share {sig.loc[i, 'contango'].mean():.3f}, "
              f"rv21 median {sig.loc[i, 'rv21'].median():.4f}, w median {sig.loc[i, 'w'].median():.2f}, w>1 share {(sig.loc[i, 'w'] > 1).mean():.2f}")
    print("test-spec: 6 assertions groups passed, 2 negative cases, no outcome computed")


def require_ledger_row(block: str) -> None:
    cid = f"S21:{block}:v1"
    txt = (HERE / "TRIAL_LEDGER.md").read_text()
    if cid not in txt:
        sys.exit(f"REFUSED: no TRIAL_LEDGER.md row with cid {cid}. Write the row before the run.")


def run(block: str) -> None:
    require_ledger_row(block)
    rng = np.random.default_rng(SEED)
    t = load_trades(); cb = load_cboe(); sp = load_spot()
    sig = prior_close_signals(t["entry"], cb, sp)
    df = block_slice(t, block).join(sig)
    df = df[df["slope"].notna() & df["w"].notna()].reset_index(drop=True)
    w = df["w"].values
    out = {"block": block, "n": int(len(df)), "contango_share": float(df["contango"].mean()), "series": {}, "A1": {}, "A2": {}}
    for rg in RUNGS:
        col = f"ret_{rg}"
        out["series"][rg] = {"uncond": series_stats(df, col), "gated": series_stats(df[df["contango"]], col),
                             "sized": series_stats(df, col, w), "gated_sized": series_stats(df[df["contango"]], col, w[df["contango"].values])}
        out["A1"][rg] = {u: boot_contrast(df, df["contango"], col, u, rng) for u in ("day", "week", "month")}
        out["A2"][rg] = {u: boot_sharpe_diff(df, col, w, u, rng) for u in ("day", "week", "month")}
    # reported, not fitted: the contrast by S7's gamma regime and by VIX tercile at the 50 % rung
    df["vix_terc"] = pd.qcut(df["vix"], 3, labels=["low", "mid", "high"])
    out["reported"] = {
        "by_regime_prev": df.groupby("regime_prev")["ret_half"].agg(["size", "mean"]).round(4).to_dict(),
        "by_vix_tercile": df.groupby("vix_terc", observed=True)["ret_half"].agg(["size", "mean"]).round(4).to_dict(),
        "contango_by_regime": df.groupby(["regime_prev", "contango"])["ret_half"].agg(["size", "mean"]).round(4).reset_index().to_dict("records"),
        "by_year_half": df.groupby(df["entry"].dt.year).apply(lambda d: pd.Series({"uncond": d["ret_half"].sum(), "gated": d.loc[d["contango"], "ret_half"].sum(), "sized": (d["ret_half"] * d["w"]).sum()})).round(3).to_dict(),
    }
    V = family_sharpe_variance(); thr = dsr_threshold(FAMILY_N_AFTER_TRAIN, V)
    m_g = monthly(df[df["contango"]], "ret_half"); m_s = monthly(df, "ret_half", w)
    out["deflation"] = {"family_N": FAMILY_N_AFTER_TRAIN, "V_monthly": V, "sr_star_monthly": thr,
                        "gated_DSR": psr(m_g, thr), "sized_DSR": psr(m_s, thr), "gated_PSR": psr(m_g), "sized_PSR": psr(m_s)}
    # the paper gate, read mechanically
    def gate_A1(rg):
        c = out["A1"][rg]; s = out["series"][rg]["gated"]
        return all(c[u][1] > 0 for u in c) and s["years_pos"] >= 0.7 and s["psr"] >= 0.95
    def gate_A2(rg):
        c = out["A2"][rg]; s = out["series"][rg]["sized"]; u0 = out["series"][rg]["uncond"]
        return all(c[u][1] > 0 for u in c) and s["years_pos"] >= 0.7 and s["psr"] >= 0.95 and s["maxdd"] >= u0["maxdd"]
    out["paper_gate"] = {"A1": {rg: gate_A1(rg) for rg in RUNGS}, "A2": {rg: gate_A2(rg) for rg in RUNGS}}
    meta = {"trades": sha16(TRADES), "cboe": sha16(CBOE), "spot": sha16(SPOT), "code": sha16(Path(__file__)),
            "python": sys.version.split()[0], "pandas": pd.__version__, "numpy": np.__version__, "n": int(len(df)), "block": block}
    (HERE / f"s21_{block}.json").write_text(json.dumps(out, indent=1, default=str))
    (HERE / f"s21_{block}.meta.json").write_text(json.dumps(meta, indent=1))
    # console summary
    print(json.dumps(meta))
    print(f"\n{block}: n={out['n']} contango share={out['contango_share']:.3f}")
    for rg in RUNGS:
        s = out["series"][rg]
        print(f"\n[{rg}]  uncond mean {s['uncond']['mean']:+.4f} SR {s['uncond']['sharpe']:.2f} DD {s['uncond']['maxdd']:.2f} yrs+ {s['uncond']['years_pos']:.2f} | "
              f"gated mean {s['gated']['mean']:+.4f} (n {s['gated']['n']}) SR {s['gated']['sharpe']:.2f} DD {s['gated']['maxdd']:.2f} | "
              f"sized SR {s['sized']['sharpe']:.2f} DD {s['sized']['maxdd']:.2f} yrs+ {s['sized']['years_pos']:.2f}")
        for u in ("day", "week", "month"):
            a = out["A1"][rg][u]; b = out["A2"][rg][u]
            print(f"   A1 gated−uncond {a[0]:+.4f} [{a[1]:+.4f}, {a[2]:+.4f}] ({u})   A2 ΔSharpe {b[0]:+.3f} [{b[1]:+.3f}, {b[2]:+.3f}] ({u})")
    print("\nreported:", json.dumps(out["reported"], default=str))
    print("deflation:", json.dumps(out["deflation"]))
    print("paper gate:", json.dumps(out["paper_gate"]))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["test-spec", "run"]); ap.add_argument("--block", default="train")
    a = ap.parse_args()
    test_spec() if a.cmd == "test-spec" else run(a.block)
