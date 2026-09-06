"""S9 — the feature table at the daily Squeeze Ultra fire (HYPOTHESIS.md s3, s6; item (o) gates (2) and (4)).

One row per registered fire (S1b-v2 event table, `lake/s1_panel_v1/s1b2_events.parquet`), carrying ticker, trade_date,
dir (sign of the histogram at the fire) and every feature column of the eight clusters:
  C1..C7  the clean-room ports under code/ports/ (each module's compute() is called on the full panel; each carries its
          own spec citations, AMBIGUITY list and test_spec()),
  C8      the options-surface control cluster, read straight from the S1 panel (iv-percentile.md; S1; S2), see below.

NO OUTCOME IS READ OR COMPUTED HERE. The events file is opened with an explicit column list that excludes mfe_up, mae_up,
tb, ret5, ret10, ret20, umed5, umed10, umed20 (FORBIDDEN below; _read() refuses them; test-spec checks the module source
never names them outside that tuple). Every feature is a function of rows with trade_date <= the fire bar's date: the ports
are backward-only (their own no-look-ahead tests, plus `truncate-test` here), C8 is same-row, and the regime label is the
one dated the fire bar itself.

ROW SET. fire == True and in_universe and not ern_excl and dir != 0 — S1b-v2's F1 *before* its 20-bar lockout (70,472 (805 of the 71,277 F1 fires carry an undefined histogram direction inside a ticker's first 40 bars and are dropped; corrected 2026-09-06)
rows on the registered table). The lockout is not applied to the row set (the task fixes the row set); instead the column
`lockout_ok` (0/1, not a feature: no c*_ prefix) carries S1b-v2's `lockout()` rule computed over the whole sample per
ticker — a fire passes if more than 20 event-table bars separate it from the previous passing fire. S1b-v2 applied the
same rule inside each block separately, so the first fire after a block boundary can differ; the importance step decides
which row set it uses and says so.

C8 — options-surface context (all same-row, from the panel; NaN where the panel is NaN):
  c8_iv_pctile_1y         panel iv_pctile_1y                                    (iv-percentile.md; S1 panel)
  c8_hv_ratio_20_60       panel hv_20d / hv_60d (NaN, not inf, where hv_60d == 0) (S1b-v2 hv_ratio; HYPOTHESIS s3 row C8)
  c8_term_slope_30_90     panel term_slope_30_90
  c8_skew_30d             panel skew_30d
  c8_implied_event_move   panel implied_event_move
  c8_gamma_sign           sign of the S2 v2 index dealer-gamma label (`regime`, -1/+1) for ticker SPX_CPLX on the SAME
                          trade_date as the fire bar's close. NaN when that date has no SPX_CPLX row (e.g. after the
                          strikes edge 2026-06-24) — never 0, and never another index ticker's label. S7 stored the label
                          as `regime_prev`, the label of the close before its next-day entry; since the S9 entry is the
                          next open after the fire bar, the fire-bar label IS the prior-close label relative to the entry,
                          so the two conventions coincide; it is named here so nobody reads the S7 word "prev" as a lag.

INF HYGIENE. A port may emit +/-inf where a normaliser is exactly 0 (c1: ATR14 == 0 on halted names). The table replaces
non-finite feature values with NaN and records the count in the .meta.json (`n_inf_to_nan`); availability counts them as
missing. Port outputs are otherwise untouched (float32 ports are widened to float64, lossless).

.meta.json: sha256[:16] of the panel, the events file, the regime file, each port module and this file (the repo's
convention, S8 s8_panel.py / S1b-v2), row and column counts, the build date.

    P=~/.venvs/quant-brain-py311/bin/python; S=research/S9-fire-feature-importance/code/s9_features.py
    $P $S test-spec
    $P $S build --panel lake/s1_panel_v1/panel.parquet --events lake/s1_panel_v1/s1b2_events.parquet \
                --regime lake/s2/s2_gamma_regime_v2.parquet --out lake/s9/s9_features.parquet
    $P $S availability --features lake/s9/s9_features.parquet
    $P $S truncate-test --panel ... --events ... --regime ... --features lake/s9/s9_features.parquet --cut 60 --sample 100
    $P $S conformance-sample --features lake/s9/s9_features.parquet --out research/S9-fire-feature-importance/conformance_sample.csv
"""
from __future__ import annotations

import argparse
import hashlib
import importlib
import json
import re
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

