# Grade/score model output

scanner rows n=274, unique tickers=117, rows with er_days<14: 65, clean n=209, first-appearance n=117

## (a) Univariate: mean by grade, Spearman rho with score (all / er_days>=14 'clean' / first appearance per ticker)

| feature | n | mean_A | mean_B+ | mean_B | mean_C/D/F | rho_all | p_all | rho_clean | p_clean | rho_first | p_first |
|---|---|---|---|---|---|---|---|---|---|---|---|
| compress | 269 | 0.933 | 0.955 | 0.992 | 0.957 | -0.0895 | 0.143 | -0.0266 | 0.706 | -0.201 | 0.0304 |
| iv_hv | 204 | 1.04 | 1.06 | 1.25 | 1.51 | -0.385 | 1.34e-08 | -0.114 | 0.162 | -0.273 | 0.00964 |
| atm_iv | 274 | 43.6 | 39.3 | 54.3 | 56 | -0.109 | 0.0704 | 0.07 | 0.314 | -0.0231 | 0.805 |
| skew | 247 | -3.72 | 7.56 | 15.6 | 21.3 | -0.335 | 6.59e-08 | -0.37 | 2.74e-07 | -0.396 | 2.88e-05 |
| net_gex_pos | 274 | 1 | 0.945 | 0.932 | 0.806 | 0.246 | 3.89e-05 | 0.28 | 3.92e-05 | 0.23 | 0.0127 |
| net_gex_log | 274 | 13.5 | 11.7 | 11.3 | 8.14 | 0.247 | 3.61e-05 | 0.284 | 3.03e-05 | 0.24 | 0.00905 |
| gex_up | 274 | 0.424 | 0.469 | 0.455 | 0.417 | 0.0161 | 0.79 | -0.0313 | 0.652 | -0.0771 | 0.409 |
| gex_down | 274 | 0.485 | 0.359 | 0.318 | 0.417 | 0.0465 | 0.444 | 0.0527 | 0.449 | 0.0604 | 0.518 |
| spot_above_gflip | 179 | 1 | 0.965 | 0.933 | 0.958 | 0.137 | 0.0677 | 0.218 | 0.0103 | 0.171 | 0.132 |
| gflip_dist_mv | 166 | 2.84 | 2.1 | 1.29 | 1.47 | 0.307 | 5.86e-05 | 0.285 | 0.00116 | 0.36 | 0.00188 |
| cwall_dist_mv | 219 | 0.554 | 0.577 | 0.571 | 0.573 | 0.037 | 0.586 | 0.00851 | 0.913 | 0.00625 | 0.953 |
| pwall_dist_mv | 219 | 1.54 | 1.44 | 1.01 | 0.827 | 0.215 | 0.00135 | 0.0224 | 0.775 | 0.241 | 0.0202 |
| pc_vol | 274 | 0.347 | 0.828 | 1.57 | 3.4 | -0.442 | 1.61e-14 | -0.483 | 1.28e-13 | -0.443 | 5.85e-07 |
| log_pc_vol | 274 | -1.44 | -0.914 | -0.297 | 0.0906 | -0.442 | 1.61e-14 | -0.483 | 1.28e-13 | -0.443 | 5.85e-07 |
| cp_oi | 272 | 19.8 | 17.4 | 5.63 | 7 | 0.185 | 0.00214 | 0.232 | 0.000733 | 0.13 | 0.164 |
| log_cp_oi | 272 | 1.64 | 1.48 | 1.17 | 1.22 | 0.185 | 0.00214 | 0.232 | 0.000733 | 0.13 | 0.164 |
| short_float | 274 | 7.02 | 6.34 | 8.93 | 6.11 | -0.0055 | 0.928 | -0.0193 | 0.782 | 0.0693 | 0.458 |
| pct_52w_range | 274 | 93.7 | 92.7 | 94 | 92.5 | 0.0501 | 0.409 | 0.0552 | 0.427 | 0.104 | 0.265 |
| er_days | 274 | 78 | 74.1 | 34.4 | 8.14 | 0.518 | 3.54e-20 | 0.0994 | 0.152 | 0.597 | 1.19e-12 |
| sqz_d_compression | 274 | 2 | 2 | 2 | 2 |  |  |  |  |  |  |
| sqz_w_compression | 274 | 0.0758 | 0.125 | 0.0455 | 0.111 | -0.0305 | 0.615 | -0.115 | 0.0977 | -0.00829 | 0.929 |
| sqz_m_compression | 274 | 0.515 | 0.719 | 0.568 | 0.611 | -0.0651 | 0.283 | -0.121 | 0.0801 | -0.124 | 0.182 |
| sum_compression | 274 | 2.59 | 2.84 | 2.61 | 2.72 | -0.0493 | 0.417 | -0.137 | 0.0476 | -0.0864 | 0.354 |
| n_tf_on | 274 | 1.44 | 1.59 | 1.48 | 1.67 | -0.0903 | 0.136 | -0.151 | 0.0291 | -0.152 | 0.101 |
| sqz_d_bars_low_abs | 274 | 12.6 | 11 | 9.45 | 10 | 0.17 | 0.00468 | 0.0942 | 0.175 | 0.0841 | 0.367 |
| sqz_d_state_sum | 274 | 2.61 | 2.47 | 2.32 | 2.56 | 0.033 | 0.587 | -0.00921 | 0.895 | 0.0757 | 0.417 |
| sqz_m_state_sum | 274 | 1.97 | 2.23 | 1.75 | 1.39 | 0.0882 | 0.145 | -0.0644 | 0.354 | 0.0344 | 0.713 |
| flow_BULL | 274 | 0.212 | 0.0625 | 0.0227 | 0.0833 | 0.216 | 0.00032 | 0.28 | 3.97e-05 | 0.261 | 0.00447 |
| flow_MIXED | 274 | 0.197 | 0.227 | 0.182 | 0.417 | -0.0879 | 0.147 | 0.0257 | 0.712 | -0.0748 | 0.423 |
| weekly | 274 | 0.288 | 0.227 | 0.273 | 0.278 | 0.0385 | 0.526 | 0.158 | 0.0227 | 0.0441 | 0.637 |
| exp_mv_pct | 219 | 11.1 | 10.5 | 15.5 | 16.2 | -0.214 | 0.00148 | -0.00938 | 0.905 | -0.193 | 0.0634 |
| market_cap | 274 | 5.66e+10 | 5.12e+10 | 5.14e+10 | 4.98e+10 | 0.0538 | 0.375 | 0.103 | 0.139 | 0.0353 | 0.705 |

