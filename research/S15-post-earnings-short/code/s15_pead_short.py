"""S15 — the post-earnings short (HYPOTHESIS s2): short the first bar after a recovered announcement when the open gaps down by at
least 0.5 sigma of the name's 90-day close-to-open returns; exit at the close after 21 bars (E21, the registered exit); the S12 engine's
stop-only cell E2 (2.0 ATR beyond the 21 EMA on a close, 40 bars) is reported beside it and is not a hurdle. Return per bet = -log(exit /
fill) minus the universe median over the same span, at 0 / 5 / 10 bp per side + $0.01/share, minus borrow at 0.5 / 3 / 10 % per year
(headline 3 %) on the calendar days held. Imports the S14 rule machinery (prep, paths, fixed exits) and the S13/S12 statistics.
Commands: test-spec | rates | truncate-test | run --block train|valid --i-have-a-ledger-row. Holdout refused."""
from __future__ import annotations
import argparse, hashlib, json, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import skew, kurtosis
ROOT = Path(__file__).resolve().parents[3]
for p in ("research/S12-early-squeeze-entry/code", "research/S13-directional-assembly-line/code", "research/S14-triggers-without-simpler/code"): sys.path.insert(0, str(ROOT / p))
import s12_exits as X, s13_assembly as A, s14_triggers as T
GAP_SIGMA = 0.5; HOLD = 21
# Borrow rungs. Runs 1-3 (2026-09-07): declared 0.5 / 3 / 10 %, headline 3 %. Amendment 3 (2026-09-12): the operator's thinkorswim check on twenty
# post-earnings down-gap names - 16 easy-to-borrow at general collateral (0 %), BEAM 0.6-1.2 %, GPRO 2.8-4.5 %, SGML 3.2-6.0 %, FIG 2.5-5.0 % -
# sample mean 0.65 % per year = the MEASURED rung and the headline; 0 % (the modal name), 0.5 % (the DG-11 rung of Run 3) and 3 % reported beside it.
BORROW = {"b0": 0.0, "b05": 0.005, "b065": 0.0065, "b3": 0.03}; HEADLINE_BORROW = "b065"
EVENTS = ROOT / "lake/s11/s11_events.parquet"

def load_events(path: Path = EVENTS) -> pd.DataFrame:
    ev = pd.read_parquet(path, columns=["ticker", "dstar"]); ev["dstar"] = pd.to_datetime(ev.dstar); return ev   # dstar = the recovered announcement day (S11 s2); E in that table is the option EXPIRY, not the announcement

def entries(f: pd.DataFrame, block: str, events: pd.DataFrame, lockout: int | None = None) -> pd.DataFrame:
    """Fill bar = the first trading bar strictly AFTER the recovered announcement day dstar (announced after its close or before the next open,
    S11 s2) - the bar whose open carries the earnings gap; the signal is that bar's open against the prior close
    (co = log(open / prior close)); entry when co <= -GAP_SIGMA * sd90co, short at that open. Universe and ATR at the fill bar; gap_excl
    (split artefacts) excluded; the earnings exclusion is NOT applied (the event is the announcement). 20-bar lockout per name."""
    lo, hi, _ = X.block_calendar(f.trade_date.unique(), block)   # embargo-aware: validation entries start 20 bars after the train end (audit 2026-09-12, F3; Runs 1-3 used the bare block dates)
    cal = np.array(sorted(f.trade_date.unique()), dtype="datetime64[ns]"); pos = np.searchsorted(cal, events.dstar.values.astype("datetime64[ns]"), side="right"); pos = np.clip(pos, 0, len(cal) - 1)
    key = set(zip(events.ticker, cal[pos])); m = pd.Series([k in key for k in zip(f.ticker, f.trade_date)], index=f.index)
    ok = f.in_universe & f.atr14.notna() & ~f.gap_excl & m & f.sd90co.notna() & (f.co <= -GAP_SIGMA * f.sd90co)
    rows = f[ok]; out = pd.DataFrame({"ticker": rows.ticker.values, "trade_date": rows.trade_date.values, "side": -1.0, "px": rows.open.values, "i": rows.index.values,
                                      "gap_sig": (rows.co / rows.sd90co).values, "dv_pct": rows.dv_pct.values, "vix": rows.VIX.values})
    out = out[(out.trade_date >= lo) & (out.trade_date <= hi)].reset_index(drop=True); lk = A.LOCKOUT if lockout is None else lockout
    if lk:
        keep, last = [], {}
        for j, (t, i) in enumerate(zip(out.ticker, out.i)):
            if t in last and (i - last[t]) <= lk: continue
            last[t] = i; keep.append(j)
        out = out.iloc[keep]
    return out.drop(columns=["i"]).reset_index(drop=True)

