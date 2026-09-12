"""S12 — the exit surface on the desk's early entry (HYPOTHESIS s2 grid, s4 outcomes, s5 A1/A2).
Cells: stop S in {1.5, 2.0, 2.5} ATR from the 21 EMA on a CLOSE (exit next open) x profit rule P in {none, T1.5, T2.5, T3.5 (touch of
EMA21 +/- k*ATR intrabar, filled at the level), INFL (histogram against the position two bars running, exit next open), LADDER
(1/3 at T1.5, 1/3 at T2.5, rest on INFL)} x time barrier N in {10, 20, 40} bars (exit at the open after N bars). Worst case on a bar:
a target touched on a bar whose close is beyond the stop scores as the stop. One position per name per cell; a fill while a bet is
open is skipped. Return per bet = side * log(exit / fill) minus the same-day universe median cumulative log return over the bet's
bars, at cost rungs 0 / 5 / 10 bp per side + $0.01/share; ATR units = side * (exit - fill) / ATR14 at the fill.
Refuses to run without --i-have-a-ledger-row; the validation block needs --i-have-frozen-variants and the frozen train selection;
the holdout is refused unconditionally. Commands: test-spec | run | control."""
from __future__ import annotations
import argparse, hashlib, json, sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[3]
STOPS = (1.5, 2.0, 2.5); PROFITS = ("none", "T1.5", "T2.5", "T3.5", "INFL", "LADDER"); TIMES = (10, 20, 40); NMAX = 40
RUNGS = (0.0, 5.0, 10.0); HEADLINE = 5.0; TICK = 0.01
BLOCKS = {"train": ("2016-07-01", "2021-12-31"), "valid": ("2022-01-01", "2024-12-31")}
EMBARGO = 20   # trading bars between the train block's last bar and the first validation entry (S16 / S18 / qb.lake convention)


def block_calendar(dates, block: str):
    """(first entry date, last entry date, last bar an outcome may read) for `block` on the trading calendar `dates` (2026-09-12, data
    audit F3). Validation entries start EMBARGO bars after the train block's end; train outcomes may read up to EMBARGO bars past the
    train end (the embargo window belongs to no block's entries); validation outcomes stop at the block's last bar (the holdout has no
    embargo and is never read). The holdout is refused."""
    if block not in BLOCKS: raise ValueError(f"block {block!r}: the holdout is opened once, by the operator, with its own ledger row")
    cal = np.array(sorted(pd.to_datetime(pd.Series(np.asarray(dates))).unique()), dtype="datetime64[ns]")
    lo, hi = (pd.Timestamp(x) for x in BLOCKS[block]); k_train = int(np.searchsorted(cal, np.datetime64(pd.Timestamp(BLOCKS["train"][1])), side="right"))
    if block == "valid": lo = max(lo, pd.Timestamp(cal[min(k_train + EMBARGO, len(cal) - 1)])); hard = hi
    else: hard = pd.Timestamp(cal[min(k_train + EMBARGO - 1, len(cal) - 1)])
    return lo, hi, hard


def entries_in_block(trade_dates: pd.Series, dates, block: str) -> pd.Series:
    """Boolean mask of entry bars admissible for `block` (embargo-aware)."""
    lo, hi, _ = block_calendar(dates, block); d = pd.to_datetime(trade_dates); return (d >= lo) & (d <= hi)
CELLS = [(s, p, n) for s in STOPS for p in PROFITS for n in TIMES]
cell_name = lambda c: f"S{c[0]}|{c[1]}|N{c[2]}" if len(c) == 3 else "|".join(map(str, c))

