"""Signal-research visual tools for the ledger page. Everything here is either feature structure (no outcome) or a RECORDED outcome
of a closed study copied from its own files. Techniques and their sources (all ingested):
  clustered correlation matrix, distance sqrt(0.5(1-rho))      MLAM ch.4 (ONC, 'distance of distances'); AFML ch.8 clustered importance
  Marcenko-Pastur denoising (constant residual eigenvalue), detoning   MLAM ch.2 [p.30-43]
  feature importance vs a permutation null (MDA)                AFML ch.8 [p.141-145]; S9 A1 result (recorded)
  parameter plateau surface, neighbour-smoothed                 Pardo [p.88-93, 152-154]; S10 surface (recorded)
  event-return distribution with clustered CIs; MFE/MAE          Aronson ch.4-6 (sampling distribution); template (i); S3 s4; S1b-v2 events (recorded)
  autocorrelation of returns and squared returns (ARCH effect)  Tsay ch.2-3 (Ljung-Box, McLeod-Li)
  stationarity: ADF lambda -> half-life, Hurst                   Chan 2013 ch.2 [p.60-66]; Tsay ch.2
Run: ~/.venvs/quant-brain-py311/bin/python docs/dashboard/build_signal_tools.py"""
import json, hashlib, importlib, sys
from pathlib import Path
import numpy as np, pandas as pd, pyarrow.parquet as pq
from scipy.cluster.hierarchy import linkage, leaves_list, fcluster
from scipy.spatial.distance import squareform
from scipy.stats import gaussian_kde
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "research/S9-fire-feature-importance/code")); sys.path.insert(0, str(ROOT / "research/S12-early-squeeze-entry/code")); sys.path.insert(0, str(ROOT / "research/S1b-v2-squeeze-fire-taught/code"))
from s12_entry import load_vendor_splits, split_adjust
R = lambda v, d=3: None if pd.isna(v) else round(float(v), d)
out = {}

# ---- 1. features at the desk's entry bars (S12 fills) -> Spearman correlation, clustered order, MP denoise / detone ----
ev = pd.read_parquet(ROOT / "lake/s12/s12_entries.parquet", columns=["ticker", "trade_date", "fill", "in_universe", "ern_excl"]); ev["trade_date"] = pd.to_datetime(ev.trade_date)
fills = ev[ev.fill & ev.in_universe & ~ev.ern_excl][["ticker", "trade_date"]]
panel = pq.read_table(str(ROOT / "lake/s1_panel_v1/panel.parquet"), columns=["ticker", "trade_date", "open", "high", "low", "close", "volume"]).to_pandas(); panel["trade_date"] = pd.to_datetime(panel.trade_date)
VENDOR = load_vendor_splits(ROOT / "lake/corpactions/splits.parquet")
adj = pd.concat([split_adjust(g.sort_values("trade_date"), VENDOR.get(tk)) for tk, g in panel.groupby("ticker", sort=False)], ignore_index=True); del panel
feats = adj[["ticker", "trade_date"]].copy()
for m in ("c2_trend_structure", "c3_composite_scores", "c4_oscillators", "c5_htf_alignment", "c6_extension", "c7_volume"):
    mod = importlib.import_module(f"ports.{m}"); f = mod.compute(adj).reset_index(drop=True)
    feats = pd.concat([feats, f[[c for c in f.columns if c.startswith("c")]].reset_index(drop=True)], axis=1); print(m, "done", flush=True)
F = fills.merge(feats, on=["ticker", "trade_date"], how="left").drop(columns=["ticker", "trade_date"])
F = F.loc[:, F.notna().mean() >= 0.8]; F = F.loc[:, F.std(skipna=True) > 0]; F = F.dropna()
print("feature rows at fills", len(F), "features", F.shape[1])
C = F.corr(method="spearman").values; names = list(F.columns); N, T = C.shape[0], len(F)
dist = np.sqrt(0.5 * np.clip(1 - C, 0, 2)); np.fill_diagonal(dist, 0)
Z = linkage(squareform(dist, checks=False), method="ward"); order = leaves_list(Z)
best_k, best_s = 2, -1
for k in range(2, 16):
    lab = fcluster(Z, k, criterion="maxclust")
    # silhouette on the distance matrix
    s_vals = []
    for i in range(N):
        same = lab == lab[i]; a = dist[i, same & (np.arange(N) != i)].mean() if same.sum() > 1 else 0
        b = min(dist[i, lab == c].mean() for c in set(lab) if c != lab[i]); s_vals.append((b - a) / max(a, b) if max(a, b) > 0 else 0)
    s = np.mean(s_vals)
    if s > best_s: best_k, best_s = k, s
labels = fcluster(Z, best_k, criterion="maxclust")
# Marcenko-Pastur (MLAM ch.2): fit sigma^2, lambda_plus, constant residual eigenvalue, detone the first eigenvector
eVal, eVec = np.linalg.eigh(C); idx = eVal.argsort()[::-1]; eVal, eVec = eVal[idx], eVec[:, idx]; q = T / N
def mp_pdf(var, q, pts=500):
    lo, hi = var * (1 - (1. / q) ** .5) ** 2, var * (1 + (1. / q) ** .5) ** 2; x = np.linspace(lo, hi, pts)
    return x, q / (2 * np.pi * var * x) * np.sqrt(np.maximum((hi - x) * (x - lo), 0))
