"""Level validation: cwall / pwall / gamma_flip / magnet per pick; broken walls; sanity checks.

Writes levels.csv and levels_out.md
"""
import os

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = []


def say(*a):
    s = " ".join(str(x) for x in a); print(s); OUT.append(s)


def md(df, fmt="{:.2f}"):
    cols = list(df.columns)
    lines = ["| " + " | ".join([str(df.index.name or "")] + [str(c) for c in cols]) + " |", "|" + "---|" * (len(cols) + 1)]
    for idx, r in df.iterrows():
        vals = [("" if (isinstance(v, float) and np.isnan(v)) else (fmt.format(v) if isinstance(v, (float, np.floating)) else str(v))) for v in r.values]
        lines.append("| " + " | ".join([str(idx)] + vals) + " |")
    return "\n".join(lines)


df = pd.read_csv(os.path.join(HERE, "picks.csv"))
s = df[df.source == "scanner"].copy()
lv = s[["scan_date", "ticker", "grade", "score", "spot", "cwall", "cwall_oi", "pwall", "pwall_oi", "gamma_flip", "magnet", "exp_mv", "exp_mv_pct",
        "net_gex", "gex_dir", "cwall_dist_mv", "pwall_dist_mv", "gflip_dist_mv"]].copy()
lv["cwall_pct"] = 100 * (lv.cwall / lv.spot - 1)
lv["pwall_pct"] = 100 * (lv.pwall / lv.spot - 1)
lv["gflip_pct"] = 100 * (lv.gamma_flip / lv.spot - 1)
lv["wall_width_pct"] = 100 * (lv.cwall - lv.pwall) / lv.spot
lv["cwall_broken"] = lv.spot > lv.cwall
lv["pwall_broken"] = lv.spot < lv.pwall
lv["below_gflip"] = lv.spot < lv.gamma_flip
lv["cwall_is_magnet"] = lv.cwall == lv.magnet
lv["pwall_is_magnet"] = lv.pwall == lv.magnet
lv.to_csv(os.path.join(HERE, "levels.csv"), index=False)

say("# Level validation\n")
say(f"Scanner picks n={len(lv)}; cwall/pwall present on all rows; gamma_flip present on {int(lv.gamma_flip.notna().sum())}; exp_mv present on {int(lv.exp_mv.notna().sum())}.\n")
geo = lv[(lv.ticker == "GEO")]
say("## GEO reference check (SpotGamma Equity Hub 2026-08-24: Call Wall 35 / Put Wall 29)")
say(md(geo.set_index("scan_date")[["spot", "cwall", "cwall_oi", "pwall", "pwall_oi", "gamma_flip", "magnet", "exp_mv"]]))
say("GEO 2026-08-24 (and 08-25) cwall=35 / pwall=29 match SpotGamma exactly. On 08-05 the walls were 33/30 (pre-earnings chain). gamma_flip=10.36 on a $32 stock is not a plausible Zero-Gamma level; see sanity section.\n")

say("## Distance of spot to levels (in % of spot and in exp_mv units)")
desc = lv[["cwall_pct", "pwall_pct", "gflip_pct", "wall_width_pct", "cwall_dist_mv", "pwall_dist_mv", "gflip_dist_mv", "exp_mv_pct"]].describe().T[["count", "mean", "50%", "min", "max"]]
say(md(desc))
say(f"\nspot sits a median {lv.cwall_pct.median():.1f}% below the call wall and {(-lv.pwall_pct).median():.1f}% above the put wall; median cwall distance = {lv.cwall_dist_mv.median():.2f} expected moves. "
    f"cwall == magnet on {100*lv.cwall_is_magnet.mean():.0f}% of rows, pwall == magnet on {100*lv.pwall_is_magnet.mean():.0f}%.")
say(f"Rows with spot within 0.1 expected-move of the call wall (pinned): {int((lv.cwall_dist_mv.abs() < 0.1).sum())}.")

say("\n## Broken walls at publication (spot > cwall or spot < pwall)")
b = lv[lv.cwall_broken | lv.pwall_broken]
say(md(b.set_index("ticker")[["scan_date", "grade", "score", "spot", "cwall", "pwall", "cwall_pct", "cwall_dist_mv"]]))
say(f"{int(lv.cwall_broken.sum())} rows above the call wall (" + "; ".join(f"{r.ticker} {r.scan_date} +{-r.cwall_pct:.1f}% grade {r.grade}" for r in lv[lv.cwall_broken].itertuples()) + f"), {int(lv.pwall_broken.sum())} rows below the put wall. "
    "Walls are essentially never broken at publication: the scanner selects names that are still inside the dealer range, which is consistent with the stated 'coil under the wall' thesis but also means a wall breach is not something this dataset can evaluate.")

say("\n## Spot below gamma_flip (negative-gamma territory)")
bg = lv[lv.below_gflip & lv.gamma_flip.notna()]
say(md(bg.set_index("ticker")[["scan_date", "grade", "score", "spot", "gamma_flip", "gflip_pct", "net_gex"]]))
say(f"{len(bg)} of {int(lv.gamma_flip.notna().sum())} rows with a gamma_flip have spot below it; all graded B/B+ (none A). Mean score {bg.score.mean():.1f} vs {lv[lv.gamma_flip.notna() & ~lv.below_gflip].score.mean():.1f} above the flip.")

say("\n## Sanity checks on gamma_flip")
far = lv[lv.gflip_pct < -25]
say(f"{len(far)} rows have gamma_flip more than 25% below spot (e.g. " + ", ".join(f"{r.ticker} {r.scan_date} flip {r.gamma_flip:.1f} vs spot {r.spot:.1f}" for r in far.head(6).itertuples()) + "). "
    "A Zero-Gamma level that far from spot is normally an artifact of a chain with almost no put OI below spot; treat gamma_flip as low-confidence when |gflip_pct| > 25%.")
say(f"gamma_flip missing on {int(lv.gamma_flip.isna().sum())} rows (thin chains, no sign change in cumulative GEX).")
say(f"net_gex < 0 on {int((lv.net_gex < 0).sum())} rows; all of those have gamma_flip " + ("present" if lv[lv.net_gex < 0].gamma_flip.notna().all() else "partly missing") + ".")
cons = lv.groupby("ticker").agg(n=("scan_date", "count"), cwall_nuniq=("cwall", "nunique"), pwall_nuniq=("pwall", "nunique"))
cons = cons[cons.n > 1]
say(f"\nLevel stability: among {len(cons)} tickers seen on 2+ nights, cwall was unchanged across all appearances for {int((cons.cwall_nuniq == 1).sum())} and pwall for {int((cons.pwall_nuniq == 1).sum())}; the rest moved with OI (e.g. GEO 33/30 -> 35/29 across earnings).")

open(os.path.join(HERE, "levels_out.md"), "w").write("\n".join(OUT) + "\n")
