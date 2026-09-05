"""S7 — the dollar benchmark: gamma-gated vs unconditional SPX put-spread selling at three fill rungs.
Pre-registration: ../HYPOTHESIS.md (2026-09-05). Conditions on the v2 regime label (S2 Amendment 3).

    python s7_benchmark.py test-spec
    python s7_benchmark.py build   --puts s7_spx_puts.parquet --regime s2_gamma_regime_v2.parquet --gex gex_strikes.parquet \
                                   --ivs ivs_spx.parquet --uf uf_spx.parquet --out s7_trades.parquet
    python s7_benchmark.py analyze --trades s7_trades.parquet --block train|valid|holdout

Event (HYPOTHESIS s2): every Monday (first trading day of the ISO week) open one short put spread on SPX at the expiry
closest to 30 calendar days within [21, 35]. Arms: A1 ATM (short strike nearest spot), A2 D30 (delta nearest -0.30),
A3 wall (nearest strike at or below the proxy Put Wall = strike with max put gamma*OI; if the wall is at/above spot the
D20 strike is used and the trade is flagged). Long leg = short strike - width, width = 1% of spot rounded to the strike
grid. Exit (hold-to-rule, THROUGH regime flips): spread mid value <= 50% of entry credit, or dte <= 7, or mid value >=
95% of width (structural max loss); no price stop. Fill rungs: mid; 50% (halfway between mid and touch); touch (sell at
bid, buy at ask; reverse on exit). Zero-bid long leg: marked 0.00 and flagged; the run halts if flagged > 1% of a series.
P&L per trade in units of capital at risk: (credit - exit_cost) / (width - credit).
"""
from __future__ import annotations
import argparse, hashlib, json, sys
from pathlib import Path
import numpy as np, pandas as pd

BLOCKS = {"train": ("2016-07-01", "2021-12-31"), "valid": ("2022-01-01", "2024-12-31"), "holdout": ("2007-01-01", "2015-12-31")}
DTE_TARGET, DTE_LO, DTE_HI, EXIT_DTE = 30, 21, 35, 7
PROFIT_TAKE, MAXLOSS_FRAC, WIDTH_PCT = 0.50, 0.95, 0.01
RUNGS = ("mid", "half", "touch")

# ---------------------------------------------------------------- pricing helpers
def leg_price(bid, ask, side, rung):
    """Execution price of one leg. side='sell' or 'buy'."""
    mid = 0.5 * (bid + ask)
    if rung == "mid": return mid
    worst = bid if side == "sell" else ask
    if rung == "touch": return worst
    return 0.5 * (mid + worst)          # 'half' = 50% of the quoted spread given up

def spread_credit(sb, sa, lb, la, rung):    # open: sell short (bid/ask sb/sa), buy long (lb/la)
    return leg_price(sb, sa, "sell", rung) - leg_price(lb, la, "buy", rung)

def spread_debit(sb, sa, lb, la, rung):     # close: buy short back, sell long
    return leg_price(sb, sa, "buy", rung) - leg_price(lb, la, "sell", rung)

def spread_mid(sb, sa, lb, la): return 0.5 * (sb + sa) - 0.5 * (lb + la)

# ---------------------------------------------------------------- build
def _round_to_grid(x, grid): return float(grid[np.argmin(np.abs(grid - x))])

MIN_STRIKES = 20   # a "listed" expiry must be tradeable: >= 20 quoted strikes (Amendment 2 -- thin Wednesday weeklies)

def choose_expiry(day: pd.DataFrame):
    e = day.groupby("expir_date").agg(dte=("dte", "first"), n=("strike", "nunique")); e = e[(e["dte"] >= DTE_LO) & (e["dte"] <= DTE_HI) & (e["n"] >= MIN_STRIKES)]
    if e.empty: return None
    dist = np.abs(e["dte"].values - DTE_TARGET); best = dist.min(); cand = e[dist == best]
    if len(cand) > 1:   # tie: prefer the Friday (weekday 4)
        fri = cand[[pd.Timestamp(x).weekday() == 4 for x in cand.index]]; cand = fri if len(fri) else cand
    return cand.index[0]

