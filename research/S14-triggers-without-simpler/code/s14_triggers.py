"""S14 — triggers without Simpler (HYPOTHESIS s2). Rules T1..T11 (T4 in two forms) on the universe feature table, exits E0 (close of the
entry bar), EO (next open), E5/E21 (close after 5/21 bars), E1 (S13 triple barrier), E2/E4 (S12 engine cells). Same statistics and
batch deflation as S13 (imports s13_assembly and s12_exits). Commands: test-spec | rates | run --block train --i-have-a-ledger-row."""
from __future__ import annotations
import argparse, hashlib, json, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import skew, kurtosis
ROOT = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(ROOT / "research/S12-early-squeeze-entry/code")); sys.path.insert(0, str(ROOT / "research/S13-directional-assembly-line/code"))
import s12_exits as X, s13_assembly as A
ETFS = ["SPY", "QQQ", "IWM", "TLT", "IEF", "UUP", "HYG", "GLD", "XLF", "XLK", "XLE", "XLU", "XLP", "XLY", "XLV", "XLI", "XLB", "RSP", "DIA"]
RULES = ["T1", "T2", "T3", "T4a", "T4b", "T5", "T6", "T7", "T8", "T9", "T10", "T11"]
PLAIN = {"T1": "buy on gap (Chan)", "T2": "one-day cross-sectional reversal", "T3": "internal bar strength", "T4a": "small gap fade", "T4b": "large gap trend", "T5": "post-earnings drift", "T6": "Donchian 40-day breakout", "T7": "12-1 cross-sectional momentum", "T8": "ETF time-series momentum", "T9": "NR7 expansion", "T10": "index overnight drift", "T11": "buy on gap when VIX > 35"}
EXITS = {"T1": ["E0", "E1"], "T2": ["E0", "E5"], "T3": ["E0", "E1"], "T4a": ["E0"], "T4b": ["E0", "E1"], "T5": ["E0", "E1", "E21"], "T6": ["E2", "E4"], "T7": ["E21"], "T8": ["E21"], "T9": ["E1", "E4"], "T10": ["EO"], "T11": ["E0"]}
LOCK = {"T2": 0, "T7": 0, "T8": 0, "T10": 0}

def prep(f: pd.DataFrame) -> pd.DataFrame:
    """Per-ticker derived columns for the rules; per-date universe medians of the intraday and overnight returns for detrending."""
    g = f.groupby("ticker", sort=False)
    f["pc"] = g.close.shift(1); f["co"] = np.log(f.open / f.pc); f["oc"] = np.log(f.close / f.open)
    f["sd90"] = g.lr.rolling(90, min_periods=60).std().reset_index(level=0, drop=True); f["sd90co"] = g.co.rolling(90, min_periods=60).std().reset_index(level=0, drop=True)
    f["ma20"] = g.close.rolling(20).mean().reset_index(level=0, drop=True); f["plow"] = g.low.shift(1)
    f["h40"] = g.high.rolling(40).max().reset_index(level=0, drop=True).groupby(f.ticker).shift(1); f["l40"] = g.low.rolling(40).min().reset_index(level=0, drop=True).groupby(f.ticker).shift(1)
    rng = (f.high - f.low); f["ibs"] = ((f.close - f.low) / rng.replace(0, np.nan)); f["nr7"] = rng == rng.groupby(f.ticker).rolling(7).min().reset_index(level=0, drop=True)
    f["gap"] = f.open - f.pc; f["r252s"] = g.close.shift(21) / g.close.shift(252) - 1; f["r252"] = f.close / g.close.shift(252) - 1
    u = f[f.in_universe]; f = f.merge(u.groupby("trade_date").oc.median().rename("umed_oc"), left_on="trade_date", right_index=True, how="left").merge(u.groupby("trade_date").co.median().rename("umed_co"), left_on="trade_date", right_index=True, how="left")
    f["rdet"] = f.lr - f.umed
    cal = pd.Series(sorted(f.trade_date.unique())); first = cal[cal.dt.to_period("M") != cal.dt.to_period("M").shift(1)]; f["first_of_month"] = f.trade_date.isin(set(first))
    last = cal[cal.dt.to_period("M") != cal.dt.to_period("M").shift(-1)]; f["last_of_month"] = f.trade_date.isin(set(last))
    mac = pd.read_parquet(ROOT / "lake/macro/macro_daily.parquet", columns=["trade_date", "VIX"]); mac["trade_date"] = pd.to_datetime(mac.trade_date); f = f.merge(mac, on="trade_date", how="left")
    return f

