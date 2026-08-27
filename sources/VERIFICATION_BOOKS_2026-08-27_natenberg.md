# Verification — Natenberg, *Option Volatility & Pricing* (2nd ed., 1994) distillations, parts 1–4

Date: 2026-08-27 · Verifier: adversarial pass against `/tmp/books/natenberg/pages.txt` (475 OCR pages; `[p.N]` = `=== PAGE N ===` index) · Files checked:
- `domains/options-pricing-greeks/books/natenberg-part1-ch01-06.md` + `evals/natenberg-part1.md`
- `domains/options-pricing-greeks/books/natenberg-part2-ch07-11.md` + `evals/natenberg-part2.md`
- `domains/options-pricing-greeks/books/natenberg-part3-ch12-14.md` + `evals/natenberg-part3.md`
- `domains/options-pricing-greeks/books/natenberg-part4-ch15-18-app.md` + `evals/natenberg-part4.md`

Method: for each part, ≥ 12 numeric/formula/procedural claims (prioritising the decision-relevant ones named in the brief) plus 5 eval answers picked at random were checked against the cited page (±2 pages tolerance; none needed it — every citation landed on the exact page). Each claim was grepped for its numbers and key phrases, and read in context where the phrase was a quotation. One number that could not be resolved from OCR alone was resolved by recomputing the Black-model delta.

Verdict key: **C** = CONFIRMED · **W** = WRONG (fixed in place) · **M** = MISCITED · **U** = UNVERIFIABLE-OCR.

## Counts

| | Confirmed | Wrong | Miscited | Unverifiable-OCR | Rows |
|---|---|---|---|---|---|
| Part 1 (ch. 1–6) | 29 | 0 | 0 | 0 | 29 |
| Part 2 (ch. 7–11) | 27 | 0 | 0 | 3 | 30 |
| Part 3 (ch. 12–14) | 24 | 1 | 0 | 1 | 26 |
| Part 4 (ch. 15–18, App.) | 32 | 0 | 0 | 2 | 34 |
| **Total** | **112** | **1** | **0** | **6** | **119** |

## Part 1 — Ch. 1–6

