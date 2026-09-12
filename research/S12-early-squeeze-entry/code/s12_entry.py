"""S12 — the desk's early squeeze entry (operator rule, 2026-09-06 late):
"wait at least 3 dots and buy around the 21 EMA; it does not have to be ideal; exit if -2 ATR from the 21 EMA."

Event (HYPOTHESIS s2): bars split-adjusted first (from the vendor split table since 2026-09-12); Squeeze Ultra tiers per indicators/squeeze-ultra.md s3 (EMA-basis Bollinger,
SMA-basis Keltner with EMA true range, L = 21; black dot is in squeeze, operator ruling 2026-09-04). On bar t with
tier >= 1, sqz_len >= 3, hist != 0 and close on the histogram's side of EMA21, a resting order at EMA21_t is live for bar t+1
(the course's GTC limit at the 21 EMA). It fills on bar t+1 if price trades through that level (low < level for a long): price = min(open, level) for a
long (max for a short) — a gap through the level fills at the open (the course's "one-day flush"). One entry per squeeze run;
the order is cancelled unfilled when the run ends (tier -> 0). Stop: close beyond EMA21 -/+ 2 * ATR14 (Wilder) -> exit at the
next open. Profit exit and maximum hold: registered in HYPOTHESIS s2 when the operator rules; `build` writes NO outcome column.

Commands: test-spec | build | rates | truncate-test. `outcomes` is gated behind a ledger row and is not implemented until
the exit rule is registered.
"""
from __future__ import annotations
import argparse, hashlib, json, sys
from datetime import date
from pathlib import Path
import numpy as np
import pandas as pd

L = 21
KC_K = (1.0, 1.5, 2.0)
BB_N = 2.0
MIN_DOTS = 3            # operator: "wait at least 3 dots"
STOP_ATR = 2.0          # operator: "exit if -2 ATR from 21 EMA"
ATR_N = 14              # course convention ATR(14, Wilders)
SPLIT_LO, SPLIT_HI = 0.6, 1.6
_CAND = [1/2, 1/3, 1/4, 1/5, 1/6, 1/7, 1/8, 1/10, 1/12, 1/15, 1/20, 1/25, 1/30, 1/40, 1/50, 2/3, 3/2, 2, 3, 4, 5, 6, 7, 8, 10, 12, 15, 20, 25, 30, 40, 50]
SNAP_TOL = 0.04   # snap the observed open gap to a clean split ratio when within 4% of it
GAP_EXCL = 80     # a gap that is NOT a clean split (takeover, blow-up, reused ticker) is left unadjusted and the next 80 bars are excluded
# Splits are taken from the vendor table (data audit 2026-09-12, F2; the price-only snap adjusted real +/-50-300 % days away):
# lake/corpactions/splits.parquet, the 703 mirror's massive-stocks/corpactions/splits.parquet copied verbatim (ex_date, split_from,
# split_to, ratio = split_to / split_from; the price factor is 1 / ratio). A vendor row is APPLIED at its ex-date (the first bar on or
# within VENDOR_WINDOW_DAYS after it) when the bars agree: |log(open / prior close x ratio)| <= max(SNAP_TOL, VENDOR_TOL_FRAC x |log ratio|)
# (reverse-split days on small names move 5-30 %; a 10 % stock dividend must still step ~9 %). Every vendor row is applied, inside or
# outside the [0.6, 1.6] band. A price gap with no applied vendor split is a real discontinuity -> the gap treatment. Unmatched vendor
# rows inside the name's span (no bar in the window, or bars that do not step) are counted, listed, and NOT applied. The share-volume error is kept as a diagnostic only.
VENDOR_WINDOW_DAYS, VENDOR_TOL_FRAC = 10, 0.5
VOL_PRE, VOL_POST, VOL_MIN = (-25, -5), (5, 25), 10
UNIV_TOP, MIN_CLOSE, MIN_DVOL, W_DVOL = 1500, 10.0, 10_000_000.0, 21   # S1b-v2 s2
ERN_BARS, ERN_MOVE = 15, 0.03                                          # S1b-v2: kink within TB_H+5 bars and implied move >= 3%
BLOCKS = {"train": ("2016-07-01", "2021-12-31"), "valid": ("2022-01-01", "2024-12-31"), "holdout": ("2025-01-01", "2026-06-30")}


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()[:16]