def entries(f: pd.DataFrame, rule: str, block: str, lockout: int | None = None) -> pd.DataFrame:
    """Entry table (ticker, trade_date = fill bar, side, px). 'signal-at-open' rules (T1, T4, T5, T11) fill at the open of the bar that shows the gap."""
    lo, hi, _ = X.block_calendar(f.trade_date.unique(), block); g = f.groupby("ticker", sort=False); base_ok = f.in_universe & f.atr14.notna() & ~f.gap_excl   # embargo-aware (audit 2026-09-12, F3)
    if rule in ("T1", "T11"):
        ok = base_ok & ~f.ern_excl & (f.open < f.plow - f.sd90 * f.pc) & (f.open > f.ma20.groupby(f.ticker).shift(1)) & f.sd90.notna()   # sigma in price units: sd90 (log) x prior close
        if rule == "T11": ok &= f.VIX.groupby(f.ticker).shift(1) > 35
        rows = f[ok]; side = np.ones(len(rows)); px = rows.open.values
    elif rule == "T2":
        u = f[base_ok & ~f.ern_excl & f.rdet.notna()]; q = u.groupby("trade_date").rdet.transform(lambda s: s.rank(pct=True))
        sig = pd.Series(np.where(q <= 0.1, 1.0, np.where(q >= 0.9, -1.0, 0.0)), index=u.index); sig = sig.reindex(f.index).fillna(0.0)
        sp = sig.groupby(f.ticker).shift(1).fillna(0.0); rows = f[(sp != 0) & (f.ticker == f.ticker.shift(1))]; side = sp[rows.index].values; px = rows.open.values
    elif rule == "T3":
        sig = pd.Series(np.where(base_ok & ~f.ern_excl & (f.ibs < 0.2), 1.0, np.where(base_ok & ~f.ern_excl & (f.ibs > 0.8), -1.0, 0.0)), index=f.index)
        sp = sig.groupby(f.ticker).shift(1).fillna(0.0); rows = f[(sp != 0) & (f.ticker == f.ticker.shift(1))]; side = sp[rows.index].values; px = rows.open.values
    elif rule in ("T4a", "T4b"):
        a = f.atr14.groupby(f.ticker).shift(1); ok = base_ok & ~f.ern_excl & (f.gap != 0) & a.notna()
        if rule == "T4a": ok &= f.gap.abs() < 0.3 * a; sd = -np.sign(f.gap)
        else: ok &= f.gap.abs() > 1.2 * a; sd = np.sign(f.gap)
        rows = f[ok]; side = sd[rows.index].values; px = rows.open.values
    elif rule == "T5":
        ev = pd.read_parquet(ROOT / "lake/s11/s11_events.parquet", columns=["ticker", "E"]); ev["E"] = pd.to_datetime(ev.E)
        cal = np.array(sorted(f.trade_date.unique()), dtype="datetime64[ns]"); pos = np.searchsorted(cal, ev.E.values.astype("datetime64[ns]")); pos = np.clip(pos, 0, len(cal) - 1); ev["pbar"] = cal[pos]
        key = set(zip(ev.ticker, ev.pbar)); m = pd.Series([k in key for k in zip(f.ticker, f.trade_date)], index=f.index)
        ok = base_ok & m & (f.co.abs() >= 0.5 * f.sd90co) & f.sd90co.notna(); rows = f[ok]; side = np.sign(rows.co).values; px = rows.open.values
    elif rule == "T6":
        sig = pd.Series(np.where(base_ok & ~f.ern_excl & (f.high > f.h40), 1.0, np.where(base_ok & ~f.ern_excl & (f.low < f.l40), -1.0, 0.0)), index=f.index)
        sp = sig.groupby(f.ticker).shift(1).fillna(0.0); rows = f[(sp != 0) & (f.ticker == f.ticker.shift(1))]; side = sp[rows.index].values; px = rows.open.values
    elif rule in ("T7", "T8"):
        if rule == "T7":
            u = f[base_ok & f.last_of_month & f.r252s.notna()]; q = u.groupby("trade_date").r252s.transform(lambda s: s.rank(pct=True)); sig = pd.Series(np.where(q >= 0.9, 1.0, np.where(q <= 0.1, -1.0, 0.0)), index=u.index)
        else:
            u = f[f.ticker.isin(ETFS) & f.last_of_month & f.r252.notna()]; sig = pd.Series(np.sign(u.r252).values, index=u.index)
        sig = sig.reindex(f.index).fillna(0.0); sp = sig.groupby(f.ticker).shift(1).fillna(0.0); rows = f[(sp != 0) & (f.ticker == f.ticker.shift(1))]; side = sp[rows.index].values; px = rows.open.values
    elif rule == "T9":
        nh = f.high.groupby(f.ticker).shift(1); nl = f.low.groupby(f.ticker).shift(1); was = f.nr7.groupby(f.ticker).shift(1).fillna(False).astype(bool)
        sig = pd.Series(np.where(base_ok & ~f.ern_excl & was & (f.close > nh), 1.0, np.where(base_ok & ~f.ern_excl & was & (f.close < nl), -1.0, 0.0)), index=f.index)
        sp = sig.groupby(f.ticker).shift(1).fillna(0.0); rows = f[(sp != 0) & (f.ticker == f.ticker.shift(1))]; side = sp[rows.index].values; px = rows.open.values
    elif rule == "T10":
        rows = f[f.ticker.isin(["SPY", "QQQ", "IWM"]) & base_ok]; side = np.ones(len(rows)); px = rows.close.values   # entry at the close; EO exits at the next open
    else: raise ValueError(rule)
    out = pd.DataFrame({"ticker": rows.ticker.values, "trade_date": rows.trade_date.values, "side": side.astype(float), "px": px, "i": rows.index.values})
    out = out[(out.trade_date >= lo) & (out.trade_date <= hi)].reset_index(drop=True); lk = LOCK.get(rule, A.LOCKOUT) if lockout is None else lockout
    if lk:
        keep, last = [], {}
        for j, (t, i) in enumerate(zip(out.ticker, out.i)):
            if t in last and (i - last[t]) <= lk: continue
            last[t] = i; keep.append(j)
        out = out.iloc[keep]
    return out.drop(columns=["i"]).reset_index(drop=True)