| # | Claim (as in notes/eval) | Cited | Verdict | Note |
|---|---|---|---|---|
| 1.1 | Volatility ∝ √time; ~256 trading days, √256 = 16 → daily = σ/16; footnote "250–255 … 256 chosen for a whole-number root"; 20% on 100 → 1.25 daily, ≤ 1.25 two days in three, ≤ 2.50 nineteen in twenty | p.77 | C | verbatim |
| 1.2 | Weekly: √52 ≈ 7.2, 20%/7.2 → 2.75 / 5.50; $45 at 28% → daily 1.75% = $.79, weekly 3.89% = $1.75; carry ignored over short horizons | p.78 | C | |
| 1.3 | "Price change" = settlement-to-settlement; Parkinson/Garman-Klass/Beckers cited | p.78 | C | footnote 3 |
| 1.4 | Volatility defined as "a one standard deviation price change, in percent, at the end of a one-year period"; futures 80–120/60–140/40–160; stock forward 108, 1 SD 21.60, 86.40–129.60; text prints 151.30/172.90 | p.72–73 | C | notes' OCR/rounding flag is accurate |
| 1.5 | Compounding table 1,120.00 → 1,127.50 (12.75%); −12% → 886.92 (−11.31%); +$127.50/−$113.08 → lognormal | p.74–75 | C | |
| 1.6 | "the 110 call will always have a greater value than the 90 put" + "no law" footnote | p.75–76 | C | |
| 1.7 | 40 / 30% → .75 daily SD; +.43 −.06 −.61 +.50 −.28; "not consistent with 30%"; answer 18.8%; five-day-sample footnote | p.79 | C | |
| 1.8 | "a one-percentage-point margin for error is no margin for error at all" | p.91 | C | |
| 1.9 | Implied vol: futures 98.50, 8%, 105 call 3 mo, 16% → .96 vs 1.34 → 18.5%; at 99.25 → 17.3%; single IV weighted to ATM | p.84–86 | C | |
| 1.10 | T-bond 98 call 3-32 ($3,500, 10.5%) vs 102 call 1-16 ($1,250, 11.5%) | p.86 | C | |
| 1.11 | Gold Fig 4-11: ATM ≈ 1.85 ($185) per 3 vol pts; OTM "more than double"; smile 330c 15.36 / 360c 13.89 / 390c 15.93; "six or seven percentage points" | p.89 | C | table partly OCR-garbled; running text confirms |
| 1.12 | ±1/2/3 SD = 68.3 / 95.4 / 99.7%; Fig 4-2 mean 7.51, SD 2.99 | p.69 | C | |
| 1.13 | Hedge: 101.35, 8%, 10 wk, 18.3% → 100 call 3.88 vs 3.25, delta 57; buy 100 calls / sell 57 futures | p.92–93 | C | |
| 1.14 | Result −138.83 (−71.00, −67.83) + 205.27 − 4.99 + 1.36 = +62.81 vs +63.00 | p.96–97 | C | |
| 1.15 | Break-even vol = implied at trade price = 14.6%; "race" metaphor | p.100 | C | |
| 1.16 | "Adjustments do not in themselves alter the expected return; they simply reduce the possibility of short-term bad luck"; retail/pro same profit | p.99 | C | |
| 1.17 | Stock hedge 48½ / 32.4% / 2.17 / Δ46 / market 3 (42.2%) → +24,075 −13,425 −2,962.63 −814.34 +1,400 +9.21 = +8,282.24 vs 8,300 | p.101–103 | C | |
| 1.18 | Gamma: −300 → −900 "beyond his normal risk limits"; Volume Investors COMEX spring 1985; +500 / γ100 / +2 → +700 → sell 7 | p.116–117 | C | |
| 1.19 | ATM gamma "can increase dramatically as expiration approaches, or as we decrease our volatility assumption" | p.117 | C | |
| 1.20 | Theta/gamma "relative size … will correlate"; ATM theta "becomes infinitely large" at expiration; American options "can never have positive thetas" | p.122–124 | C | |
| 1.21 | Vega .15 → 3.40 / 3.10; OTM greatest in percent (50% vs 100%); four-month > one-month; "Decreasing volatility is similar to decreasing time"; ATM vega constant in vol | p.125–128 | C | |
| 1.22 | Summary rules: deltas away from 50 with time/lower vol; ATM gamma "rises, sometimes dramatically"; vegas decrease as time shortens | p.129–131 | C | |
| 1.23 | Delta = P(ITM) "only an approximation"; delta-10 seller "negative expected return" | p.113–114 | C | |
| 1.24 | Vol input 25-delta → 35, "40 deltas short … change his assumptions" | p.121 | C | |
| 1.25 | Position Greeks +4.5 γ, −.13 θ; elasticity 50 × .25 / 2.50 = 5; "paralysis through analysis"; "identify risk; they do not eliminate risk" | p.134, 137 | C | |
| 1.26 | Toy model $6 → $5.88; $4.00 → $3.92; skewed +$1.50 / +$5.50 | p.53–54 | C | |
| 1.27 | 91 days → .25, 36 days → .10; NYMEX October option expires first Saturday in September; "a clearing house has never failed" | p.59–60, 15, 21–22 | C | |
| E1.1 | Eval 1: gold 435 / 400 call 50 → 35 + 15; "parity"; European can trade below parity | p.19–20 | C | |
| E1.6 | Eval 6: three expiration-graph rules | p.36–37 | C | |
| E1.11 | Eval 11: roulette 36/38 = .9474 ≈ 95¢; 2¢ carry → 93¢; 1¢ bonus → 94¢ | p.50–51 | C | |
| E1.14 | Eval 14: use bid when you will sell the hedge, ask when you will buy; "last trade … may not always reflect the present market" | p.60 | C | |
| E1.25 | Eval 25: stock hedge components (same as 1.17) | p.101–103 | C | |

(Eval 17, 19, 22, 23 were also effectively checked via rows 1.1–1.2, 1.7, 1.14, 1.15 — all consistent.)

## Part 2 — Ch. 7–11