def volume_log_err(vol: np.ndarray, i: int, ratio: float) -> float:
    """Diagnostic: log((post / pre median share volume) x price_ratio): ~0 for a clean k:1 split (price_ratio = 1/k). NaN when either
    window has fewer than VOL_MIN bars or a non-positive median. Not used for classification (the vendor table is)."""
    pre = vol[max(0, i + VOL_PRE[0]):max(0, i + VOL_PRE[1])]; post = vol[i + VOL_POST[0]:i + VOL_POST[1]]
    if len(pre) < VOL_MIN or len(post) < VOL_MIN: return np.nan
    a, b = np.nanmedian(pre), np.nanmedian(post)
    if not (a > 0 and b > 0): return np.nan
    return float(np.log((b / a) * ratio))


def load_vendor_splits(path: Path) -> dict[str, pd.DataFrame]:
    """The vendor split table keyed by panel ticker (vendor '.' share-class separator -> the panel's '_'); ratio > 0 and != 1 only."""
    v = pd.read_parquet(path, columns=["ticker", "ex_date", "split_from", "split_to", "ratio", "id"])
    v = v[(v["ratio"] > 0) & (v["ratio"] != 1.0)].copy(); v["ex_date"] = pd.to_datetime(v["ex_date"]); v["tk"] = v["ticker"].str.replace(".", "_", regex=False)
    return {t: g.sort_values("ex_date").reset_index(drop=True) for t, g in v.groupby("tk", sort=False)}


def split_adjust(g: pd.DataFrame, vendor: pd.DataFrame | None) -> pd.DataFrame:
    """Backward split adjustment from the VENDOR split table (2026-09-12). `vendor`: this ticker's rows (ex_date, ratio) or None.
    Each vendor row is applied at the first bar on or within VENDOR_WINDOW_DAYS after its ex-date if the bars agree with it
    (|log(open / prior close x ratio)| <= max(SNAP_TOL, VENDOR_TOL_FRAC x |log ratio|)); every bar before an applied split bar is
    multiplied by the product of the price factors (1 / ratio) of all later applied splits. Volume is left raw (dollar volume is
    split-invariant). A price gap (close / prior and open / prior both outside [0.6, 1.6]) with no applied vendor split is a real
    discontinuity: unadjusted, GAP_EXCL bars excluded after it. Unmatched vendor rows are recorded in g.attrs['vendor_unmatched']."""
    g = g.copy().reset_index(drop=True)
    pc = g["close"].shift(1)
    r, ro = g["close"] / pc, g["open"] / pc
    cand = ((r < SPLIT_LO) | (r > SPLIT_HI)) & ((ro < SPLIT_LO) | (ro > SPLIT_HI))
    ratio = np.ones(len(g)); is_split = np.zeros(len(g), dtype=bool); unmatched = []
    if vendor is not None and len(vendor):
        dates = g["trade_date"].to_numpy(dtype="datetime64[ns]"); rov = ro.to_numpy(dtype=float)
        for ex, vr, vid in zip(vendor["ex_date"].to_numpy(dtype="datetime64[ns]"), vendor["ratio"].to_numpy(dtype=float), vendor["id"]):
            if ex < dates[0] or ex > dates[-1]: continue          # outside this name's bars: nothing to adjust, not an unmatched row
            j = int(np.searchsorted(dates, ex, side="left"))
            if j >= len(g) or (dates[j] - ex) > np.timedelta64(VENDOR_WINDOW_DAYS, "D") or j == 0 or not np.isfinite(rov[j]) or rov[j] <= 0:
                unmatched.append({"ex_date": str(ex)[:10], "ratio": vr, "id": vid, "why": "no bar in window" if (j >= len(g) or (dates[j] - ex) > np.timedelta64(VENDOR_WINDOW_DAYS, "D")) else "no prior bar"}); continue
            err = abs(np.log(rov[j] * vr)); tol = max(SNAP_TOL, VENDOR_TOL_FRAC * abs(np.log(vr)))
            if err <= tol: is_split[j] = True; ratio[j] *= 1.0 / vr
            else: unmatched.append({"ex_date": str(ex)[:10], "ratio": vr, "id": vid, "why": f"bars do not step (open/prior {rov[j]:.4f}, err {err:.3f} > tol {tol:.3f})"})
    ratio = pd.Series(ratio, index=g.index); is_split = pd.Series(is_split, index=g.index)
    is_gap = cand & ~is_split
    factor = ratio[::-1].cumprod()[::-1] / ratio          # product of split price factors strictly after this bar
    for col in ("open", "high", "low", "close"):
        g[col] = g[col] * factor
    g["split_bar"] = is_split
    g["split_ratio"] = ratio.where(is_split, np.nan)
    g["gap_bar"] = is_gap
    g["gap_ratio"] = ro.where(is_gap, np.nan)
    bar = np.arange(len(g)); last_gap = pd.Series(np.where(is_gap, bar, np.nan), index=g.index).ffill()
    g["gap_excl"] = (bar - last_gap).between(0, GAP_EXCL).fillna(False)
    g["adj_factor"] = factor
    vol = g["volume"].to_numpy(dtype=float) if "volume" in g else np.full(len(g), np.nan); verr = np.full(len(g), np.nan)
    for j in np.flatnonzero(is_split.to_numpy()): verr[j] = volume_log_err(vol, j, float(ratio.iloc[j]))
    g["split_vol_err"] = verr
    g.attrs["vendor_unmatched"] = unmatched
    return g