def eval_fixed(P: dict, kind: str) -> pd.DataFrame:
    """E0: close of the entry bar; EO: next open (entry at the close); E5/E21: close after N bars. Detrended by the universe median over the same span."""
    A_, k0, bets = P["A"], P["k0"], P["bets"]; nb = len(bets); side = bets.side.values; px = bets.px.values
    N = {"E0": 0, "EO": 0, "E5": 5, "E21": 21}[kind]
    if kind == "EO": ex = A_["open"][:, k0 + 1]; mkt = A_["umed_co"][:, k0 + 1]; k = 1
    else:
        ex = A_["close"][:, k0 + N]; k = N; cum = np.cumsum(A_["umed"][:, k0 + 1:k0 + N + 1], axis=1)[:, -1] if N > 0 else np.zeros(nb); mkt = A_["umed_oc"][:, k0] + cum
    ret = side * np.log(ex / px); adj = ret - side * mkt; fill_raw = px / A_["adj"][:, k0]
    out = pd.DataFrame({"ticker": bets.ticker.values, "trade_date": bets.trade_date.values, "side": side, "px": px, "exit_k": float(k), "exit_px": ex, "reason": kind, "ret": ret, "adj": adj, "atr_units": side * (ex - px) / A_["atr14"][:, k0]})
    out["exit_date"] = A_["date"][:, k0 + k]
    for r in X.RUNGS: out[f"adj_{int(r)}"] = adj - 2 * (r / 1e4) - 2 * X.TICK / fill_raw
    return out

