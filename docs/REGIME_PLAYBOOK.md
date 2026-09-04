# Regime Playbook — discretionary options on thinkorswim with the Simpler library, SpotGamma and ORATS

*2026-08-27. Built from `domains/technical-systems/simpler/ATLAS.md`, the 18 course distillations in `courses/`, `simpler-spotgamma-course-notes.md` (cited `[SG-notes §x]`), `skills/spotgamma/` (`[SG-skill …]`), `skills/orats/SKILL.md` (`[ORATS skill]`), `sources/orats/DASHBOARD_INDICATOR_CATALOG.md` (`[ORATS catalog §x]`) and `docs/QUANT_DESK_PROGRAM.md` (`[QDP §x]`). 0DTE is parked (§7).*

## 0. How to read this

Every rule carries a pointer to where it was taught; a rule with no pointer does not exist in the library. ⟨synthesis⟩ marks the writer's joining of two taught pieces that no instructor joined; ⚠ marks a contradiction with both values shown; [claimed] marks a vendor number nobody has audited. The Simpler material is many instructors, several years and three or four incompatible profit-target conventions, so this document does not pretend they agree — it picks a default, shows the alternatives, and §9 lists what to measure before trusting any of it. Squeeze Ultra is one row of the matrix, not the matrix; the problem the playbook solves is "which Simpler setup and which option structure belong to *this* environment."

**Standing rules — apply in every regime**

| Rule | Value | Source |
|---|---|---|
| Risk per trade | ≤ 2% of NLV (default here) ⚠ 5% "and bigger" in Carter's plan; 2% → 5% by adding (2026 checklist); 2–5% Shames; Purdy's math: 5% is ruin-free only above ≈ 63% win at 1:1 | [SG-notes §D] ⚠ [courses/sandbox-strategy.md §5] [courses/scanner-watchlist-building.md §2] [courses/true-momentum-pro.md §5] [courses/austin-mentorship-q4-2022.md §5] |
| Earnings veto | No new swing position whose life spans a report; never a ratio/fly in the "rising-IV series"; candidates need `er_days > 14`; exit before the binary (Squeeze Intel forces grade F at `er_days ≤ 2`). ORATS: `wksNextErn` + `nextErnTod` (nextErn is dead) | [courses/henry-butterfly.md §2c] [QDP §2] [ATLAS §3] [ORATS skill gotcha 3] |
| No naked short options | Never > 3 shorts per long, and cap them; naked rejected except cash-secured puts to acquire stock | [courses/henry-butterfly.md §2a] [courses/weekly-wires.md §6] |
| Partials | Index: ⅓ at 1.5 ATR, ⅓ at 2.5 ATR or 1.618 ext, rest on momentum warning; Small Lot: half at 1 ATR, rest at 2; Gambell: half at ~50% of credit | [SG-notes §A] [courses/small-account-growth.md §4] [courses/voodoo-lines.md A4] |
| "Still true?" | Stop = the conditions that got you in are no longer true; hard version = 2 closes against the daily 21 EMA; intraday = ATR(9, 2.9, EMA, modified) trail on 2m | [SG-notes §A, §D] |
| Portfolio stop | 5% below Monday NLV, recomputed daily; hit → flat for the week ⚠ 15% from peak, flat 24 h | [courses/weekly-wires.md §5] ⚠ [courses/small-account-growth.md §4] |
| Journal | Grade plan adherence, never P&L; 25-trade blocks before changing a variable; halve size/double stop if a block fails | [courses/ai-bonus-workshops.md §2 (/debrief, 41)] [courses/trade-psychology.md §3] |
| Event days | Skip overnight condors through CPI/PPI/Fed; Fed week day-trade only Mon–Thu; witching weeks defensive or flat | [courses/quick-hits.md §3] [courses/austin-mentorship-q4-2022.md §7a] [courses/true-momentum-pro.md §5] |
| Price of vol = implied vs *forecast*, not IV vs its own history | Buy premium when implied < your forecast of realized vol over the option's life, sell when implied > forecast; "the whole game is future vs implied." An IV percentile/rank (`ivPct1y` 69/29) is a prior on where the forecast might sit, never the gate — an instrument at a persistently high IV rank can still be cheap versus forecast. Desk gate = `iv30d/orFcst20d` (> 1.15 sell / < 0.85 buy). **Circularity caveat:** ORATS `orFcst20d` already blends IV–HV relationships and sector vol into the realized forecast, so the ratio is not a pure IV-vs-HV test; keep `iv30d/orHv20d` beside it and read the two together | [Natenberg p.87 (75) → domains/options-pricing-greeks/books/natenberg-part1-ch01-06.md] [Natenberg p.270–272 (261–263), p.291 (282) → domains/options-pricing-greeks/books/natenberg-part3-ch12-14.md] [ORATS methodology §8 via natenberg-part3-ch12-14.md Ch.14 Applicability] ⟨textbook check 2026-08-27⟩ |
| Size by margin for error, not by contracts per capital | Capital (2% / 1 per $20K) caps the *outer* size; the *inner* size is set by how far volatility can move before the position loses: margin = break-even (implied) vol of the structure − forecast (`orFcst20d`), in vol points. "The size of a trader's positions should depend on the riskiness of the positions … how much can go wrong without the strategy turning against the trader." A one-point cushion "is no margin for error at all." Worked shape: 1½-pt cushion → 5×10; 10-pt cushion → 50×100 (§8) | [Natenberg p.144 (133), p.197–198 (187–188) → domains/options-pricing-greeks/books/natenberg-part2-ch07-11.md] [Natenberg p.91 (79) → domains/options-pricing-greeks/books/natenberg-part1-ch01-06.md] ⟨textbook check 2026-08-27⟩ |

## 1. Regime detection — the environment taxonomy

Five axes, each with a reading you can take before 8:30 CT. The library never assembles them into one card; the card at the end of this section is ⟨synthesis⟩ of parts that are each taught.

### 1a. Direction / trend

