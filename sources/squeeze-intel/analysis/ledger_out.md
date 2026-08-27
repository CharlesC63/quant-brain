# Ledger reconstruction

## Newsletter's own closed-leg stats by issue (1.0.0/1.1.0: portfolio.summary; 1.2.0+: closed_leg_stats)

| issue | ver | count | win_pct | avg_return_pct | avg_size_weighted | avg_realized |
|---|---|---|---|---|---|---|
| 2026-07-27 | 1.0.0 | 52 | 71.2 | 3.5 | 1.9 | 3.8 |
| 2026-07-28 | 1.0.0 | 55 | 72.7 | 3.6 | 2.0 | 3.7 |
| 2026-07-29 | 1.0.0 | 55 | 72.7 | 3.5 | 1.9 | 3.7 |
| 2026-07-30 | 1.0.0 | 56 | 71.4 | 3.4 | 1.9 | 3.6 |
| 2026-07-31 | 1.0.0 | 56 | 71.4 | 3.3 | 1.8 | 3.6 |
| 2026-08-04 | 1.1.0 | 58 | 72.4 | 3.5 | 2.0 | 3.6 |
| 2026-08-05 | 1.1.0 | 59 | 71.2 | 3.4 | 1.8 | 3.4 |
| 2026-08-06 | 1.1.0 | 61 | 72.1 | 3.1 | 1.6 | 3.3 |
| 2026-08-07 | 1.1.0 | 61 | 72.1 | 3.1 | 1.6 | 3.3 |
| 2026-08-10 | 1.1.0 | 62 | 72.6 | 3.3 | 1.7 | 3.5 |
| 2026-08-11 | 1.1.0 | 62 | 72.6 | 3.3 | 1.7 | 3.5 |
| 2026-08-12 | 1.1.0 | 64 | 73.4 | 3.4 | 1.8 | 3.8 |
| 2026-08-13 | 1.1.0 | 68 | 75.0 | 3.5 | 1.9 | 3.7 |
| 2026-08-14 | 1.2.0 | 69 | 75.4 | 3.8 |  |  |
| 2026-08-17 | 1.2.0 | 70 | 74.3 | 3.7 |  |  |
| 2026-08-18 | 1.3.0 | 72 | 72.2 | 3.6 |  |  |
| 2026-08-19 | 1.3.0 | 78 | 74.4 | 3.6 |  |  |
| 2026-08-20 | 1.3.0 | 81 | 72.8 | 3.5 |  |  |
| 2026-08-21 | 1.3.0 | 81 | 72.8 | 3.5 |  |  |
| 2026-08-24 | 1.3.0 | 81 | 72.8 | 3.5 |  |  |
| 2026-08-25 | 1.3.0 | 81 | 72.8 | 3.5 |  |  |

## Stock legs

Only 1.2.0+ issues carry `portfolio.closed` (rolling window of 12 legs); 1.0.0/1.1.0 expose only cumulative summary counts (52 legs / 37 wins / 3.5% on 07-27). Union across 8 issues -> 26 unique (ticker, filled_date, closed_date) legs, closed 2026-08-04..2026-08-20. 2 of these are *restatements* (FTNT, ILMN evictions first booked at the 08-18 close, then re-booked as 08-19 open fills; ILMN went from -2.4% to +4.2%). Newsletter count went 58 (08-04) -> 81 (08-20) = 23 new legs; our de-restated ledger has 23 legs closed after 08-04.

### All stock legs incl. restated duplicates: n=26, win rate (>0)=69.2%, (>=0)=73.1%, mean=2.92%, median=1.60%, sd=5.75, min=-6.0, max=20.6, size-weighted mean=1.32%

### Stock legs, restatements removed (final booking kept): n=24, win rate (>0)=75.0%, (>=0)=79.2%, mean=3.31%, median=2.00%, sd=5.82, min=-6.0, max=20.6, size-weighted mean=1.62%

### Stock legs closed 08-05..08-20 (the 23 new legs behind 58->81): n=23, win rate (>0)=73.9%, (>=0)=78.3%, mean=3.33%, median=1.60%, sd=5.95, min=-6.0, max=20.6, size-weighted mean=1.56%

By grade (restatements removed):
| grade | n | win_rate | mean | median |
|---|---|---|---|---|
| A | 17.00 | 64.71 | 1.88 | 1.30 |
| B+ | 7.00 | 100.00 | 6.77 | 2.90 |

