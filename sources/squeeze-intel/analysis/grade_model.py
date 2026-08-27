"""Reverse-engineer the Squeeze Intel grade / score from picks.csv.

Outputs (stdout + ./grade_model_out.md):
  (a) univariate: mean of each feature by grade + Spearman rho with score
  (b) models: OLS on score, within-ticker first-difference OLS, proportional-odds
      ordinal logit on grade, depth-3 decision tree on grade
  (c) hypothesis tests
"""
import os
import warnings

import numpy as np
import pandas as pd
from scipy import stats, optimize
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.model_selection import cross_val_score, GroupKFold

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    OUT.append(s)


def md_table(df, floatfmt="{:.2f}"):
    df = df.copy()
    cols = list(df.columns)
    lines = ["| " + " | ".join([df.index.name or ""] + [str(c) for c in cols]) + " |",
             "|" + "---|" * (len(cols) + 1)]
    for idx, r in df.iterrows():
        vals = []
        for v in r.values:
            if isinstance(v, (float, np.floating)):
                vals.append("" if np.isnan(v) else floatfmt.format(v))
            else:
                vals.append(str(v))
        lines.append("| " + " | ".join([str(idx)] + vals) + " |")
    return "\n".join(lines)


df = pd.read_csv(os.path.join(HERE, "picks.csv"))
s = df[df.source == "scanner"].copy()
s["grade_c"] = s.grade.replace({"A+": "A", "D": "C/D/F", "F": "C/D/F", "C": "C/D/F"})
GRADE_ORDER = ["A", "B+", "B", "C/D/F"]
s["grade_ord"] = s.grade_c.map({g: i for i, g in enumerate(GRADE_ORDER[::-1])})  # higher = better
s["log_pc_vol"] = np.log(s.pc_vol.clip(lower=0.01))
s["log_cp_oi"] = np.log(s.cp_oi.clip(lower=0.01))
s["er_lt14"] = (s.er_days < 14).astype(int)
s["flow_BULL"] = (s.flow == "BULL").astype(int)
s["flow_MIXED"] = (s.flow == "MIXED").astype(int)
s["gex_up"] = (s.gex_dir == "up").astype(int)
s["gex_down"] = (s.gex_dir == "down").astype(int)
s["iv_hv_gt13"] = (s.iv_hv > 1.3).astype(int)
s["iv_hv_missing"] = s.iv_hv.isna().astype(int)
s["skew_missing"] = s["skew"].isna().astype(int)
s["weekly"] = s.weekly_options.astype(int)
s["spot_above_gflip"] = s.spot_above_gflip.map({True: 1.0, False: 0.0, "True": 1.0, "False": 0.0})
s["abs_cwall_dist"] = s.cwall_dist_mv.abs()
s["abs_gflip_dist"] = s.gflip_dist_mv.abs()
s["net_gex_neg"] = 1 - s.net_gex_pos
s["net_gex_log"] = np.sign(s.net_gex) * np.log1p(s.net_gex.abs())
s["sqz_d_state_sum"] = s[["sqz_d_state_low", "sqz_d_state_med", "sqz_d_state_high"]].sum(axis=1)
s["sqz_m_state_sum"] = s[["sqz_m_state_low", "sqz_m_state_med", "sqz_m_state_high"]].sum(axis=1)
s["sqz_d_bars_low_abs"] = s.sqz_d_bars_low.abs()

clean = s[s.er_lt14 == 0].copy()          # no earnings override
first = s.sort_values("scan_date").drop_duplicates("ticker")  # one row per ticker

say(f"# Grade/score model output\n")
say(f"scanner rows n={len(s)}, unique tickers={s.ticker.nunique()}, rows with er_days<14: {int(s.er_lt14.sum())}, clean n={len(clean)}, first-appearance n={len(first)}\n")