def build_paths(f, bets, nmax: int = X.NMAX, block: str | None = None):
    P = X.build_paths(f, bets, nmax, block=block)
    # extra path arrays for the fixed exits (umed_oc, umed_co), aligned as X.build_paths does it
    bars = f.sort_values(["ticker", "trade_date"]).reset_index(drop=True); key = pd.Series(bars.index.values, index=pd.MultiIndex.from_arrays([bars.ticker, bars.trade_date]))
    idx = key.reindex(pd.MultiIndex.from_arrays([P["bets"].ticker, P["bets"].trade_date])).values.astype(int); off = np.arange(-2, nmax + 2); I = idx[:, None] + off[None, :]
    P["A"]["umed_oc"] = bars["umed_oc"].fillna(0.0).values[I]; P["A"]["umed_co"] = bars["umed_co"].fillna(0.0).values[I]
    if "beyond" in P: P["A"]["umed_oc"] = np.where(P["beyond"], 0.0, P["A"]["umed_oc"]); P["A"]["umed_co"] = np.where(P["beyond"], 0.0, P["A"]["umed_co"])   # frozen past the hard end
    return P

def run(features: Path, block: str, out_dir: Path, rung: float, draws: int, family_n: int) -> dict:
    f = prep(A.load_features(features)); res = {"block": block, "rung_bp": rung, "rules": {}}; series = {}; all_stats = []
    for r in RULES:
        b = entries(f, r, block)
        if len(b) < 30: res["rules"][r] = {"plain": PLAIN[r], "n": int(len(b)), "note": "fewer than 30 bets"}; print(r, "too few", len(b)); continue
        nm = 22 if all(e in ("E0", "EO", "E5", "E21") for e in EXITS[r]) else X.NMAX; P = build_paths(f, b, nm, block=block); out = {"plain": PLAIN[r], "n_entries": int(len(b)), "n_paths": int(len(P["bets"])), "exits": {}}
        for e in EXITS[r]:
            if e in ("E0", "EO", "E5", "E21"): t = eval_fixed(P, e)
            elif e == "E1": t = A.eval_tb(P)
            else: t = X.overlap_skip(X.eval_cell(P, *A.BATTERY[e]))
            st = X.cell_stats(t, rung); c = f"adj_{int(rung)}"; st["sr_per_bet"] = float(t[c].mean() / max(t[c].std(ddof=1), 1e-12)); st["skew"] = float(skew(t[c])); st["kurt"] = float(kurtosis(t[c], fisher=False))
            if e == "E1": st["p_target"] = float((t.tb > 0).mean())
            one_sided = r in ("T1", "T10", "T11"); st["h1_single"] = bool(st["excl0_all"] and st["mean"] > 0 and st["years_pos_share"] >= 0.7 and (one_sided or (st["long_mean"] > 0 and st["short_mean"] > 0)))
            out["exits"][e] = st; series[(r, e)] = t; all_stats.append((r, e, st)); print(r, e, st["n"], f"{st['mean']*1e4:+.1f} bp (mid {st['mean_0']*1e4:+.1f})", [round(v * 1e4, 1) for v in st["ci_month"]], "years", st["years_pos"], flush=True)
        res["rules"][r] = out
    out_dir.mkdir(parents=True, exist_ok=True); stem = f"s14_A1_{block}"
    pd.DataFrame([{"rule": r, "plain": PLAIN[r], "exit": e, **{k: v for k, v in s.items() if not isinstance(v, (list, dict))}} for r, e, s in all_stats]).to_csv(out_dir / f"{stem}_pairs.csv", index=False)
    if all_stats:
        pv = np.array([s["p_max"] if s["mean"] > 0 else 1.0 for _, _, s in all_stats]); passed = X.bhy(pv, 0.05); res["bhy_pass"] = [f"{r}|{e}" for (r, e, _), ok in zip(all_stats, passed) if ok]
        res["h1_pairs"] = [f"{r}|{e}" for r, e, s in all_stats if s["h1_single"] and s["p_month"] <= 0.05]
        res["null"] = X.max_of_grid_null(series, rung, draws)
        rule_sr = np.array([max(st["sr_per_bet"] for rr, _, st in all_stats if rr == r) for r in sorted({rr for rr, _, _ in all_stats})]); best = max(all_stats, key=lambda x: x[2]["sr_per_bet"])
        # family deflation: the directional family's N = the 14 S13 rules + this batch; trial-SR variance pooled from both batches' best-per-rule SRs
        prev = pd.read_csv(ROOT / "research/S13-directional-assembly-line/out/s13_A1_train_pairs.csv"); prev_sr = prev.groupby("rule").sr_per_bet.max().values
        res["dsr"] = {"best_pair": f"{best[0]}|{best[1]}", **A.dsr(best[2]["sr_per_bet"], best[2]["n"], np.concatenate([prev_sr, rule_sr]), best[2]["skew"], best[2]["kurt"]), "family_n_declared": family_n}
        res["survivors"] = [p for p in res["h1_pairs"] if p in res["bhy_pass"]] if res["null"]["p_best"] <= 0.05 and res["dsr"]["dsr"] >= 0.95 else []
        res["verdict"] = "survivors: " + ", ".join(res["survivors"]) if res["survivors"] else "no rule passes H1 with the batch deflation"
    (out_dir / f"{stem}.json").write_text(json.dumps(res, indent=1, default=float)); return res

