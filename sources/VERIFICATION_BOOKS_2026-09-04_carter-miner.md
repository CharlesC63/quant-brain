# Verification — book distillations (technical-systems: Carter 2006 / Miner 2008) — 2026-09-04

Adversarial check of two distillations against their paged source text (`/tmp/books/<book>/pages.txt`, "=== PAGE n ===" = PDF index). Method per `sources/VERIFICATION_BOOKS_2026-08-27_strategy.md`: read the notes end to end, build a checklist of every number, formula, threshold, procedure step, quotation and attribution, open the cited page (±2) and re-derive; where the cite failed, search the whole file for a distinctive phrase before calling anything unsupported. Verdicts: CONFIRMED / WRONG / MISCITED / UNSUPPORTED→RE-TAGGED / UNVERIFIABLE. Fixes applied in place with minimal edits. Special attention, per the brief, to (a) the squeeze as Carter states it, (b) `[claimed]` discipline, (c) whether either book is allowed to speak as methodology.

Files checked:
- `domains/technical-systems/books/carter-2006-mastering-the-trade.md` ← `/tmp/books/carter-mtt-2006/pages.txt` (213 PDF pp., two printed pages per PDF page; printed = 2×PDF − 18 for PDF ≤ 161, 2×PDF − 20 for PDF ≥ 163 — mapping re-verified at PDF 26/110/161/162/163/201/209)
- `domains/technical-systems/books/miner-2008-high-probability-trading.md` ← `/tmp/books/miner-hpts/pages.txt` (290 PDF pp.; printed = PDF − 14 — re-verified at PDF 18, 27, 58, 102, 173, 232, 263)

Both OCR layers are usable; the Carter scan interleaves the two printed columns line by line, so every quotation below was reconstructed from the correct column before comparison.

---

## 1. Carter (2006) *Mastering the Trade* — ≈ 440 checks: ≈ 415 CONFIRMED, 1 WRONG (fixed), 19 MISCITED (fixed), 2 UNSUPPORTED/OVERSTATED (re-tagged ⟨synthesis⟩ / qualified), 4 statistics lacking `[claimed]` (tagged), 3 prescriptive passages softened, 4 `[OCR]` items noted

### 1a. The squeeze, as the book actually states it (the brief's item (a))