# ---------------------------------------------------------------- (a) univariate
feats = ["compress", "iv_hv", "atm_iv", "skew", "net_gex_pos", "net_gex_log", "gex_up", "gex_down",
         "spot_above_gflip", "gflip_dist_mv", "cwall_dist_mv", "pwall_dist_mv",
         "pc_vol", "log_pc_vol", "cp_oi", "log_cp_oi", "short_float", "pct_52w_range", "er_days",
         "sqz_d_compression", "sqz_w_compression", "sqz_m_compression", "sum_compression", "n_tf_on",
         "sqz_d_bars_low_abs", "sqz_d_state_sum", "sqz_m_state_sum",
         "flow_BULL", "flow_MIXED", "weekly", "exp_mv_pct", "market_cap"]
rows = []
for f in feats:
    x = s[f].astype(float)
    m = s.groupby("grade_c")[f].mean().reindex(GRADE_ORDER)
    ok = x.notna()
    rho, p = stats.spearmanr(x[ok], s.score[ok])
    okc = clean[f].notna()
    rho_c, p_c = stats.spearmanr(clean[f][okc].astype(float), clean.score[okc])
    okf = first[f].notna()
    rho_f, p_f = stats.spearmanr(first[f][okf].astype(float), first.score[okf])
    rows.append(dict(feature=f, n=int(ok.sum()), **{f"mean_{g}": m[g] for g in GRADE_ORDER},
                     rho_all=rho, p_all=p, rho_clean=rho_c, p_clean=p_c, rho_first=rho_f, p_first=p_f))
uni = pd.DataFrame(rows).set_index("feature")
say("## (a) Univariate: mean by grade, Spearman rho with score (all / er_days>=14 'clean' / first appearance per ticker)\n")
say(md_table(uni, "{:.3g}"))
uni.to_csv(os.path.join(HERE, "univariate.csv"))

say("\nGrade x score band (scanner rows):")
say(md_table(pd.crosstab(s.grade, s.score).astype(int), "{:.0f}"))
say("\nGrade x er_days<14:")
say(md_table(pd.crosstab(s.grade, s.er_lt14).astype(int), "{:.0f}"))
say("\nMean score by categorical:")
for c in ["flow", "gex_dir", "net_gex_pos", "weekly_options", "sqz_m_compression", "sqz_w_compression", "n_tf_on"]:
    t = s.groupby(c).score.agg(["mean", "median", "count"])
    say(f"\n{c}:"); say(md_table(t))
    tc = clean.groupby(c).score.agg(["mean", "median", "count"])
    say(f"{c} (clean):"); say(md_table(tc))

# ---------------------------------------------------------------- (b) models
def ols(X, y, names):
    X = np.column_stack([np.ones(len(X)), X])
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    resid = y - X @ beta
    n, k = X.shape
    sigma2 = resid @ resid / (n - k)
    cov = sigma2 * np.linalg.pinv(X.T @ X)
    se = np.sqrt(np.diag(cov))
    t = beta / se
    p = 2 * (1 - stats.t.cdf(np.abs(t), n - k))
    r2 = 1 - resid @ resid / ((y - y.mean()) @ (y - y.mean()))
    adj = 1 - (1 - r2) * (n - 1) / (n - k)
    tab = pd.DataFrame(dict(coef=beta, se=se, t=t, p=p), index=["const"] + names)
    return tab, r2, adj, resid


def prep(d, names):
    X = d[names].astype(float).copy()
    for c in names:
        if X[c].isna().any():
            X[c] = X[c].fillna(d[c].median())
    return X.values


MODEL_FEATS = ["compress", "iv_hv", "iv_hv_missing", "skew", "skew_missing", "net_gex_neg", "gex_up",
               "log_pc_vol", "log_cp_oi", "short_float", "pct_52w_range", "er_lt14", "flow_BULL", "flow_MIXED",
               "weekly", "sqz_m_compression", "sqz_w_compression", "abs_cwall_dist", "spot_above_gflip"]
X = prep(s, MODEL_FEATS); y = s.score.values.astype(float)
tab, r2, adj, resid = ols(X, y, MODEL_FEATS)
say(f"\n## (b1) OLS on score, all scanner rows n={len(s)}: R2={r2:.3f}, adjR2={adj:.3f}, resid sd={resid.std():.2f}")
say(md_table(tab, "{:.3f}"))