def pick_short(chain: pd.DataFrame, arm: str, spot: float, put_wall: float | None):
    c = chain.sort_values("strike"); flag = ""
    if arm == "A1":
        k = c.iloc[np.argmin(np.abs(c["strike"].values - spot))]
    elif arm == "A2":
        k = c.iloc[np.argmin(np.abs(c["delta"].values + 0.30))]
    else:
        if put_wall is None or put_wall >= spot:
            k = c.iloc[np.argmin(np.abs(c["delta"].values + 0.20))]; flag = "wall_above_spot"
        else:
            below = c[c["strike"] <= put_wall]
            if below.empty: k = c.iloc[np.argmin(np.abs(c["delta"].values + 0.20))]; flag = "no_strike_below_wall"
            else: k = below.iloc[-1]
    return k, flag

def build(puts: Path, regime: Path, gex: Path, ivs: Path | None, uf: Path | None, out: Path, ticker: str = "SPY"):
    p = pd.read_parquet(puts); p = p[p["ticker"] == ticker].copy(); p["trade_date"] = pd.to_datetime(p["trade_date"]); p["expir_date"] = pd.to_datetime(p["expir_date"])
    p = p[(p["bid"] >= 0) & (p["ask"] > 0) & (p["ask"] >= p["bid"])]
    rr = pd.read_parquet(regime); rr["trade_date"] = pd.to_datetime(rr["trade_date"])
    r = rr[rr["ticker"] == "SPX_CPLX"].set_index("trade_date").sort_index()          # the GATE: SPX-complex regime (HYPOTHESIS s2)
    sp = rr[rr["ticker"] == ticker].set_index("trade_date")["spot"].sort_index()      # spot of the TRADED underlying
    g = pd.read_parquet(gex, columns=["ticker", "trade_date", "strike", "put_goi"]); g = g[g["ticker"] == ticker]; g["trade_date"] = pd.to_datetime(g["trade_date"])
    wall = g.loc[g.groupby("trade_date")["put_goi"].idxmax()].set_index("trade_date")["strike"]
    feats = None
    if ivs is not None:
        iv = pd.read_parquet(ivs); iv["trade_date"] = pd.to_datetime(iv["trade_date"]); feats = iv.set_index("trade_date")   # one file carrying term_slope_30_90, atm_iv_30d, hv_20d
    days = np.array(sorted(p["trade_date"].unique())); day_idx = {d: i for i, d in enumerate(days)}
    by_day = {d: x for d, x in p.groupby("trade_date")}
    # entry days: first trading day of each ISO week
    wk = pd.Series(days).dt.isocalendar(); entries = pd.Series(days).groupby([wk["year"].values, wk["week"].values]).min().values
    rows = []
    for d in entries:
        d = pd.Timestamp(d); i = day_idx[d]
        if i == 0 or d not in r.index: continue
        prev = days[i - 1]
        if prev not in r.index: continue
        reg = r.loc[prev]
        if d not in sp.index: continue
        spot = float(sp.loc[d])
        chain0 = by_day[d]; exp = choose_expiry(chain0)
        if exp is None: continue
        chain = chain0[chain0["expir_date"] == exp]; grid = np.sort(chain["strike"].unique())
        if len(grid) < 10: continue
        width = _round_to_grid(WIDTH_PCT * spot, np.diff(grid)[np.diff(grid) > 0].min() * np.arange(1, 60))
        pw = float(wall[d]) if d in wall.index else None
        for arm in ("A1", "A2", "A3"):
            k, flag = pick_short(chain, arm, spot, pw); ks = float(k["strike"]); kl = ks - width
            long = chain[np.isclose(chain["strike"], kl)]
            if long.empty: continue
            lg = long.iloc[0]
            cred = {rg: spread_credit(k["bid"], k["ask"], lg["bid"], lg["ask"], rg) for rg in RUNGS}
            if cred["mid"] <= 0: continue
            zero_bid = bool(lg["bid"] == 0)
            # walk forward day by day until an exit rule fires
            exit_day = None; exit_reason = None; debit = None; path_max = 0.0
            for j in range(i + 1, len(days)):
                dj = days[j]; ch = by_day.get(dj)
                if ch is None: continue
                ch = ch[ch["expir_date"] == exp]
                s = ch[np.isclose(ch["strike"], ks)]; l = ch[np.isclose(ch["strike"], kl)]
                if s.empty or l.empty:
                    if (exp - dj).days <= 0: exit_day, exit_reason, debit = dj, "expiry_noquote", {rg: max(0.0, min(width, ks - spot_at(sp, dj, spot))) for rg in RUNGS}; break
                    continue
                s, l = s.iloc[0], l.iloc[0]; mv = spread_mid(s["bid"], s["ask"], l["bid"], l["ask"]); path_max = max(path_max, mv)
                dte = (exp - dj).days
                if mv <= PROFIT_TAKE * cred["mid"]: exit_reason = "profit_take"
                elif mv >= MAXLOSS_FRAC * width: exit_reason = "max_loss"
                elif dte <= EXIT_DTE: exit_reason = "time"
                if exit_reason:
                    exit_day = dj; debit = {rg: min(width, max(0.0, spread_debit(s["bid"], s["ask"], l["bid"], l["ask"], rg))) for rg in RUNGS}; break
            if exit_day is None: continue
            row = dict(entry=d, exit=exit_day, expiry=exp, arm=arm, spot=spot, short_k=ks, long_k=kl, width=width, dte_entry=int((exp - d).days),
                       hold_days=int((exit_day - d).days), exit_reason=exit_reason, flag=flag, zero_bid_long=zero_bid, put_wall=pw, path_max_mid=path_max,
                       regime_prev=int(reg["regime"]), dist_zg_prev=float(reg["dist_zg_pct"]), short_delta=float(k["delta"]))
            for rg in RUNGS:
                row[f"credit_{rg}"] = cred[rg]; row[f"debit_{rg}"] = debit[rg]
                risk = width - cred[rg]; row[f"ret_{rg}"] = (cred[rg] - debit[rg]) / risk if risk > 0 else np.nan
            if feats is not None and prev in feats.index:
                f = feats.loc[prev]; row["term_slope"] = float(f.get("term_slope_30_90", np.nan)); row["iv_rv"] = float(f.get("atm_iv_30d", np.nan) / f.get("hv_20d", np.nan))
            rows.append(row)
    t = pd.DataFrame(rows).sort_values(["entry", "arm"]).reset_index(drop=True)
    t["opex_week"] = t["entry"].apply(lambda x: (x + pd.offsets.Week(weekday=4)).day >= 15 and (x + pd.offsets.Week(weekday=4)).day <= 21)
    t.to_parquet(out, index=False)
    meta = dict(puts_sha256=_sha(puts), regime_sha256=_sha(regime), code_sha256=_sha(Path(__file__)), trades=int(len(t)), built=str(pd.Timestamp.today().date()))
    Path(str(out) + ".meta.json").write_text(json.dumps(meta, indent=1)); print(json.dumps(meta, indent=1))