| # | Claim | Cited | Verdict | Note |
|---|---|---|---|---|
| 2.1 | DM margin-for-error: 13% estimate, 1.75 vs 2.00, Δ25, sell 4 / buy 1, edge 1.00 = $1,250; 40×10 → $12,500; 400×100 → $125,000; 17% → 2.25 → −$125,000; 15% (2 pts) vs 19% (6 pts); "100% accuracy" quote | p.144 | C | |
| 2.2 | Casino: $2,000 bet risks $70,000 ($72,000 − $2,000); two $1,000 bets $34,000; 38 × $1,000 = sure $2,000; "spreading maintains profit potential but reduces short-term risk"; 100 T-bond calls at 2-00 = $200,000 | p.145–146 | C | |
| 2.3 | Four (gamma, vega) families: backspread (+,+), ratio vertical (−,−), long time spread (−,+), short time spread (+,−); γ −100/V +200 vs −1500/+3000 | p.170 | C | table verbatim |
| 2.4 | +gamma ⇒ −theta, "An option trader can't have it both ways"; delta "close enough to zero"; "no trader can say with any certainty whether he is delta neutral"; "determined by its type, not by the initial prices" | p.169–171 | C | |
| 2.5 | Time spreads: "A big move in the underlying market or a decrease in implied volatility will help a short time spread, while a quiet market or an increase in implied volatility will help a long time spread" | p.163 | C | |
| 2.6 | Family choice: implied < estimate → positive vega; > → negative vega; straddles/strangles "among the riskiest"; corollary "Long time spreads are likely to be profitable when implied volatility is low but is expected to rise; short … high but is expected to fall" | p.176, 178 | C | |
| 2.7 | Backspread example long 30 Mar 105 (24) / short 10 Mar 95 (78); "Typically … done for a credit" | p.148 | C | |
| 2.8 | Fig 8-20 totals: backspread −60 / +95.0 / −.9710 / +2.210; short straddle −128.0 / +.6640; long time spread +2.000; short time spread +65.0 / −.3675; 1×2×1 fly "can become unbalanced" footnote | p.173–176 | C | OCR table partly readable; all quoted totals found |
| 2.9 | Fig 8-13 time-spread progression 1½ → 2¼ → 3¾ → 6 | p.159–161 | U | fractions garbled ("6%", "614"); notes already flag |
| 2.10 | Fig 8-14: 25% → 6½ / 8½ (spread 2); 15% → 5½ / 6½ (spread 1); "widen … narrow" | p.161–162 | C | fractions recoverable from context |
| 2.11 | Butterfly ≈ 4¼–4½ when pin likely, 1¼–1½ when not | p.157 | U | fractions garbled; notes flag |
| 2.12 | "as many times as the law will allow; he can't lose"; "never confuse size and risk" | p.157–158 | C | |
| 2.13 | Break-even vols spreads 1–3 ≈ 17 / 20 / 22%; "The higher the implied volatility of the spread, the greater the margin for error"; 2 pts vs "more than three times" | p.187 | C | |
| 2.14 | −1.21 @18% / +6.95 @12%; −3.95 @20% / +9.64 @10%; $7,000 / −$5,000 / $3,000 ruin; "terminate his trading career" | p.187, 189 | C | |
| 2.15 | Spreads 4–6 break-evens 18.1 / 17.0 / 17.2%; 46.50 / 52.20 / 52.30; 18 days "price … for the privilege of having a positive gamma"; 1.0123 | p.192 | C | book also prints "18.0% vs. 17.2%" later on the same page — internal inconsistency in the source, not in the notes |
| 2.16 | Vega/edge −.840/2.70 = −.311; −1.850/3.00 = −.617; −1.340/2.90 = −.462; gamma/edge −72.0/2.70 = −26.7, −56.0/x = −19.3; spreads 1–3 −.478/−.145/−.225; "warned us away from spread 1" | p.196–197 | C | OCR prints the spread-6 gamma denominator as 2.00; −19.3 requires 2.90 — notes flag this correctly |
| 2.17 | "correct size … given a known margin for error"; 16½% (1½ pts) → 5×10; 25% (10 pts) → 50×100 | p.197–198 | C | |
| 2.18 | "A good spread … may be the one which shows the least loss when things go badly. Winning trades always take care of themselves" | p.202–203 | C | |
| 2.19 | Strangle adjustment: 97.00 (−41/+30) → +220; sell 7 calls → +10; 101.50 (−26/+40) → −560; sell 22 puts; 42×27; "greatly magnified"; "avoid making adjustments which increase the size" | p.203–204 | C | OCR "412" for the +12 result is noted in the file |
| 2.20 | Adjustment cadence: ±500 band, 200 for a small trader, γ −200 / 50.00 → 48.00 ≈ +400, support level | p.179 | C | |
| 2.21 | Vertical rule: "If implied volatility is too low, vertical spreads should focus on purchasing the at-the-money option. If … too high … selling the at-the-money options"; ATM "most sensitive in total points" | p.218 | C | |
| 2.22 | Fig 10-4/10-5: 95c 6.63 (71), 100c 3.76 (51), 105c 1.88 (31); spreads 2.87 / 1.88 (Δ20); 16% → 3.01 / 1.78; 24% → 2.77 / 1.94; edges +.10 / −.14 / +.10 / −.06; bear put 1.90 vs 2.04 | p.216–218 | C | |
| 2.23 | "time on its side … it just needs for the market not to fall"; 100/105 +γ/−θ, 95/100 −γ/+θ; "working for or against him" | p.220–221 | C | |
| 2.24 | Box 90/100 = 9.80; sell at 9.70 = borrowing at 12%; put vertical 9.80 − 6 = 3.80; 3.50/4.10 → box 9.50 / 10.10 | p.239–240 | C | |
| 2.25 | Pin risk: "cheaper to exercise"; "several hundred underlying contracts"; reduce size; "even money"; cash-settled → no pin risk | p.233–235 | C | |
| 2.26 | Stock parity example fractions (5¾, 4½, 104¾) | p.232 | U | fractions garbled; notes flag |
| 2.27 | Ch. 12 opener: 80 call, 20 × 2/12 × 6% = .20; 19.50 below parity → riskless .50 | p.250–251 | C | |
| E2.2 | Eval 2: Feb gold 360, 9% → April 365.40; spread 4.00 is 1.40 cheap; 370 / 375.40 | p.139 | C | |
| E2.9 | Eval 9: Fig 8-14 vol effect (row 2.10) | p.161–162 | C | |
| E2.21 | Eval 21: futures parity 4.98 − 3.01 = 102.01 − 100 − .04 = 1.97; stock 103/6/3 vs 7/2½/102½ | p.229–232 | C | |
| E2.22 | Eval 22: conversion −102.00 + 5.10 − 2.85 + 100 = +.25; reversal +.15; "rarely last for more than a few seconds" | p.226–228 | C | |
| E2.25 | Eval 25: 101.50 fly = 0 "riskless"; 99.75 straddles 8.95/7.65/7.45 (.30); 100.75 flies 2.15/1.55, time spreads 2.15/1.85/.95; "uniform progression"; check order | p.244–247 | C | |