| Element | What the notes say | What the page says | Verdict |
|---|---|---|---|
| Band parameters | BB 20 / 2.0; KC 20 / 1.5; "default settings on TradeStation" | "These readings are 20 and 1.5 for the Keltner Channels and 20 and 2 for the Bollinger Bands" [p.109 (201)]; figure caption "Keltner Channel … default parameters of 20 and 1.5 … Bollinger Bands … default settings of 20 and 2.0" [p.110 (203)] | CONFIRMED |
| What a Keltner Channel *is* | notes' table: "BB(SMA20, 2.0σ) inside KC(20, 1.5)" vs later "SMA20(TR) ×1.0/1.5/2.0" — implicitly ATR-based | the book's only definition: "The actual band lines are offset by a positive and negative standard deviation value from the central moving average value" [p.109 (201)]. **The strings "ATR", "average true range" and "true range" occur nowhere in the book.** | **FINDING — added to the notes.** The 2006 text does not state an ATR-based Keltner; it glosses the KC offset as a standard deviation. Whether that is Carter's mis-description of TradeStation's default (which is ATR-based) or what his indicator actually computed cannot be settled from the book. Every later Simpler spec assumes ATR. |
| Direction source | "12-period momentum index oscillator on the close, sign only" | "I use a 12-period momentum index oscillator to determine whether to go long or short. If the oscillator is above zero when this happens, I go long; if it is below zero, I go short" [p.109 (201)]; "a 12-period (on the close) momentum index oscillator" [p.110 (203)]; chart string `Momentum (Close,12)` [p.110–111] | CONFIRMED |
| Histogram identity | notes' table asserted flatly "**the 2006 'momentum index' is not the TTM histogram**" | rule 4 reads "I go long if the histogram is above zero" [p.110 (202)]; the caption for the same figure reads "If the momentum index oscillator is above zero at this point, I go long" [p.110 (203)]; the June 28 exit says "(If you were just watching the momentum index oscillator, you would exit as it starts to turn higher.)" [p.112 (206)] — i.e. the `TTMSQUEEZE.COM` indicator draws a histogram whose construction is **never stated**; the book uses "histogram" and "momentum index" interchangeably in the rules and separately in one exit remark | **OVERSTATED → RE-TAGGED ⟨synthesis⟩** and the three passages quoted into the Formulas block. The notes may not say the 2006 histogram *is* or *is not* the LinReg TTM histogram; the book leaves it open. |
| Dot convention | black dot = BB inside KC = heads-up, not a signal; first gray dot after black dots = signal | "The 'heads up' on this indicator is the first black dot. This is not a trade signal… The signal on the indicator is the first gray dot after a series of black dots" [p.110 (202)]; "When the Bollinger Bands go inside the Keltner Channels, the dots turn black" [p.111 (204)]. Colour note: "the red dot (which is the black dot in this book because of the black and white…)" [p.182 (344)] — so the printed black = the screen red | CONFIRMED |
| Entry trigger | first gray dot; long if above zero, short if below; market order | "Once the first gray dot appears after a series of black dots, I go long if the histogram is above zero. Once the signal fires, I just place a market order. This is a momentum play, and I don't want to be messing around with limit orders that may not get filled" [p.110 (202)] | CONFIRMED verbatim |
| Exit | "My target is based purely on the momentum of the trade. Once the momentum index signal starts to weaken, I get out of the trade at the market"; "I don't trail stops"; operationally first lower histogram high (longs) / first higher low (shorts) | rules 7–8 [p.110 (202)] verbatim; "As long as it makes higher highs, I stay in the trade. When it makes its first lower high, I will get out" [p.112 (206)]; "It makes its first higher low nearly two hours later, and I exit" [p.112 (206)] | CONFIRMED |
| Stops | day: YM 20 / ES 2 / NQ 4 / ER 1.50 / EC 20 ticks / EURUSD 20 pips / US 7 ticks / Gold 1.50 / stocks 50¢; swing: YM 150 / ES 15 / NQ 25 / ER 8 / EC 100 / EURUSD 100 / US 35 / Gold 10.00 / stocks $2.50; "nine times out of ten, I just use the default stop"; pivot adjustment example 2.50 | all 18 numbers printed at [p.110 (202)]; worked pivot example 1104.00 / 1101.75 / 1101.50 / 2.50 | CONFIRMED |
| 24-hour chart | rule 1 | "Set up a 24-hour chart so the overnight activity can be accounted for in this indicator setup" [p.110 (202)] | CONFIRMED |
| Dot-count anti-claim (C10.3) | quoted | verbatim at [p.111 (205)] | CONFIRMED |
| "Never fight the five-minute squeeze" (C10.4) | quoted, "supersedes all my other intraday trading rules" | verbatim at [p.113 (209)] | CONFIRMED |
| C10.2 move sizes / frequencies | 10–20 / 30–50 / several hundred; 3–5 per day / 6–7 per year; monthly "only two of them in the last 10 years" | [p.109 (201)] verbatim; monthly at [p.179 (338)] | CONFIRMED, `[claimed]` present |
| Crash cases (C10.5) | 30 Aug 2001; Dow 9605 → 8920.70; 9 Oct 1987 "10 full days"; 14 Oct wedge; 1929 Dow 299 / 230 / $30 billion / July 1932 near 40 | [p.120–121 (222–224)] all verbatim | CONFIRMED |
| Options rule (C10.6) | ITM, premium ≤ 30% of price; ≈ 120 SSF names | "120 or so stocks that trade single stock futures… For options, I always go in the money with the premium making up no more than 30 percent of the price" [p.121 (225)] | CONFIRMED |
| Attribution to Senters | | "This indicator was introduced to me by my trading partner, Hubert Senters" [p.109 (200)]; "One of the things my trading partner Hubert did was turn all the things in the first chart into an easy-to-read indicator" [p.111 (204)]; sold at tradethemarkets.com [p.121 (225)] | CONFIRMED |
| 21 worked squeeze trades | all entry/stop/exit prints | every print re-read [p.111–119 (205–220)]; stop "10442" is as printed (20 from 10426 = 10446, already flagged `[OCR]`); "1,1,312-point move" is an OCR doubling of "1,312" | CONFIRMED; **one date fix**: the ES daily trade's gray dot printed 1 Dec 2003 and Carter "go[es] long the next day" — the section heading is "December 2, 2003" [p.117 (216)]; notes said "ES daily 1 Dec 2003: long 1062.50" → now "gray dot 1 Dec, bought the next day (2 Dec)" |
| Ch. 19 five-minute YM squeeze plan | 10 per $100K; first-half 10 pts choppy / 20 volatile; stop to breakeven; four exits (stop / 800 ticks against / 1,000 ticks with / momentum lost) | [p.190 (360)] verbatim | CONFIRMED |
| Eric's squeeze rules | ≥ 2 red dots; enter after a dot turns blue and closes blue for one 5-min period; 20-pt stop; 1 contract at +10, stop to BE − 10; exit on two consecutive lower/higher histogram bars | [p.197 (374–375)] verbatim — **cite was p.198, fixed** | CONFIRMED, MISCITED |

**Summary for (a):** the notes' parameters, dot convention, entry and exit are all what the book says. Two things the notes attributed beyond the text are now corrected: the book does not describe the Keltner Channel as ATR-based (it says standard deviation, and never mentions ATR), and it does not say what the indicator's histogram is computed from — so "the 2006 momentum index is not the TTM histogram" was an inference, now tagged ⟨synthesis⟩.

### 1b. `[claimed]` discipline (the brief's item (b))

The file's own rule ("Every statistic is flagged [claimed] unless a sample is shown") was applied to C1.3, C2.1–C2.4, C3.2, C6.1, C6.2, C6.4, C7.1, C10.2, C10.5, C13.2, C18.5, C18.7, C18.8, C20.2, C20.4 — all present. Four unmeasured percentages carried no tag and now do:

