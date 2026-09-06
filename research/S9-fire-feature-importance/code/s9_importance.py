"""S9 — the importance and meta-label layer (HYPOTHESIS.md §4–§5; learner per DG-9 (ii), ruled by the operator 2026-09-06:
scikit-learn 1.9.0 in the 3.11 venv).

    python s9_importance.py test-spec                                   # synthetic data only; opens no lake file
    python s9_importance.py run  --arm A1|A2 --block train --features lake/s9/s9_features.parquet \
                                 --events lake/s1_panel_v1/s1b2_events.parquet --out-dir OUT --i-have-a-ledger-row \
                                 [--null-draws 500 --null-trees 100 --null-shuffles 5]
    python s9_importance.py meta --arm A3|A4 --block train|valid --clusters C2,C5 --features F --events E --out-dir OUT \
                                 --i-have-a-ledger-row [--i-have-frozen-variants]     # valid needs the frozen train model in OUT

What each command is (HYPOTHESIS §5):
  run  A1 — clustered MDA for label (A): +1.5 ATR₁₄ target reached before the −1.0 ATR₁₄ stop in the histogram direction within
            10 bars (S1b-v2's `tb` == +1); A2 — the same for label (B): forward 10-bar realized vol ÷ atm_iv_30d at the fire, as a
            log ratio, detrended by the same-day in-universe median, > 0. Learner: BaggingClassifier of depth-4 balanced CARTs,
            500 bags, uniqueness-weighted (AFML §4). Purged, embargoed 5-fold CV by date (drop train labels whose 10-bar span
            overlaps the test span; embargo 10 bars after it). MDA = out-of-fold weighted log-loss increase when a cluster's
            columns are shuffled jointly, 20 shuffles per fold. Null: labels permuted within date, the maximum cluster MDA per
            draw retained (Masters MCP / White RC form); BHY at q = 0.10 across the 8 clusters. H1 per cluster: MDA > 0 in ≥ 80%
            of fold × shuffle repeats AND BHY-rejected.
  meta A3/A4 — the primary side is the histogram direction; the secondary model is the same learner on the clusters that passed
            H1, fit on train under the same purged folds; the bet is taken when the out-of-fold P(label) ≥ the threshold that
            maximizes F1 on the train folds (one declared rule, no grid). On valid the frozen train model and threshold are applied.
            Reported: taken share, P(target first), adjusted 10-day median with day / ISO-week / month cluster CIs (s1b2_fire.cboot),
            three DECLARED stock-leg cost rungs 0 / 5 / 10 bp per side + $0.01/share (Amendment 1), years positive, bull/bear.

Gates. `run` and `meta` refuse without --i-have-a-ledger-row (the row names the arm, the block, and every input/code hash);
`meta --block valid` refuses without --i-have-frozen-variants and the train model; the holdout block is refused unconditionally.
Outcome columns (tb, ret10, umed10) are read ONLY inside run()/meta(); `test-spec` opens no lake file (asserted).

Choices fixed here (HYPOTHESIS §9 (m): depth, bags, threshold rule): DEPTH 4, TREES 500, SHUFFLES 20, K_FOLDS 5, EMBARGO 10 bars,
NULL_DRAWS 500 with NULL_TREES 100 and NULL_SHUFFLES 5 (a lighter learner for the null is a cost choice, recorded in the output),
VALID_EMBARGO 20 trading days after the train block (S1b-v2 §6), SEED 7. Amendment 1 item 3: the dropped columns and the
`c8_implied_event_move` re-encoding (NaN → 0 with `c8_has_event`) are applied in prepare(). Median imputation is fitted on the
training fold only. Row set: `lockout_ok == 1` (S1b-v2's 20-bar lockout, HYPOTHESIS §2) — the pre-lockout table is 70,472 rows.
"""
from __future__ import annotations
import argparse, hashlib, json, sys
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "S1b-v2-squeeze-fire-taught" / "code"))
import s1b2_fire as S1B2  # noqa: E402  (cboot, BLOCKS, TB_H)

CLUSTERS = {f"C{i}": f"c{i}_" for i in range(1, 9)}
DROPPED = ["c5_trsd_w_r", "c5_trsd_sumP", "c5_trsd_sumN", "c7_vwapmax_z", "c7_vwapmax_ema3_above", "c7_vwapmax_cross", "c1_tier", "c1_sqz_len"]
H = int(S1B2.TB_H)            # 10-bar label span
EMBARGO = 10                  # bars after each test fold
VALID_EMBARGO = 20            # trading days after the train block, before the first valid row
K_FOLDS, TREES, DEPTH, SHUFFLES = 5, 500, 4, 20
NULL_DRAWS, NULL_TREES, NULL_SHUFFLES = 500, 100, 5
BHY_Q = 0.10
COST_BP = (0, 5, 10)          # per side, stock leg; + $0.01/share per side (declared rungs, Amendment 1)
COMMISSION = 0.01
SEED = 7
BLOCKS = S1B2.BLOCKS
_OPENED: list[str] = []       # lake files opened in this process (test-spec asserts it stays empty)