def _tr(g):
    pc = g["close"].shift(1)
    return pd.concat([g["high"] - g["low"], (g["high"] - pc).abs(), (g["low"] - pc).abs()], axis=1).max(axis=1)


def _linreg_last(x: pd.Series, n: int) -> pd.Series:
    idx = np.arange(n); xm = idx.mean(); denom = ((idx - xm) ** 2).sum()
    def f(w):
        ym = w.mean(); slope = ((idx - xm) * (w - ym)).sum() / denom
        return ym + slope * (n - 1 - xm)
    return x.rolling(n, min_periods=n).apply(f, raw=True)


def per_ticker(g: pd.DataFrame, vendor: pd.DataFrame | None = None) -> pd.DataFrame:
    """Tiers, histogram, EMA21, Wilder ATR14, the order/fill model. Uses vendor-split-adjusted bars. No forward-looking column."""
    g = split_adjust(g.sort_values("trade_date"), vendor)
    c, h, l, o = g["close"], g["high"], g["low"], g["open"]
    tr = _tr(g)
    # ---- Squeeze Ultra bands, spec s3 verbatim (identical to S1b-v2) ----
    ema = c.ewm(span=L, adjust=False).mean()
    bb_up = ema + BB_N * c.rolling(L).std(ddof=0)
    shift = tr.ewm(span=L, adjust=False).mean()
    sma = c.rolling(L).mean()
    d10, d15, d20 = (bb_up - (sma + k * shift) for k in KC_K)
    tier = pd.Series(np.select([d10 <= 0, d15 <= 0, d20 <= 0], [3, 2, 1], default=0), index=g.index).astype("int8")
    tier[bb_up.isna() | shift.isna() | sma.isna()] = -1
    on = tier >= 1
    grp = (~on).cumsum()
    sqz_len = on.groupby(grp).cumsum().where(on, 0)
    run_id = grp.where(on)
    prev_tier = tier.shift(1).fillna(-1)
    fire = (tier == 0) & (prev_tier >= 1) & (sqz_len.shift(1).fillna(0) >= MIN_DOTS)
    don_mid = (h.rolling(L).max() + l.rolling(L).min()) / 2
    hist = _linreg_last(c - (don_mid + ema) / 2, L)
    atr = tr.ewm(alpha=1.0 / ATR_N, adjust=False, min_periods=ATR_N).mean()   # Wilder ATR(14)
    side = np.sign(hist).fillna(0)
    # ---- order live for the NEXT bar: 3+ dots, hist != 0, close on the histogram's side of EMA21 ----
    order = on & (sqz_len >= MIN_DOTS) & (side != 0) & (((side > 0) & (c > ema)) | ((side < 0) & (c < ema))) & atr.notna()
    level = ema.shift(1); side_prev = side.shift(1, fill_value=0.0); order_prev = order.shift(1, fill_value=False).astype(bool)
    touch = ((side_prev > 0) & (l < level)) | ((side_prev < 0) & (h > level))   # template (k): a limit fills only if price trades THROUGH it
    fill_all = order_prev & touch
    # one entry per squeeze run: the run of the ORDER bar (t-1); keep the first fill in each run
    run_prev = run_id.shift(1)
    first_in_run = fill_all & ~fill_all.groupby(run_prev, dropna=False).cumsum().gt(1)
    fill = first_in_run & run_prev.notna()
    fill_px = np.where(side_prev > 0, np.minimum(o, level), np.maximum(o, level))
    g["tier"], g["sqz_len"], g["fire"], g["hist"], g["ema21"], g["atr14"] = tier, sqz_len, fire, hist, ema, atr
    g["order"] = order; g["side"] = side.astype("int8")
    g["fill"] = fill; g["fill_side"] = np.where(fill, side_prev, 0).astype("int8")
    g["fill_px"] = np.where(fill, fill_px, np.nan); g["fill_level"] = np.where(fill, level, np.nan)
    g["gap_fill"] = fill & (((side_prev > 0) & (o < level)) | ((side_prev < 0) & (o > level)))
    g["dots_at_order"] = np.where(fill, sqz_len.shift(1), np.nan); g["tier_at_order"] = np.where(fill, prev_tier, np.nan)
    g["run_id"] = run_id
    g["stop_level"] = ema - STOP_ATR * atr * side.where(side != 0, np.nan)   # long: ema - 2 ATR; short: ema + 2 ATR (for the bar's own side)
    g["dvol21"] = (c * g["volume"] / g["adj_factor"]).rolling(W_DVOL, min_periods=W_DVOL).mean()   # raw close x raw volume
    return g


