"""S8 — portfolio layer: straddle returns at three fill rungs, cross-sectional quintile sorts, and the item-(o)(3)
Goyal–Saretto replication gate (arm A5: P1 = iv_rv_gap_30d with sign −, UN-hedged ATM straddle, train block, mid, gross).

    python s8_portfolio.py test-spec
    python s8_portfolio.py conformance --a5 lake/s8/s8_a5_panel.parquet --block train    # floors, zero-bid share, drops, construction sanity — prints NO return
    python s8_portfolio.py truncate-test --quotes Q --panel P --a5 A5                        # template item (l)
    python s8_portfolio.py gate --a5 lake/s8/s8_a5_panel.parquet --block train              # the (o)(3) gate; writes a5_gate_<block>.csv/.json next to this file's parent

Conventions (identical to S7 `leg_price`): mid; 'half' = 50% of the quoted spread given up (midpoint of mid and the touch);
'touch' = full bid–ask cross. Long straddle: buy both legs at formation, sell both at the expiring pair's EOD quotes.
Short straddle: the reverse. Returns are P&L ÷ formation mid premium, so the denominator is identical across rungs.
Commission $1/contract/side → $0.04 per straddle per share-unit at every rung; the GATE number is gross at mid.
"""
from __future__ import annotations
import argparse, json, sys, tempfile
from pathlib import Path
import numpy as np, pandas as pd

BLOCKS = {"train": ("2016-07-01", "2021-12-31"), "valid": ("2022-01-01", "2024-12-31"), "holdout": ("2025-01-01", "2026-06-30")}
RUNGS = ("mid", "half", "touch")
COMMISSION = 1.0                       # $ per contract per side
PREDICTORS = {"P1": ("gs_logHVIV", +1.0), "P1_v1": ("iv_rv_gap_30d", -1.0), "P2": ("term_slope_30_90", +1.0), "P3": ("idio_vol_21d", -1.0)}   # HYPOTHESIS §3; P1 per Amendment 2 (P1_v1 = the halted original, kept for the record)
NQ, ND = 5, 10
MIN_NAMES, MIN_PER_Q, MAX_ZERO_BID = 100, 20, 0.01                                                            # HYPOTHESIS §2
GATE_BAND = (0.03, 0.30)                                                                                       # HYPOTHESIS §9 (3)
EARN_MOVE = 0.03


def leg_price(bid, ask, side: str, rung: str):
    bid, ask = np.asarray(bid, float), np.asarray(ask, float); mid = 0.5 * (bid + ask)
    if rung == "mid": return mid
    worst = bid if side == "sell" else ask
    if rung == "touch": return worst
    return 0.5 * (mid + worst)


def straddle_returns(df: pd.DataFrame, rung: str, commission: float = COMMISSION) -> tuple[pd.Series, pd.Series]:
    """(long return, short return) per row at `rung`, P&L ÷ formation mid premium. commission=0 → gross."""
    entry_mid = 0.5 * (df["c_bid"] + df["c_ask"]) + 0.5 * (df["p_bid"] + df["p_ask"])
    buy_in = leg_price(df["c_bid"], df["c_ask"], "buy", rung) + leg_price(df["p_bid"], df["p_ask"], "buy", rung)
    sell_in = leg_price(df["c_bid"], df["c_ask"], "sell", rung) + leg_price(df["p_bid"], df["p_ask"], "sell", rung)
    sell_out = leg_price(df["xc_bid"], df["xc_ask"], "sell", rung) + leg_price(df["xp_bid"], df["xp_ask"], "sell", rung)
    buy_out = leg_price(df["xc_bid"], df["xc_ask"], "buy", rung) + leg_price(df["xp_bid"], df["xp_ask"], "buy", rung)
    comm = 4.0 * commission / 100.0
    long = (sell_out - buy_in - comm) / entry_mid
    short = (sell_in - buy_out - comm) / entry_mid
    return pd.Series(long, index=df.index), pd.Series(short, index=df.index)


