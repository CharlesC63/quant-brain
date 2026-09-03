"""S1 — Surface-state compression: event table, outcomes, base rates.

Pre-registration: ../HYPOTHESIS.md (Amendment 1, 2026-09-02). Everything here is
computed from a single panel parquet exported by Athena (quant_brain.ivs_c ⋈ uf_c ⋈
bars_c, top-2,000 chain-bearing names, 2015→2026-06). No threshold is searched;
all quintile edges are rolling (per-name trailing 252d) or cross-sectional (per day).

Usage:
    python s1_pipeline.py build   --panel panel.parquet --out s1_events.parquet
    python s1_pipeline.py analyze --events s1_events.parquet --block train|valid|holdout

The holdout block is opened once; the runner refuses to analyze it unless
--i-have-frozen-variants is passed and logs the call in TRIAL_LEDGER.md.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

ANN = np.sqrt(252.0)
H = 10                      # outcome horizon, trading days
LOCKOUT = 20                # one event per name per 20 days
ROLL = 252                  # per-name trailing window for quintiles
UNIV_TOP = 1500             # liquid_chain candidate cap (OptionsRR resolver)
MIN_CLOSE = 10.0            # liquid_priced
MIN_DVOL = 10_000_000.0     # liquid_priced: 21d mean dollar volume
W_DVOL = 21
BLOCKS = {                  # HYPOTHESIS §8 (Amendment 1)
    "train":   ("2016-07-01", "2021-12-31"),
    "valid":   ("2022-01-01", "2024-12-31"),
    "holdout": ("2025-01-01", "2026-06-30"),
}
EMBARGO = 20


# ----------------------------------------------------------------------------- features
def _hv(logret: pd.Series, n: int) -> pd.Series:
    return logret.rolling(n, min_periods=n).std(ddof=1) * ANN


def _true_range(df: pd.DataFrame) -> pd.Series:
    pc = df["close"].shift(1)
    return pd.concat([df["high"] - df["low"], (df["high"] - pc).abs(), (df["low"] - pc).abs()], axis=1).max(axis=1)


def per_ticker_features(g: pd.DataFrame) -> pd.DataFrame:
    """g: one ticker, sorted by trade_date, columns from the Athena panel."""
    g = g.sort_values("trade_date").copy()
    c = g["close"]
    lr = np.log(c / c.shift(1))
    g["hv_5d"] = _hv(lr, 5)
    g["hv_10d"] = _hv(lr, 10)
    g["hv_252d"] = _hv(lr, 252)
    tr = _true_range(g)
    g["atr14"] = tr.rolling(14, min_periods=14).mean()
    # TTM-squeeze ratio: BB(20,2σ) width / KC(20, 1.5×ATR20) width  (C2 arm)
    sma20 = c.rolling(20).mean()
    sd20 = c.rolling(20).std(ddof=0)
    atr20 = tr.rolling(20).mean()
    g["bbkc"] = (2 * 2.0 * sd20) / (2 * 1.5 * atr20)
    # liquid_priced inputs
    g["dvol21"] = (c * g["volume"]).rolling(W_DVOL, min_periods=W_DVOL).mean()
    # coil C1 ingredients
    g["coil_ratio"] = g["hv_5d"] / g["hv_60d"]
    g["hv20_vs_50"] = g["hv_20d"] / g["hv_20d"].rolling(50, min_periods=50).mean()
    # pure-HV horizon-matched forecast (weights fixed in HYPOTHESIS Amendment 1)
    g["F_purehv"] = 0.30 * g["hv_10d"] + 0.35 * g["hv_20d"] + 0.20 * g["hv_60d"] + 0.15 * g["hv_252d"]
    g["cheap_k1"] = g["F_purehv"] / g["atm_iv_30d"]
    # per-name trailing-252 percentiles (rank of today within the trailing window)
    for col, out in [("coil_ratio", "coil_pct"), ("bbkc", "bbkc_pct"), ("skew_30d", "skew_pct")]:
        g[out] = g[col].rolling(ROLL, min_periods=126).apply(lambda w: (w[:-1] < w[-1]).mean(), raw=True)
    # Natenberg SD-exceedance count over the last 5 days at the implied vol
    sd1 = g["atm_iv_30d"].shift(1) / ANN
    exceed = (lr.abs() > sd1).astype(float)
    g["sd_exceed_5d"] = exceed.rolling(5, min_periods=5).sum()
    # O-U half-life of (close − EMA21), trailing 252d regression Δy = λ·y(t−1) + ε
    y = c - c.ewm(span=21, adjust=False).mean()
    dy = y.diff()
    ylag = y.shift(1)
    cov = (dy * ylag).rolling(ROLL, min_periods=126).mean() - dy.rolling(ROLL, min_periods=126).mean() * ylag.rolling(ROLL, min_periods=126).mean()
    var = ylag.rolling(ROLL, min_periods=126).var(ddof=0)
    lam = cov / var
    g["halflife_dev"] = np.where(lam < 0, -np.log(2) / lam, np.nan)
    # forward outcomes (label at t uses t+1 … t+H; entry at next open per SIGNAL_RESEARCH §5)
    fwd_lr = lr.shift(-1)  # return from close t to close t+1, aligned at t
    g["fwd_rv10"] = fwd_lr[::-1].rolling(H, min_periods=H).std(ddof=1)[::-1] * ANN
    g["fwd_ret10"] = np.log(c.shift(-H) / c)
    nxt_open = g["open"].shift(-1)
    hi_max = g["high"][::-1].rolling(H, min_periods=H).max()[::-1].shift(-1)
    lo_min = g["low"][::-1].rolling(H, min_periods=H).min()[::-1].shift(-1)
    g["mfe_atr"] = (hi_max - nxt_open) / g["atr14"]
    g["mae_atr"] = (nxt_open - lo_min) / g["atr14"]
    return g


def build(panel_path: Path, out_path: Path, rank_path: Path | None) -> None:
    need = ["ticker", "trade_date", "open", "high", "low", "close", "volume", "hv_20d", "hv_60d", "atm_iv_30d",
            "skew_30d", "term_slope_30_90", "iv_pctile_1y", "iv_rv_gap_30d", "vol_of_vol_30d", "net_gamma_oi",
            "implied_event_move", "event_kink_days"]
    panel = pd.read_parquet(panel_path, columns=need)
    panel["trade_date"] = pd.to_datetime(panel["trade_date"])
    per_keep = ["ticker", "trade_date", "close", "dvol21", "coil_ratio", "coil_pct", "bbkc", "bbkc_pct", "cheap_k1",
                "iv_rv_gap_30d", "atm_iv_30d", "skew_pct", "term_slope_30_90", "iv_pctile_1y", "vol_of_vol_30d",
                "sd_exceed_5d", "halflife_dev", "hv_5d", "hv_10d", "hv_20d", "hv_60d", "hv_252d", "F_purehv", "atr14",
                "net_gamma_oi", "hv20_vs_50", "implied_event_move", "event_kink_days",
                "fwd_rv10", "fwd_ret10", "mfe_atr", "mae_atr"]
    parts = []
    for i, (_, g) in enumerate(panel.groupby("ticker", sort=False)):
        f = per_ticker_features(g)[per_keep]
        num = f.columns.difference(["ticker", "trade_date"])
        f[num] = f[num].astype("float32")
        parts.append(f)
        if i % 200 == 0:
            print("tickers done:", i, flush=True)
    del panel
    feats = pd.concat(parts, ignore_index=True)
    del parts
    # cross-sectional quintiles per day (cheap arms) — computed on the liquid universe only
    liquid = (feats["close"] >= MIN_CLOSE) & (feats["dvol21"] >= MIN_DVOL)
    if rank_path is not None:
        top = set(pd.read_parquet(rank_path).sort_values("n_rows", ascending=False)["ticker"].head(UNIV_TOP))
        liquid &= feats["ticker"].isin(top)
    feats["in_universe"] = liquid
    u = feats[feats["in_universe"]]
    feats["k1_rank"] = u.groupby("trade_date")["cheap_k1"].rank(pct=True)
    feats["k2_rank"] = u.groupby("trade_date")["iv_rv_gap_30d"].rank(pct=True)
    # earnings exclusion (Amendment 1): event kink inside the horizon (+5 buffer)
    # Amendment 1a (pre-data): event_kink_days flags ANY term-structure kink (25% of rows, median
    # implied move 4%); a real earnings/event is kink inside the horizon AND implied move >= 3%.
    ern = (feats["event_kink_days"].fillna(999) <= (H + 5)) & (feats["implied_event_move"].fillna(0) >= 0.03)
    feats["ern_excl"] = ern
    # arms
    feats["C1"] = (feats["coil_pct"] <= 0.20) & (feats["hv20_vs_50"] < 1.0)
    feats["C2"] = feats["bbkc_pct"] <= 0.20
    feats["K1"] = feats["k1_rank"] >= 0.80          # forecast/implied high = implied cheap
    feats["K2"] = feats["k2_rank"] <= 0.20          # iv − rv most negative = implied cheap
    keep = ["ticker", "trade_date", "close", "in_universe", "ern_excl", "C1", "C2", "K1", "K2",
            "coil_ratio", "coil_pct", "bbkc", "bbkc_pct", "cheap_k1", "iv_rv_gap_30d", "atm_iv_30d",
            "skew_pct", "term_slope_30_90", "iv_pctile_1y", "vol_of_vol_30d", "sd_exceed_5d", "halflife_dev",
            "hv_5d", "hv_10d", "hv_20d", "hv_60d", "hv_252d", "F_purehv", "atr14", "net_gamma_oi",
            "fwd_rv10", "fwd_ret10", "mfe_atr", "mae_atr"]
    out = feats[keep].reset_index(drop=True)
    out.to_parquet(out_path, index=False)
    meta = {"panel_sha256": _sha(panel_path), "rows": int(len(out)), "tickers": int(out["ticker"].nunique()),
            "date_min": str(out["trade_date"].min().date()), "date_max": str(out["trade_date"].max().date()),
            "code_sha256": _sha(Path(__file__)), "built": str(date.today())}
    Path(str(out_path) + ".meta.json").write_text(json.dumps(meta, indent=1))
    print(json.dumps(meta, indent=1))


# ----------------------------------------------------------------------------- events + analysis
def mark_events(df: pd.DataFrame, coil: str, cheap: str) -> pd.Series:
    """First day both true, then LOCKOUT days without re-entry, per ticker."""
    both = df["in_universe"] & ~df["ern_excl"] & df[coil] & df[cheap]
    ev = np.zeros(len(df), dtype=bool)
    for _, idx in df.groupby("ticker").indices.items():
        last = -10**9
        b = both.values[idx]
        for j, flag in enumerate(b):
            if flag and (j - last) > LOCKOUT:
                ev[idx[j]] = True
                last = j
    return pd.Series(ev, index=df.index)


def block_bootstrap_ci(daily: np.ndarray, stat=np.median, block: int = H, n_boot: int = 1000, seed: int = 7):
    """Block bootstrap over a DAILY series (one value per trade date, e.g. the cross-sectional
    median that day). Day-level resampling respects the clustering of events in time; block = H."""
    x = np.asarray(daily, dtype=float)
    x = x[~np.isnan(x)]
    n = len(x)
    if n < 3 * block:
        return (np.nan, np.nan)
    rng = np.random.default_rng(seed)
    nb = int(np.ceil(n / block))
    boots = np.empty(n_boot)
    for k in range(n_boot):
        starts = rng.integers(0, n - block + 1, size=nb)
        idx = (starts[:, None] + np.arange(block)[None, :]).ravel()[:n]
        boots[k] = stat(x[idx])
    return (float(np.percentile(boots, 2.5)), float(np.percentile(boots, 97.5)))


def analyze(events_path: Path, block: str, frozen: bool) -> None:
    if block == "holdout" and not frozen:
        sys.exit("Refusing to open the holdout: pass --i-have-frozen-variants and record the trial in TRIAL_LEDGER.md")
    df = pd.read_parquet(events_path)
    d0, d1 = BLOCKS[block]
    df = df[(df["trade_date"] >= d0) & (df["trade_date"] <= d1)].copy()
    df["rv_over_iv"] = df["fwd_rv10"] / df["atm_iv_30d"]
    df["absret_em"] = df["fwd_ret10"].abs() / (df["atm_iv_30d"] * np.sqrt(H / 252))
    df["year"] = df["trade_date"].dt.year
    base = df[df["in_universe"] & ~df["ern_excl"]]
    rows = []
    for coil in ("C1", "C2"):
        for cheap in ("K1", "K2"):
            ev = mark_events(df, coil, cheap)
            e = df[ev]
            coil_only = base[base[coil] & ~base[cheap]]
            cheap_only = base[base[cheap] & ~base[coil]]
            for name, sub in [(f"{coil}x{cheap}", e), (f"{coil}-only", coil_only), (f"{cheap}-only", cheap_only), ("universe", base)]:
                s = sub.dropna(subset=["rv_over_iv"])
                daily = s.groupby("trade_date")["rv_over_iv"].median()
                lo, hi = block_bootstrap_ci(daily.values)
                yrs = s.groupby("year")["rv_over_iv"].median()
                rows.append({"arm": f"{coil}x{cheap}", "group": name, "n": len(s), "tickers": s["ticker"].nunique(), "days": len(daily),
                             "med_rv_over_iv": s["rv_over_iv"].median(), "med_of_daily": daily.median(), "ci_lo": lo, "ci_hi": hi,
                             "med_absret_em": s["absret_em"].median(), "med_mfe": s["mfe_atr"].median(), "med_mae": s["mae_atr"].median(),
                             "years": len(yrs), "yrs_above_1": int((yrs > 1.0).sum())})
    res = pd.DataFrame(rows)
    pd.set_option("display.width", 220)
    print(f"== S1 base rates — block={block} {d0}..{d1}")
    print(res.to_string(index=False, float_format=lambda v: f"{v:.3f}"))
    out = events_path.parent / f"results_{block}.csv"
    res.to_csv(out, index=False)
    print("written", out)


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()[:16]


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build"); b.add_argument("--panel", type=Path, required=True); b.add_argument("--out", type=Path, required=True); b.add_argument("--rank", type=Path, default=None)
    a = sub.add_parser("analyze"); a.add_argument("--events", type=Path, required=True); a.add_argument("--block", choices=BLOCKS, default="train"); a.add_argument("--i-have-frozen-variants", action="store_true")
    ns = ap.parse_args()
    if ns.cmd == "build":
        build(ns.panel, ns.out, ns.rank)
    else:
        analyze(ns.events, ns.block, ns.i_have_frozen_variants)