# ---------------------------------------------------------------------------------------------------------------- paths
def build_paths(bars: pd.DataFrame, bets: pd.DataFrame, nmax: int = NMAX, block: str | None = None) -> dict:
    """bars: all rows of the entries table (ticker, trade_date, open, high, low, close, ema21, atr14, hist, adj_factor, umed).
    bets: rows with an entry (ticker, trade_date = the fill bar, side, px). Returns arrays (n_bets, nmax + 2) of the path from the
    fill bar (k = 0) to nmax + 1 bars after it, plus hist two bars before the fill. Bets without nmax + 1 bars ahead are dropped.
    `block` (2026-09-12, audit F3): no path bar beyond the block's hard end (`block_calendar`) — beyond it every price and indicator
    column is frozen at the hard-end bar and the universe median is zero, so any exit that has not fired resolves at the hard-end
    close as a time exit and no later bar (the holdout, or the next block past its embargo) is ever read. P["kmax"] holds each bet's
    last real column; P["beyond"] the frozen mask. block=None is the pre-audit behaviour (the recorded S12-S15 runs)."""
    bars = bars.sort_values(["ticker", "trade_date"]).reset_index(drop=True)
    pos = {t: (i0, i1) for t, (i0, i1) in ((t, (g.index[0], g.index[-1])) for t, g in bars.groupby("ticker", sort=False))}
    key = pd.Series(bars.index.values, index=pd.MultiIndex.from_arrays([bars.ticker, bars.trade_date]))
    idx = key.reindex(pd.MultiIndex.from_arrays([bets.ticker, bets.trade_date])).values
    ok = ~np.isnan(idx); idx = idx[ok].astype(int); bets = bets[ok].reset_index(drop=True)
    last = np.array([pos[t][1] for t in bets.ticker]); ok2 = idx + nmax + 1 <= last; idx = idx[ok2]; bets = bets[ok2].reset_index(drop=True)
    off = np.arange(-2, nmax + 2); I = idx[:, None] + off[None, :]; k0 = 2
    A = {c: bars[c].values[I] for c in ("open", "high", "low", "close", "ema21", "atr14", "hist")}
    um = bars["umed"].fillna(0.0).values; A["umed"] = um[I]
    A["date"] = bars["trade_date"].values[I]; A["adj"] = bars["adj_factor"].values[I]
    P = {"bets": bets, "A": A, "k0": k0}
    if block is not None and len(bets):
        _, hi, hard = block_calendar(bars["trade_date"].unique(), block)
        assert (pd.to_datetime(bets.trade_date) <= hi).all(), "a bet is dated after the block's last entry date"
        hard64 = np.datetime64(hard, "ns"); dates = A["date"].astype("datetime64[ns]")
        kmax = (dates <= hard64).sum(axis=1) - 1                     # last column on or before the hard end (>= k0: the entry bar itself is inside the block)
        beyond = np.arange(I.shape[1])[None, :] > kmax[:, None]; rows = np.arange(len(bets))
        for c in ("open", "high", "low", "close", "ema21", "atr14", "hist", "date", "adj"):
            A[c] = np.where(beyond, A[c][rows, kmax][:, None], A[c])
        A["umed"] = np.where(beyond, 0.0, A["umed"])
        P["kmax"] = kmax; P["beyond"] = beyond; P["hard_end"] = hard
    return P

def eval_cell(P: dict, S: float, prof: str, N: int) -> pd.DataFrame:
    """Vectorised first-event exits for one cell. Returns one row per bet (before the overlap skip)."""
    A, k0, bets = P["A"], P["k0"], P["bets"]; side = bets.side.values[:, None]; px = bets.px.values[:, None]
    o, h, l, c, e, a, hs = (A[x][:, k0:] for x in ("open", "high", "low", "close", "ema21", "atr14", "hist"))
    hprev1, hprev2 = A["hist"][:, k0 - 1:-1], A["hist"][:, k0 - 2:-2]     # hist[k-1], hist[k-2] aligned to k
    nb, L = c.shape; kk = np.arange(L)[None, :]
    stop = (side * (c - e) < -S * a)                                      # close beyond EMA21 -/+ S*ATR
    infl = (side * (hs - hprev1) < 0) & (side * (hprev1 - hprev2) < 0)    # two bars running against the position
    def target(kt):
        lvl = e + side * kt * a; hit = np.where(side > 0, h >= lvl, l <= lvl); return hit, lvl
    def first_exit(tgt_k):
        """Exit index, price and reason for a leg with target multiple tgt_k (None = no target)."""
        ex_k = np.full(nb, N, dtype=int); ex_px = np.full(nb, np.nan); reason = np.full(nb, "time", dtype=object)
        if tgt_k is not None: hit, lvl = target(tgt_k)
        for k in range(0, N + 1):
            pend = np.isnan(ex_px)
            if k == N:  # time barrier: exit at the open after N bars
                m = pend; ex_k[m] = N + 1; ex_px[m] = o[m, N + 1]; reason[m] = "time"; break
            st = stop[:, k] & pend
            if tgt_k is not None:
                th = hit[:, k] & pend & ~st                                  # a target on a stop-close bar scores as the stop
                ex_k[th] = k; ex_px[th] = lvl[th, k]; reason[th] = "target"
            ex_k[st] = k + 1; ex_px[st] = o[st, k + 1]; reason[st] = "stop"
            if prof in ("INFL", "LADDER") and tgt_k is None:
                inf = infl[:, k] & pend & ~st & (k >= 1)
                ex_k[inf] = k + 1; ex_px[inf] = o[inf, k + 1]; reason[inf] = "infl"
        return ex_k, ex_px, reason
    legs = {"none": [None], "T1.5": [1.5], "T2.5": [2.5], "T3.5": [3.5], "INFL": [None], "LADDER": [1.5, 2.5, None]}[prof]
    outs = [first_exit(t) for t in legs]
    ret = np.mean([bets.side.values * np.log(px_ / bets.px.values) for _, px_, _ in outs], axis=0)
    hold = np.max([k for k, _, _ in outs], axis=0).astype(float); ex_px_mean = np.mean([px_ for _, px_, _ in outs], axis=0)
    reason = outs[-1][2] if len(outs) == 1 else np.array(["ladder:" + "/".join(str(r) for r in rs) for rs in zip(*[r for _, _, r in outs])], dtype=object)
    # detrend: cumulative universe median log return over bars 1..exit bar (k) of each leg, averaged over legs
    um = A["umed"][:, k0:]; cum = np.cumsum(um[:, 1:], axis=1); cum = np.concatenate([np.zeros((nb, 1)), cum], axis=1)
    mkt = np.mean([cum[np.arange(nb), np.minimum(k, cum.shape[1] - 1)] for k, _, _ in outs], axis=0)
    adj = ret - bets.side.values * mkt
    fill_raw = bets.px.values / A["adj"][:, k0]                                # raw $ price for the per-share tick
    out = pd.DataFrame({"ticker": bets.ticker.values, "trade_date": bets.trade_date.values, "side": bets.side.values, "px": bets.px.values, "exit_k": hold, "exit_px": ex_px_mean, "reason": reason,
                        "ret": ret, "adj": adj, "atr_units": bets.side.values * (ex_px_mean - bets.px.values) / A["atr14"][:, k0]})
    out["exit_date"] = A["date"][np.arange(nb), k0 + hold.astype(int)]
    for r in RUNGS: out[f"adj_{int(r)}"] = adj - 2 * (r / 1e4) - 2 * TICK / fill_raw
    return out

