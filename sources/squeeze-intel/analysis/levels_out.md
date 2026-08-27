# Level validation

Scanner picks n=274; cwall/pwall present on all rows; gamma_flip present on 179; exp_mv present on 219.

## GEO reference check (SpotGamma Equity Hub 2026-08-24: Call Wall 35 / Put Wall 29)
| scan_date | spot | cwall | cwall_oi | pwall | pwall_oi | gamma_flip | magnet | exp_mv |
|---|---|---|---|---|---|---|---|---|
| 2026-07-27 | 30.93 | 33.00 | 13053.00 | 30.00 | 1281.00 | 17.15 | 33.00 | 5.40 |
| 2026-07-28 | 30.67 | 33.00 | 13056.00 | 30.00 | 1281.00 | 20.59 | 33.00 | 5.32 |
| 2026-07-30 | 30.67 | 33.00 | 13056.00 | 30.00 | 1272.00 |  | 33.00 | 5.00 |
| 2026-07-31 | 30.89 | 33.00 | 13071.00 | 30.00 | 1272.00 |  | 33.00 | 5.21 |
| 2026-08-05 | 31.42 | 33.00 | 13073.00 | 30.00 | 1286.00 |  | 33.00 | 5.60 |
| 2026-08-24 | 32.18 | 35.00 | 26522.00 | 29.00 | 4151.00 | 10.36 | 35.00 | 4.52 |
| 2026-08-25 | 32.16 | 35.00 | 26618.00 | 29.00 | 4182.00 | 10.35 | 35.00 | 4.39 |
GEO 2026-08-24 (and 08-25) cwall=35 / pwall=29 match SpotGamma exactly. On 08-05 the walls were 33/30 (pre-earnings chain). gamma_flip=10.36 on a $32 stock is not a plausible Zero-Gamma level; see sanity section.

## Distance of spot to levels (in % of spot and in exp_mv units)
|  | count | mean | 50% | min | max |
|---|---|---|---|---|---|
| cwall_pct | 274.00 | 6.40 | 5.44 | -2.77 | 19.54 |
| pwall_pct | 274.00 | -12.56 | -13.56 | -27.90 | -1.59 |
| gflip_pct | 179.00 | -18.33 | -15.48 | -82.30 | 6.48 |
| wall_width_pct | 274.00 | 18.95 | 18.69 | 2.72 | 39.83 |
| cwall_dist_mv | 219.00 | 0.57 | 0.47 | -0.12 | 3.07 |
| pwall_dist_mv | 219.00 | 1.30 | 1.00 | 0.13 | 6.75 |
| gflip_dist_mv | 166.00 | 2.03 | 1.42 | -0.59 | 12.17 |
| exp_mv_pct | 219.00 | 12.31 | 10.50 | 2.30 | 75.50 |

spot sits a median 5.4% below the call wall and 13.6% above the put wall; median cwall distance = 0.47 expected moves. cwall == magnet on 38% of rows, pwall == magnet on 28%.
Rows with spot within 0.1 expected-move of the call wall (pinned): 32.

## Broken walls at publication (spot > cwall or spot < pwall)
| ticker | scan_date | grade | score | spot | cwall | pwall | cwall_pct | cwall_dist_mv |
|---|---|---|---|---|---|---|---|---|
| DOC | 2026-07-27 | B | 3.00 | 22.52 | 22.50 | 20.00 | -0.09 | -0.01 |
| CRL | 2026-08-05 | F | 3.00 | 260.72 | 260.00 | 240.00 | -0.28 | -0.02 |
| RLAY | 2026-08-25 | B | 4.00 | 20.57 | 20.00 | 18.00 | -2.77 | -0.12 |
3 rows above the call wall (DOC 2026-07-27 +0.1% grade B; CRL 2026-08-05 +0.3% grade F; RLAY 2026-08-25 +2.8% grade B), 0 rows below the put wall. Walls are essentially never broken at publication: the scanner selects names that are still inside the dealer range, which is consistent with the stated 'coil under the wall' thesis but also means a wall breach is not something this dataset can evaluate.

## Spot below gamma_flip (negative-gamma territory)
| ticker | scan_date | grade | score | spot | gamma_flip | gflip_pct | net_gex |
|---|---|---|---|---|---|---|---|
| USFD | 2026-07-29 | C | -1.00 | 102.35 | 102.36 | 0.01 | -411440.79 |
| AUB | 2026-08-05 | B+ | 5.00 | 43.02 | 44.31 | 2.99 | 71231.39 |
| PCVX | 2026-08-11 | B | 4.00 | 59.22 | 59.43 | 0.35 | 169344.67 |
| TRVI | 2026-08-14 | B+ | 7.00 | 18.46 | 19.66 | 6.48 | 177279.28 |
| RLAY | 2026-08-17 | B | 3.00 | 20.85 | 21.46 | 2.91 | 227806.87 |
| THC | 2026-08-25 | B+ | 5.00 | 271.88 | 273.50 | 0.60 | 942711.15 |
6 of 179 rows with a gamma_flip have spot below it; all graded B/B+ (none A). Mean score 3.8 vs 6.0 above the flip.

## Sanity checks on gamma_flip
43 rows have gamma_flip more than 25% below spot (e.g. L 2026-07-27 flip 86.3 vs spot 118.5, PACS 2026-07-27 flip 34.8 vs spot 47.1, SIRI 2026-07-27 flip 22.7 vs spot 31.2, DOC 2026-07-27 flip 4.0 vs spot 22.5, GEO 2026-07-27 flip 17.2 vs spot 30.9, ORKA 2026-07-27 flip 65.4 vs spot 90.2). A Zero-Gamma level that far from spot is normally an artifact of a chain with almost no put OI below spot; treat gamma_flip as low-confidence when |gflip_pct| > 25%.
gamma_flip missing on 95 rows (thin chains, no sign change in cumulative GEX).
net_gex < 0 on 17 rows; all of those have gamma_flip partly missing.

Level stability: among 62 tickers seen on 2+ nights, cwall was unchanged across all appearances for 39 and pwall for 45; the rest moved with OI (e.g. GEO 33/30 -> 35/29 across earnings).