By exit reason (restatements removed):
| reason_family | n | win_rate | mean | median | total |
|---|---|---|---|---|---|
| Target hit (partial/T1) | 8.00 | 100.00 | 7.08 | 7.55 | 56.60 |
| Trail stop after partial | 5.00 | 80.00 | 0.66 | 0.30 | 3.30 |
| Evicted (10-slot cap) | 3.00 | 33.33 | -0.40 | -2.20 | -1.20 |
| Time stop | 3.00 | 100.00 | 1.83 | 1.60 | 5.50 |
| Stop hit | 2.00 | 0.00 | -4.20 | -4.20 | -8.40 |
| Target hit (final) | 2.00 | 100.00 | 12.45 | 12.45 | 24.90 |
| Trail stop | 1.00 | 0.00 | -1.30 | -1.30 | -1.30 |

By size multiple:
| size | n | win_rate | mean |
|---|---|---|---|
| 0.5 | 13.00 | 92.31 | 6.18 |
| 1.0 | 8.00 | 62.50 | 0.64 |
| 2.0 | 3.00 | 33.33 | -2.00 |

Holding period (calendar days): mean=9.2, median=10, max=16

Full stock ledger (restatements flagged):
| ticker | grade | sector | filled_date | closed_date | size | entry_price | exit_price | pct_return | reason_family | restated |
|---|---|---|---|---|---|---|---|---|---|---|
| SON | B+ | XLB | 2026-07-30 | 2026-08-04 | 1.00 | 56.31 | 57.95 | 2.90 | Target hit (partial/T1) | False |
| PACS | A | XLV | 2026-07-31 | 2026-08-05 | 2.00 | 44.98 | 42.28 | -6.00 | Stop hit | False |
| AUB | B+ | XLF | 2026-07-23 | 2026-08-06 | 1.00 | 41.82 | 42.44 | 1.50 | Time stop | False |
| SON | B+ | XLB | 2026-07-30 | 2026-08-06 | 1.00 | 56.31 | 57.23 | 1.60 | Trail stop after partial | False |
| ORKA | B+ | XLV | 2026-07-27 | 2026-08-10 | 0.50 | 89.80 | 102.42 | 14.10 | Target hit (partial/T1) | False |
| ONB | A | XLF | 2026-07-29 | 2026-08-12 | 1.00 | 26.66 | 27.08 | 1.60 | Time stop | False |
| ORKA | B+ | XLV | 2026-07-27 | 2026-08-12 | 0.50 | 89.80 | 108.32 | 20.60 | Target hit (final) | False |
| ASB | A | XLF | 2026-08-06 | 2026-08-13 | 0.50 | 31.32 | 32.34 | 3.30 | Target hit (partial/T1) | False |
| JNJ | B+ | XLV | 2026-07-30 | 2026-08-13 | 2.00 | 255.89 | 262.08 | 2.40 | Time stop | False |
| USB | A | XLF | 2026-08-04 | 2026-08-13 | 0.50 | 63.51 | 65.52 | 3.20 | Target hit (partial/T1) | False |
| WSBC | B+ | XLF | 2026-07-31 | 2026-08-13 | 0.50 | 41.05 | 42.80 | 4.30 | Target hit (final) | False |
| RELY | A | XLF | 2026-08-10 | 2026-08-14 | 0.50 | 24.25 | 26.68 | 10.00 | Target hit (partial/T1) | False |
| CROX | A | XLY | 2026-08-06 | 2026-08-17 | 1.00 | 134.25 | 129.97 | -3.20 | Evicted (10-slot cap) | False |
| FTNT | A | XLK | 2026-08-07 | 2026-08-18 | 1.00 | 159.97 | 158.01 | -1.20 | Evicted (10-slot cap) | True |
| ILMN | A | XLV | 2026-08-06 | 2026-08-18 | 1.00 | 192.83 | 188.29 | -2.40 | Evicted (10-slot cap) | True |
| ASB | A | XLF | 2026-08-06 | 2026-08-19 | 0.50 | 31.32 | 31.41 | 0.30 | Trail stop after partial | False |
| CGON | A | XLV | 2026-08-14 | 2026-08-19 | 0.50 | 74.29 | 79.69 | 7.30 | Target hit (partial/T1) | False |
| DNTH | A | XLV | 2026-08-14 | 2026-08-19 | 0.50 | 108.94 | 117.68 | 8.00 | Target hit (partial/T1) | False |
| FTNT | A | XLK | 2026-08-07 | 2026-08-19 | 1.00 | 159.97 | 156.46 | -2.20 | Evicted (10-slot cap) | False |
| ILMN | A | XLV | 2026-08-06 | 2026-08-19 | 1.00 | 192.83 | 200.84 | 4.20 | Evicted (10-slot cap) | False |
| LLY | A | XLV | 2026-08-14 | 2026-08-19 | 0.50 | 1194.01 | 1287.61 | 7.80 | Target hit (partial/T1) | False |
| PNC | A | XLF | 2026-08-18 | 2026-08-19 | 2.00 | 252.42 | 246.35 | -2.40 | Stop hit | False |
| USB | A | XLF | 2026-08-04 | 2026-08-19 | 0.50 | 63.51 | 63.59 | 0.10 | Trail stop after partial | False |
| DK | A | XLE | 2026-08-17 | 2026-08-20 | 1.00 | 64.31 | 63.50 | -1.30 | Trail stop | False |
| DNTH | A | XLV | 2026-08-14 | 2026-08-20 | 0.50 | 108.94 | 108.94 | 0.00 | Trail stop after partial | False |
| RELY | A | XLF | 2026-08-10 | 2026-08-20 | 0.50 | 24.25 | 24.56 | 1.30 | Trail stop after partial | False |

