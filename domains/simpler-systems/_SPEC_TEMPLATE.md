# Spec template — one file per indicator/study (clean-room; NEVER paste source code — describe formulas in math/pseudocode)

# <Study name>  (source file: `<filename.ts>`, author/rev line if present, byte size)
**Family:** … · **Chart/scan/column:** … · **Depends on:** …
## Purpose (1–2 sentences, in trader language)
## Inputs
| name | default | meaning |
## Computation (math + pseudocode; name every series; note lengths, smoothing types, MTF aggregation)
## Outputs
Plots / dots / arrows / labels / clouds / alert conditions / scan booleans — with exact trigger logic.
## Timeframe & MTF behavior
Which aggregation periods; does it read higher-TF *close* mid-bar (lookahead/repaint risk)? recursive state? `rec`/`CompoundValue`? bar-count semantics?
## Python reference (pandas pseudo-implementation of the core, ≤40 lines) + 2 test vectors (describe input bars → expected output)
## Quant critique
Free parameters count; hidden thresholds; degrees of freedom; overlap with other studies; what the indicator is *actually* measuring (e.g., BB-vs-KC = ratio of stdev to ATR); where it will fail.
## Testable hypotheses (≥3, falsifiable, with the metric to compute)
## Open questions / undisclosed