| Item | Statistic | Page | Fix |
|---|---|---|---|
| C5.5 | TRIN > 2.0 → "80 percent chance of rallying"; < 0.60 → "80 percent chance of selling off"; "about a dozen times a year" | [p.57 (96)] | `[claimed]` added (the Evidence line already said "no counts for the 80% claims") |
| C7.2 | "90 percent chance that the markets will not close above R2 or below S2"; Eric's "90 percent of time" | [p.78 (139)], [p.196 (373)] | `[claimed]` added |
| Ch. 9 thesis | "Being flat … is the best course of action 60 percent of the time" | [p.101 (185)] | `[claimed]` added |
| Ch. 16 thesis | "Seventy percent of the time individual stocks spend their days backing and filling" | [p.159 (300)] | `[claimed]` added |

Every other number in the file that could be read as a base rate (85/60/30% premarket map, 65–82% weekday table, 55–60% OPEX/first-day, 90% pivot touch, 80%/< 30% wide-vs-tight stop, "four days out of five", "once every four to six weeks", 60% VAK) was already tagged or is explicitly framed as unsampled.

### 1c. Methodology creep (the brief's item (c), Carter half)

Three passages let a discretionary-plan number act as a desk rule and were softened; none changed a fact:

| Location | Was | Now |
|---|---|---|
| Ch. 16 Applicability, options | "`REGIME_PLAYBOOK §3.1` should carry the premium-share form as the vol-aware version of the same rule" | "could carry … as a *candidate* … a discretionary convention with no measured edge behind it, not a methodology result" |
| Ch. 19 Applicability item 2 | "`REGIME_PLAYBOOK §8` … should carry the 2006 daily $-cap-with-probation as the graded step it currently lacks" | "could carry … as a candidate graded step — provenance only; Carter offers no evidence that any rung of either ladder improves outcomes" |
| Ch. 19 Applicability item 4 | "adopt it as a tier rule" | "record it as a tier distinction (provenance only: neither tier was ever measured, and the book itself carries three different experienced-tier numbers)" |

Left as written but noted: Ch. 2 and Ch. 19 recommend adopting Carter's two-axis journal grade ("adopt the execution axis"). That is a record-keeping convention, not a market claim; it does not present the book as evidence.

### 1d. Corrections table (Carter)

| # | Notes said | Page says | Cite | Verdict → action |
|---|---|---|---|---|
| 1 | Forex cost = "3-pip spread ≈ $30 per standard lot **round turn**" | "For the minis it equates to $3 per side, and for the regular contracts its $30 **per side**" | [p.49 (81)] | WRONG → rewritten as printed (per side), with a note that the spread is paid once |
| 2 | Keltner implicitly ATR-based (table row "SMA20(TR)") with no comment on 2006 | KC "offset by a positive and negative standard deviation value"; no "ATR"/"true range" anywhere | [p.109 (201)] | UNSUPPORTED attribution by omission → the book's gloss and the absence of ATR added to Formulas and to the Bands row |
| 3 | "**the 2006 'momentum index' is not the TTM histogram**" stated as fact | histogram formula never given; "histogram" and "momentum index oscillator" used interchangeably in the rules, distinguished once at the exit | [p.110–112 (202–206)] | OVERSTATED → re-tagged ⟨synthesis⟩ with the three passages quoted |
| 4 | "ES daily 1 Dec 2003: long 1062.50" | gray dot 1 Dec, "I go long the next day"; section headed "December 2, 2003" | [p.117 (216)] | WRONG date nuance → fixed |
| 5 | C5.5 TRIN 80% rules untagged | no sample | [p.57 (96)] | `[claimed]` added |
| 6 | C7.2 R2/S2 90% untagged | no sample | [p.78 (139)], [p.196 (373)] | `[claimed]` added |
| 7 | Ch. 9 "60 percent of the time" untagged | no sample | [p.101 (185)] | `[claimed]` added |
| 8 | Ch. 16 "Seventy percent" untagged | no sample | [p.159 (300)] | `[claimed]` added |
| 9 | Eric's stop table "[p.197 (372)]" (×3 incl. C6.3 and Ch. 6 Disagreements) | table with footnote "*Gaps 20–40 pts: use 1.5-to-1…" is on PDF 196 (printed 372) | — | MISCITED → p.196 (372) |
| 10 | Eric's "Daily R2/S2 will contain the market 90 percent of time" and "Midpoints are not used with weekly and monthly" "[p.198 (373)]" (×2) | PDF 196 (373) | — | MISCITED → p.196 (373) |
| 11 | Eric's scalper-confirmation "within 15–20 minutes" "[p.198 (374)]" (×2) | PDF 197 (374) | — | MISCITED → p.197 (374) |
| 12 | Execution rules "[p.190 (359–360)]" | "1 to 2 ES, or 10 to 20 YM points" is PDF 189 right column (359); the squeeze plan is PDF 190 (360) | — | MISCITED → p.189–190 (359–360) |
| 13 | Grade card 5…1 "[p.196 (376)]" (×2: Ch. 2 Applicability, Ch. 19 grading) | Eric's "Performance Scoring: 5: Target hit … 1: Stop hit" is PDF 198 (376) | — | MISCITED → p.198 (376) |
| 14 | Drawdown rules and the $400M / "conservative vehicles" passage "[p.191 (361)]" (×2) | both are PDF 190 right column (361) | — | MISCITED → p.190 (361) |
| 15 | "If I hit 60 percent for the year…" "[p.192 (363)]" | PDF 191 right column (363) | — | MISCITED → p.191 (363) |
| 16 | "Staying on plan" block "[p.192–193 (363–364)]" | noon/IM/overnight/Friday rules PDF 191 (363); first-two-weeks/Thanksgiving/August PDF 192 (364) | — | MISCITED → p.191–192 (363–364) |
| 17 | Eric's capital split and "One YM contract per $20,000" "[p.195 (369)]" (×3: Ch. 4 Disagreements, Ch. 19 plan, Ch. 19 item 4) | PDF 194 (369) | — | MISCITED → p.194 (369) |
| 18 | Eric's gap rules ("Using two-year raw gap data… 1.5 percent") "[p.196 (370–371)]" and avoid-list "[p.196 (371)]" | PDF 195 | — | MISCITED → p.195 |
| 19 | Eric's pivot rules "[p.197–198 (373–374)]" | PDF 196–197 | — | MISCITED → p.196–197 (373–374) |
| 20 | Eric's goals arithmetic "[p.198 (375)]" and Carter's "$143 average" edit "[p.199 (375)]" | both PDF 197 (375) | — | MISCITED → p.197 (375) |
| 21 | Eric's drawdown ladder "[p.199 (376)]" | PDF 198 (376) | — | MISCITED → p.198 (376) |
| 22 | Carter's edits (sectors / confirmation / MIT) "[p.196–197 (371–373)]" | sectors edit PDF 195 (371), MIT PDF 196 (373) | — | MISCITED → p.195–196 (371–373) |
| 23–25 | three "should carry / adopt" passages | (no factual change) | Ch. 16, Ch. 19 | prescriptive → qualified as candidate/provenance (see 1c) |