BUILD_DATE = "2026-09-06"
LOCKOUT = 20                                   # S1b-v2 s2 / s1b2_fire.LOCKOUT
REGIME_TICKER = "SPX_CPLX"                     # S7 gate ticker (S2 Amendment 3)
FORBIDDEN = ("mfe_up", "mae_up", "tb", "ret5", "ret10", "ret20", "umed5", "umed10", "umed20")   # never read
KEYS = ["ticker", "trade_date"]
PANEL_COLS = KEYS + ["open", "high", "low", "close", "volume",
                     "iv_pctile_1y", "hv_20d", "hv_60d", "term_slope_30_90", "skew_30d", "implied_event_move"]
EVENT_COLS = KEYS + ["tier", "sqz_len", "fire", "tier_from", "tier_max", "sqz_len_at_fire", "n_red", "mom", "atr14",
                     "in_universe", "ern_excl", "dir"]
REGIME_COLS = KEYS + ["regime"]
PORT_MODULES = ["c1_squeeze_internals", "c2_trend_structure", "c3_composite_scores", "c4_oscillators",
                "c5_htf_alignment", "c6_extension", "c7_volume"]
C8_COLUMNS = ["c8_iv_pctile_1y", "c8_hv_ratio_20_60", "c8_term_slope_30_90", "c8_skew_30d", "c8_implied_event_move",
              "c8_gamma_sign"]
FEATURE_RE = re.compile(r"^c[1-8]_")
CONFORMANCE_TICKERS = ["SPY", "QQQ", "AAPL", "NVDA", "TSLA"]
CONFORMANCE_FROM, CONFORMANCE_N = "2024-01-01", 25


# ----------------------------------------------------------------------------------------------------------------------
# inputs
# ----------------------------------------------------------------------------------------------------------------------
def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()[:16]


def _read(path: Path, cols: list[str], tickers=None) -> pd.DataFrame:
    """Column-explicit parquet read. Refuses any forbidden (outcome) column."""
    bad = sorted(set(cols) & set(FORBIDDEN))
    if bad:
        raise ValueError(f"outcome column requested — forbidden: {bad}")
    filt = [("ticker", "in", list(tickers))] if tickers is not None else None
    df = pd.read_parquet(path, columns=cols, filters=filt)
    df["trade_date"] = pd.to_datetime(df["trade_date"])
    return df


def ports() -> list:
    return [importlib.import_module(f"ports.{m}") for m in PORT_MODULES]


def load_inputs(panel_path: Path, events_path: Path, regime_path: Path, tickers=None, cut_date=None):
    """Panel + event columns merged one-to-one on (ticker, trade_date); the SPX_CPLX regime series. Optional ticker
    subset and a date cut applied to EVERY input (truncate-test)."""
    panel = _read(panel_path, PANEL_COLS, tickers)
    events = _read(events_path, EVENT_COLS, tickers)
    df = panel.merge(events, on=KEYS, how="inner", validate="one_to_one")
    if len(df) != len(panel) or len(df) != len(events):
        raise ValueError(f"panel/events key mismatch: panel {len(panel):,} events {len(events):,} joined {len(df):,}")
    reg = _read(regime_path, REGIME_COLS)
    reg = reg[reg["ticker"] == REGIME_TICKER][["trade_date", "regime"]]
    if reg["trade_date"].duplicated().any():
        raise ValueError("regime file: duplicate SPX_CPLX dates")
    if cut_date is not None:
        cut_date = pd.Timestamp(cut_date)
        df = df[df["trade_date"] <= cut_date]
        reg = reg[reg["trade_date"] <= cut_date]
    df = df.sort_values(KEYS, kind="mergesort").reset_index(drop=True)
    return df, reg.reset_index(drop=True)


# ----------------------------------------------------------------------------------------------------------------------
# build
# ----------------------------------------------------------------------------------------------------------------------
def fire_mask(df: pd.DataFrame) -> pd.Series:
    """The row set: S1b-v2 F1 before lockout."""
    return (df["fire"].astype(bool) & df["in_universe"].astype(bool) & ~df["ern_excl"].astype(bool)
            & (df["dir"].astype(float) != 0) & df["dir"].notna())


def lockout_flag(df: pd.DataFrame, flag: pd.Series) -> pd.Series:
    """s1b2_fire.lockout() verbatim: per ticker, a flagged bar passes if > LOCKOUT bars after the last passing bar.
    `df` must be sorted by (ticker, trade_date); positions count event-table bars, as S1b-v2 does."""
    ev = np.zeros(len(df), dtype=bool)
    fv = flag.values
    for _, idx in df.groupby("ticker", sort=False).indices.items():
        last = -10 ** 9
        for j, i in enumerate(idx):
            if fv[i] and (j - last) > LOCKOUT:
                ev[i] = True
                last = j
    return pd.Series(ev, index=df.index)