def overlap_skip(df: pd.DataFrame) -> pd.DataFrame:
    """One open bet per name: a fill dated before the previous bet's exit is skipped."""
    keep = np.ones(len(df), dtype=bool); df = df.sort_values(["ticker", "trade_date"]).reset_index(drop=True)
    for t, g in df.groupby("ticker", sort=False):
        last_exit = pd.Timestamp.min
        for i in g.index:
            if df.at[i, "trade_date"] <= last_exit: keep[i] = False
            else: last_exit = df.at[i, "exit_date"]
    return df[keep].reset_index(drop=True)

# ---------------------------------------------------------------------------------------------------------------- statistics
def cluster_ci(x: np.ndarray, groups: np.ndarray, n_boot: int = 1000, seed: int = 7):
    """Percentile CI of the mean under a cluster bootstrap (resample clusters with replacement)."""
    g = pd.factorize(groups)[0]; s = np.bincount(g, weights=x); n = np.bincount(g).astype(float); G = len(s); rng = np.random.default_rng(seed)
    draws = rng.integers(0, G, size=(n_boot, G)); means = (s[draws].sum(1)) / (n[draws].sum(1))
    lo, hi = np.percentile(means, [2.5, 97.5]); p = 2 * min((means <= 0).mean(), (means >= 0).mean())
    return float(lo), float(hi), float(p)

def prom(x: np.ndarray, drop_biggest: bool = False):
    """Pardo's pessimistic return on margin, on unit capital: [AW(#W - sqrt(#W)) - AL(#L + sqrt(#L))]."""
    x = np.sort(x)[::-1]; x = x[1:] if drop_biggest and len(x) else x
    w, l = x[x > 0], -x[x < 0]; nw, nl = len(w), len(l)
    return float((w.mean() if nw else 0) * (nw - np.sqrt(nw)) - (l.mean() if nl else 0) * (nl + np.sqrt(nl)))

def hhi(x: np.ndarray):
    x = x[x != 0]; 
    if len(x) <= 2: return np.nan
    w = x / x.sum(); return float((np.sum(w ** 2) - 1 / len(w)) / (1 - 1 / len(w)))

def cell_stats(b: pd.DataFrame, rung: float = HEADLINE) -> dict:
    col = f"adj_{int(rung)}"; x = b[col].values; d = pd.to_datetime(b.trade_date)
    ci_day = cluster_ci(x, d.dt.strftime("%Y-%m-%d").values); ci_wk = cluster_ci(x, d.dt.strftime("%G-%V").values); ci_mo = cluster_ci(x, d.dt.strftime("%Y-%m").values)
    yrs = b.groupby(d.dt.year)[col].mean(); pos = b[b.side > 0][col]; neg = b[b.side < 0][col]
    return {"n": int(len(b)), "mean": float(x.mean()), "median": float(np.median(x)), "mean_atr": float(b.atr_units.mean()), "hit": float((b.ret > 0).mean()), "hold": float(b.exit_k.mean()),
            "ci_day": ci_day[:2], "ci_week": ci_wk[:2], "ci_month": ci_mo[:2], "p_day": ci_day[2], "p_week": ci_wk[2], "p_month": ci_mo[2], "p_max": max(ci_day[2], ci_wk[2], ci_mo[2]),
            "excl0_all": bool(ci_day[0] > 0 and ci_wk[0] > 0 and ci_mo[0] > 0) or bool(ci_day[1] < 0 and ci_wk[1] < 0 and ci_mo[1] < 0),
            "years_pos": f"{int((yrs > 0).sum())}/{len(yrs)}", "years_pos_share": float((yrs > 0).mean()), "long_mean": float(pos.mean()) if len(pos) else np.nan, "short_mean": float(neg.mean()) if len(neg) else np.nan,
            "prom": prom(x), "prom_bw": prom(x, True), "hhi_pos": hhi(x[x > 0]), "hhi_neg": hhi(-x[x < 0]), "bets_per_year": float(len(b) / max(len(yrs), 1)), "min_bets_year": int(b.groupby(d.dt.year).size().min()),
            "mean_0": float(b["adj_0"].mean()), "mean_10": float(b["adj_10"].mean()), "reasons": b.reason.astype(str).str.split(":").str[0].value_counts(normalize=True).round(3).to_dict()}