## Part 3 — Ch. 12–14

| # | Claim | Cited | Verdict | Note |
|---|---|---|---|---|
| 3.1 | Futures-type settlement: "never any economic justification for early exercise" | p.252 | C | |
| 3.2 | call = intrinsic + interest-rate value + volatility value − dividend value; put = intrinsic − interest + volatility + dividend | p.252, 254 | C | |
| 3.3 | Call exercise only "the day before the stock goes ex-dividend"; put most likely the day after | p.254–255 | C | |
| 3.4 | 110 put: S 100, 8 wk, 20%, 8%; 110 call ≈ .70; 110 × 56/365 × 8% = 1.35; put = .70 + 110 − 100 − 1.35 = 9.35 vs 10; "worth more dead (exercised) than alive" | p.254 | C | |
| 3.5 | Two conditions (parity, delta ≈ 100); "With a delta above 95, many traders…"; "95 or lower, the risk is probably too great"; 15% → 98, 17% → 93; "exercised early much more often" | p.255–256 | C | |
| 3.6 | Fig 12-1 BS vs CRR puts: 9.67 (−89.5) / 10.03 (−95.3); 19.28 (−99.4) / 20.00; 10.00 (−70.6) / 10.71 (−78.2); 18.25 (−89.2); 5.14 (−37.7) / 5.55 (−42.1); 10.43 (−58.9) / 11.58 (−68.8); 17.56 (−76.4) / 20.04 (−94.8) | p.260 | C | all numbers present |
| 3.7 | Reversal European 0 vs American +58.8 + 44.0 − 100 = +2.8; boxes 4.90 → 4.99, 4.80 → 4.99; rolls 1.85 → 1.71, 1.95 → 1.71; tender 110 lifts 100/105 box | p.262–263 | C | |
| 3.8 | DM 1,000,000 at .60; .64 call .0075 = $7,500; .66 call .0025 = $2,500; .62 call .015 = $15,000; "deductible" | p.267–268 | C | |
| 3.9 | "regardless of whether the option is theoretically overpriced"; footnote "If option prices are high, there is usually a valid reason" | p.272 | C | |
| 3.10 | Fence: 45 put / 55 call at 1.25 / 1.75 → .50 credit → break-even 49.50; = long 45 call + short 55 call; range forward / tunnel / cylinder; collar | p.272–274 | C | |
| 3.11 | High IV: "buy as few options as possible and sell as many options as possible"; 110 call time spread Δ+25, two per underlying for 50%; sell 90 call time spread three times for 75%; "presumably taking a volatility position" | p.275–276 | C | |
| 3.12 | Portfolio insurance: X 100, 101.35, 8%, 18.3% → Δ57 → sell 43%; 102.26 Δ62 buy 5%; 99.07 Δ46 sell 16%; cost = 100 put value 2.55; "price the hedger pays for the option's gamma" | p.277–280 | C | |
| 3.13 | Whipsaw "buy 18% at **103.89**, sell 29% at 99.26" | p.280 | **W → fixed** | p.280 OCR prints 103.89 but Fig 5-1 [p.96] prints (OCR "403.59" =) 103.59 for the same week-5 point; Black delta at 5 weeks, 18.3%, 8%: 103.59 → 73.7 (matches the printed 74), 103.89 → 75.3. Corrected to 103.59 with a bracketed note. |
| 3.14 | DM equilibrium "about 11% to 12%"; mean reversion "fairly certain" both ways; cone 2-wk 6.0/17.3, 7.6/13.0, mean 9.7; 50-wk 9.8/14, 10.6/12.7, ≈ 11.5; Burghardt & Lane JPM Winter 1990 | p.284 | C | |
| 3.15 | Serial correlation: 4 weeks 15% → next 4 weeks near 15%; 25° → 30° not 50° | p.289 | C | |
| 3.16 | Weighting: 30/60/120/250 d = 24/20/18/18; equal 20%; 40/20/20/20 → 20.8%; 40/30/20/10 → 21.0%; six-month 15/25/35/25 → 19.4%; ten-week 25/35/25/15 → 20.2%; "long-term mean" for very long periods; ARCH/GARCH refs | p.288–290 | C | |
| 3.17 | Implied weight 25–75%; 75% → 23%, 25% → 21%, 50% → 22% | p.290–291 | C | |
| 3.18 | Six readings; 14-5A: 50-day HV ≈ 20.6% > mean ≈ 18.7%, implied 22.1% (22.2% restated); "short volatility position (negative gamma/negative vega) is strongly indicated"; 10-point instability → butterflies; 5–6 points → straddles/strangles | p.291–293 | C | |
| 3.19 | 14-5A implied-vs-HV gap printed as "14% percentage points higher" | p.293 | U | OCR; arithmetic implies ≈ 1½ points; notes flag |
| 3.20 | 14-6A/B: 30-day HV 15.8% vs mean 11.2%, implied 14.6%; 95-day HV 12.6%, implied 14.5%; "much stronger reasons"; short time spread as hedge | p.293 | C | |
| 3.21 | "the fluctuations in implied volatility were usually less than the fluctuations in historical volatility"; March > June > September (Jan 1991) | p.299, 301 | C | |
| 3.22 | Realized overwhelms implied: 97.73, 60 d, 6%, 20% → 100 call 2.17 Δ40; 22% now 2.47 +3.00; 22% in 20 d 1.87 −3.00; 18% now 1.86 −3.10; 93.00 .59 +3.12; 102.50 4.32 +2.42; "eventually overwhelm" | p.303–304 | C | |
| 3.23 | T-bond March 1993 ≈ four points too high (Oct 1992), "Had a trader sold premium at any time, he would have shown a profit"; December 1993 too low by three points late; "admittedly dangerous to generalize" | p.304, 308 | C | |
| E3.3 | Eval 3 (row 3.4) | p.254 | C | |
| E3.6 | Eval 6 (row 3.8) | p.267–268 | C | |
| E3.8 | Eval 8 (row 3.10) | p.272–274 | C | |
| E3.12 | Eval 12 (row 3.16) | p.288–289 | C | |
| E3.15 | Eval 15 (rows 3.21–3.23) | p.299–308 | C | |