def c8_features(rows: pd.DataFrame, reg: pd.DataFrame) -> pd.DataFrame:
    """C8 from the panel fields on the fire rows plus the same-date SPX_CPLX gamma sign (NaN when absent)."""
    out = pd.DataFrame(index=rows.index)
    out["c8_iv_pctile_1y"] = rows["iv_pctile_1y"].astype(float)
    hv60 = rows["hv_60d"].astype(float)
    out["c8_hv_ratio_20_60"] = (rows["hv_20d"].astype(float) / hv60.where(hv60 != 0, np.nan))
    out["c8_term_slope_30_90"] = rows["term_slope_30_90"].astype(float)
    out["c8_skew_30d"] = rows["skew_30d"].astype(float)
    out["c8_implied_event_move"] = rows["implied_event_move"].astype(float)
    m = pd.Series(np.sign(reg["regime"].astype(float)).values, index=reg["trade_date"].values)
    out["c8_gamma_sign"] = rows["trade_date"].map(m).astype(float).values
    return out


def build_frame(df: pd.DataFrame, reg: pd.DataFrame, verbose: bool = True) -> tuple[pd.DataFrame, dict]:
    """The feature table for the fire rows of `df` (panel + event columns, sorted by KEYS). Returns (table, info)."""
    t_all = time.time()
    df = df.sort_values(KEYS, kind="mergesort").reset_index(drop=True)
    fm = fire_mask(df)
    lock = lockout_flag(df, fm)
    fires = df.loc[fm, KEYS + ["dir"]].copy()
    fires["dir"] = fires["dir"].astype(float)
    fires["lockout_ok"] = lock[fm].astype(float).values
    fires = fires.reset_index(drop=True)
    feat: dict[str, np.ndarray] = {}                 # collected, then concatenated once (no per-column inserts)
    info = {"rows_input": int(len(df)), "fires_in_events": int(df["fire"].astype(bool).sum()), "fires_kept": int(len(fires)),
            "lockout_ok": int(fires["lockout_ok"].sum()), "port_seconds": {}, "n_inf_to_nan": {}}
    if verbose:
        print(f"input rows {len(df):,}; fires in events {info['fires_in_events']:,}; kept (F1 pre-lockout) {len(fires):,}; "
              f"lockout_ok {info['lockout_ok']:,}", flush=True)
    for mod in ports():
        name = mod.__name__.split(".")[-1]
        t0 = time.time()
        out = mod.compute(df)
        cols = list(mod.COLUMNS)
        out = out[KEYS + cols]
        out["trade_date"] = pd.to_datetime(out["trade_date"])
        if len(out) != len(df):
            raise ValueError(f"{name}: {len(out):,} rows for {len(df):,} inputs")
        got = fires[KEYS].merge(out, on=KEYS, how="left", validate="one_to_one")
        if len(got) != len(fires):
            raise ValueError(f"{name}: join changed the row count")
        for c in cols:
            v = got[c].astype(float).values
            nf = int((~np.isfinite(v) & ~np.isnan(v)).sum())
            if nf:
                info["n_inf_to_nan"][c] = nf
                v = np.where(np.isfinite(v), v, np.nan)
            feat[c] = v
        del out, got
        info["port_seconds"][name] = round(time.time() - t0, 1)
        if verbose:
            print(f"  {name:24s} {len(cols):3d} columns  {info['port_seconds'][name]:7.1f}s", flush=True)
    c8 = c8_features(df.loc[fm].reset_index(drop=True), reg)
    for c in C8_COLUMNS:
        v = c8[c].astype(float).values
        nf = int((~np.isfinite(v) & ~np.isnan(v)).sum())
        if nf:
            info["n_inf_to_nan"][c] = nf
            v = np.where(np.isfinite(v), v, np.nan)
        feat[c] = v
    fires = pd.concat([fires, pd.DataFrame(feat, index=fires.index)], axis=1)
    info["seconds"] = round(time.time() - t_all, 1)
    return fires, info


def feature_columns(df: pd.DataFrame) -> list[str]:
    return [c for c in df.columns if FEATURE_RE.match(c)]