CLEAN_FEATS = [f for f in MODEL_FEATS if f != "er_lt14"]
Xc = prep(clean, CLEAN_FEATS); yc = clean.score.values.astype(float)
tabc, r2c, adjc, residc = ols(Xc, yc, CLEAN_FEATS)
say(f"\n## (b2) OLS on score, clean rows (er_days>=14) n={len(clean)}: R2={r2c:.3f}, adjR2={adjc:.3f}, resid sd={residc.std():.2f}")
say(md_table(tabc, "{:.3f}"))

# grouped CV R2 for the clean OLS (group = ticker) to show out-of-sample explanatory power
from sklearn.linear_model import LinearRegression, Ridge
gkf = GroupKFold(n_splits=5)
cv = cross_val_score(Ridge(alpha=1.0), Xc, yc, cv=gkf, groups=clean.ticker.values, scoring="r2")
say(f"\nGroupKFold(5, by ticker) out-of-sample R2 for ridge on clean rows: mean={cv.mean():.3f}, folds={np.round(cv, 2).tolist()}")

# within-ticker first differences (removes hidden per-ticker constants like RS)
DIFF_FEATS = ["compress", "iv_hv", "skew", "net_gex_neg", "gex_up", "log_pc_vol", "log_cp_oi", "short_float",
              "pct_52w_range", "er_lt14", "flow_BULL", "flow_MIXED", "sqz_m_compression", "abs_cwall_dist", "spot_above_gflip"]
ss = s.sort_values(["ticker", "scan_date"])
d_rows = []
for t, g in ss.groupby("ticker"):
    if len(g) < 2:
        continue
    gg = g[["score"] + DIFF_FEATS].astype(float)
    dd = gg.diff().dropna(subset=["score"])
    dd["ticker"] = t
    d_rows.append(dd)
D = pd.concat(d_rows)
D = D.fillna(0.0)  # a feature that is NaN on either night contributes no change
Xd = D[DIFF_FEATS].values; yd = D.score.values
tabd, r2d, adjd, residd = ols(Xd, yd, DIFF_FEATS)
say(f"\n## (b3) Within-ticker first-difference OLS (dScore on dFeatures), n pairs={len(D)}: R2={r2d:.3f}, adjR2={adjd:.3f}")
say(md_table(tabd, "{:.3f}"))
say(f"share of consecutive-night pairs with score change: {(D.score != 0).mean():.2f}; mean |dScore| = {D.score.abs().mean():.2f}")


# proportional-odds ordinal logit (grade_ord 0..3, higher better)
def fit_ordinal(X, y, names):
    X = (X - X.mean(0)) / (X.std(0) + 1e-9)
    K = int(y.max()) + 1
    n, p = X.shape

    def unpack(th):
        beta = th[:p]
        cuts = np.cumsum(np.r_[th[p], np.exp(th[p + 1:])])  # increasing thresholds
        return beta, cuts

    def nll(th):
        beta, cuts = unpack(th)
        eta = X @ beta
        c = np.r_[-np.inf, cuts, np.inf]
        pr = stats.logistic.cdf(c[y + 1] - eta) - stats.logistic.cdf(c[y] - eta)
        return -np.sum(np.log(np.clip(pr, 1e-12, None))) + 0.01 * beta @ beta

    th0 = np.r_[np.zeros(p), -1.0, np.zeros(K - 2)]
    res = optimize.minimize(nll, th0, method="BFGS")
    beta, cuts = unpack(res.x)
    # approximate SE from inverse Hessian
    try:
        se = np.sqrt(np.diag(res.hess_inv))[:p]
    except Exception:
        se = np.full(p, np.nan)
    tab = pd.DataFrame(dict(coef_std=beta, se=se, z=beta / se), index=names)
    # in-sample accuracy
    eta = X @ beta
    c = np.r_[-np.inf, cuts, np.inf]
    P = np.column_stack([stats.logistic.cdf(c[k + 1] - eta) - stats.logistic.cdf(c[k] - eta) for k in range(K)])
    acc = (P.argmax(1) == y).mean()
    return tab, cuts, acc