# ---------------------------------------------------------------- data preparation ----------------------------------------------------
def prepare(feat: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, list[str]]]:
    """Amendment 1 item 3: drop the named columns; re-encode c8_implied_event_move (NaN = no kink) as 0 + c8_has_event.
    Returns the float feature matrix and the cluster → columns map (only clusters with ≥ 1 column)."""
    x = feat.drop(columns=[c for c in DROPPED if c in feat.columns]).copy()
    if "c8_implied_event_move" in x.columns:
        x["c8_has_event"] = x["c8_implied_event_move"].notna().astype(float)
        x["c8_implied_event_move"] = x["c8_implied_event_move"].fillna(0.0)
    cols = [c for c in x.columns if any(c.startswith(p) for p in CLUSTERS.values())]
    x = x[cols].astype(float)
    cl = {k: [c for c in cols if c.startswith(p)] for k, p in CLUSTERS.items()}
    return x, {k: v for k, v in cl.items() if v}


def bar_positions(cal: pd.DataFrame) -> pd.DataFrame:
    """cal: every daily row (ticker, trade_date). Adds bpos (bar index within ticker) and gpos (global trading-day index)."""
    c = cal[["ticker", "trade_date"]].copy(); c["trade_date"] = pd.to_datetime(c["trade_date"]); c = c.sort_values(["ticker", "trade_date"])
    c["bpos"] = c.groupby("ticker").cumcount()
    days = np.sort(c["trade_date"].unique()); c["gpos"] = np.searchsorted(days, c["trade_date"].values)
    return c


def uniqueness(fires: pd.DataFrame, h: int = H) -> np.ndarray:
    """AFML label uniqueness: each fire's label spans bars bpos+1 … bpos+h on its ticker; weight = mean over the span of
    1 / (number of the ticker's labels covering that bar). A lone fire has weight 1."""
    w = np.ones(len(fires))
    for _, idx in fires.groupby("ticker").indices.items():
        p = fires["bpos"].values[idx].astype(int)
        lo, hi = p.min() + 1, p.max() + h + 1
        conc = np.zeros(hi - lo + 1)
        for q in p:
            conc[q + 1 - lo:q + h + 1 - lo] += 1
        for j, q in zip(idx, p):
            w[j] = float(np.mean(1.0 / conc[q + 1 - lo:q + h + 1 - lo]))
    return w


def purged_folds(gpos: np.ndarray, k: int = K_FOLDS, h: int = H, embargo: int = EMBARGO) -> list[tuple[np.ndarray, np.ndarray]]:
    """Contiguous date blocks as test folds. Train = rows whose label span ends before the test span starts (gpos + h < t0)
    or that start after the test labels' spans plus the embargo (gpos > t1 + h + embargo) [AFML p.133–136]."""
    days = np.unique(gpos); edges = np.linspace(0, len(days), k + 1).astype(int); folds = []
    for f in range(k):
        t0, t1 = days[edges[f]], days[edges[f + 1] - 1]
        test = np.where((gpos >= t0) & (gpos <= t1))[0]
        train = np.where((gpos + h < t0) | (gpos > t1 + h + embargo))[0]
        folds.append((train, test))
    return folds