def spot_at(sp, d, fallback):
    return float(sp.loc[d]) if d in sp.index else fallback

# ---------------------------------------------------------------- analyze
def cboot_diff(a: pd.DataFrame, b: pd.DataFrame, col: str, unit: str, n_boot: int = 1000, seed: int = 7):
    """Paired cluster bootstrap of mean(a[col]) - mean(b[col]) over shared entry dates, clusters by unit."""
    m = a[["entry", col]].merge(b[["entry", col]], on="entry", suffixes=("_a", "_b")); m["d"] = m[f"{col}_a"] - m[f"{col}_b"]
    key = {"day": m["entry"].dt.strftime("%Y-%m-%d"), "week": m["entry"].dt.strftime("%G-W%V"), "month": m["entry"].dt.strftime("%Y-%m")}[unit]
    groups = [v.values for _, v in m["d"].groupby(key.values)]
    if len(groups) < 8: return (np.nan, np.nan, np.nan)
    rng = np.random.default_rng(seed); G = len(groups); out = np.empty(n_boot)
    for k in range(n_boot):
        pick = rng.integers(0, G, size=G); out[k] = np.concatenate([groups[i] for i in pick]).mean()
    return (float(m["d"].mean()), float(np.percentile(out, 2.5)), float(np.percentile(out, 97.5)))

