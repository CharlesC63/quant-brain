"""S4 run 1 — index-level environment classifier (SPX complex / SPY), walk-forward routing test.
Pre-registration: ../HYPOTHESIS.md, run-1 scope amendment (2026-09-03).

    python s4_classifier.py --panel <s1 panel.parquet> --gamma <s2_gamma_regime.parquet> --cboe cboe_wide.parquet --out s4_daily.parquet
"""
from __future__ import annotations

import argparse
import hashlib
import json
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

ANN = np.sqrt(252.0)
H_DIR, H_PREM, H_FADE = 10, 10, 5
FAM = ["LONG", "SHORT", "PREMIUM", "FADE"]
ROW2FAM = {1: "LONG", 2: "LONG", 3: "LONG", 4: "LONG", 5: "LONG",      # 4 = 4a
           14: "SHORT", 8: "SHORT", 9: "SHORT",                        # 14 = 4b
           15: "PREMIUM", 6: "PREMIUM", 7: "PREMIUM", 12: "PREMIUM",   # 15 = 4c
           13: "FLAT"}
V10_FAM = {"BullQuiet": "LONG", "BullVol": "LONG", "Neutral": "PREMIUM", "Bear": "SHORT", "Crisis": "FLAT"}


# ------------------------------------------------------------------ features
def _tr(df):
    pc = df["close"].shift(1)
    return pd.concat([df["high"] - df["low"], (df["high"] - pc).abs(), (df["low"] - pc).abs()], axis=1).max(axis=1)


def adx14(df, n=14):
    up = df["high"].diff(); dn = -df["low"].diff()
    plus = np.where((up > dn) & (up > 0), up, 0.0); minus = np.where((dn > up) & (dn > 0), dn, 0.0)
    tr = _tr(df)
    atr = tr.ewm(alpha=1 / n, adjust=False).mean()
    pdi = 100 * pd.Series(plus, index=df.index).ewm(alpha=1 / n, adjust=False).mean() / atr
    mdi = 100 * pd.Series(minus, index=df.index).ewm(alpha=1 / n, adjust=False).mean() / atr
    dx = 100 * (pdi - mdi).abs() / (pdi + mdi)
    return dx.ewm(alpha=1 / n, adjust=False).mean()


def build_features(panel_path: Path, gamma_path: Path, cboe_path: Path) -> pd.DataFrame:
    p = pd.read_parquet(panel_path, columns=["ticker", "trade_date", "open", "high", "low", "close", "hv_20d", "atm_iv_30d", "iv_pctile_1y", "term_slope_30_90"])
    s = p[p["ticker"] == "SPY"].drop(columns="ticker").sort_values("trade_date").reset_index(drop=True)
    s["trade_date"] = pd.to_datetime(s["trade_date"])
    c = s["close"]
    e8, e13, e21 = (c.ewm(span=k, adjust=False).mean() for k in (8, 13, 21))
    s["sma50"] = c.rolling(50).mean()
    s["stack_d"] = np.where((e8 > e13) & (e13 > e21) & (e13 > e13.shift(1)) & (e21 > e21.shift(1)), 1,
                            np.where((e8 < e13) & (e13 < e21) & (e13 < e13.shift(1)) & (e21 < e21.shift(1)), -1, 0))
    s["above50"] = (c > s["sma50"]).astype(int)
    tr = _tr(s); s["atr14"] = tr.rolling(14).mean()
    s["ext_atr"] = (c - e21) / s["atr14"]
    s["zone"] = (((c <= e8) & (c >= e21)) | ((c >= e8) & (c <= e21))).astype(int)
    sd20 = c.rolling(20).std(ddof=0); atr20 = tr.rolling(20).mean()
    s["bbkc15"] = (2 * 2.0 * sd20) / (2 * 1.5 * atr20)
    s["sqz_on"] = (s["bbkc15"] < 1.0).astype(int)
    s["sqz_tier2"] = ((s["bbkc15"] < 1.0) & (s["bbkc15"] >= 2.0 / 3.0)).astype(int)     # inside 1.5×KC, outside 1.0×KC
    s["adx14"] = adx14(s)
    s["iv_rv"] = s["atm_iv_30d"] / s["hv_20d"]
    s["lr"] = np.log(c / c.shift(1))
    s["ret5_back"] = np.log(c / c.shift(5))
    # forward outcomes (from next open)
    nxt = s["open"].shift(-1)
    s["fwd_ret10"] = np.log(c.shift(-H_DIR) / nxt)
    s["fwd_ret5"] = np.log(c.shift(-H_FADE) / nxt)
    fwd_lr = s["lr"].shift(-1)
    s["fwd_rv10"] = fwd_lr[::-1].rolling(H_PREM, min_periods=H_PREM).std(ddof=1)[::-1] * ANN
    s["fwd_absmax10"] = pd.concat([(s["high"].shift(-k) / nxt - 1).abs() for k in range(1, H_DIR + 1)] + [(s["low"].shift(-k) / nxt - 1).abs() for k in range(1, H_DIR + 1)], axis=1).max(axis=1)
    # gamma (SPX complex) and CBOE
    g = pd.read_parquet(gamma_path); g = g[g["ticker"] == "SPX_CPLX"][["trade_date", "regime", "dist_zg_pct", "gamma_at_spot"]]
    g["trade_date"] = pd.to_datetime(g["trade_date"])
    s = s.merge(g, on="trade_date", how="left")
    w = pd.read_parquet(cboe_path).reset_index().rename(columns={"event_date": "trade_date"})
    w["trade_date"] = pd.to_datetime(w["trade_date"])
    w["vix_ratio"] = w["VIX"] / w["VIX3M"]
    w["vix_pctile"] = w["VIX"].rolling(252, min_periods=126).apply(lambda x: (x[:-1] < x[-1]).mean(), raw=True)
    s = s.merge(w[["trade_date", "VIX", "VIX3M", "VVIX", "SKEW", "vix_ratio", "vix_pctile"]], on="trade_date", how="left")
    s = s.rename(columns={"VIX": "vix", "VIX3M": "vix3m", "VVIX": "vvix", "SKEW": "skew"})
    # opex week: week (Mon–Fri) containing the third Friday
    d = s["trade_date"]
    third_fri = d.apply(lambda x: pd.Timestamp(x.year, x.month, 1) + pd.offsets.Week(weekday=4) * 2 + pd.DateOffset(days=(4 - pd.Timestamp(x.year, x.month, 1).weekday()) % 7))
    s["opex_week"] = ((third_fri - d).dt.days.between(0, 4) & (d.dt.weekday <= third_fri.dt.weekday)).astype(int)
    # family outcomes in daily-SD units (comparable)
    sd10 = s["atm_iv_30d"] * np.sqrt(H_DIR / 252); sd5 = s["atm_iv_30d"] * np.sqrt(H_FADE / 252)
    drift10 = s["fwd_ret10"].rolling(252, min_periods=126).mean().shift(1)   # trailing drift, known at t
    s["out_LONG"] = (s["fwd_ret10"] - drift10) / sd10
    s["out_SHORT"] = -(s["fwd_ret10"] - drift10) / sd10
    s["out_PREMIUM"] = 1.0 - s["fwd_rv10"] / s["atm_iv_30d"]
    s["out_FADE"] = (-np.sign(s["ret5_back"]) * s["fwd_ret5"]) / sd5
    s["out_FLAT"] = 0.0
    outs = s[[f"out_{f}" for f in FAM]]
    s["best_fam"] = np.where(outs.notna().all(axis=1), outs.fillna(-9).idxmax(axis=1).str.replace("out_", ""), None)
    return s