def build(panel: Path, rank: Path, out: Path, splits: Path, end_cut: int = 0, sample: int = 0, seed: int = 7) -> None:
    need = ["ticker", "trade_date", "open", "high", "low", "close", "volume", "implied_event_move", "event_kink_days", "atm_iv_30d"]
    df = pd.read_parquet(panel, columns=need); df["trade_date"] = pd.to_datetime(df["trade_date"])
    if sample:
        rng = np.random.default_rng(seed); keep = rng.choice(np.sort(df["ticker"].unique()), size=sample, replace=False)
        df = df[df["ticker"].isin(keep)]
    if end_cut:
        days = np.sort(df["trade_date"].unique()); df = df[df["trade_date"] <= days[-end_cut - 1]]
    keep_cols = ["ticker", "trade_date", "open", "high", "low", "close", "split_bar", "adj_factor", "tier", "sqz_len", "fire", "hist", "ema21", "atr14",
                 "order", "side", "fill", "fill_side", "fill_px", "fill_level", "gap_fill", "dots_at_order", "tier_at_order", "run_id", "stop_level", "split_ratio",
                 "dvol21", "implied_event_move", "event_kink_days", "atm_iv_30d", "gap_bar", "gap_ratio", "gap_excl", "split_vol_err"]
    if not splits.exists(): sys.exit(f"refused: the vendor split table {splits} is missing (bootstrap_lake.sh pulls it from the 703 mirror)")
    vendor = load_vendor_splits(splits); parts = []; unmatched = []
    for i, (tk, g) in enumerate(df.groupby("ticker", sort=False)):
        r_ = per_ticker(g, vendor.get(tk)); parts.append(r_[keep_cols]); unmatched += [{"ticker": tk, **u} for u in r_.attrs.get("vendor_unmatched", [])]
        if i % 250 == 0: print("tickers done:", i, flush=True)
    ev = pd.concat(parts, ignore_index=True); del parts
    pd.DataFrame(unmatched, columns=["ticker", "ex_date", "ratio", "id", "why"]).to_csv(Path(str(out).replace(".parquet", "_vendor_unmatched.csv")), index=False)
    top = set(pd.read_parquet(rank).sort_values("n_rows", ascending=False)["ticker"].head(UNIV_TOP))
    # template (g), 2026-09-06 audit: universe membership PER DATE — raw close >= $10, 21-day dollar volume >= $10M, chain-bearing that day
    # (an ATM 30-day IV exists). The S1b-v2 whole-span roster is carried as `in_roster` for comparability only, never as the filter.
    ev["in_universe"] = (ev["close"] / ev["adj_factor"] >= MIN_CLOSE) & (ev["dvol21"] >= MIN_DVOL) & ev["atm_iv_30d"].notna() & ~ev["gap_excl"]
    ev["in_roster"] = ev["ticker"].isin(top)
    ev["ern_excl"] = (ev["event_kink_days"].fillna(999) <= ERN_BARS) & (ev["implied_event_move"].fillna(0) >= ERN_MOVE)
    ev.to_parquet(out, index=False)
    meta = {"panel_sha256": _sha(panel), "rank_sha256": _sha(rank), "splits_sha256": _sha(splits), "code_sha256": _sha(Path(__file__)), "rows": int(len(ev)),
            "fills_total": int(ev["fill"].sum()), "fires_total": int(ev["fire"].sum()), "split_bars_adjusted": int(ev["split_bar"].sum()), "gap_bars_excluded": int(ev["gap_bar"].sum()),
            "vendor_rows_unmatched": int(len(unmatched)), "built": str(date.today())}
    Path(str(out) + ".meta.json").write_text(json.dumps(meta, indent=1)); print(json.dumps(meta, indent=1))