## Part 4 — Ch. 15–18, Appendices

| # | Claim | Cited | Verdict | Note |
|---|---|---|---|---|
| 4.1 | Fair value 274 + 8% × 3/12 × 274 (5.48) − (1.80 + .90 + .35 = 3.05) = 276.43; interest on dividends ≈ .02 ignored | p.315–316 | C | |
| 4.2 | Yield shortcut (8% − 6%) × 63/365 × 425 = 1.47 → 426.47; implied index (432.70 + 2.23) − 434.93 × 42/365 × 6% (3.00) = 431.93 | p.317–318 | C | |
| 4.3 | Program band: FV 386.75, cost ≈ .50, short-sale .75 → < 386.00 or > 387.25 | p.319 | C | |
| 4.4 | Futures delta: 300 → 301.50, 330 → 332.10, 30.60/30.00 = 1.02; 50 × 102 − 50 × 100 = +100; buy program = borrowing, sell = lending; "a program trade always wants the market to move in the direction of the futures contract" | p.320–321 | C | |
| 4.5 | Phantom variable: 4:00 PM fix, 15 minutes; 380 call 22.44 → 13.70 (8.74) vs parity 20 (2.44), saves 6.30; 390 call saves 2.90; 18% → 15.06 / 8.84 still < parity; 410/420 puts 5.67 / 11.75, 7.49 / 13.37; 390 call at 7.04 → +2.96; −12.30 / +16.70; 780 deltas; "marketplace believes"; box 9.95 European, ≈ 10.05 OEX | p.325–329 | C | |
| 4.6 | OEX boxes "often trade for as much as 10⅛ to 10¼" | p.329 | U | OCR "101% to 103"; notes flag |
| 4.7 | Biases: "synthetic market tends to trade at less than theoretical value"; managers "take only long positions"; "constant selling pressure on calls and constant buying pressure on puts"; uptick rule; "not a symmetrical one"; "constant downward pressure"; "implied volatility is almost always greater than the historical volatility"; "consistently overpaying"; fn 9 VIX = ATM OEX 30 days | p.335–338 | C | |
| 4.8 | $delta = price × point value / 100; ABC $200, XYZ $100; 80-delta call $160; ratio 2:1 (1 × 50 × $400 = 2 × 100 × $100) | p.340–341 | C | |
| 4.9 | Vol-ratio balance 25 × $200 × .50 × .20 = 40 × $100 × .50 × .25; NYA 80–95% of OEX, ≈ 87%; .87 × 260/440 ≈ .51; 20 OEX vs 39 NYA | p.349–351, 354–357 | C | |
| 4.10 | Greeks "only reliable under narrowly defined market conditions"; ratio vertical 6.25/5.82 (Δ76, 23.7) / 1.63/1.08 (Δ26, 24.5); edge +12.20; −89.0 / +.4900 / −2.380; 89 shares; implied ≈ 25% = 20% + 12.20/2.38; 104 → 20%, 106 → 15%; "lower and lower volatility"; slope sign vs vol | p.361–364 | C | |
| 4.11 | Rho 1% × 42/365 × 202.50 = .233 × 18 = 4.19 | p.378–380 | C | |
| 4.12 | May/July spread .45 = 56/365 × 6% × 49.40 (.92%); vols 15%/16%; straddle near 50, time spread near 46/53; tails net long 24 down / 29 up (46 puts, 22 futures, 51 calls); presumed −253 vs implied −242; +600/+200 → +400 | p.384, 388 | C | |
| 4.13 | Weekly σ 20%/7.2 × 99 = 2.75; 23%/7.2 × 62 = 1.98; strikes −1.5 / +2.2 / −1 / +1.5 σ; "separate positions by the underlying instrument" | p.388–392 | C | |
| 4.14 | Gap: 9 mo straddle 13.18 → 14.04 (+7%), γ 2.2; 1 day .84 → 5.00 (+495%), γ 38.1; call 6.59 → 9.41, put 6.59 → 4.63; .42 → 5.00; "inability to make any adjustment … devastating"; Oct 19–20 1987; traders discard sheets; model "tends to undervalue at-the-money options as expiration approaches"; "No risk manager will appreciate…" | p.404–406 | C | |
| 4.15 | Expiration straddles: "the risk is often greater than the reward … An experienced trader will therefore tend to do the opposite of conventional wisdom"; 3 days, model .50, market .45; roulette 1 in 38 | p.406–407 | C | |
| 4.16 | S&P 500 1989–93: 1,265 days, +3.73 / −6.12, mean +.044, SD .795, ann. 12.653, skew −.352, kurt +4.343; Bunds 1,261, +2.323 / −1.930, .0038, .3265, 5.183, −.009, 6.473; soybeans 1,262, +7.75 / −7.12, −.020, 1.202, 19.084, +.152, 4.606; leptokurtic; "low standard deviation also has a pointed peak" | p.409–412 | C | |
| 4.17 | Bund skew: LIFFE Dec options, July 17, 1992 (Fig header July 27), 87.86, 119 days; IV by strike 3.98 … 3.56 (88.50) … 3.87 (91.50); "89 call … 3.60 … 85 … 3.82?"; "Yet this almost never happens in any market" | p.413–414 | C | notes' July 17/27 inconsistency confirmed in source |
| 4.18 | 88.50 too cheap → sell 88.50/89/89.50 fly; 87 put too dear → buy 86.50/87/87.50 fly; "smooth progression of implied volatilities" | p.415 | C | |
| 4.19 | Shift ATM 3.58 → 3.83; shift with underlying +2.00; "changed its shape, generally becoming more severe, as time passed"; 18-8c 11 wk / 89.23, 5 wk / 91.57, 2 wk / 91.57; x = ln(E/U)/√t; 3.81/3.57 = 106.7%, 3.68/3.57 = 103.1% vs .24/.11; "at-the-money volatility times f(x)"; raise/lower wings; symmetric smile "most common" | p.416–422 | C | |
| 4.20 | Fig 18-10 f(x) = 30·x² + 1 | p.421–422 | U | OCR "30 * (4% 2) +4"; notes flag |
| 4.21 | OEX March 1993: 396.64 (397.28), 406.26 (406.79), 412.67 (412.89); "extreme inflation of downside exercise prices, both for calls and puts"; two causes verbatim ("go down faster than they go up — as witness October 1987 — or … hedge long stock portfolios"); ln(E/F)/√t; "last several years" | p.424–425 | C | |
| 4.22 | "no substitute for common sense … servant rather than his master" | p.426 | C | |
| 4.23 | Theta per year ÷ 365; vega per 100 points ÷ 100 | p.441 | C | |
| 4.24 | N(x) approximation coefficients .4361836 / .1201676 / .9372980, k = 1/(1 + .33267x) | p.442 | C | |
| 4.25 | 68.3 / 95.5 / 99.7%; sample SD n − 1 "most commonly used for volatility calculations"; skewness = m₃/(m₂√m₂); kurtosis = m₄/m₂² − 3; pinball 563 / 7.507 / √(660.747/74) = √8.929 = 2.988; m₂ 8.810, m₃ .185, m₄ 213.455; skew .185/26.149 = +.007; kurt 2.750 − 3 = −.250 | p.448–451 | C | |
| 4.26 | HV: xᵢ = ln(Pᵢ/Pᵢ₋₁) "price relative"; √(.005778/9) = .025338 × √(365/7) = 7.22 → 18.29%; stock forward adjustment r/52 and dividend add-back | p.451–453 | C | |
| 4.27 | Parkinson x_t = .601·ln(H_t/L_t); "standard deviation of all x_t" annualized by √253 daily / √52 weekly; Parkinson J. Business 1980 | p.453–454 | C | notes' flag that the book says SD rather than RMS is accurate |
| 4.28 | Newton-Raphson x_{i+1} = x_i − (y_i − p)/V_i; stop at |y_i − p| < ε; "usually with no more than four iterations, even with a poor first guess" | p.454 | C | |
| 4.29 | Exp examples $2,050.63, $4,803.95, 7.79% / 15.58%, 8.61%; 1σ 44.35–56.37, 2σ 39.33–63.56; 84/16%/.25 → 77.54–91.00, 71.58–98.57 | p.455–457 | C | |
| 4.30 | SD to strike ln(95/84)/(.16 × √.25) = .1231/.08 = 1.5383σ → 6.2% "about one chance in 16"; stock forward 39.55, ln(35/39.55)/.191 = −.64σ → 26% "about one chance in four" | p.456–457 | C | |
| 4.31 | Appendix D: "no opinion on either implied volatility or market direction … sit on the sidelines" | p.460 | C | |
| 4.32 | Glossary *Pin Risk* definition | p.434 | C | |
| E4.2 | Eval 2 (row 4.4) | p.320–321 | C | |
| E4.6 | Eval 6 (row 4.8) | p.340–341 | C | |
| E4.7 | Eval 7 (row 4.9) | p.349–357 | C | |
| E4.13 | Eval 13 (rows 4.12–4.13) | p.384, 388–392 | C | |
| E4.21 | Eval 21 (row 4.26) | p.451–453 | C | |