def bhy(pvals: np.ndarray, q: float = 0.05) -> np.ndarray:
    m = len(pvals); order = np.argsort(pvals); c = np.sum(1.0 / np.arange(1, m + 1)); thr = q * np.arange(1, m + 1) / (m * c)
    passed = pvals[order] <= thr; k = np.max(np.where(passed)[0]) + 1 if passed.any() else 0; out = np.zeros(m, dtype=bool); out[order[:k]] = True; return out

def plateau(stats: dict) -> dict:
    """Neighbour-smoothed PROM - biggest win along S and N for each P; floors; spike test (Pardo)."""
    sm = {}
    for (s, p, n), st in stats.items():
        nb = [stats[(s2, p, n2)]["prom_bw"] for s2 in STOPS for n2 in TIMES if abs(STOPS.index(s2) - STOPS.index(s)) <= 1 and abs(TIMES.index(n2) - TIMES.index(n)) <= 1]
        sm[(s, p, n)] = float(np.mean(nb))
    cands = [c for c, st in stats.items() if st["mean"] > 0 and st["min_bets_year"] >= 30]
    cands.sort(key=lambda c: sm[c], reverse=True); chosen = None; spikes = []
    for c in cands:
        s, p, n = c; own = stats[c]["prom_bw"]; nbrs = [stats[(s2, p, n2)]["prom_bw"] for s2 in STOPS for n2 in TIMES if (abs(STOPS.index(s2) - STOPS.index(s)) + abs(TIMES.index(n2) - TIMES.index(n))) == 1]
        if own <= 0 or all(abs(v - own) <= 0.10 * abs(own) for v in nbrs): chosen = c; break
        spikes.append(cell_name(c))
    return {"smoothed": {cell_name(c): v for c, v in sm.items()}, "selected": cell_name(chosen) if chosen else None, "rejected_as_spikes": spikes, "n_candidates": len(cands)}

def max_of_grid_null(bet_tables: dict, rung: float, draws: int = 500, seed: int = 7) -> dict:
    """Best-of-grid null in White's Reality Check form (Aronson p.341-344; template (h)): every cell's bet returns are zero-centred,
    the SAME random sign flip is applied to a given bet (ticker, fill date) in every cell it appears in, and the maximum cell mean per
    draw is kept. p = share of draws whose maximum reaches the observed best mean."""
    rng = np.random.default_rng(seed); col = f"adj_{int(rung)}"
    obs = {c: float(b[col].mean()) for c, b in bet_tables.items()}; best = max(obs, key=obs.get)
    keys = pd.Index(pd.unique(pd.concat([pd.Series(list(zip(b.ticker, b.trade_date))) for b in bet_tables.values()])))
    prepared = {c: (b[col].values - b[col].values.mean(), keys.get_indexer(list(zip(b.ticker, b.trade_date)))) for c, b in bet_tables.items()}
    mx = np.zeros(draws)
    for d in range(draws):
        sgn = rng.choice([-1.0, 1.0], size=len(keys)); mx[d] = max(float((xc * sgn[ix]).mean()) for xc, ix in prepared.values())
    p_best = float((mx >= obs[best]).mean())
    return {"best": cell_name(best), "best_mean": obs[best], "p_best": p_best, "null_q": {str(q): float(np.quantile(mx, q)) for q in (0.5, 0.9, 0.95, 0.99)}, "draws": draws, "form": "shared sign-flip per bet across cells, max cell mean per draw"}

# ---------------------------------------------------------------------------------------------------------------- run
def load_bars(entries: Path) -> pd.DataFrame:
    cols = ["ticker", "trade_date", "open", "high", "low", "close", "ema21", "atr14", "hist", "adj_factor", "tier", "side", "fill", "fill_side", "fill_px", "in_universe", "ern_excl", "gap_excl", "sqz_len", "fire"]
    b = pd.read_parquet(entries, columns=cols); b["trade_date"] = pd.to_datetime(b.trade_date); b = b.sort_values(["ticker", "trade_date"]).reset_index(drop=True)
    b["lr"] = np.log(b.close / b.groupby("ticker").close.shift(1)); um = b[b.in_universe].groupby("trade_date").lr.median().rename("umed"); b = b.merge(um, left_on="trade_date", right_index=True, how="left")
    return b

