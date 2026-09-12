# qb — the registry-built research core (2026-09-12)

The blueprint's weeks 1 and 2 (`docs/LLM_QUANT_OPERATION_2026-09-12.md` §3.2, §8). Five modules and a spec test. Run everything with the study venv from the repo root.

```
python -m qb.ledger check | families | rows | build | require --study S16-overnight-index-hold --block train --arm A1
python -m qb.tests.test_registry          # 6 spec tests, ~1 s; must pass before any registry study is registered
```

## What each module is

| Module | Job | The property it enforces |
|---|---|---|
| `qb/ledger.py` | Parses every `research/*/TRIAL_LEDGER.md` into rows, builds `lake/ledger.sqlite` (gitignored, rebuilt on demand, journal off because the Desktop mount forbids unlink), reads `research/FAMILIES.json` | `require_row(study, block, arm, cid)` is called by every evaluator before an outcome exists. `check_families()` fails if a family's charge list does not sum to the count the record states |
| `qb/lake.py` | The only door to the lake for registry strategies. `bars(tickers, block)` returns split-adjusted OHLCV up to the block end plus one outcome bar, flagged `in_block` / `after_block`; `cboe(block)`, `spot(ticker, block)` | No position can be dated after the block end. The holdout is not a block this module knows |
| `qb/features.py` | The registered feature library (`ret_cc`, `momentum`, `realized_var`, `sma_ratio`, `range_pct`, `dollar_volume`, `overnight_gap`) with typed parameter schemas, plus the leaky family (`next_return`, `next_open_return`) flagged `leaky=True` | `selectable()` excludes leaky features. `compute()` raises on a leaky name unless the engineer path says otherwise |
| `qb/plan.py` | A strategy as a declarative plan (features, a signal graph of allow-listed ops, an archetype) and `validate()` returning structured errors | Look-ahead is inexpressible: the only ways to see a later bar are a negative `lag` or a leaky feature, and both are rejected with a message the Implementer can act on |
| `qb/outcomes.py` | Cluster bootstrap at day / week / month, Sharpe, PSR, DSR threshold, PBO by CSCV, `summarize()` | Never iid alone |
| `qb/engine.py` | `evaluate(plan, block, study, arm)` — the deterministic evaluator; three rungs (0 / 0.5 / 1 bp per side), equal weight across the universe, archetypes `overnight_hold`, `daily_hold`, `vol_target` | Refuses without a ledger row. In the sandbox (`study="_sandbox"`) it appends to `lake/sandbox_trials.jsonl` before computing anything, so the design-window search is observable. Leaky features run only through the sandbox engineer path |

## What the spec test proves (`qb/tests/test_registry.py`)

1. A plan naming `next_return`, a negative lag, an unknown op or an unknown parameter is rejected by `validate()`, and a well-formed plan is admitted.
2. `evaluate()` on S16 with a fictitious arm exits with `REFUSED` before any data is read.
3. `lake.bars` hands out no position after the block end and refuses the holdout.
4. **The reference implementation.** The plan `{universe: [SPY], signal: 1.0, archetype: overnight_hold}` on the train block reproduces `research/S16-overnight-index-hold/out/s16_A1_train.json` for SPY at all three rungs: 1,381 nights, +3.7893 bp a night at 0.5 bp, Sharpe 0.7678, drawdown −0.3509, to 1e-6 bp and 1e-9 on the Sharpe.
5. **E1.** The oracle plan (sign of tonight's close-to-open return, held overnight) is rejected by `validate()`; run through the sandbox engineer path it posts Sharpe 10.2 and PSR 1.0000. Deflation cannot catch a contaminated information set. The structural guard is what does (Gençay 2026).
6. Every family's charge list in `research/FAMILIES.json` sums to the recorded total (index premium 8, directional 30).

## Conventions the registry inherits from the record

Blocks: train 2016-07-01 → 2021-12-31, validation 2022-01-01 → 2024-12-31 with the 20-bar embargo, holdout never through this package. `features_daily.parquet` starts 2016-07-11, so the train block has no warm-up in this table and a 252-bar feature is undefined for the first year of train; a study that needs earlier history registers its own source. Costs at 0 / 0.5 / 1 bp per side times notional traded (the S16 convention); option structures do not run through this engine yet and keep their study-level cost rungs (mid / 25 % / 50 % / touch).

## What is not built

The Reader and Critic as scripted seats, the fill simulator on the Alpaca options feed, the LEAN harness, the risk YAML, the journal table, and an options archetype for the engine. In order, per the blueprint §8.

## Guard status of the existing study scripts

S15, S16, S18 and S21 call `qb.ledger.require_row` (the `--i-have-a-ledger-row` flag is kept for the command line but the row itself is checked). Older study scripts (S1–S14) predate the guard and are not re-wired; they are dead studies and are not to be re-run under this package without a new ledger row.

## Audit 2026-09-12 — what the registry must carry before its first signal-driven or single-name study (`docs/DATA_AUDIT_2026-09-12.md` F3, F4)

- **Fill convention.** `daily_hold` and `overnight_hold` take the position at the close of the signal bar (w_t from the graph evaluated on bar t, return from close t). For a constant signal (S16) or a trailing-variance weight that is the literature's convention; for a signal built from bar t's own close it is a one-bar execution look-ahead that template (k) forbids. The archetype gets an explicit `fill` parameter (`"open_t+1"` default, `"close_t"` only with a stated reason) before any plan with a non-constant signal is registered. The S16 reference test is unaffected (constant signal).
- **Per-date universe and gap exclusion.** `lake.bars` returns every row of the named tickers; nothing in the engine applies `in_universe`, `ern_excl` or `gap_excl`. Fine for SPY / QQQ / IWM; not for single names. Both must live in `qb.lake` (row masks handed out with the bars) before a single-name plan runs.
- **Block end — done 2026-09-12 (later).** `lake.bars` hands the train block at most its 20-bar embargo of outcome bars and the validation block none past 2024-12-31 (the holdout is never read); t3 checks both. The path studies outside the registry got the same rule through `s12_exits.block_calendar` / `build_paths(block=)`.
- **Split detector — done 2026-09-12 (later).** `features_daily` is rebuilt on the vendor split table (`lake/corpactions/splits.parquet`): 127835ac84e91c59, entries 7911129e7fc1e9cd. SPY/QQQ/IWM are unchanged in content, so the S16 reference (t4) reproduces on it.