def rates(events: Path) -> None:
    """Item (o)(3): event and fill rates, no outcome. Prints the 2025 fill dates on the five gate names for the operator's chart check."""
    ev = pd.read_parquet(events); ev["trade_date"] = pd.to_datetime(ev["trade_date"])
    ex = (ev["tier"] >= 0).sum() / 252.0
    runs = ev.dropna(subset=["run_id"]).groupby(["ticker", "run_id"])["sqz_len"].max()
    q_runs = int((runs >= MIN_DOTS).sum())
    f = ev[ev["fill"]]
    print(f"exposure {ex:,.0f} name-years on {ev['ticker'].nunique()} names; split bars adjusted: {int(ev['split_bar'].sum()):,}; non-split gaps (80 bars excluded after each): {int(ev['gap_bar'].sum()):,}")
    print(f"squeeze runs {len(runs):,}; runs reaching {MIN_DOTS} dots {q_runs:,} ({q_runs/ex:.2f} per name-year); order-live bars {int(ev['order'].sum()):,}")
    print(f"FILLS {len(f):,} = {len(f)/ex:.2f} per name-year; fill share of qualifying runs {len(f)/max(q_runs,1):.1%}; gap fills {f['gap_fill'].mean():.1%}; "
          f"long {int((f['fill_side']>0).sum()):,} / short {int((f['fill_side']<0).sum()):,}")
    print(f"dots at order (median / IQR): {f['dots_at_order'].median():.0f} / {f['dots_at_order'].quantile(.25):.0f}-{f['dots_at_order'].quantile(.75):.0f}; "
          f"tier at order: {f['tier_at_order'].value_counts().sort_index().to_dict()}")
    print(f"fires {int(ev['fire'].sum()):,} = {ev['fire'].sum()/ex:.2f} per name-year (S1b-v2 on unadjusted bars: 119,749, 6.72)")
    for lbl, (lo, hi) in BLOCKS.items():
        s = ev[(ev["trade_date"] >= lo) & (ev["trade_date"] <= hi)]; exb = (s["tier"] >= 0).sum() / 252.0
        e1 = s["fill"] & s["in_universe"] & ~s["ern_excl"]
        print(f"  {lbl:8s} fills={int(s['fill'].sum()):>7,} ({s['fill'].sum()/exb:4.2f}/ny)  eligible (per-date universe, no earnings)={int(e1.sum()):>6,}  "
              f"of which in the S1b-v2 roster {int((e1 & s['in_roster']).sum()):>6,}  long share {((s['fill_side']>0)&e1).sum()/max(e1.sum(),1):.2f}")
    print("OPERATOR CHART CHECK — 2025 fills (entry bar; L/S; dots at order) on the five gate names:")
    for tk in ["SPY", "QQQ", "AAPL", "NVDA", "TSLA"]:
        s = f[(f["ticker"] == tk) & (f["trade_date"].dt.year == 2025)]
        print(f"   {tk} 2025: {len(s)} fills  " + ", ".join(f"{d:%m-%d}{'L' if sd>0 else 'S'}{int(n)}" for d, sd, n in zip(s["trade_date"], s["fill_side"], s["dots_at_order"])))


def truncate_test(panel: Path, rank: Path, events: Path, splits: Path, sample: int = 100, cut: int = 60) -> None:
    tmp = events.parent / "_trunc_s12.parquet"
    build(panel, rank, tmp, splits, end_cut=cut, sample=sample)
    cols = ["ticker", "trade_date", "fill", "tier", "order", "fill_px"]
    a = pd.read_parquet(events, columns=cols); b = pd.read_parquet(tmp, columns=cols)
    a["trade_date"] = pd.to_datetime(a["trade_date"]); b["trade_date"] = pd.to_datetime(b["trade_date"])
    a = a[a["ticker"].isin(b["ticker"].unique()) & (a["trade_date"] <= b["trade_date"].max())]
    m = a.merge(b, on=["ticker", "trade_date"], suffixes=("_f", "_c"))
    bad = m[(m["fill_f"] != m["fill_c"]) | (m["tier_f"] != m["tier_c"]) | (m["order_f"] != m["order_c"]) | ((m["fill_px_f"].fillna(0) - m["fill_px_c"].fillna(0)).abs() > 1e-6)]
    print(f"truncate-test: {len(m):,} bars on {m['ticker'].nunique()} tickers; mismatches={len(bad)} -> {'PASS' if len(bad)==0 else 'FAIL'}")
    if len(bad): print(bad.head(20).to_string())
    tmp.unlink(missing_ok=True)