def bets_from_entries(b: pd.DataFrame, block: str, kind: str = "entry") -> pd.DataFrame:
    lo, hi = BLOCKS[block]
    if kind == "entry":
        prev_ok = b.groupby("ticker").in_universe.shift(1).fillna(False).astype(bool) & ~b.groupby("ticker").ern_excl.shift(1).fillna(False).astype(bool)
        m = b.fill & prev_ok & (b.trade_date >= lo) & (b.trade_date <= hi)
        return pd.DataFrame({"ticker": b.ticker[m].values, "trade_date": b.trade_date[m].values, "side": b.fill_side[m].values.astype(float), "px": b.fill_px[m].values})
    if kind == "control_touch":   # any-day 21-EMA touch: same order/fill on bars with tier == 0, 20-bar lockout per name
        ok = (b.tier == 0) & (b.side != 0) & (((b.side > 0) & (b.close > b.ema21)) | ((b.side < 0) & (b.close < b.ema21))) & b.in_universe & ~b.ern_excl & b.atr14.notna()
        lvl = b.groupby("ticker").ema21.shift(1); sp = b.groupby("ticker").side.shift(1); okp = b.groupby("ticker")["in_universe"].shift(1).fillna(False).astype(bool)
        fill = ok.groupby(b.ticker).shift(1).fillna(False).astype(bool) & (((sp > 0) & (b.low < lvl)) | ((sp < 0) & (b.high > lvl)))
        px = np.where(sp > 0, np.minimum(b.open, lvl), np.maximum(b.open, lvl))
        rows = b[fill & (b.trade_date >= lo) & (b.trade_date <= hi)]; keep = []; last = {}
        for i, t, d in zip(rows.index, rows.ticker, rows.trade_date):
            if t in last and (i - last[t]) <= 20: continue
            last[t] = i; keep.append(i)
        rows = rows.loc[keep]
        return pd.DataFrame({"ticker": rows.ticker.values, "trade_date": rows.trade_date.values, "side": sp[rows.index].values.astype(float), "px": px[rows.index]})
    if kind == "control_fire":    # the S1b-v2 fire trigger: entry at the open of the bar after the fire, side = histogram sign, 20-bar lockout
        m = b.fire & b.in_universe & ~b.ern_excl & (b.side != 0) & (b.trade_date >= lo) & (b.trade_date <= hi)
        rows = b[m]; keep = []; last = {}
        for i, t in zip(rows.index, rows.ticker):
            if t in last and (i - last[t]) <= 20: continue
            last[t] = i; keep.append(i)
        nxt = b.reindex([i + 1 for i in keep]); same = (nxt.ticker.values == b.ticker.reindex(keep).values)
        return pd.DataFrame({"ticker": nxt.ticker.values[same], "trade_date": nxt.trade_date.values[same], "side": b.side.reindex(keep).values.astype(float)[same], "px": nxt.open.values[same]})
    raise ValueError(kind)


def regime_split(bets: pd.DataFrame, rung: float = HEADLINE) -> dict:
    """Descriptive only (HYPOTHESIS s5): mean adjusted return by VIX bucket, SPY dealer-gamma sign and term-structure sign at the fill date."""
    mac = pd.read_parquet(ROOT / "lake/macro/macro_daily.parquet", columns=["trade_date", "vix_bucket", "gamma", "vix_ratio"]); mac["trade_date"] = pd.to_datetime(mac.trade_date)
    x = bets.merge(mac, on="trade_date", how="left"); col = f"adj_{int(rung)}"; out = {}
    for name, key in (("vix_bucket", x.vix_bucket.map({0: "VIX<20", 1: "20-25", 2: "25-35", 3: ">35"})), ("gamma", x.gamma.map({1: "positive", -1: "negative"})), ("term", np.where(x.vix_ratio.isna(), None, np.where(x.vix_ratio > 1, "backwardation", "contango")))):
        g = x.groupby(pd.Series(key, index=x.index), dropna=True)[col]; out[name] = {str(k): {"n": int(v.size), "mean_bp": round(float(v.mean()) * 1e4, 1)} for k, v in g}
    return out

