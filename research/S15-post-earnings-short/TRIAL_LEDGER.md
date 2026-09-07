# S15 trial ledger (append-only)
| # | date | what | block | cid |
|---|---|---|---|---|

**Convention:** arm × block. **Family: directional batch, 26 at registration (2026-09-07).** Rows are written before the run with the input and code hashes.
| 1 | 2026-09-07 | **A1 · the post-earnings short on train — the measurement** (HYPOTHESIS §2; E21 registered, E2 reported beside; borrow 0.5 / **3** / 10 % per year): train entries 4,468, all short, 0.59 per name-year; `truncate-test` PASS. Inputs: features `0e71599facfe1f38`, S11 events `cffe87c9eae1b470`, macro `862cfe874789ffce`, panel `5093886e8c141c09`; code `s15_pead_short.py bfe77e38e4cc09cf` (test-spec 9/9, 4 negative) + `s14_triggers.py f5384d72113874c3` + `s13_assembly.py 4b3d51ecd1da6d1a` + `s12_exits.py f17b611848618fa5`. | train | directional batch 27 |
| 2 | 2026-09-07 | **A1′ · the post-earnings short on train, corrected event (Amendment 1: the fill bar is the first bar after `dstar`, the announcement day; Run 1 used `E`, the expiry)** — E21 registered, E2 beside; borrow 0.5 / **3** / 10 %: train entries 6,058, all short, 0.81 per name-year; `truncate-test` PASS. Inputs as row 1; code `s15_pead_short.py b277e6262459f68f` (test-spec 9/9, 5 negative). | train | directional batch 28 |
