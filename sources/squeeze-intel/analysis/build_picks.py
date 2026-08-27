"""Flatten every pick in the Squeeze Intel nightly JSON archive into picks.csv.

Usage: python3 build_picks.py
Reads  ../raw/*.json ; writes ./picks.csv and ./schema_diff.md
"""
import glob
import json
import os
import re
from collections import defaultdict

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "..", "raw")

FLOW_MAP = {"BULL": "BULL", "MIXED": "MIXED", "QUIET": "QUIET"}


def norm_flow(s):
    """'🟢 BULL' / 'BULL' / '🟡 MIXED ⚠️' -> BULL / MIXED / QUIET."""
    if s is None:
        return None
    for k in FLOW_MAP:
        if k in s:
            return k
    return s.strip()


def flatten_pick(p, meta):
    g = p.get("grading", {}) or {}
    sq = p.get("squeeze", {}) or {}
    os_ = p.get("options_structure", {}) or {}
    row = dict(meta)
    row.update(
        ticker=p.get("ticker"),
        sector=p.get("sector"),
        spot=p.get("spot"),
        chg_pct=p.get("chg_pct"),
        market_cap=p.get("market_cap"),
        weekly_options=p.get("weekly_options"),
        source=p.get("source"),
        display_only=p.get("display_only"),
        intraday_badge=p.get("intraday_badge"),
        grade=g.get("grade"),
        score=g.get("score"),
        grade_overridden=g.get("grade_overridden"),
        override_reason=g.get("override_reason"),
        squeeze_status=sq.get("squeeze_status"),
        compress=sq.get("compress"),
        pct_52w_range=sq.get("pct_52w_range"),
        short_float=sq.get("short_float"),
    )
    for tf in ("sqz_d", "sqz_w", "sqz_m"):
        blk = sq.get(tf, {}) or {}
        for k in ("compression", "state_low", "state_med", "state_high", "bars_low", "bars_med", "bars_high"):
            row[f"{tf}_{k}"] = blk.get(k)
    for k in ("atm_iv", "iv_hv", "skew", "skew_pts", "net_gex", "max_gex", "gex_dir", "gamma_flip",
              "cwall", "cwall_oi", "pwall", "pwall_oi", "magnet", "pc_vol", "cp_oi", "exp_mv", "exp_mv_pct"):
        row[k] = os_.get(k)
    row["flow_raw"] = (p.get("flow") or {}).get("flow")
    row["flow"] = norm_flow(row["flow_raw"])
    row["er_days"] = (p.get("earnings") or {}).get("er_days")
    tr = p.get("trade") or {}
    row["trade_structure"] = tr.get("structure") or (p.get("deep_dive") or {}).get("structure")
    row["tos_order"] = tr.get("tos_order")
    rr = tr.get("risk_reward") or {}
    for k in ("expiry", "basis", "debit", "width", "rr_to_max", "rr_to_target", "target_price", "wide_debit_flag"):
        row[f"rr_{k}"] = rr.get(k)
    row["verdict"] = tr.get("verdict")
    # derived
    spot = row["spot"]
    mv = row["exp_mv"]
    if spot is not None and mv:
        row["cwall_dist_mv"] = (row["cwall"] - spot) / mv if row["cwall"] is not None else None
        row["pwall_dist_mv"] = (spot - row["pwall"]) / mv if row["pwall"] is not None else None
        row["gflip_dist_mv"] = (spot - row["gamma_flip"]) / mv if row["gamma_flip"] is not None else None
    else:
        row["cwall_dist_mv"] = row["pwall_dist_mv"] = row["gflip_dist_mv"] = None
    row["spot_above_cwall"] = (spot is not None and row["cwall"] is not None and spot > row["cwall"])
    row["spot_below_pwall"] = (spot is not None and row["pwall"] is not None and spot < row["pwall"])
    row["spot_above_gflip"] = None if (spot is None or row["gamma_flip"] is None) else (spot > row["gamma_flip"])
    row["net_gex_pos"] = None if row["net_gex"] is None else int(row["net_gex"] > 0)
    row["min_compression"] = min(x for x in (row["sqz_d_compression"], row["sqz_w_compression"], row["sqz_m_compression"]) if x is not None) if any(
        row[f"{tf}_compression"] is not None for tf in ("sqz_d", "sqz_w", "sqz_m")) else None
    row["sum_compression"] = sum(x for x in (row["sqz_d_compression"], row["sqz_w_compression"], row["sqz_m_compression"]) if x is not None)
    row["n_tf_on"] = (row["squeeze_status"] or "").count(":On")
    return row


def paths(o, prefix="", acc=None):
    if acc is None:
        acc = set()
    if isinstance(o, dict):
        for k, v in o.items():
            p = f"{prefix}.{k}" if prefix else k
            acc.add(p)
            paths(v, p, acc)
    elif isinstance(o, list):
        for v in o[:100]:
            paths(v, prefix + "[]", acc)
    return acc


def main():
    rows = []
    byver = defaultdict(set)
    nfiles = defaultdict(int)
    for f in sorted(glob.glob(os.path.join(RAW, "*.json"))):
        d = json.load(open(f))
        ver = d["schema_version"]
        nfiles[ver] += 1
        byver[ver] |= paths(d)
        meta = dict(scan_date=d["scan_date"], schema_version=ver, generated_at=d.get("generated_at"),
                    n_picks=d["counts"].get("picks"), n_published=d["counts"].get("published_picks"),
                    vix=(d.get("market", {}).get("vix") or {}).get("close"))
        for p in d["picks"]:
            rows.append(flatten_pick(p, meta))
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(HERE, "picks.csv"), index=False)

    # schema diff doc
    vers = sorted(byver)
    allp = sorted(set().union(*byver.values()))
    lines = ["# Schema key differences across versions", "",
             "Files per version: " + ", ".join(f"{v}: {nfiles[v]}" for v in vers), "",
             "| key path | " + " | ".join(vers) + " |", "|---|" + "---|" * len(vers)]
    for p in allp:
        pres = [p in byver[v] for v in vers]
        if not all(pres):
            lines.append(f"| `{p}` | " + " | ".join("Y" if x else "-" for x in pres) + " |")
    open(os.path.join(HERE, "schema_diff.md"), "w").write("\n".join(lines) + "\n")

    print("rows", len(df))
    print(df.groupby(["schema_version", "source"]).size())
    print(pd.crosstab(df["grade"], df["schema_version"], margins=True))
    print(pd.crosstab(df[df.source == "scanner"]["grade"], df[df.source == "scanner"]["schema_version"], margins=True))


if __name__ == "__main__":
    main()