## Fixes made

1. `domains/options-pricing-greeks/books/natenberg-part3-ch12-14.md`, Ch. 13 Applicability (*Futures hedging* bullet): "buy 18% at 103.89" → "buy 18% at 103.59", with a bracketed note that the p.280 OCR prints 103.89, that Fig. 5-1 [p.96] prints 103.59 for the same week-5 point, and that the Black delta of 74 requires 103.59 (verified 2026-08-27). No eval file references the number.

No MISCITED items were found; every `[p.N]` checked resolved to the exact page index in `pages.txt` (no ±2 drift observed in any of the four parts, including across the printed-page offset changes at ch. 7, ch. 8, ch. 11 and p.339).

## Items left UNVERIFIABLE-OCR (all already flagged in the notes)

| Part | Item | Page | Why |
|---|---|---|---|
| 2 | Fig 8-13 time-spread progression 1½ → 2¼ → 3¾ → 6 | p.159–161 | fractions garbled; sequence reconstructed from context |
| 2 | Butterfly prices ≈ 4¼–4½ (pin likely) / 1¼–1½ (not) | p.157 | fractions garbled |
| 2 | Stock parity worked fractions 5¾ / 4½ / 104¾ | p.232 | fractions garbled |
| 3 | Fig 14-5A implied-vs-HV gap ("14% percentage points") | p.293 | OCR; ≈ 1½ implied by 22.1 − 20.6 |
| 4 | OEX box "10⅛ to 10¼" | p.329 | OCR "101% to 103" |
| 4 | Fig 18-10 f(x) = 30x² + 1 | p.421–422 | OCR "30 * (4% 2) +4" |