def eligible(df: pd.DataFrame, pred: str):
    """Rows rankable this month + the counted exclusions (HYPOTHESIS §2). Returns (eligible df, counts dict)."""
    d = df.copy()
    entry_mid = 0.5 * (d["c_bid"] + d["c_ask"]) + 0.5 * (d["p_bid"] + d["p_ask"])
    earn = (d["event_kink_days"].fillna(999) <= d["dte"]) & (d["implied_event_move"].fillna(0) >= EARN_MOVE)
    has_settle = d[["xc_bid", "xc_ask", "xp_bid", "xp_ask"]].notna().all(axis=1)
    base = d["in_universe"] & d[pred].notna() & (entry_mid > 0)
    counts = dict(candidates=int(base.sum()), earnings_excluded=int((base & earn).sum()), zero_bid_excluded=int((base & ~earn & d["zero_bid"]).sum()),
                  no_settle_excluded=int((base & ~earn & ~d["zero_bid"] & ~has_settle).sum()))
    keep = base & ~earn & ~d["zero_bid"] & has_settle
    counts["eligible"] = int(keep.sum()); counts["zero_bid_share_of_selected"] = float((base & ~earn & d["zero_bid"]).sum() / max(1, (base & ~earn).sum()))
    return d[keep], counts, d[base & ~earn & ~d["zero_bid"] & ~has_settle]


def assign_buckets(d: pd.DataFrame, pred: str, sign: float) -> pd.DataFrame:
    """Per formation month: winsorize 1/99, score = sign × predictor, rank(method='first') → quintile 1..5 and decile 1..10 (5/10 = long end)."""
    parts = []
    for _, g in d.groupby("formation"):
        x = g[pred].clip(lower=g[pred].quantile(0.01), upper=g[pred].quantile(0.99)) * sign
        r = x.rank(method="first"); n = len(g)
        parts.append(g.assign(score=x, q=np.ceil(r / n * NQ).astype(int).clip(1, NQ), dec=np.ceil(r / n * ND).astype(int).clip(1, ND)))
    return pd.concat(parts)


def month_ok(g: pd.DataFrame) -> bool:
    return len(g) >= MIN_NAMES and g["q"].value_counts().min() >= MIN_PER_Q and g["q"].nunique() == NQ


def portfolio(d: pd.DataFrame, rung: str, commission: float, weight: str | None = None) -> pd.DataFrame:
    """Per-month long (Q5) and short (Q1) portfolio returns and the spread; weight None = equal, 'dvol21' = value."""
    lo, sh = straddle_returns(d, rung, commission); d = d.assign(r_long=lo, r_short=sh)
    rows = []
    for f, g in d.groupby("formation"):
        w = g[weight] if weight else pd.Series(1.0, index=g.index)
        q5, q1 = g[g["q"] == NQ], g[g["q"] == 1]
        l = np.average(q5["r_long"], weights=w.loc[q5.index]); s = np.average(q1["r_short"], weights=w.loc[q1.index])
        rows.append(dict(formation=f, n=len(g), long_q5=l, short_q1=s, spread=l + s, all_long=np.average(g["r_long"], weights=w)))
    return pd.DataFrame(rows)


def tstats(x: pd.Series) -> dict:
    x = x.dropna(); n = len(x); m = float(x.mean()); sd = float(x.std(ddof=1)) if n > 1 else np.nan
    return dict(n=n, mean=m, sd=sd, t=(m / (sd / np.sqrt(n))) if n > 1 and sd > 0 else np.nan, share_pos=float((x > 0).mean()), min=float(x.min()), max=float(x.max()))