| Reading | Bull | Bear | Neutral | Source |
|---|---|---|---|---|
| Ultra stack (D and W) | EMA8 > 13 > 21, EMA13 and EMA21 rising | EMA8 < 13 < 21, both falling, **and close ≤ SMA50** (asymmetric gate) | otherwise | [indicators/squeeze-ultra.md §3] [SG-notes §A] |
| Big 3 stack | 2022: 5>8>21>34>55>89 + ADX > 20, +DI > −DI, confirmed on the TF above; 2024: 8 EMA>21 EMA>50 SMA>200 SMA, price above all three and above the ATR stop, score +12 | mirror, score −12 ⚠ cheat sheet requires ADX < 20 for sells | score between | [courses/big3-signals-and-squeeze-masterclass.md §2a, §2c, §12] |
| Carter checklist | 8>21>34>55 on daily, price > 34 ⚠ > 55 (same document) | mirror | — | [courses/scanner-watchlist-building.md §2, §12] |
| TM Score (Shames) | ≥ 75 "Bull", ≥ 100 "Max Bull"; slow line sloping up, both lines > 50 | ≤ −75 / ≤ −100 | −44…44 gray; 45–74 "neutral-bull" | [courses/true-momentum-pro.md §2f, §2h] |
| Trend flip | — | 2 consecutive daily closes below the 21 EMA = down until 2 closes back above; 8 crossing under 21 = "another dagger" | — | [courses/small-account-growth.md §2a] [courses/weekly-wires.md §2b] |
| Sushi zone (pullback state) | price between the 8/13/21 EMAs with the stack intact = Ultra buy zone; Shames: 10 EMA ± 0.33 ATR (score ≥ 95) or 20 EMA ± 0.45 ATR (75–94) | mirror = kickback into falling MAs | — | [courses/scanner-watchlist-building.md §3] [courses/true-momentum-pro.md §3] |
| Extension | not > 2 ATR above the daily 21 EMA (no entry); Top Hat = high above the 2.5-ATR Keltner on D, W and M at once = exhaustion, hedge/take profit | mirror (Bottom Hat) | — | [courses/austin-mentorship-q4-2022.md §2b] [indicators/top-hat.md §1] |
| Trend Rotation (Sandbox daily chart) | M/W/4D/3D/2D/D MACD(3,10) slots; "when the 3D is above zero, much safer to buy the dip"; 30M chart: daily 5/8/21 stacked, 8×15m > 21×30m, 20-min rotation above zero | mirror | MAs crossed = "mixed" → condors | [courses/sandbox-strategy.md §3] |
| SPX vs 21 EMA for level trades | above daily 21 EMA → sell puts at weekly L1/L2; above weekly 21 EMA for monthly levels | below → sell calls at H1/H2 | — | [courses/weekly-wires.md §2b, §3] |
| Internals (day type) | $TICK > 0 all first 30 min = walk-up; 5-SMA of 5m $TICK ≥ +300 steady / +500 strong; $ADD new highs; VIX at lows | mirror = walk-down (>1% day, gap doesn't fill, persistent internals) | mixed = range day: fade lines at 8:45/9:20, dead after 10:30 | [courses/voodoo-lines.md A2.4] [courses/sandbox-strategy.md §4] |
| Breadth (Shames) | $SPXA50R above its hourly 200 SMA; first test of W50/D200 in a trend usually holds | break of that 200 SMA = end of rotation, all-red tape | — | [courses/austin-mentorship-q4-2022.md §7a] |

### 1b. Volatility regime

| Reading | Buckets and what they switch | Source |
|---|---|---|
| VIX level | < 20: iron flies/condors allowed ("VIX < 20" gate); > 20: "moves can be crazy," 30M usually in downtrend; > 25: daily Keltner ×3.0 instead of ×2.0, Allison's stop = full first-bar range; Shames: 20 = buy zone / 35 = sell zone, 21 bull trigger, 23 bear trigger, 26 "mini panic"; VIX outside its daily upper Bollinger = extended | [courses/sandbox-strategy.md §3] [courses/quick-hits.md §2] [courses/small-account-growth.md §2d] [courses/austin-mentorship-q4-2022.md §8] [SG-notes §D] |
| Term structure | ORATS `contango` = slope of ATM ex-earnings IVs < 45 DTE: > 0 normal, < 0 backwardation (stress), collapse toward 0 vs its 10-day MA = warning. VIX3M/VIX ratio is not in the library ⟨synthesis⟩ — use `contango` sign as the taught-adjacent field | [ORATS methodology §4] |
| IV rich / cheap | `iv30d / orFcst20d` > 1.15 rich (sell), < 0.85 cheap (buy); `ivPct1y` > 69 red / < 29 green (the only coded IV rule in the library, 252-day percentile; "IV%" labels elsewhere are IV *rank* ⚠) | [ORATS skill] [indicators/iv-percentile.md §3] [ATLAS §4] |
| Falling vs rising vol | Shames: slow directional chart + falling vol → credit spreads/flies; fast chart + rising vol → debit spreads/delta-70 singles; Bruce: calendars when vol low, condors when vol high; Sam: calendars when VIX nearer 20 than 35 | [courses/true-momentum-pro.md §6] [courses/austin-mentorship-q4-2022.md §6] |
| Realized vs implied | VRP = `iv30d` vs `orHv20d` (inverted = long premium favorable); compression proxy `orHv5d / orHv90d` low; Squeeze Intel `iv_hv` | [SG-skill levels.md §3] [ORATS catalog §4] |
| Natenberg's six vol readings (the "practical approach" — the single ratio above is reading 4 alone) | (1) **long-term mean** = `orFcstInf` (ORATS 2y mean-reversion target); (2) **recent HV vs the mean** = `orHv20d / orFcstInf` (< 1 → vol below its mean, "fairly certain it will eventually rise"; > 1 → will fall); (3) **HV trend** = sign of `orHv5d − orHv20d` (and `orHv20d − orHv60d`); (4) **IV level and trend** = `iv30d` vs `orFcst20d` and its 10-day change; (5) **duration** = match the HV window to the option's life (0–5 DTE → `orHv5d`/`orHv10d` + VIX1D; 20–45 DTE → `orHv20d`/`orFcst20d`; > 90 DTE → `orHv252d`/`orFcstInf`); (6) **stability** = `volOfVol` (cone width): wide → butterflies or small size, narrow → straddle/strangle family acceptable. Worked reading: HV above mean and falling, IV above HV and falling → "a short volatility position (negative gamma/negative vega) is strongly indicated"; HV above mean but *rising* with IV rising → no position. Note: ORATS has no `orHv50d`; the 50-day window is `orHv60d` | [Natenberg p.284 (275), p.288–289 (279–280), p.291–293 (282–284) → domains/options-pricing-greeks/books/natenberg-part3-ch12-14.md] [ORATS skill fields.md: orFcstInf, orHv{N}d, volOfVol] ⟨textbook check 2026-08-27⟩ |

### 1c. Dealer gamma regime (SpotGamma)

| Reading | Rule | Source |
|---|---|---|
| Index regime | spot above Zero Gamma **and** VT → positive gamma: mean reversion, pins, credit; below → negative: expansion, momentum, debit; between VT and Zero Gamma = undecided, wait for the open | [SG-skill SKILL.md §1, §2] |
| VT statistic | SPX open above VT → 5-day RV avg 13%; below → 18% [claimed] | [SG-skill levels.md] |
| Stock regime | above Hedge Wall → mean reversion; below → momentum; Hedge Wall rolling lower overnight = support weakened | [SG-skill levels.md] [SG-notes §B] |
| Overnight shifts = bias | Call Wall / Key Gamma up = bullish; Call Wall or VT down = bearish; Put Wall up = bullish; real-time HIRO overrides the shift | [SG-skill workflow-daily.md pre-market 3] [SG-notes §B CS4] |
| Net GEX sign / Gamma Notional | negative → "vol high," expect expansion | [SG-notes §B CS1] |
| Combos / Large Gamma | intraday ladder; more important than the walls "in the middle of a normal range"; walls take over in high vol | [SG-skill levels.md] |
| Pin vs pop | 2:00–3:30 ET: net positive 0DTE gamma at the biggest strike → pin; negative → pop, dealers chase into the close | [SG-skill SKILL.md §1] |
| HIRO gate | ≈ +5B S&P → no shorts; large negative → no longs; MID-side prints ignored; 0DTE-driven HIRO unstable | [SG-notes §B SGB p47] [SG-skill SKILL.md §1] |

### 1d. Market phase

| Phase | Checkable definition | Source |
|---|---|---|
| Squeeze-on (compression) | BB inside KC on the traded TF; Ultra tiers ×1.0 high / ×1.5 mid / ×2.0 low; **ideal = tier 2 only** (BB between KC 1.0 and 1.5) + stack; 3–5 red dots before positioning; "triple" = stock + sector ETF + index squeezing | [indicators/squeeze-ultra.md §3] [courses/quick-hits.md §3] [courses/triple-squeeze-pro.md §2a] |
| Fired / expansion | first bar out of squeeze; direction = histogram sign; Momentum Continuation bars (BB touch ≤ 5 bars, volume > SMA50, MACD hist ≥ 0); "8–10 bars" rule of thumb ⚠ Stats Ultra SPX daily avg run 7, avg squeeze length 5 | [ATLAS §3, §5] [indicators/momentum-continuation-reversal.md §3] |
| Trending | HH/HL, ADX > 25, oscillators pinned; TM "Extreme" (both lines > 70 / < 30); HiLo pinned to 80/20; price riding the upper BB with MACD crossed up | [courses/small-account-growth.md §2a, §2b] [courses/true-momentum-pro.md §2f–g] |
| Chop / range | ADX < 20; sideways 50/200 SMA; TM neutral (flat slow line, lines crossing); HiLo ping-pong 20↔80; SPX weekly closes inside H1/L1 58% and inside H2/L2 83% [claimed, tool output]; squeezes between H1/L1 "good" ⚠ Layup 2015: mid-channel squeezes fizzle | [courses/small-account-growth.md §2a] [courses/true-momentum-pro.md §2e] [courses/sandbox-strategy.md §8, §3] ⚠ [courses/layup-strategies.md §12] |
| Momentum (Monster Momo) | blue/yellow bars on daily and 30M; grey = no momo; "30M is the key time frame"; 6 daily momo bars = long in the tooth | [courses/monster-momentum.md §2.3, §3.1] |

### 1e. Calendar

| Item | Rule | Source |
|---|---|---|
| OPEX week | sideways pre-OPEX, expansive post; monthly expiration week "tends to grind higher"; witching weeks defensive/flat; Key Delta Strike ITM at expiry → post-OPEX reversal risk; > 20% of gamma expiring = watch | [SG-skill SKILL.md §1] [courses/voodoo-lines.md A7] [courses/true-momentum-pro.md §5] [SG-skill levels.md] |
| FOMC / CPI / PPI | no overnight ICs through them; day-trade only into Fed; "don't fight the Fed" | [courses/quick-hits.md §3] [courses/austin-mentorship-q4-2022.md §7a] |
| Earnings | `er_days` (Squeeze Intel), `wksNextErn` + `nextErnTod` (ORATS); ≤ 2 days = F; ≤ 14 days = no A/B+ [claimed pattern] | [ATLAS §3] [ORATS skill] |
| VIX expiration (Wed) | mentioned once (Henry, 5/15/23) with no rule — silent ⟨synthesis: treat as an event day for index premium⟩ | [courses/voodoo-lines.md A9] [SG-notes §F] |
| Mid-month | prune on 2nd/3rd Fridays, ≥ 70% cash into Monday; markets tend to drop early-week mid-month; 3rd week of February weakest [claimed] | [courses/small-account-growth.md §4] |

### Morning regime card (fill before 8:30 CT) ⟨synthesis of the five axes⟩

```
DATE ____  Product ____ (SPX / stock)              Calendar: OPEX wk? __ FOMC/CPI? __ VIXexp? __  er_days ____ wksNextErn ____
DIRECTION  D stack (8/13/21 order, 13&21 slope) ____  W stack ____  close vs SMA50 ____  2-close flip vs D21? ____
           B3 score D ____ W ____   TM score D ____ W ____   3D rotation sign ____   8x15m vs 21x30m ____
           extension: (close − D21)/ATR14 = ____ (>2 = no entry)   Top/Bottom Hat? ____   distance to 52w high ____%
INTERNALS  first-30-min $TICK sign ____  5-SMA(5m TICK) ____  $ADD ____  VIX vs yday ____  → day type: normal / walk-up / walk-down
VOL        VIX ____ (<20 / 20–25 / >25)   contango ____ (sign, vs 10d MA)   iv30d/orFcst20d ____   ivPct1y ____ (prior only)   iv30d/orHv20d ____
VOL-6      (Natenberg) 1 mean orFcstInf ____   2 HV/mean orHv20d/orFcstInf ____   3 HV trend sign(orHv5d−orHv20d) ____   4 IV lvl+trend iv30d ____ Δ10d ____
           5 DTE bucket ____ → HV window (0–5: orHv5d/10d+VIX1D · 20–45: orHv20d/orFcst20d · >90: orHv252d/orFcstInf)   6 stability volOfVol ____ (wide → flies/small; narrow → straddle-family OK)
           margin for error = structure break-even IV − orFcst20d = ____ vol pts → size (§8)
GAMMA      spot vs ZeroGamma ____ vs VT ____ (stock: vs Hedge Wall ____)   net GEX sign ____   overnight shifts: CW __ PW __ VT/HW __ KG __
           ladder: CW ____ Combo1 ____ Combo2 ____ KG ____ LG1–4 ____ PW ____   SG 1-day move ± ____   HIRO at 8:45 ____ (0DTE-driven? __)
PHASE      squeeze tier on D ____ (ideal arrow? __)  195m/78m/30m tiers ____  fired? bars since ____  histogram sign ____  Momo bars D/30M ____
           QP weekly H2 ____ H1 ____ open ____ L1 ____ L2 ____   daily H2/L2 ____   inside H1/L1 now? ____
REGIME ROW (from §2) ____________________   candidate systems ______________   structure ______________   size ____%
```

The VOL-6 line is Natenberg's six-question "practical approach" mapped to ORATS fields (§1b last row) [Natenberg p.291 (282) → domains/options-pricing-greeks/books/natenberg-part3-ch12-14.md]; the margin-for-error line is the §0 sizing rule [Natenberg p.197–198 (187–188) → domains/options-pricing-greeks/books/natenberg-part2-ch07-11.md]. Aronson's caution applies to the whole card: a human cannot combine more than ~3 variables configurally, so the card is filled by hand but *scored* by the §11 rule table, never by feel [Aronson p.58–61 (42–45) → domains/backtesting-and-validation/books/aronson-part1-ch01-04.md].

## 2. The master matrix

Row keys are reused in §2a (setup and structure) and §2b (levels, pricing, management). DTE and strike rules are as taught; where a row has no taught structure, the cell says so.

### 2a. Setups and structures by regime

| # | Environment | Primary setup (instructor) | Secondary | Structures ranked | DTE | Strike rule |
|---|---|---|---|---|---|---|
| 1 | **Bull trend + positive gamma** (stack up, spot above VT/ZG, VIX < 20) | Big 3 buy-the-dip at the daily 21 EMA only with a buy signal (Horton) [courses/big3-signals-and-squeeze-masterclass.md §3]; Weekly Wires ATM PCS on weekly/monthly L1 tests above the 21 EMA (Carter) [courses/weekly-wires.md §3a] | Shames Trend-Buy bubble at 10/20 EMA, score ≥ 75 [courses/true-momentum-pro.md §3]; Triple Squeeze 5-EMA accumulation [courses/triple-squeeze-pro.md §3] | 1 ATM PCS; 2 delta-70 call; 3 call fly centred at resistance ("slow chart + falling vol → credit") [courses/true-momentum-pro.md §6] | PCS 15–30; singles 30+ (daily), 45/21 (Shames) [courses/weekly-wires.md §3a] [courses/big3… §6] | PCS short ATM at the level (Carter) or at the gamma/Combo level below spot (Gambell); Δ50 short / Δ30 long variant [courses/weekly-wires.md §3a] [SG-notes §B] |
| 2 | **Bull trend + negative gamma / high vol** (stack up but spot below VT, or VIX > 25) | Monster Momo: daily MOMO bars → 30M GBTS entry (Carter) [courses/monster-momentum.md §3.1]; Ultra fire "most trustworthy in negative gamma" [SG-skill SKILL.md §2] | Layup: Channel% ≥ 90 on 21d and 252d + intraday volume > 100% pace [courses/layup-strategies.md §3] | 1 ITM delta-70 call (roll up after a double); 2 CDS D60–70/D20–30 ("fast chart + rising vol → debit"); 3 stock/futures with ATR trail [courses/monster-momentum.md §4, §6] [courses/austin… §6] | 30–45 (Ultra "ok to 60"); Momo calls 1–5 wks; CDS 10–28 [SG-notes §A] [courses/austin… §6] | slightly ITM ≈ Δ70–77; CDS long at support, short at resistance / Call Wall [courses/layup-strategies.md §6] [courses/true-momentum-pro.md §6] |
| 3 | **Bull pullback (sushi zone)** in an intact trend | Ultra: GTC ladder through the 8/13/21 zone, don't wait for the 21 [SG-notes §A]; Momo GBTS: grey bars into 8/21 EMA or the 50–61.8% pocket while the daily stays MOMO [courses/monster-momentum.md §3.1] | Big 3 dip only while the buy signal prints [courses/big3… §3]; Small Lot squeeze pullback within 10% of the 52-wk high [courses/small-account-growth.md §2b] | 1 ≥ 30-DTE slightly-ITM call laddered; 2 ATM PCS 30 DTE; 3 CDS Δ40/Δ20 30 DTE [SG-notes §A] | 30–60 [SG-notes §A] | Δ70 at the zone; PCS ATM; CDS Δ40/Δ20 [SG-notes §A] |
| 4a | **Squeeze-on, bull-biased** (tier-2 compression, stack up) | Ultra ideal bull arrow; Big 3 A+ white dot (+12 ⚠ +15 in code); Triple Squeeze stack red on stock + sector + index [indicators/squeeze-ultra.md §3] [ATLAS §3] [courses/triple-squeeze-pro.md §2a] | Small Lot "squeeze within 10% of 52-wk high, indexes also squeezing"; scanner: sushi zone + ≥ 80% of 52-wk range [courses/small-account-growth.md §2b] [courses/scanner-watchlist-building.md §7] | 1 ≥ 30-DTE ITM call; 2 ATM PCS + small OTM CDS combo ("3 ATM PCS ≈ 1 ATM call"); 3 CDS Δ40/Δ20; legacy delta-90 call 30 DTE + delta-30 calls 90 DTE [SG-notes §A] [courses/triple-squeeze-pro.md §6] [courses/quick-hits.md §6] | 30+ daily; 10–15+ 4h; 5–10+ 1h–15m; Triple Squeeze 1–8 DTE weeklies [courses/big3… §6] [courses/triple-squeeze-pro.md §6] | ITM delta 70; PCS ATM; CDS OTM toward the next wall; wait for the pullback into the zone rather than the release [SG-notes §A] |
| 4b | **Squeeze-on, bear-biased** (8<13<21 falling, close ≤ SMA50) | Ultra ideal bear; Big 3 A+ bear (−12) with price within −1 ATR of the 21 EMA and histogram dark-blue/red [indicators/squeeze-ultra.md §3] [courses/big3… §2b] | Shames: TM slow line down, kickback sells; Triple Squeeze downtrend chart (short the trailing 34-bar/3D/8D highs) [courses/true-momentum-pro.md §2f] [courses/triple-squeeze-pro.md §2c] | 1 PDS D60–70/D20–30; 2 long put delta 70 30+ DTE; 3 ATM CCS [courses/austin… §6] [courses/big3… §6] | 30+ daily; 10–28 PDS | put delta 70 ITM; CCS short strike ATM at the level / Call Wall [courses/weekly-wires.md §3b] |
| 4c | **Squeeze-on, neutral** (compression, no stack, TM neutral) | Big 3 neutral = "no trade (or an iron condor to profit from the chop)"; Shames neutral → HiLo thrust or credit/IC menu [courses/big3… §3] [courses/true-momentum-pro.md §6] | Sandbox: squeezes between H1/L1 resolve to H2/L2 — wait for the fire ⚠ Layup: mid-channel squeezes fizzle [courses/sandbox-strategy.md §3] [courses/layup-strategies.md §12] | 1 IC at H2/L2; 2 ATM iron fly "in the absence of directional signs, coupled with S/R and open interest"; 3 reverse IC as a vol buy only if IV cheap [courses/options-flow-secrets.md §6] [courses/small-account-growth.md §6] | weekly (Thu→Tue) or 10–14 | IC shorts at QP H2/L2 or delta 30; iron fly centred at Key Gamma [courses/sandbox-strategy.md §3] ⟨synthesis: KG centre⟩ |
| 5 | **Squeeze fired / expansion** | Momo continuation: hold while bars blue and 8 EMA rising; add only on GBTS [courses/monster-momentum.md §4, §3.1]; Ultra scale-out ladder [SG-notes §A]; Sandbox "never fight the squeeze" — a fired 30M goes to 2H/4H H2/L2 [courses/sandbox-strategy.md §3] | Big 3: ride to the +3 ATR line (2024) ⚠ +2 (2022) [courses/big3… §4, §12] | 1 keep the existing structure; 2 new adds as ATM calls 1–5 wks after a squeeze→MOMO; 3 CDS toward the target [courses/monster-momentum.md §6] [courses/quick-hits.md §6] | as row 2 | roll up to the new ATM after the option doubles [courses/monster-momentum.md §4] |
| 6 | **Range/chop + low vol + positive gamma** | Sandbox QP + QH: level (L1/H1/L2/H2) + 20-min turn/cross, "fading, never chasing" [courses/sandbox-strategy.md §3]; Weekly Wires ATM PCS at L1 / CCS at H1 15–30 DTE [courses/weekly-wires.md §3] | Henry credit-open flies at Voodoo/gamma targets [courses/henry-butterfly.md §2]; Shames "messy → credit spreads, ITM flies, ICs, unbalanced flies" [courses/true-momentum-pro.md §6] | 1 IC at weekly H2/L2 Thu→Tue "in all market conditions"; 2 ATM PCS/CCS at L1/H1; 3 1/2/1 fly for credit at a level; 4 calendar if `contango` low (Bruce/Sam) [courses/sandbox-strategy.md §3] [courses/weekly-wires.md §3] [courses/austin… §6] | IC Friday expiry (weekly); spreads 15–30; flies ~50 (Henry) / ~30 (Carter) [courses/henry-butterfly.md §2c] [courses/weekly-wires.md §3d] | ATM at H2/L2; at H1 sell the CCS at H2 "for breathing room"; credit ≥ 25% of width; $10–25 wide [courses/sandbox-strategy.md §3] |
| 7 | **Range/chop + high IV** (VIX 20–30, `iv30d/orFcst20d` > 1.15, still above VT) | Bruce: iron condors when vol high (+53.85% example) [courses/austin… §6]; Kody: no squeeze → IC 10–14 DTE as wide as the expected move [courses/austin… §6] | Weekly Wires downtrend IC: PCS at L2, CCS at H1 [courses/weekly-wires.md §3c]; Quick Hits daily Keltner ×3.0 when VIX > 25 [courses/quick-hits.md §2] | 1 IC wings at ± expected move or QP H2/L2, whichever is wider ⟨synthesis⟩; 2 ATM PCS at L2 (trend rule); 3 BWB for credit | 10–14 (Kody) / weekly | shorts at EM or H2/L2; $25 wide on large accounts [courses/quick-hits.md §5] |
| 8 | **Bear trend + negative gamma (expansion)** | Big 3 bear A+ and STFR ("short the rally" to the 21 EMA with a sell signal) [courses/big3… §3]; Momo reversal down / yellow bars — "don't catch a falling knife" [courses/monster-momentum.md §3.1] | SG: below VT → bear put spreads [SG-skill levels.md]; Voodoo fireline break and retest short [courses/voodoo-lines.md C] | 1 PDS D60–70/D20–30; 2 long put delta 70; 3 ATM CCS at H1 / Call Wall; 4 short futures with ATR trail [courses/austin… §6] [courses/weekly-wires.md §3b] | 30+ swing; 10–28 PDS; CCS 15–30 | PDS long ITM / short at the Put Wall or −3 ATR line; CCS ATM at the rally level [courses/big3… §4] |
| 9 | **Bear pullback / rally into resistance** | Shames kickback to falling MAs; Horton STFR; Weekly Wires "moves into H1 and H2 sell call credit spreads" below the 21 EMA [courses/true-momentum-pro.md §2f] [courses/weekly-wires.md §3b] | Voodoo "kiss goodbye" retest-and-fail; LULU 3rd-close-below-treeline BWB [courses/voodoo-lines.md A9, B9] | 1 ATM CCS; 2 PDS; 3 bear BWB +1/−3/+2, Δ.30 body, net credit [courses/voodoo-lines.md B6] | 15–30 CCS; BWB to next monthly | CCS short ATM at H1 (add a second at H2, manage separately); never sell CCS on declines to L1/L2 [courses/weekly-wires.md §3b] |
| 10 | **Post-event vol crush** | Vanna: IV falls → dealers buy = mechanical bid [SG-notes §B VGC]; Momo: earnings gap with daily MOMO → buy the daily dip ~37 DTE (RGTI) [courses/monster-momentum.md §3.1]; Layup: "blow through the expected move then return by expiration" [courses/layup-strategies.md §1] | Henry: series after the report is tradable for ratio/flies [courses/henry-butterfly.md §2c]; ORCL post-earnings PCS [courses/monster-momentum.md §9] | 1 PCS on support once IV re-inflates vs forecast; 2 ITM call on GBTS if MOMO; 3 credit fly at the post-gap magnet | 30–45 | PCS short at Put Wall / gap low; fly body at Key Gamma |
| 11 | **Pre-earnings** | The only OTM buy Carter allows: "a price and IV run" into the report [courses/options-flow-secrets.md §6]; Henry "run into earnings": calls ~10 min before Friday close at a Fireline test, exit at the next line on the first 15-min sell [courses/austin… §2c] | Allison double-debit BWB for event vol; Voodoo LULU: vertical + IC around the report; Chris halves size on earnings [courses/small-account-growth.md §2d] [courses/voodoo-lines.md B9] [courses/austin… §5] | 1 flat; 2 small OTM call (earnings only, half size); 3 event BWB — no swing squeeze entries within 14 days [QDP §2] | week of the report | OTM; exit before the print unless the structure is an event structure |
| 12 | **OPEX week / pin** | SG: sideways pre-OPEX, expansive post; pin at Key/Absolute Gamma; Key Delta ITM → reversal after [SG-skill SKILL.md §1, levels.md]; Henry witching iron fly + 1/3/2 ratio flies ("high-probability lotto tickets") [courses/austin… §6] | NFLX max-pain iron fly (JC) [courses/voodoo-lines.md B9]; Carter: exit swing credits Wednesday of expiry week, never hold to expiration day [courses/weekly-wires.md §4] | 1 close/roll swing credit spreads by Wed; 2 iron fly at the Key Gamma strike for credit; 3 1/3/2 put fly for credit (3905/3900/3895 @ −2.85) [courses/austin… §9] | 0–3 (parked) / roll to next monthly | body = Key Gamma / max-pain / PPP ($100/$500/$1000) [courses/voodoo-lines.md B7] |
| 13 | **Backwardation / panic** (`contango` < 0, VIX > 30, below VT) | Sam: VIX 35 sell zone, day-trade only ("swing trading counter-trend rallies is for the birds"); Big 3 reversal checklist: weekly −2 ATR, then back above daily 21 EMA, sell signals cancelled, LTF buy signals, LTF squeezes — "oversold is not enough" [courses/austin… §7a] [courses/big3… §7] | Carter: gap-down to weekly L2 with 7.3% close-below odds → buy [courses/weekly-wires.md §9]; TICK ±1000 fade, 4.5-pt stop / 3-pt target / 25-min time stop [courses/austin… §4]; David Starr SPX put calendar on a fireline break (+246%) [courses/austin… §9] | 1 day trades only; 2 put calendar/diagonal (rising vol) ⚠ Sam: calendars belong near VIX 20 not 35; 3 PCS at weekly L2 only with QH turn + HIRO; 4 put BWB for credit (3610/3600/3595 @ 1.40) [courses/voodoo-lines.md B6] [courses/austin… §9] | intraday; calendars 30/60 | at L2 / Put Wall / weekly −2 ATR; go small when the larger-degree trend is against [courses/voodoo-lines.md B3] |

### 2b. Levels, pricing gate, management, avoid

| # | SpotGamma levels (strikes / targets / invalidation) | ORATS gate that must be true | Management / exit | Avoid |
|---|---|---|---|---|
| 1 | PCS short at Put Wall or Combo below spot; target/fly body = Call Wall or Key Gamma; expect the fire to stall at the first Large Gamma → ⅓ off there [SG-skill SKILL.md §2]; invalid = VT breach [QDP §4] | `iv30d/orFcst20d` > 1.15 for credit; if < 0.85 switch to CDS/single; `er_days` > 14; `contango` > 0 [QDP §2, §4] | PCS GTC at 80% of max profit ⚠ 70% (workbook) ⚠ 40–50% (Sandbox/Gambell); exit Wed of expiry week / 3 DTE; calls ⅓/⅓/⅓ ladder [courses/weekly-wires.md §4, §12] [SG-notes §A] | entries > 2 ATR above the 21 EMA; buying calls at H2 ("94% lose"); long straddles [courses/austin… §2b] [courses/sandbox-strategy.md §1] [SG-skill SKILL.md §2] |
| 2 | Below VT/Hedge Wall walls "melt like buttah" — Call Wall = speed bump not target; HIRO must agree with the fire; targets 1.5/2.5 ATR then next wall [courses/monster-momentum.md §3.2] [SG-skill workflow-daily.md] | `iv30d/orFcst20d` < 1.0 preferred; `ivPct1y` < 69; VRP inverted acceptable for long premium [SG-skill SKILL.md §2] | hold while 8 EMA rises and bars stay blue; exit on grey + red arrow + 8 EMA flattening; roll after a double; Momo holds through 3 ATR ⚠ Ultra scales at 2.5 [courses/monster-momentum.md §4] [ATLAS §4] | any short premium (naked, tight IC, 0DTE credit inside the 1-day move); fading; QP fades ("DEATH to QP/QH" on walk days) [SG-skill SKILL.md §2] [courses/sandbox-strategy.md §4] |
| 3 | buy zone ∩ Put Wall / Hedge Wall = highest-quality confluence; invalid = Hedge Wall rolls lower or Put Wall breached and held [SG-skill workflow-daily.md §7] [SG-notes §B] | ratio < 0.9 → long call/CDS; > 1.15 → PCS [QDP §2] | scale ⅓ 1.5 ATR, ⅓ 2.5 ATR or 1.618, rest on Early In/Out; failed squeeze → scratch on the snap-back; 2 closes below 21 EMA = out [SG-notes §A, §D] | buying the dip while 30M shows downside MOMO; after the buy signal is lost [courses/monster-momentum.md §3.1] [courses/big3… §3] |
| 4a | first target Key Gamma / Call Wall; in positive gamma take ⅓ at the first Large Gamma; in negative gamma expect the run; HIRO up on the fire; sector ETF and SPY between Put Wall and VT = "support" case [SG-skill SKILL.md §2] [courses/triple-squeeze-pro.md §10] | `orHv5d/orHv90d` low AND `orFcst20d/exErnIv30d` high ("cheap options into a coil"); `er_days` > 14 [ORATS catalog §4] | enter on arrow + zone; Big 3 stop = white dot lost and close < 21 EMA; failed squeeze scratch [SG-notes §A] [courses/big3… §4] | naked directionals without a squeeze; squeezes with no sector/index support; names well below their range ("overhead baggage") [SG-notes §A] [courses/triple-squeeze-pro.md §1] [courses/monster-momentum.md §3.1] |
| 4b | CCS short at Call Wall / Key Gamma; targets Put Wall then Hedge Wall (CS4 220 → 215) [SG-notes §B] | `slopepctile` high → puts already rich → PDS/CCS over long puts [ORATS methodology §5] | as 4a mirrored; −3 ATR target | shorting with index above VT and HIRO ≈ +5B [SG-notes §B] |
| 4c | IC wings outside Call/Put Walls, shorts at Combos; fly body at Key Gamma [SG-skill SKILL.md §2] | > 1.15 for the IC; reverse IC only < 0.85 | IC 50% of credit; exit on a 30M squeeze fire ("never fight the squeeze") [courses/sandbox-strategy.md §3–4] | directional guesses; "high compression precedes counter-trend moves" ⚠ "a squeeze is still a squeeze" [courses/voodoo-lines.md B2] [courses/scanner-watchlist-building.md §3] |
| 5 | positive gamma: stall at Large Gamma → partial; negative: run to the next wall; HIRO slope confirms [SG-skill SKILL.md §2] | for adds prefer spreads once IV rises (Shames) [courses/true-momentum-pro.md §6] | 2 bars of histogram colour change = final exit (Ultra); grey + red arrow (Momo); 8–10 bars ⚠ avg 7 [SG-notes §A] [ATLAS §5] | fading; chasing a fire you were not positioned for (Squeeze Intel drops `squeeze_fired_unfilled`) ⚠ Momo "early to MOMO 1–2 bars" [QDP §2] [courses/monster-momentum.md §3.1] |
| 6 | IC inside Call/Put Walls; PCS at Put Wall/Combo; fly body at Key Gamma; JC on his NQ loss: "had I watched the mag7 option flow on SG I wouldn't have fought this move" [courses/sandbox-strategy.md §9] | `iv30d/orFcst20d` > 1.15, `contango` > 0, VRP positive [QDP §4]; Low-Contango scan → prefer a calendar [ORATS catalog §3] | credit 40% of credit (Sandbox day) / 80% (WW) / 70% (workbook); IC 50% ⚠ 80%; uncle point ≈ 2× credit ($4 → $6 on $10 wide); QH turn against → out [courses/sandbox-strategy.md §4] [courses/quick-hits.md §4] | calls at H2; 2-SD condors ("risk 20 to make 1") ⚠ risk-gauge rungs 2–3 allow them; stop-limit orders on SPX spreads [courses/small-account-growth.md §6] [courses/options-flow-secrets.md §6] [courses/sandbox-strategy.md §6] |
| 7 | must be above VT; wings beyond walls; if VT breaks → row 8/13 | > 1.15 AND `contango` ≥ 0 (negative → row 13); `ivPct1y` > 69 | 50% of credit; walk-day exit; Kody locks at 70–80% [courses/austin… §4] | tight wings; long premium with rich VRP; naked |
| 8 | below VT; Hedge Wall rolling lower = support gone; targets Put Wall then Combo; HIRO negative; Call Wall = CCS strike [SG-skill workflow-daily.md] | `contango` < 0 confirms; `slopepctile` high → CCS/PDS rather than long puts | −3 ATR line; cover at weekly L2 ("ES closes outside L2 6%"); Momo green arrow on 30M = cover [courses/big3… §4] [courses/weekly-wires.md §9] [courses/monster-momentum.md §3.1] | buying dips; selling PCS at L1/L2 in a downtrend; swing shorts after three counter-trend rallies [courses/weekly-wires.md §3b] [courses/austin… §7a] |
| 9 | Call Wall / Key Gamma = CCS short strike; HIRO down at the level | as 8 | 80% (WW) / half at 50% (Gambell); Wed exit | shorting into extreme-up internals; HIRO ≈ +5B [courses/voodoo-lines.md A2.4] [SG-notes §B] |
| 10 | Put Wall / gap low = PCS strike; Key Gamma = fly body; overnight wall shifts set bias | wait for `iv30d/orFcst20d` back > 1.15 before selling; compare `impliedEarningsMove` to the realized `ernMv` [ORATS catalog §3] | standard credit targets | buying premium into the crush |
| 11 | Key Delta / expiring-concentration check | `impliedEarningsMove` vs `ernMv1..4`, `absAvgErnMv/impliedEarningsMove`; `wksNextErn`, `nextErnTod` [ORATS catalog §3] | half size; exit before the print | any swing spread spanning the report; squeeze entries inside 14 days |
| 12 | Key/Absolute Gamma = pin strike; > 20% gamma expiring = watch; Key Delta ITM = post-OPEX reversal [SG-skill levels.md] | `impliedMove` vs SG 1-day move | flies at target; close by settlement (Henry) [courses/henry-butterfly.md §4] | initiating pin trades after Friday; holding directional through Key Delta ITM |
| 13 | below VT: 18% RV regime; TICK < −1000 fades; weekly L2 / Put Wall; first test of W50/D200 [SG-skill levels.md] [courses/austin… §7a] | `contango` < 0; VRP inverted → long premium/calendars; `slopepctile` extreme | ATR trail 9 × 2.9; uncle point; 25-min time stop on fades | swing shorts into the third counter-trend rally; naked; tight ICs; premium selling below VT |

## 3. Structure reference

Each block: when (regime rows) · Greeks posture · construction as taught · strike placement with SpotGamma/QP/Voodoo · ORATS check · targets/stops · adjustments · worked example · failure modes.

### 3.1 Long call / long put (slightly ITM, ≥ 30 DTE)
| Field | As taught |
|---|---|
| When | rows 2, 3, 4a/4b, 5, 13 (puts); "no directional straight calls/puts without a squeeze" [SG-notes §A] |
| Greeks | long delta 70–77, long vega, theta paid; "prioritize high deltas, less important to maintain positive theta" [courses/true-momentum-pro.md §6] |
| Construction | ≥ 30 DTE slightly ITM, "ok to go out to 60" [SG-notes §A]; delta 70 at 45 or 21 DTE (Shames) [courses/true-momentum-pro.md §6]; delta ~0.77, 20–40 DTE (Layup) [courses/layup-strategies.md §6]; Big 3 DTE by TF: D 30+, 4h 10–15+, 2h–15m 5–10+, 5m 2–5+ [courses/big3… §6]; "ITM delta .70 calls = much of John's aggressive growth" [courses/options-flow-secrets.md §6] |
| Strike placement | entries laddered through the 8/13/21 zone; strike ≈ delta 70 at the zone [SG-notes §A]; Voodoo: buy ITM at a fireline hold (SPX 4100C @81.80 → 126.50 at the skyline) [courses/voodoo-lines.md B9] |
| ORATS | `iv30d/orFcst20d` < 0.9 (cheap) [QDP §2]; `ivPct1y` < 29 green [indicators/iv-percentile.md §3]; Layup ignores IV — add it ⟨synthesis⟩ |
| Targets / stops | ⅓ at 1.5 ATR, ⅓ at 2.5 ATR or 1.618, rest on Early In/Out; Small Lot: half at 1 ATR from the daily 21 EMA, rest at 2; take at least half at H1 (calls) / L1 (puts); time stop: not profitable 25% into the option's life → cut; stop "well before max loss" ($500 max → out at −$250) [SG-notes §A] [courses/small-account-growth.md §4] [courses/weekly-wires.md §4] |
| Adjustments | after a double, sell and roll up to the current ATM (FUTU 6.25 → 12.50) [courses/monster-momentum.md §4]; if a position hits 20% of NLV scale back to 15% [courses/small-account-growth.md §4]; "profit recycling": sell a further-out strike against it after a favourable move for a net credit [courses/small-account-growth.md §2d] |
| Worked example | stock $100, zone $96–93, $95 call Δ70 30 DTE @ $9.00 → GTC buys 6.20 / 5.15 / 4.10 + 3.00 for a flush through the 21 [SG-notes §A]; AZO SEP 680C Δ77, 37 DTE, 40–42 → LHF sell 45, marked 64.85 two days later [courses/layup-strategies.md §9] |
| Failure modes | positive-gamma stall at the first Large Gamma; IV crush after a fire; "death by decay" held sideways [courses/small-account-growth.md §1] |
| Natenberg check | **Greek family:** long option = +Γ / −Θ / +V (backspread family); **vol condition:** only when implied < forecast (`iv30d/orFcst20d` < 1) — "if implied volatility is low with respect to the expected future volatility, a trader will prefer to buy options" [Natenberg p.87 (75) → domains/options-pricing-greeks/books/natenberg-part1-ch01-06.md] [Natenberg p.170, 176 (160, 166) → domains/options-pricing-greeks/books/natenberg-part2-ch07-11.md]. A naked directional option has "very little margin for error" — when IV is not cheap, express the same delta as the buy-ATM vertical (3.2/3.3) [Natenberg p.209 (199) → …natenberg-part2-ch07-11.md]. The Δ70 label is an *implied* delta that moves with the vol input, and \|Δ\| ≈ P(ITM) is only an approximation [Natenberg p.113–114, 121, 131 (102–103, 110, 120) → …natenberg-part1-ch01-06.md]; at 20–40 DTE an ITM option's vega is smaller than ATM but "far from zero" — the Layup "decay is a non-issue" claim understates it [Natenberg p.126 (115) → …natenberg-part1-ch01-06.md]. If direction is the *sole* consideration, "he will usually be better off taking a position in the underlying" (3.11) [Natenberg p.138 (127) → …natenberg-part2-ch07-11.md] |

### 3.2 Call debit spread
| Field | As taught |
|---|---|
| When | rows 2, 3, 4a, 5, 10; "good, not great" setups and small accounts [courses/options-flow-secrets.md §6] |
| Greeks | long delta, vega ≈ small, theta near flat; "less affected by sideways movement" |
| Construction | Ultra: 30 DTE, buy ~Δ40 / sell ~Δ20 [SG-notes §A]; Shames: long D60–70 / short D20–30, 10–28 DTE [courses/austin… §6]; Small Lot: pay 20–30% of width ($2–3 on $10) [courses/small-account-growth.md §6]; Kody scalp: buy Δ60 / sell Δ30, 10–14 DTE at the 21 EMA [courses/austin… §3]; Quick Hits: debit spreads TOWARD the MA, never away [courses/quick-hits.md §3] |
| Strike placement | long at support, short at resistance = Call Wall / next Voodoo line / QP H1 [courses/true-momentum-pro.md §6] ⟨synthesis: Call Wall⟩ |
| ORATS | ratio < 1.0; compare width to `exErnIv × √(DTE/252) × price` so the target sits inside the expected move [QDP §2] |
| Targets / stops | 70% of width (WW, Voodoo: $10 wide → $7) ⚠ 50% of width (Small Lot) ⚠ journal ×1.4; stop 50% of debit (workbook); exit 3 DTE [courses/weekly-wires.md §4] [courses/voodoo-lines.md A4] [courses/small-account-growth.md §4] |
| Adjustments | none taught beyond exit at target |
| Worked example | NVDA 3/6/24: 100× 885/900 CDS + 100× 875/850 PCS; next day NVDA 904.98, CDS +$37,600 [courses/triple-squeeze-pro.md §6]; VRT Feb monthly $10-wide OTM ×2, $450 risk, $5 target [courses/small-account-growth.md §9] |
| Failure modes | needs direction *and* speed; SPX 4025/4050 "stupid trade" placed away from the MA [courses/quick-hits.md §9] |
| Natenberg check | **Greek family depends on which leg is ATM — the Greeks row above ("vega ≈ small, theta near flat") is wrong as a general statement.** Buy-ATM (long Δ50 / short Δ30) = +Γ / −Θ: "needs the move"; sell-ATM (long Δ70 ITM / short Δ50, identical by box arithmetic to the Δ50/Δ30 PCS) = −Γ / +Θ: "has time on its side … it just needs for the market not to fall." **Vol condition (the vertical-spread ATM rule):** "If implied volatility is too low, vertical spreads should focus on purchasing the at-the-money option. If implied volatility is too high, vertical spreads should focus on selling the at-the-money options" — the other leg is forced by the direction wanted. So `iv30d/orFcst20d` < 1 → buy Δ50 / sell Δ30 (this card); > 1 → the bull vertical is the ATM PCS (3.4) or the ITM Δ70/Δ50 CDS, not this card. Ultra's Δ40/Δ20 and Shames' Δ60–70/Δ20–30 both sit *away* from the ATM leg and leave the most-mispriced option (the ATM is "the most sensitive in total points to a change in volatility") on the table. ATM = strike nearest the *forward* (Δ50), not spot — on ≥ 60-DTE single names ORATS strikes-by-delta returns it. Verticals are the only spread that "remain bullish or bearish no matter how market conditions change" (no delta inversion) [Natenberg p.212, 214, 218–221, 240 (202, 204, 208–211, 231) → domains/options-pricing-greeks/books/natenberg-part2-ch07-11.md] [Natenberg p.117–121 (106–110) → …natenberg-part1-ch01-06.md]. Squeeze mapping ⟨synthesis⟩: row 4a "bullish, expecting little movement *yet*" → sell-ATM vertical; row 5 fired "bullish and expecting movement" → buy-ATM vertical — the playbook currently assigns the debit spread to both |

### 3.3 Put debit spread
| Field | As taught |
|---|---|
| When | rows 4b, 8, 9, 13; SG: bear put spreads below VT [SG-skill levels.md] |
| Construction | mirror of 3.2: long D60–70 / short D20–30, 10–28 DTE [courses/austin… §6]; "buy OTM put debit spread near A LARGE MAGNET" at a fireline with mixed internals [courses/voodoo-lines.md A6] |
| Strike placement | short strike at the Put Wall / Hedge Wall / −3 ATR line / next fireline [SG-notes §B] [courses/big3… §4] |
| ORATS | `slopepctile` high = puts rich → narrow the spread or use a CCS instead [ORATS methodology §5] |
| Targets / stops | 70% of width; cover at weekly L2; Momo green arrow on 30M = out [courses/weekly-wires.md §4, §9] [courses/monster-momentum.md §3.1] |
| Worked example | COIN 240/255 PDS @5.25 after daily/4h/2h red reversal arrows [courses/monster-momentum.md §9]; META 140/155 PDS 3.59 → 11.41 (+218%) on a base breakdown below $157 [courses/austin… §9] |
| Failure modes | vanna rally when IV falls; a "put vanna rally" at OPEX (CS1) [SG-notes §B] |
| Natenberg check | Mirror of 3.2. **Vol condition:** IV cheap → buy the ATM put, sell the OTM put (his bear put spread example: buy the 100 put, sell the 95 put, pay ≈ 1.90 for 2.04) = +Γ / −Θ; IV rich → sell the ATM leg = ATM CCS (3.5) or ITM put spread (long Δ70 / short Δ50) = −Γ / +Θ [Natenberg p.218, 221 (208, 211) → domains/options-pricing-greeks/books/natenberg-part2-ch07-11.md]. The ATM rule assumes a flat surface; with index put skew the ATM put is not necessarily the most mispriced leg in total points — read the put skew separately (`slopepctile`, `vol75`/`vol95`) and trade kinks with flies rather than assuming a rich wing is wrong, because the fat left tail is real (S&P daily skew −.352, excess kurtosis +4.343) [Natenberg p.409, 415, 422–424 (401, 407, 414–416) → domains/options-pricing-greeks/books/natenberg-part4-ch15-18-app.md]. Delta does not invert (vertical) [Natenberg p.212 (202) → …natenberg-part2-ch07-11.md] |

### 3.4 Put credit spread
| Field | As taught |
|---|---|
| When | rows 1, 3, 4a (combo), 6, 10; Gambell "95% of the time selling" verticals [SG-notes §B]; Carter: "the best way to conservatively play a directional setup" [courses/options-flow-secrets.md §6] |
| Greeks | short vega, positive theta, long delta; "3 ATM PCS ≈ 1 ATM call" [courses/triple-squeeze-pro.md §5] |
| Construction | ATM short strike, 15–30 DTE (WW) / 30 DTE (Ultra); sell Δ50 / buy Δ30 (Carter) or Δ50 / Δ10–20 (Shames); $5–$10 wide swing; SPX $10 (small) / $15 / $25 (large), credit ≥ 25% of width [courses/weekly-wires.md §3a, §6] [SG-notes §A] [courses/austin… §6] [courses/sandbox-strategy.md §3] |
| Strike placement | at weekly/monthly L1 on initial tests above the 21 EMA ("strong trends hold L1, news flushes test L2"); short strike at the Put Wall / gamma / Combo level below spot (Gambell 4750/4725 with SPX ≈ 4725); Voodoo: PCS after a "perfect ramp off the fireline" [courses/weekly-wires.md §3a] [SG-notes §B] [courses/voodoo-lines.md A9] |
| ORATS | `iv30d/orFcst20d` > 1.15; `contango` > 0; VRP positive [QDP §4]; no IV filter in the course — this is the added gate |
| Targets / stops | GTC buy-back at 80% of max profit (credit × 0.20) ⚠ 70% + stop at 50% of max loss (workbook) ⚠ 40% profit (Sandbox: 4.00 → 2.40) ⚠ half at 50% (Gambell); exit Wednesday of expiry week / 3 DTE; uncle point ≈ 2× credit or the long strike breached early [courses/weekly-wires.md §4, §12] [courses/sandbox-strategy.md §4] |
| Adjustments | let it "roll into the following week where the levels became more advantageous" (AAPL); if still strong after target, close and "roll up to a new ITM PCS" [courses/weekly-wires.md §3c] [courses/quick-hits.md §4] |
| Worked example | NVDA 875/850 PCS 100× (row 4a) [courses/triple-squeeze-pro.md §6]; NFLX 475/465 @2.90, 3 DTE, at the Put/Hedge Wall 475 that held, closed 1.38 [SG-notes §B] |
| Failure modes | walk-down days ("walkdowns do more damage"); Hedge Wall rolling lower; ATM spread ≈ 50% POP before the level edge [courses/sandbox-strategy.md §4] [courses/weekly-wires.md §12] |
| Natenberg check | **Greek family:** sell-ATM vertical (short Δ50 / long Δ30) = −Γ / +Θ / −V, the ratio-vertical family's directional member; "bullish, expecting little movement" — "time on its side" [Natenberg p.170, 221 (160, 211) → domains/options-pricing-greeks/books/natenberg-part2-ch07-11.md]. **Vol condition:** only when implied > forecast — "If implied volatility is too high, vertical spreads should focus on selling the at-the-money options"; bullish + rich IV → sell puts, but naked has "very little margin for error," so the spread [Natenberg p.209, 218 (199, 208) → …natenberg-part2-ch07-11.md]. The Weekly Wires card sells Δ50 with no IV condition; the book makes IV the selector — and the same course's "buy a Δ50 call / sell Δ30 — puts theta in your favor" is the *opposite* vol bet with negative theta (§9 register). **Adjustments:** "roll up to a new ITM PCS" after the target and Henry-style force-the-credit menus are *option* adjustments that add short premium while options are rich — "a new trader … should avoid making adjustments which increase the size of his position"; the risk-neutral delta adjustment is the underlying (MES/ES for an SPX book), otherwise reduce [Natenberg p.203–205 (193–195) → …natenberg-part2-ch07-11.md]. ATM = strike nearest the forward (Δ50) [Natenberg p.219 (209) → …natenberg-part2-ch07-11.md]. **Pin / assignment:** cash-settled SPX/SPXW has no pin risk; SPY/QQQ/single-name short puts at Δ > 95 trading at parity are early-exercise candidates (interest on the strike, most likely the day after ex-dividend) — reduce size into expiry [Natenberg p.234–235 (225–226) → …natenberg-part2-ch07-11.md] [Natenberg p.255–256 (246–247) → domains/options-pricing-greeks/books/natenberg-part3-ch12-14.md] |

### 3.5 Call credit spread
| Field | As taught |
|---|---|
| When | rows 4b, 8, 9; Quick Hits rollover/snap CCS at extension above the 21×30m (parked intraday) |
| Construction | ATM short at H1/H2 below the 21 EMA, 15–30 DTE; sell 100C / buy 105C @2.00 template; OTM CCS "for wiggle room" on short-the-rip (Horton) [courses/weekly-wires.md §3b] [courses/austin… §2b] |
| Strike placement | at H1 sell the CCS at H2 for breathing room; at H2 sell ATM; short at the Call Wall (CS4 225) or Key Gamma [courses/sandbox-strategy.md §3] [SG-notes §B] |
| ORATS | > 1.15; `slopepctile` low (calls relatively rich) supports selling calls ⟨synthesis⟩ |
| Targets / stops | as 3.4; MCD 245/250 1.85 → 0.78; WYNN 65/70 1.80 → 0.76 [courses/big3… §9] |
| Failure modes | HIRO ≈ +5B; walk-up day; gamma squeeze through the Call Wall (dealers short calls must buy) [SG-notes §B] |
| Natenberg check | **Greek family:** sell-ATM bear vertical = −Γ / +Θ / −V (ratio-vertical family); **vol condition:** implied > forecast — "bearish + rich IV → sell calls," spread rather than naked for margin for error [Natenberg p.209, 218, 221 (199, 208, 211) → domains/options-pricing-greeks/books/natenberg-part2-ch07-11.md]. The hedger's version of the same rule: in high IV "sell as many options as possible, buy as few" — the ATM option carries the vega, so the short strike is the ATM/Δ50, the long an OTM wing; in low IV the vertical inverts to sell ITM / buy ATM [Natenberg p.275–276 (266–267) → domains/options-pricing-greeks/books/natenberg-part3-ch12-14.md]. Index calls are structurally *offered* (long-only managers overwrite), so a call-side vertical sells the side with the least hedging bid — `slopepctile` low is the check [Natenberg p.336 (327) → domains/options-pricing-greeks/books/natenberg-part4-ch15-18-app.md]. Pin risk: none on SPXW; deep-ITM short calls on SPY/QQQ are exercise candidates only the day before ex-dividend (3rd Friday of Mar/Jun/Sep/Dec = OPEX Thursday) [Natenberg p.252–254 (243–245) → …natenberg-part3-ch12-14.md] [Natenberg p.234–235 (225–226) → …natenberg-part2-ch07-11.md] |

### 3.6 Iron condor (incl. QuantPivots H2/L2 and the asymmetric IC)
| Field | As taught |
|---|---|
| When | rows 4c, 6, 7; "mixed (MAs crossed, low vol)" days; Kody: no squeeze → IC [courses/sandbox-strategy.md §3] [courses/austin… §6] |
| Construction | Thursday: IC at next week's projected weekly H2/L2 (or Δ30 if not projectable), $10–25 wide SPX ($1–2.50 SPY), buy back Tuesday, reload Thursday, "in all market conditions"; 10 minutes before the close: IC at tomorrow's projected daily H2/L2 (next-day expiry, target 50%); noon-to-noon IC outside the hourly ×3.0 Keltners (target 80%) [courses/sandbox-strategy.md §3] [courses/quick-hits.md §3] |
| Asymmetric placement | downtrend (below 21 EMA): PCS at **L2**, CCS at **H1** — "trend moves hit the 2 levels, retracements stop at the 1 levels"; uptrend mirror (inferred, not stated) [courses/weekly-wires.md §3c] |
| Strike placement | wings outside Call/Put Walls; shorts at Combos [SG-skill SKILL.md §2]; Kody: as wide as the expected move [courses/austin… §6] |
| ORATS | > 1.15; `contango` > 0; compare H2/L2 to `impliedMove` — ATLAS H11 tests which is the better wing [ATLAS §8] |
| Targets / stops | 50% of credit (Sandbox) ⚠ 80% (noon-to-noon) ⚠ "40%" (EOD IC); exit on a 30M squeeze fire; never through CPI/PPI/Fed [courses/sandbox-strategy.md §4] [courses/quick-hits.md §3–4] |
| Adjustments | "manage it separately" when adding a CCS at H2; roll into next week [courses/weekly-wires.md §3b–c] |
| Worked example | SPX $10 wide 4350/4360/4275/4265 @2.95 (295/705); $25 wide @5.80 (580/1,920); AAPL 100× −177.5/+182.5C, −165/+160P @1.10 at weekly H1/L2 [courses/sandbox-strategy.md §5] [courses/weekly-wires.md §9] |
| Failure modes | walk days; VIX > 20 weeks fail more (H7) [courses/sandbox-strategy.md §11]; 2-SD condors "risk 20 to make 1" [courses/small-account-growth.md §6] |
| Natenberg check | **Greek family:** short strangle + long strangle = ratio-vertical family, Δ ≈ 0 / −Γ / +Θ / −V; wants realized *and* implied to fall together [Natenberg p.155, 163, 170–171 (145, 153, 160–161) → domains/options-pricing-greeks/books/natenberg-part2-ch07-11.md]. **Vol condition:** implied > forecast by a margin — "in all market conditions" (Sandbox) is exactly the case the book says loses when implied < forecast [Natenberg p.176, 178 (166, 168) → …natenberg-part2-ch07-11.md]. **Risk:** "Straddles and strangles are the riskiest of all spreads … whether one buys or sells … the least margin for error"; the wings buy margin back, and the margin is the IC's break-even IV minus `orFcst20d` in vol points — size to it (1½ pts → 5×10; 10 pts → 50×100), never to contracts per capital; "an experienced option trader will tend to avoid" the ruin-shaped distribution even at equal expectancy [Natenberg p.187, 189, 197–198 (177, 179, 187–188) → …natenberg-part2-ch07-11.md]. **Stability gate:** if the vol cone (`volOfVol`) shows the 50-day HV can swing ~10 points, prefer butterflies or small size; only a narrow cone justifies the strangle family [Natenberg p.291–293 (282–284) → domains/options-pricing-greeks/books/natenberg-part3-ch12-14.md]. A 2-SD condor sells neither the ATM leg nor much vega in total points — least edge per unit of tail risk whatever its win rate; win frequency ≠ expectancy (the 10-delta seller who wins 9 of 10 can be −EV) [Natenberg p.218–221 (208–211) → …natenberg-part2-ch07-11.md] [Natenberg p.113–114 (102–103) → domains/options-pricing-greeks/books/natenberg-part1-ch01-06.md]. **Adjust with the underlying, never by adding short options** — the 20-lot strangle that became 42 × 27 [Natenberg p.203–205 (193–195) → …natenberg-part2-ch07-11.md]. **Pin risk → SPXW:** "cash-settled options have no pin risk"; ATM SPY/QQQ shorts at the bell *do* get exercised [Natenberg p.234–235 (225–226) → …natenberg-part2-ch07-11.md] |

### 3.7 Butterfly (ATM / directional / unbalanced)
| Field | As taught |
|---|---|
| When | rows 1, 6, 12; "cheap lotto tickets" at quarterly/monthly levels; centred at S/R ("great risk to reward, >100% not uncommon" — Shames) [courses/weekly-wires.md §3d] [courses/austin… §6] |
| Construction | 1/2/1; wings = (distance to target)/2; expiry = time of similar swings × 1.5–2 (Starr); ~30 DTE "really cheap," ~0.5% risk to make 4%+ (Carter); match quarter-end expiry for quarterly targets; ITM unbalanced fly "to or beyond" for experienced [courses/voodoo-lines.md B6] [courses/weekly-wires.md §3d] |
| Strike placement | body at the Voodoo treeline/fireline, QP quarterly level, Call Wall / Key Gamma (fly "centre strike at resistance") [courses/true-momentum-pro.md §6] [courses/henry-butterfly.md §10] |
| ORATS | not in a rising-IV series [courses/henry-butterfly.md §2c] |
| Targets / stops | exit at target ("hitting the target is enough"); take 25–50% if it runs; value holds "so long as it looks reasonable to reach the target" [courses/weekly-wires.md §4] [courses/quick-hits.md §4] [courses/voodoo-lines.md B4] |
| Worked example | TSLA 990/1000/1010 7 DTE @0.25 (max $975); AMZN 3075/3100/3125 @0.85; ASML 970/1000/1030 ×10 @3.60, target $12–17; CAT 240/245/250 ×2 @0.67; SPX 4225/4250/4275 2.85 → 9.70 [courses/weekly-wires.md §3d] [courses/triple-squeeze-pro.md §6] [courses/voodoo-lines.md B9] |
| Failure modes | needs time and price precision; Bruce uses it for "things that don't move much," Henry for a 19% rally — same tool, opposite thesis [courses/henry-butterfly.md §12] |
| Natenberg check | **Greek family:** long butterfly = ratio-vertical family (−Γ / +Θ / −V), "acts like a ratio vertical — wants the market to sit at the body"; ratio must be 1×2×1 or "the spread is no longer a butterfly"; value ∈ [0, strike spacing]; a credit-opened long fly "he should do it as many times as the law will allow; he can't lose" [Natenberg p.155–157, 170, 175 (145–147, 160, 165) → domains/options-pricing-greeks/books/natenberg-part2-ch07-11.md]. **Vol condition:** implied > forecast for the long fly (and the fly is the book's preferred *low-margin-for-error-risk* member of the family — widest break-even-vol cushion, 7 pts vs the straddle's 2 in his example, at the cost of execution/legging/liquidity) [Natenberg p.187, 191 (177, 181) → …natenberg-part2-ch07-11.md]; wide vol cone → flies over straddles [Natenberg p.291–293 (282–284) → domains/options-pricing-greeks/books/natenberg-part3-ch12-14.md]. **Directional fly = delta-inversion stop rule:** a bull fly with the body above the market is delta-positive only until price passes the body (105/110/115 turns bearish above 110) — the structure then fights the trend; exit or roll when price crosses the body, not "when the target looks reachable" [Natenberg p.211 (201) → …natenberg-part2-ch07-11.md]. Bruce vs Henry is resolved by this: the fly is a *volatility* spread with a directional tilt, and the tilt inverts. A butterfly far from spot "can become unbalanced" in delta (Mar 100/105/110 put fly Δ −220) [Natenberg p.175 (165) → …natenberg-part2-ch07-11.md]. Fly = two verticals; call and put flies at the same strikes are identical (European) — take the cheaper side [Natenberg p.157–158, 244 (147–148, 235) → …natenberg-part2-ch07-11.md]. Near-expiry ATM flies target the pin the model *under*-values (gap risk) — see the 0DTE register [Natenberg p.406–407 (398–399) → domains/options-pricing-greeks/books/natenberg-part4-ch15-18-app.md] |

### 3.8 Broken-wing / unbalanced butterfly (Henry's credit rules, Voodoo Masters)
| Field | As taught |
|---|---|
| When | rows 6, 9, 12, 13; Henry's "signature," "least risky (1 of 8)" ⚠ "risk accumulates quickly above the short strike" [courses/henry-butterfly.md §5, §12] |
| Construction (Henry) | build: long call → 1×2 ratio → 1×3 → cap with 1 (→ 1/2/1) or 2 (→ 1/3/2) longs above; **never > 3 shorts per long; always open for a net credit**, however small; Goldilocks ≈ 50 DTE (15 aggressive, 78 too long); never in the rising-IV series [courses/henry-butterfly.md §2] |
| Forcing the credit | narrow the debit wing (495/500/510 → +0.38 cr, max loss $462, theta 0.84) or widen the credit wing (490/500/515 → +0.14 cr, max loss $486, pin profit $10.14, theta 0.66); pick by objective (fast small gain vs pin payout) [courses/henry-butterfly.md §2f] |
| Construction (Voodoo Masters bear BWB) | +1/−3/+2 with a $20 credit wing and $10 debit wing, Δ.30 body, net credit; opened on the 3rd close below a treeline (LULU 360/370/390 @ −0.50); "if it's not fairly obvious how to get a credit, just pass" [courses/voodoo-lines.md B6, B9, B5] |
| Strike placement | short strike at the Voodoo resistance (NFLX 500 vs fireline 497.32); SPX flies at Call Wall / Combo pins; PPP round numbers [courses/henry-butterfly.md §2b] [courses/voodoo-lines.md B7] |
| ORATS | series after earnings; compare credit per series ($1.20 May vs $5.00 June) — a theta/DTE trade-off ORATS can rank [courses/henry-butterfly.md §2c, §10] |
| Targets / stops | **not stated in the deck**; workbook: close at settlement (each strike ITM), 2:1 or 1:1 reward:risk, never worse than risking 3:1 [courses/henry-butterfly.md §4] |
| Worked example | SPX 3610/3600/3595 put BWB @1.40, settled 3585.62, +$360; SPX 1/3/2 3905/3900/3895 @ −2.85 cr, risk $215, > 150% in a week; SPX 4160/4150/4140 unbalanced put fly 8.10 cr → partial 5.70 db → close 1.60 cr [courses/austin… §9] [courses/voodoo-lines.md B8] |
| Failure modes | tail beyond the upper long; assignment on the 2–3 short ITM calls never discussed [courses/henry-butterfly.md §12] |
| Natenberg check | **Greek family:** an unbalanced fly is a capped ratio vertical (more shorts than longs) = −Γ / +Θ / −V; the 1×3 build is the ratio vertical itself; "if the ratio is other than 1×2×1, the spread is no longer a butterfly" [Natenberg p.149–151, 155, 170 (139–141, 145, 160) → domains/options-pricing-greeks/books/natenberg-part2-ch07-11.md]. **Vol condition:** implied > forecast; the ratio and the size should follow the spread's *break-even volatility* (1½-pt cushion → 5×10; a 10-pt cushion → 50×100), not the trader's tenure — Henry's "1×2 new / 1×3 experienced" is the wrong variable, his "never > 3 shorts per long, always a net credit" is a margin-for-error rule in disguise and survives [Natenberg p.197–198 (187–188) → …natenberg-part2-ch07-11.md]. **Delta-inversion stop rule:** a bullish ratio vertical (buy 2 / sell 3) ends at −100 deltas if the market runs through the short strikes — "even though the trader was correct in his bullish sentiment, the position was primarily a volatility spread"; a bull fly turns bearish once price passes the body → exit/roll when price crosses the short strike, before the "risk accumulates quickly above the short strike" region [Natenberg p.209–211 (199–201) → …natenberg-part2-ch07-11.md]. The tail is a chosen risk: "in order to avoid one type of risk, he will be forced to accept a different risk"; rank candidates by vega/edge and gamma/edge (ORATS strike Greeks) [Natenberg p.195–197 (185–187) → …natenberg-part2-ch07-11.md]. **Adjust with the underlying, never more short options** [Natenberg p.203–205 (193–195) → …natenberg-part2-ch07-11.md]. **Assignment / pin:** the "never discussed" gap — on American names 2–3 short ITM calls are exercise candidates the day before ex-dividend and pin candidates at the bell; SPXW carries neither; "close at settlement" should read "reduce size into expiry" for single names [Natenberg p.233–235 (224–226) → …natenberg-part2-ch07-11.md] [Natenberg p.252–256 (243–247) → domains/options-pricing-greeks/books/natenberg-part3-ch12-14.md] |

### 3.9 Calendars / diagonals
| Field | As taught |
|---|---|
| When | rows 6, 13; Bruce: calendars when vol is low (triple calendar +19.33%), put diagonal vs support (+26.67%); Sam: calendars/put calendars "attractive when VIX is closer to 20 than 35"; Starr: calendar substitutes for a fly in a downtrend "to gain from rising vol" (SPX Nov/Oct 3400 put calendar 13.10 → 45.35) [courses/austin… §6, §9] [courses/voodoo-lines.md B6] |
| Construction | none disclosed beyond expiries (Oct/Nov) — the library is silent on width, ratio and DTE ⟨synthesis: use ORATS "Calendars – Low Contango" template: `contango` ascending, `exErnIv30d`, `wksNextErn` to exclude the report⟩ [ORATS catalog §3] |
| ORATS | `contango` low/negative with a near-term catalyst absent; `fbfwd*` < 1 foreshadows underperformance of the front [ORATS methodology §4] |
| Failure modes | Sam vs Starr disagree on VIX level ⚠; front-month IV collapse after the event |
| Natenberg check | **Greek family:** long time spread = Δ ≈ 0 / −Γ / +Θ / **+V** — the only family that wants realized and implied to move *opposite*: "a quiet market or an increase in implied volatility will help a long time spread"; the two conditions coincide "quite often" ahead of a Fed statement or earnings ("the market sits still but everyone thinks it will move") — the tradable expression of a squeeze into a catalyst is the calendar, not the long straddle [Natenberg p.161–163, 170 (151–153, 160) → domains/options-pricing-greeks/books/natenberg-part2-ch07-11.md]. **Vol condition:** "Long time spreads are likely to be profitable when implied volatility is low but is expected to rise; short time spreads … when implied volatility is high but is expected to fall" — Bruce/Sam agree; Starr's put calendar bought on a fireline break "to gain from rising vol" is the exception the book allows only with an explicit forecast that the IV rise dominates, because the move itself collapses the spread (at 150 both 100 calls trade near parity, spread → 0) [Natenberg p.160–162, 178 (150–152, 168) → …natenberg-part2-ch07-11.md]. Resolution of the §9 park ⟨synthesis⟩: Sam and Starr describe two different trades — a pre-event coil calendar and a post-break vol-bet calendar; only the first is the family's designed use. **Delta-inversion stop rule:** a bull time spread (strike above spot) is bullish only until price reaches the strike, then inverts → exit at the strike, not beyond [Natenberg p.211 (201) → …natenberg-part2-ch07-11.md]. **Term slope is the price:** `contango` (ATM IV term slope) is what the calendar buys; stock calendars carry rho (call calendar +, put calendar −) and dividend exposure [Natenberg p.165–166 (155–156) → …natenberg-part2-ch07-11.md]. Diagonals: "each diagonal spread must be analyzed separately," except a 1:1 same-type diagonal with ≈ equal deltas, which acts like a time spread [Natenberg p.167 (157) → …natenberg-part2-ch07-11.md] |

### 3.10 Ratio spreads
| Field | As taught |
|---|---|
| When | precursor to 3.8 only; Henry: 1×2 (new) / 1×3 (experienced), unlimited risk above the short strike, ≥ $4,600 margin — convert to a fly before holding [courses/henry-butterfly.md §2d–e]; Shames lists "ratio spreads (advanced)" in the neutral menu [courses/true-momentum-pro.md §6] |
| Rule | no naked ratio in this playbook (standing rule); "3-ATR credit spreads sparingly" (Sam) [courses/austin… §6] |
| Natenberg check | **Greek family:** ratio vertical (more short than long, same expiry) = −Γ / +Θ / −V; max profit at expiration with the underlying *at the short strike*; unlimited risk beyond it. Choose the side by the swift move you fear: "worried about a swift *rise* → use a *put* ratio vertical (puts can only go to zero); worried about a swift fall → call ratio vertical" — the bull-biased short-vol structure the playbook lacks [Natenberg p.149–151 (139–141) → domains/options-pricing-greeks/books/natenberg-part2-ch07-11.md]. **Vol condition:** implied > forecast [Natenberg p.176 (166) → …natenberg-part2-ch07-11.md]. In the three-spread comparison the call ratio vertical (spread 2) is "the clear winner" over the short straddle on both vega and gamma margin when the butterfly is impractical [Natenberg p.191 (181) → …natenberg-part2-ch07-11.md]. **Delta-inversion stop rule:** the directional ratio vertical inverts once the market runs through the short strike (bullish 2×3 → −100 deltas at 130–140) — the standing "convert to a fly before holding" rule caps exactly that region [Natenberg p.209–210 (199–200) → …natenberg-part2-ch07-11.md]. Size by break-even IV distance, not tenure (§8) [Natenberg p.197–198 (187–188) → …natenberg-part2-ch07-11.md] |

### 3.11 Stock / futures with ATR trail
| Field | As taught |
|---|---|
| When | rows 2, 5, 8, 13; "futures clean but unlimited risk"; ES "if you FREEZE, you are dead" [courses/sandbox-strategy.md §6] [courses/quick-hits.md §2] |
| Trail | ATR(9, 2.9, EMA, modified) on 2m primary, 1m early warning, 3m confirm; 5m 9 × 3.4 = "if shifted against me I shouldn't be involved"; 1m 9 × 2.4 aggressive; Shames 10 × 3.1; Big 3 code 9 × 2.4; daily swings: stop outside the 2-ATR band [SG-notes §D] [ATLAS §2f] [courses/sandbox-strategy.md §5] |
| Entry / exit | Rokop rebound: limit at VWAP with EMA10 > 50 > VWAP and CCI < −200, T3 trail 3 pts behind the 50 EMA; runaway: stop 2 pts beyond HOD/LOD, range < 30 ES pts; Golden Key ES medium stop 5.5 / T1 4.5 / T2 8.5 / T3 12.5 [courses/small-account-futures.md §3–4] |
| Worked example | David ES 4167.75 → 4183.50 off the micro treeline; Gambell 3 /ES on a HIRO alert 4817.50 → 4834 at the Call Wall / Combo L1 [courses/voodoo-lines.md A9] [SG-notes §B] |
| Natenberg check | **Greek family:** Δ only — Γ = Θ = V = 0, which is why the underlying is "essentially a risk neutral adjustment" and the only hedge that fixes delta without changing the other three Greeks; every §3 credit structure's delta repair belongs here (MES/ES for an SPX book), not in more short options [Natenberg p.203 (193) → domains/options-pricing-greeks/books/natenberg-part2-ch07-11.md]. **Vol condition:** none — "if a trader's sole consideration is direction, he will usually be better off taking a position in the underlying" [Natenberg p.138 (127) → …natenberg-part2-ch07-11.md]. An ATR-trailed futures hedge on a long book is one-step portfolio insurance: delta-replicating a put with the underlying costs, in whipsaw, the put's value at the realized vol — the whipsaw *is* the premium, and it "will always be the right cost" [Natenberg p.277–280 (268–271) → domains/options-pricing-greeks/books/natenberg-part3-ch12-14.md]. Basis: ES − SPX = I·(r − d)·t (≈ 14 pts at SPX 6,500, r − d ≈ 2.7%, 30 days); futures delta vs the basket = 1 + r·t; a basis materially below fair is the index market's structural "downward pressure," not a free trade [Natenberg p.315–321, 336 (306–312, 327) → domains/options-pricing-greeks/books/natenberg-part4-ch15-18-app.md] |

## 4. Decision tree

```
08:00 CT  MORNING CARD (§1) ─┬─ calendar veto? (FOMC/CPI today, er_days ≤ 14 on the name, VIX exp) → row 11/12 rules or stand down
                              └─ no veto ↓
REGIME    gamma sign (spot vs VT/ZeroGamma or Hedge Wall)
          ├─ POSITIVE ─ direction?
          │     ├─ stack up & not extended ........................ row 1 (trend) / row 3 (in zone) / row 4a (squeeze on)
          │     ├─ stack down ..................................... row 9 (rally into resistance) / row 4b
          │     └─ no stack, TM neutral, QP inside H1/L1 ......... row 6 (VIX<20) / row 7 (VIX 20–30, IV rich) / row 4c
          └─ NEGATIVE ─ contango?
                ├─ contango > 0 & stack up ........................ row 2 (momo) / row 5 (fired)
                ├─ contango > 0 & stack down ...................... row 8
                └─ contango < 0 ................................... row 13 (day-trade only unless Big 3 reversal checklist complete)
CANDIDATES  Squeeze Intel A/B+ (er_days > 14, pc_vol < 1) ∪ scanner ideal squeezes ∪ Big 3 +12/−12 scan ∪ TM Max Bull/Bear ∪ Momo daily scan
            keep only names whose row matches the index row ("so goes the index, so goes 85% of stocks") [courses/quick-hits.md §8][claimed]
STRUCTURE   from §2a ranked list for the row
PRICING     iv30d/orFcst20d: > 1.15 → credit leg carries size; < 0.85 → debit/single; between → spread; contango sign; slopepctile for put-vs-call side
            exErnIv × √(DTE/252) × price = expected move → is the target inside it?
            family from the ratio (Natenberg): > 1 → ratio-vertical family (sell-ATM vertical, IC, long fly, credit BWB); < 1 → backspread family (buy-ATM vertical, single, reverse IC);
            coil + catalyst + IV low-but-rising → calendar family; vertical strike rule: rich → SELL the Δ50 leg, cheap → BUY the Δ50 leg
MARGIN      structure break-even IV − orFcst20d = ____ vol pts → inner size (1½ pts → 5×10; 10 pts → 50×100); capital cap (2% / 1 per $20K) = outer size
            delta repair = MES/ES (Γ=Θ=V=0), never by adding short options; if too big: cut size, even by buying back above the sale price
CHOP/TREND  quantitative axis (Chan): λ / half-life / Hurst / variance ratio on (close − EMA21) at the traded TF → λ<0 & short half-life = fade rows 6/7/4c;
            λ≥0 or H>0.5 or positive (look-back, hold) correlation cells = trend rows 1/2/5/8; risk indicators flip PER STRATEGY (VIX>35 helped buy-on-gap MR, killed gap momentum)
ENTRY       level (zone / QP / wall / Voodoo) + trigger (Ultra arrow in zone · Big 3 buy signal · QH 20-min turn · HOLB · TM bubble · Momo green arrow)
            + HIRO agreeing (no +5B shorts, no deep-negative longs) → scale in half, second bullet ready [courses/sandbox-strategy.md §3]
MANAGE      place the GTC target on fill (80%/70%/40–50% per structure; ⅓ ladder for singles) · time stop (25% of life, Wed of expiry week) · uncle point 2× credit
INVALIDATE  conditions no longer true · 2 closes vs D21 · white dot lost · ATR 2m flip · wall breached & held · Hedge Wall rolls lower · walk day against a fade
            · directional fly / BWB / calendar: price crosses the body / short strike / calendar strike = delta inversion → out (Natenberg)
```

Textbook lines in the tree (added 2026-08-27): the family-from-ratio and vertical strike rule are [Natenberg p.170, 176, 178, 218, 221 (160, 166, 168, 208, 211) → domains/options-pricing-greeks/books/natenberg-part2-ch07-11.md]; MARGIN is [Natenberg p.144, 197–198, 203–205 (133, 187–188, 193–195) → …natenberg-part2-ch07-11.md]; the delta-inversion invalidation is [Natenberg p.209–211 (199–201) → …natenberg-part2-ch07-11.md]. CHOP/TREND is Chan's classify-before-you-trade method: ADF λ and half-life = −log 2/λ on the deviation series, Hurst H (< 0.5 mean-reverting, > 0.5 trending), the variance-ratio test, and — because the same series is mean-reverting at one horizon and trending at another (TU: MR at 25/1, momentum at 250/25 while H = 0.44 and VR is silent) — the (look-back, hold) correlation grid on non-overlapping windows rather than one Hurst [Chan p.60–66, 152–155 (42–48, 134–137) → domains/strategy-design/books/chan-2013-algorithmic-trading.md]. This is the quantitative version of the §1d chop-vs-trend axis (ADX 20/25, TM neutral, HiLo ping-pong), which it should replace once S5 tabulates half-lives per name × timeframe. The per-strategy flip: prior-day VIX > 35 raised buy-on-gap (a mean-reversion entry) from APR 8.7% to 17.2% and cut FSTX gap momentum from 13%/Sharpe 1.4 to 2.6%/0.16 — one indicator is risk-on for one strategy and risk-off for another, so the §11 `vix > 30 → row 13` global threshold must be validated per system (S4) [Chan p.202 (184) → domains/strategy-design/books/chan-2013-algorithmic-trading.md]. Momentum and mean reversion also need opposite risk rules: momentum → time or signal-reversal exits, no profit caps ("ill-advised"), stops natural; MR → profit capped at the mean, stops contradict the entry and must sit beyond the backtest's worst intraday drawdown [Chan p.171, 200–202 (153, 182–184) → …chan-2013-algorithmic-trading.md].

**Regime flip mid-trade**

| Open structure | Gamma flips negative (index crosses below VT/ZG) | VT / Hedge Wall breaks under price | IV expands (`contango` toward 0, VIX > 25) | IV crushes (post-event) | Squeeze fires against you |
|---|---|---|---|---|---|
| Long call / CDS | keep if HIRO agrees — negative gamma helps a fire [SG-skill SKILL.md §2]; widen mental stop to the ATR trail | invalidation for longs: "Put Wall breached / Hedge Wall rolling lower = support gone" → exit or scratch on the snap [SG-notes §B] [SG-notes §A] | vega helps the single; CDS gains less — consider rolling the short strike out ⟨synthesis⟩ | mechanical vanna bid may rescue longs, but IV loss dominates — exit if not near target [SG-notes §B] | "never fight the squeeze": exit on 2 bars of colour change / red arrow [SG-notes §A] [courses/sandbox-strategy.md §3] |
| PCS / CCS (swing) | reduce: no premium selling below VT; close at current price if the target is not near [SG-skill SKILL.md §2] | uncle point: cut at ≈ 2× credit or long strike breached early ("theta will bleed") [courses/sandbox-strategy.md §4] | expect the 50%-of-max-loss stop (workbook) to hit; do not add [courses/weekly-wires.md §4] | best case — take 70–80% early [courses/austin… §4] | if the fire is with the spread, roll up to a new ITM spread; against, "CLOSE THE DAMN TRADE" [courses/quick-hits.md §4] |
| Iron condor | close the tested side; walk days are "DEATH" to the strategy [courses/sandbox-strategy.md §4] | same | close; VIX > 20 weeks fail more often (H7) | take 50% and reload Thursday [courses/sandbox-strategy.md §3] | exit on a 30M fire [courses/sandbox-strategy.md §3] |
| Butterfly / BWB (credit) | hold — risk is capped; value holds while the target is plausible [courses/voodoo-lines.md B4] | reassess the target line; adjust for partial profit (SPX 4/13/21) [courses/voodoo-lines.md B9] | ratio/unbalanced flies have more vega — the risk Henry warns of [courses/henry-butterfly.md §2d] | helps a credit fly | body is a pin thesis; exit if the fire takes price beyond the outer long |
| Stock / futures | trail 9 × 2.9 governs; strong trend days: no reversal until the 1m shifts [SG-notes §D] | ATR flip = exit [courses/triple-squeeze-pro.md §4] | n/a | n/a | flip with the ATR ("Four Seasons": trailing 2-pt stop for double size) [courses/austin… §4] |

## 5. Bearish playbook

| Signal | Definition | Structure and stop/target | Source |
|---|---|---|---|
| Big 3 bear A+ | squeeze + score −12 (−15 code); bearish checklist: neutral-or-negative stack, within −1 ATR of the 21 EMA, histogram dark blue/red; 195m squeeze substitutes for daily | ATM CCS or long put delta 70 (DTE by TF); target −2/−3 ATR line; stop = signal cancelled / close back above the 21 EMA | [courses/big3… §2b–c, §4] |
| Big 3 slingshot bear | squeeze + full bear trend/structure, MACD hist > 0 but falling — "heads-up," becomes A+ when it crosses | position half; complete on the cross | [indicators/big3-slingshot-signals.md §3] [courses/big3… §2c] |
| STFR (short the rally) | rally into the 21 EMA with the sell signal printed; OTM CCS for wiggle room | WYNN 65/70 CCS 1.80 → 0.76; 80% GTC | [courses/big3… §3, §9] [courses/austin… §2b] |
| Momentum Reversal (sell) | first close below the low of the 21-bar-high bar; strongest with grey bars ("red arrow with grey bars = steeper retracement"); 30M arrows "legit" | exit longs / initiate PDS; wait for grey bars on 5m to confirm (Lorna) | [indicators/momentum-continuation-reversal.md §3] [courses/monster-momentum.md §3.1, §3.2] |
| Momo down (yellow bars) | daily + 30M yellow: "DON'T BUY IT YET"; buy only after the green arrow | ride PDS / short futures with ATR trail; cover at the 30M green arrow | [courses/monster-momentum.md §3.1] |
| Ultra bear | 8 < 13 < 21 falling **and close ≤ SMA50**, tier-2 compression | mirror of the bull ladder; bear side is gated harder than bull (asymmetry) | [indicators/squeeze-ultra.md §3] |
| Top Hat | high above the 2.5-ATR Keltner on D, W and M at once = exhaustion — hedge/take profits, not a short entry by itself | hedge with index puts ("1 against" slot); wait for Momentum Reversal or 2 closes below D21 | [indicators/top-hat.md §1] [courses/weekly-wires.md §5] ⟨synthesis: pairing⟩ |
| Hedge structure by the price of vol (Natenberg — the rule the "1 against" slot lacks) | the hedger uses the trader's criterion: implied vs forecast. **IV rich** (`iv30d/orFcst20d` > 1.15): "in a high implied volatility market a hedger should buy as few options as possible and sell as many options as possible" → **collar / fence** (long OTM put + short OTM call; = a synthetic bull vertical, so its P&L is 3.2's), a covered call, or one ATM −50Δ put rather than a strip of OTM puts, or a ratio write of OTM calls totalling Δ50; **IV cheap** (< 0.85): outright puts or a put time spread (buy many, sell few). Strike distance = the deductible; premium = the insurance premium. **Override:** if a price level would put you out of business, buy the put at that strike "regardless of whether the option is theoretically overpriced" — the §8 drawdown cap gets a strike | fence at 50: buy the 45 put, sell the 55 call, .50 credit, break-even 49.50; three questions first — worst case to protect? how much directional risk to remove? what extra risk is acceptable? | [Natenberg p.267–276 (258–267) → domains/options-pricing-greeks/books/natenberg-part3-ch12-14.md] ⟨textbook check 2026-08-27⟩ |
| Trend Rotation SD | 3/10 MACD z-scored over 200 bars; cross below zero on the 20-min (DBAD) = no longs; daily chart 3D below zero = don't buy the dip | intraday CCS at H1/H2 with the 20X red label | [indicators/trend-rotation.md] [courses/sandbox-strategy.md §3] |
| HiLo | thrust red, "Strong" (≥ 2 triggers) on breakdowns, "Strong *" best; TM kickback into falling MAs = sell; Wyckoff upthrust/bull trap: incremental new high then gap down through support — "every 2022 top" | sell at the kickback; stop = MA reclaimed | [courses/true-momentum-pro.md §2f–g] [courses/austin… §7a] |
| Weekly Wires bearish | below the 21 EMA: CCS at H1 and H2 (manage separately); never PCS at L1/L2 in a downtrend | 80% GTC, Wed exit | [courses/weekly-wires.md §3b] |
| Voodoo | fireline break → short the retest ("kiss goodbye"); 3rd close below a treeline → bear BWB; RAF sell at a fireline (~50 bars fire-to-fire) | +1/−3/+2 credit BWB; short futures with 9 × 2.9 | [courses/voodoo-lines.md A9, B9, C] |
| SpotGamma acceleration | below VT: "bearish feedback loops," 18% RV; Hedge Wall rolling lower; Call Wall down / VT down overnight = bearish; HIRO put buying at the Call Wall (CS2, CS4); last 30 min: dealers chase the move | short at the Call Wall / VT only on HIRO reversal; targets Key Gamma → Hedge Wall → Put Wall; bear put spreads below VT | [SG-notes §B] [SG-skill levels.md, workflow-daily.md] |
| Bear structures ranked | 1 PDS D60–70/D20–30 10–28 DTE; 2 long put delta 70 30+ DTE (only with a squeeze / negative gamma); 3 ATM CCS at Call Wall / H1 15–30 DTE; 4 bear BWB for credit | targets 70% of width / 80% of credit / −3 ATR; stops 50% of debit, 2× credit, ATR flip | [courses/austin… §6] [courses/weekly-wires.md §4] |
| Bear vetoes | HIRO ≈ +5B; extreme-up internals; monthly expiration week "grinds higher"; oversold-only entries (BITO −36% after weekly −2 ATR) ; swing shorts after the third counter-trend rally | — | [SG-notes §B] [courses/voodoo-lines.md A2.4, A7] [courses/big3… §7] [courses/austin… §7a] |