Also flagged (not errors in the notes): p.192 prints spread 4's break-even as 18.1% and then "18.0%" on the same page; p.196–197 prints the spread-6 gamma/edge denominator as 2.00 where 2.90 is needed for the printed −19.3; Fig 18-7 header says July 27 while the text says July 17. The notes record each of these accurately.

## Template-section audit

Required per chapter: Thesis · Key claims · Formulas · Procedures · Evidence · Applicability · Disagreements; per file: Cross-chapter synthesis · Open questions.

| File | Cross-chapter synthesis | Open questions | Chapters missing sections |
|---|---|---|---|
| part1-ch01-06 | present | present | Ch. 1: Procedures, Evidence · Ch. 2: Formulas, Evidence · Ch. 3: Formulas, Procedures (five steps are inside Key claims), Evidence · Ch. 5: Formulas (carry formula sits under "Procedure") · Ch. 6: Formulas, Procedures. Ch. 4 is complete. |
| part2-ch07-11 | present | present | Ch. 8: Formulas. Ch. 12 opener is a stub with no sections (chapter continues in part 3). Ch. 7, 9, 10, 11 complete. |
| part3-ch12-14 | present | present | Ch. 12: Procedures, Evidence · Ch. 13: Formulas, Procedures, Evidence · Ch. 14: Formulas. |
| part4-ch15-18-app | present | present | Ch. 16: written as a deliberate "brief" (Summary + Applicability only) — no Thesis / Key claims / Formulas / Procedures / Evidence / Disagreements · Ch. 17: Formulas · Ch. 18: Procedures · Appendices A–F have no template sections (reference material). Ch. 15 complete. |