ORD_FEATS = ["compress", "iv_hv", "skew", "net_gex_neg", "log_pc_vol", "log_cp_oi", "pct_52w_range", "er_lt14",
             "flow_BULL", "sqz_m_compression", "abs_cwall_dist"]
Xo = prep(s, ORD_FEATS); yo = s.grade_ord.values.astype(int)
tabo, cuts, acc = fit_ordinal(Xo, yo, ORD_FEATS)
say(f"\n## (b4) Proportional-odds ordinal logit on grade (C/D/F < B < B+ < A), standardized features, n={len(s)}; in-sample acc={acc:.2f}")
say(md_table(tabo, "{:.2f}"))

# decision tree
TREE_FEATS = ["compress", "iv_hv", "skew", "net_gex", "pc_vol", "cp_oi", "short_float", "pct_52w_range", "er_days",
              "flow_BULL", "flow_MIXED", "weekly", "sqz_m_compression", "sqz_w_compression", "abs_cwall_dist", "spot_above_gflip", "atm_iv"]
Xt = prep(s, TREE_FEATS)
tree = DecisionTreeClassifier(max_depth=3, min_samples_leaf=8, random_state=0).fit(Xt, s.grade_c)
say(f"\n## (b5) Depth-3 decision tree on grade (min_samples_leaf=8), n={len(s)}; in-sample acc={tree.score(Xt, s.grade_c):.2f}")
cvt = cross_val_score(DecisionTreeClassifier(max_depth=3, min_samples_leaf=8, random_state=0), Xt, s.grade_c,
                      cv=GroupKFold(5), groups=s.ticker.values)
say(f"GroupKFold(5 by ticker) accuracy: mean={cvt.mean():.2f}, folds={np.round(cvt, 2).tolist()}; majority-class baseline={s.grade_c.value_counts(normalize=True).max():.2f}")
say("```\n" + export_text(tree, feature_names=TREE_FEATS, show_weights=True) + "```")
imp = pd.Series(tree.feature_importances_, index=TREE_FEATS).sort_values(ascending=False)
say("Tree feature importances: " + ", ".join(f"{k}={v:.2f}" for k, v in imp[imp > 0].items()))

# ---------------------------------------------------------------- (c) hypotheses
say("\n## (c) Hypothesis tests\n")


def mw(a, b, label):
    a = pd.Series(a).dropna(); b = pd.Series(b).dropna()
    if len(a) < 2 or len(b) < 2:
        say(f"- {label}: insufficient n ({len(a)} vs {len(b)})"); return
    u, p = stats.mannwhitneyu(a, b, alternative="two-sided")
    say(f"- {label}: mean {a.mean():.2f} (n={len(a)}) vs {b.mean():.2f} (n={len(b)}), median {a.median():.1f} vs {b.median():.1f}, Mann-Whitney p={p:.3g}")


# H1 er_days < 14 -> C
ct = pd.crosstab(s.er_lt14, s.grade)
say("H1 er_days<14 -> C. Crosstab (rows er_lt14):"); say(md_table(ct.astype(int), "{:.0f}"))
n_lt = int(s.er_lt14.sum()); n_lt_cdf = int(((s.er_lt14 == 1) & s.grade_c.eq("C/D/F")).sum())
n_ge = int((s.er_lt14 == 0).sum()); n_ge_cdf = int(((s.er_lt14 == 0) & s.grade_c.eq("C/D/F")).sum())
le2 = s[s.er_days <= 2]; mid = s[s.er_days.between(3, 13)]
say(f"  {n_lt_cdf}/{n_lt} rows with er_days<14 are C/D/F; {n_ge_cdf}/{n_ge} rows with er_days>=14 are C/D/F "
    f"({', '.join(f'{r.ticker} {r.scan_date} {r.grade} {r.score:.0f}' for r in s[(s.er_lt14==0)&s.grade_c.eq('C/D/F')].itertuples())}). "
    f"er_days<=2 -> F: {int((le2.grade=='F').sum())}/{len(le2)}. er_days 3-13: " + ", ".join(f"{g}={n}" for g, n in mid.grade.value_counts().items()) + f" (mean score {mid.score.mean():.1f}).")