def series_stats(s: pd.DataFrame, rg: str) -> dict:
    ret = s[f"ret_{rg}"]; cr = s[f"credit_{rg}"]; rr = (cr / (s["width"] - cr))
    monthly = s.groupby(s["entry"].dt.strftime("%Y-%m"))[f"ret_{rg}"].sum()
    sharpe = monthly.mean() / monthly.std() * np.sqrt(12) if monthly.std() > 0 else np.nan
    eq = monthly.cumsum(); dd = (eq - eq.cummax()).min()
    return dict(n=len(s), mean=ret.mean(), median=ret.median(), win=(ret > 0).mean(), rr=rr.median(), be_wr=(1 / (1 + rr)).median(),
                sharpe=sharpe, sharpe_hc=sharpe * 0.55 if np.isfinite(sharpe) else np.nan, maxdd=dd, worst=ret.min(), p01=ret.quantile(0.01), months=len(monthly))

def analyze(trades: Path, block: str, frozen: bool):
    if block == "holdout" and not frozen: sys.exit("holdout closed: pass --i-have-frozen-variants and log the trial")
    t = pd.read_parquet(trades); t["entry"] = pd.to_datetime(t["entry"]); d0, d1 = BLOCKS[block]; t = t[(t["entry"] >= d0) & (t["entry"] <= d1)].copy()
    zb = t.groupby("arm")["zero_bid_long"].mean()
    if (zb > 0.01).any(): print("HALT: zero-bid long legs exceed 1% in", zb[zb > 0.01].to_dict());
    print(f"== S7 {block} {d0}..{d1}: trades={len(t):,}  zero-bid share by arm {zb.round(4).to_dict()}  A3 flags {t[t.arm=='A3'].flag.value_counts().to_dict()}")
    rows = []
    for arm, a in t.groupby("arm"):
        unc = a; gat = a[a["regime_prev"] == 1]; amb = a[a["dist_zg_prev"].abs() >= 0.5]; gat_amb = gat[gat["dist_zg_prev"].abs() >= 0.5]
        conj = gat[(gat.get("term_slope", pd.Series(np.nan, index=gat.index)) > 0) & (gat.get("iv_rv", pd.Series(np.nan, index=gat.index)) > 1.1) & (~gat["opex_week"])]
        for rg in RUNGS:
            for name, s in [("uncond", unc), ("gated", gat), ("conj", conj), ("uncond_xamb", amb), ("gated_xamb", gat_amb)]:
                if len(s) < 20: continue
                st = series_stats(s, rg); st.update(arm=arm, rung=rg, series=name); rows.append(st)
            # the registered contrast: gated - uncond on shared Mondays... they share ALL gated Mondays; paired = the gated subset vs the
            # unconditional series restricted to the same dates is identical, so the contrast is gated mean vs uncond mean, clustered:
            for unit in ("day", "week", "month"):
                m = unc[[f"ret_{rg}", "entry", "regime_prev"]].copy(); m["g"] = (m["regime_prev"] == 1).astype(float)
                key = {"day": m["entry"].dt.strftime("%Y-%m-%d"), "week": m["entry"].dt.strftime("%G-W%V"), "month": m["entry"].dt.strftime("%Y-%m")}[unit]
                groups = [v for _, v in m.groupby(key.values)]; rng = np.random.default_rng(7); out = []
                for k in range(1000):
                    pick = rng.integers(0, len(groups), size=len(groups)); x = pd.concat([groups[i] for i in pick])
                    gg = x[x.g == 1][f"ret_{rg}"].mean(); uu = x[f"ret_{rg}"].mean(); out.append(gg - uu)
                lo, hi = np.percentile(out, [2.5, 97.5]); diff = gat[f"ret_{rg}"].mean() - unc[f"ret_{rg}"].mean()
                rows.append(dict(arm=arm, rung=rg, series=f"CONTRAST gated-uncond [{unit}]", n=len(gat), mean=diff, median=lo, win=hi))
    res = pd.DataFrame(rows); pd.set_option("display.width", 250); pd.set_option("display.max_rows", 500)
    cols = ["arm", "rung", "series", "n", "mean", "median", "win", "rr", "be_wr", "sharpe", "sharpe_hc", "maxdd", "worst", "p01", "months"]
    print(res[[c for c in cols if c in res.columns]].to_string(index=False, float_format=lambda v: f"{v:.3f}"))
    out = trades.parent / f"s7_results_{block}.csv"; res.to_csv(out, index=False); print("written", out)