def run_sort(a5: pd.DataFrame, block: str, pred_key: str = "P1") -> dict:
    pred, sign = PREDICTORS[pred_key]
    d0, d1 = BLOCKS[block]
    d = a5[(a5["formation"] >= d0) & (a5["formation"] <= d1)]
    el, counts, dropped = eligible(d, pred)
    if counts["zero_bid_share_of_selected"] > MAX_ZERO_BID:
        sys.exit(f"HALT: zero-bid selected legs {counts['zero_bid_share_of_selected']:.2%} > {MAX_ZERO_BID:.0%} (HYPOTHESIS §2) — mark convention undecided")
    b = assign_buckets(el, pred, sign)
    ok = pd.Series({f: month_ok(g) for f, g in b.groupby("formation")}); good = ok[ok].index
    b = b[b["formation"].isin(good)]
    out = dict(block=block, predictor=pred, sign=sign, counts=counts, months_total=int(d["formation"].nunique()), months_ranked=int(len(good)),
               months_excluded_floors=int((~ok).sum()), names_per_month=dict(min=int(b.groupby("formation").size().min()), median=float(b.groupby("formation").size().median()), max=int(b.groupby("formation").size().max())))
    series = {}
    for rung in RUNGS:
        for wname, w in [("ew", None), ("vw", "dvol21")]:
            p = portfolio(b, rung, COMMISSION, w); series[f"{rung}_{wname}"] = p
            out[f"spread_{rung}_{wname}"] = tstats(p["spread"])
    g = portfolio(b, "mid", 0.0, None); series["mid_gross_ew"] = g
    out["spread_mid_gross_ew"] = tstats(g["spread"]); out["all_names_long_mid_gross_ew"] = tstats(g["all_long"])
    gv = portfolio(b, "mid", 0.0, "dvol21"); out["spread_mid_gross_vw"] = tstats(gv["spread"])
    # quintile / decile means at mid gross (long returns), monotonicity
    lo, _ = straddle_returns(b, "mid", 0.0); bb = b.assign(r=lo)
    qm = bb.groupby(["formation", "q"])["r"].mean().unstack().mean(); dm = bb.groupby(["formation", "dec"])["r"].mean().unstack().mean()
    out["quintile_means_mid_gross"] = {int(k): float(v) for k, v in qm.items()}; out["decile_means_mid_gross"] = {int(k): float(v) for k, v in dm.items()}
    out["spearman_q"] = float(pd.Series(qm.values).corr(pd.Series(range(1, NQ + 1)), method="spearman")); out["q4_minus_q2"] = float(qm[4] - qm[2]); out["d10_minus_d1"] = float(dm[ND] - dm[1])
    # per-year and concentration (kill #7) on the mid-gross EW spread
    g["year"] = pd.to_datetime(g["formation"]).dt.year; out["by_year_mid_gross_ew"] = {int(y): float(v) for y, v in g.groupby("year")["spread"].mean().items()}
    tot = g["spread"].sum(); out["max_month_share"] = float(g["spread"].max() / tot) if tot > 0 else None
    contrib = bb[bb["q"].isin([1, NQ])].assign(c=lambda x: np.where(x["q"] == NQ, x["r"], -x["r"]) / x.groupby("formation")["q"].transform(lambda s: (s == NQ).sum())).groupby("ticker")["c"].sum()
    out["max_name_share"] = float(contrib.max() / contrib.sum()) if contrib.sum() > 0 else None
    # dropped cohort (no settle quote) under the fallback measure = intrinsic from the unadjusted bar close (HORIZON §4.4)
    if len(dropped) and "close_x" in dropped:
        em = 0.5 * (dropped["c_bid"] + dropped["c_ask"]) + 0.5 * (dropped["p_bid"] + dropped["p_ask"])
        fb = ((dropped["close_x"] - dropped["strike"]).abs() - em) / em
        out["dropped_no_settle_fallback"] = dict(n=int(len(dropped)), n_with_close=int(fb.notna().sum()), mean=float(fb.mean()), median=float(fb.median()), share_pos=float((fb > 0).mean()))
    return out, series


def gate(a5_path: Path, block: str, outdir: Path) -> None:
    a5 = pd.read_parquet(a5_path); a5["formation"] = pd.to_datetime(a5["formation"])
    out, series = run_sort(a5, block, "P1")
    m = out["spread_mid_gross_ew"]["mean"]; lo, hi = GATE_BAND
    out["gate"] = dict(band=GATE_BAND, value=m, verdict="PASS" if lo <= m <= hi else "HALT")
    series["mid_gross_ew"].to_csv(outdir / f"a5_gate_{block}_{out['predictor']}.csv", index=False)
    (outdir / f"a5_gate_{block}_{out['predictor']}.json").write_text(json.dumps(out, indent=1, default=float))
    print(json.dumps(out, indent=1, default=float))
    print(f"\n== A5 gate ({block}, P1 = {out['predictor']} sign {out['sign']:+.0f}, un-hedged straddle, EW, mid, gross): Q5−Q1 = {m:+.4f}/mo  band [{lo:+.2f}, {hi:+.2f}]  → {out['gate']['verdict']}")