def prep(features: Path) -> pd.DataFrame:
    f = T.prep(A.load_features(features))
    dv = (f.close / f.adj_factor * f.volume).groupby(f.ticker).rolling(21, min_periods=15).mean().reset_index(level=0, drop=True); f["dv21"] = dv   # RAW dollar volume (audit 2026-09-12 F1: Runs 1-3 used the split-adjusted close here)
    u = f[f.in_universe & f.dv21.notna()]; f["dv_pct"] = u.groupby("trade_date").dv21.rank(pct=True).reindex(f.index)
    return f

def with_borrow(t: pd.DataFrame, rate: float) -> pd.DataFrame:
    """Shift every cost rung by the borrow accrued over the calendar days held (short leg only; every bet here is short)."""
    days = (pd.to_datetime(t.exit_date) - pd.to_datetime(t.trade_date)).dt.days.clip(lower=1).values; b = rate * days / 365.0
    o = t.copy()
    for r in X.RUNGS: o[f"adj_{int(r)}"] = t[f"adj_{int(r)}"] - b
    o["borrow"] = b; return o

def stats_for(t: pd.DataFrame, rung: float) -> dict:
    st = X.cell_stats(t, rung); c = f"adj_{int(rung)}"; x = t[c].values
    st["sr_per_bet"] = float(x.mean() / max(x.std(ddof=1), 1e-12)); st["skew"] = float(skew(x)); st["kurt"] = float(kurtosis(x, fisher=False))
    lo, hi = st["ci_month"]; st["t_month"] = float(st["mean"] / max((hi - lo) / 3.92, 1e-12)); st["raw_mean"] = float(t.ret.mean())
    st["h1"] = bool(st["excl0_all"] and st["mean"] > 0 and st["years_pos_share"] >= 0.7 and st["t_month"] >= 3.0)
    return st

def splits(t: pd.DataFrame, bets: pd.DataFrame, rung: float) -> pd.DataFrame:
    """Descriptive only (no hurdle, no selection): by dollar-volume tercile, gap-size tercile, year, VIX regime."""
    c = f"adj_{int(rung)}"; m = t.merge(bets[["ticker", "trade_date", "gap_sig", "dv_pct", "vix"]], on=["ticker", "trade_date"], how="left"); rows = []
    m["dv_terc"] = pd.cut(m.dv_pct, [0, 1 / 3, 2 / 3, 1.0001], labels=["illiquid", "mid", "liquid"]); m["gap_terc"] = pd.qcut(-m.gap_sig, 3, labels=["small", "mid", "large"])
    m["year"] = pd.to_datetime(m.trade_date).dt.year; m["vix_hi"] = np.where(m.vix > 25, "VIX>25", "VIX<=25")
    for axis in ("dv_terc", "gap_terc", "year", "vix_hi"):
        for k, g in m.groupby(axis, observed=True):
            ci = X.cluster_ci(g[c].values, pd.to_datetime(g.trade_date).dt.strftime("%Y-%m").values)
            rows.append({"axis": axis, "cell": str(k), "n": len(g), "mean_bp": g[c].mean() * 1e4, "raw_bp": g.ret.mean() * 1e4, "ci_month_lo_bp": ci[0] * 1e4, "ci_month_hi_bp": ci[1] * 1e4, "hit": (g.ret > 0).mean()})
    return pd.DataFrame(rows)