for lab, d in [("Jul 1.0.0", s[s.scan_date < "2026-08-01"]), ("Aug 1.1.0+", s[s.scan_date >= "2026-08-01"])]:
    m = d[d.er_days.between(3, 13)]
    say(f"  {lab}: er_days 3-13 rows n={len(m)}: " + ", ".join(f"{g}={n}" for g, n in m.grade.value_counts().items()) + (f"; er_days range present {int(m.er_days.min())}-{int(m.er_days.max())}" if len(m) else "") + f"; min er_days among A/B+ = {d[d.grade.isin(['A','A+','B+'])].er_days.min():.0f}.")
say(f"  F rows keep a numeric score (range {s[s.grade=='F'].score.min():.0f}..{s[s.grade=='F'].score.max():.0f}); the letter is overridden. C/D rows all score<=0, i.e. C is a real score band (<=0), reached with or without earnings (SBCF).")
# H2 iv_hv > 1.3 penalized
mw(s[s.iv_hv > 1.3].score, s[s.iv_hv <= 1.3].score, "H2 iv_hv>1.3 vs <=1.3, all rows")
mw(clean[clean.iv_hv > 1.3].score, clean[clean.iv_hv <= 1.3].score, "H2 iv_hv>1.3 vs <=1.3, clean rows (er_days>=14)")
mw(clean[clean.iv_hv > 1.15].score, clean[clean.iv_hv <= 1.15].score, "H2b iv_hv>1.15 vs <=1.15, clean rows")
mw(clean[clean.iv_hv < 0.9].score, clean[clean.iv_hv.between(0.9, 1.15)].score, "H2c iv_hv<0.9 vs 0.9-1.15, clean rows (is cheap IV rewarded?)")
say(f"  iv_hv buckets, clean rows mean score: " + ", ".join(f"{k}: {v:.2f} (n={n})" for k, v, n in clean.groupby(pd.cut(clean.iv_hv, [0, 0.9, 1.0, 1.15, 1.3, 3])).score.agg(["mean", "count"]).reset_index().itertuples(index=False, name=None)))
# H3 deeper compress rewarded
for lab, d in [("all", s), ("clean", clean), ("first-appearance", first)]:
    ok = d.compress.notna()
    rho, p = stats.spearmanr(d.compress[ok], d.score[ok])
    say(f"- H3 compress vs score ({lab}, n={int(ok.sum())}): Spearman rho={rho:.3f}, p={p:.3g} (negative rho = deeper coil -> higher score)")