def conformance(a5_path: Path, block: str) -> None:
    a5 = pd.read_parquet(a5_path); a5["formation"] = pd.to_datetime(a5["formation"])
    d0, d1 = BLOCKS[block]; d = a5[(a5["formation"] >= d0) & (a5["formation"] <= d1)]
    pred, sign = PREDICTORS["P1"]; el, counts, dropped = eligible(d, pred); b = assign_buckets(el, pred, sign)
    ok = pd.Series({f: month_ok(g) for f, g in b.groupby("formation")})
    print(f"== S8 conformance — block {block} {d0}..{d1} (no return printed)")
    print("rows", len(d), "| months", d["formation"].nunique(), "| counts", counts)
    print("months passing floors (≥100 names, ≥20/quintile):", int(ok.sum()), "of", len(ok), "| excluded:", [str(x.date()) for x in ok[~ok].index][:12])
    n = b.groupby("formation").size(); print("names per ranked month: min", int(n.min()), "median", float(n.median()), "max", int(n.max()))
    print("dte distribution:", el["dte"].value_counts().sort_index().to_dict())
    print("selected call delta: median %.3f, p5 %.3f, p95 %.3f" % tuple(el["c_delta"].quantile([.5, .05, .95])))
    em = 0.5 * (el["c_bid"] + el["c_ask"]) + 0.5 * (el["p_bid"] + el["p_ask"])
    print("straddle premium / spot_pcp: median %.3f, p5 %.3f, p95 %.3f" % tuple((em / el["spot_pcp"]).quantile([.5, .05, .95])))
    print("relative quoted spread at entry (ask−bid)/mid: median %.3f, p90 %.3f" % tuple(((el["c_ask"] - el["c_bid"] + el["p_ask"] - el["p_bid"]) / em).quantile([.5, .9])))
    if "close" in el: print("|spot_pcp/close − 1| median %.4f, p95 %.4f" % tuple((el["spot_pcp"] / el["close"] - 1).abs().quantile([.5, .95])))
    if "close_x" in el:
        xm = 0.5 * (el["xc_bid"] + el["xc_ask"]) + 0.5 * (el["xp_bid"] + el["xp_ask"]); intr = (el["close_x"] - el["strike"]).abs()
        print("settlement mark vs intrinsic-from-bar-close (per share): median |diff| %.3f, p90 %.3f (snapshot-time gap, not a return)" % tuple((xm - intr).abs().quantile([.5, .9])))
        print("   the same gap ÷ spot_pcp: median %.4f, p90 %.4f | ÷ entry premium: median %.3f, p90 %.3f" % (*((xm - intr).abs() / el["spot_pcp"]).quantile([.5, .9]), *((xm - intr).abs() / em).quantile([.5, .9])))
    print("predictor P1 (%s, sign %+.0f) cross-sectional: median %.3f, IQR %.3f..%.3f" % (pred, sign, el[pred].median(), el[pred].quantile(.25), el[pred].quantile(.75)))


def truncate_test(quotes: Path, panel: Path, a5_path: Path, days: int = 60) -> None:
    sys.path.insert(0, str(Path(__file__).parent)); import s8_panel as sp
    full = pd.read_parquet(a5_path); full["formation"] = pd.to_datetime(full["formation"]); full["target_expiry"] = pd.to_datetime(full["target_expiry"])
    td = sp.panel_trading_days(panel); cut = td[-days - 1]
    with tempfile.TemporaryDirectory() as tmp:
        q = pd.read_parquet(quotes); q = q[pd.to_datetime(q["trade_date"]) <= cut]; qp = Path(tmp) / "q.parquet"; q.to_parquet(qp, index=False)
        p = pd.read_parquet(panel); p = p[pd.to_datetime(p["trade_date"]) <= cut]; pp = Path(tmp) / "p.parquet"; p.to_parquet(pp, index=False)
        op = Path(tmp) / "a5.parquet"; sp.build(qp, pp, op, cal_days=panel); tr = pd.read_parquet(op)     # calendar from the full day-list (public holiday calendar, not data); tr["formation"] = pd.to_datetime(tr["formation"]); tr["target_expiry"] = pd.to_datetime(tr["target_expiry"])
    key = ["ticker", "formation"]
    settled = full[full["target_expiry"] <= cut].set_index(key).sort_index(); trs = tr[tr["target_expiry"] <= cut].set_index(key).sort_index()
    same_rows = settled.index.equals(trs.index); same_vals = same_rows and settled.astype(str).equals(trs[settled.columns].astype(str))
    open_ = full[(full["formation"] <= cut) & (full["target_expiry"] > cut)].set_index(key).sort_index(); tro = tr[(tr["formation"] <= cut) & (tr["target_expiry"] > cut)].set_index(key).sort_index()
    fcols = [c for c in full.columns if c not in key and not c.startswith("x") and c != "close_x"]
    open_same = open_.index.equals(tro.index) and open_[fcols].astype(str).equals(tro[fcols].astype(str))
    print(f"truncate-test: cut {cut.date()} | settled rows {len(settled)} identical: {same_vals} | open-hold formation rows {len(open_)} identical: {open_same}")
    if not (same_vals and open_same): sys.exit("LOOK-AHEAD: truncated rebuild differs")