def build(panel_path: Path, events_path: Path, regime_path: Path, out_path: Path) -> None:
    t0 = time.time()
    df, reg = load_inputs(panel_path, events_path, regime_path)
    print(f"loaded {len(df):,} rows, {df['ticker'].nunique():,} tickers, {df['trade_date'].min().date()} .. "
          f"{df['trade_date'].max().date()}; regime {REGIME_TICKER} rows {len(reg):,} ({time.time() - t0:.1f}s)", flush=True)
    table, info = build_frame(df, reg)
    del df
    feats = feature_columns(table)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    table.to_parquet(out_path, index=False)
    meta = {"panel_sha256": _sha(panel_path), "events_sha256": _sha(events_path), "regime_sha256": _sha(regime_path),
            "ports_sha256": {m: _sha(HERE / "ports" / f"{m}.py") for m in PORT_MODULES},
            "code_sha256": _sha(Path(__file__)),
            "rows": int(len(table)), "n_columns": len(feats), "n_columns_total": int(table.shape[1]),
            "feature_columns": feats, "row_set": "fire & in_universe & ~ern_excl & dir != 0 (S1b-v2 F1 pre-lockout)",
            "fires_in_events": info["fires_in_events"], "lockout_ok_rows": info["lockout_ok"],
            "regime_join": f"{REGIME_TICKER} label dated the fire bar's trade_date (same close); NaN where absent",
            "n_inf_to_nan": info["n_inf_to_nan"], "port_seconds": info["port_seconds"],
            "runtime_seconds": round(time.time() - t0, 1), "built": BUILD_DATE}
    Path(str(out_path) + ".meta.json").write_text(json.dumps(meta, indent=1))
    print(json.dumps({k: v for k, v in meta.items() if k != "feature_columns"}, indent=1))
    print(f"wrote {out_path}: {len(table):,} rows x {len(feats)} feature columns in {meta['runtime_seconds']}s")


# ----------------------------------------------------------------------------------------------------------------------
# availability (item (o)(4))
# ----------------------------------------------------------------------------------------------------------------------
def availability(features_path: Path, threshold: float = 0.20) -> None:
    df = pd.read_parquet(features_path)
    df["trade_date"] = pd.to_datetime(df["trade_date"])
    feats = feature_columns(df)
    yr = df["trade_date"].dt.year
    years = sorted(yr.unique())
    print(f"{len(df):,} fire rows, {len(feats)} feature columns, {years[0]}..{years[-1]}")
    hdr = f"{'column':26s} {'overall':>8s} " + " ".join(f"{y:>6d}" for y in years)
    print(hdr)
    flagged = []
    for c in feats:
        ok = np.isfinite(df[c].astype(float).values)
        share = ok.mean()
        by = [ok[(yr == y).values].mean() for y in years]
        mark = "  <-- >20% missing" if share < 1 - threshold else ""
        print(f"{c:26s} {share:8.4f} " + " ".join(f"{b:6.3f}" for b in by) + mark)
        if share < 1 - threshold:
            flagged.append((c, share))
    print(f"\nHYPOTHESIS s3 rule: a feature missing on > {threshold:.0%} of fires is dropped and named.")
    if flagged:
        print("FLAGGED (> 20% missing):")
        for c, s in flagged:
            print(f"  {c:26s} non-missing {s:.4f}")
    else:
        print("FLAGGED (> 20% missing): none")
    print(f"lockout_ok share (not a feature): {df['lockout_ok'].mean():.4f}")