# ------------------------------------------------------------------ classifiers
def v0_row(r) -> int:
    if not np.isfinite(r["vix"]) or not np.isfinite(r["regime"]) or r["regime"] == 0:
        return -1
    if r["vix"] > 30 or (np.isfinite(r["vix_ratio"]) and r["vix_ratio"] > 1.0):
        return 13
    st, ext, t2, sq = r["stack_d"], r["ext_atr"], r["sqz_tier2"] == 1, r["sqz_on"] == 1
    ivr = r["iv_rv"] if np.isfinite(r["iv_rv"]) else 1.0
    if r["regime"] < 0:
        if st == 1: return 2
        if st == -1: return 8
        return 7 if ivr > 1.15 else 13
    if st == 1:
        if ext <= 2 and t2: return 4
        if r["zone"] == 1 and not sq: return 3
        return 1
    if st == -1:
        return 14 if t2 else 9
    if sq: return 15
    if r["adx14"] < 20 and r["vix"] < 20: return 6
    if 20 <= r["vix"] <= 30 or ivr > 1.15: return 7
    return 6


def v10_label(r) -> str:
    if not np.isfinite(r["vix"]): return "NA"
    if (np.isfinite(r["vix_ratio"]) and r["vix_ratio"] > 1.05) or (r["vix"] >= 27 and np.isfinite(r["vix_pctile"]) and r["vix_pctile"] >= 0.90):
        return "Crisis"
    if r["above50"] == 1 and r["stack_d"] >= 0:
        return "BullQuiet" if r["vix"] < 20 else "BullVol"
    if r["above50"] == 0 and r["stack_d"] <= 0:
        return "Bear"
    return "Neutral"


# ------------------------------------------------------------------ walk-forward routing test
def routing_accuracy(df, fam_col):
    ok = df[fam_col].isin(FAM)
    return float((df.loc[ok, fam_col] == df.loc[ok, "best_fam"]).mean()), int(ok.sum())