def test_spec() -> None:
    rng = np.random.default_rng(3)
    def month(f, n=120, gap=None, settle_mult=None):
        gap = np.linspace(-0.20, 0.20, n) if gap is None else gap
        # entry: straddle quotes 10.00 mid with 0.20 spread on each leg; exit value falls with the gap (cheap names pay off)
        exit_val = 12.0 - 10.0 * gap if settle_mult is None else settle_mult
        return pd.DataFrame(dict(ticker=[f"T{i}" for i in range(n)], formation=pd.Timestamp(f), target_expiry=pd.Timestamp(f) + pd.Timedelta(days=28), dte=28, in_universe=True,
                                 close=100.0, dvol21=1e8, iv_rv_gap_30d=gap, gs_logHVIV=-np.asarray(gap), hv_252d=0.3, term_slope_30_90=0.0, idio_vol_21d=0.3, event_kink_days=np.nan, implied_event_move=np.nan,
                                 strike=100.0, c_bid=4.9, c_ask=5.1, p_bid=4.9, p_ask=5.1, c_delta=0.5, p_delta=-0.5, c_iv=.3, p_iv=.3, zero_bid=False, n_strikes=30,
                                 xc_bid=exit_val - 0.05, xc_ask=exit_val + 0.05, xp_bid=0.0, xp_ask=0.01, spot_pcp=100.0, close_x=100.0 + exit_val))
    a = pd.concat([month("2018-01-19"), month("2018-02-16")], ignore_index=True)
    # 1. sign −: the most NEGATIVE gap (cheapest implied) must sit in Q5 = the long end; the most positive in Q1
    el, counts, _ = eligible(a, "iv_rv_gap_30d"); b = assign_buckets(el, "iv_rv_gap_30d", -1.0)
    assert b.loc[b["iv_rv_gap_30d"].idxmin(), "q"] == NQ and b.loc[b["iv_rv_gap_30d"].idxmax(), "q"] == 1
    assert (b.groupby(["formation", "q"]).size() == 24).all()                                             # equal buckets, no ties lost
    bp = assign_buckets(eligible(a, "gs_logHVIV")[0], "gs_logHVIV", +1.0)
    assert bp.loc[bp["gs_logHVIV"].idxmax(), "q"] == NQ and bp.loc[bp["gs_logHVIV"].idxmin(), "q"] == 1        # Amendment 2: sign + puts the highest HV/IV in Q5 (the long end)
    assert (bp.sort_values("ticker")["q"].values == b.sort_values("ticker")["q"].values).all()                   # and reproduces the same buckets as the old sign-minus gap on this synthetic panel
    # 2. ties: identical predictor values still fill equal buckets deterministically (rank method='first')
    t = month("2018-03-16", gap=np.repeat(0.05, 120)); bt = assign_buckets(eligible(t, "iv_rv_gap_30d")[0], "iv_rv_gap_30d", -1.0); assert (bt["q"].value_counts() == 24).all()
    # 3. rung arithmetic on a long: touch < half < mid; gross mid > mid with commission; short = −long at mid gross
    lo_m, sh_m = straddle_returns(b, "mid", 0.0); lo_c, _ = straddle_returns(b, "mid"); lo_h, _ = straddle_returns(b, "half"); lo_t, _ = straddle_returns(b, "touch")
    assert (lo_t < lo_h).all() and (lo_h < lo_c).all() and (lo_c < lo_m).all() and np.allclose(sh_m, -lo_m)
    r0 = b.iloc[0]; assert np.isclose(lo_m.iloc[0], ((r0.xc_bid + r0.xc_ask) / 2 + (r0.xp_bid + r0.xp_ask) / 2 - 10.0) / 10.0)
    # 4. spread sign: cheap names pay off more → Q5−Q1 > 0 at mid gross, and the spread equals mean(Q5) − mean(Q1) exactly
    p = portfolio(b, "mid", 0.0); m0 = b[b["formation"] == p["formation"].iloc[0]]
    assert (p["spread"] > 0).all() and np.isclose(p["spread"].iloc[0], lo_m[m0[m0.q == NQ].index].mean() - lo_m[m0[m0.q == 1].index].mean())
    # 5. identity: exit quotes == entry quotes → mid-gross spread 0, costed rungs negative
    z = month("2018-04-20"); z[["xc_bid", "xc_ask", "xp_bid", "xp_ask"]] = z[["c_bid", "c_ask", "p_bid", "p_ask"]].values
    bz = assign_buckets(eligible(z, "iv_rv_gap_30d")[0], "iv_rv_gap_30d", -1.0)
    assert np.isclose(portfolio(bz, "mid", 0.0)["spread"].iloc[0], 0.0) and portfolio(bz, "half", COMMISSION)["spread"].iloc[0] < 0 and portfolio(bz, "touch", COMMISSION)["spread"].iloc[0] < 0
    # 6. NEGATIVE: a zero-bid selected leg, a missing settlement quote, an earnings name and an out-of-universe name are excluded (counted), never ranked
    n = month("2018-05-18"); n.loc[0, "zero_bid"] = True; n.loc[1, ["xc_bid", "xc_ask"]] = np.nan; n.loc[2, ["event_kink_days", "implied_event_move"]] = [10, 0.05]; n.loc[3, "in_universe"] = False
    eln, cn, dropped = eligible(n, "iv_rv_gap_30d")
    assert len(eln) == 116 and cn == dict(candidates=119, earnings_excluded=1, zero_bid_excluded=1, no_settle_excluded=1, eligible=116, zero_bid_share_of_selected=1 / 118) and len(dropped) == 1
    assert not set(["T0", "T1", "T2", "T3"]) & set(assign_buckets(eln, "iv_rv_gap_30d", -1.0)["ticker"])
    # 7. floors: a 90-name month is not ranked
    s = month("2018-06-15", n=90); bs = assign_buckets(eligible(s, "iv_rv_gap_30d")[0], "iv_rv_gap_30d", -1.0); assert not month_ok(bs)
    # 8. halt: > 1% zero-bid selected legs stops the run before any return
    h = month("2018-07-20"); h.loc[:2, "zero_bid"] = True; h["formation"] = pd.Timestamp("2018-07-20")
    try: run_sort(h, "train"); raise AssertionError("halt did not fire")
    except SystemExit as e: assert "HALT" in str(e)
    print("test-spec OK: 8 groups, 19 assertions (4 negative)")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("test-spec")
    c = sub.add_parser("conformance"); c.add_argument("--a5", type=Path, required=True); c.add_argument("--block", choices=BLOCKS, default="train")
    t = sub.add_parser("truncate-test"); t.add_argument("--quotes", type=Path, required=True); t.add_argument("--panel", type=Path, required=True); t.add_argument("--a5", type=Path, required=True)
    g = sub.add_parser("gate"); g.add_argument("--a5", type=Path, required=True); g.add_argument("--block", choices=BLOCKS, default="train"); g.add_argument("--i-have-frozen-variants", action="store_true")
    ns = ap.parse_args()
    if ns.cmd == "test-spec": test_spec()
    elif ns.cmd == "conformance": conformance(ns.a5, ns.block)
    elif ns.cmd == "truncate-test": truncate_test(ns.quotes, ns.panel, ns.a5)
    else:
        if ns.block == "holdout" and not ns.i_have_frozen_variants: sys.exit("Refusing to open the holdout: operator only, with a ledger row")
        gate(ns.a5, ns.block, Path(__file__).resolve().parent.parent)