def family_srs() -> np.ndarray:
    s13 = pd.read_csv(ROOT / "research/S13-directional-assembly-line/out/s13_A1_train_pairs.csv").groupby("rule").sr_per_bet.max().values
    s14 = pd.read_csv(ROOT / "research/S14-triggers-without-simpler/out/s14_A1_train_pairs.csv").groupby("rule").sr_per_bet.max().values
    return np.concatenate([s13, s14])

def run(features: Path, block: str, out_dir: Path, rung: float, arm: str | None = None) -> dict:
    f = prep(features); ev = load_events(); b = entries(f, block, ev); res = {"block": block, "rung_bp": rung, "n_entries": int(len(b))}
    P = T.build_paths(f, b, X.NMAX, block=block); res["n_paths"] = int(len(P["bets"]))   # paths frozen at the block's hard end (audit 2026-09-12, F3)
    e21 = T.eval_fixed(P, "E21"); e2 = X.overlap_skip(X.eval_cell(P, 2.0, "none", 40))
    res["exits"] = {}
    for name, t in (("E21", e21), ("E2", e2)):
        res["exits"][name] = {}
        for bk, rate in BORROW.items():
            tb = with_borrow(t, rate); st = stats_for(tb, rung); res["exits"][name][bk] = st
            print(name, bk, st["n"], f"{st['mean']*1e4:+.1f} bp (mid {st['mean_0']*1e4:+.1f}, raw {st['raw_mean']*1e4:+.1f})", "month CI", [round(v * 1e4, 1) for v in st["ci_month"]], "t_month", round(st["t_month"], 2), "years", st["years_pos"], "h1", st["h1"], flush=True)
        res["exits"][name]["no_borrow"] = stats_for(t, rung)
    head = with_borrow(e21, BORROW[HEADLINE_BORROW]); hs = res["exits"]["E21"][HEADLINE_BORROW]
    prior = family_srs(); n_fam = len(prior) + 1
    res["dsr_family"] = {"family": "directional batch", **A.dsr(hs["sr_per_bet"], hs["n"], np.concatenate([prior, [hs["sr_per_bet"]]]), hs["skew"], hs["kurt"]), "note": "train: selection-corrected at the directional family's N (S13 14 + S14 12 + this)"}
    res["dsr_family"]["family_n"] = n_fam
    res["psr_single"] = {"psr0": res["dsr_family"]["psr0"], "note": "single pre-specified test; the hurdle on the validation block (HYPOTHESIS s5)"}
    res["h1_train_measurement"] = bool(hs["h1"]); res["verdict"] = ("H1 holds on this block at the headline borrow rung" if hs["h1"] else "H1 fails on this block at the headline borrow rung")
    if block == "valid": res["verdict"] += f"; validation PSR {res['psr_single']['psr0']:.3f} (pass at >= 0.95)"
    out_dir.mkdir(parents=True, exist_ok=True); stem = f"s15_{arm or ('A1' if block == 'train' else 'A2')}_{block}"
    splits(head, b, rung).to_csv(out_dir / f"{stem}_splits.csv", index=False); head.to_parquet(out_dir / f"{stem}_bets.parquet", index=False)
    (out_dir / f"{stem}.json").write_text(json.dumps(res, indent=1, default=float)); print(json.dumps({k: res[k] for k in ("block", "n_entries", "n_paths", "dsr_family", "verdict")}, indent=1, default=float)); return res