None of the missing sections hides a factual claim that lacks a page tag; the omissions are structural. Ch. 1–3 and Ch. 16 are the ones a reader is most likely to notice.

## Overall confidence

High. 112 of 119 checked items are confirmed verbatim or numerically against the OCR source, on the exact cited page; the single WRONG item was a 5-vs-8 OCR digit in a figure that the notes had transcribed faithfully from a garbled table, and it is now corrected with a reconstruction note. No page citation was off. The six UNVERIFIABLE items are all fractions or formula glyphs that the OCR destroyed, all were already flagged `[OCR uncertain]` in the notes, and none of them is load-bearing for a desk rule (the decision-relevant claims — √time/256-day scaling, Greek behaviour into expiration, the four (gamma, vega) families, the vertical-spread ATM rule, the margin-for-error and sizing examples, the Ch. 14 weighting tables and 25–75% implied blend, the early-exercise conditions, the index-bias section, the .84 → 5.00 gap example, the S&P skew/kurtosis statistics and the Parkinson .601·ln(H/L) estimator — are all CONFIRMED). The eval answers sampled (20 across the four files) match the source without exception. The distillations can be cited as-is; the residual risk is in OCR-lost tables (Fig 6-24/25/28, 8-20 partial, 9-1..9-15, 11-4/5, 13-7, 14 charts, 17-6, 18-1..3, Appendix C/E), which the notes already describe as reconstructed or unreadable.