Pattern behind #9–22: throughout the Eric-Grywalski section (PDF 194–199) the distiller's printed page numbers are right and the PDF indexes are one too high. The printed numbers were checked against the running heads on each PDF page (368 / 370 / 372 / 374 / 376 / 378), so a reader using the printed number would always have landed on the right page; a reader using the PDF index would not.

### 1e. Confirmed items worth recording (because they are the decision-relevant ones)

- C6.3 gap stop ratio: the text prints "14:1" (OCR of "1½:1") with the example "for a 20-point gap, I use a 35-point stop" [p.70 (121)], and Eric's table gives 20 → 30 with the footnote "1.5-to-1" [p.196 (372)] — the notes' ⚠ (35 ≠ 30) is a real inconsistency in the book, not a transcription error.
- C6.1 premarket-volume map (85 / 60 / 30 %, 30,000 / 50,000 / 70,000, midpoint 85 %) and Table 6.1 (full / 2⁄3 / no trade) [p.69 (119)]; Table 6.2 weekdays 65 / 77 / 79 / 82 / 78 % and "44 years" [p.69 (120)]; Eric's bands 30,000 / 80,000 [p.195 (370)] — the 70,000-vs-80,000 ⚠ is genuine.
- C5.1–C5.8 every threshold (±400 / 600 / 800 / 1000 / 1200–1400; 90 % after 10:30; tiki 26 / 28 / 30; TRIN formula and the rejection of 1.50 / 0.50; PC 1.0 / 0.60 / 0.70–0.90 and the 10:00 discount; BKX / XBD / SOX; 10,000 contracts, 14-point vs 3-point days) [p.51–62 (84–106)].
- C7 formulas, session windows (YM Thu 8:15 p.m. → Fri 5:00 p.m.; ES/NQ/ER Thu 4:30 p.m. → Fri 4:15 p.m.), the settlement-price warning, the 18 Mar 2005 worked pivots (10631 / 10683 / 10731 / 10783 / 10583 / 10531 / 10483 / 10657), all eleven trending-day rules and the choppy-day targets, the 40 / 30-point midpoint rule, Boroden's ratio set and three cluster examples [p.76–90 (134–161)]. (The OCR prints "High: 10870" in the input list; the arithmetic uses 10679 and the notes are right.)
- C8.1 scalper rule (no intraday stop; daily stop at the low of the first bar of the three), 233 / 144 tick charts and "I seriously doubt it" [p.91–92 (165–167)].
- C9.1–C9.4 in full, including "+988 … I won't hear my audio alert", the two-hard-stops rule, the 85 %-by-noon veto and the pre-10:00 / post-3:30 refusals, and all 24 printed tick-fade trades [p.101–107 (185–198)].
- C11.2 both exit ladders (Senters 10 / +10 half / BE−3 / +20 quarter / BE+3; Carter 20 / +15 half) and the FOMC-day quote [p.123–126 (228–235)].
- C13.1–C13.4 3:52 play (1 ES / 10 YM filter, 2 / 20 stops, 4:13 exit, "four days out of five", "I cannot mathematically prove that getting in at 3:52 is better than getting in at 3:50") and all thirteen trades [p.134–139 (250–261)].
- C14.1 box rules (two tests each side, 25 % re-entry, one-tick stops, width target, no trail, "a little over 1:1"), all twelve boxes, the 75-lot / $14,957.62 live trade and the "currencies break, the S&Ps suck in traders" claim [p.141–149 (265–281)].
- C15.1 HOLP/LOHP rules (20-day ideal, 17–18 fine, close-only trigger, high-of-high-bar stop, two-bar trail from the third period, rule 5 hold), the TZOO "$70" A/B claim, both documented losses and the GBPUSD weekly +2,424 pips [p.151–157 (284–297)].
- C16.1–C16.4 propulsion play (8/21 EMA, 4 % / 21-EMA stop, 4 % watermark, 8 % target, 1 % / 0.5 % and ½ % / ¼ % index versions, weekly filter "slightly"), the 30 %-premium arithmetic for EBAY (29.84 %) and QCOM (19.03 %), the 1999–2000 "5–10 strikes" / "nearly 15 strikes" / "$45" passage, GOOG 175 / 220 / $2.55, IBM 85 / 95, the three-vehicle tables, 208 / 546 EMAs, "10 to 15 cents", and C16.2 "I've tried this method by just using trailing stops, but the results were not as good" [p.159–170 (300–321)].
- C18 template (8 / 21 / 200 EMA, stoch 14,3,3, MACD 12,26,9), "The stochastic is the heads-up, and the MACD is the confirmation", 1995–1998 "three long years… over 100 percent", May 2000 / "nearly three years later" / 849.60, the 6 Apr 2005 ES plan (1183.50 / 5.9175 → 6.00 / 1189.50 / 2.95875 → 3.00 / 1180.50 / 1186.50), the two volume conditions, "three days" / "six to seven", PC 1.00 / 0.70 / 10-day MA, Arms 2.0 / 0.50, the 5 Apr 2005 sentiment snapshot, decisionpoint "$20 a month", the member net-buy dates, the eBay / real-estate passage, the N / R / S / B radar codes and the 4 Nov key-levels sheet [p.178–187 (336–354)].
- C19 main plan: every allocation, sizing, execution, grading, drawdown, profit, staying-on-plan and scale number (see 1d for cite fixes) [p.188–193 (356–365)].
- C20.1–C20.4 and T2 / T12 / T13 / T16 / T22 / T23 / T26 / T27 / T29 / T32 / T33 / T34 / T37 / T39 / T40 verbatim [p.201–208 (382–397)].
- Ch. 1–4: the TASR case (every price and P&L), the 7-period RSI divergence and "one-fourth" volume, "Don't trail stops. The exit is the price reversal signal", the four phases, the blow-up tell, "75 percent", the YHOO $6.25M story, Livermore's dates, the London-bombing "over 200 points", Borish, the point-value table and cross-market stop equivalences, "$10 per pip" / 9.35 / 8.29 / 18.70, the 732-pip / $1,464 trip hedge, both forex-turnover multiples (the inconsistency is real), 25M vs 450,000 accounts, 60/40 tax, the 15 % retirement cap.