kde = gaussian_kde(eVal, bw_method=0.25); best = (1e9, 1.0)
for var in np.linspace(0.05, 1.0, 96):
    x, pdf = mp_pdf(var, q); err = ((pdf - kde(x)) ** 2).sum()
    if err < best[0]: best = (err, var)
var_fit = best[1]; lam_plus = var_fit * (1 + (1. / q) ** .5) ** 2; n_signal = int((eVal > lam_plus).sum())
eVal_d = eVal.copy(); eVal_d[n_signal:] = eVal[n_signal:].mean() if n_signal < N else eVal_d[n_signal:]
C1 = eVec @ np.diag(eVal_d) @ eVec.T; d1 = np.sqrt(np.diag(C1)); C1 = C1 / np.outer(d1, d1)
C2 = C1 - np.outer(eVec[:, 0], eVec[:, 0]) * eVal_d[0]; d2 = np.sqrt(np.diag(C2)); C2 = C2 / np.outer(d2, d2)
ordn = [names[i] for i in order]
mat = lambda M: [[round(float(M[i, j]), 2) for j in order] for i in order]
out["fcorr"] = {"names": ordn, "cluster": [int(labels[i]) for i in order], "k": int(best_k), "silhouette": round(float(best_s), 3), "n_rows": int(T), "n_feat": int(N),
                "raw": mat(C), "denoised": mat(C1), "detoned": mat(C2), "eig": [round(float(v), 3) for v in eVal], "lam_plus": round(float(lam_plus), 3), "var_fit": round(float(var_fit), 3), "n_signal": n_signal,
                "cond_raw": round(float(eVal[0] / max(eVal[-1], 1e-12)), 1), "cond_denoised": round(float(eVal_d[0] / eVal_d[-1]), 1)}
print(f"corr: {N} features, {T} rows, clusters {best_k} (silhouette {best_s:.3f}), MP sigma^2 {var_fit:.3f}, lambda+ {lam_plus:.3f}, signal eigenvalues {n_signal}")

# ---- 2. S9 A1 importance vs null (recorded) ----
a1 = json.loads((ROOT / "research/S9-fire-feature-importance/out/s9_A1_train.json").read_text())
out["s9"] = {"clusters": [{"c": k, "mean": round(v["mean"], 5), "sd": round(v["sd"], 5), "share_pos": v["share_pos"], "p": round(a1["h1"]["clusters"][k]["p"], 3), "n_feat": len(a1["clusters"][k])} for k, v in a1["mda"].items()],
             "null": {k: round(v, 5) for k, v in a1["null"]["max_mda_quantiles"].items()}, "label": a1["label"], "n_rows": a1["n_rows"]}
a2p = ROOT / "research/S9-fire-feature-importance/out/s9_A2_train.json"
if a2p.exists():
    a2 = json.loads(a2p.read_text()); out["s9_a2"] = {"clusters": [{"c": k, "mean": round(v["mean"], 5), "share_pos": v["share_pos"], "p": round(a2["h1"]["clusters"][k]["p"], 3)} for k, v in a2["mda"].items()], "null": {k: round(v, 5) for k, v in a2["null"]["max_mda_quantiles"].items()}, "label": a2["label"]}

# ---- 3. S10 surface (recorded) ----
s10 = pd.read_csv(ROOT / "research/S10-squeeze-settings-plateau/out/s10_surface_train.csv")
out["s10"] = {"cells": [{"L": int(r.L), "nbb": float(r.n_bb), "k": float(r.k_out), "a": round(float(r.score_a), 4), "smooth": round(float(r.smooth_a), 4), "n": int(r.n_fires), "dir": round(float(r.dir_p_target), 3), "ci_m": r.a_ci_month} for r in s10.itertuples()],
              "taught": {"L": 21, "nbb": 2.0, "k": 2.0}}