Grade x score band (scanner rows):
| grade | -4.0 | -3.0 | -2.0 | -1.0 | 0.0 | 1.0 | 2.0 | 3.0 | 4.0 | 5.0 | 6.0 | 7.0 | 8.0 | 9.0 | 10.0 | 11.0 | 12.0 | 14.0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 38 | 18 | 8 | 1 | 0 |
| A+ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| B | 0 | 0 | 0 | 0 | 0 | 7 | 3 | 12 | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| B+ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 29 | 27 | 31 | 41 | 0 | 0 | 0 | 0 | 0 |
| C | 0 | 0 | 5 | 5 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| D | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| F | 0 | 1 | 2 | 1 | 0 | 2 | 1 | 7 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |

Grade x er_days<14:
| grade | 0 | 1 |
|---|---|---|
| A | 64 | 1 |
| A+ | 1 | 0 |
| B | 19 | 25 |
| B+ | 123 | 5 |
| C | 2 | 14 |
| D | 0 | 3 |
| F | 0 | 17 |

Mean score by categorical:

flow:
| flow | mean | median | count |
|---|---|---|---|
| BULL | 8.19 | 9.00 | 26.00 |
| MIXED | 5.31 | 6.00 | 65.00 |
| QUIET | 5.89 | 6.00 | 183.00 |
flow (clean):
| flow | mean | median | count |
|---|---|---|---|
| BULL | 9.44 | 10.00 | 18.00 |
| MIXED | 7.35 | 8.00 | 43.00 |
| QUIET | 6.93 | 7.00 | 148.00 |

gex_dir:
| gex_dir | mean | median | count |
|---|---|---|---|
| atm | 5.55 | 6.00 | 44.00 |
| down | 6.02 | 7.00 | 107.00 |
| up | 6.07 | 7.00 | 123.00 |
gex_dir (clean):
| gex_dir | mean | median | count |
|---|---|---|---|
| atm | 7.17 | 7.00 | 29.00 |
| down | 7.41 | 7.50 | 86.00 |
| up | 7.09 | 8.00 | 94.00 |