# ----------------------------------------------------------------------------------------------------------------------
# truncate-test (template (l))
# ----------------------------------------------------------------------------------------------------------------------
def truncate_test(panel_path: Path, events_path: Path, regime_path: Path, features_path: Path,
                  cut: int = 60, sample: int = 100, seed: int = 7) -> bool:
    days = pd.to_datetime(np.sort(pd.read_parquet(panel_path, columns=["trade_date"])["trade_date"].unique()))
    cut_date = days[-cut - 1]
    full = pd.read_parquet(features_path)
    full["trade_date"] = pd.to_datetime(full["trade_date"])
    rng = np.random.default_rng(seed)
    tickers = sorted(rng.choice(np.sort(full["ticker"].unique()), size=sample, replace=False).tolist())
    print(f"truncate-test: {sample} tickers (seed {seed}), input cut at {cut_date.date()} ({cut_date.day_name()}, "
          f"last {cut} trading days dropped)")
    df, reg = load_inputs(panel_path, events_path, regime_path, tickers=tickers, cut_date=cut_date)
    trunc, info = build_frame(df, reg, verbose=False)
    ref = full[full["ticker"].isin(tickers) & (full["trade_date"] <= cut_date)].reset_index(drop=True)
    cols = feature_columns(full)
    m = ref.merge(trunc, on=KEYS, how="outer", suffixes=("_full", "_cut"), indicator=True)
    keyed = (m["_merge"] == "both").all()
    print(f"  surviving fire rows: full {len(ref):,}, truncated {len(trunc):,}, matched {int((m['_merge'] == 'both').sum()):,}"
          f"  (rebuild {info['seconds']}s)")
    bad = []
    for c in cols + ["dir", "lockout_ok"]:
        a, b = m[c + "_full"].astype(float).values, m[c + "_cut"].astype(float).values
        if not np.allclose(a, b, rtol=1e-6, atol=1e-9, equal_nan=True):
            n = int((~np.isclose(a, b, rtol=1e-6, atol=1e-9, equal_nan=True)).sum())
            bad.append((c, n))
    ok = keyed and not bad
    if bad:
        print("  mismatching columns (name, rows):")
        for c, n in bad:
            print(f"    {c:26s} {n}")
    print(f"truncate-test: {'PASS' if ok else 'FAIL'} — {len(cols)} feature columns + dir + lockout_ok on {len(ref):,} rows")
    return ok


# ----------------------------------------------------------------------------------------------------------------------
# conformance sample (item (o)(3), operator-run against the thinkorswim chart)
# ----------------------------------------------------------------------------------------------------------------------
def conformance_sample(features_path: Path, out_csv: Path, panel_path: Path | None = None) -> pd.DataFrame:
    df = pd.read_parquet(features_path)
    df["trade_date"] = pd.to_datetime(df["trade_date"])
    present = set(df["ticker"].unique())
    picks = [t for t in CONFORMANCE_TICKERS if t in present]
    missing = [t for t in CONFORMANCE_TICKERS if t not in present]
    if missing:
        if panel_path is None:
            raise SystemExit(f"{missing} absent from the feature table; pass --panel to rank substitutes by dollar volume")
        p = _read(panel_path, KEYS + ["close", "volume"])
        p = p[(p["trade_date"] >= CONFORMANCE_FROM) & p["ticker"].isin(present)]
        rank = (p["close"] * p["volume"]).groupby(p["ticker"]).mean().sort_values(ascending=False)
        for t in rank.index:
            if len(picks) >= len(CONFORMANCE_TICKERS):
                break
            if t not in picks:
                picks.append(t)
        print(f"substituted {missing} -> {picks[len(CONFORMANCE_TICKERS) - len(missing):]} (most liquid names present)")
    parts = []
    for t in picks:
        s = df[(df["ticker"] == t) & (df["trade_date"] >= CONFORMANCE_FROM)].sort_values("trade_date").tail(CONFORMANCE_N)
        parts.append(s)
        print(f"  {t:6s} {len(s):3d} fire dates from {CONFORMANCE_FROM}: " + ", ".join(s["trade_date"].dt.strftime("%Y-%m-%d")))
    out = pd.concat(parts, ignore_index=True)
    out = out[KEYS + ["dir", "lockout_ok"] + feature_columns(df)]
    out_csv.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(out_csv, index=False, date_format="%Y-%m-%d")
    print(f"wrote {out_csv}: {len(out)} rows x {out.shape[1]} columns")
    return out


