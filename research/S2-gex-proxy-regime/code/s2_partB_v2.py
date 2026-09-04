"""S2 part (B)-v2 — S1b-v2 (taught) squeeze fires below vs above proxy Zero Gamma. Registered 2026-09-04 (HYPOTHESIS Amendment 2).
    python s2_partB_v2.py --events <s1b2_events.parquet> --regime data/s2_gamma_regime.parquet --out s2_partB_v2_fires_by_regime.csv
"""
import argparse, sys
import numpy as np, pandas as pd
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "S1b-v2-squeeze-fire-taught" / "code"))
from s1b2_fire import lockout, bboot, BLOCKS, TB_UP, TB_DN

def run(events, regime, out):
    df = pd.read_parquet(events); df["trade_date"] = pd.to_datetime(df["trade_date"])
    rg = pd.read_parquet(regime); rg["trade_date"] = pd.to_datetime(rg["trade_date"])
    rg = rg[rg["ticker"] == "SPX_CPLX"][["trade_date", "regime"]]
    df = df.merge(rg, on="trade_date", how="left")
    df = df[(df["trade_date"] >= BLOCKS["train"][0]) & (df["trade_date"] <= BLOCKS["valid"][1]) & df["regime"].isin([-1, 1])].copy()
    df["year"] = df["trade_date"].dt.year
    df["adj10"] = df["dir"] * (df["ret10"] - df["umed10"]); df["raw10"] = df["dir"] * df["ret10"]
    base = df["in_universe"] & ~df["ern_excl"] & (df["dir"] != 0) & df["fire"]
    arms = {"F3_ideal": base & df["ideal_in_run"],
            "F1": base,
            "F2": base & (((df["dir"] > 0) & df["stack_bull"]) | ((df["dir"] < 0) & df["stack_bear"]))}
    rows = []
    for name, flag in arms.items():
        sel = lockout(df, flag); e = df[sel].dropna(subset=["tb"])
        for side, s in [("bull", e[e["dir"] > 0]), ("bear", e[e["dir"] < 0]), ("all", e)]:
            neg, pos = s[s["regime"] == -1], s[s["regime"] == 1]
            if len(neg) < 30 or len(pos) < 30: continue
            pn, pp = (neg["tb"] > 0).mean(), (pos["tb"] > 0).mean()
            # day-block bootstrap of the difference: resample days within each regime bucket (block = 10)
            dn = neg.groupby("trade_date")["tb"].apply(lambda x: (x > 0).mean()); dp = pos.groupby("trade_date")["tb"].apply(lambda x: (x > 0).mean())
            rng = np.random.default_rng(7); B = 1000; diffs = np.empty(B)
            def bs(x, blk=10):
                x = x.values; n = len(x); nb = int(np.ceil(n / blk)); st = rng.integers(0, max(1, n - blk + 1), size=nb)
                return x[(st[:, None] + np.arange(blk)[None, :]).ravel()[:n]].mean()
            for k in range(B): diffs[k] = bs(dn) - bs(dp)
            lo, hi = np.percentile(diffs, [2.5, 97.5])
            yrs = s.groupby(["year", "regime"])["tb"].apply(lambda x: (x > 0).mean()).unstack()
            yrs_neg_gt = int((yrs[-1] > yrs[1]).sum()) if -1 in yrs and 1 in yrs else 0
            rows.append({"arm": name, "side": side, "n_neg": len(neg), "n_pos": len(pos), "p_up_neg": pn, "p_up_pos": pp,
                         "diff_pp": 100 * (pn - pp), "ci": f"[{100*lo:+.1f},{100*hi:+.1f}]", "yrs_neg_gt": f"{yrs_neg_gt}/{len(yrs)}",
                         "adj10_neg_bp": 1e4 * neg["adj10"].median(), "adj10_pos_bp": 1e4 * pos["adj10"].median(),
                         "mfe_neg": neg["mfe_up"].where(neg["dir"] > 0, neg["mae_up"]).median() if side != "all" else np.nan,
                         "raw10_neg_bp": 1e4 * neg["raw10"].median(), "raw10_pos_bp": 1e4 * pos["raw10"].median()})
    res = pd.DataFrame(rows); pd.set_option("display.width", 250)
    print(res.to_string(index=False, float_format=lambda v: f"{v:.3f}")); res.to_csv(out, index=False); print("written", out)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--events", type=Path, required=True); ap.add_argument("--regime", type=Path, required=True); ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args(); run(a.events, a.regime, a.out)