net_gex_pos:
| net_gex_pos | mean | median | count |
|---|---|---|---|
| 0.0 | 2.18 | 4.00 | 17.00 |
| 1.0 | 6.22 | 7.00 | 257.00 |
net_gex_pos (clean):
| net_gex_pos | mean | median | count |
|---|---|---|---|
| 0.0 | 4.08 | 5.00 | 12.00 |
| 1.0 | 7.42 | 8.00 | 197.00 |

weekly_options:
| weekly_options | mean | median | count |
|---|---|---|---|
| False | 5.92 | 6.00 | 204.00 |
| True | 6.11 | 7.00 | 70.00 |
weekly_options (clean):
| weekly_options | mean | median | count |
|---|---|---|---|
| False | 7.06 | 7.00 | 160.00 |
| True | 7.80 | 8.00 | 49.00 |

sqz_m_compression:
| sqz_m_compression | mean | median | count |
|---|---|---|---|
| 0 | 6.20 | 7.00 | 147.00 |
| 1 | 5.34 | 6.00 | 85.00 |
| 2 | 6.53 | 7.00 | 38.00 |
| 3 | 5.50 | 6.00 | 4.00 |
sqz_m_compression (clean):
| sqz_m_compression | mean | median | count |
|---|---|---|---|
| 0 | 7.51 | 8.00 | 114.00 |
| 1 | 6.96 | 7.00 | 56.00 |
| 2 | 6.81 | 7.00 | 36.00 |
| 3 | 6.67 | 7.00 | 3.00 |

sqz_w_compression:
| sqz_w_compression | mean | median | count |
|---|---|---|---|
| 0 | 6.01 | 7.00 | 251.00 |
| 1 | 5.00 | 6.00 | 19.00 |
| 2 | 8.00 | 8.50 | 4.00 |
sqz_w_compression (clean):
| sqz_w_compression | mean | median | count |
|---|---|---|---|
| 0 | 7.36 | 8.00 | 188.00 |
| 1 | 5.65 | 6.00 | 17.00 |
| 2 | 8.00 | 8.50 | 4.00 |

n_tf_on:
| n_tf_on | mean | median | count |
|---|---|---|---|
| 1 | 6.15 | 7.00 | 131.00 |
| 2 | 5.93 | 6.50 | 136.00 |
| 3 | 3.14 | 6.00 | 7.00 |
n_tf_on (clean):
| n_tf_on | mean | median | count |
|---|---|---|---|
| 1 | 7.58 | 8.00 | 99.00 |
| 2 | 7.11 | 7.00 | 104.00 |
| 3 | 3.67 | 6.00 | 6.00 |

## (b1) OLS on score, all scanner rows n=274: R2=0.767, adjR2=0.750, resid sd=1.60
|  | coef | se | t | p |
|---|---|---|---|---|
| const | 7.847 | 2.577 | 3.046 | 0.003 |
| compress | -3.209 | 0.758 | -4.234 | 0.000 |
| iv_hv | -1.146 | 0.377 | -3.038 | 0.003 |
| iv_hv_missing | 0.078 | 0.296 | 0.263 | 0.793 |
| skew | -0.012 | 0.004 | -3.030 | 0.003 |
| skew_missing | -1.145 | 0.360 | -3.182 | 0.002 |
| net_gex_neg | -2.099 | 0.454 | -4.622 | 0.000 |
| gex_up | -0.100 | 0.208 | -0.480 | 0.632 |
| log_pc_vol | -0.770 | 0.092 | -8.386 | 0.000 |
| log_cp_oi | -0.107 | 0.118 | -0.903 | 0.367 |
| short_float | 0.009 | 0.022 | 0.408 | 0.684 |
| pct_52w_range | 0.027 | 0.024 | 1.126 | 0.261 |
| er_lt14 | -4.890 | 0.265 | -18.421 | 0.000 |
| flow_BULL | 2.016 | 0.373 | 5.398 | 0.000 |
| flow_MIXED | 0.298 | 0.289 | 1.032 | 0.303 |
| weekly | 0.496 | 0.298 | 1.665 | 0.097 |
| sqz_m_compression | -0.378 | 0.144 | -2.631 | 0.009 |
| sqz_w_compression | -0.232 | 0.313 | -0.740 | 0.460 |
| abs_cwall_dist | -0.010 | 0.243 | -0.040 | 0.968 |
| spot_above_gflip | 0.825 | 0.712 | 1.159 | 0.248 |