def walk_forward(df: pd.DataFrame, e_years=3, t_months=6, purge=10, seed=7):
    df = df.dropna(subset=["best_fam", "vix", "regime"]).copy()
    d0 = df["trade_date"].min(); start = d0 + pd.DateOffset(years=e_years)
    rows = []; rng = np.random.default_rng(seed)
    t0 = start
    while t0 < df["trade_date"].max():
        t1 = t0 + pd.DateOffset(months=t_months)
        is_ = df[(df["trade_date"] >= t0 - pd.DateOffset(years=e_years)) & (df["trade_date"] < t0 - pd.Timedelta(days=purge))]
        oos = df[(df["trade_date"] >= t0) & (df["trade_date"] < t1)]
        if len(oos) < 40: break
        base_fam = is_["best_fam"].value_counts().idxmax()                       # "always pick the overall best"
        table = is_.groupby("v0_row")["best_fam"].agg(lambda v: v.value_counts().idxmax())  # learned table per v0 row
        oos = oos.copy(); oos["learned_fam"] = oos["v0_row"].map(table).fillna(base_fam)
        is2 = is_.copy(); is2["learned_fam"] = is2["v0_row"].map(table)
        acc_v0, n = routing_accuracy(oos, "v0_fam"); acc_v10, _ = routing_accuracy(oos, "v10_fam")
        acc_learned, _ = routing_accuracy(oos, "learned_fam"); acc_learned_is, _ = routing_accuracy(is2, "learned_fam")
        acc_base = float((oos["best_fam"] == base_fam).mean())
        # day-block bootstrap on v0 − base (block 10)
        hits_v0 = (oos["v0_fam"] == oos["best_fam"]).values.astype(float); hits_b = (oos["best_fam"] == base_fam).values.astype(float)
        diff = hits_v0 - hits_b; nb = int(np.ceil(len(diff) / 10)); boots = []
        for _ in range(500):
            st = rng.integers(0, len(diff) - 10 + 1, size=nb); idx = (st[:, None] + np.arange(10)[None, :]).ravel()[:len(diff)]
            boots.append(diff[idx].mean())
        rows.append(dict(test_start=t0.date(), test_end=t1.date(), n=n, base_fam=base_fam, acc_base=acc_base, acc_v0=acc_v0, acc_v10=acc_v10,
                         acc_learned_oos=acc_learned, acc_learned_is=acc_learned_is, v0_minus_base=acc_v0 - acc_base,
                         ci_lo=float(np.percentile(boots, 2.5)), ci_hi=float(np.percentile(boots, 97.5))))
        t0 = t1
    return pd.DataFrame(rows)


def main(panel, gamma, cboe, out):
    s = build_features(panel, gamma, cboe)
    s["v0_row"] = s.apply(v0_row, axis=1); s["v0_fam"] = s["v0_row"].map(ROW2FAM).fillna("NA")
    s["v10"] = s.apply(v10_label, axis=1); s["v10_fam"] = s["v10"].map(V10_FAM).fillna("NA")
    s.to_parquet(out, index=False)
    pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)
    lab = s.dropna(subset=["best_fam"])
    print("== label distribution (v0 rows):"); print((lab["v0_row"].value_counts(normalize=True).sort_index() * 100).round(1).to_string())
    print("== v10.2 labels:"); print((lab["v10"].value_counts(normalize=True) * 100).round(1).to_string())
    print("== best family frequency:"); print((lab["best_fam"].value_counts(normalize=True) * 100).round(1).to_string())
    print("\n== family outcomes by v0 row (median, SD units; PREMIUM = 1 − rv/iv):")
    t = lab.groupby("v0_row").agg(n=("out_LONG", "size"), LONG=("out_LONG", "median"), SHORT=("out_SHORT", "median"), PREMIUM=("out_PREMIUM", "median"), FADE=("out_FADE", "median"),
                                  tail=("fwd_absmax10", lambda v: (v > 0.03).mean()))
    t["routed"] = t.index.map(ROW2FAM); print(t.round(3).to_string())
    print("\n== family outcomes by v10.2 label:")
    t2 = lab.groupby("v10").agg(n=("out_LONG", "size"), LONG=("out_LONG", "median"), SHORT=("out_SHORT", "median"), PREMIUM=("out_PREMIUM", "median"), FADE=("out_FADE", "median"), tail=("fwd_absmax10", lambda v: (v > 0.03).mean()))
    t2["routed"] = t2.index.map(V10_FAM); print(t2.round(3).to_string())
    wf = walk_forward(s)
    print("\n== walk-forward routing accuracy (E=3y, T=6m):"); print(wf.round(3).to_string(index=False))
    print(f"\nmean OOS: base {wf.acc_base.mean():.3f}  v0 {wf.acc_v0.mean():.3f}  v10.2 {wf.acc_v10.mean():.3f}  learned {wf.acc_learned_oos.mean():.3f} (IS {wf.acc_learned_is.mean():.3f}, WFE {wf.acc_learned_oos.mean()/wf.acc_learned_is.mean():.2f})")
    print(f"v0 beats base in {int((wf.v0_minus_base>0).sum())}/{len(wf)} windows; by >=5pp in {int((wf.v0_minus_base>=0.05).sum())}")
    wf.to_csv(str(out).replace(".parquet", "_walkforward.csv"), index=False)
    meta = {"code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()[:16], "rows": int(len(s)), "built": str(date.today())}
    Path(str(out) + ".meta.json").write_text(json.dumps(meta, indent=1))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--panel", type=Path, required=True); ap.add_argument("--gamma", type=Path, required=True); ap.add_argument("--cboe", type=Path, required=True); ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args(); main(a.panel, a.gamma, a.cboe, a.out)