Implied by newsletter cumulative numbers: 58 legs / 42 wins / avg 3.5% (08-04) -> 81 legs / 59 wins / avg 3.5% (08-20) => the 23 new legs had 17 wins (74%) and mean ≈ 3.5%.
Our reconstructed 23 legs: 17 wins (>0) / 18 (>=0), mean 3.33% -> matches the newsletter exactly on wins (17, so the 0.0% DNTH leg is not counted as a win) and on mean within rounding (3.5 +/- 0.05 on both cumulative bases implies 3.2..3.8 for the new legs). Confirms the newsletter's avg is a simple per-leg mean: partial (0.5x) closes count as separate legs and it is not size-weighted (size-weighted mean of the same legs is 1.56%).

## Options legs

`portfolio_options` is absent in 1.0.0 (Jul 27-31); `portfolio_options.closed` is present in all 16 August issues (1.1.0 carried a longer window, 31-42 legs; 1.2.0+ a rolling 12). Union -> 65 unique legs closed 2026-06-04..2026-08-20, 1 restated (FTNT spread eviction re-booked 08-19). Dedupe key = ticker + leg_group_id + fill_date + closed_date + reason family (PENG/CVS have a T1 and a final leg on the same day).

### Options legs (restatements removed), % P&L on premium: n=64, win rate (>0)=53.1%, (>=0)=56.2%, mean=6.98%, median=3.90%, sd=41.75, min=-68.5, max=128.5
Total $ P&L = 26,825 over 64 legs; mean $419/leg; median $100; gross wins $55,517, gross losses $-28,692; profit factor=1.93

By structure:
| structure | n | win_rate | mean_pct | median_pct | total_usd | mean_usd |
|---|---|---|---|---|---|---|
| call_debit_spread | 10.00 | 40.00 | -3.72 | -7.05 | 1628.00 | 162.80 |
| long_call | 54.00 | 55.56 | 8.96 | 4.45 | 25197.00 | 466.61 |

By position_source:
| position_source | n | win_rate | mean_pct | total_usd |
|---|---|---|---|---|
| deep_dive | 10.00 | 40.00 | -3.72 | 1628.00 |
| default | 54.00 | 55.56 | 8.96 | 25197.00 |

By exit reason:
| reason_family | n | win_rate | mean_pct | total_usd |
|---|---|---|---|---|
| Target hit (partial/T1) | 19.00 | 94.74 | 32.76 | 27526.00 |
| Stop hit | 10.00 | 0.00 | -36.03 | -16692.00 |
| Trail stop | 9.00 | 55.56 | 8.77 | 5051.00 |
| Trail stop after partial | 9.00 | 22.22 | -8.66 | -1247.00 |
| Target hit (final) | 8.00 | 100.00 | 40.67 | 14587.00 |
| Evicted (10-slot cap) | 5.00 | 0.00 | -34.80 | -4025.00 |
| Time stop | 3.00 | 0.00 | -21.87 | -3255.00 |
| T1 + trail/T2 (legacy label) | 1.00 | 100.00 | 97.60 | 4880.00 |

By close month:
| month | n | win_rate | mean_pct | total_usd |
|---|---|---|---|---|
| 2026-06 | 14.00 | 71.43 | 32.71 | 29052.00 |
| 2026-07 | 15.00 | 46.67 | -6.59 | -6573.00 |
| 2026-08 | 35.00 | 48.57 | 2.50 | 4346.00 |

August-only options legs (overlap with the stock ledger): n=35, win rate=49%, total $4,346, mean 2.5%; without the two LLY legs: total $-8,110.
Entry premium deployed per leg: mean $3,540, median $2,592 (budget_per_trade = $2,500); 38 legs over budget.

## Entry mechanics / look-ahead

Picks are generated ~16:35 CT after the close; portfolio entries are limit orders for the *next* session. Across 123 pending-order rows the limit sits -3.82% (median -2.97%) below the prior close, and expires after 5 trading days. So published performance is not 'buy the close' performance: it conditions on a pullback fill (survivorship: names that run away never fill — e.g. DINO removed 'squeeze_fired_unfilled'). Any replication must use next-day OHLC and test whether the limit would have filled.
4 active positions carry a gap_fill_note (filled below the limit on a gap open).