## (b2) OLS on score, clean rows (er_days>=14) n=209: R2=0.589, adjR2=0.550, resid sd=1.46
|  | coef | se | t | p |
|---|---|---|---|---|
| const | 13.052 | 2.725 | 4.789 | 0.000 |
| compress | -5.011 | 0.906 | -5.533 | 0.000 |
| iv_hv | -3.849 | 0.699 | -5.503 | 0.000 |
| iv_hv_missing | -0.188 | 0.312 | -0.602 | 0.548 |
| skew | -0.027 | 0.005 | -5.934 | 0.000 |
| skew_missing | -1.155 | 0.337 | -3.427 | 0.001 |
| net_gex_neg | -1.863 | 0.494 | -3.768 | 0.000 |
| gex_up | -0.300 | 0.224 | -1.340 | 0.182 |
| log_pc_vol | -0.606 | 0.102 | -5.930 | 0.000 |
| log_cp_oi | -0.009 | 0.126 | -0.073 | 0.942 |
| short_float | -0.005 | 0.022 | -0.204 | 0.838 |
| pct_52w_range | 0.020 | 0.025 | 0.817 | 0.415 |
| flow_BULL | 2.077 | 0.418 | 4.971 | 0.000 |
| flow_MIXED | 0.435 | 0.312 | 1.393 | 0.165 |
| weekly | 0.527 | 0.329 | 1.602 | 0.111 |
| sqz_m_compression | -0.475 | 0.148 | -3.203 | 0.002 |
| sqz_w_compression | -0.000 | 0.303 | -0.000 | 1.000 |
| abs_cwall_dist | 0.009 | 0.247 | 0.036 | 0.971 |
| spot_above_gflip | 1.156 | 0.722 | 1.600 | 0.111 |

GroupKFold(5, by ticker) out-of-sample R2 for ridge on clean rows: mean=0.298, folds=[0.37, -0.03, 0.56, 0.12, 0.47]

## (b3) Within-ticker first-difference OLS (dScore on dFeatures), n pairs=157: R2=0.633, adjR2=0.595
|  | coef | se | t | p |
|---|---|---|---|---|
| const | -0.094 | 0.129 | -0.723 | 0.471 |
| compress | -6.533 | 2.350 | -2.780 | 0.006 |
| iv_hv | -4.222 | 1.173 | -3.598 | 0.000 |
| skew | -0.038 | 0.006 | -5.995 | 0.000 |
| net_gex_neg | -0.262 | 0.623 | -0.421 | 0.674 |
| gex_up | 0.187 | 0.235 | 0.797 | 0.427 |
| log_pc_vol | -0.646 | 0.118 | -5.477 | 0.000 |
| log_cp_oi | -0.155 | 0.401 | -0.386 | 0.700 |
| short_float | 0.000 | 0.000 | 0.345 | 0.731 |
| pct_52w_range | 0.019 | 0.035 | 0.551 | 0.583 |
| er_lt14 | -4.397 | 0.606 | -7.261 | 0.000 |
| flow_BULL | 2.071 | 0.476 | 4.349 | 0.000 |
| flow_MIXED | -0.433 | 0.405 | -1.069 | 0.287 |
| sqz_m_compression | 0.111 | 0.778 | 0.142 | 0.887 |
| abs_cwall_dist | 0.505 | 0.418 | 1.206 | 0.230 |
| spot_above_gflip | 0.721 | 1.163 | 0.620 | 0.536 |
share of consecutive-night pairs with score change: 0.81; mean |dScore| = 1.74

## (b4) Proportional-odds ordinal logit on grade (C/D/F < B < B+ < A), standardized features, n=274; in-sample acc=0.61
|  | coef_std | se | z |
|---|---|---|---|
| compress | -0.34 | 0.09 | -3.79 |
| iv_hv | -0.73 | 0.07 | -10.24 |
| skew | -0.39 | 0.12 | -3.29 |
| net_gex_neg | -0.45 | 0.12 | -3.81 |
| log_pc_vol | -0.94 | 0.10 | -9.06 |
| log_cp_oi | -0.10 | 0.12 | -0.82 |
| pct_52w_range | 0.07 | 0.10 | 0.70 |
| er_lt14 | -2.20 | 0.07 | -30.67 |
| flow_BULL | 0.55 | 0.09 | 5.88 |
| sqz_m_compression | -0.30 | 0.13 | -2.27 |
| abs_cwall_dist | -0.07 | 0.11 | -0.63 |