mw(clean[clean.compress < 0.8].score, clean[clean.compress >= 0.8].score, "H3b compress<0.8 vs >=0.8, clean rows")
mw(clean[clean.compress < 0.9].score, clean[clean.compress >= 1.0].score, "H3c compress<0.9 vs >=1.0, clean rows")
# H4 BULL flow rewarded
mw(s[s.flow == "BULL"].score, s[s.flow != "BULL"].score, "H4 flow BULL vs not, all rows")
mw(clean[clean.flow == "BULL"].score, clean[clean.flow != "BULL"].score, "H4 flow BULL vs not, clean rows")
mw(clean[clean.flow == "MIXED"].score, clean[clean.flow == "QUIET"].score, "H4b flow MIXED vs QUIET, clean rows")
# H5 negative net_gex penalized
mw(s[s.net_gex < 0].score, s[s.net_gex >= 0].score, "H5 net_gex<0 vs >=0, all rows")
mw(clean[clean.net_gex < 0].score, clean[clean.net_gex >= 0].score, "H5 net_gex<0 vs >=0, clean rows")
say(f"  net_gex<0 rows (clean): " + "; ".join(f"{r.ticker} {r.scan_date} {r.grade} {r.score:.0f}" for r in clean[clean.net_gex < 0].itertuples()))
# extra: pc_vol
mw(clean[clean.pc_vol > 1.0].score, clean[clean.pc_vol <= 1.0].score, "X1 pc_vol>1 vs <=1, clean rows")
mw(clean[clean.pc_vol > 1.5].score, clean[clean.pc_vol <= 0.5].score, "X1b pc_vol>1.5 vs <=0.5, clean rows")
mw(clean[clean["skew"] > 5].score, clean[clean["skew"] <= 5].score, "X2 skew>5 vs <=5, clean rows")
mw(clean[clean["skew"] < 0].score, clean[clean["skew"] >= 0].score, "X2b skew<0 vs >=0, clean rows")
mw(clean[clean.iv_hv.isna()].score, clean[clean.iv_hv.notna()].score, "X3 iv_hv missing vs present, clean rows")
mw(clean[clean.weekly == 1].score, clean[clean.weekly == 0].score, "X4 weekly options vs not, clean rows")
mw(clean[clean.pct_52w_range > 95].score, clean[clean.pct_52w_range <= 95].score, "X5 pct_52w_range>95 vs <=95, clean rows")
mw(clean[clean.cp_oi > 3].score, clean[clean.cp_oi <= 3].score, "X6 cp_oi>3 vs <=3, clean rows")
mw(clean[clean.spot_above_gflip == True].score, clean[clean.spot_above_gflip == False].score, "X7 spot above gamma_flip vs below, clean rows (gamma_flip present)")


# ---------------------------------------------------------------- comparison: August-only (16 issues) vs all issues
say("\n## (d) Compact model: 16-issue August run vs all issues\n")
CFEATS = ["log_pc_vol", "er_lt14", "compress", "iv_hv", "skew", "skew_missing", "net_gex_neg", "flow_BULL"]
comp_rows = []
for lab, d in [("Aug-only (16 issues)", s[s.scan_date >= "2026-08-01"]), ("All issues", s), ("Jul-only (1.0.0)", s[s.scan_date < "2026-08-01"])]:
    if len(d) < 30:
        continue
    Xk = prep(d, CFEATS); yk = d.score.values.astype(float)
    tk, r2k, adjk, rk = ols(Xk, yk, CFEATS)
    cvk = cross_val_score(Ridge(alpha=1.0), Xk, yk, cv=GroupKFold(5), groups=d.ticker.values, scoring="r2")
    dk = d[d.er_lt14 == 0]
    okp = dk.pc_vol.notna()
    rho_pc, p_pc = stats.spearmanr(dk.log_pc_vol[okp], dk.score[okp])
    Xc2 = prep(dk, [f for f in CFEATS if f != "er_lt14"]); yc2 = dk.score.values.astype(float)
    cvc = cross_val_score(Ridge(alpha=1.0), Xc2, yc2, cv=GroupKFold(5), groups=dk.ticker.values, scoring="r2")
    row = dict(subset=lab, n=len(d), tickers=d.ticker.nunique(), R2=r2k, cvR2=cvk.mean(), cvR2_clean=cvc.mean(), rho_pcvol_clean=rho_pc,
               er_rule=f"{int(((d.er_lt14==1)&d.grade_c.eq('C/D/F')).sum())}/{int(d.er_lt14.sum())} er<14 are C/D/F; {int(((d.er_lt14==0)&d.grade_c.eq('C/D/F')).sum())} C/D/F with er>=14")
    for f in CFEATS + ["const"]:
        row[f] = tk.loc[f, "coef"]
    comp_rows.append(row)
comp = pd.DataFrame(comp_rows).set_index("subset")
say(md_table(comp, "{:.2f}"))

open(os.path.join(HERE, "grade_model_out.md"), "w").write("\n".join(OUT) + "\n")
