# S18 trial ledger (append-only)
| # | date | what | block | cid |
|---|---|---|---|---|

**Convention:** arm × block. **Family: directional batch, 29 at registration (2026-09-07 late).** Rows are written before the run with the input and code hashes.
| 1 | 2026-09-07 | **A1 · the ETF trend book on train** (HYPOTHESIS §2; 19 ETFs, sign of the 252-bar return × 10 % / σ̂₆₀ capped 2×, monthly, 0.5 bp per side of turnover; benchmarks B1–B3): 53 held months 2017-08 → 2021-12; `truncate-test` PASS. Inputs: features `0e71599facfe1f38`; code `s18_tsmom.py d17c8753f5f271dd` (test-spec 9/9, 3 negative) + `s12_exits.py f17b611848618fa5`. | train | directional batch 30 |
