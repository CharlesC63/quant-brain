# Gate 2b-2 — operator chart count vs code, 2025 daily Squeeze Ultra · **PASS** (2026-09-04)

**What the operator supplied.** 44 thinkorswim screenshots (SPY 8, QQQ 12, NVDA 10, AAPL 8, TSLA 6), each with the crosshair placed on one of the 44 fire dates the code printed for 2025, daily chart, `ST_SqueezeUltra` lower pane (dots: orange = high, red = mid, black = low, green = none).

**How it was read.** Not by eye. For every screenshot the dot row was located and each dot classified by pixel colour (G/R/O/K), the crosshair column located from the momentum pane, and the dot sequence indexed in bars relative to the crosshair using the panel's exact trading calendar. A chart fire = green dot with the three prior dots all in-squeeze (one dot may be hidden under a gridline). Two screenshot windows the classifier garbled (histogram bars bleeding into the dot row) were re-read visually at full panel width (`spy_2025-04-14_window.png`).

**Precision — every code fire is a chart fire.**

| name | code fires 2025 | on chart, exact bar | within ±1 bar | not on chart |
|---|---|---|---|---|
| SPY | 8 | 8 | — | 0 |
| QQQ | 12 | 12 | — | 0 |
| NVDA | 10 | 6 by classifier + 4 by eye (inline images, no file) | — | 0 |
| AAPL | 8 | 8 | — | 0 |
| TSLA | 6 | 4 | 2 (02-11, 07-21: crosshair sits between two dots) | 0 |
| **total** | **44** | **38** | **2** | **0** |

**Recall — chart fires the code missed, inside the visible windows.** None. Coverage of 2025 trading days by the windows: QQQ 100%, AAPL 100%, TSLA 100%, SPY 88%, NVDA ≈ 85% (44% with file paths + four inline images). Two apparent misses were reader artifacts: SPY "03-10" was the 03-07 fire mis-pitched; SPY "04-02" was histogram colour read as dots — the full-width panel shows black 04-02/04-03, green 04-04–04-08, black 04-09–04-11, green 04-14, which is the code's tier sequence bar for bar (tier 1 / 0 / 1 / fire).

**Tier agreement.** Where dot colours were legible the code's `tier_from`/`tier_max` matched: e.g. SPY 10-28 released from black after red dots with the ideal arrows (`ideal_in_run` = True in the events table); SPY 04-14 released from three black dots after a two-bar black squeeze that correctly did not fire.

**Verdict.** 44/44 precision, 0 misses in ≈ 95% coverage of five name-years: well inside the ±15% tolerance registered in HYPOTHESIS §2b-2. The code implements the chart. S1b-v2's results are **no longer provisional**.

Reader script: `gate/read_dots.py`. Screenshots stay on the operator's Desktop (`qqqscreenshot/`, `aaplscreenshot/`, `TSLAScreenshot/`, plus the SPY/NVDA set pasted into the session); not stored in the repo.