# ----------------------------------------------------------------------------------------------------------------------
# test-spec (item (o)(2)): every port's tests, then the C8 join, the row filter, the lockout, the outcome guard
# ----------------------------------------------------------------------------------------------------------------------
def _synthetic_panel(n: int = 700, seed: int = 0, ticker: str = "SYN", start: str = "2020-01-06") -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    vol = np.where((np.arange(n) // 60) % 2 == 0, 0.002, 0.03)
    c = 100 * np.exp(np.cumsum(rng.normal(0, vol)))
    g = pd.DataFrame({"ticker": ticker, "trade_date": pd.bdate_range(start, periods=n), "open": c,
                      "high": c * (1 + vol), "low": c * (1 - vol), "close": c, "volume": 1e6 * (1 + rng.random(n))})
    for k, v in (("iv_pctile_1y", 0.5), ("hv_20d", 0.3), ("hv_60d", 0.25), ("term_slope_30_90", 0.01),
                 ("skew_30d", 0.05), ("implied_event_move", 0.02)):
        g[k] = v
    return g


def _synthetic_events(g: pd.DataFrame) -> pd.DataFrame:
    """The S1b-v2 event columns for a synthetic panel, via the C1 port's own recompute (features only)."""
    c1 = importlib.import_module("ports.c1_squeeze_internals")
    r = c1.compute(g[["ticker", "trade_date", "open", "high", "low", "close", "volume"]])
    ev = g[KEYS].copy()
    ev["tier"] = r["c1_tier"].fillna(-1).astype("int8").values
    ev["sqz_len"] = r["c1_sqz_len"].values
    ev["fire"] = r["c1_tier_from"].notna().values
    for k in ("tier_from", "tier_max", "sqz_len_at_fire", "n_red"):
        ev[k] = r["c1_" + k].values
    # histogram and ATR14 via the port's per-ticker path (mom / atr14 are not in COLUMNS)
    raw = c1._per_ticker(g.reset_index(drop=True))
    ev["mom"] = raw["mom"].values
    ev["atr14"] = raw["atr14"].values
    ev["in_universe"] = True
    ev["ern_excl"] = False
    ev["dir"] = np.sign(ev["mom"].fillna(0)).astype(float)
    return ev


def test_spec() -> list[dict]:
    T: list[dict] = []

    def rec(name, passed, negative=False):
        T.append({"name": name, "passed": bool(passed), "negative": bool(negative)})

    # ---- 1. every port's own spec tests ----
    for mod in ports():
        name = mod.__name__.split(".")[-1]
        for t in mod.test_spec():
            T.append({"name": f"{name}: {t['name']}", "passed": bool(t["passed"]), "negative": bool(t["negative"])})

    # ---- 2. C8 join on a synthetic frame ----
    d = pd.to_datetime(["2024-01-02", "2024-01-03", "2024-01-04", "2024-01-05"])
    reg = pd.DataFrame({"ticker": [REGIME_TICKER, REGIME_TICKER, "SPX"], "trade_date": [d[0], d[1], d[2]], "regime": [1, -1, 1]})
    reg_c = reg[reg["ticker"] == REGIME_TICKER][["trade_date", "regime"]]
    rows = pd.DataFrame({"ticker": "X", "trade_date": d, "iv_pctile_1y": [0.1, 0.2, 0.3, 0.4], "hv_20d": [0.3, 0.3, 0.3, 0.3],
                         "hv_60d": [0.2, 0.0, 0.4, np.nan], "term_slope_30_90": 0.0, "skew_30d": 0.0, "implied_event_move": 0.0})
    c8 = c8_features(rows, reg_c)
    rec("c8_gamma_sign: +1 label on the same trade_date -> +1", c8["c8_gamma_sign"].iloc[0] == 1.0)
    rec("c8_gamma_sign: -1 label on the same trade_date -> -1", c8["c8_gamma_sign"].iloc[1] == -1.0)
    rec("c8_gamma_sign NEG: a date with only another index ticker's label (SPX, not SPX_CPLX) -> NaN, not that label",
        np.isnan(c8["c8_gamma_sign"].iloc[2]), True)
    rec("c8_gamma_sign NEG: a fire with no regime row at all -> NaN, not 0",
        np.isnan(c8["c8_gamma_sign"].iloc[3]) and not (c8["c8_gamma_sign"].fillna(0) == 0).iloc[:2].any(), True)
    rec("c8_gamma_sign: never 0 anywhere (labels are -1/+1)", not (c8["c8_gamma_sign"] == 0).any())
    rec("c8_hv_ratio_20_60 = hv_20d / hv_60d", np.isclose(c8["c8_hv_ratio_20_60"].iloc[0], 1.5))
    rec("c8_hv_ratio NEG: hv_60d == 0 -> NaN, not inf", np.isnan(c8["c8_hv_ratio_20_60"].iloc[1]), True)
    rec("c8: NaN panel field stays NaN", np.isnan(c8["c8_hv_ratio_20_60"].iloc[3]))
    rec("c8: panel fields carried verbatim", np.allclose(c8["c8_iv_pctile_1y"].values, [0.1, 0.2, 0.3, 0.4]))
    # same-date join, not the prior date: shift the regime by one day and the answer must change
    reg_shift = reg_c.copy(); reg_shift["trade_date"] = reg_shift["trade_date"] + pd.Timedelta(days=1)
    c8s = c8_features(rows, reg_shift)
    rec("c8_gamma_sign NEG: the label is the SAME-date row (a one-day-shifted regime file gives NaN on day 0 and +1 on day 1)",
        np.isnan(c8s["c8_gamma_sign"].iloc[0]) and c8s["c8_gamma_sign"].iloc[1] == 1.0, True)

    # ---- 3. fire-row filter on a synthetic events frame ----
    ev = pd.DataFrame({"ticker": "X", "trade_date": pd.bdate_range("2024-01-01", periods=7),
                       "fire": [True, False, True, True, True, True, True],
                       "in_universe": [True, True, False, True, True, True, True],
                       "ern_excl": [False, False, False, True, False, False, False],
                       "dir": [1.0, 1.0, 1.0, 1.0, 0.0, -1.0, np.nan]})
    fm = fire_mask(ev)
    rec("fire filter: fire & in_universe & ~ern_excl & dir != 0 keeps exactly rows 0 and 5", list(np.where(fm)[0]) == [0, 5])
    rec("fire filter NEG: a non-fire bar is dropped", not fm.iloc[1], True)
    rec("fire filter NEG: a fire outside the universe is dropped", not fm.iloc[2], True)
    rec("fire filter NEG: an earnings-excluded fire is dropped", not fm.iloc[3], True)
    rec("fire filter NEG: a fire with dir == 0 (no histogram sign) is dropped", not fm.iloc[4], True)
    rec("fire filter NEG: a fire with NaN dir is dropped", not fm.iloc[6], True)
    rec("fire filter: a bear fire (dir -1) is kept", fm.iloc[5])

    # ---- 4. lockout flag = s1b2_fire.lockout() ----
    n = 60
    lk = pd.DataFrame({"ticker": ["A"] * n + ["B"] * n, "trade_date": list(pd.bdate_range("2024-01-01", periods=n)) * 2})
    flag = pd.Series(False, index=lk.index)
    for j in (0, 10, 21, 30, 42):
        flag.iloc[j] = True                    # ticker A
    flag.iloc[n + 5] = True; flag.iloc[n + 26] = True   # ticker B
    lo = lockout_flag(lk, flag)
    rec("lockout: A fires at 0,10,21,30,42 -> 0, 21, 42 pass (> 20 bars after the last passing fire)",
        list(np.where(lo.values[:n])[0]) == [0, 21, 42])
    rec("lockout NEG: bar 10 (10 after) and bar 30 (9 after 21) do not pass", not lo.iloc[10] and not lo.iloc[30], True)
    rec("lockout: per ticker — B's first fire at its bar 5 passes regardless of A; B bar 26 (21 after) passes",
        list(np.where(lo.values[n:])[0]) == [5, 26])
    rec("lockout NEG: a non-flagged bar never passes", not lo[~flag].any(), True)

    # ---- 5. build_frame on a synthetic panel + events: one row per fire, all columns, no look-ahead ----
    g = _synthetic_panel()
    ev = _synthetic_events(g)
    df = g.merge(ev, on=KEYS, validate="one_to_one")
    reg_syn = pd.DataFrame({"trade_date": g["trade_date"].iloc[:-5], "regime": np.where(np.arange(len(g) - 5) % 2 == 0, 1, -1)})
    tab, info = build_frame(df, reg_syn, verbose=False)
    feats = feature_columns(tab)
    exp_n = int(fire_mask(df).sum())
    all_cols = sum(len(m.COLUMNS) for m in ports()) + len(C8_COLUMNS)
    rec("build: one row per kept fire", len(tab) == exp_n and exp_n >= 3)
    rec("build: every port column and the six C8 columns are present, once", len(feats) == all_cols and len(set(feats)) == all_cols)
    rec("build: columns are ticker, trade_date, dir, lockout_ok, then features",
        list(tab.columns[:4]) == KEYS + ["dir", "lockout_ok"] and list(tab.columns[4:]) == feats)
    rec("build NEG: no non-finite value survives (inf replaced by NaN)",
        all(np.isfinite(tab[c].values).all() or np.isnan(tab[c].values[~np.isfinite(tab[c].values)]).all() for c in feats), True)
    rec("build: dir on the table equals the events dir on the fire rows",
        np.array_equal(tab["dir"].values, df.loc[fire_mask(df), "dir"].astype(float).values))
    last5 = tab["trade_date"] > g["trade_date"].iloc[-6]
    rec("build NEG: fires after the regime file's last date carry NaN c8_gamma_sign (not 0)",
        (tab.loc[~last5, "c8_gamma_sign"].abs() == 1).all() and (tab.loc[last5, "c8_gamma_sign"].isna().all() if last5.any() else True), True)
    # truncation: rebuild on the first 560 bars; surviving rows identical in every column
    cutd = g["trade_date"].iloc[559]
    tab2, _ = build_frame(df[df["trade_date"] <= cutd], reg_syn[reg_syn["trade_date"] <= cutd], verbose=False)
    ref = tab[tab["trade_date"] <= cutd].reset_index(drop=True)
    same_rows = len(tab2) == len(ref) and (tab2["trade_date"].values == ref["trade_date"].values).all()
    same_vals = same_rows and all(np.allclose(tab2[c].astype(float).values, ref[c].astype(float).values, equal_nan=True)
                                  for c in feats + ["dir", "lockout_ok"])
    rec("no look-ahead: dropping the last 140 input bars leaves every surviving fire row identical", same_vals)
    rec("no look-ahead NEG: the truncated build has fewer rows than the full one (fires after the cut are gone)",
        len(tab2) < len(tab), True)

    # ---- 6. the outcome guard ----
    src = Path(__file__).read_text()
    body = src.split("FORBIDDEN = (", 1)[1].split("# never read", 1)[1]
    body = body.split('# ---- 6. the outcome guard ----', 1)[0]
    rec("outcome guard: no forbidden column name appears in the module source outside the FORBIDDEN tuple",
        not any(re.search(rf'["\']{oc}["\']', body) for oc in FORBIDDEN))
    try:
        _read(Path("/nonexistent.parquet"), KEYS + [FORBIDDEN[0]])
        refused = False
    except ValueError as e:
        refused = "forbidden" in str(e)
    rec("outcome guard NEG: _read() refuses a forbidden column before touching the file", refused, True)
    rec("outcome guard: PANEL_COLS / EVENT_COLS / REGIME_COLS contain no forbidden column",
        not (set(PANEL_COLS + EVENT_COLS + REGIME_COLS) & set(FORBIDDEN)))
    return T


def run_test_spec() -> bool:
    res = test_spec()
    for r in res:
        print(f"{'PASS' if r['passed'] else 'FAIL'}  {'[neg] ' if r['negative'] else '      '}{r['name']}")
    npass = sum(r["passed"] for r in res); nneg = sum(r["negative"] for r in res)
    by_port: dict[str, list] = {}
    for r in res:
        head = r["name"].split(":")[0]
        by_port.setdefault(head if head in PORT_MODULES else "s9_features (C8 join, row filter, lockout, build, guard)", []).append(r)
    print("\nsummary:")
    for k, v in by_port.items():
        print(f"  {k:24s} {sum(x['passed'] for x in v):3d}/{len(v):3d} passed, {sum(x['negative'] for x in v):3d} negative")
    print(f"{'PASS' if npass == len(res) else 'FAIL'}: {npass}/{len(res)} tests passed, {len(res) - npass} failed, {nneg} negative cases")
    return npass == len(res)


# ----------------------------------------------------------------------------------------------------------------------
if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    for n in ("panel", "events", "regime", "out"):
        b.add_argument(f"--{n}", type=Path, required=True)
    sub.add_parser("test-spec")
    a = sub.add_parser("availability"); a.add_argument("--features", type=Path, required=True)
    tt = sub.add_parser("truncate-test")
    for n in ("panel", "events", "regime"):
        tt.add_argument(f"--{n}", type=Path, required=True)
    tt.add_argument("--features", type=Path, default=Path("lake/s9/s9_features.parquet"))
    tt.add_argument("--cut", type=int, default=60); tt.add_argument("--sample", type=int, default=100); tt.add_argument("--seed", type=int, default=7)
    cs = sub.add_parser("conformance-sample"); cs.add_argument("--features", type=Path, required=True)
    cs.add_argument("--out", type=Path, required=True); cs.add_argument("--panel", type=Path, default=None)
    ns = ap.parse_args()
    if ns.cmd == "build":
        build(ns.panel, ns.events, ns.regime, ns.out)
    elif ns.cmd == "test-spec":
        sys.exit(0 if run_test_spec() else 1)
    elif ns.cmd == "availability":
        availability(ns.features)
    elif ns.cmd == "truncate-test":
        sys.exit(0 if truncate_test(ns.panel, ns.events, ns.regime, ns.features, ns.cut, ns.sample, ns.seed) else 1)
    else:
        conformance_sample(ns.features, ns.out, ns.panel)