def within_date_permutation(y: np.ndarray, gpos: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    yp = y.copy()
    for _, idx in pd.Series(np.arange(len(y))).groupby(gpos).indices.items():
        yp[idx] = y[idx][rng.permutation(len(idx))]
    return yp


# ---------------------------------------------------------------- learner and MDA -----------------------------------------------------
def learner(n_estimators: int, seed: int):
    from sklearn.ensemble import BaggingClassifier
    from sklearn.tree import DecisionTreeClassifier
    return BaggingClassifier(estimator=DecisionTreeClassifier(max_depth=DEPTH, class_weight="balanced", random_state=seed),
                             n_estimators=n_estimators, max_samples=1.0, bootstrap=True, n_jobs=-1, random_state=seed)


def _impute(xtr: np.ndarray, xte: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    med = np.nanmedian(xtr, axis=0); med = np.where(np.isfinite(med), med, 0.0)
    a = np.where(np.isnan(xtr), med, xtr); b = np.where(np.isnan(xte), med, xte)
    return a, b, med


def wlogloss(y: np.ndarray, p: np.ndarray, w: np.ndarray) -> float:
    from sklearn.metrics import log_loss
    return float(log_loss(y, np.clip(p, 1e-6, 1 - 1e-6), sample_weight=w, labels=[0, 1]))


def cluster_mda(X: pd.DataFrame, y: np.ndarray, w: np.ndarray, clusters: dict[str, list[str]], folds, trees: int = TREES,
                shuffles: int = SHUFFLES, seed: int = SEED) -> tuple[dict, np.ndarray, list[float]]:
    """Per cluster: out-of-fold log-loss increase when its columns are shuffled jointly on the test fold (mean, sd, share > 0
    over fold × shuffle repeats). Also returns the out-of-fold probabilities and the base loss per fold."""
    rng = np.random.default_rng(seed); Xv = X.values; oof = np.full(len(y), np.nan); base = []
    inc = {c: [] for c in clusters}; colidx = {c: [X.columns.get_loc(k) for k in cols] for c, cols in clusters.items()}
    for f, (tr, te) in enumerate(folds):
        if len(tr) < 50 or len(te) < 20 or len(np.unique(y[tr])) < 2:
            continue
        xtr, xte, _ = _impute(Xv[tr], Xv[te])
        m = learner(trees, seed + f).fit(xtr, y[tr], sample_weight=w[tr])
        p = m.predict_proba(xte)[:, 1]; oof[te] = p; b = wlogloss(y[te], p, w[te]); base.append(b)
        for c, ci in colidx.items():
            for _ in range(shuffles):
                xs = xte.copy(); perm = rng.permutation(len(te)); xs[:, ci] = xte[perm][:, ci]
                inc[c].append(wlogloss(y[te], m.predict_proba(xs)[:, 1], w[te]) - b)
    stats = {c: dict(mean=float(np.mean(v)), sd=float(np.std(v, ddof=1)) if len(v) > 1 else float("nan"),
                     share_pos=float(np.mean(np.array(v) > 0)), n=len(v)) for c, v in inc.items() if v}
    return stats, oof, base


def permutation_null(X, y, w, gpos, clusters, folds, draws: int, trees: int, shuffles: int, seed: int = SEED) -> dict:
    """Labels permuted within date; the maximum cluster MDA per draw retained. p_c = share of draws whose max ≥ observed_c
    (White's Reality-Check form applied per cluster, conservative); p_best for the best observed cluster."""
    rng = np.random.default_rng(seed + 1000); maxes = []; per = {c: [] for c in clusters}
    for d in range(draws):
        yp = within_date_permutation(y, gpos, rng)
        st, _, _ = cluster_mda(X, yp, w, clusters, folds, trees, shuffles, seed + 10_000 + d)
        if not st:
            continue
        maxes.append(max(v["mean"] for v in st.values()))
        for c in clusters:
            per[c].append(st[c]["mean"] if c in st else np.nan)
    return dict(max_mda=maxes, per_cluster={c: [float(v) for v in vals] for c, vals in per.items()})


def bhy(p: dict[str, float], q: float = BHY_Q) -> dict[str, bool]:
    """Benjamini–Hochberg–Yekutieli step-up with c(M) = Σ 1/j (template (c))."""
    items = sorted(p.items(), key=lambda kv: kv[1]); M = len(items); c = sum(1.0 / j for j in range(1, M + 1)); k = 0
    for i, (_, pv) in enumerate(items, start=1):
        if pv <= i * q / (M * c):
            k = i
    return {name: (i <= k) for i, (name, _) in enumerate(items, start=1)}


def h1_verdict(stats: dict, null: dict, q: float = BHY_Q) -> dict:
    mx = np.array(null["max_mda"], float)
    pvals = {c: float((np.sum(mx >= s["mean"]) + 1) / (len(mx) + 1)) for c, s in stats.items()} if len(mx) else {c: float("nan") for c in stats}
    rej = bhy(pvals, q) if len(mx) else {c: False for c in stats}
    best = max(stats, key=lambda c: stats[c]["mean"]) if stats else None
    out = {c: dict(mean_mda=stats[c]["mean"], share_pos=stats[c]["share_pos"], p=pvals[c], bhy_rejected=bool(rej[c]),
                   passes_h1=bool(rej[c] and stats[c]["share_pos"] >= 0.8)) for c in stats}
    return dict(clusters=out, best=best, p_best=pvals.get(best, float("nan")), any_pass=any(v["passes_h1"] for v in out.values()))


# ---------------------------------------------------------------- labels (outcomes: read only inside run/meta) ----------------------------
def _read(path: Path, columns: list[str]) -> pd.DataFrame:
    _OPENED.append(str(path)); return pd.read_parquet(path, columns=columns)


def build_labels(features: Path, events: Path, block: str, use_lockout: bool = True) -> tuple[pd.DataFrame, pd.DataFrame, dict[str, list[str]]]:
    """Fire rows of the block with X (prepared), label A (`tb` == +1), label B (expansion vs the same-day in-universe median),
    adj10 (S1b-v2's direction-adjusted, universe-detrended 10-day log return), bpos/gpos and uniqueness weights."""
    if block == "holdout":
        sys.exit("refused: the holdout block is opened once, by the operator, with a ledger row — not by this command")
    d0, d1 = BLOCKS[block]
    feat = pd.read_parquet(features); _OPENED.append(str(features)); feat["trade_date"] = pd.to_datetime(feat["trade_date"])
    ev = _read(events, ["ticker", "trade_date", "close", "open", "atm_iv_30d", "in_universe", "fire", "tb", "ret10", "umed10", "dir"])
    ev["trade_date"] = pd.to_datetime(ev["trade_date"]); ev = ev.sort_values(["ticker", "trade_date"]).reset_index(drop=True)
    # forward 10-bar realized vol (bars +1 … +H), annualized SD of close-to-close log returns, per ticker
    r = np.log(ev["close"] / ev.groupby("ticker")["close"].shift(1))
    fwd = r.groupby(ev["ticker"]).transform(lambda s: s[::-1].rolling(H, min_periods=H).std(ddof=1)[::-1].shift(-1)) * np.sqrt(252.0)
    ev["exp_ratio"] = np.log(fwd / ev["atm_iv_30d"])
    ev.loc[~np.isfinite(ev["exp_ratio"]), "exp_ratio"] = np.nan
    umed = ev[ev["in_universe"].astype(bool)].groupby("trade_date")["exp_ratio"].median().rename("exp_umed")
    ev = ev.join(umed, on="trade_date"); ev["exp_detr"] = ev["exp_ratio"] - ev["exp_umed"]
    ev["adj10"] = ev["dir"] * (ev["ret10"] - ev["umed10"])
    cal = bar_positions(ev[["ticker", "trade_date"]])
    ev = ev.merge(cal, on=["ticker", "trade_date"], how="left")
    rows = feat.merge(ev[["ticker", "trade_date", "open", "tb", "adj10", "exp_detr", "bpos", "gpos"]], on=["ticker", "trade_date"], how="left")
    rows = rows[(rows["trade_date"] >= d0) & (rows["trade_date"] <= d1)].copy()
    if block == "valid":   # 20-trading-day embargo after the train block (S1b-v2 §6)
        gtrain_end = cal.loc[cal["trade_date"] <= pd.Timestamp(BLOCKS["train"][1]), "gpos"].max()
        rows = rows[rows["gpos"] > gtrain_end + VALID_EMBARGO]
    if use_lockout and "lockout_ok" in rows.columns:
        rows = rows[rows["lockout_ok"] == 1]
    rows["yA"] = np.where(rows["tb"].isna(), np.nan, (rows["tb"] == 1).astype(float))
    rows["yB"] = np.where(rows["exp_detr"].isna(), np.nan, (rows["exp_detr"] > 0).astype(float))
    rows = rows.reset_index(drop=True); rows["w"] = uniqueness(rows)
    X, clusters = prepare(rows)
    return rows, X, clusters


def _sha(p: Path) -> str: return hashlib.sha256(p.read_bytes()).hexdigest()[:16]


# ---------------------------------------------------------------- commands ------------------------------------------------------------
def run(arm: str, block: str, features: Path, events: Path, out_dir: Path, ledger_row: bool, null_draws: int, null_trees: int, null_shuffles: int) -> None:
    if not ledger_row:
        sys.exit("run refused: write the S9 TRIAL_LEDGER row first (arm, block, input and code hashes), then pass --i-have-a-ledger-row")
    if block != "train":
        sys.exit("run refused: A1/A2 are train-block arms (HYPOTHESIS §5); validation is the meta-label confirmation (A3/A4)")
    from scipy.stats import spearmanr
    rows, X, clusters = build_labels(features, events, block)
    ycol = "yA" if arm == "A1" else "yB"; keep = rows[ycol].notna().values
    rows, X = rows[keep].reset_index(drop=True), X[keep].reset_index(drop=True)
    y = rows[ycol].values.astype(int); w = rows["w"].values; g = rows["gpos"].values.astype(int)
    folds = purged_folds(g)
    stats, oof, base = cluster_mda(X, y, w, clusters, folds)
    null = permutation_null(X, y, w, g, clusters, folds, null_draws, null_trees, null_shuffles)
    verdict = h1_verdict(stats, null)
    base_rate = float(y.mean()); const_loss = float(-(base_rate * np.log(base_rate) + (1 - base_rate) * np.log(1 - base_rate)))
    desc = [dict(feature=c, spearman=float(spearmanr(X[c].values, y, nan_policy="omit").statistic)) for c in X.columns]
    if arm == "A1":
        for d in desc:
            d["spearman_adj10"] = float(spearmanr(X[d["feature"]].values, rows["adj10"].values, nan_policy="omit").statistic)
    out_dir.mkdir(parents=True, exist_ok=True)
    res = dict(arm=arm, block=block, label=("A: +1.5 ATR before -1.0 ATR in the histogram direction (tb == +1)" if arm == "A1" else "B: forward 10-bar RV/IV log ratio above the same-day in-universe median"),
               n_rows=int(len(y)), n_features=int(X.shape[1]), clusters={c: v for c, v in clusters.items()}, base_rate=base_rate,
               oof_logloss=float(np.nanmean(base)), constant_logloss=const_loss, oof_logloss_by_fold=[float(b) for b in base],
               mda=stats, null=dict(draws=len(null["max_mda"]), trees=null_trees, shuffles=null_shuffles, max_mda_quantiles={q: float(np.quantile(null["max_mda"], q)) for q in (0.5, 0.9, 0.95, 0.99)} if null["max_mda"] else {}),
               h1=verdict, settings=dict(K_FOLDS=K_FOLDS, TREES=TREES, DEPTH=DEPTH, SHUFFLES=SHUFFLES, EMBARGO=EMBARGO, H=H, SEED=SEED, BHY_Q=BHY_Q),
               hashes=dict(features=_sha(features), events=_sha(events), code=_sha(Path(__file__))), dropped=DROPPED)
    (out_dir / f"s9_{arm}_{block}.json").write_text(json.dumps(res, indent=1, default=float))
    pd.DataFrame(desc).to_csv(out_dir / f"s9_{arm}_{block}_spearman.csv", index=False)
    pd.DataFrame(dict(ticker=rows["ticker"], trade_date=rows["trade_date"], y=y, w=w, oof=oof)).to_parquet(out_dir / f"s9_{arm}_{block}_oof.parquet", index=False)
    print(json.dumps({k: res[k] for k in ("arm", "n_rows", "base_rate", "oof_logloss", "constant_logloss", "h1")}, indent=1, default=float))


def f1_threshold(y: np.ndarray, p: np.ndarray) -> float:
    from sklearn.metrics import f1_score
    ok = ~np.isnan(p); best, thr = -1.0, 0.5
    for q in np.quantile(p[ok], np.linspace(0.05, 0.95, 19)):
        f = f1_score(y[ok], (p[ok] >= q).astype(int), zero_division=0)
        if f > best:
            best, thr = f, float(q)
    return thr


def net_adj10(rows: pd.DataFrame, bp: int) -> pd.Series:
    """Stock-leg round trip at a declared rung: 2 sides × bp/1e4 plus 2 × $0.01/share ÷ entry price, subtracted from adj10."""
    return rows["adj10"] - 2 * bp / 1e4 - 2 * COMMISSION / rows["open"]


def evaluate_bet(rows: pd.DataFrame, taken: np.ndarray, arm: str) -> dict:
    out = {}
    for name, sel in (("taken", taken), ("untaken", ~taken), ("all", np.ones(len(rows), bool))):
        s = rows[sel]
        if len(s) == 0:
            out[name] = dict(n=0); continue
        r = dict(n=int(len(s)), share=float(sel.mean()), bull=int((s["dir"] > 0).sum()), bear=int((s["dir"] < 0).sum()))
        if arm == "A3":
            r["p_target_first"] = float((s["tb"] == 1).mean()); r["p_stop_first"] = float((s["tb"] == -1).mean())
            for bp in COST_BP:
                a = s.assign(net=net_adj10(s, bp)); key = f"adj10_bp{bp}"
                r[key] = dict(median_bp=float(1e4 * a["net"].median()), **{f"ci_{u}_bp": [1e4 * v for v in S1B2.cboot(a, "net", u)] for u in ("day", "week", "month")},
                              years_pos=f"{int((a.groupby(a['trade_date'].dt.year)['net'].median() > 0).sum())}/{a['trade_date'].dt.year.nunique()}",
                              bull_median_bp=float(1e4 * a.loc[a['dir'] > 0, 'net'].median()) if (a['dir'] > 0).any() else None,
                              bear_median_bp=float(1e4 * a.loc[a['dir'] < 0, 'net'].median()) if (a['dir'] < 0).any() else None)
        else:
            r["p_expansion"] = float((s["exp_detr"] > 0).mean()); r["exp_detr_median"] = float(s["exp_detr"].median())
            r["exp_detr_ci"] = {u: list(S1B2.cboot(s, "exp_detr", u)) for u in ("day", "week", "month")}
        out[name] = r
    return out


def meta(arm: str, block: str, cluster_list: list[str], features: Path, events: Path, out_dir: Path, ledger_row: bool, frozen: bool) -> None:
    import joblib
    if not ledger_row:
        sys.exit("meta refused: write the S9 TRIAL_LEDGER row first, then pass --i-have-a-ledger-row")
    if block == "valid" and not frozen:
        sys.exit("meta refused on valid: pass --i-have-frozen-variants (the train model, threshold and cluster list are frozen)")
    rows, X, clusters = build_labels(features, events, block)
    cols = [c for k in cluster_list for c in clusters.get(k, [])]
    if not cols:
        sys.exit(f"meta refused: no columns for clusters {cluster_list}")
    ycol = "yA" if arm == "A3" else "yB"; keep = rows[ycol].notna().values
    rows, X = rows[keep].reset_index(drop=True), X.loc[keep, cols].reset_index(drop=True)
    y = rows[ycol].values.astype(int); w = rows["w"].values; g = rows["gpos"].values.astype(int)
    model_path = out_dir / f"s9_{arm}_model.joblib"; out_dir.mkdir(parents=True, exist_ok=True)
    if block == "train":
        folds = purged_folds(g); oof = np.full(len(y), np.nan)
        for f, (tr, te) in enumerate(folds):
            if len(tr) < 50 or len(te) < 20 or len(np.unique(y[tr])) < 2:
                continue
            xtr, xte, _ = _impute(X.values[tr], X.values[te]); oof[te] = learner(TREES, SEED + f).fit(xtr, y[tr], sample_weight=w[tr]).predict_proba(xte)[:, 1]
        thr = f1_threshold(y, oof)
        xall, _, med = _impute(X.values, X.values)
        final = learner(TREES, SEED).fit(xall, y, sample_weight=w)
        joblib.dump(dict(model=final, threshold=thr, medians=med, columns=cols, clusters=cluster_list, arm=arm), model_path)
        p = oof
    else:
        if not model_path.exists():
            sys.exit(f"meta refused on valid: frozen train model {model_path} not found")
        fz = joblib.load(model_path)
        if fz["columns"] != cols:
            sys.exit("meta refused on valid: the cluster list differs from the frozen train model — a re-cut is a new trial")
        xv = np.where(np.isnan(X.values), fz["medians"], X.values); p = fz["model"].predict_proba(xv)[:, 1]; thr = fz["threshold"]
    taken = np.nan_to_num(p, nan=-1.0) >= thr
    res = dict(arm=arm, block=block, clusters=cluster_list, n_columns=len(cols), threshold=float(thr), n_rows=int(len(y)), base_rate=float(y.mean()),
               precision_taken=float(y[taken].mean()) if taken.any() else None, bet=evaluate_bet(rows, taken, arm),
               hashes=dict(features=_sha(features), events=_sha(events), code=_sha(Path(__file__)), model=_sha(model_path)))
    (out_dir / f"s9_{arm}_{block}.json").write_text(json.dumps(res, indent=1, default=float))
    pd.DataFrame(dict(ticker=rows["ticker"], trade_date=rows["trade_date"], y=y, p=p, taken=taken)).to_parquet(out_dir / f"s9_{arm}_{block}_bets.parquet", index=False)
    print(json.dumps({k: res[k] for k in ("arm", "block", "threshold", "n_rows", "base_rate", "precision_taken")}, indent=1, default=float))
    print(json.dumps(res["bet"]["taken"], indent=1, default=float))


# ---------------------------------------------------------------- test-spec (synthetic only) --------------------------------------------
def _synthetic(seed: int = 3, n_tickers: int = 40, n_bars: int = 600, fire_rate: float = 0.04):
    rng = np.random.default_rng(seed); days = pd.bdate_range("2018-01-01", periods=n_bars)
    cal = pd.DataFrame({"ticker": np.repeat([f"T{i:02d}" for i in range(n_tickers)], n_bars), "trade_date": np.tile(days, n_tickers)})
    cal = bar_positions(cal); fire = rng.random(len(cal)) < fire_rate; rows = cal[fire].reset_index(drop=True)
    X = pd.DataFrame({f"c{k}_{j}": rng.normal(size=len(rows)) for k in range(1, 9) for j in range(3)})
    # planted signal: cluster C3 drives label A, cluster C5 drives label B; C8 carries the re-encodable column
    yA = ((X["c3_0"] + 0.4 * X["c3_1"] + rng.normal(scale=0.7, size=len(rows))) > 0).astype(int).values
    yB = ((X["c5_0"] + rng.normal(scale=0.7, size=len(rows))) > 0).astype(int).values
    X["c8_implied_event_move"] = np.where(rng.random(len(rows)) < 0.8, np.nan, 0.05)
    rows["dir"] = rng.choice([-1.0, 1.0], size=len(rows)); rows["open"] = 100.0; rows["tb"] = np.where(yA == 1, 1.0, -1.0)
    rows["adj10"] = rng.normal(scale=0.02, size=len(rows)) + 0.01 * (yA - 0.5); rows["exp_detr"] = rng.normal(size=len(rows))
    rows["w"] = uniqueness(rows)
    return rows, X, yA, yB


def test_spec() -> None:
    results = []
    def rec(name, ok, negative=False): results.append((name, bool(ok), negative)); print(f"[{'PASS' if ok else 'FAIL'}] {'(neg) ' if negative else ''}{name}")
    rows, X0, yA, yB = _synthetic(); X, clusters = prepare(X0); rng = np.random.default_rng(0)
    # prepare: re-encoding and cluster map
    rec("prepare: c8_implied_event_move NaN -> 0 with c8_has_event; dropped names absent", "c8_has_event" in X.columns and X["c8_implied_event_move"].isna().sum() == 0 and not any(c in X.columns for c in DROPPED))
    rec("prepare (negative): a row with the event has c8_has_event = 1, a NaN row has 0", (X.loc[X0["c8_implied_event_move"].notna(), "c8_has_event"] == 1).all() and (X.loc[X0["c8_implied_event_move"].isna(), "c8_has_event"] == 0).all(), negative=True)
    rec("clusters: eight clusters, every feature in exactly one", len(clusters) == 8 and sorted(sum(clusters.values(), [])) == sorted(X.columns))
    # uniqueness
    lone = pd.DataFrame({"ticker": ["A"], "bpos": [100]}); two = pd.DataFrame({"ticker": ["A", "A"], "bpos": [100, 103]}); far = pd.DataFrame({"ticker": ["A", "A"], "bpos": [100, 130]})
    rec("uniqueness: a lone fire weighs 1; overlapping fires < 1; weights in (0, 1]", uniqueness(lone)[0] == 1.0 and (uniqueness(two) < 1).all() and ((rows["w"] > 0) & (rows["w"] <= 1)).all())
    rec("uniqueness (negative): fires 30 bars apart do not share a span -> both weigh 1", (uniqueness(far) == 1.0).all(), negative=True)
    # purged folds
    g = rows["gpos"].values.astype(int); folds = purged_folds(g)
    okp = True; cover = np.zeros(len(g), bool)
    for tr, te in folds:
        t0, t1 = g[te].min(), g[te].max(); cover[te] = True
        okp &= not ((g[tr] + H >= t0) & (g[tr] <= t1 + H + EMBARGO)).any()
    rec("purged folds: no train label span touches the test span or its embargo; folds cover every row once", okp and cover.all() and sum(len(te) for _, te in folds) == len(g))
    naive_overlap = any(((g[tr] + H >= g[te].min()) & (g[tr] <= g[te].max())).any() for tr, te in [(np.setdiff1d(np.arange(len(g)), te), te) for _, te in folds])
    rec("purged folds (negative): an unpurged complement WOULD overlap the test span", naive_overlap, negative=True)
    # within-date permutation
    yp = within_date_permutation(yA, g, rng)
    rec("within-date permutation keeps each date's label count", (pd.Series(yA).groupby(g).sum().values == pd.Series(yp).groupby(g).sum().values).all() and (yp != yA).any())
    rec("within-date permutation (negative): a global shuffle breaks per-date counts", not (pd.Series(yA).groupby(g).sum().values == pd.Series(yA[rng.permutation(len(yA))]).groupby(g).sum().values).all(), negative=True)
    # MDA on the planted signal (light settings)
    st, oof, base = cluster_mda(X, yA, rows["w"].values, clusters, folds, trees=60, shuffles=4, seed=1)
    best = max(st, key=lambda c: st[c]["mean"])
    rec("MDA: the planted cluster C3 ranks first for label A with share_pos >= 0.8", best == "C3" and st["C3"]["share_pos"] >= 0.8)
    rec("MDA (negative): a noise cluster's MDA is small next to the planted one", abs(st["C6"]["mean"]) < st["C3"]["mean"] / 5, negative=True)
    stB, _, _ = cluster_mda(X, yB, rows["w"].values, clusters, folds, trees=60, shuffles=4, seed=2)
    rec("MDA: the planted cluster C5 ranks first for label B", max(stB, key=lambda c: stB[c]["mean"]) == "C5")
    rec("OOF probabilities exist on every row and beat the constant-rate log loss", np.isfinite(oof).all() and np.mean(base) < -(yA.mean() * np.log(yA.mean()) + (1 - yA.mean()) * np.log(1 - yA.mean())))
    # permutation null and H1
    null = permutation_null(X, yA, rows["w"].values, g, clusters, folds, draws=12, trees=25, shuffles=2, seed=5)
    v = h1_verdict(st, null)
    rec("null: the planted cluster's MDA exceeds the null maximum in every one of 12 draws; p_best is the smallest attainable (1/13)", v["best"] == "C3" and st["C3"]["mean"] > max(null["max_mda"]) and abs(v["p_best"] - 1 / 13) < 1e-9)
    rec("null (negative): 12 draws cannot clear BHY at q = 0.10 over 8 clusters (min p 0.077 > 0.0046), so H1 is withheld at light settings", not v["clusters"]["C3"]["passes_h1"], negative=True)
    big = dict(max_mda=list(np.random.default_rng(2).uniform(0.0, st["C3"]["mean"] * 0.5, size=500)))   # a 500-draw null below the planted MDA
    vb = h1_verdict(st, big)
    rec("H1 at production draws: with 500 null draws below the planted MDA, C3 alone passes H1 (BHY-rejected and share_pos >= 0.8)", vb["clusters"]["C3"]["passes_h1"] and sum(c["passes_h1"] for c in vb["clusters"].values()) == 1)
    stN, _, _ = cluster_mda(X, within_date_permutation(yA, g, np.random.default_rng(9)), rows["w"].values, clusters, folds, trees=60, shuffles=4, seed=3)
    vN = h1_verdict(stN, null)
    rec("null + BHY (negative): with labels permuted within date nothing passes H1", not vN["any_pass"], negative=True)
    # BHY arithmetic (M = 8, q = 0.10, c(8) = 2.7179): threshold for rank 1 = 0.0046, rank 2 = 0.0092
    p8 = {f"C{i}": v for i, v in enumerate([0.001, 0.02, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95], start=1)}
    rec("BHY: exactly the p = 0.001 cluster is rejected at q = 0.10 over M = 8", bhy(p8) == {c: (c == "C1") for c in p8})
    rec("BHY (negative): p = 0.01 at rank 1 is not rejected (0.01 > 0.0046)", not any(bhy({**p8, "C1": 0.01}).values()), negative=True)
    # meta: threshold rule and the bet
    thr = f1_threshold(yA, oof); taken = oof >= thr
    rec("meta: the F1-max threshold takes between 10% and 90% of fires and its precision beats the base rate on the planted signal", 0.1 < taken.mean() < 0.9 and yA[taken].mean() > yA.mean() + 0.1)
    _, oofN, _ = cluster_mda(X, within_date_permutation(yA, g, np.random.default_rng(11)), rows["w"].values, clusters, folds, trees=60, shuffles=1, seed=4)
    yN = within_date_permutation(yA, g, np.random.default_rng(11)); thrN = f1_threshold(yN, oofN); tN = oofN >= thrN
    rec("meta (negative): on permuted labels the taken subset's precision stays within 0.1 of the base rate", abs(yN[tN].mean() - yN.mean()) < 0.1, negative=True)
    ev = evaluate_bet(rows.assign(trade_date=pd.to_datetime(rows["trade_date"])), taken, "A3")
    d0, d10 = ev["taken"]["adj10_bp0"]["median_bp"], ev["taken"]["adj10_bp10"]["median_bp"]
    rec("cost rungs: the 10 bp rung is exactly 2 x 10 bp below the 0 bp rung on the median (the $0.01/share commission applies at every rung)", abs((d0 - d10) - 20.0) < 1e-6)
    rec("cost rungs: the 0 bp rung already carries 2 x $0.01/$100 = 2 bp of commission below the gross median", abs((1e4 * rows.loc[taken, "adj10"].median() - d0) - 2.0) < 1e-6)
    rec("cost rungs (negative): the 0 bp rung is not below the 5 bp rung", d0 > ev["taken"]["adj10_bp5"]["median_bp"], negative=True)
    # gates
    def raises(fn):
        try:
            fn(); return False
        except SystemExit:
            return True
    rec("gate (negative): run without the ledger flag exits", raises(lambda: run("A1", "train", Path("x"), Path("y"), Path("z"), False, 1, 1, 1)), negative=True)
    rec("gate (negative): meta on valid without frozen variants exits", raises(lambda: meta("A3", "valid", ["C3"], Path("x"), Path("y"), Path("z"), True, False)), negative=True)
    rec("gate (negative): the holdout block is refused unconditionally", raises(lambda: build_labels(Path("x"), Path("y"), "holdout")), negative=True)
    rec("test-spec opened no lake file", len(_OPENED) == 0)
    n_pass = sum(ok for _, ok, _ in results); n_neg = sum(1 for _, _, ng in results if ng)
    print(f"{n_pass}/{len(results)} passed, {len(results) - n_pass} failed, {n_neg} negative cases -> {'PASS' if n_pass == len(results) else 'FAIL'}")
    if n_pass != len(results):
        sys.exit(1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("test-spec")
    r = sub.add_parser("run"); r.add_argument("--arm", choices=("A1", "A2"), required=True); r.add_argument("--block", choices=tuple(BLOCKS), default="train")
    r.add_argument("--features", type=Path, required=True); r.add_argument("--events", type=Path, required=True); r.add_argument("--out-dir", type=Path, required=True)
    r.add_argument("--i-have-a-ledger-row", action="store_true"); r.add_argument("--null-draws", type=int, default=NULL_DRAWS); r.add_argument("--null-trees", type=int, default=NULL_TREES); r.add_argument("--null-shuffles", type=int, default=NULL_SHUFFLES)
    m = sub.add_parser("meta"); m.add_argument("--arm", choices=("A3", "A4"), required=True); m.add_argument("--block", choices=tuple(BLOCKS), required=True)
    m.add_argument("--clusters", required=True, help="comma-separated, e.g. C2,C5 — the clusters that passed H1"); m.add_argument("--features", type=Path, required=True); m.add_argument("--events", type=Path, required=True)
    m.add_argument("--out-dir", type=Path, required=True); m.add_argument("--i-have-a-ledger-row", action="store_true"); m.add_argument("--i-have-frozen-variants", action="store_true")
    ns = ap.parse_args()
    if ns.cmd == "test-spec":
        test_spec()
    elif ns.cmd == "run":
        run(ns.arm, ns.block, ns.features, ns.events, ns.out_dir, ns.i_have_a_ledger_row, ns.null_draws, ns.null_trees, ns.null_shuffles)
    elif ns.cmd == "meta":
        meta(ns.arm, ns.block, [c.strip() for c in ns.clusters.split(",")], ns.features, ns.events, ns.out_dir, ns.i_have_a_ledger_row, ns.i_have_frozen_variants)
