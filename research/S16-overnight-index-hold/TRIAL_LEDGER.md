# S16 trial ledger (append-only)
| # | date | what | block | cid |
|---|---|---|---|---|

**Convention:** arm × block. **Family: index hold, 1 at registration (S14's T10; 2026-09-07).** Rows are written before the run with the input and code hashes.
| 1 | 2026-09-07 | **A1 · plain overnight hold on train** (HYPOTHESIS §2; SPY primary, QQQ / IWM beside; rungs 0 / **0.5** / 1.0 bp per side): 1,381 nights per ETF; `truncate-test` PASS. Inputs: features `0e71599facfe1f38`; code `s16_overnight.py 9ed2c42d2d025084` (test-spec 8/8, 3 negative) + `s12_exits.py f17b611848618fa5`. | train | index hold 2 |
| 2 | 2026-09-07 | **A2 · vol-managed overnight hold on train** (HYPOTHESIS §2; window 21, cap 1.5, c solved on train and frozen): same inputs and code. | train | index hold 3 |
| 3 | 2026-09-07 | **A3 · plain overnight hold, IWM primary, train — the re-read with the selection deflation** (Amendment 1): same inputs; code `s16_overnight.py 75f957fc2b8592ff`. | train | index hold 4 |
| 4 | 2026-09-07 | **A4 · vol-managed overnight hold, IWM primary, train** (Amendment 1; c re-solved on train equals the Run 1 value 3.6057e-4): same inputs and code. | train | index hold 5 |
| 5 | 2026-09-07 | **A3 · plain overnight hold, IWM primary, validation — the test** (Amendment 1; DG-11 gate + H1b): 733 nights 2022-02 → 2024-12; same inputs and code `75f957fc2b8592ff`. | valid | index hold 6 |
| 6 | 2026-09-07 | **A4 · vol-managed overnight hold, IWM primary, validation** (Amendment 1; frozen c IWM 3.6057e-4, SPY 3.5263e-4, QQQ 3.2074e-4): same inputs and code. | valid | index hold 7 |