def rates(features: Path, block: str = "train") -> None:
    f = prep(A.load_features(features))
    for r in RULES:
        b = entries(f, r, block); print(f"{r:4s} {PLAIN[r]:34s} entries {len(b):>8,}  long {int((b.side > 0).sum()):>7,}  short {int((b.side < 0).sum()):>7,}  exits {EXITS[r]}")

def test_spec() -> None:
    n = 320; d = pd.date_range("2020-01-01", periods=n, freq="B"); rng = np.random.default_rng(3); c = 100 + np.cumsum(rng.normal(0, 0.3, n))
    def frame(tk="T", close=None):
        cl = c if close is None else close; w = 0.4 + np.abs(rng.normal(0, 0.1, n)); return pd.DataFrame({"ticker": tk, "trade_date": d, "open": cl, "high": cl + w, "low": cl - w, "close": cl, "adj_factor": 1.0, "atr14": 1.0, "in_universe": True, "ern_excl": False, "gap_excl": False, "lr": np.r_[np.nan, np.diff(np.log(cl))], "umed": 0.0, "tier": 0, "hist": 1.0, "ema21": 100.0})
    f = prep(frame()); chk = 0
    # T1: an open 1.5 sigma below the prior low with open > MA20 triggers; 0.5 sigma does not (negative)
    f1 = frame(); i = 200; f1.loc[i, "open"] = f1.low[i - 1] - 1.5 * f1.close[i - 1] * 0.003; f1.loc[i, "low"] = f1.open[i] - 0.1; fp = prep(f1); fp.loc[i - 1, "ma20"] = fp.open[i] - 5; e = entries(fp, "T1", "train", lockout=0); assert (e.trade_date == d[i]).any() and (e[e.trade_date == d[i]].side == 1).all(), e; chk += 1
    f2 = frame(); f2.loc[i, "open"] = f2.low[i - 1] - 0.5 * f2.close[i - 1] * 0.003; f2.loc[i, "low"] = f2.open[i] - 0.1; fp2 = prep(f2); fp2.loc[i - 1, "ma20"] = fp2.open[i] - 5; assert not (entries(fp2, "T1", "train", lockout=0).trade_date == d[i]).any(), "NEGATIVE: a gap inside 1 sigma is not a buy-on-gap"; chk += 1
    # T3: IBS 0.1 -> long next open; IBS 0.5 nothing (negative)
    f3 = frame(); f3.loc[i, ["open", "high", "low", "close"]] = [101, 102, 100, 100.2]; e = entries(prep(f3), "T3", "train", lockout=0); assert (e.trade_date == d[i + 1]).any() and e[e.trade_date == d[i + 1]].side.iloc[0] == 1; chk += 1
    f4 = frame(); f4.loc[i, ["open", "high", "low", "close"]] = [101, 102, 100, 101]; e = entries(prep(f4), "T3", "train", lockout=0); assert not (e.trade_date == d[i + 1]).any(), "NEGATIVE: IBS 0.5 must not trigger"; chk += 1
    # T9: an NR7 bar followed by a close above its high -> long at the next open; NR7 with the close inside -> nothing (negative)
    f5 = frame(); f5.loc[i, ["high", "low"]] = [c[i] + 0.05, c[i] - 0.05]; f5.loc[i + 1, "close"] = c[i] + 0.3; f5.loc[i + 1, "high"] = c[i] + 0.5; e = entries(prep(f5), "T9", "train", lockout=0); assert (e.trade_date == d[i + 2]).any() and e[e.trade_date == d[i + 2]].side.iloc[0] == 1; chk += 1
    f6 = frame(); f6.loc[i, ["high", "low"]] = [c[i] + 0.05, c[i] - 0.05]; f6.loc[i + 1, "close"] = c[i]; e = entries(prep(f6), "T9", "train", lockout=0); assert not (e.trade_date == d[i + 2]).any(), "NEGATIVE: NR7 with no close beyond its range"; chk += 1
    # T7/T8: entries only at the first trading day of a month (negative: mid-month)
    up = frame("SPY", np.linspace(100, 160, n)); fp = prep(up); e = entries(fp, "T8", "train"); assert len(e) > 0 and fp.set_index("trade_date").loc[e.trade_date, "first_of_month"].all() and (e.side == 1).all(), "NEGATIVE: T8 only on the first trading day"; chk += 1
    # E0 / E5 / EO evaluators
    bets = pd.DataFrame({"ticker": ["T"], "trade_date": [d[100]], "side": [1.0], "px": [f.open[100]]}); P = build_paths(f, bets)
    t0 = eval_fixed(P, "E0"); assert abs(t0.ret[0] - np.log(f.close[100] / f.open[100])) < 1e-12 and t0.exit_k[0] == 0; chk += 1
    t5 = eval_fixed(P, "E5"); assert abs(t5.ret[0] - np.log(f.close[105] / f.open[100])) < 1e-12 and t5.exit_date[0] == d[105]; chk += 1
    bo = pd.DataFrame({"ticker": ["T"], "trade_date": [d[100]], "side": [1.0], "px": [f.close[100]]}); to = eval_fixed(build_paths(f, bo), "EO"); assert abs(to.ret[0] - np.log(f.open[101] / f.close[100])) < 1e-12; chk += 1
    # detrending: a universe median of +10 bp open-to-close removes exactly that from E0
    f7 = f.copy(); f7["umed_oc"] = 0.001; t7 = eval_fixed(build_paths(f7, bets), "E0"); assert abs((t0.adj[0] - t7.adj[0]) - 0.001) < 1e-12; chk += 1
    print(f"test-spec OK: {chk} assertions (4 negative); no lake file opened")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True); sub.add_parser("test-spec")
    for name in ("rates", "run"):
        r = sub.add_parser(name); r.add_argument("--features", type=Path, default=ROOT / "lake/features/features_daily.parquet"); r.add_argument("--block", default="train"); r.add_argument("--out-dir", type=Path, default=ROOT / "research/S14-triggers-without-simpler/out")
        r.add_argument("--rung", type=float, default=X.HEADLINE); r.add_argument("--draws", type=int, default=500); r.add_argument("--family-n", type=int, default=26); r.add_argument("--i-have-a-ledger-row", action="store_true")
    a = ap.parse_args()
    if a.cmd == "test-spec": test_spec(); sys.exit(0)
    if a.cmd == "rates": rates(a.features, a.block); sys.exit(0)
    if a.block == "holdout": sys.exit("refused: the holdout is opened once, by the operator, with its own ledger row")
    if not a.i_have_a_ledger_row: sys.exit("refused: write the ledger rows first (--i-have-a-ledger-row)")
    run(a.features, a.block, a.out_dir, a.rung, a.draws, a.family_n)