## 6. Chop / range playbook

1. **Confirm the range**: ADX < 20, sideways 50/200, TM neutral/HiLo ping-pong, index between VT and Call Wall in positive gamma, weekly QP inside H1/L1, VIX < 20 [courses/small-account-growth.md §2a] [courses/true-momentum-pro.md §2e] [courses/sandbox-strategy.md §3].
2. **Sandbox core rule**: (1) wait for a QP level (L1/H1/L2/H2), (2) wait for a QH 20-min turn/cross, (3) take the trade; level without signal = "freight train," signal without level = overtrading; "fewer trades = fewer mistakes." Touch not required ("my favorite is when it doesn't quite touch L2"); half at the level, second bullet ready; sell-off into L2 on low volume "very high probability to fail" [courses/sandbox-strategy.md §3].
3. **Swing income (Weekly Wires)**: above the daily 21 EMA → ATM PCS 15–30 DTE on initial L1 tests (L2 on news flushes); below → ATM CCS at H1/H2; IC in a downtrend = PCS at L2 + CCS at H1; GTC at 80% of max ⚠ 70%; Wednesday exit; "you can set these up in advance" [courses/weekly-wires.md §3–4].
4. **Henry's flies**: short strike at the next Voodoo/gamma target, ~50 DTE, open for a credit by narrowing the debit wing or widening the credit wing; 1/2/1 for pins, 1/3/2 for reach [courses/henry-butterfly.md §2].
5. **IC inside the walls in positive gamma**: wings beyond Call/Put Walls, shorts at Combos, Thursday→Tuesday, $10–25 wide, credit ≥ 25% of width, 50% target; skip CPI/PPI/Fed [courses/sandbox-strategy.md §3] [SG-skill SKILL.md §2].
6. **Pricing**: `iv30d/orFcst20d` > 1.15 and `contango` > 0 for every credit; if the Low-Contango scan flags the name, calendar instead [ORATS catalog §3] [QDP §4].
7. **Avoid squeezes**: a 30M/5M squeeze forming means the range is about to end — "never fight the squeeze"; a squeeze between H1 and L1 takes price to H2/L2 [courses/sandbox-strategy.md §3]; ⚠ Layup: mid-channel squeezes fizzle [courses/layup-strategies.md §12].
8. **Detect the range ending**: Multi-Squeeze labels turning to tier 2/1 with a forming stack; Combo strikes shifting (Call Wall up = bullish, VT down = bearish); Key Gamma migrating; HIRO trending rather than oscillating; $ADD making new highs/lows; walk-day internals ($TICK and its 5-SMA below zero, VIX rising, ADD bleeding) [SG-skill workflow-daily.md] [courses/voodoo-lines.md A2.4] [courses/sandbox-strategy.md §4] ⟨synthesis of the list⟩.