def run(entries: Path, block: str, out_dir: Path, rung: float, draws: int, tag: str = "A1", kind: str = "entry", frozen: dict | None = None) -> dict:
    b = load_bars(entries); bets = bets_from_entries(b, block, kind); P = build_paths(b, bets)
    print(f"{tag} {block} {kind}: bets {len(bets)} -> with full path {len(P['bets'])}", flush=True)
    cells = CELLS if frozen is None else [c for c in CELLS if cell_name(c) in frozen["cells"]]
    tables, stats = {}, {}
    for c in cells:
        t = overlap_skip(eval_cell(P, *c)); tables[c] = t; stats[c] = cell_stats(t, rung); print(cell_name(c), stats[c]["n"], f"mean {stats[c]['mean']*1e4:.1f} bp", stats[c]["ci_month"], flush=True)
    res = {"arm": tag, "block": block, "kind": kind, "rung_bp": rung, "n_bets_input": int(len(P["bets"])), "cells": {cell_name(c): s for c, s in stats.items()}}
    if frozen is None:
        pv = np.array([stats[c]["p_max"] for c in cells]); passed = bhy(pv, 0.05); res["bhy_pass"] = [cell_name(c) for c, ok in zip(cells, passed) if ok]
        res["h1_cells"] = [cell_name(c) for c in cells if stats[c]["excl0_all"] and stats[c]["years_pos_share"] >= 0.7 and stats[c]["long_mean"] > 0 and stats[c]["short_mean"] > 0]
        pb = np.array([stats[c]["prom_bw"] for c in cells]); res["batch"] = {"mean_prom_bw": float(pb.mean()), "sd_prom_bw": float(pb.std()), "mean_minus_sd": float(pb.mean() - pb.std()), "share_cells_mean_pos": float(np.mean([stats[c]["mean"] > 0 for c in cells]))}
        res["plateau"] = plateau(stats); res["null"] = max_of_grid_null(tables, rung, draws)
        res["h1"] = bool(res["h1_cells"]) and res["batch"]["mean_minus_sd"] > 0
        res["operator_cell"] = stats[(2.0, "none", 40)]; res["taught_cell"] = stats[(2.0, "LADDER", 40)]
    out_dir.mkdir(parents=True, exist_ok=True); stem = f"s12_{tag}_{block}" + ("" if kind == "entry" else f"_{kind}")
    (out_dir / f"{stem}.json").write_text(json.dumps(res, indent=1, default=float))
    rows = [{"cell": cell_name(c), "S": c[0], "P": c[1], "N": c[2], **{k: v for k, v in s.items() if not isinstance(v, (list, dict))}} for c, s in stats.items()]; pd.DataFrame(rows).to_csv(out_dir / f"{stem}_cells.csv", index=False)
    keep = [c for c in cells if cell_name(c) in {res.get("plateau", {}).get("selected"), "S2.0|none|N40", "S2.0|LADDER|N40"} or frozen is not None]
    if keep: pd.concat([tables[c].assign(cell=cell_name(c)) for c in keep]).to_parquet(out_dir / f"{stem}_bets.parquet", index=False)
    M = pd.DataFrame({cell_name(c): tables[c].set_index(["ticker", "trade_date"])[f"adj_{int(rung)}"] for c in cells}); M.to_parquet(out_dir / f"{stem}_matrix.parquet")
    return res