## (b5) Depth-3 decision tree on grade (min_samples_leaf=8), n=274; in-sample acc=0.69
GroupKFold(5 by ticker) accuracy: mean=0.59, folds=[0.55, 0.45, 0.71, 0.62, 0.63]; majority-class baseline=0.47
```
|--- er_days <= 13.50
|   |--- er_days <= 2.50
|   |   |--- weights: [0.00, 0.00, 0.00, 17.00] class: C/D/F
|   |--- er_days >  2.50
|   |   |--- pc_vol <= 0.99
|   |   |   |--- weights: [1.00, 21.00, 5.00, 2.00] class: B
|   |   |--- pc_vol >  0.99
|   |   |   |--- weights: [0.00, 4.00, 0.00, 15.00] class: C/D/F
|--- er_days >  13.50
|   |--- pc_vol <= 1.04
|   |   |--- skew <= 0.80
|   |   |   |--- weights: [41.00, 1.00, 29.00, 0.00] class: A
|   |   |--- skew >  0.80
|   |   |   |--- weights: [24.00, 3.00, 66.00, 0.00] class: B+
|   |--- pc_vol >  1.04
|   |   |--- skew <= 1.55
|   |   |   |--- weights: [0.00, 2.00, 16.00, 0.00] class: B+
|   |   |--- skew >  1.55
|   |   |   |--- weights: [0.00, 13.00, 12.00, 2.00] class: B
```
Tree feature importances: er_days=0.59, pc_vol=0.25, skew=0.16

## (c) Hypothesis tests

H1 er_days<14 -> C. Crosstab (rows er_lt14):
| er_lt14 | A | A+ | B | B+ | C | D | F |
|---|---|---|---|---|---|---|---|
| 0 | 64 | 1 | 19 | 123 | 2 | 0 | 0 |
| 1 | 1 | 0 | 25 | 5 | 14 | 3 | 17 |
  34/65 rows with er_days<14 are C/D/F; 2/209 rows with er_days>=14 are C/D/F (SBCF 2026-07-30 C -1, SBCF 2026-07-31 C -2). er_days<=2 -> F: 17/17. er_days 3-13: B=25, C=14, B+=5, D=3, A=1 (mean score 1.9).
  Jul 1.0.0: er_days 3-13 rows n=43: B=25, C=10, B+=5, D=2, A=1; er_days range present 3-13; min er_days among A/B+ = 4.
  Aug 1.1.0+: er_days 3-13 rows n=5: C=4, D=1; er_days range present 3-6; min er_days among A/B+ = 19.
  F rows keep a numeric score (range -3..7); the letter is overridden. C/D rows all score<=0, i.e. C is a real score band (<=0), reached with or without earnings (SBCF).
- H2 iv_hv>1.3 vs <=1.3, all rows: mean 2.79 (n=42) vs 6.46 (n=162), median 3.0 vs 7.0, Mann-Whitney p=9.19e-08
- H2 iv_hv>1.3 vs <=1.3, clean rows (er_days>=14): mean 6.13 (n=15) vs 7.28 (n=136), median 6.0 vs 8.0, Mann-Whitney p=0.175
- H2b iv_hv>1.15 vs <=1.15, clean rows: mean 6.46 (n=37) vs 7.39 (n=114), median 7.0 vs 8.0, Mann-Whitney p=0.14
- H2c iv_hv<0.9 vs 0.9-1.15, clean rows (is cheap IV rewarded?): mean 7.04 (n=23) vs 7.48 (n=91), median 7.0 vs 8.0, Mann-Whitney p=0.401
  iv_hv buckets, clean rows mean score: (0.0, 0.9]: 7.08 (n=26), (0.9, 1.0]: 7.62 (n=40), (1.0, 1.15]: 7.38 (n=48), (1.15, 1.3]: 6.68 (n=22), (1.3, 3.0]: 6.13 (n=15)