## 7. 0DTE — parked (return later)

- Gambell: deep-ITM 0DTE SPX credit spreads "risk a little to make a lot," low POP, only at a Key Gamma / Combo level with HIRO in your favour; 4750/4725 PV @18.00 with SPX ≈ 4725, full position at once, scale out at monetary targets, cover the final half with 60 min left [SG-notes §B].
- Gambell exits: half at ~50% of credit; 2m ATR(9, 2.9) shift = typical exit; 1m HOLB = conservative; 3m squeeze forming = scale-out cue [courses/voodoo-lines.md A4].
- Quick Hits: ATM/ITM $10–25-wide credit spreads 8:30–10:30 (Sep-22) ⚠ 9:30–1:30 (Jan-23); 40% of credit default, 30% before 10 CT, 50% for OTM/ICs; $2 adverse on a $10-wide = 30-min timer; DBAD 20X cross = out; 1 contract per $10K [courses/quick-hits.md §3–5, §12].
- Sandbox: 0DTE for 2H/4H levels, next-day for daily; 10:30 CT iron fly 25/50 wide, back 1:30–2:00; last-10-minute IC at tomorrow's daily H2/L2; ITM vs slightly OTM after the 9/18 trade [courses/sandbox-strategy.md §3, §6].
- Voodoo: 0DTE long calls/puts only 8:30–10:30 CT, 1DTE after; fade key lines at 8:45 and 9:20; 2–3 trades and done by 10:30 [courses/voodoo-lines.md A3].
- Momo: SPX premium-selling zone 10:00–13:00 CT; "$3 of profit is the easy money"; fib-pocket (50–61.8%) credit spreads when the 15M is grey [courses/monster-momentum.md §3.2, §4].
- Henry EOD flies ~12:30 CT on quarter-end/witching days, cash-settled; Allison 10/5 BWB lotto into the close [courses/austin… §3, §6].
- SpotGamma: 2:00–3:30 ET pin-vs-pop; 0DTE gamma invisible to prior-night OI — use TRACE 0DTE toggle / HIRO next-expiry; Cboe: 0DTE flow "remarkably balanced" [SG-skill SKILL.md §1, §4].
- Last-hour: $10-wide ATM iron fly ≈ $8 credit, buy back $6; $10-wide fly for $2, exit $4 [courses/quick-hits.md §3].
- Measurement first: ATLAS H25 (exit ladder 40/50/60/80% with $2 stop by entry window) needs intraday marks; ORATS EOD is insufficient [ATLAS §8].

## 8. Sizing and portfolio