# ---------------------------------------------------------------------------------------------------------------- test-spec
def test_spec() -> None:
    n = 80; d = pd.date_range("2021-01-04", periods=n, freq="B")
    def frame(closes, highs=None, lows=None, hist=None, ema=100.0, atr=1.0):
        closes = np.asarray(closes, float); highs = closes + 0.5 if highs is None else np.asarray(highs, float); lows = closes - 0.5 if lows is None else np.asarray(lows, float)
        return pd.DataFrame({"ticker": "T", "trade_date": d[:len(closes)], "open": closes, "high": highs, "low": lows, "close": closes, "ema21": ema, "atr14": atr, "hist": np.ones(len(closes)) if hist is None else np.asarray(hist, float), "adj_factor": 1.0, "umed": 0.0, "in_universe": True, "ern_excl": False, "tier": 1, "side": 1, "fill": False, "fill_side": 0, "fill_px": np.nan, "gap_excl": False, "sqz_len": 5, "lr": 0.0})
    chk = 0
    # (1) stop: a close 1.9 ATR below the EMA must not stop; 2.1 must, with exit at the NEXT open
    c = np.full(n, 100.0); c[3] = 100 - 1.9; f = frame(c); bets = pd.DataFrame({"ticker": ["T"], "trade_date": [d[1]], "side": [1.0], "px": [100.0]}); P = build_paths(f, bets)
    t = eval_cell(P, 2.0, "none", 40); assert t.reason[0] == "time" and t.exit_k[0] == 41, t.iloc[0].to_dict(); chk += 1
    c[3] = 100 - 2.1; c[4] = 97.0; f = frame(c); P = build_paths(f, bets); t = eval_cell(P, 2.0, "none", 40); assert t.reason[0] == "stop" and t.exit_k[0] == 3 and abs(t.exit_px[0] - 97.0) < 1e-9, t.iloc[0].to_dict(); chk += 1
    # (2) INFL: one falling histogram bar must not exit; two in a row must (exit next open)
    h = np.ones(n); h[3] = 0.5; f = frame(np.full(n, 100.0), hist=h); P = build_paths(f, bets); t = eval_cell(P, 2.0, "INFL", 40); assert t.reason[0] == "time", "NEGATIVE: one falling bar exited"; chk += 1
    h[4] = 0.2; f = frame(np.full(n, 100.0), hist=h); P = build_paths(f, bets); t = eval_cell(P, 2.0, "INFL", 40); assert t.reason[0] == "infl" and t.exit_k[0] == 4, t.iloc[0].to_dict(); chk += 1
    # (3) a target touched on a bar whose close is beyond the stop scores as the stop
    c = np.full(n, 100.0); hi = c + 0.5; hi[2] = 102.0; c2 = c.copy(); c2[2] = 97.5; f = frame(c2, highs=hi); P = build_paths(f, bets); t = eval_cell(P, 2.0, "T1.5", 40); assert t.reason[0] == "stop", "NEGATIVE: target on a stop bar must score as the stop"; chk += 1
    hi2 = np.full(n, 100.5); hi2[5] = 101.6; f = frame(np.full(n, 100.0), highs=hi2); P = build_paths(f, bets); t = eval_cell(P, 2.0, "T1.5", 40); assert t.reason[0] == "target" and abs(t.exit_px[0] - 101.5) < 1e-9 and t.exit_k[0] == 4, t.iloc[0].to_dict(); chk += 1
    # (4) LADDER = mean of three legs: T1.5 hit, T2.5 hit, last third on INFL
    hi3 = np.full(n, 100.5); hi3[3] = 101.6; hi3[6] = 102.6; h3 = np.ones(n); h3[9] = 0.5; h3[10] = 0.2; f = frame(np.full(n, 100.0), highs=hi3, hist=h3); P = build_paths(f, bets); t = eval_cell(P, 2.0, "LADDER", 40)
    exp = (np.log(101.5 / 100) + np.log(102.5 / 100) + np.log(100 / 100)) / 3; assert abs(t.ret[0] - exp) < 1e-9 and str(t.reason[0]).startswith("ladder:target/target/infl"), (t.ret[0], exp, t.reason[0]); chk += 1
    # (5) time barrier: exit at the open after N bars
    f = frame(np.full(n, 100.0)); P = build_paths(f, bets); t = eval_cell(P, 2.0, "none", 10); assert t.exit_k[0] == 11 and t.reason[0] == "time"; chk += 1
    # (6) overlap: a second fill while the first bet is open is skipped
    two = pd.DataFrame({"ticker": ["T", "T"], "trade_date": [d[1], d[3]], "side": [1.0, 1.0], "px": [100.0, 100.0]}); P = build_paths(f, two); t = overlap_skip(eval_cell(P, 2.0, "none", 10)); assert len(t) == 1, "NEGATIVE: overlapping fill not skipped"; chk += 1
    # (7) costs: the 5 bp rung subtracts 2 x 5 bp + 2 ticks; detrending with a flat median leaves the return unchanged
    t = eval_cell(build_paths(f, bets), 2.0, "none", 10); assert abs((t.adj_0[0] - t.adj_5[0]) - 2 * 5e-4) < 1e-12 and abs(t.adj_0[0] - t.ret[0] + 2 * TICK / 100) < 1e-12; chk += 1
    f2 = f.copy(); f2["umed"] = 0.001; t2 = eval_cell(build_paths(f2, bets), 2.0, "none", 10); assert abs((t.adj[0] - t2.adj[0]) - 0.001 * 11) < 1e-9, (t.adj[0], t2.adj[0]); chk += 1   # 11 bars of median drift removed
    # (8) short side mirrors: a close 2.1 ATR ABOVE the EMA stops a short
    c = np.full(n, 100.0); c[3] = 102.1; c[4] = 103.0; f = frame(c); sb = pd.DataFrame({"ticker": ["T"], "trade_date": [d[1]], "side": [-1.0], "px": [100.0]}); t = eval_cell(build_paths(f, sb), 2.0, "none", 40); assert t.reason[0] == "stop" and abs(t.ret[0] - (-np.log(103 / 100))) < 1e-9; chk += 1
    # (9) statistics helpers: prom drops the biggest win; bhy passes nothing on uniform p
    assert prom(np.array([0.02, 0.01, -0.01])) > prom(np.array([0.02, 0.01, -0.01]), True); assert not bhy(np.array([0.5, 0.6, 0.7])).any(); chk += 1
        # (2026-09-12, audit F3) block calendar and path truncation
    cal = pd.bdate_range("2021-11-01", "2022-03-31"); cal = cal[cal != pd.Timestamp("2022-01-17")]   # a 2021-12-31 .. 2022-01 calendar with MLK day out
    lo_v, hi_v, hard_v = block_calendar(cal, "valid"); lo_t, hi_t, hard_t = block_calendar(cal, "train")
    assert lo_v == pd.Timestamp("2022-02-01") and hard_v == pd.Timestamp("2024-12-31") and hi_t == pd.Timestamp("2021-12-31") and hard_t == pd.Timestamp("2022-01-31"), (lo_v, hard_t)   # 20 bars: Jan 3 .. Jan 31 2022
    assert (~entries_in_block(pd.Series([pd.Timestamp("2022-01-05")]), cal, "valid")).all() and entries_in_block(pd.Series([pd.Timestamp("2022-02-01")]), cal, "valid").all(), "NEGATIVE: an entry inside the embargo must not be admissible"; chk += 1
    try: block_calendar(cal, "holdout"); raise AssertionError("holdout must be refused")
    except ValueError: chk += 1
    # a train bet entered 5 bars before the hard end with a 40-bar path: every column beyond the hard end is frozen, the fixed exit resolves at the hard-end close, no later date is read
    n2 = 120; d2 = pd.bdate_range("2021-11-01", periods=n2); d2 = d2[d2 != pd.Timestamp("2022-01-17")][:n2 - 1]
    px_ = 100 + np.arange(len(d2)) * 0.5   # a rising close: without the freeze a long's 21-bar exit would be higher than the hard-end close
    fb = pd.DataFrame({"ticker": "T", "trade_date": d2, "open": px_, "high": px_ + 0.2, "low": px_ - 0.2, "close": px_, "ema21": px_ - 1.0, "atr14": 1.0, "hist": 1.0, "adj_factor": 1.0, "umed": 0.001})
    i_hard = int(np.where(d2 == pd.Timestamp("2022-01-31"))[0][0]); i_end = int(np.where(d2 == pd.Timestamp("2021-12-31"))[0][0]); ent = d2[i_end]   # the last train entry; 20 embargo bars follow
    Pt = build_paths(fb, pd.DataFrame({"ticker": ["T"], "trade_date": [ent], "side": [1.0], "px": [float(px_[i_end])]}), 40, block="train")
    assert Pt["kmax"][0] == 2 + 20 and (Pt["A"]["date"][0, Pt["kmax"][0]:] == np.datetime64(pd.Timestamp("2022-01-31"), "ns")).all() and (Pt["A"]["close"][0, 22:] == px_[i_hard]).all() and (Pt["A"]["umed"][0, 23:] == 0).all() and Pt["A"]["umed"][0, 22] != 0, "frozen path wrong"; chk += 1
    t21 = eval_cell(Pt, 2.0, "none", 21)   # the 21st bar is the first beyond the hard end: the exit is the hard-end close, dated 2022-01-31
    assert abs(t21.ret[0] - np.log(px_[i_hard] / px_[i_end])) < 1e-12 and pd.Timestamp(t21.exit_date[0]) == pd.Timestamp("2022-01-31") and t21.reason[0] == "time", "an exit past the hard end must resolve at the hard-end close"; chk += 1
    Pn = build_paths(fb, pd.DataFrame({"ticker": ["T"], "trade_date": [ent], "side": [1.0], "px": [float(px_[i_end])]}), 40, block=None)
    assert eval_cell(Pn, 2.0, "none", 21).ret[0] > t21.ret[0] + 1e-9, "NEGATIVE: without the block the path reads past the hard end (the recorded behaviour)"; chk += 1
    # NEGATIVE: a stop that would only trigger after the hard end does not trigger (prices are frozen), and a bet dated inside the embargo is refused as a train entry
    fb2 = fb.copy(); fb2.loc[fb2.trade_date > pd.Timestamp("2022-01-31"), "close"] = 50.0   # a crash after the hard end
    Ps = build_paths(fb2, pd.DataFrame({"ticker": ["T"], "trade_date": [ent], "side": [1.0], "px": [float(px_[i_end])]}), 40, block="train")
    assert eval_cell(Ps, 2.0, "none", 40).reason[0] == "time" and abs(eval_cell(Ps, 2.0, "none", 40).exit_px[0] - px_[i_hard]) < 1e-12, "NEGATIVE: a post-hard-end stop must not fire"; chk += 1
    try: build_paths(fb, pd.DataFrame({"ticker": ["T"], "trade_date": [d2[i_end + 3]], "side": [1.0], "px": [100.0]}), 40, block="train"); raise AssertionError("late entry must be refused")
    except AssertionError as e_:
        if "must be refused" in str(e_): raise
        chk += 1
    print(f"test-spec OK: {chk} assertions (8 negative); no lake file opened")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True); sub.add_parser("test-spec")
    for name in ("run", "control", "regimes"):
        r = sub.add_parser(name); r.add_argument("--entries", type=Path, default=ROOT / "lake/s12/s12_entries.parquet"); r.add_argument("--block", required=True); r.add_argument("--out-dir", type=Path, default=ROOT / "research/S12-early-squeeze-entry/out")
        r.add_argument("--rung", type=float, default=HEADLINE); r.add_argument("--draws", type=int, default=500); r.add_argument("--i-have-a-ledger-row", action="store_true"); r.add_argument("--i-have-frozen-variants", action="store_true"); r.add_argument("--frozen", type=Path)
    a = ap.parse_args()
    if a.cmd == "test-spec": test_spec(); sys.exit(0)
    if a.block == "holdout": sys.exit("refused: the holdout is opened once, by the operator, with its own ledger row")
    if not a.i_have_a_ledger_row: sys.exit("refused: write the ledger row first (--i-have-a-ledger-row)")
    frozen = None
    if a.block == "valid":
        if not a.i_have_frozen_variants or not a.frozen: sys.exit("refused: the validation block needs --i-have-frozen-variants and --frozen <train selection json>")
        frozen = json.loads(a.frozen.read_text())
    if a.cmd == "run": run(a.entries, a.block, a.out_dir, a.rung, a.draws, "A1" if a.block == "train" else "A2", "entry", frozen)
    elif a.cmd == "control":
        for kind in ("control_touch", "control_fire"): run(a.entries, a.block, a.out_dir, a.rung, 100, "CTRL", kind, {"cells": ["S2.0|none|N40", "S2.0|LADDER|N40", "S2.0|INFL|N40", "S2.0|T2.5|N40", "S1.5|T1.5|N10"]})
    elif a.cmd == "regimes":
        bets = pd.read_parquet(a.out_dir / f"s12_A1_{a.block}_bets.parquet"); res = {c: regime_split(g, a.rung) for c, g in bets.groupby("cell")}
        (a.out_dir / f"s12_A1_{a.block}_regimes.json").write_text(json.dumps(res, indent=1)); print(json.dumps(res, indent=1))