- H3 compress vs score (all, n=269): Spearman rho=-0.090, p=0.143 (negative rho = deeper coil -> higher score)
- H3 compress vs score (clean, n=204): Spearman rho=-0.027, p=0.706 (negative rho = deeper coil -> higher score)
- H3 compress vs score (first-appearance, n=116): Spearman rho=-0.201, p=0.0304 (negative rho = deeper coil -> higher score)
- H3b compress<0.8 vs >=0.8, clean rows: mean 7.29 (n=21) vs 7.19 (n=183), median 8.0 vs 7.0, Mann-Whitney p=0.967
- H3c compress<0.9 vs >=1.0, clean rows: mean 7.35 (n=74) vs 7.24 (n=67), median 8.0 vs 8.0, Mann-Whitney p=0.838
- H4 flow BULL vs not, all rows: mean 8.19 (n=26) vs 5.73 (n=248), median 9.0 vs 6.0, Mann-Whitney p=0.000365
- H4 flow BULL vs not, clean rows: mean 9.44 (n=18) vs 7.02 (n=191), median 10.0 vs 7.0, Mann-Whitney p=5.36e-05
- H4b flow MIXED vs QUIET, clean rows: mean 7.35 (n=43) vs 6.93 (n=148), median 8.0 vs 7.0, Mann-Whitney p=0.292
- H5 net_gex<0 vs >=0, all rows: mean 2.18 (n=17) vs 6.22 (n=257), median 4.0 vs 7.0, Mann-Whitney p=4.9e-05
- H5 net_gex<0 vs >=0, clean rows: mean 4.08 (n=12) vs 7.42 (n=197), median 5.0 vs 8.0, Mann-Whitney p=5.31e-05
  net_gex<0 rows (clean): SBCF 2026-07-30 C -1; SBCF 2026-07-31 C -2; GH 2026-07-31 B+ 7; ZION 2026-08-04 B+ 6; ZION 2026-08-05 B+ 5; REYN 2026-08-05 B+ 7; GH 2026-08-05 B+ 6; ZION 2026-08-06 B 4; MAN 2026-08-14 B+ 5; CSX 2026-08-20 B+ 5; CNK 2026-08-24 B 3; CHEF 2026-08-25 B 4
- X1 pc_vol>1 vs <=1, clean rows: mean 4.85 (n=47) vs 7.92 (n=162), median 5.0 vs 8.0, Mann-Whitney p=7e-15
- X1b pc_vol>1.5 vs <=0.5, clean rows: mean 4.22 (n=32) vs 8.14 (n=114), median 5.0 vs 8.0, Mann-Whitney p=2.5e-14
- X2 skew>5 vs <=5, clean rows: mean 6.22 (n=54) vs 7.96 (n=128), median 6.0 vs 8.0, Mann-Whitney p=1.01e-05
- X2b skew<0 vs >=0, clean rows: mean 8.29 (n=70) vs 6.92 (n=112), median 8.0 vs 7.0, Mann-Whitney p=0.00011
- X3 iv_hv missing vs present, clean rows: mean 7.40 (n=58) vs 7.17 (n=151), median 7.5 vs 8.0, Mann-Whitney p=0.512
- X4 weekly options vs not, clean rows: mean 7.80 (n=49) vs 7.06 (n=160), median 8.0 vs 7.0, Mann-Whitney p=0.0231
- X5 pct_52w_range>95 vs <=95, clean rows: mean 7.34 (n=79) vs 7.16 (n=130), median 8.0 vs 8.0, Mann-Whitney p=0.627
- X6 cp_oi>3 vs <=3, clean rows: mean 7.83 (n=109) vs 6.60 (n=99), median 8.0 vs 7.0, Mann-Whitney p=0.000528
- X7 spot above gamma_flip vs below, clean rows (gamma_flip present): mean 7.29 (n=132) vs 4.80 (n=5), median 8.0 vs 5.0, Mann-Whitney p=0.011

## (d) Compact model: 16-issue August run vs all issues

| subset | n | tickers | R2 | cvR2 | cvR2_clean | rho_pcvol_clean | er_rule | log_pc_vol | er_lt14 | compress | iv_hv | skew | skew_missing | net_gex_neg | flow_BULL | const |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Aug-only (16 issues) | 186 | 81 | 0.71 | 0.60 | 0.28 | -0.52 | 15/15 er<14 are C/D/F; 0 C/D/F with er>=14 | -0.79 | -5.21 | -3.87 | -2.98 | -0.02 | -1.50 | -1.58 | 1.69 | 13.76 |
| All issues | 274 | 117 | 0.74 | 0.53 | 0.38 | -0.48 | 34/65 er<14 are C/D/F; 2 C/D/F with er>=14 | -0.70 | -4.85 | -2.61 | -0.97 | -0.01 | -1.30 | -2.22 | 2.06 | 10.32 |
| Jul-only (1.0.0) | 88 | 50 | 0.80 | 0.51 | -0.19 | -0.41 | 19/50 er<14 are C/D/F; 2 C/D/F with er>=14 | -0.63 | -3.98 | -3.06 | -0.50 | -0.01 | -0.55 | -2.81 | 3.03 | 9.54 |