### 1f. `[OCR]` / unverifiable
- Carter's own outcome scale at [p.190 (360)] lost its digits in the OCR (only "§. Stop hit" survives as the last item); the 5 → 1 direction in the notes is confirmed from the identical scale printed with digits in Eric's card [p.198 (376)] and from the monthly averages "4.24 / 3.57 / 3.87" reading as good-to-worse. Not re-tagged; noted here.
- "10442" (stop on the 28 Jun 2004 YM trade) and "1,1,312" are as printed; already flagged / harmless.
- The four figure-only items (sentiment snapshot values, radar-screen codes) were read from figure text that the OCR captured cleanly.

**Confidence: HIGH after fixes.** The book is transcribed faithfully; the defects were one wrong number (forex cost per side), one date nuance, a systematic PDF-index slip in one section, one over-firm inference about the squeeze histogram, and one omission (the book's non-ATR Keltner gloss) that matters precisely because this is the desk's primary squeeze source. **Safe to cite in `docs/TEXTBOOK_DOCTRINE.md` as a provenance and hypothesis source only** — the file itself says so in every chapter, and it now also says what the book leaves undefined.

---

## 2. Miner (2008) *High Probability Trading Strategies* — ≈ 130 checks: 129 CONFIRMED, 0 WRONG, 1 MISCITED (fixed), 3 prescriptive passages qualified

### 2a. Corrections table (Miner)

| # | Notes said | Page says | Cite | Verdict → action |
|---|---|---|---|---|
| 1 | DTosc "a combination of RSI and Stoch" [p.45 (31)] | p.45 (31) says "the DTosc, which is a proprietary indicator included with my Dynamic Trader software"; the quoted phrase is at p.29 (15) ("DT Oscillator (DTosc), which is a combination of RSI and Stoch") and p.51 (37) ("The DTosc indicator is a combination of Stoch and RSI") | header | MISCITED → both cites given, "proprietary" quote kept at p.45 |
| 2 | Ch. 2 Applicability: "Playbook §1a: the OB exception is a new row … that the playbook does not have" | (rule stated with no evidence) | [p.58 (44)] | reads as adoption → "a *candidate* row … a hypothesis to be settled by R2.1 control (c), not a rule to add on Miner's word" |
| 3 | Ch. 6 Applicability: 3 % / 6 % / 10 % "take the outer-cap role in the doctrine's two-stage rule" | Miner: "Three percent maximum capital exposure on any one trade and 6% maximum exposure on all open trades is the accepted standard, and it is a good one" — asserted, no derivation | [p.173 (159)] | reads as adoption → qualified ⟨synthesis⟩, "a convention to compare against Purdy/Kelly, not a sizing result" |
| 4 | Ch. 7 Applicability: R7.3 "is a numeric OB-timing rule … that the card can carry" | one worked XAU campaign | [p.205 (191)] | reads as adoption → "could carry only once its test … passes; as printed it is one worked XAU campaign" |

### 2b. Confirmed (sampled across all nine chapters and the synthesis)

- Header and §0: "no statistics of any kind" — confirmed by search (no hit rates, sample sizes or holdouts anywhere); "Okay, I did cherry-pick this example somewhat" [p.34 (20)]; "It is always easy to show after-the-fact examples" [p.78 (64)]; "within a bar or two" [p.29 (15)]; four DTosc settings [p.51 (37)]; "You can never know in advance if a market is going to begin a trading range" [p.37 (23)]; settings chosen on "two or three different periods" [p.56 (42)]; glossary PDF 263 = printed 249 confirmed.
- Ch. 1: "a specific action to take, including the specific buy and sell price" [p.17 (3)]; "enormous edge, much more so than if only one or two of the factors" [p.18 (4)]; "very late stages (often within one or two bars)" [p.19 (5)]; "three minutes or less" [p.19 (5)]; every platform indicator lagging / projections "leading" [p.19–20 (5–6)]; "Chapter 7 is the heart of this book" [p.21 (7)].
- Ch. 2: DTF Rule 1 and Rule 2 verbatim [p.27–28 (13–14)]; timeframe pairings by holding period [p.27 (13)]; fast/slow cross definition [p.28 (14)] and again [p.45 (31)]; MACD histogram reversal definition and "Every one of them is within one bar of the Stoch momentum reversals" [p.48 (34)]; "throw a dart" [p.49 (35)]; Table 2.1 all four rows and the "not a reason to exit an existing long position" clause [p.58 (44)]; "both the fast and slow line must be in the OB or OS zone" [p.51 (37)]; 75 % / 25 % lines [p.46 (32)], OB line 75 % [p.37 (23)]; "from weekly/daily to 15m/5m" [p.59 (45)]; 21-day "usually do not reach the OB and OS zones", 8-day "lots of false momentum reversals", 13-day's three properties [p.52–54 (38–40)]; "hang in the OB zone … relatively shallow momentum corrections" [p.46 (32)]; "We can never have a different set of momentum rules for bull or bear or trading range" [p.48 (34)]; "almost three weeks after" [p.38 (24)]; the bond five-period walkthrough ("almost five points", "no-trade or small loss") [p.40–44 (26–30)]; EUR/USD "eight 15m momentum bearish reversals … about an 18-hour period", "little if any profit potential" [p.59–60 (45–46)]; "two set ups for clear-cut winners, and two no-trades or small losses" [p.36 (22)].
- Ch. 3: overlap definition [p.67 (53)]; "quite a bit of searching … the most infrequent is an overlap that is not part of a correction" [p.71 (57)]; "13 complex corrective patterns" [p.72 (58)]; ABC guidelines 1–3 and "all-out go long or short signal" [p.74–75 (60–61)]; trend guidelines incl. the daily-closing-range modification and "a few ticks into the Wave-1" [p.82–83 (68–69)]; QQQQ "just four days" Wave-2 [p.86 (72)]; overbalance / "greater in time and price" [p.89–90 (75–76)]; "once waves 1 through 4 are confirmed, the trend should be in the final stages" [p.91 (77)]; GM "over 30% in a month" [p.91 (77)]; SPX "each bull section overlapped" [p.92 (78)]; "very minimal capital exposure" [p.94 (80)].
- Ch. 4: "entry-level" [p.97 (83)]; "hardwired" [p.99 (85)]; ES 120.25 / 1406.75 / 1527.00 [p.100 (86)]; the four In-Ret rules verbatim [p.102 (88)]; APP ratios and "points to which In-Ret is likely … in advance" [p.103 (89)]; USD/JPY 117.66–118.14 [p.104 (90)]; "not significant" [p.105 (91)]; "The why isn't relevant", 100 % most frequent, "rarely exceed the 162% APP" [p.109 (95)]; Ex-Ret ratios and "not used on their own" [p.110, 113 (96, 99)]; the Wave-C zone rules and order of importance [p.114 (100)]; "also called a Gartley pattern" [p.114 (100)]; "10 separate price projections" [p.115 (101)]; Wave-5 rules incl. "rarely met except for commodity market fifth-wave extensions" [p.117 (103)]; ES EOW-5 1404.50–1405.50 "only one point apart" [p.107, 118 (93, 104)]; Costco 71.66–72.56 [p.119 (105)]; XAU "just 2 to 3 points" for "35 points or more" [p.121 (107)]; SPX "within just a few points of either the 50% or 61.8%" [p.101 (87)]; DJIA Wave-5 "right at the 162% Ex-Ret" [p.111 (97)].
- Ch. 5: "three to four bars" [p.126 (112)]; TR ratio list and the 38–62 % / not-before-38 % / 100 %-maximum rules [p.126–128 (112–114)]; 62 % ATP minimum / 100 % most frequent / not exceed 162 % [p.129 (115)]; XAU 58 trading days, 8-day O–A, ATPs Dec 18 / 21 / 31, L-L 16–20, window Dec 17–22, low Dec 18, reversal "two days" later [p.126–135 (112–121)]; EUR/GBP counts 5 / 7 / 8 [p.136 (122)]; ES 15m 9:15 / 18 bars → 8:45 / window 8:30–9:15 / high on the 8:30 bar at the 50 % with momentum OB [p.139–140 (125–126)]; IBM failure "100% time retracement on December 11" [p.141 (127)]; Bressert "early 1980s" [p.142 (128)]; "80% or so objective", "as few as five or six", "rarely go back more than 10 or 12" [p.144 (130)]; DJIA H-H 10–21 → 13–18, Oct 10–17, L-H 5–13 → Oct 12, band Oct 10–12, outside reversal Oct 11 [p.143–146 (129–132)]; EUR/USD 57-bar outlier, 22–27, "10 to 18 bars" [p.147 (133)].
- Ch. 6: "I don't recommend buying or selling at a price target" [p.153 (139)]; "Stops are always placed at the exact price that will void the setup" [p.154 (140)]; Tr-1BH order and stop placement [p.154 (140)]; cancellation on opposite reversal [p.156 (142)]; "better price and/or less capital exposure" [p.157 (143)]; ES 1431.25 / 1406.50 / 24.75 [p.158 (144)]; SE "capital exposure is usually greater … higher rate of success" [p.165 (151)]; "at least two to three weeks since the bear trend lasted over five weeks" [p.165–166 (151–152)]; 5m short below 1356.25 / stop 1362.75 [p.171 (157)]; "rarely have a greater than 50% win record … 30 to 40% win percentage" [p.172 (158)]; 20 % → 25 %, 50 % → 100 % [p.172 (158)]; Gann 10 % "way too much", 3 % / 6 %, $600 / $1,200, 10 % monthly stop [p.173 (159)]; 1441.75 / 1435.25 / 6.5 pts / $325 / 1.85 → 2 [p.174 (160)]; Google $1,500 / $21.05 / 72 shares / "If you buy 73 shares, please, close out your account right now" [p.175–176 (161–162)]; "maximum capital exposure for all open positions should be 6%" [p.176 (162)]; 15m version 11.25 vs 24.25 [p.198 (184)].
- Ch. 7: "You only make money on a closed trade" [p.177 (163)]; two-unit concept [p.179 (165)]; risk/reward "bogus … Forget about it. It's only a best guess" [p.179–180 (165–166)]; vacation exception and "no rule-based exit strategy will maximize" [p.181 (167)]; "Never exit at a predetermined price target" [p.182 (168)]; ST-unit rule "reaches the 61.8% retracement or following the second daily momentum bearish reversal" [p.186 (172)] and the 60m version [p.193 (179)]; "never adjusted … at a fixed and arbitrary amount" [p.191 (177)]; "only one or two reversals to go" [p.205 (191)]; "often coincides with a weekly high" [p.209 (195)]; "sideways to down trend for several weeks" [p.211 (197)]; eight-week lookback / "18 months or so" [p.184 (170)]; every XAU, S&P, OIH and EUR/USD campaign number checked (39 distinct prices / P&Ls, all present, incl. the 1431.25 vs 1431.75 internal inconsistency the notes already flag).
- Ch. 8: all seven contributors' prices, stops, pip / point totals and the "292 vs 296", "1038.6", "3.0% / 3.4% / 3.2%", "68 cent sell-off", "two-day sell-off" structure rule, "pip spread + 5 pips", "typically the maximum target for a Wave-5" [p.232 (218)], "a typical Wave-3 target" [p.247 (233)] — all present.
- Ch. 9: "the best trade filter I've discovered in over 20 years" and "the trade-off with more rules" [p.254 (240)]; "70% or more (by some accounts it's closer to 90 percent-plus)", "more than 95% … within six months", $3.00 / penny / 100:1 [p.256 (242)]; "If you can't make money with unleveraged trades" [p.257 (243)]; "least return for your time", "Trade for points, not for ticks" [p.258 (244)]; "30 minutes or so each evening" [p.252 (238)]; "A trade plan does not guarantee success, but lack of one guarantees failure" [p.253 (239)]; glossary "no trading system has been sold that has been consistently profitable in real-time" [p.267 (253)]; "two higher time frames" [p.170 (156)] and "fewer trades but also should result in a higher percentage" [p.192 (178)].

### 2c. Does the file present Miner's setups as validated? (the brief's item (c))
No. The header, §0 ("What the book is not: a source of evidence (zero measured results), a regime model …, or a methodology"), every chapter's Evidence line ("No counts, no benchmarks, no out-of-sample"; "single charts"; "testimonials"), the Ch. 8 "Cell A only" framing and the Open Questions all keep the book on the hypothesis side. Every rule is written as an event with a null and a kill condition. The three Applicability sentences in 2a were the only places where a Miner number was phrased as something the playbook "can carry" or "takes the role of"; they are now explicitly gated on the tests. Cross-references to the desk's own S1b / S2 / S4 results were not re-verified (out of scope); they are clearly labelled as desk measurements, not as Miner's.

**Confidence: HIGH.** Every number, ratio, quotation and worked campaign sampled matches the page; one header cite was to the wrong page. **Safe to cite in `docs/TEXTBOOK_DOCTRINE.md` as a hypothesis source only**, which is how the file already presents it.

---

## Fixes made

| File | Change |
|---|---|
| `carter-2006-mastering-the-trade.md` Ch. 4 | Forex spread cost corrected from "$30 per standard lot round turn" to the printed "$3 per side (mini) / $30 per side (standard)" [p.49 (81)]. |
| Ch. 10 Formulas | Added the book's exact parameter sentence; added the book's standard-deviation gloss of the Keltner Channel and the fact that ATR / true range is never mentioned; added the three passages showing the indicator histogram's formula is not stated [p.109–112 (201–206)]. |
| Ch. 10 Applicability table | Bands row: "BB(20, 2.0σ)" and the KC-as-SD note; Direction row: "not the TTM histogram" re-tagged ⟨synthesis⟩ with the reason. |
| Ch. 10 Evidence | ES daily trade: gray dot 1 Dec 2003, filled the next day (2 Dec) [p.117 (216)]. |
| C5.5, C7.2, Ch. 9 thesis, Ch. 16 thesis | `[claimed]` added to four unsampled percentages. |
| Ch. 6 (×2), Ch. 7 (×2), Ch. 8, Ch. 2 Applicability, Ch. 4 Disagreements, Ch. 19 throughout | 19 PDF-index cites in the Ch. 19 / Eric-plan region corrected (printed page numbers were already right). |
| Ch. 16 Applicability, Ch. 19 items 2 and 4 | "should carry" / "adopt" softened to candidate / provenance-only. |
| `miner-2008-high-probability-trading.md` header | DTosc quote re-cited to [p.29 (15)], [p.51 (37)]; "proprietary indicator" kept at [p.45 (31)]. |
| Ch. 2, Ch. 6, Ch. 7 Applicability | Three adoption-toned sentences gated on their tests / tagged ⟨synthesis⟩. |

No other text was changed.

## Open questions (not resolvable from the page text)

1. **What the 2006 `TTMSQUEEZE.COM` histogram was computed from.** The book gives the momentum index's period (12, on the close) but never the indicator's histogram formula; the one passage that distinguishes them [p.112 (206)] implies they are not identical. Only the original TradeStation / eSignal code (sold at tradethemarkets.com, [p.121 (225)]) can settle whether the 2006 histogram is the plain 12-period momentum, the LinReg construct, or something else. Until then the notes' "different event" argument in Ch. 10 Applicability rests on the direction-source difference being *possible*, not established.
2. **Whether Carter's Keltner Channel was ATR- or SD-offset.** The book says standard deviation [p.109 (201)]; TradeStation's default Keltner is ATR-based. If Carter's description is loose, the parameters match today's TTM; if the indicator really used an SD offset, "Keltner(20, 1.5)" in 2006 is a different band from "Keltner(20, 1.5)" in 2018–2026 and the S1b comparison inherits that.
3. **Carter's own grading-scale digits** [p.190 (360)] are OCR-lost; the direction was taken from Eric's identical printed scale [p.198 (376)].
4. Everything the notes assert about desk documents (`S1b`, `S2`, `ATLAS`, `REGIME_PLAYBOOK`, Eric's-plan vs 2026 `[PLAN]` deck) was outside the sources supplied and was not checked.

## Counts

| File | Items checked | CONFIRMED | WRONG | MISCITED | Re-tagged / qualified | `[claimed]` added | `[OCR]` noted | Fixes |
|---|---|---|---|---|---|---|---|---|
| carter-2006-mastering-the-trade.md | ≈ 440 | ≈ 415 | 2 (forex cost; ES entry date) | 19 (one section, PDF index +1) | 2 factual (histogram identity ⟨synthesis⟩; KC-not-ATR added) + 3 prescriptive softened | 4 | 4 (none new) | 30 |
| miner-2008-high-probability-trading.md | ≈ 130 | 129 | 0 | 1 | 3 prescriptive qualified | 0 | 0 | 4 |
| **Total** | **≈ 570** | **≈ 544** | **2** | **20** | **8** | **4** | **4** | **34** |

## Three most decision-relevant errors

1. **The notes attributed an ATR-based Keltner Channel to the 2006 book by omission, and stated as fact that the 2006 momentum index "is not the TTM histogram."** The book defines the Keltner offset as "a positive and negative standard deviation value" and never uses the words ATR or true range [p.109 (201)]; it never states the indicator histogram's formula and uses "histogram" and "momentum index oscillator" interchangeably in the rules [p.110 (202–203)] while separating them once at an exit [p.112 (206)]. Both matter for whether the 2006 five-minute squeeze is "a different event" from the one S1b killed — fixed by quoting the book and re-tagging the inference ⟨synthesis⟩.
2. **Nineteen citations in the Ch. 19 business-plan section pointed one PDF page too high** (Eric's capital rule, gap rules, stop table, pivot rules, squeeze rules, goals, drawdown ladder, grade card, Carter's edits, and the main plan's drawdown / 60 %-reward / staying-on-plan passages). The printed page numbers were right, so the claims are all supported, but anyone following the PDF index — which is what the `[p.N]` tag is defined as — would have failed to find them. Fixed throughout.
3. **Forex transaction cost misread as a round-turn figure**: the book prices the 3-pip spread at "$30 per side" on a standard lot [p.49 (81)], not "$30 … round turn" — a factor-of-two error in the only cost number the file carries for FX. Fixed.

Runner-up, because it bears on the `[claimed]` audit rather than on a number: the TRIN 80 % close rules [p.57 (96)] and the R2/S2 90 % containment [p.78 (139)] — the two claims most likely to be lifted into a playbook — carried no `[claimed]` tag; they do now.