def rates(features: Path, block: str = "train") -> None:
    f = prep(features); ev = load_events(); b = entries(f, block, ev); lo, hi, _ = X.block_calendar(f.trade_date.unique(), block)
    cal = np.array(sorted(f.trade_date.unique()), dtype="datetime64[ns]"); pos = np.clip(np.searchsorted(cal, ev.dstar.values.astype("datetime64[ns]"), side="right"), 0, len(cal) - 1); ev["pbar"] = cal[pos]
    evb = ev[(ev.pbar >= pd.Timestamp(lo)) & (ev.pbar <= pd.Timestamp(hi))]; u = f[f.in_universe & (f.trade_date >= lo) & (f.trade_date <= hi)]
    ann = u.merge(evb, left_on=["ticker", "trade_date"], right_on=["ticker", "pbar"], how="inner"); ny = u.groupby("ticker").trade_date.nunique().sum() / 252
    print(f"{block}: in-universe announcement bars {len(ann):,} ({len(ann)/ny:.2f} per name-year); entries (down-gap >= {GAP_SIGMA} sigma) {len(b):,} = {len(b)/max(len(ann),1):.1%} of announcements, {len(b)/ny:.2f} per name-year, all short")
    print(b.groupby(pd.to_datetime(b.trade_date).dt.year).size().rename("entries by year").to_string())
    print("gap sigma quantiles:", b.gap_sig.quantile([.1, .5, .9]).round(2).to_dict(), " dv_pct median", round(float(b.dv_pct.median()), 3))

def truncate_test(features: Path) -> None:
    f = prep(features); ev = load_events(); full = entries(f, "train", ev)
    cut = f.trade_date.sort_values().unique()[-60]; f2 = f[f.trade_date < cut].copy(); part = entries(f2, "train", ev)
    full_c = full[full.trade_date < cut - pd.Timedelta(days=45)].reset_index(drop=True); part_c = part[part.trade_date < cut - pd.Timedelta(days=45)].reset_index(drop=True)
    same = len(full_c) == len(part_c) and (full_c[["ticker", "trade_date", "px"]].values == part_c[["ticker", "trade_date", "px"]].values).all()
    print("truncate-test", "PASS" if same else "FAIL", len(full_c), len(part_c)); sys.exit(0 if same else 1)