def test_spec() -> None:
    """Assertions on synthetic bars, with negative cases. Nothing here reads the lake."""
    rng = np.random.default_rng(0); n = 500
    vol = np.where((np.arange(n) // 60) % 2 == 0, 0.002, 0.03)
    c = 100 * np.exp(np.cumsum(rng.normal(0, vol)))
    base = pd.DataFrame({"trade_date": pd.date_range("2020-01-01", periods=n, freq="B"), "open": c * (1 + rng.normal(0, 0.002, n)),
                         "high": c * (1 + vol), "low": c * (1 - vol), "close": c, "volume": 1e6})
    base["high"] = base[["high", "open", "close"]].max(axis=1); base["low"] = base[["low", "open", "close"]].min(axis=1)
    r = per_ticker(base, None); chk = 0
    # (1) split adjustment from the VENDOR table: a 4:1 split at bar 250 (vendor ratio 4.0, price / 4, share volume x 4) must leave tiers, fills and hist identical
    sp = base.copy(); k = 250; sp.loc[k:, ["open", "high", "low", "close"]] /= 4.0; sp.loc[k:, "volume"] *= 4.0
    vend = pd.DataFrame({"ex_date": [sp["trade_date"].iloc[k]], "ratio": [4.0], "id": ["Etest"]})
    rs = per_ticker(sp, vend)
    assert rs["split_bar"].sum() == 1 and rs["split_bar"].iloc[k] and rs["split_ratio"].iloc[k] == 0.25 and abs(rs["split_vol_err"].iloc[k]) < 1e-9, "vendor split not applied"; chk += 1
    assert (rs["tier"] == r["tier"]).all() and (rs["fill"] == r["fill"]).all(), "tiers/fills differ after split adjustment"; chk += 1
    assert np.allclose(rs["ema21"].dropna(), r["ema21"].dropna() / 4.0, rtol=1e-9), "adjusted EMA not in post-split units"; chk += 1
    # negative: the UNADJUSTED series must differ (the defect the operator saw)
    tmp = sp.copy(); tmp["split_bar"] = False
    ema_raw = tmp["close"].ewm(span=L, adjust=False).mean(); bb_raw = ema_raw + BB_N * tmp["close"].rolling(L).std(ddof=0)
    assert not np.allclose(bb_raw.iloc[k:k + 40].values, (r["ema21"] + BB_N * r["close"].rolling(L).std(ddof=0)).iloc[k:k + 40].values / 4.0, rtol=1e-3), "unadjusted bands should be corrupted"; chk += 1
    # NEGATIVE (audit 2026-09-12, F2): the same price gap with NO vendor row is a real move -> gap, unadjusted, 80 bars excluded (GME 2021-01-29, FRC 2023-03-13)
    rn = per_ticker(sp, None)
    assert rn["gap_bar"].iloc[k] and not rn["split_bar"].any() and np.allclose(rn["close"], sp["close"]) and rn["gap_excl"].iloc[k:k + GAP_EXCL + 1].all() and not rn["gap_excl"].iloc[k + GAP_EXCL + 1], "NEGATIVE: a clean-ratio gap without a vendor split must be a gap"; chk += 1
    # NEGATIVE: a vendor row dated where the bars do not step is unmatched, not applied, and creates no gap
    vend_wrong = pd.DataFrame({"ex_date": [sp["trade_date"].iloc[k - 40]], "ratio": [4.0], "id": ["Ewrong"]})
    rw = per_ticker(sp, vend_wrong)
    assert not rw["split_bar"].any() and rw["gap_bar"].iloc[k] and len(rw.attrs["vendor_unmatched"]) == 1 and "do not step" in rw.attrs["vendor_unmatched"][0]["why"], "NEGATIVE: a vendor row the bars do not confirm must stay unapplied"; chk += 1
    # a vendor split whose ex-date falls in a data hole is applied at the first bar after it (within the window)
    hole = sp.drop(index=range(k, k + 3)).reset_index(drop=True); rh = per_ticker(hole, vend)
    assert rh["split_bar"].iloc[k] and rh["trade_date"].iloc[k] == sp["trade_date"].iloc[k + 3] and not rh["gap_bar"].any(), "vendor split not applied at the first bar after a hole"; chk += 1
    # a 1:2 reverse split (vendor ratio 0.5, price x 2) IS a split; the same-day move of 20 % on top of it is inside the ratio-scaled tolerance
    rv = base.copy(); rv.loc[k:, ["open", "high", "low", "close"]] *= 2.0 * 1.2; rv.loc[k:, "volume"] /= 2.0
    rr = per_ticker(rv, pd.DataFrame({"ex_date": [rv["trade_date"].iloc[k]], "ratio": [0.5], "id": ["Erev"]}))
    assert rr["split_bar"].iloc[k] and rr["split_ratio"].iloc[k] == 2.0 and not rr["gap_bar"].any(), "reverse split with a same-day move not applied"; chk += 1
    # a 10 % stock dividend (vendor ratio 1.1, inside the [0.6, 1.6] band the price-only rule never saw) is applied when the bars step by it
    sd = base.copy(); sd.loc[k:, ["open", "high", "low", "close"]] /= 1.1
    rd = per_ticker(sd, pd.DataFrame({"ex_date": [sd["trade_date"].iloc[k]], "ratio": [1.1], "id": ["Ediv"]}))
    assert rd["split_bar"].iloc[k] and abs(rd["split_ratio"].iloc[k] - 1 / 1.1) < 1e-12 and np.allclose(rd["close"].iloc[:k], base["close"].iloc[:k] / 1.1), "stock dividend not applied"; chk += 1
    # NEGATIVE: the same vendor 1.1 row when the bars do NOT step (a 1 % day) is unmatched: no adjustment
    nd = base.copy(); rnd = per_ticker(nd, pd.DataFrame({"ex_date": [nd["trade_date"].iloc[k]], "ratio": [1.1], "id": ["Ediv2"]}))
    assert not rnd["split_bar"].any() and np.allclose(rnd["close"], nd["close"]) and len(rnd.attrs["vendor_unmatched"]) == 1, "NEGATIVE: an unconfirmed stock dividend must not adjust"; chk += 1
    gp = base.copy(); gp.loc[k:, ["open", "high", "low", "close"]] *= 1.8      # a takeover-like jump, not a split
    rg = per_ticker(gp, None)
    assert rg["gap_bar"].iloc[k] and not rg["split_bar"].any() and np.allclose(rg["close"], gp["close"]) and rg["gap_excl"].iloc[k:k + GAP_EXCL + 1].all() and not rg["gap_excl"].iloc[k + GAP_EXCL + 1], "NEGATIVE: a non-split gap must stay unadjusted and exclude 80 bars"; chk += 1
    # (2) tiers per spec, as S1b-v2
    ema = r["close"].ewm(span=L, adjust=False).mean(); bb = ema + BB_N * r["close"].rolling(L).std(ddof=0)
    tr = _tr(r); sh = tr.ewm(span=L, adjust=False).mean(); sma = r["close"].rolling(L).mean(); ok = r["tier"] >= 0
    assert ((r["tier"] >= 1) == (bb - (sma + 2.0 * sh) <= 0))[ok].all() and ((r["tier"] == 3) == (bb - (sma + 1.0 * sh) <= 0))[ok].all(), "tier table"; chk += 1
    # (3) order rule: live only with >= 3 dots, hist != 0, close on the histogram's side of EMA21
    o_ = r["order"]
    assert (r.loc[o_, "sqz_len"] >= MIN_DOTS).all() and (r.loc[o_, "tier"] >= 1).all() and (r.loc[o_, "side"] != 0).all(), "order without 3 dots / squeeze / direction"; chk += 1
    assert (((r["side"] > 0) & (r["close"] > r["ema21"])) | ((r["side"] < 0) & (r["close"] < r["ema21"])))[o_].all(), "order with close on the wrong side"; chk += 1
    neg2 = (r["tier"] >= 1) & (r["sqz_len"] == 2) & (r["side"] != 0)
    assert neg2.any() and not (o_ & neg2).any(), "NEGATIVE: two dots must not place an order"; chk += 1
    assert not (o_ & (r["tier"] == 0)).any(), "NEGATIVE: no order when the squeeze is off"; chk += 1
    # (4) fill rule: previous bar had an order, this bar's range touches the previous bar's EMA21, price = level or the open if gapped through
    f = r["fill"]; lvl = r["ema21"].shift(1); sp_ = r["side"].shift(1)
    assert r["order"].shift(1, fill_value=False).astype(bool)[f].all(), "fill without a live order"; chk += 1
    assert (((sp_ > 0) & (r["low"] < lvl)) | ((sp_ < 0) & (r["high"] > lvl)))[f].all(), "fill without trading through the level"; chk += 1
    assert np.allclose(r.loc[f, "fill_level"], lvl[f]) and (r.loc[f & (sp_ > 0), "fill_px"] <= lvl[f & (sp_ > 0)] + 1e-12).all(), "fill price above the level (long)"; chk += 1
    miss = r["order"].shift(1, fill_value=False).astype(bool) & (sp_ > 0) & (r["low"] >= lvl)
    assert not (f & miss).any(), "NEGATIVE: a bar entirely above the level must not fill a long"; chk += 1
    gapped = f & (sp_ > 0) & (r["open"] < lvl)
    if gapped.any(): assert np.allclose(r.loc[gapped, "fill_px"], r.loc[gapped, "open"]), "gap through the level must fill at the open"; chk += 1
    # (5) one entry per run and no look-ahead: the fill level is EMA21 of the PRIOR bar
    assert (r[f].groupby(r["run_id"].shift(1)[f]).size() <= 1).all(), "more than one entry in a squeeze run"; chk += 1
    assert np.allclose(r.loc[f, "fill_level"], r["ema21"].shift(1)[f]), "look-ahead: level must be the prior bar's EMA21"; chk += 1
    # (6) stop level: long side = EMA21 - 2 ATR; a close 1.9 ATR below must NOT be beyond it
    lg = r["side"] > 0
    assert np.allclose(r.loc[lg, "stop_level"], (r["ema21"] - STOP_ATR * r["atr14"])[lg], equal_nan=True), "stop level (long)"; chk += 1
    probe = r["ema21"] - 1.9 * r["atr14"]
    assert (probe > r["stop_level"])[lg & r["atr14"].notna()].all(), "NEGATIVE: -1.9 ATR must be inside the stop"; chk += 1
    # (7) Wilder ATR: alpha = 1/14 recursion
    tr_ = _tr(r); w = tr_.ewm(alpha=1 / ATR_N, adjust=False, min_periods=ATR_N).mean()
    assert np.allclose(r["atr14"].dropna(), w.dropna()), "ATR is not Wilder(14)"; chk += 1
    print(f"test-spec OK: {chk} assertions (8 negative: unadjusted bands, clean-ratio gap without a vendor split, unconfirmed vendor row, unconfirmed stock dividend, non-split gap, two dots, squeeze off, no touch, -1.9 ATR); synthetic fills={int(f.sum())} orders={int(o_.sum())} fires={int(r['fire'].sum())} runs={r['run_id'].nunique()}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("test-spec")
    b = sub.add_parser("build"); b.add_argument("--panel", type=Path, required=True); b.add_argument("--rank", type=Path, required=True); b.add_argument("--out", type=Path, required=True)
    b.add_argument("--sample", type=int, default=0); b.add_argument("--end-cut", type=int, default=0); b.add_argument("--splits", type=Path, default=Path(__file__).resolve().parents[3] / "lake/corpactions/splits.parquet")
    r_ = sub.add_parser("rates"); r_.add_argument("--events", type=Path, required=True)
    t = sub.add_parser("truncate-test"); t.add_argument("--panel", type=Path, required=True); t.add_argument("--rank", type=Path, required=True); t.add_argument("--events", type=Path, required=True); t.add_argument("--splits", type=Path, default=Path(__file__).resolve().parents[3] / "lake/corpactions/splits.parquet")
    o_ = sub.add_parser("outcomes"); o_.add_argument("--i-have-a-ledger-row", action="store_true")
    a = ap.parse_args()
    if a.cmd == "test-spec": test_spec()
    elif a.cmd == "build": build(a.panel, a.rank, a.out, a.splits, end_cut=a.end_cut, sample=a.sample)
    elif a.cmd == "rates": rates(a.events)
    elif a.cmd == "truncate-test": truncate_test(a.panel, a.rank, a.events, a.splits)
    elif a.cmd == "outcomes": sys.exit("outcomes: refused — the exit rule is not registered and no ledger row exists (HYPOTHESIS s2, s5).")