| Rule | Value | Source |
|---|---|---|
| Per-trade risk | 2% default (MTTU); 1 unit = NLV/100, 2–5 units, scaled up only on A+ (Shames "count cards"); Purdy zero-RoR table: 60% win / 2R → 2.0%, 70% / 1R → 2.2%, 50% / 1R → 1.2% (25-sim noise ± 0.5); JC 15–20% on "Porsche" setups — explicitly not recommended for others | [SG-notes §D] [courses/true-momentum-pro.md §5] [courses/austin… §5] [courses/options-flow-secrets.md §5] |
| Slot caps | Squeeze Intel: 10-slot cap, weakest closed to make room, pending limits expire after 5 sessions, T1 50% partial then trail — the shape to copy; Carter ≤ 8 positions, ≤ 20% of account at risk, "largely in cash"; Weekly Wires ≤ 5; Small Lot 6 × 15% = 90% invested; Henry ≤ 60% deployed; Bruce 50–60%; Layup "90% cash half the time" | [sources/squeeze-intel/SCHEMA.md] [QDP §4] [courses/options-flow-secrets.md §5] [courses/weekly-wires.md §5] [courses/small-account-growth.md §5] [courses/austin… §5] [courses/layup-strategies.md §5] |
| Correlation / sector | WW shape: 2 with the market, 1 against (index puts), 1 "honey badger," 1 non-correlated ETF (USO/GLD/TLT); never five 10-lot "long tech"; Small Lot: never 6 long calls, never all tech, never all one setup; mix long calls with theta positions; "so goes the index, so goes 85% of stocks" — one index row governs all names [claimed] | [courses/weekly-wires.md §5] [courses/small-account-growth.md §5] [courses/scanner-watchlist-building.md §2] [courses/quick-hits.md §8] |
| Contracts per capital (spreads) | 1 per $10K, scale in thirds (Sandbox/QH) ⚠ 1 per $20K (Austin); $10 wide small, $25 wide large; a $10-wide PCS ≈ $2,500 margin; max loss = width − credit | [courses/sandbox-strategy.md §5] [courses/austin… §5] [courses/quick-hits.md §5] |
| VIX-scaled sizing | not taught as sizing; taught as width (KC ×3.0 vs ×2.0 at VIX 25) and stop (Allison full range at VIX > 25); Rokop sizes by 21-day range regime (tight/medium/wide Golden Key; 1 lot with wide stop, 2–3 with tight) ⟨synthesis: halve unit size when `contango` < 0 or VIX > 25 — untested⟩ | [courses/quick-hits.md §2] [courses/small-account-growth.md §2d] [courses/small-account-futures.md §4–5] |
| Small-account rules | risk × 20 = annual target (5% → 100%); max risk = premium paid ($10K → $500 → no option over $5.00); 15% of trades as lottos; exposure 90/50/25% by time of month; prune 2nd/3rd Fridays; PDT "can't over-trade" | [courses/small-account-growth.md §1, §5] |
| Small-account futures | $500–800 avg risk, ≤ $1,500, ≤ 10% of a $10K account on day 1; 1–2 lots; second trade after a loss only in optimal conditions; ≤ 3 retries a day; reduce 50% at 11:15–13:00 CT | [courses/small-account-futures.md §5] [courses/volume-breakout-system.md §4] |
| Portfolio stops | 5% trailing weekly NLV (WW) ⚠ 15% from peak, flat 24 h (Small Lot); Purdy ruin = 25% drawdown; Rokop pay yourself 15% + 15% at each double | [courses/weekly-wires.md §5] [courses/small-account-growth.md §4] [courses/austin… §5] [courses/small-account-futures.md §5] |
| Process | 25-trade blocks at fixed size; halve size and double the stop if a block fails; size up until "conflicting thoughts" then back off; Plateau method: withdraw 50% at each +150% | [courses/trade-psychology.md §3, §5] |
| Margin-for-error sizing (textbook — the inner size; capital rules above are the outer cap) | Ask "what is the correct size given a known margin for error," not "how much margin is enough." Margin = break-even (implied) vol of the structure − forecast (`orFcst20d`), in vol points; a 1-pt cushion "is no margin for error at all." Worked shape: a 1×2 ratio vertical with break-even 16½% against a 15% estimate (1½ pts) → perhaps **5×10**; the same spread at a 25% break-even (10 pts, "a level the trader has never seen") → perhaps **50×100**. DM example: 2-pt cushion → 40×10, 6-pt cushion → 400×100. "Risk often depends on the characteristics of the strategy, not on the size in which the strategy is executed" — 100 butterflies can be less risky than 25 short straddles. Rank candidates in the same family by vega/edge and gamma/edge (closest to zero wins; ORATS strike Greeks supply both); judge by "the least loss when things go badly. Winning trades always take care of themselves." Kelly/Purdy tables give the capital cap; this gives the position-level cushion — two units, do not mix | [Natenberg p.144–146, 158, 187, 196–198, 202–203 (133–135, 148, 177, 186–188, 192–193) → domains/options-pricing-greeks/books/natenberg-part2-ch07-11.md] [Natenberg p.91 (79) → domains/options-pricing-greeks/books/natenberg-part1-ch01-06.md] [Chan p.190–191 (172–173) → domains/strategy-design/books/chan-2013-algorithmic-trading.md] ⟨textbook check 2026-08-27⟩ |
| Adjustment rule (textbook) | "A delta adjustment made with the underlying contract is essentially a risk neutral adjustment" (its gamma, theta, vega are zero); adjusting with options changes all four Greeks. Selling more rich options to fix delta silently grows the book (the 20-lot 95/105 strangle became 42×27 — "if the market now makes a violent move in either direction, the negative consequences will be greatly magnified"); a new trader "should avoid making adjustments which increase the size of his position." When the size is too large "there are only two choices: decrease the size of the spread or adjust in the underlying market" — even if that means buying options back above the sale price. Applies to §3.1 roll-up after a double, §3.4 "roll up to a new ITM PCS," §3.8 force-the-credit menus. Style: negative gamma adjusts *with* the trend, positive gamma *against* it — choose the family to match how you already trade | [Natenberg p.203–206 (193–196) → domains/options-pricing-greeks/books/natenberg-part2-ch07-11.md] ⟨textbook check 2026-08-27⟩ |
| Per-strategy risk indicator (textbook) | The VIX-scaled row above assumes one sign for all systems; Chan's result is that prior-day VIX > 35 improved a mean-reversion strategy (buy-on-gap APR 8.7% → 17.2%) and destroyed a momentum strategy (FSTX gap APR 13% → 2.6%, Sharpe 1.4 → 0.16). So "halve size when VIX > 25 / `contango` < 0" is right for the trend cards (rows 2/5/8, Ultra fire, Momo) and possibly wrong for the fade cards (rows 6/7, QP/QH, Sandbox IC) — S4 must estimate the indicator effect per system before the classifier applies one threshold. Kelly f = m/s² per *system* as an upper bound, half-Kelly in practice, so losers "wither and die quickly"; CPPI for a hard drawdown floor; the 2% default is "the floor of ignorance" until per-system return series exist | [Chan p.190–191, 198–204 (172–173, 180–186) → domains/strategy-design/books/chan-2013-algorithmic-trading.md] ⟨textbook check 2026-08-27⟩ |
| Kelly as the drawdown rule (textbook) | F* = C⁻¹M across systems (f = m/s² for one), from one-period simple *excess* returns; at the optimum g = r + Sharpe²/2, so the book is levered for Sharpe, not return. Practice: **half-Kelly**, then the smaller of that and (tolerable one-day equity drawdown ÷ worst historical one-day loss) — SPY: −20.47 % Black Monday vs a 20 % tolerance caps leverage ≈ 1, below half-Kelly 1.26; re-estimate on a **six-month trailing window** for ~1-day holds (longer for longer holds), re-apply **daily**: a −10 % day on a $252,800 book at 2.528× cuts it to $188,892 at once. Retail cap: scale every fᵢ by l/Σ\|fᵢ\| (l = 2 overnight / 4 intraday). A decaying system's leverage goes to zero through the trailing window — the systematic form of the "abandon in a drawdown" decision. Purdy's discrete Kelly and this leverage f are different units; take the smallest of half-Kelly, worst-loss cap and the capital rules above | [Chan QT p.110–124, 131–132 → domains/strategy-design/books/chan-quantitative-trading.md] ⟨textbook check 2026-09-03⟩ |
| Cost admissibility (open row — numbers are the operator's) | **Not yet filled (audit lens D, 2026-09-04).** `docs/HORIZON_AND_FEASIBILITY.md` §5 requires here: (a) Carver's one-third rule as a structure-admissibility test — costs ≤ ⅓ of gross Sharpe, h* = 9c²/(k²σ_d²) as its arithmetic; (b) a 40–50% Sharpe haircut before any measured edge feeds the Kelly rows above; (c) the §3 structures inherit the gate (the iron condor needs k ≥ 0.40 or is not a retail structure). Until the operator sets c and k, every Kelly f computed from a backtest Sharpe in this table is un-haircut | [docs/HORIZON_AND_FEASIBILITY.md §1b, §5] |
| Stops by strategy type (textbook) | A stop "realizes the catastrophic loss" in a gap and helps only in a momentum regime (news- or fundamentals-driven moves) where prices will get worse within the trade's life; in a mean-reverting regime (drastic moves without news = liquidity events) it exits at the worst point — "a reversal model for entry signals will never recommend a stop loss." Fade cards (Quick Hits, Sandbox IC, crisis fade in §11) exit on time (O-U half-life of the target) or the mean; momentum cards (Ultra fire, Momo, stack continuation) exit on signal reversal or a stop; momentum holding periods shrink over time as competition arrives. Loss aversion is rational under the time average (Peters–Gell-Mann): refuse repeated bets whose compounded growth is negative even when the ensemble mean is positive | [Chan QT p.123, 127, 169–174 → domains/strategy-design/books/chan-quantitative-trading.md] ⟨textbook check 2026-09-03⟩ |

## 9. Contradictions, open questions, what to measure

**Measured evidence (from `research/`, latest first):**
- **S4 run 1, 2026-09-03 (index-level classifier, walk-forward 2020→2026):** the playbook's v0 router and Regime Detector v10.2 do not beat "always sell premium" (return-weighted −0.05 / −0.07 vs +0.05 SD/day); routing accuracy 27–30% vs 25% chance. Surviving rules with CIs: positive gamma → short premium, don't fade; tier-2 squeeze in positive gamma → short premium (+0.22 SD); crisis (VIX > 30 / backwardation) → fade the 5-day move, never short premium; negative-gamma bear stacks → no reliable family, shorting weakly wrong in this decade. Labels: v0 row 1 = 49% of days, row 13 = 17%; v10.2 BullQuiet 58%, Bear 20% [`research/S4-regime-classifier/RESULTS.md`].
- **S2, 2026-09-03 — dealer-gamma regime measured, 2007→2026 (proxy rebuilt from ORATS OI, re-priced BS gamma, SPX+SPXW complex; `research/S2-gex-proxy-regime/data/`):** positive gamma 63% of days since 2016; P(neg→neg) 0.85. **Negative gamma: next-day |move| 82 bp vs 36 bp, P(|move| > 1%) 42% vs 13%, 5-day realized/implied 0.92 vs 0.70** — and the gap survives inside every IV quintile **but the lowest** (q3 0.68 vs 0.51, q4 0.79 vs 0.51, q5 0.78 vs 0.57 implied SDs; q1 not separated), so it is not the VIX level — but the low-IV positive-gamma day is exactly where a System 1 entry sits, and there the label is untested. Every named crash episode (Feb/Dec 2018, Mar 2020, Jan 2022, Aug 2024, Apr 2025) is ≥ 86% negative-gamma days. **Direction at the swing horizon runs opposite to the vendor story:** following momentum earns +6 bp/10d (adjusted) in positive gamma and −7 bp in negative gamma (9/9 years); SPY 5-day continuation 56% vs 44%. Desk rules that follow: short premium (IC/credit spreads/flies) only in positive gamma; in negative gamma expect reversals — fade at levels, don't chase fires; the squeeze fire is edgeless in both regimes (S1b-v2, S2 Run 4 — the original S1b/S2(B) reads were on the wrong event). Agreement with SpotGamma's own levels is still unmeasured (needs Jul–Aug 2026 strikes) [`research/S2-gex-proxy-regime/RESULTS.md`].
- **S2 part (B)-v2, 2026-09-04 — squeeze fires × gamma regime, on the taught fire:** the run-2 result (on S1b's wrong event) is withdrawn and re-measured on S1b-v2 events: ideal fires *below* Zero Gamma reach +1.5 ATR before −1 ATR **0.32 vs 0.37 above** (−4.8 pp, CI [−5.4, +0.5], wrong sign 8/9 years); a bear ideal fire in negative gamma returns **−104 bp raw over 10 days against the short**. Desk rule unchanged and now on the right event: **in negative gamma the fire is a fade, not a follow; in positive gamma it is a weak continuation; in neither is it the reason for the trade** [`research/S2-gex-proxy-regime/RESULTS.md` Run 4].
- **S1b-v2, 2026-09-04 (same lake, 2016-07→2024-12; chart gate passed as a precision check of the code's 44 fire dates — 38 exact, 2 within one bar, 4 by eye; recall only inside the screenshot windows, SPY 88% / NVDA ≈ 85% / others 100%; the registered operator count ±15% not performed as written) — supersedes S1b:** the daily Squeeze Ultra fire *as taught* — the dot turning **green** after ≥ 3 dots of any colour (black, red, orange; **the operator ruled 2026-09-04 that the black low-compression dot is in squeeze**), spec band math (L = 21, EMA-basis BB, SMA-basis KC with EMA-smoothed TR), histogram direction — has **no directional edge over entering any day in the histogram direction**: adjusted 10-day return +1 bp / −4 bp (train / valid) with CIs straddling zero under day-, week- and month-clustering; **P(+1.5 ATR before −1 ATR) 0.352 / 0.350 vs 0.352 / 0.349 unconditional**; the ideal-squeeze arm 0.357 / 0.335; no tier-depth, red-dot-count, length, momentum-size, IV-percentile or breadth effect (all |ρ| < 0.03). **S1b (2026-09-03) is void as a test of the fire:** its code fired on the red→black *downgrade* — the squeeze loosening, not ending — for 97.3% of its events; those numbers now stand only as the downgrade bar's base rate (also ≈ 0). Desk reading unchanged and now on the right event: on daily bars the fire is a *timing* device inside a regime that must supply direction from elsewhere; it is not a directional signal. The +1.5 ATR first target with a 1 ATR stop is a **35/57** proposition on *any* entry — S3 prices it against the 2.9× trail. Still open: intraday fires (30M–4H, the minute lake) and the fire as a *vol* event for premium selling [`research/S1b-v2-squeeze-fire-taught/RESULTS.md`; `research/S1b-squeeze-fire/HYPOTHESIS.md` Amendment 2].
- **S1, 2026-09-02 (703 lake, ≈1,100 liquid names/day, 2016-07→2024-12):** 10-day realized vol runs at 0.83–0.88 of 30-day implied at the universe median; the most *compressed* (hv_5d/hv_60d or BB/KC bottom quintile) *and* cheapest-implied (pure-HV forecast ÷ IV top quintile) names still realize only 0.87–0.94 of implied. Compression adds +5–8% over coil-only and +1–4% over cheap-only — stable across both blocks, below the pre-registered 10% hurdle — and inside events a *tighter* coil predicts slightly *less* expansion (Spearman +0.07). Desk reading: a squeeze is not a long-vol setup at 10 days; "cheap + coiled" is the least-overpriced premium, still overpriced; the expected 10-day range on such names is ≈ 0.6 × the IV expected move and the MFE ≈ 1.4 ATR (vs ≈ 1.6 ATR for coiled-but-not-cheap names). Direction, the *fire* bar and 20–40-day horizons are untested → S3/S4 follow-ups [`research/S1-surface-compression/RESULTS.md`].

**Contradictions carried into this playbook (default chosen in bold; full register in [ATLAS §4])**

| Topic | Values → default |
|---|---|
| Risk per trade | 2% (MTTU) / 5% (Carter) / 2 → 5% (checklist) / 2–5% (Shames) / 5–15% (Horton) → **2%** |
| Credit-spread target | 80% max (WW slides) / 70% (WW workbook) / 40% profit (QH, Sandbox) / half at 50% (Gambell) / 70–80% (Ashmore) → **swing 70%, day 40–50%** |
| IC target | 80% (noon-to-noon) / 50% (Sandbox) / "40%" (EOD) → **50%** |
| Debit-spread target | 70% of width (WW, Voodoo) / 50% (Small Lot) / ×1.4 (journal) → **70% swing, 50% small account** |
| Extension | Ultra scales 1.5/2.5 ATR; Big 3 +2 → +3 ATR; Momo holds through 3 ATR; Carter's *stop* sits outside 2 ATR → **Ultra ladder; Momo hold only while bars stay coloured** |
| Entry anchor | 21 EMA (Horton) / 8/13/21 zone (Ultra) / daily 5 EMA (Triple) / 10–20 EMA ± 0.33–0.45 ATR (Shames) → **zone ladder** |
| Compression tier | ideal = tier 2 only (Ultra) / "a squeeze is still a squeeze" (Lorna) / high compression fires counter-trend (Voodoo B2, attendee) → **tier 2; tier 1 = neutral row** |
| Squeeze in a range | good between H1/L1 (Sandbox) / mid-channel fizzles (Layup) → **wait for the fire (row 4c)** |
| MA gate | > 34 vs > 55 (same checklist) → **21 EMA everywhere** |
| ADX for shorts | > 20 either way vs "below 20" for sells (cheat sheet) → **> 20** |
| Calendars | VIX nearer 20 (Sam) vs rising-vol substitute for a fly (Starr) → **untested — park** (Natenberg resolves the *logic*, not the base rate: register row N11 below) |
| 2-SD condors | "risk 20 to make 1" vs risk-gauge rungs 2–3 → **not used** |
| Portfolio stop | 5% weekly NLV vs 15% from peak → **5% weekly** |
| Key times (CT) | Carter 8:45/9:20/9:40/10:30/2:20/2:40 vs Gambell 9:00/9:30/10:30/12:00/12:30/2:00/2:30 → **10:30 only shared** |
| Contracts per capital | 1/$10K vs 1/$20K → **1/$20K at 2% risk** |
| Squeeze duration | "8–10 bars" vs Stats Ultra avg run 7, length 5 → **exit on the histogram, not the count** |
| Chasing a fire | Squeeze Intel drops unfilled fires vs Momo "early to MOMO 1–2 bars" → **add only on GBTS** |

**Simpler vs Natenberg — textbook register (added 2026-08-27; every row carries both citations; default in bold)**

| # | Simpler rule (citation) | Natenberg (citation) | Default |
|---|---|---|---|
| N1 | Weekly Wires: "sell a Δ50 put, buy a Δ30 put" *or* "buy a Δ50 call, sell a Δ30 call — puts theta decay in your favor," stated as equivalents with no IV condition [courses/weekly-wires.md §3a, §6] | These are opposite volatility bets: sell-ATM = −Γ/+Θ ("time on its side"), buy-ATM = +Γ/−Θ ("needs the move"); the second has *negative* theta; the IV-vs-forecast comparison decides which leg is ATM [Natenberg p.218, 221 (208, 211) → domains/options-pricing-greeks/books/natenberg-part2-ch07-11.md] | **`iv30d/orFcst20d` > 1 → Δ50/Δ30 PCS; < 1 → Δ50/Δ30 CDS; the WW equivalence is retired** |
| N2 | Sandbox: iron condor Thursday→Tuesday "in all market conditions" [courses/sandbox-strategy.md §3] | A −Γ/−V structure is expected to lose whenever implied < forecast; only positive-vega spreads carry positive theoretical value at IV 17% vs a 20% estimate [Natenberg p.176, 178 (166, 168) → …natenberg-part2-ch07-11.md] | **QDP's > 1.15 gate stands; "all conditions" is retired** |
| N3 | Shames: "slow directional charts with falling volatility → credit spreads … faster charts with rising volatility → debit spreads"; "premium sellers usually win" [courses/true-momentum-pro.md §6] | The decision variable is implied *relative to forecast realized*, not the direction IV is drifting: a falling IV still above forecast favours short vega, a rising IV still below forecast favours long vega [Natenberg p.163, 176 (153, 166) → …natenberg-part2-ch07-11.md]. "Sellers usually win" describes the short-straddle/strangle profile — same expected value as the alternatives, ruin-shaped distribution: "no experienced trader will initiate a strategy where short-term bad luck might terminate his trading career" [Natenberg p.187, 189, 197 (177, 179, 187) → …natenberg-part2-ch07-11.md] | **gate by the ratio, not by IV direction; report every credit card's loss distribution, never its win rate** |
| N4 | Ultra CDS Δ40/Δ20 [SG-notes §A]; Shames CDS/PDS Δ60–70/Δ20–30 [courses/austin-mentorship-q4-2022.md §6]; small-account "pay 20–30% of width" [courses/small-account-growth.md §6] | Both templates leave the ATM (Δ50) leg out; "the at-the-money option is always the most sensitive in total points to a change in volatility," so the mispricing lives there — buy it when cheap, sell it when rich, and let direction force the other leg [Natenberg p.218–219 (208–209) → …natenberg-part2-ch07-11.md] | **cheap: buy Δ50 / sell Δ30; rich: sell Δ50 (PCS) or ITM Δ70/Δ50; the Δ40/Δ20 and Δ60–70/Δ20–30 templates are special cases with the vol input frozen** |
| N5 | Quick Hits (Jan-23 workbook): 8:30–9:30 CT is "almost zero theta decay … pure directional" [courses/quick-hits.md §2] | ATM theta is largest on expiration day and rises through it ("if the option is exactly at-the-money, its theta at the moment of expiration becomes infinitely large"); JC's own EM print decays 27 → 21.28 by 10:00 CT. What he observes is a gamma/delta-dominated first hour, which the gamma–theta pairing predicts; "zero theta" is the wrong description [Natenberg p.122, 130 (111, 119) → domains/options-pricing-greeks/books/natenberg-part1-ch01-06.md] | **restate as "first hour = gamma/delta-dominated for ATM spreads"; JC's later "theta decay is SO FAST late in the day" is the consistent statement** |
| N6 | Layup: "decay is slowest 120→90 days, most rapid under 30 days" [courses/layup-strategies.md §2] | True for ATM options only; for ITM/OTM options theta and gamma *fall* as expiration approaches — an OTM long's decay does not accelerate in the last week, it has mostly happened [Natenberg p.129–131 (118–120) → …natenberg-part1-ch01-06.md] | **ATM-only rule; OTM/ITM legs use distance rules (EM multiples), not time rules** |
| N7 | Momo: after a double, sell and roll up to the current ATM (FUTU 6.25 → 12.50) [courses/monster-momentum.md §4]; QH "roll up to a new ITM PCS" after target [courses/quick-hits.md §4] | Rolling a winner up to the new ATM *buys* the now-most-expensive leg after the move has raised IV — the book would sell it (ATM rule); and both rolls are *option* adjustments that increase position size while options are rich — "avoid making adjustments which increase the size of his position" [Natenberg p.203–205, 219–221 (193–195, 209–211) → …natenberg-part2-ch07-11.md] | **roll as a spread (sell the new ATM against the new ITM) or take size off; never a size-increasing roll into rich IV** |
| N8 | Capital-only sizing: 1 contract per $10K (Sandbox/QH) ⚠ per $20K (Austin); 5% per trade [courses/sandbox-strategy.md §5] [courses/austin-mentorship-q4-2022.md §5] [courses/options-flow-secrets.md §5] | Size by how far volatility can move before the position loses — a 2-pt cushion → 40×10, a 6-pt cushion → 400×100; capital and cushion can coexist (capital caps the outer size, margin for error sets the inner), but the library never states the second [Natenberg p.144, 197–198 (133, 187–188) → …natenberg-part2-ch07-11.md] | **two-stage rule (§0, §8): outer = 2% / 1 per $20K, inner = break-even IV − forecast** |
| N9 | IV-percentile gates: `ivPct1y` > 69 red / < 29 green decides buy vs sell from IV's own 252-day rank [ATLAS §4] [indicators/iv-percentile.md §3] | Buy vs sell is decided from IV vs a *forecast*: "by comparing implied volatility to a forecast volatility, a hedger ought to be able to make a sensible determination"; an instrument at a persistently high IV rank can still be cheap versus forecast; level is read relative to the instrument's own long-term mean and cone, so fixed numbers do not transfer across names [Natenberg p.270–272, 284, 291 (261–263, 275, 282) → domains/options-pricing-greeks/books/natenberg-part3-ch12-14.md] | **percentile = prior on the card; `iv30d/orFcst20d` = the gate (with the §0 circularity caveat)** |
| N10 | Henry: aggression by tenure — "new traders 1×2, experienced 1×3" [courses/henry-butterfly.md §2d] | Ratio and size follow the spread's break-even volatility, not the trader's tenure; "never > 3 shorts per long, always net credit" is a margin-for-error rule in disguise and survives [Natenberg p.197–198 (187–188) → …natenberg-part2-ch07-11.md] | **ratio from the cushion; Henry's cap kept** |
| N11 | Calendars: Sam "nearer VIX 20 than 35" vs Starr put calendar on a fireline break "to gain from rising vol" [courses/austin-mentorship-q4-2022.md §6, §9] [courses/voodoo-lines.md B6] (parked above) | Long time spreads pay when IV is low and expected to rise *and the market sits still*; a big move collapses the spread, so the Starr case is allowed only with an explicit forecast that the IV rise dominates — the two are not the same trade [Natenberg p.160–163, 178 (150–153, 168) → …natenberg-part2-ch07-11.md] | **pre-event coil calendar (Sam/Bruce) = designed use; post-break vol-bet calendar (Starr) = exception, needs the forecast stated; park lifted to this rule** |
| N12 | Sandbox / Quick Hits / Small Lot "delta 30 / delta 20/10" strike rules and "2-SD IC ≈ 95% win rate" [courses/sandbox-strategy.md §3, §7] [courses/quick-hits.md §2] [courses/small-account-growth.md §6] | Delta ≈ P(ITM) is "only an approximation," the label itself moves with the vol input, and a 90% hit rate can be negative expectancy (the 10-delta seller who loses more than nine premiums on the tenth) — Carter's own "risk 20 to make 1" objection [Natenberg p.113–114, 121 (102–103, 110) → …natenberg-part1-ch01-06.md] | **report loss distributions with every delta rule; the 2-SD condor stays "not used"** |

**Open questions the library does not answer**: the identity of Ultra's "three dynamic filters" and why tier 1 is excluded; Momentum Continuation/Reversal internals and signal-window semantics; QuantPivots exact SD basis and the two boolean inputs; Voodoo anchors (editorial); SpotGamma VT/Hedge Wall/Key Gamma computation and any hold/breach statistics; HIRO Flow-Alert threshold; Squeeze Intel grade weights and the hidden RS input; a numeric stop for Momo swings; BWB exit rules (deck silent); calendar construction (silent); VIX-expiration handling (silent); VIX3M/VIX (not in library); whether "5% risk" means premium paid or max loss [SG-notes §F] [courses/monster-momentum.md §13] [courses/sandbox-strategy.md §13] [courses/henry-butterfly.md §13] [courses/options-flow-secrets.md §13].

**What to measure — the ten playbook rules most worth testing**

| # | Playbook rule | Test | ATLAS §8 / new |
|---|---|---|---|
| 1 | Row 4a: ideal (tier-2 + stack) beats non-ideal tier-2 and tier-3 with the stack | 10-bar max close in ATR14 units | H1, H2 |
| 2 | Row 1 vs 2: fires below VT/Hedge Wall reach 2.5 ATR more often; above stall at Large Gamma | fire magnitude by gamma regime; range ≥ 1.5× median below Zero Gamma | SG-skill §5 #4, #6; SG-notes E8, E12 |
| 3 | §0 partials: ⅓ ladder vs hold to histogram exit vs 1&2 ATR | MFE capture and give-back; bars-to-inflection distribution vs "8–10" | H3, H7 |
| 4 | Row 6/7: IC at QP H2/L2 vs ± `impliedMove` wing, same expiry | realized win rate and P&L; weekly containment 9.8%/7.5% out of sample | H10, H11 |
| 5 | Pricing gate: debit vs credit choice by `iv30d/orFcst20d` and `ivPct1y` | realized/implied ratio of fires with IV pct < 29 vs > 69 | H18 |
| 6 | Row 3 / §5 vetoes: 2 closes below D21 as the stop, vs 1 close, vs ATR trail | 10-day forward return after the flip; whipsaw count | new (small-account-growth H2) |
| 7 | Row 8/13: Big 3 reversal checklist vs oversold-only (weekly −2 ATR) | 20-day return of checklist-complete vs touch-only entries | new (big3 H5) |
| 8 | Row 12: pin at Key Gamma on OPEX, post-OPEX expansion; Key Delta ITM reversal | abs(close − KGS)/ATR on OPEX vs other days; Monday range | SG-skill §5 #8, #9 |
| 9 | §3.8: credit-open flies vs debit-open, ~50 DTE, short strike at a level | win rate by open-credit sign; pin frequency at Voodoo/gamma strikes vs random strikes | new (henry H1, H5); H19 |
| 10 | §8 slot rules: Squeeze Intel 10-slot / 5-day TTL and its 3.8%-below-close limits | fill rate and return conditional on fill; grade vs `pc_vol` alone | H8, H9 |
| S4 | §11 classifier: the morning environment label predicts which §10 system has the highest base rate that day | per day: label from the §11 rule table; per system: hit rate to +1.5 ATR before −1 ATR (or 50% of credit before 2× credit) on its own signals; test whether P(hit given label = designed-for) exceeds P(hit given label ≠ designed-for) by ≥ 10 pts with ticker-grouped CV and BH-FDR across systems | new — `research/S4-regime-classifier/HYPOTHESIS.md` (pairs with S2 [docs/SIGNAL_RESEARCH.md §6]) |

Everything above the line is a hypothesis until one of these runs; the desk trades the defaults at 2% while the research engine measures them [QDP §3].

## 10. System playbooks — one card per Simpler system

Uniform fields: **(a)** designed-for regime (§1 readings) · **(b)** wrong-regime failure mode · **(c)** setup definition (indicator conditions) · **(d)** entry trigger + timing · **(e)** structures, DTE/delta · **(f)** targets / stops / partials · **(g)** SpotGamma level used · **(h)** ORATS gate · **(i)** scan / watchlist · **(j)** instructor + sources · **(k)** the one rule. "Not taught" means the course files are silent; ⟨synthesis⟩ marks the notes-writer's mapping (each course's own §10 "where SpotGamma/ORATS plug in" is notes-writer text, not instructor text).

### 10.1 Squeeze Ultra (bull and bear)
| | |
|---|---|
| a | Bull: D (or W) tier-2 compression with EMA8 > 13 > 21, 13 and 21 rising; price in or pulling into the 8/13/21 zone; index row 1/3/4a. Bear: 8 < 13 < 21 falling **and close ≤ SMA50**; row 4b. Timeframes used: D, 1h, 2h, 78m, W (195m never appears) [SG-notes §A] |
| b | In chop with no stack the arrow never prints ("no arrow? no ideal squeeze"); in a walk-day/negative-gamma flush the zone fails and price "drops below the green box for a day or two" — the taught answer is scratch on the snap-back, not a hard stop; positive gamma stalls the fire at the first Large Gamma [SG-notes §A] [SG-skill SKILL.md §2] |
| c | BB(EMA_L, 2σ) vs KC(SMA_L midline, EMA_L(TR) × 1.0/1.5/2.0), L = 13 intraday / 21 daily+; ideal = Δ_1.5 ≤ 0 **and** Δ_1.0 > 0 (tier exactly 2) + stack; "Low fired" is the only true release; `isSqueezeOver` = tier 0 [indicators/squeeze-ultra.md §3–4] |
| d | Arrow present + price in the zone → pre-placed GTC ladder (6.20 / 5.15 / 4.10 + 3.00 flush on a $9 option); "with 1 arrow assuming we are in the buy zone. Scale in"; don't wait for the 21 [SG-notes §A] |
| e | Stock; ≥ 30-DTE slightly-ITM Δ70 call ("ok to 60"); OTM CDS 30 DTE Δ40/Δ20; ATM PCS 30 DTE. No directional straight options without a squeeze [SG-notes §A] |
| f | ⅓ at 1.5 ATR(14), ⅓ at 2.5 ATR or 1.618 ext, rest on Early In/Out (7, 9); final exit after 2 bars of histogram colour change; "normal range" = 21 EMA ± 1.5 ATR; stop = conditions no longer true, scratch on failure [SG-notes §A] |
| g | Taught: "Squeeze Ultras often lead into gamma squeezes… dealers buy ES to cover short SPX calls" — Call Wall as the squeeze target [SG-notes §A p32]; zone ∩ Put Wall/Hedge Wall = confluence ⟨synthesis⟩ [SG-skill workflow-daily.md §7] |
| h | Not taught (no IV rule in the deck). Desk gate: `iv30d/orFcst20d` < 0.9 → call/CDS, > 1.15 → PCS; `er_days` > 14 ⟨synthesis⟩ [QDP §2] |
| i | Simpler Scanner "Squeeze + Sushi", "78M ideal squeeze" (≥ 80% of 52-wk range), "ultra + sushi optionable"; Multi-Squeeze labels 15m/1H/4H/D/2D/W [courses/scanner-watchlist-building.md §7] [SG-notes §A] |
| j | John Carter (code: Lorna St. George) [SG-notes §A] [indicators/squeeze-ultra.md] [indicators/multi-squeeze-ultra.md] |
| k | "Ideal settings or not ideal settings — that is the ONLY question" — tier 2 plus the stack, bought in the zone [SG-notes §A p47] |

### 10.2 Squeeze Pro / TTM Squeeze
| | |
|---|---|
| a | Any TF; compression on the traded TF with the histogram giving direction; rows 4a–4c; "3–5 red dots before positioning" [courses/quick-hits.md §3] |
| b | Mid-channel squeezes "fizzle after 4 bars" (Layup) ⚠ "good between H1/L1" (Sandbox); high-compression fires counter-trend (attendee, Voodoo B2); index squeezes stall at Large Gamma in positive gamma [courses/layup-strategies.md §12] [courses/voodoo-lines.md B2] [SG-skill SKILL.md §2] |
| c | `TTM_Squeeze(20, 1.5, 2.0, 1.0)`: BB SMA20 2σ vs KC SMA20 + SMA20(TR) × 1.0 (High, orange) / 1.5 (Mid, red) / 2.0 (Low, black); fire = first bar out of any tier; histogram = LinReg_20 of close − ½(Donchian mid + EMA20) [ATLAS §2b–c, §3] |
| d | Fire bar with histogram sign in your direction, or a pullback to the 21 EMA while still in squeeze; "8–10 bars" rule of thumb ⚠ Stats avg run 7 [ATLAS §3, §5] |
| e | Legacy: Δ90 call ~34 DTE (hourly squeeze); Δ70/Δ50 ~90 DTE (daily) [courses/quick-hits.md §6]; otherwise inherits 10.1/10.4 |
| f | 8–10 bars or first histogram inflection; watchlist column shows `Fired:N Long/Short` for 5 bars [courses/triple-squeeze-pro.md §7] |
| g | Not taught; Call Wall/Key Gamma as the fire target ⟨synthesis⟩ |
| h | Not taught; ORATS analogue of compression = `orHv5d/orHv90d` low; trade filter = that AND `orFcst20d/exErnIv30d` high [ORATS catalog §4] |
| i | TOS watchlist column (Purdy 2019/2020): L/M/H tier counts, lime when fired ≤ 10 bars [courses/triple-squeeze-pro.md §7]; Stats Ultra for base rates [indicators/squeeze-stats-ultra.md] |
| j | Carter / Purdy [ATLAS §3] [indicators/triple-squeeze-pro.md §3] |
| k | "Trading WITHOUT a squeeze is a recipe for getting beaten up in the chop" — but a squeeze is a timing tool, not a direction tool [courses/big3… §1] |

### 10.3 Triple Squeeze Pro
| | |
|---|---|
| a | Stock + sector ETF + index all in squeeze on the same TF (W/D/30m/10m), daily 8 EMA > 21 EMA, within 10% of highs; rows 4a, 1 [courses/triple-squeeze-pro.md §2a, §3] |
| b | Stock squeeze with sector and index at "0-None" compression "fails so quickly" (MSFT Sep-23) — "NO institutional support"; gaps into the 1.5-ATR band = "feed the ducks and wait" [courses/triple-squeeze-pro.md §1, §3] |
| c | `ST_TripleSqueezePro` 10 rows (red = in squeeze on chart TF); HTF Keltner = daily 5 EMA ± 1.5 × ATR (EMA-smoothed); Layup Channels (8, 3, 34) [courses/triple-squeeze-pro.md §2a–c] |
| d | Accumulate at the daily 5 EMA ("very rare to enter at the 21") or at the 34-bar/3D/8D channel lows; "layup" when 2–3 converge; NVDA 10-min entered the day the stack turned red, held overnight [courses/triple-squeeze-pro.md §3] |
| e | ATM PCS (large) + smaller OTM CDS or straight calls, 1–8 DTE weeklies (NVDA 875/850 + 885/900 ×100); flies at a level ~10 DTE (ASML 970/1000/1030 @3.60) [courses/triple-squeeze-pro.md §6] |
| f | First target = daily 5 EMA + 1.5 ATR band ("gives it pause"); stops outside the 2-ATR daily band; intraday ATR(9, 2.9) flip [courses/triple-squeeze-pro.md §4] |
| g | Not taught; stock, sector ETF and SPY all between Put Wall and VT = "support" case ⟨synthesis⟩ [courses/triple-squeeze-pro.md §10] |
| h | Not taught; `ivPct1y`/`ivRank1y` to decide whether the PCS or the CDS carries size ⟨synthesis⟩ |
| i | ST Scanner "Daily Triple Squeeze Pro" (compression, sector compression, SPY compression, weekly ✓, OI, short %) [courses/triple-squeeze-pro.md §7] |
| j | John Carter, Mar 2024 [courses/triple-squeeze-pro.md] |
| k | "The biggest moves happen when an index, sector and a key top-10 stock in that sector all have a squeeze" [courses/triple-squeeze-pro.md §1] |

### 10.4 Big 3 (A+, Slingshot, bear)
| | |
|---|---|
| a | Trend + structure + momentum all aligned inside a squeeze, entered at the 21 EMA; indices above W and D 21 EMA for longs; rows 1, 3, 4a (bull) / 4b, 8, 9 (bear) [courses/big3… §2, §3] [courses/austin… §2b] |
| b | "A squeeze WITHOUT a white dot is a glorified chop-fest"; entries > 2 ATR above the 21 EMA have inverted R:R (MSFT −29/+18 rejected); losing the buy signal = "IMMEDIATELY stop buying the dip" [courses/big3… §1, §3] [courses/austin… §2b] |
| c | Code: sqz = BB(SMA20, 2σ) inside KC(SMA20 + 1.75 × SMA20(TR)); 15 bull tests (MACD 24/52/9 hist > 0 and rising; SMA50/EMA21/SMA200 rising; 5>8>21>34 stack + EMA21 > SMA50 + EMA8 > SMA200 + close > SMA200 + SMA50 rising; close > EMA21/SMA50/SMA200; EMA8 > EMA21/SMA50/SMA200; EMA21 > SMA50/SMA200; SMA50 > SMA200; close > ATR stop(9, 2.4)); **A+ = sqz and score = ±15** ⚠ class "±12"; **Slingshot** = sqz + all 14 non-momentum tests + hist on the wrong side but turning; ENTRY zone = A+ and (close − EMA21)/SMA14(TR) ≤ 1.25 (1.5) [indicators/big3-squeeze.md §3] [indicators/big3-slingshot-signals.md §3] |
| d | White dot + price at the 21 EMA "launching pad"; R:R check risk = distance to 21 EMA vs reward = distance to +3 ATR line; 2022 needed the TF above to agree; slingshot = "heads-up," becomes A+ on the MACD cross [courses/big3… §3, §2c] |
| e | Δ70 calls/puts; ATM PCS/CCS; call flies (NVDA 940/950/960); DTE: D 30+, 4h 10–15+, 2h–15m 5–10+, 5m 2–5+; no IV condition [courses/big3… §6] |
| f | +2 ATR (2022) → +3 ATR line on KC(21, EMA, ×3.0) (2024); stop = white dot lost and close below the 21 EMA "at the latest"; PCS GTC at 80% of max [courses/big3… §4] [courses/austin… §4] |
| g | Not taught; walls between the 21 EMA and the ±3 ATR line as partial points; Step 1 "check the indices" ≈ above/below VT ⟨synthesis⟩ [courses/big3… §10] |
| h | Not taught; ±3 ATR target vs ORATS implied move for the expiry ⟨synthesis⟩ |
| i | +12 Bull / −12 Bear scans (tos.mx/!1GqYpPT3, !XZP7uwJR); watchlist columns Green/Red A+, B3, slingshot; B3 Score Sheet (W+D+4H+1H+30M, max 60) ranking indices → sectors → "money makers" [courses/big3… §7] |
| j | Taylor Horton, 2022 + 2024 [courses/big3-signals-and-squeeze-masterclass.md] [indicators/big3-*.md] |
| k | "IF THERE IS NO WHITE DOT, WE DO NOT HAVE A TRADE" [courses/big3… §1] |

### 10.5 True Momentum Pro (TM score, weekly scorecard, HiLo Elite)
| | |
|---|---|
| a | Trend: TM score ≥ 75 (Bull) / ≤ −75 (Bear), slow line sloped, MAs 10/20 EMA > 50/200 SMA angled; range: score −44…44 or "neutral-bull/bear" → HiLo governs; "most powerful TFs 5m/15m/60m/4h/D/W"; rows 1, 3, 8, 9 (trend) / 6, 7, 4c (neutral) [courses/true-momentum-pro.md §2f, §2h, §3] |
| b | TM "works best in trending markets"; in a range the fast line crosses back and forth ("messy") → wrong tool; HiLo in a trend gives "box of bees" and countertrend arrows that "only imply mean reversion to the MAs" ("don't be an arrow monkey"); HTF pre-fill repaints up to 45 points until the HTF bar closes [courses/true-momentum-pro.md §2f–g, §3] |
| c | Score = MA structure (EMA10>20 = 2, EMA10>SMA50 = 3, EMA20>SMA50 = 3, SMA50>SMA200 = 2 → 35/30/20/10/5) + ATR stop(10, 3.1, EMA) ±5 + MACD (55/75/55 daily) ±5 + TM spread TO (±45) + HiLo HLP (±20); bands ≥ 100 Max Bull, 75–99 Bull, 45–74 neutral-bull, −44…44 neutral; HiLo = full stochastic K = 99 (D) / 50 (intraday, W+), EMA 3/3, 15 up-rungs + 15 down-rungs + ROC triggers; thrust latch; Strong = ≥ 2 triggers; slingshot = flip within 2 bars outside 40–60 [indicators/true-momentum-score.md §3] [indicators/hilo-elite.md §3] |
| d | Trend Buy bubble: score ≥ 95 → pullback into 10 EMA ± 0.33 ATR; 75–94 → 20 EMA ± 0.45 ATR (ATR length unstated); reversal bubbles on score transitions (95 → ≤ 65, 75 → ≤ 55, ≤ 45 → ≥ 75) "work best with lower-TF confirmation"; L.M.T. gate: Level (Swing Levels 50/100/100/150/200, VWAP, fibs, Voodoo, QP, **SpotGamma walls**) → Momentum shift → Trigger (close through level, HiLo thrust, HOLB/LOHB, lower-TF 10/20 cross); "candle close is key" [courses/true-momentum-pro.md §3] |
| e | Full alignment: Δ70 calls/puts at 45 or 21 DTE; debit D50–70/D30–20 (10–28 DTE); wide/OTM flies centred at resistance. Neutral: credit spreads D50/D10–20 ("bread & butter"), ITM flies, ICs, unbalanced flies, ratios (advanced) [courses/true-momentum-pro.md §6] [courses/austin… §6] |
| f | Targets = prior swings, fib .618/.382, symmetry 1.00; stop = "what got me in changed" (S/R break, momentum change, index change, ATR flip); move stops up on Extreme/redlining/negative divergence [courses/true-momentum-pro.md §4] |
| g | Taught: "SpotGamma Walls" listed as Levels in L.M.T. and "SpotGamma levels (optional)" as structure [courses/true-momentum-pro.md §2a, §3] |
| h | Taught (as an on-chart study): IV percentile > 69 red / < 29 green, 252-day; ORATS `ivPct1y` replaces it; "SETUP + MARKET VOLATILITY determines best strategy" [indicators/iv-percentile.md §3] [courses/true-momentum-pro.md §6] |
| i | Simpler Scanner; Max Bull / Bear TOS scans (links only); Weekly Score Sheet 121 symbols × (W, D, 4H, 1H, 30M), STRENGTH = (3W + 3D + 4H + 1H + 30M)/9; TWIM process: index → sector → stock, VIX/HYG/TNX/DXY first [courses/true-momentum-pro.md §7] [courses/austin… §7a] |
| j | Sam Shames, May 2026 [courses/true-momentum-pro.md] [indicators/true-momentum*.md] [indicators/hilo-elite.md] |
| k | "The tide first, boats second" — index > sector > stock, then follow the signal [courses/austin… §1] |

### 10.6 Monster Momo — Momentum Continuation
| | |
|---|---|
| a | Trending/expansion in negative gamma or a fresh squeeze→MOMO; daily MOMO bars with 30M grey-bar pullbacks; index days ≥ 1.5%, stocks 8–20%; rows 2, 5 [courses/monster-momentum.md §1, §2.3] |
| b | "MOMO doesn't always result from a squeeze"; ≥ 6 daily momo bars = "long in the tooth"; in positive gamma the bars go grey at the first Large Gamma; a "hangover" follows every spike; on SPX/NDX the volume filter must be off (no volume) [courses/monster-momentum.md §3.1, §4, §2.1] |
| c | Proxy from the spec: high touched BB(20, 2σ) upper within `signalWindow` (5) bars **and** volume > SMA50 **and** MACD(12, 26, 9) hist ≥ 0 → blue bar (yellow mirror); grey = none; MTF labels MC per slot [indicators/momentum-continuation-reversal.md §3] |
| d | GBTS: with the daily (or 30M) in MOMO, buy the grey-bar pullback to the 8/21 EMA, a Voodoo/QP level or the 50–61.8% pocket; "5M GBTS while 30M MOMO = BTFD"; "early to MOMO" 1–2 bars in preferred; London fix 10:00 / Euro close 10:30 CT reversal times [courses/monster-momentum.md §3.1–3.2] |
| e | ATM calls 1–5 weeks, roll to the new ATM after a double; OTM CDS for the following week; SPX 0DTE credit spreads in the fib pocket (parked) [courses/monster-momentum.md §6, §4] |
| f | Trail the 21 EMA / hold while 8 EMA rises and bars stay blue; exit on grey bars + 8 EMA flattening + red arrow; no numeric stop taught [courses/monster-momentum.md §4] |
| g | Taught by a member and reproduced by JC: "Gap down into daily QP L1, SG PW and 5950 — SG Hiro holding and slowly turning up → enter OTM PCS"; walls "melted like buttah" under momo [courses/monster-momentum.md §3.2] |
| h | Not taught ("IV went bonkers" only); use IV30/HV20 and earnings flags before buying momo calls into a crush ⟨synthesis⟩ [courses/monster-momentum.md §10] |
| i | TOS Stock Hacker: All Optionable, Last ≥ 20, Vol ≥ 1M, cap ≥ $1B, `ST_MomentumContinuation()` daily (72 hits) or weekly/monthly; prefer < 10M shares/day; Weeklys intersect [courses/monster-momentum.md §7] |
| j | John Carter (code Eric Purdy), Jun 2025 [courses/monster-momentum.md] [indicators/momentum-continuation-reversal.md] |
| k | "MOMO on the 30M and grey bars on the 5M? BTFD" — and "don't catch a falling knife" when the momo is against you [courses/monster-momentum.md §2.3, §3.1] |

### 10.7 Monster Momo — Momentum Reversal (with 10x bars and MTF labels)
| | |
|---|---|
| a | After a momo run, on the 30M/daily; "for the MM Reversal to show, we must first have experienced some Monster Momentum"; rows 5 → 3 (exit) and 8/9 (reversal entry) [courses/monster-momentum.md §2.2] |
| b | Arrows on coloured bars only "pause"; arrows on grey bars reverse; waiting for the opposite momo signal on the 30M/daily "gives up the ENTIRE move"; "a green arrow is great but you can't just buy and sell when you get those" [courses/monster-momentum.md §1, §3.1] |
| c | MR: first close above the high of the most recent 21-bar-low bar (HOLB) → buy; first close below the low of the 21-bar-high bar → sell; `ReversalBuy` = buy ∧ PL ≤ signalWindow; true one-shot per fresh extreme. MTF labels: bright = current bar, dark = prior 5 bars; lowest visible TF = chart TF. **10x bars** are a separate ADX/DMI colouring study (green aligned / yellow neutral / red bearish, `ST_10x(14,20,20,30)`) that JC runs alongside [indicators/momentum-continuation-reversal.md §3–4] [courses/monster-momentum.md §2.2] [ATLAS §9] [courses/small-account-growth.md §2c] |
| d | Red arrow + grey bars + 8 EMA flattening = exit / get ready to go opposite; 30M green arrow after a momo flush = first look at longs (TSLA 6/10/25); Lorna waits for grey bars on the 5m to confirm [courses/monster-momentum.md §3.1, §4] |
| e | Reversal entries: PDS (COIN 240/255 @5.25 after daily/4h/2h red arrows); cheap next-day calls + OTM CDS (TSLA 6/5/25) [courses/monster-momentum.md §6, §9] |
| f | Not taught beyond the arrow/grey exit; "MOMO UP typically results in MOMO DOWN — don't get caught holding the bag" [courses/monster-momentum.md §4] |
| g | Not taught; Put/Call Wall as the GBTS/reversal level ⟨synthesis⟩ [courses/monster-momentum.md §10] |
| h | Not taught |
| i | `ST_MomentumReversal().SellScan` daily (20 hits), 2H reversal scan [courses/monster-momentum.md §7] |
| j | John Carter / Purdy [courses/monster-momentum.md] |
| k | "Red arrows with blue bars I'm not concerned; red arrows with grey bars and you are looking at a steeper retracement" [courses/monster-momentum.md §3.1] |

### 10.8 Ready Aim Fire Pro (+ RAF scan)
| | |
|---|---|
| a | Range-bound reversion (ADX < 20) and staged reversals at levels; "Ready, Aim, oversold/overbought arrow is the STRONGEST signal"; RAF sell at a fireline (Voodoo GPS 2025); rows 6, 9, 13 [courses/small-account-growth.md §2a–b] [courses/voodoo-lines.md C] |
| b | In a trend the counter "Ready/Aim" keeps counting against the move ("mostly just watching" territory); not taught as a standalone entry — Carter uses it "if there is not a squeeze" [courses/scanner-watchlist-building.md §2] ⟨synthesis: trend failure⟩ |
| c | Three EMA-smoothed stochastics 5/3, 8/5, 17/5 normalised to ±1; SC counter: Ready = ±1, Aim = abs(SC) ≥ 2 (k1 crossing k2 inside k2's regime, reset on regime change); Fire = slope turn of the Fisher transform of k3 (MajorBuy/MajorSell arrows at the trough/peak); Pro filter TEMA28 displaced 14 ± ½ ATR10, ADX up-turn "thrust" squares; chart default `RAF Pro (28, 1.2)` [indicators/ready-aim-fire.md §3] |
| d | Fire bar from beyond ±1.2 with an Aim count (scan default RAFLevel 2, MustFire yes); JC: tag the upper BB with a "Ready" and target the 21 EMA; lower band + Ready/Aim + oversold arrow → "bigger move THROUGH the mean" [indicators/ready-aim-fire.md §4] [courses/small-account-growth.md §2b] |
| e | Reversion to the 21 EMA: puts, PDS, CCS, or a fly around the 21 EMA [courses/small-account-growth.md §2b] |
| f | Target = 21 EMA (or through it to the opposite band); stop not taught [courses/small-account-growth.md §2b] |
| g | Not taught; RAF sell within 0.25% of a Call Wall as the fireline analogue ⟨synthesis⟩ |
| h | Not taught |
| i | ST Scanner "RAF Sell/Buy," "RAF Pro Thrust Sell/Buy," "RAF Mid-Range Sell"; `ST_RAF_Pro_Scan` plots RAFBuy/RAFSell/Pro_Trend/Pro_Thrust [courses/triple-squeeze-pro.md §7] [indicators/ready-aim-fire.md §4] |
| j | David Starr / Purdy [indicators/ready-aim-fire.md] [courses/voodoo-lines.md C] |
| k | "Oversold is not enough" — take the Fire from beyond the band with an Aim count, at a level [indicators/ready-aim-fire.md §4] [courses/big3… §7] |

### 10.9 Top Hat
| | |
|---|---|
| a | Multi-TF exhaustion (D, W, M) — a hedging / profit-taking cue in rows 1, 2, 5, never an entry; Bottom Hat = row 13 capitulation flag [indicators/top-hat.md §1] |
| b | In a monster-momo regime price rides outside the band (Momo: hold through 3 ATR) — fading a Top Hat there is the "don't catch a falling piano" mirror; the scan is single-TF and "materially weaker" [indicators/top-hat.md §4] [courses/monster-momentum.md §12] |
| c | High > EMA20 + 2.5 × SMA20(TR) on D **and** W **and** M (low < lower for Bottom Hat); W/M channels use the forming period (leakage) [indicators/top-hat.md §3, §5] |
| d | Not taught as a trigger; pair with Momentum Reversal / 2 closes below D21 before acting ⟨synthesis⟩ |
| e | Not taught; playbook use = buy index puts for the "1 against" slot [courses/weekly-wires.md §5] ⟨synthesis⟩ |
| f | Not taught |
| g | Not taught; Call Wall breach with a Top Hat = gamma squeeze in progress, not a fade ⟨synthesis⟩ |
| h | Not taught |
| i | `TopHat`/`BottomHat` scan plots (single TF) [indicators/top-hat.md §4] |
| j | Purdy (Simpler study) [indicators/top-hat.md] |
| k | Hats mark where to lighten, not where to short [indicators/top-hat.md §1] |

### 10.10 Darvas signals
| | |
|---|---|
| a | Consolidation boxes in a trend (row 1/2 continuation, row 4 base building) [indicators/darvas-quantpivots-multicross.md A1] |
| b | Not taught; box breakouts on low volume are "worthless" by the Layup rule ⟨synthesis⟩ [courses/layup-strategies.md §3] |
| c | 6-state box machine: top must survive 2 bars, then a bottom must survive 2 bars → confirmed box from T+4; breakout = high > boxHigh or low < boxLow; 8-bar fractal minor high/low arrows (need 7 forward bars); backward extensions read the *next* breakout (future data) [indicators/darvas-quantpivots-multicross.md A3–A5] |
| d | Not taught in any course file; `breakoutLong/Short` are internal and not scannable [indicators/darvas-quantpivots-multicross.md A4] |
| e–h | Not taught |
| i | None (no plots for scanning) [indicators/darvas-quantpivots-multicross.md A4] |
| j | Purdy study; no course [indicators/darvas-quantpivots-multicross.md] |
| k | Ignore the backward extensions and the un-confirmed fractal arrows — both use future bars [indicators/darvas-quantpivots-multicross.md A5] |

### 10.11 Quick Hits (snap-back and continuation, QH + MACD 3/10/16)
| | |
|---|---|
| a | Intraday SPX in "violent chop" — price 0.75–1% from the 8×15m / 21×30m EMAs snaps back; rows 6, 7 intraday; big days (±1%) → continuation only [courses/quick-hits.md §1–3] |
| b | Walk-up/walk-down days: "if you FREEZE, you are dead"; signals between the band and the MA are "CRAP"; after 1:30 CT "weird closes"; NDX "you have to be right" [courses/quick-hits.md §2–3] |
| c | HTF EMAs 8@15m (0.75% band), 21@30m (1%), 50@60m, 5@D; Squeeze Rotation (6-TF histogram) and Trend Rotation Reg (MACD 3/10 EMA, class "3/10/16") / SD (200-bar z); dots = turn, arrows = cross; 20-min zero-cross = DBAD; hourly KC ×3.0 [courses/quick-hits.md §2] [indicators/trend-rotation.md] |
| d | Snap: ≥ 0.75% from both EMAs + 1m dots + 5m dot + early 1m arrow → ATM credit spread; rollover: back at the 21×30m with 1m dots → continuation spread; wait 30–45 min after the open; windows Sep-22 8:30–10:30 ⚠ Jan-23 9:30–1:30 [courses/quick-hits.md §3] |
| e | ATM/slightly-ITM SPX credit spreads $10/$15/$25 wide; OTM 15–25 pts midday; Δ20/10 $50-wide "drama free"; ICs outside the EM after noon; 30M turn/squeeze → 1–2 day debit spread (parked: 0DTE) [courses/quick-hits.md §6] |
| f | 40% of credit (60% buy-back) ⚠ 30% before 10 CT, 50% OTM/IC; $2 adverse on a $10-wide → 30-min timer; opposing 5m arrow / DBAD = out; hit the daily goal → stop [courses/quick-hits.md §4] |
| g | Not taught ("key level = bonus"); Call/Put Wall and VT as the bonus level, HIRO for the walk-day read ⟨synthesis⟩ [courses/quick-hits.md §10] |
| h | Not taught; EM from the ATM straddle = ORATS `impliedMove`; 70% containment [courses/quick-hits.md §2] |
| i | None — universe is SPX (SPY/QQQ/TSLA/ES optional) [courses/quick-hits.md §7] |
| j | John Carter (code Purdy), Sep 2022–Jan 2023 [courses/quick-hits.md] [indicators/squeeze-rotation.md] [indicators/trend-rotation.md] |
| k | "It's not about every arrow. It's about the arrows when markets get too far away from" the three MAs [courses/quick-hits.md §3] |

### 10.12 Sandbox (QuantPivots + Quick Hits, incl. the IC)
| | |
|---|---|
| a | Range days in positive gamma: price inside weekly H1/L1, MAs mixed, VIX < 20; the IC "in all market conditions" (Thu→Tue); rows 6, 7, 4c [courses/sandbox-strategy.md §3] |
| b | Walk-up/walk-down = "DEATH to the QP/QH strategy" ($TICK and its 5-SMA < 0, VIX rising, ADD bleeding); a fired 30M squeeze pushes through H2/L2 — "never fight the squeeze"; NQ "freight train" loss when the level had no signal [courses/sandbox-strategy.md §3–4, §9] |
| c | QP: H1 = O_p(1 + aveUp/100), H2 = O_p(1 + (aveUp + SD)/100), L1/L2 mirrored; up_p = 100(H − O)/C over N = 30 periods (10 for quarter/year); asymmetric; fixed for the period [ATLAS §2g]; QH = Trend Rotation Reg/SD on 5m (5/10/15/20/30/60), 20X label [courses/sandbox-strategy.md §2] |
| d | (1) QP level (L1/H1/L2/H2), (2) QH 20-min turn (arrow) or cross (20X), (3) trade on the ES bar close; touch not required; half at the level; sell-off into L2 on low volume "very high probability to fail" [courses/sandbox-strategy.md §3] |
| e | ATM/slightly-OTM SPX credit spreads ($10/15/25, credit ≥ 25% of width); IC at H2/L2 (weekly Thu→Tue; daily projections 10 min before close) or Δ30; iron fly 25/50 wide 10:30–2:00 CT; swing PCS/CCS 15–30 DTE at weekly/monthly L1/H1 above/below the 21 EMA; flies ~30 DTE ~0.5% risk [courses/sandbox-strategy.md §3, §6] |
| f | 40% of credit (sell 4.00, buy 2.40); IC 50%; QH turn against → out; uncle point 15-wide sold 5 → cut at 10, 10-wide sold 4 → cut at 6; swing 80% or Wed of expiry week; 5% weekly NLV stop [courses/sandbox-strategy.md §4] |
| g | Taught by JC's own post-mortem: "had I watched the mag7 option flow on SG I wouldn't have fought this move" [courses/sandbox-strategy.md §9]; H2/L2 ∩ Call/Put Wall ⟨synthesis⟩ |
| h | Not taught; Δ30 lookup and EM for the IC; VIX < 20 ≈ `ivPct` gate ⟨synthesis⟩ [courses/sandbox-strategy.md §10] |
| i | None ("I focus on SPX and NDX"); QP scan share links (Weekly H2/H1/L2/L1) [courses/sandbox-strategy.md §7] [courses/weekly-wires.md §7] |
| j | John Carter (code Purdy), Sep 2023 [courses/sandbox-strategy.md] [indicators/darvas-quantpivots-multicross.md B] |
| k | "Quant Pivot + Quick Hit is your disciplined trade and only trade" — level without signal is a freight train, signal without level is overtrading [courses/sandbox-strategy.md §1, §3] |

### 10.13 Weekly Wires (income structures)
| | |
|---|---|
| a | Swing income on indexes and mega-caps at weekly/monthly QP levels with the 21 EMA as trend filter; rows 1, 6, 7, 9 [courses/weekly-wires.md §2b, §3] |
| b | Chasing: "NOT NOT NOT selling call credit spreads on declines to L1/L2"; a 10-lot $10-wide PCS max loss (−$6,250) breaches the 5% weekly stop → "trade smaller"; daily levels are "NOT a recommended strategy for credit spreads" [courses/weekly-wires.md §3b, §5, §2b] |
| c | `ST_QuantPivots(WEEK/MONTH/QUARTER, 30, 1.0)`; trend = price vs 21 EMA on the chart one step above the level period (monthly levels → weekly 21 EMA); 2 closes through the 21 EMA = potential change [courses/weekly-wires.md §2a–b] |
| d | Initial tests of L1 (L2 on news flushes) above the 21 EMA → ATM PCS; H1/H2 below → ATM CCS; "you can set these up in advance"; quarterly-level flies "planted in advance" [courses/weekly-wires.md §3] |
| e | ATM PCS/CCS 15–30 DTE ($5–10 wide); Δ50/Δ30 variants; IC (downtrend: PCS at L2, CCS at H1); flies ~30 DTE / quarter-end expiry, ~0.5% risk (TSLA 990/1000/1010 @0.25) [courses/weekly-wires.md §3, §6] |
| f | GTC at 80% of max profit ⚠ 70% + stop 50% of max loss (workbook); exit Wednesday of expiry week / 3 DTE; debit spreads 70% of width; long options half off at H1/L1; 5% trailing weekly NLV stop; ≤ 5 positions [courses/weekly-wires.md §4–5] |
| g | Not taught; weekly H1/L1 vs Call/Put Wall confluence ⟨synthesis⟩ [courses/weekly-wires.md §10] |
| h | Not taught ("IV conditions: none stated"); add `iv30d/orFcst20d` > 1.15 ⟨synthesis⟩ [courses/weekly-wires.md §6] |
| i | QP scan recipe (Stock Hacker → `ST_QuantPivots()` scan plots); 17-list watchlist by sector + IBD 50 [courses/weekly-wires.md §7] |
| j | John Carter, Mar 2022 [courses/weekly-wires.md] |
| k | "Know the game, take the cash" — 2.5%/week, wire it out, "when in doubt, TRADE SMALLER" [courses/weekly-wires.md §1, §5] |

### 10.14 Trend Rotation (Reg / SD) and Squeeze Rotation
| | |
|---|---|
| a | Multi-TF momentum turning "first on fast TFs then rotating up"; SD "for more volatile days"; Squeeze Rotation "smoother/slower"; intraday rows 6–7 with QP, and the daily-chart version (M/W/4D/3D/2D/D) as a trend filter for rows 1–3 [courses/quick-hits.md §2] [courses/sandbox-strategy.md §3] |
| b | HTF arrows appear up to (HTF/chart − 1) bars before the HTF close that produced them and can vanish ("arrows on higher TFs can disappear when the HTF bar hasn't closed"); on 1m "dots are not actionable"; threshold is instrument-specific [indicators/squeeze-rotation.md §5] [courses/quick-hits.md §2–3] |
| c | Squeeze Rotation: per slot `hEst = LinReg_20(close − (Donchian_mid + EMA20)/2)`, state cyan/blue/red/yellow, bar colour by 6/5/4-of-6 agreement; Trend Reg: EMA3 − EMA10 of close; SD: 200-bar z-score of it; cross = zero-cross, turn = trough/peak beyond `turnThreshold` [indicators/squeeze-rotation.md §3] [indicators/trend-rotation.md] |
| d | Dots = heads-up, arrows = confirmation; 20-min cross = DBAD; "close of that ES bar with the green arrow"; only one bar-colouring study per chart [courses/quick-hits.md §3] [courses/sandbox-strategy.md §3] |
| e–f | Inherit 10.11/10.12; exit on the opposing arrow or 40–60% of credit [ATLAS §3] |
| g–h | Not taught |
| i | `ST_Trend_Rotation_Reg/SD_Scan` (BullTurn/BearTurn/BullCross/BearCross on the scan aggregation) [indicators/trend-rotation.md] |
| j | Eric Purdy (for Carter), 2022–2025 [indicators/squeeze-rotation.md] [indicators/trend-rotation.md] |
| k | Delay every HTF arrow to the HTF close before believing it — measure the P&L cost first (H12) [ATLAS §8] |

### 10.15 Voodoo Lines / Micro Voodoo (level trading)
| | |
|---|---|
| a | Any regime as the *level* layer; classic lines for swings, micros (≤ 15m) for day trades; range days: fade lines at 8:45/9:20 CT; walk days: lines are "resting points" (with-trend only); rows 6, 9, 13 for reversals, 2/5 for "toward a line" continuation [courses/voodoo-lines.md A1, A2.4, B2] |
| b | Skylines "do nothing" on walk-down days; "the void" between classics too wide for day trading; lines are "neither impenetrable nor a complete trading strategy"; regular vs alternate preference is discretionary and time-varying [courses/voodoo-lines.md A2.4, A2.1, A12] |
| c | Hand-anchored swing → φ ladder p1..p6 (1.618/2.618/4.236/6.854), 0.382/0.618 treelines, snow ratios {0.146…0.854}, sky ratios; hierarchy fire > tree > snow > sky; tables republished ~every 2 weeks (version-dependent) [indicators/voodoo-lines.md §3] [courses/voodoo-lines.md A1, D] |
| d | "LEVELS FIRST — then look for signs of a turn": 10-min MACD(3,10,16) cross, Henry's 1m → 2m → 3m ATR(9, 2.9) sequence, TrendSpark, HOLB; enter "against the level" at a key TOD; toward-a-line needs a clear trend + room; away-from-a-line = reversal to a larger trend; LULU: 3rd close below a treeline [courses/voodoo-lines.md A3, B3] |
| e | Bearish at a fireline: ES short, ITM Δ70 SPY puts, ATM/OTM SPX CCS, OTM PDS at a magnet; flies/BWB around tree/fire lines (wings = distance/2, expiry = swing-time × 1.5–2); calendar in a downtrend; Δ70 ITM calls at a fireline hold [courses/voodoo-lines.md A6, B6] |
| f | Exit at the predetermined next magnet; debit spreads 70% of width; PCS 40% on walk-up consolidation / half at 50%; Henry's tiers: 1m HOLB (conservative), 2m ATR flip (typical), 1m sells after 50% (after target); 3 target types: technical / monetary / in-time [courses/voodoo-lines.md A4, B4] |
| g | Henry asked "where do you get the gamma levels" (answered on mic); SPX 4120 "important strike" was an options level; fire/tree ∩ Call/Put Wall confluence ⟨synthesis⟩ [courses/voodoo-lines.md A10] |
| h | Not taught; "targets in time" = DTE-based, testable with ORATS chains ⟨synthesis⟩ [courses/voodoo-lines.md A10] |
| i | None ("no Voodoo scan"); 28-symbol universe; scanner "30m big daddy voodoo + 30m ideal squeeze" [courses/voodoo-lines.md B7] [courses/scanner-watchlist-building.md §7] |
| j | David Starr, Henry Gambell, John Carter, 2021–2025 [courses/voodoo-lines.md] [indicators/voodoo-lines.md] |
| k | "Always trust Voodoo Lines more if they are demonstrating control" — which set price respects beats which lines are there [courses/voodoo-lines.md A2.1] |

### 10.16 Layup channels
| | |
|---|---|
| a | Momentum breakout at channel extremes: Channel% ≥ 90 on 21d and 252d (≥ 95 both = strongest), intraday volume > 100% of the 15-day time-of-day average; squeeze optional; rows 2, 5 [courses/layup-strategies.md §2–3] |
| b | "STAY AWAY FROM THE MIDDLE" — 70% squeeze fizzled after 4 bars, 50% "wishy washy"; low-volume channel breaks "worthless"; 2015 material predating the 0DTE regime; ⚠ Sandbox sells H2 where Layup buys the high [courses/layup-strategies.md §2, §12] |
| c | Channel% = 100·(close − lowest)/(highest − lowest) over the *prior* 21 / 252 daily bars (78m: 21 / 105 bars); IntradayVolAvg(15, 100); `ST_LayupChannels(8, 3, 34)` 2024 version = 8-day / 3-day / 34-bar trailing channels, "layup" when 2–3 converge [indicators/htf-helpers-layup.md D3] [courses/layup-strategies.md §2] [courses/triple-squeeze-pro.md §2c] |
| d | Volume surge at the channel edge ("the stock is the car; volume is the gas"); AZO entered 9 bars into the squeeze when volume ran 115% above normal; easy target = prior resistance first [courses/layup-strategies.md §3] |
| e | ITM calls Δ ~0.77, 20–40 DTE (AZO 37 DTE); larger-than-normal size with tighter stops; "normal" companion = put credit spread [courses/layup-strategies.md §3, §6] |
| f | LHF GTC sell immediately (45 vs 41 cost); half same day, quarter next day, quarter runner; volume back to average → out; 1–3 days; ~2% equity stop ($10 option → $6) [courses/layup-strategies.md §4] |
| g | Not taught; Call Wall as the "prior resistance" easy target; negative gamma amplifies the thrust ⟨synthesis⟩ [courses/layup-strategies.md §10] |
| h | Not taught (no IV filter) — the class's largest hole; `ivPct1y` < 69 before buying deep-ITM premium into a breakout ⟨synthesis⟩ |
| i | RadarScreen: TTM Channel Pct 252d / 21d, Squeeze status, Vol%, sorted by Channel% [courses/layup-strategies.md §7] |
| j | John Carter, Aug 2015 (+ Mar 2024 Layup Channels) [courses/layup-strategies.md] [indicators/htf-helpers-layup.md] |
| k | "Get out on the EBB, not the FLOW" — first profits in 3–6 hours, time limit is part of the setup [courses/layup-strategies.md §1] |

### 10.17 Volume Breakout System (Rokop)
| | |
|---|---|
| a | Trending futures sessions (CL, ES, NQ, YM, GC, ZB) with wide ranges and high volume; classify Bullish/Neutral/Bearish × Quiet/Volatile before choosing a setup; rows 2, 5, 8 (RTM and breakouts), reversals only 1–2 lots [courses/volume-breakout-system.md §1, §2.6, §3.4] |
| b | "Neutral choppy market without a clear DAILY TREND" = worst case; lunch 11:15–13:00 CT = "drifting market, volume-based strategies no longer viable"; live day 3/10/22: "lost practically EVERY trade" [courses/small-account-futures.md §3a, §8] [courses/volume-breakout-system.md §4] |
| c | Tick charts (ES 1594, NQ 754, CL/GC/YM/RTY 377); VWAP (Globex-anchored); EMA 10/50 on tick bars; CCI(14) ±200/225/250; HVA thick/thin nodes; Market Delta ±200/400/1000 by bar size, $TICK ±600/800/1000 [courses/volume-breakout-system.md §2] |
| d | RTM long: fast > slow > VWAP, CCI < +200, price dipped under VWAP → long on the fast/slow cross or a resting bid at VWAP; breakout: 2 pts above the daily high with EMAs stacked above VWAP; reversal: break below VWAP, sideways at a low, fast crosses slow → target VWAP [courses/volume-breakout-system.md §3] |
| e | Futures only, 3-lot clips [courses/volume-breakout-system.md §6] |
| f | t1/t2/t3 in thirds at thin/thick HVAs (CL 11/22/33 ticks); stops: b/e +1 after 50% to target or risk covered, trail behind the 50 EMA, ratchet per target; ~85% closed by EOD; R:R ≥ 2:3 [courses/volume-breakout-system.md §4–5] |
| g | Not taught; HVA nodes ≈ high-OI strikes / walls; HIRO ≈ Market Delta on ES ⟨synthesis⟩ [courses/small-account-futures.md §10] |
| h | Not applicable (no options) |
| i | None — fixed chartbook product list; morning checklist (personal / market / trend / technical inventory) [courses/volume-breakout-system.md §7] |
| j | Joe Rokop, Jul 2020 [courses/volume-breakout-system.md] |
| k | "The macro drives the volume which drives the trend" — no trend inventory, no trade [courses/small-account-futures.md §1] |

### 10.18 VScore / VWAP intraday suite (Raghee Horner)
| | |
|---|---|
| a | Intraday index/futures mean-reversion vs an anchored mean (05:00 ET anchor) and pre-market extreme breaches; VWAPMax "Trendalorian" cross for trend days; rows 6 (bands) / 2, 8 (Trendalorian) ⟨synthesis: the studies carry no regime text⟩ [indicators/vscore-volume-suite.md C, G] |
| b | The "VWAP" in every VScore study is weighted by V() (a 34-bar range-weighted price), **not volume** — it is a running z-score of price; VProfile not reproducible from OHLCV; anchor silently = first bar if the start date isn't loaded [indicators/vscore-volume-suite.md A, F, B5] |
| c | VScore = (close − anchored mean)/running SD; EOD version records the 05:00–09:00 ET high/low of z then flags breach / near (20% band) after 09:00; Bands ±1/2/3 SD; Institutional Sweep = wick beyond the prior-20-bar extreme by ≥ 0.25 ATR(14) closing back inside; VWAPMax = true volume VWAP (07:00 ET anchor) with EMA3 cross arrows and ±3 SD / half-range bands; RH volume labels 30-day avg, ≥ 200% "unusual" [indicators/vscore-volume-suite.md C, E, G, I] |
| d | Rising-edge arrows on breach/near-breach after the window; sweep arrow with a stop dot 0.10 ATR beyond the wick; Trendalorian cross arrows [indicators/vscore-volume-suite.md C3, E4, G4] |
| e–f | Not taught (no course file; studies only) |
| g–h | Not taught |
| i | None |
| j | Raghee Horner (code Purdy / St. George) [indicators/vscore-volume-suite.md] |
| k | Treat VScore as a price z-score and the sweep as a stop-run detector; keep `confirmation_bars = 1` (2 reads the future) [indicators/vscore-volume-suite.md E5] |

### 10.19 Small Account Growth (Small Lot)
| | |
|---|---|
| a | Trending (ADX > 25) → buy the 21 EMA dip with stacked EMAs, ideally with a squeeze, within 10% of 52-wk highs; range (ADX < 20) → RAF + BB/KC reversion to the 21 EMA; rows 1, 3, 4a, 6 [courses/small-account-growth.md §2a–b] |
| b | Trend flips on 2 daily closes below the 21 EMA (8 under 21 = "another dagger"); far-OTM 3-day longs "almost guaranteed to lose"; 2-SD condors "risk 20 to make 1"; moderator: Allison's and JC's methods "are not compatible" to mix [courses/small-account-growth.md §2a, §6, §12] |
| c | Long checklist (all yes): ADX > 20, Beta > 1, Bol%B gray, 52W and 60D channel green, RSI gray, stacked EMAs, Stoch gray, W VWAP > M, between the 1-ATR bands; bonus squeeze; HOLP/CAHOLD + MACD hist green = breakout confirmation [courses/small-account-growth.md §3, §2b] |
| d | Enter "at the levels, a bit early" with limits below market ("need weakness to get filled"); Allison ORB: first 15-min /ES range, 20-pt target, stop = range (½ if ≥ 15; −4 when VIX < 25) [courses/small-account-growth.md §3, §2d] |
| e | Long call/put on low-IV ETFs; CDS paying 20–30% of width; ATM/ITM credit spreads ≈ 1:1; flies; ICs/iron flies for ranges; 15% of trades as lottos; VRT $10-wide OTM CDS ×2 monthly; reverse IC as a vol play [courses/small-account-growth.md §6] |
| f | Exit at 1 and 2 ATR from the daily 21 EMA (or all at 1); debit spreads 50% of width; long options out at −50% of max; scale back any position > 20% of NLV to 15%; prune 2nd/3rd Fridays; 15% from-peak NLV kill switch [courses/small-account-growth.md §4] |
| g | Not taught; Voodoo tree line as first S/R ↔ walls ⟨synthesis⟩ [courses/small-account-growth.md §10] |
| h | Not taught (IV/IV rank shown on slides, no threshold) [courses/small-account-growth.md §6] |
| i | IBD 50, Mag7, indexes; TOS squeeze columns; Allison's nested-squeeze / continuation scans on the Simpler scanner [courses/small-account-growth.md §7] |
| j | John Carter + Allison Ostrander, Feb 2025 [courses/small-account-growth.md] |
| k | "Risk per trade × 20 = target annual return" — 5% → 100%, and 6 positions × 15% never all calls, never all tech [courses/small-account-growth.md §1, §5] |

### 10.20 Small Account Futures (Rokop "Strike Zone")
| | |
|---|---|
| a | Trending with daily = weekly = overall trend; TF1 0–3 h day trades 8:30–10:30 CT; Rebound (mean-reversion to VWAP with trend) and Runaway (HOD/LOD breakout with range < 30 ES pts); rows 2, 5, 8 [courses/small-account-futures.md §2a, §3] |
| b | Neutral chop (no daily trend) = worst case for Rebound; wide/extended ranges = worst case for Runaway; big-down day + green breakout = low probability; > 3 h "momentum may wane" [courses/small-account-futures.md §3, §2a] |
| c | As 10.17 plus Golden Key point tables by 21-day range regime (ES medium: stop 5.5 / T1 4.5 / T2 8.5 / T3 12.5; "2.0" tables differ ⚠) [courses/small-account-futures.md §4c] |
| d | Rebound: limit above VWAP as the break subsides, fast EMA grazing VWAP, slow EMA not violating it, CCI < −200, HVA under the entry; Runaway: buy stop 2 pts above the Globex high, CCI < +250 [courses/small-account-futures.md §3] |
| e | Futures / micros; 1–2 lots (3 max); overnight ≤ 2 lots [courses/small-account-futures.md §5] |
| f | t1 after 1–2× risk under an HVA, t2 soft at the range edge then stop there, t3 trail 3 pts behind the 50 EMA (Runaway: ES 2 / NQ 5 / YM 10); stop to b/e after t1; $500–800 avg risk, ≤ $1,500, ≤ 10% day 1 [courses/small-account-futures.md §4–5] |
| g | Not taught; VT vs VWAP regime as a filter ⟨synthesis⟩ [courses/small-account-futures.md §10] |
| h | Not applicable; ES implied move as the range-regime proxy ⟨synthesis⟩ |
| i | Morning checklist (personal inventory /100, trend inventory, technical inventory); no scanner [courses/small-account-futures.md §7] |
| j | Joe Rokop, Feb 2022 [courses/small-account-futures.md] |
| k | "Entries will be determined by stop losses, not the other way around" — hit singles [courses/small-account-futures.md §1] |

### 10.21 Options Flow Secrets (as archived: SpotGamma level + HIRO execution)
| | |
|---|---|
| a | Single-name day trades where the overnight Equity Hub level shift sets the bias and real-time HIRO triggers at the level; any gamma regime — HIRO overrides the bias; rows 8/9 (CS4 short), 1/3 (CS3 long) [courses/options-flow-secrets.md §2–3] |
| b | Level touch without HIRO = no trade; MID-side prints undetermined; 0DTE-driven HIRO unstable; the archive has no sweep/block/OI-vs-volume rules (class deck missing) [SG-skill SKILL.md §1] [courses/options-flow-secrets.md §13] |
| c | Equity Hub: Key Gamma, Key Delta, Hedge Wall, Call Wall, Put Wall vs prior day; Composite View / Put & Call Impact for the fast-gamma zone; HIRO after the RTH open [courses/options-flow-secrets.md §2] |
| d | TSLA 11/6/23: Call Wall 220 → 225 (slightly bullish) → reversal below 225 at 9:40 ET with a HIRO Flow Alert 9:39:50 → shorts on the retests 224.5 / 221.5 / 220.5 [courses/options-flow-secrets.md §3] |
| e | Long put, put debit spread, or short call spread (no DTE/delta given) [courses/options-flow-secrets.md §6] |
| f | Targets = next levels (220 Key Gamma → 215 Hedge Wall); no intraday stop taught; Carter plan: outside the daily 2-ATR band [courses/options-flow-secrets.md §4] |
| g | The content: Call Wall = entry, Key Gamma / Hedge Wall = targets; "real-time HIRO overrides the pre-market bias" [courses/options-flow-secrets.md §3] |
| h | Not taught; strikes-chain volume vs OI for the missing "new positioning" test ⟨synthesis⟩ [courses/options-flow-secrets.md §10] |
| i | Pless 16-name Equity Hub watchlist; JC risk ladder 8→1 (OTM only for earnings) [courses/options-flow-secrets.md §7, §6] |
| j | Doug Pless (SpotGamma) + Carter's plan/gauge [courses/options-flow-secrets.md] [SG-notes §B] |
| k | "Execution = price reaction at levels + order flow + HIRO" — never the level alone [SG-notes §B CS1] |

### 10.22 Henry's butterflies / broken-wing butterflies
| | |
|---|---|
| a | Directional target trades to a Voodoo/gamma level with a credit open (~50 DTE), witching/quarter-end pins (EOD BWB), and neutral rows 6/12; "least risky" only at open [courses/henry-butterfly.md §1, §5] |
| b | "Do not trade these in a rising-IV series"; risk "accumulates quickly above the short strike" on 1/3/2 with a widened credit wing; 78 DTE "too long to pay off" [courses/henry-butterfly.md §2c, §2f] |
| c | 1×2 / 1×3 ratio capped to 1/2/1 or 1/3/2; never > 3 shorts per long; debit wing + credit wing framing [courses/henry-butterfly.md §2a, §2e] |
| d | Price between two firelines with room to the upper; short strike at/just above the upper line; check credit per series; open only for a credit (narrow the debit wing / widen the credit wing) [courses/henry-butterfly.md §3, §7] |
| e | ~50 DTE (15 aggressive); NFLX 495/500/510 (+0.38) or 490/500/515 (+0.14); LULU +1/−3/+2 360/370/390 @ −0.50; SPX 0DTE BWBs ~12:30 CT on witching (parked) [courses/henry-butterfly.md §2d–f] [courses/voodoo-lines.md B9] |
| f | Not stated in the deck; workbook: settle each strike ITM, 2:1 or 1:1 reward:risk, never worse than 3:1 [courses/henry-butterfly.md §4] |
| g | Not taught here; Call Wall / high-gamma strikes as pin candidates for the 1/2/1 body ⟨synthesis⟩ [courses/henry-butterfly.md §10] |
| h | Rising-IV series = term-structure/earnings check; theta 0.84 vs 0.66 comparisons rankable per wing ⟨synthesis⟩ [courses/henry-butterfly.md §10] |
| i | None; stacks flies on daily squeezes (workbook) [courses/austin… §2c] |
| j | Henry Gambell, Jul 2022 [courses/henry-butterfly.md] |
| k | "Regardless of how small it is, start the trade with a credit" [courses/henry-butterfly.md §1] |

### 10.23 Squeeze Intel (nightly system: grades, TTL, slots)
| | |
|---|---|
| a | Daily mid-tier squeezes (all 274 scanner rows have `compression = 2`) graded A+…F on compression, IV/HV, GEX/walls, flow, earnings, 52-wk range, hidden RS; bought on a pullback limit ≈ 3.8% below the close; rows 3, 4a [ATLAS §3] [sources/squeeze-intel/SCHEMA.md] |
| b | Grade F at `er_days ≤ 2`; `squeeze_fired_unfilled` removed ("once the red dots go, the compression we buy is gone"); July −$6.6k on options legs; CDS legs 40% win vs long calls 55.6%; 38/64 legs exceeded the $2,500 budget; score is driven by `pc_vol` (ρ −0.48) more than compression [ATLAS §3, §5] [sources/squeeze-intel/analysis/REPORT.md §3] |
| c | Fields: `sqz_d/w/m`, `compress`, `pct_52w_range`, `short_float`, `iv_hv`, `net_gex`, `gamma_flip`, `cwall/pwall` (= SpotGamma walls), `magnet`, `pc_vol`, `exp_mv`, `er_days`; grade bands A+ 14, A 9–12, B+ 5–8, B 1–4, C −2..0, D −4..−3 [ATLAS §3] |
| d | Next-session limit orders, cancelled after 5 sessions (TTL) or if the squeeze fires unfilled; `add_1_price` scale-in; `size_multiple` 0.5/1/2 [sources/squeeze-intel/SCHEMA.md] |
| e | Long calls (default), call debit spreads (deep dives), ≤ $2,500 budget; stock legs [ATLAS §1] |
| f | T1 partial 50% then trailing stop; time stop; eviction = weakest position at the 10-slot cap; closed-leg stats 72.8% win / 3.5% avg [claimed] [sources/squeeze-intel/SCHEMA.md] |
| g | Its own "dealer map": `cwall`/`pwall` confirmed = Equity Hub Call/Put Wall; `gamma_flip` low confidence (43 rows > 25% below spot) [SG-skill SKILL.md §3] [sources/squeeze-intel/analysis/REPORT.md §4] |
| h | `iv_hv` field native; desk filter A/B+ only, `er_days > 14`, `pc_vol < 1` [QDP §2] |
| i | The nightly JSON itself (117 tickers / 21 issues); `by_the_numbers`, `interesting_finds` [sources/squeeze-intel/SCHEMA.md] |
| j | Carter's agent stack ("Pug"), 2026 [SG-notes §C] [courses/ai-bonus-workshops.md] |
| k | Copy the *shape* (10 slots, 5-day TTL, T1 50% + trail, earnings F) — not the grades, until H8/H9 measure them [QDP §4] [ATLAS §8] |

## 11. Regime classifier v0 + system router ⟨synthesis⟩

> ## ⚠ SCOPE — 2026-09-05: every measured rule in this section is a **DAILY-HORIZON** rule
>
> S1, S1b-v2, S2 and S4 were all measured on **daily bars with 5/10/20-day outcomes**. Nothing in this repository has measured a 195m, 78m, 30m or 15m decision. Two consequences the desk must carry:
>
> 1. **The rules may invert intraday, and the repo already predicts it.** `research/S2-gex-proxy-regime/RESULTS.md` Run 1: at the daily horizon the market mean-reverts in negative gamma and trends gently in positive gamma — *"the opposite of the vendor narrative ('negative gamma = trending, positive = pinned'), which describes intraday hedging flow and is untested here."* So **"fade in negative gamma" is a daily-horizon instruction. Do not apply it to an intraday decision until `research/S5-timeframe-velocity/` arm (D) has run.** On an intraday chart in negative gamma, the desk is in *undetermined* territory: trade smaller, or not at all, rather than assuming either sign.
> 2. **The squeeze null is a daily null.** S1b-v2 killed the **daily** fire (and S2(B)-v2 the daily fire by gamma regime). The 195m and 78m fires the desk actually trades — Squeeze Intel publishes 195m rows; Layup is "D + 78m"; Big 3 maps 4H → 10–15 DTE — are **untested**, on a literally different indicator (the spec uses `L = 13` intraday against `L = 21` daily). Wherever this document or `docs/PROGRAM_AUDIT_2026-09-04.md` says "the squeeze is dead", read "the **daily** squeeze fire is dead."
>
> The distinction that governs the whole desk: **signal timeframe is not holding period.** The five-day cost floor in `docs/HORIZON_AND_FEASIBILITY.md` §1b constrains how long a position is *held*, not which chart triggers it. A 78m fire timing entry into a ten-day hold pays one spread and is entirely outside that objection — and is what the instructors teach. A 78m fire *held* 78 minutes is what the floor forbids. S5 arm (B) tests the first; S5 arm (A) prices the second.

> **Measured 2026-09-03 (S4 run 1, index level, 2016-07→2026-06, walk-forward; `research/S4-regime-classifier/RESULTS.md`).** v0 below and Regime Detector v10.2 both **fail** the routing test: neither beats "sell premium every day" on a return-weighted basis, and the rows that route SHORT (8, 4b; v10.2 Bear) or IC-in-a-quiet-range (6) had no edge or the wrong sign in this decade. What the data supports, with CIs: **(i) positive gamma + bull stack (49% of days): short premium (+0.11 SD/10d), do not fade (−0.08); (ii) positive gamma + tier-2 squeeze: short premium (+0.22, n = 63; measured on S1b's L = 20 SMA band math with tier 2 approximated as `bbkc ∈ [0.667, 1)`, not the Squeeze Ultra spec — provisional until the template-(o) pass registered in S4's run-2 amendment) — the coil is a premium-selling state; (iii) VIX > 30 or VIX > VIX3M (17% of days): fade the 5-day move (+0.14 to +0.25), do not sell premium (−0.07 to −0.19); (iv) negative gamma with a bear stack: nothing reliable — shorting was weakly wrong (LONG +0.17, n.s.), premium 0.00 (row 8; −0.08 is the negative-gamma-any-stack figure); size down, day-trade.** Treat the 13 rows as *structure vocabulary*; the routing column is unverified except where these four rules override it. Caveat: 2016–2026 is a decade of V-bottoms — the bear rows must be re-run on 2007–2016 before either sign is trusted.

No Simpler course gives a classifier; each instructor states one regime and one method. v0 below is the writer's deterministic assembly of the readings in §1, ordered by precedence so that a single label results every morning. It is a rule table, not a model; §11.4 names the textbook methods that should replace it.

### 11.1 Inputs (exact source per field)

| Field | Source and exact location | Read as |
|---|---|---|
| `cal_fomc_cpi` | forexfactory calendar (Sam/JC) [courses/austin… §7a] [courses/quick-hits.md §3] | 1 if today/tomorrow is FOMC, CPI, PPI |
| `cal_opex` | monthly 3rd Friday; witching Mar/Jun/Sep/Dec [courses/true-momentum-pro.md §5] | 1 in expiration week |
| `cal_vixexp` | Wednesday VIX expiration [courses/voodoo-lines.md A9] | 1 today (index premium caution only) |
| `er_days` / `wksNextErn` + `nextErnTod` | Squeeze Intel JSON; ORATS `delayed-cores --fields wksNextErn,nextErnTod` [ORATS skill gotcha 3] | days to the name's report |
| `gamma_idx` | SpotGamma Market Overview → Index Levels → Copy All: spot vs Zero Gamma and Volatility Trigger [SG-skill workflow-daily.md pre-market 2, 4] | +1 above both; −1 below both; 0 between |
| `gamma_stk` | Equity Hub Export: spot vs Hedge Wall [SG-skill levels.md §2] | +1 above / −1 below |
| `gex_sign` | Founder's AM note: Gamma Index / Gamma Notional sign [SG-notes §B CS1] | ±1 |
| `shift_bias` | Equity Hub / Index Levels diff vs yesterday: Call Wall, Put Wall, VT/Hedge Wall, Key Gamma [SG-skill workflow-daily.md pre-market 3] | +1 walls up / −1 down / 0 |
| `hiro_open` | HIRO panel at 8:45 CT, purple line and green (next-expiry) share [SG-skill SKILL.md §1] | +1 ≥ +5B, −1 ≤ −5B, 0 |
| `vix` | $VIX close/pre-market | < 20 / 20–25 / 25–30 / > 30 [courses/sandbox-strategy.md §3] [courses/quick-hits.md §2] [courses/austin… §8] |
| `contango` | ORATS `hist-eod-summaries`/`delayed-cores` field `contango` (SPX and the name) and its 10-day MA [ORATS methodology §4] | +1 > 0 and not collapsing; 0 collapsing toward 0; −1 < 0 |
| `iv_ratio` | ORATS `iv30d / orFcst20d` (cores) [ORATS skill] | rich > 1.15 / fair / cheap < 0.85 |
| `iv_pct` | ORATS `ivPct1y` (ivrank endpoint) [ORATS skill] | > 69 / 29–69 / < 29 |
| `vrp` | ORATS `iv30d / orHv20d` (or SG VRP tab) [SG-skill levels.md §3] | > 1 normal / < 1 inverted |
| `stack_d`, `stack_w` | ToS daily/weekly: EMA8/13/21 order and slope, close vs SMA50 (Ultra); B3 score; TM score [indicators/squeeze-ultra.md §3] [indicators/big3-squeeze.md §3] [indicators/true-momentum-score.md §3] | +1 bull / −1 bear / 0 |
| `flip` | 2 consecutive daily closes through the 21 EMA [courses/small-account-growth.md §2a] | direction of the last flip |
| `ext_atr` | (close − EMA21)/ATR14 daily [courses/austin… §2b] [indicators/big3-squeeze.md §3] | > 2 = extended |
| `zone` | price between EMA8 and EMA21 daily [courses/scanner-watchlist-building.md §3] | 1/0 |
| `sqz_tier_d` | Ultra tier (0/1/2/3) and arrow on D; Multi-Squeeze labels for W/195m/78m [indicators/squeeze-ultra.md §3–4] | tier; ideal flag |
| `fired_bars` | bars since the last "Low fired" on the traded TF; histogram sign [indicators/squeeze-ultra.md §4] | n; ±1 |
| `momo_d`, `momo_30` | Momentum Continuation bar colour on D and 30M [indicators/momentum-continuation-reversal.md §4] | blue / yellow / grey |
| `qp_pos` | weekly QP: price vs H1/L1/H2/L2 [ATLAS §2g] | inside H1/L1; between 1 and 2; beyond 2 |
| `adx_d` | ADX(14) daily [courses/small-account-growth.md §2a] | > 25 trend / < 20 range |
| `tick_30`, `tick_sma`, `add`, `vix_dir` | ToS internals chart: first-30-min $TICK sign, 5-SMA of 5m $TICK, $ADD, VIX direction [courses/voodoo-lines.md A2.4] | walk-up / walk-down / normal (available only after 9:00 CT — the card is re-scored then) |

**"Price of vol" axis note (Natenberg Ch.14, added 2026-08-27).** `iv_ratio` is the right *shape* of gate — implied against a forecast of realized vol over the option's life, not against IV's own history (`iv_pct` stays a prior) — but its denominator should be built the way Natenberg builds his: historical windows weighted toward the option's horizon (six-month options: 15%·30d + 25%·60d + 35%·120d + 25%·250d; ten-week: 25/35/25/15), shrunk toward the long-term mean as the horizon lengthens, then blended 25–75% with implied (25% when confident in the historical forecast, 75% when not) [Natenberg p.288–291 (279–282) → domains/options-pricing-greeks/books/natenberg-part3-ch12-14.md]. ORATS `orFcst20d` is that object for a 20-day life, **with the circularity caveat** that its unpublished weights already include IV–HV relationships, so `iv30d/orFcst20d` partly compares implied with itself; the desk-built alternative is a horizon-matched weighting of `orHv5d/10d/20d/60d/120d/252d` pulled toward `orFcstInf`, with the DTE of the structure setting the peak weight (reading 5 of §1b) [Natenberg p.288–289, 291 (279–280, 282) → …natenberg-part3-ch12-14.md] [ORATS methodology §8 via the same notes' Ch.14 Applicability]. Two Natenberg cautions the gate should carry: implied moves *less* than historical and long-dated implied least [Natenberg p.299, 301 (290, 292) → …natenberg-part3-ch12-14.md], and realized-to-expiry over short horizons is the least stable quantity he shows [Natenberg p.304, 308 (295, 299) → …natenberg-part3-ch12-14.md]. **To-do for S1:** (i) build the desk forecast `fcst_desk(DTE)` from the `orHv` ladder + `orFcstInf` per Natenberg's weighting; (ii) score `iv30d`, `orFcst20d`, `orIvFcst20d` and `fcst_desk` daily against realized-to-expiry `orHv20d(t+20)` (his T-bond scorecard) before trusting `fcstR2` or the 1.15/0.85 thresholds; (iii) record whether the ratio's edge survives when the denominator contains no IV term — if it does not, the gate is measuring IV mean reversion, not a variance premium. Chan's per-strategy caution applies here too: validate the gate's sign per system in S4, not once for the desk [Chan p.202 (184) → domains/strategy-design/books/chan-2013-algorithmic-trading.md].

### 11.2 Precedence and label rules (evaluate top-down; first match wins)

| Step | Rule | Label / action |
|---|---|---|
| 0 | `er_days ≤ 14` on the name | **row 11** for that name (no swing squeeze; event structures only); index unaffected [QDP §2] [courses/henry-butterfly.md §2c] |
| 0 | `cal_fomc_cpi = 1` | no overnight condors, day-trade only Mon–Thu of Fed week; otherwise continue [courses/quick-hits.md §3] [courses/austin… §7a] |
| 0 | `cal_opex = 1` | **row 12** overlay: close swing credits by Wednesday, pin structures at Key Gamma; directional rows still apply with reduced size [courses/weekly-wires.md §4] [SG-skill SKILL.md §1] |
| 1 | `contango = −1` or `vix > 30` | **row 13** (day-trade only unless the Big 3 reversal checklist is complete) [courses/austin… §7a] [courses/big3… §7] |
| 2 | `gamma_idx = −1` (or `gex_sign = −1` and `gamma_idx = 0`) | negative-gamma branch → step 4 [SG-skill SKILL.md §1] |
| 2 | `gamma_idx = +1` | positive-gamma branch → step 3 |
| 2 | `gamma_idx = 0` | "undecided — wait for the open"; re-score at 9:00 CT with `hiro_open` and internals; until then treat as positive gamma with half size [SG-skill SKILL.md §2] |
| 3 (positive) | `stack_d = +1` and `ext_atr ≤ 2` and `sqz_tier_d = 2` with arrow | **row 4a** |
| 3 | `stack_d = +1`, `zone = 1`, no squeeze | **row 3** |
| 3 | `stack_d = +1`, `ext_atr ≤ 2` | **row 1** |
| 3 | `stack_d = −1` and `sqz_tier_d = 2` with bear arrow | **row 4b** |
| 3 | `stack_d = −1` (price rallying into EMA21 / H1 / Call Wall) | **row 9** |
| 3 | `stack_d = 0` and `sqz_tier_d ≥ 1` | **row 4c** |
| 3 | `stack_d = 0`, `qp_pos` inside H1/L1, `adx_d < 20` | **row 6** if `vix < 20`; **row 7** if `vix` 20–30 or `iv_ratio` rich |
| 4 (negative) | `stack_d = +1` and (`momo_d` blue or `fired_bars ≤ 3` with histogram +) | **row 5** if already positioned, else **row 2** |
| 4 | `stack_d = +1` otherwise | **row 2** (debit structures only, no premium selling) |
| 4 | `stack_d = −1` (or `flip` = down within 5 bars) | **row 8** |
| 4 | `stack_d = 0` | **row 7** if above VT intraday and `iv_ratio` rich, else **row 13** rules (day-trade only) |
| 5 | Post-event override: name reported within 2 sessions and `iv_ratio` collapsed vs yesterday | **row 10** for that name [courses/monster-momentum.md §3.1] |
| 6 | Internals re-score at 9:00 CT: walk-up/walk-down (`tick_30` one-signed, gap not filling) | suspend rows 6/7/12 fades ("DEATH to QP/QH"); rows 2/5/8 only [courses/sandbox-strategy.md §4] [courses/voodoo-lines.md A2.4] |

Tie-breaks: dealer-gamma sign outranks the EMA stack (a bull stack below VT is row 2, never row 1) because the regime academic evidence is at the gamma level, the stack evidence is vendor-claimed [SG-skill SKILL.md §1, §4]; vol regime outranks direction because every credit structure in the library has no IV filter of its own and the desk gate supplies one [courses/weekly-wires.md §12] [QDP §2]; phase (squeeze/fired) only refines a row, never changes its branch.

### 11.3 Router: environment → systems → structures → gate → strike level

| Row | Systems (ranked, §10) | Structures (ranked, §3) | The one ORATS gate | SpotGamma level that sets the strike / target |
|---|---|---|---|---|
| 1 | 10.4 Big 3 dip → 10.13 Weekly Wires PCS → 10.5 TM Trend-Buy → 10.3 Triple Squeeze | ATM PCS → Δ70 call → call fly | `iv30d/orFcst20d` > 1.15 for the PCS (else the call) | short put at Put Wall / Combo below spot; target Call Wall / Key Gamma |
| 2 | 10.6 Momo Continuation → 10.1 Ultra fire → 10.16 Layup → 10.20/10.17 futures | ITM Δ70 call → CDS D60–70/D20–30 → futures ATR trail | `iv30d/orFcst20d` < 1.0 | none as target (walls "melt"); Call Wall = speed bump; HIRO must agree |
| 3 | 10.1 Ultra ladder → 10.6 GBTS → 10.4 Big 3 dip → 10.19 Small Lot 21-EMA | ≥ 30-DTE ITM call ladder → ATM PCS → CDS Δ40/Δ20 | `iv30d/orFcst20d` < 0.9 → call; > 1.15 → PCS | zone ∩ Put Wall / Hedge Wall = entry; Hedge Wall roll = invalidation |
| 4a | 10.1 Ultra ideal → 10.4 A+ → 10.3 Triple → 10.23 Squeeze Intel A/B+ | ITM call → PCS + small CDS → CDS | `orHv5d/orHv90d` low AND `orFcst20d/exErnIv30d` high; `er_days` > 14 | Key Gamma / Call Wall first target; ⅓ at first Large Gamma in positive gamma |
| 4b | 10.1 Ultra bear → 10.4 A+ bear → 10.5 TM kickback | PDS → Δ70 put → ATM CCS | `slopepctile` (high → CCS/PDS, not long puts) | CCS short at Call Wall / Key Gamma; targets Put Wall → Hedge Wall |
| 4c | 10.12 Sandbox IC → 10.5 HiLo/neutral menu → 10.8 RAF | IC at H2/L2 → iron fly at Key Gamma → reverse IC (only if cheap) | `iv30d/orFcst20d` > 1.15 (IC) / < 0.85 (reverse IC) | wings outside Call/Put Walls; body at Key Gamma |
| 5 | 10.6 Momo hold → 10.1 Ultra ladder → 10.4 +3 ATR | keep; adds as ATM calls on GBTS → CDS | none new; spreads for adds if `iv_ratio` rises | next wall in negative gamma; first Large Gamma in positive |
| 6 | 10.12 Sandbox → 10.13 Weekly Wires → 10.22 Henry flies → 10.14 Rotation timing | IC Thu→Tue → ATM PCS/CCS at L1/H1 → 1/2/1 credit fly → calendar (Low Contango) | `iv30d/orFcst20d` > 1.15 and `contango` > 0 | shorts at Combos, wings beyond walls, fly body at Key Gamma |
| 7 | 10.13 downtrend IC (PCS L2 / CCS H1) → 10.12 → 10.22 BWB | IC at EM or H2/L2 → ATM PCS at L2 → BWB for credit | `iv30d/orFcst20d` > 1.15 AND `contango` ≥ 0 | must be above VT; wings beyond walls |
| 8 | 10.4 bear A+/STFR → 10.7 Momo Reversal/yellow → 10.15 fireline retest → 10.21 SG short at Call Wall | PDS → Δ70 put → ATM CCS → short futures | `contango` < 0 confirms; `slopepctile` decides PDS vs CCS | short at Call Wall / VT on HIRO reversal; targets Key Gamma → Hedge Wall → Put Wall |
| 9 | 10.5 kickback → 10.4 STFR → 10.13 CCS at H1 → 10.15 "kiss goodbye" → 10.22 bear BWB | ATM CCS → PDS → +1/−3/+2 BWB | `iv30d/orFcst20d` > 1.15 for the CCS | CCS short at Call Wall / Key Gamma / H1 |
| 10 | 10.6 GBTS on the earnings gap → 10.13 PCS → 10.22 credit fly | PCS → ITM call → fly | wait for `iv30d/orFcst20d` back > 1.15 before selling; `impliedEarningsMove` vs realized | PCS short at Put Wall / gap low; fly body at Key Gamma |
| 11 | flat → 10.21/JC "price + IV run" OTM call → Allison event BWB | small OTM call → event BWB | `impliedEarningsMove` vs `ernMv1..4`; `absAvgErnMv/impliedEarningsMove` | Key Delta / expiring concentration |
| 12 | 10.22 witching iron fly / 1-3-2 → 10.13 close swings Wed → 10.15 PPP pins | iron fly / 1-3-2 at the pin → roll swing credits | `impliedMove` vs SG 1-day move | Key / Absolute Gamma; Key Delta ITM = post-OPEX reversal |
| 13 | day trades only: 10.11/10.12 with-trend, 10.20 futures, TICK fades; swing only via 10.4 reversal checklist or 10.13 PCS at weekly L2 | put calendar (⚠ Sam vs Starr) → PCS at L2 with QH + HIRO → put BWB credit | `contango` < 0; VRP inverted → long premium OK | weekly L2 / Put Wall; below VT = 18% RV regime |

### 11.4 Conflicts — when the axes disagree

| Conflict | Resolution | Source |
|---|---|---|
| Bull EMA stack but negative gamma / below VT | Row 2, not row 1: debit structures only, Call Wall is a speed bump, no PCS ("no naked premium selling" below VT); Momo/Ultra fires are "most trustworthy" here | [SG-skill SKILL.md §1–2] |
| Bear stack but HIRO ≥ +5B at the open | No shorts; wait for HIRO to reverse at a wall or stand aside ("real-time HIRO overrides the overnight bias") | [SG-notes §B] |
| Ideal squeeze but `er_days` ≤ 14 | Row 11: no swing entry (Squeeze Intel F at ≤ 2, no A/B+ inside 14); if the setup is compelling, half-size event structure or wait for row 10 | [ATLAS §3] [QDP §2] [courses/austin… §5] |
| Squeeze-on but `iv30d/orFcst20d` > 1.15 (IV rich into a coil) | Carry the size in the ATM PCS (+ small CDS), not the long call — "3 ATM PCS ≈ 1 ATM call"; the coil is a price condition, richness is an options condition ("a squeeze can occur with rich IV") | [courses/triple-squeeze-pro.md §6] [ORATS catalog §4] |
| Squeeze-on but IV cheap (< 0.85) and VRP inverted | Long call / CDS carries size; this is the "cheap options into a coil" scan the templates don't ship | [ORATS catalog §4] [QDP §2] |
| Positive gamma but squeeze fires hard | Expect the stall at the first Large Gamma / Key Gamma: ⅓ off there, hold the rest only if HIRO keeps buying | [SG-skill SKILL.md §2] |
| Range (QP inside H1/L1) but a 30M/5M squeeze forming | Stop fading; "never fight the squeeze" — the range ends at H2/L2 | [courses/sandbox-strategy.md §3] |
| VIX < 20 but `contango` collapsing toward 0 vs its 10-day MA | Treat as row 7 not 6: widen IC wings to the expected move, halve size; ORATS calls the collapse a warning | [ORATS methodology §4] [courses/austin… §6] |
| Walls shifted bullish overnight but `tick_30` walk-down internals | Internals win intraday (CS4 pattern: bullish shift, bearish day); no fades against persistent internals | [SG-notes §B CS4] [courses/voodoo-lines.md A2.4] |
| Daily MOMO but 30M turns yellow | Daily swing: "nothing has changed" — hold; intraday-initiated trade: tighten or exit | [courses/monster-momentum.md §4] |
| Weekly and monthly QP levels conflict | Not answered in the course (asked, unanswered); use the level nearest the wall ⟨synthesis⟩ | [courses/weekly-wires.md §13] |
| Top Hat printed while bars are blue | Lighten (partials), do not short; wait for grey + reversal arrow | [indicators/top-hat.md §1] [courses/monster-momentum.md §3.1] |
| OPEX week and a fresh A+ squeeze | Take the squeeze at half size with expiry beyond the monthly; "monthly expiration week tends to grind higher" favours bull rows | [courses/voodoo-lines.md A7] [courses/true-momentum-pro.md §5] |

### 11.5 What replaces v0 (textbooks named; rows marked "distilled" may now be quoted by page, the rest not until distilled)

| Axis | v0 rule | Replacement to ingest | Where it sits in the KB |
|---|---|---|---|
| Vol regime (`vix`, `contango`, `vrp` buckets) | fixed thresholds 20/25/30, sign of `contango` | Markov-switching / regime-switching models on realized vol — Tsay, *Analysis of Financial Time Series* (2nd ed.), the nonlinear-models and volatility chapters — **ingested 2026-09-04** (`domains/backtesting-and-validation/books/tsay-part{1,2}-*.md`; doctrine `TEXTBOOK_DOCTRINE.md` §6.2a) | [sources/INVENTORY.md tier 2 #11] |
| Price of vol (`iv_ratio`, `iv_pct`) — **distilled** | `iv30d/orFcst20d` 1.15/0.85; `ivPct1y` 69/29 | Natenberg Ch.14: horizon-matched HV weighting shrunk to the long-term mean and blended with implied; six readings instead of one ratio; the S1 scorecard against realized-to-expiry (§11.1 note) [Natenberg p.288–293 (279–284) → domains/options-pricing-greeks/books/natenberg-part3-ch12-14.md] | [domains/options-pricing-greeks/books/natenberg-part3-ch12-14.md] [§1b last row] |
| Phase (squeeze-on / fired / trending / chop) | Ultra tiers, Momo bar colour, ADX 20/25 | AFML ch. 2 (CUSUM event filter for sampling regime changes) and ch. 17 (structural breaks); Kaufman, *Trading Systems and Methods* — the trend-strength / volatility-measure chapters (efficiency-ratio family) — **ingested 2026-09-04** (`domains/technical-systems/books/kaufman-tsam-part{1,2,3}-*.md`); **Chan (distilled)**: the chop-vs-trend reading becomes λ / half-life / Hurst / variance ratio and the (look-back, hold) correlation grid per name × timeframe [Chan p.60–66, 152–155 (42–48, 134–137) → domains/strategy-design/books/chan-2013-algorithmic-trading.md] (§4 CHOP/TREND line) | [QDP §4 textbook program] [sources/INVENTORY.md #9] [domains/strategy-design/books/chan-2013-algorithmic-trading.md] |
| Direction (`stack_d`, `flip`) | EMA stacks and 2-close flip | Chan — *Algorithmic Trading: Winning Strategies and Their Rationale* (2013; INVENTORY Tier 1 #1) ch. 2–4 on mean reversion vs momentum and regime — **distilled 2026-08-27** (`domains/strategy-design/books/chan-2013-algorithmic-trading.md`; his stock evidence is gap *reversion* with a trend filter, and the same series is MR at one horizon and momentum at another — so a single EMA-stack sign cannot route a system, a horizon-indexed grid can [Chan p.111, 154–155 (93, 136–137)]); *Quantitative Trading* distilled (`chan-quantitative-trading.md`); *Machine Trading* distilled 2026-09-04 (`chan-machine-trading-part{1,2}-*.md` — not a CPO source) | [QDP §3, §4] [sources/INVENTORY.md #7, #10] |
| Dealer gamma | SpotGamma sign vs VT/Zero Gamma | keep — the only axis with peer-reviewed support (Baltussen et al. 2021); rebuild from ORATS OI as S2 | [SG-skill SKILL.md §4] [docs/SIGNAL_RESEARCH.md §6 S2] |
| Validation | none | S4 (§9): environment label → per-system base rate; ticker-grouped CV, BH-FDR, DSR where a Sharpe is reported | [QDP §3] |