def test_spec() -> None:
    n = 320; d = pd.date_range("2020-01-01", periods=n, freq="B"); rng = np.random.default_rng(5); chk = 0
    def frame(tk, c):
        w = 0.4 + np.abs(rng.normal(0, 0.1, n)); return pd.DataFrame({"ticker": tk, "trade_date": d, "open": c, "high": c + w, "low": c - w, "close": c, "adj_factor": 1.0, "atr14": 1.0, "in_universe": True, "ern_excl": False, "gap_excl": False, "lr": np.r_[np.nan, np.diff(np.log(c))], "umed": 0.0, "tier": 0, "hist": 1.0, "ema21": 100.0, "volume": 1e6})
    base = 100 + np.cumsum(rng.normal(0, 0.3, n)); i = 200
    def build(gap_mult, day=i):
        c = base.copy(); fr = frame("T", c); fr["open"] = np.r_[c[0], c[:-1]]   # every bar opens at the prior close (no gap) except the tested bar
        fr.loc[day, "open"] = c[day - 1] * np.exp(gap_mult * 0.003); fr["low"] = np.minimum(fr.open, fr.close) - 0.1; fr["high"] = np.maximum(fr.open, fr.close) + 0.1
        f = T.prep(pd.concat([fr, frame("U", base + 5)], ignore_index=True)); f["sd90co"] = 0.003; f["dv21"] = 1.0; f["dv_pct"] = 0.5; return f
    ev = pd.DataFrame({"ticker": ["T"], "dstar": [d[i - 1]]})   # announced after the close of d[i-1]: the gap bar is d[i]
    # 1. a 2-sigma down gap on the announcement bar -> one short entry at that open
    f = build(-2.0); e = entries(f, "train", ev, lockout=0); assert len(e) == 1 and e.trade_date[0] == d[i] and e.side[0] == -1 and abs(e.px[0] - f[(f.ticker == "T") & (f.trade_date == d[i])].open.iloc[0]) < 1e-12, e; chk += 1
    # 2. NEGATIVE: a 2-sigma UP gap on the announcement bar -> nothing (short-only)
    f = build(+2.0); assert len(entries(f, "train", ev, lockout=0)) == 0, "NEGATIVE: up gap must not enter"; chk += 1
    # 3. NEGATIVE: a 0.2-sigma down gap -> nothing (below GAP_SIGMA)
    f = build(-0.2); assert len(entries(f, "train", ev, lockout=0)) == 0, "NEGATIVE: small gap must not enter"; chk += 1
    # 4. NEGATIVE: a 2-sigma down gap on a non-announcement bar -> nothing
    f = build(-2.0, day=150); assert len(entries(f, "train", ev, lockout=0)) == 0, "NEGATIVE: non-announcement gap must not enter"; chk += 1
    # 5. NEGATIVE (the S14/S15 Run-1 error): an event whose announcement day is the gap bar itself (dstar = d[i]) must NOT enter on d[i] - its gap bar is d[i+1], which has no gap
    f = build(-2.0); ev2 = pd.DataFrame({"ticker": ["T"], "dstar": [d[i]]}); assert len(entries(f, "train", ev2, lockout=0)) == 0, "NEGATIVE: the announcement day's own open is before the announcement"; chk += 1
    # 5b. a dstar on a non-trading day (weekend) maps to the first trading bar after it
    f = build(-2.0); wk = d[i] - pd.Timedelta(days=d[i].weekday() + 1)   # the Sunday before d[i] if d[i] is a Monday; otherwise a weekday -> maps past d[i]
    if d[i].weekday() == 0: assert len(entries(f, "train", pd.DataFrame({"ticker": ["T"], "dstar": [wk]}), lockout=0)) == 1; chk += 1
    # 6. the universe / split-artefact gates
    f = build(-2.0); f.loc[(f.ticker == "T") & (f.trade_date == d[i]), "gap_excl"] = True; assert len(entries(f, "train", ev, lockout=0)) == 0, "NEGATIVE: gap_excl bar must not enter"; chk += 1
    # 7. E21 exit = the close 21 bars after the fill; the short's return = -log(exit/fill); borrow at 3 % over 30 calendar days = 24.66 bp
    f = build(-2.0); e = entries(f, "train", ev, lockout=0); P = T.build_paths(f, e, X.NMAX); t = T.eval_fixed(P, "E21"); ft = f[f.ticker == "T"].reset_index(drop=True)
    assert abs(t.ret[0] - (-np.log(ft.close[i + 21] / ft.open[i]))) < 1e-12 and t.exit_k[0] == 21; chk += 1
    tb = with_borrow(t, 0.03); days = (pd.Timestamp(t.exit_date[0]) - d[i]).days; assert abs(tb.adj_5[0] - (t.adj_5[0] - 0.03 * days / 365)) < 1e-12 and 27 <= days <= 32, days; chk += 1
    assert abs(0.03 * 30 / 365 - 0.002466) < 1e-5; chk += 1
    print(f"test-spec OK: {chk} assertions (5 negative)")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True); sub.add_parser("test-spec")
    for name in ("rates", "run", "truncate-test"):
        r = sub.add_parser(name); r.add_argument("--features", type=Path, default=ROOT / "lake/features/features_daily.parquet"); r.add_argument("--block", default="train")
        r.add_argument("--out-dir", type=Path, default=ROOT / "research/S15-post-earnings-short/out"); r.add_argument("--rung", type=float, default=X.HEADLINE); r.add_argument("--i-have-a-ledger-row", action="store_true"); r.add_argument("--arm", default=None, help="output stem arm label (A3 for the measured-borrow validation run)")
    a = ap.parse_args()
    if a.cmd == "test-spec": test_spec(); sys.exit(0)
    if a.cmd == "truncate-test": truncate_test(a.features)
    if a.block == "holdout": sys.exit("refused: the holdout is opened once, by the operator, with its own ledger row")
    if a.cmd == "rates": rates(a.features, a.block); sys.exit(0)
    if not a.i_have_a_ledger_row: sys.exit("refused: write the ledger row first (--i-have-a-ledger-row)")
    sys.path.insert(0, str(ROOT)); from qb.ledger import require_row; require_row("S15-post-earnings-short", a.block, arm=a.arm)   # 2026-09-12: the row itself is checked, not the flag
    run(a.features, a.block, a.out_dir, a.rung, a.arm)