# ---- 4. S1b-v2 recorded event outcomes: distribution of the adjusted 10-day return, MFE/MAE (train, F1 with lockout) ----
from s1b2_fire import lockout
e = pd.read_parquet(ROOT / "lake/s1_panel_v1/s1b2_events.parquet", columns=["ticker", "trade_date", "fire", "in_universe", "ern_excl", "dir", "ret10", "umed10", "mfe_up", "mae_up", "tb", "atr14", "open"]); e["trade_date"] = pd.to_datetime(e.trade_date)
e = e.sort_values(["ticker", "trade_date"]).reset_index(drop=True)
f1 = e.fire & e.in_universe & ~e.ern_excl & (e.dir != 0) & (e.trade_date >= "2016-07-01") & (e.trade_date <= "2021-12-31")
lk = lockout(e, f1); tr = e[lk & f1].copy(); tr["adj10"] = (tr.ret10 - tr.umed10) * tr.dir * 1e4   # bp, in the fire's direction
tr = tr.dropna(subset=["adj10"]); hist, edges = np.histogram(tr.adj10.clip(-1500, 1500), bins=60)
res = pd.read_csv(ROOT / "research/S1b-v2-squeeze-fire-taught/s1b2_results_train.csv"); r1 = res[(res.arm == "F1") & (res.side == "all")].iloc[0]
rng = np.random.default_rng(7); sub = tr.sample(min(4000, len(tr)), random_state=7)
mfe = np.where(sub.dir > 0, sub.mfe_up, np.nan); mae = np.where(sub.dir > 0, sub.mae_up, np.nan)   # the table's MFE/MAE columns are bull-side; use bull events for the scatter
sel = ~np.isnan(mfe)
out["s1b2"] = {"n": int(len(tr)), "hist": [int(h) for h in hist], "edges": [round(float(x), 0) for x in edges], "median_bp": round(float(tr.adj10.median()), 1),
               "ci": {"day": r1.adj10_ci_day, "week": r1.adj10_ci_week, "month": r1.adj10_ci_month, "iid": r1.adj10_ci_bp}, "p_target": round(float(r1.tb_up), 3), "p_stop": round(float(r1.tb_dn), 3),
               "mfe_mae": [[round(float(a), 2), round(float(b), 2)] for a, b in zip(mfe[sel][:2500], mae[sel][:2500])], "note": "train F1 with the 20-bar lockout; adjusted 10-day return in the fire's direction, bp, clipped at ±1500 for the histogram; MFE/MAE in ATR14 units for bull fires (the recorded columns are bull-side)"}
print("s1b2 rows", len(tr), "median bp", tr.adj10.median())

# ---- 5. stationarity diagnostics (Chan ch.2; Tsay ch.2): rolling ADF lambda / half-life of (close - EMA21) and Hurst of log price, 252-day windows ----
def adf_lambda(y):
    y = np.asarray(y, float); dy = np.diff(y); x = y[:-1]; X = np.column_stack([x, np.ones_like(x)]); b = np.linalg.lstsq(X, dy, rcond=None)[0]; return b[0]
def hurst(logp):
    lags = [2, 4, 8, 16, 32]; tau = [np.sqrt(np.mean(np.diff(logp, n=l) ** 2)) for l in lags]; return np.polyfit(np.log(lags), np.log(tau), 1)[0]
def acf(x, m):
    x = np.asarray(x, float); x = x - x.mean(); den = (x ** 2).sum(); return [float((x[:-k] * x[k:]).sum() / den) for k in range(1, m + 1)]
stat = {}
for tk in ["SPY", "QQQ", "IWM", "AAPL", "NVDA", "TSLA"]:
    g = adj[adj.ticker == tk].sort_values("trade_date").reset_index(drop=True); c = g.close; dev = c - c.ewm(span=21, adjust=False).mean(); lp = np.log(c)
    W = 252; dates, hl, hu = [], [], []
    for i in range(W, len(g), 5):
        lam = adf_lambda(dev.values[i - W:i]); dates.append(g.trade_date.iloc[i].strftime("%Y-%m-%d")); hl.append(R(-np.log(2) / lam if lam < 0 else np.nan, 1)); hu.append(R(hurst(lp.values[i - W:i]), 3))
    r = np.log(c).diff().dropna().values[-1260:]
    stat[tk] = {"dates": dates, "half_life": hl, "hurst": hu, "acf_r": [round(v, 3) for v in acf(r, 20)], "acf_r2": [round(v, 3) for v in acf(r ** 2, 20)], "n_acf": int(len(r)), "lb_band": round(float(1.96 / np.sqrt(len(r))), 3)}
out["stat"] = stat; print("stationarity done")
out["meta"] = {"built": pd.Timestamp.today().strftime("%Y-%m-%d"), "code_sha": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()[:16]}
js = json.dumps(out, separators=(",", ":")); (ROOT / "docs/dashboard/signal_data.js").write_text("const SIG = " + js + ";\n"); print("signal json bytes", len(js))
# ---- inject into the ledger page ----
H = ROOT / "docs/dashboard/quant-brain-ledger.html"; h = H.read_text(); section = (ROOT / "docs/dashboard/signal_section.html").read_text(); sjs = (ROOT / "docs/dashboard/signal_section.js").read_text()
if '<!-- SIGNAL -->' in h:
    a = h.index('<!-- SIGNAL -->'); b = h.index('<!-- EVIDENCE LEDGER -->'); h = h[:a] + h[b:]
    a = h.index('<script id="signal-data">'); b = h.index('</script>', h.index('<script id="signal-js">')) + len('</script>\n'); h = h[:a] + h[b:]
h = h.replace('<!-- EVIDENCE LEDGER -->', '<!-- SIGNAL -->\n' + section + '\n<!-- EVIDENCE LEDGER -->')
h = h.rstrip() + '\n<script id="signal-data">const SIG = ' + js + ';</script>\n<script id="signal-js">\n' + sjs + '\n</script>\n'
if '<a href="#signal">Signal tools</a>' not in h: h = h.replace('<a href="#macro">Macro</a>', '<a href="#macro">Macro</a><a href="#signal">Signal tools</a>', 1)
H.write_text(h); print("ledger bytes", H.stat().st_size)