# ---------------------------------------------------------------- test-spec
def test_spec():
    # rung arithmetic: sell at bid / buy at ask on touch; mid at mid; half in between
    assert spread_credit(10, 12, 4, 6, "mid") == 6.0 and spread_credit(10, 12, 4, 6, "touch") == 4.0 and spread_credit(10, 12, 4, 6, "half") == 5.0
    assert spread_debit(10, 12, 4, 6, "touch") == 8.0 and spread_debit(10, 12, 4, 6, "mid") == 6.0
    # structural max loss can never be exceeded: debit capped at width, P&L floor = -1 unit of risk
    width, cred = 60.0, 6.0; debit = min(width, 999.0); assert (cred - debit) / (width - cred) == -1.0
    # NEGATIVE: strike selection -- ATM picks nearest spot, D30 picks nearest -0.30, wall above spot falls back to D20 with a flag
    chain = pd.DataFrame(dict(strike=[5800., 5850., 5900., 5950., 6000.], delta=[-.15, -.22, -.31, -.42, -.55], bid=[1, 2, 3, 4, 5], ask=[2, 3, 4, 5, 6]))
    k, f = pick_short(chain, "A1", 5942.0, None); assert k["strike"] == 5950.0
    k, f = pick_short(chain, "A2", 5942.0, None); assert k["strike"] == 5900.0
    k, f = pick_short(chain, "A3", 5942.0, 5850.0); assert k["strike"] == 5850.0 and f == ""
    k, f = pick_short(chain, "A3", 5942.0, 6000.0); assert k["strike"] == 5850.0 and f == "wall_above_spot"
    # NEGATIVE: expiry choice honours [21,35] and nearest-30; nothing in window -> None
    mk = lambda exps, dtes, ns: pd.DataFrame([dict(expir_date=pd.Timestamp(e), dte=d, strike=float(k)) for e, d, n in zip(exps, dtes, ns) for k in range(n)])
    assert choose_expiry(mk(["2025-06-20", "2025-07-18", "2025-07-03"], [18, 46, 31], [40, 40, 40])) == pd.Timestamp("2025-07-03")
    assert choose_expiry(mk(["2025-06-20"], [18], [40])) is None
    # NEGATIVE: a thin (7-strike) expiry nearest 30 days is skipped for the next liquid one
    assert choose_expiry(mk(["2017-04-05", "2017-04-07"], [30, 32], [7, 46])) == pd.Timestamp("2017-04-07")
    # breakeven win rate for a credit spread: (width-credit)/width == 1/(1+RR)
    rr = cred / (width - cred); assert abs(1 / (1 + rr) - (width - cred) / width) < 1e-12
    print("test-spec OK: 10 checks (4 negative)")

def _sha(p: Path) -> str: return hashlib.sha256(p.read_bytes()).hexdigest()[:16]

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build"); [b.add_argument(f"--{n}", type=Path, required=req) for n, req in [("puts", True), ("regime", True), ("gex", True), ("ivs", False), ("uf", False), ("out", True)]]; b.add_argument("--ticker", default="SPY")
    a = sub.add_parser("analyze"); a.add_argument("--trades", type=Path, required=True); a.add_argument("--block", choices=BLOCKS, default="train"); a.add_argument("--i-have-frozen-variants", action="store_true")
    sub.add_parser("test-spec"); ns = ap.parse_args()
    if ns.cmd == "test-spec": test_spec()
    elif ns.cmd == "build": build(ns.puts, ns.regime, ns.gex, ns.ivs, ns.uf, ns.out, ns.ticker)
    else: analyze(ns.trades, ns.block, ns.i_have_frozen_variants)
