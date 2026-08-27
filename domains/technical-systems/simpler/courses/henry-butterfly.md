# Henry's Butterfly Session (Simpler Trading, July 28 2022) — distilled notes

Sources: `Henry's Butterfly Session/Bonus Butterflies - July 2022.pdf` — 30 slides, Henry Gambell. Tag `[BF p.N]`. Slides 1–9 are text; slides 10–30 are image-only ToS screenshots with text boxes (read visually; NFLX chart/chain dated 4/30/2020, NFLX ≈ $419.85, chain prices from that date). Cross-references to the Austin workbook use `[WB p.N]` (see `austin-mentorship-q4-2022.md`).
Instructor: Henry Gambell (Sr. Managing Director of Options). Material date: July 2022 (examples from Apr–Jun 2020).

---

## 1. Thesis
- Progression: long call → call debit spread → ratio spread ("The Ultimate Spread," Henry's name; "high probability of success," easy to understand) → capped ratio = butterfly / unbalanced butterfly. [BF pp.3–8, 20–22]
- Core idea: sell more OTM options to finance the long option until the position opens for a **credit**; then cap the extra shorts so the trade has defined risk but *still* opens for a credit — "one of the most critical points I've found in getting a more consistent percentage of winning trades. Regardless of how small it is, start the trade with a credit." [BF pp.7, 23]
- Butterfly is best understood as two components: the **debit wing** (long vertical) and the **credit wing** (short vertical). Tune either to force a net credit. [BF pp.24–25]

## 2. Structure definition (exact)

### 2a. Building blocks (NFLX example, long 400 call $27.00, short 440 call $7.00) [BF pp.6–8]
| Structure | Legs | Net | Break-even |
|---|---|---|---|
| Call debit spread | +1 400C −1 440C | $20.00 debit | $420 |
| 1×2 ratio ("first degree") | +1 400C −2 440C | $13.00 debit | $413 |
| 1×3 ratio ("second degree") | +1 400C −3 440C | $6.00 debit | $406; at $410 profit $4; at $440 pin profit $34 |
| 1×4 ratio ("third degree") | +1 400C −4 440C | $1.00 credit | **never used** |
- Hard rule: **never more than 3 short contracts per 1 long** — beyond that "the trade is more like selling naked options." Stay with 1×2 and 1×3; they transition directly into butterflies. [BF p.8]

### 2b. Strike selection [BF pp.10, 13]
- Short strike = **Voodoo Line resistance** (the target). NFLX was between Firelines $334.06 and $497.32; expecting a rally to $497 → sell the **$500** calls. [BF p.10]
- Long strike: conservative = closer to the money so long exposure "kicks in pretty quick" (470C @ $9.00); aggressive = closer to the short strike, higher credit (490C @ $5.00). [BF pp.15–16]
- Wing width: conservative 30-wide (470/500), aggressive 10-wide (490/500). [BF p.17]

### 2c. Expiration ("Goldilocks" = ~50 DTE) [BF pp.11–13]
- Candidates on 4/30/2020: May 15 DTE, June 50 DTE, July 78 DTE. "78 strikes me as a bit too long … I find these take too long to pay off." Choose May or June. [BF p.11]
- **Do not trade these in a rising-IV series (the week a company reports earnings).** NFLX had just reported, so "the most immediate May series, July and even August should work"; June (50 DTE) is the one he actually picks. [BF p.11]
- Credit check per series: May $500C = $1.20 ("aggressive traders"); June $500C = $5.00 ("more respectable"; swing example). [BF p.12]
- Chosen: June, 50 DTE, sell 2 × $500C = **$10.00 credit**. [BF pp.13–14]

### 2d. Ratio spread versions (June 2020) [BF pp.15–17]
| Version | Legs | Net | On $500 pin at expiry |
|---|---|---|---|
| Conservative 1×2 | +1 470C ($9) −2 500C ($10) | $1.00 credit; "no downside risk" | +$31.00 |
| Aggressive 1×2 | +1 490C ($5) −2 500C ($10) | ~$5.00 credit (order ticket shows credit LMT, mid ≈2.20 / nat ≈3.41 on a later screen) | +$15.00 (490C worth $10 + $5 credit) |
- Aggression rule: new traders start 1×2; experienced 1×3. More shorts = more risk and more vega sensitivity. [BF p.13]
- Why traders don't use them: (1) **unlimited risk** above the short strike; (2) **margin** — ≥ $4,600 to hold the 1×2 (screenshot shows $4,590.63 margin req; $6,012.62 on another line), changing with price. [BF pp.18–19]

### 2e. Capping → butterflies [BF pp.20–22]
- 1×2 has 1 naked short; buy **1** long call above the body → 1/2/1 = standard butterfly (wings equidistant): 490/500/510.
- 1×3 has 2 naked shorts; buy **2** long calls above → 1/3/2 = **unbalanced butterfly**: 490/500/510.
- Cost of the new leg decides whether the trade still goes for a credit; adding it to the 490/500 1×2 flipped the trade to a **debit** (ticket: 490/500/510 fly ≈ $0.23 debit). [BF p.23]

### 2f. Forcing the credit (the adjustment menu) [BF pp.24–29]
Two levers, without changing contract counts:
1. **Narrow the debit wing** (pay less for the long): NFLX trades in $5 increments → buy 495C instead of 490C → **495/500/510** fly opens for a credit (~$0.38–0.40). Max loss at ≥510 = **$462**; max profit at 500 pin = **$5.38**. Higher theta (+0.84) → "quicker profits, small percentage gain." [BF pp.26, 28]
2. **Widen the credit wing** (take in more on the short vertical): keep 490/500, move the upper long to 515 → **490/500/515** opens for **$0.14** credit ("just barely … but it covers commissions … gives us no downside risk"). Max loss at ≥515 = **$486**; max profit at 500 pin = **$10.14 ($1,014)**. Lower theta (+0.66), smaller credit (~$0.25 on the risk-graph screen), "pays off much better on a pin." [BF pp.27, 29]
3. Older method: convert to unbalanced fly (extra short) so the sale pays for the wing — now superseded by the two-wing framing. [BF p.24]
- Same wing adjustments apply to the unbalanced fly (490/500/510 1/3/2 shown at −$0.65 credit), but "risk will accumulate quickly above the short strike, especially if you've widened the risk component." [BF p.30]
- Choosing between versions is "subjective … what you think the stock will do": want quick/small profit → higher-theta version (narrow debit wing); want the pin payout → wider credit wing. [BF p.28]

## 3. Entry rules
- Directional thesis from Voodoo Lines: enter when price is between two Firelines with room to the upper one; short strike at/just above the upper line. [BF p.10]
- Confirm the series is **not** in a rising-IV window; pick ~50 DTE (15 DTE only for aggressive). [BF pp.11–13]
- Check the credit available on the short strike in each series before choosing expiration. [BF p.12]
- Open for a net credit, however small — if the capped structure would be a debit, adjust a wing (§2f) rather than accept the debit. [BF pp.23–27]
- Workbook cross-reference (Henry's other fly entries): SPX EOD broken-wing flies initiated ~12:30 CT on quarter-end / witching days; 0DTE. [WB pp.18–20]

## 4. Exit rules / management
- **Not stated in this deck.** The slides end at structure selection; no target %, stop, or roll rule is given.
- Workbook cross-reference: Henry closed the Sep 30 2022 SPX BWB at settlement (each strike ITM, "breaking the wing was a critical piece"); closed the Oct 2022 witching iron fly + ratio spreads after one week for >150% on risk; general preference for 2:1 or 1:1 reward:risk, never worse than risking 3:1. [WB pp.18, 20, 22]
- Implicit from the structure: because the trade opens for a credit with the debit wing below the money, a full downside move loses nothing; the only loss zone is above the upper long (max loss $462 / $486 in the examples). [BF pp.26–27]

## 5. Position sizing & risk
- Deck gives risk per contract only: ratio spreads = unlimited risk + ~$4,600 margin; capped versions = $462–$486 max loss per contract in the NFLX examples. [BF pp.18, 26–27]
- Workbook: Henry's tiers 1–2% / 2.5% / 5% per trade; up to 60% of account deployed across strategies; unbalanced fly is his "least risky" signature strategy ("best for small accounts"). [WB pp.21–22]

## 6. Options structure preferences (summary)
- Hierarchy: 1×2 ratio → 1×3 ratio → 1/2/1 fly → 1/3/2 unbalanced fly; all built call-side here (put-side mirror not shown in this deck; SPX put flies appear in the workbook).
- Preferred DTE ≈ 50 (June from Apr 30); 15 DTE = aggressive; 78 DTE = too long. [BF p.11]
- Never in a rising-IV series. [BF p.11]
- Always net credit at open. [BF p.23]
- Short strike at Voodoo resistance; strike increments matter ($5 in NFLX) for wing tuning. [BF pp.10, 26]

## 7. Checklist (verbatim-derived)
1. Identify the two bounding Voodoo Lines; confirm room to the upper line. [p.10]
2. Sell the strike at the upper line. [p.10]
3. List expirations with DTE; drop anything containing earnings/rising IV; drop >~78 DTE; prefer ~50. [p.11]
4. Read the credit for the short strike in each remaining series. [p.12]
5. Choose 1×2 (new) or 1×3 (experienced). [p.13]
6. Choose long strike: conservative (further below, e.g. 30-wide) vs aggressive (10-wide). [pp.15–17]
7. Cap: buy 1 (for 1×2) or 2 (for 1×3) calls above the body. [pp.20–22]
8. If net is a debit: narrow the debit wing or widen the credit wing until net credit ≥ commissions. [pp.25–27]
9. Compare theta of the candidates; pick by objective (fast small gain vs pin payout). [pp.28–29]

## 8. Numbers & statistics quoted
- Henry: "10+ years of trading options." [BF p.5]
- All prices in §2 (NFLX 400C $27, 440C $7; 500C May $1.20 / June $5.00; 470C $9; 490C $5; credits $10, $1, ~$5, $0.38–0.40, $0.14, ~$0.25, −$0.65; max loss $462 / $486; max profit $5.38 / $10.14; margin ≥$4,600; theta 0.84 vs 0.66; DTE 15/50/78; Firelines $334.06 / $497.32; NFLX $419.85 on 4/30/2020, $415.94–417.15 on later screens). [BF pp.6–30]
- No win rate, no sample size, no P&L history for the structure is given.

## 9. Worked example
- NFLX, 4/30/2020, $419.85, bullish toward Fireline $497.32: June 19 2020 expiry (50 DTE). Path: sell 2×500C = $10 → (a) +470C @9 → 1×2 for $1 credit; (b) +490C @5 → 1×2 for ~$5 credit → cap with +510C → 490/500/510 fly for ~$0.23 debit → fix: 495/500/510 for ~$0.38 credit (max loss $462, max gain $5.38) **or** 490/500/515 for $0.14 credit (max loss $486, max gain $10.14) **or** 490/500/510 1/3/2 unbalanced for $0.65 credit. Outcome: not shown (educational build, no exit). [BF pp.10–30]
- Workbook flies (with outcomes): SPX 3610/3600/3595 put BWB @1.40, settled 3585.62, +$360 [WB p.18]; SPX 1/3/2 3905/3900/3895 put fly @−2.85 credit, risk $215, >150% in one week [WB p.20].

## 10. Where SpotGamma / ORATS / TrendSpider plug in (notes-writer)
- **ORATS**: the "rising-IV series" filter = compare IV term structure and earnings-date flags per expiry; the credit-per-series comparison ($1.20 vs $5.00) is a theta/DTE trade-off ORATS can rank; theta 0.84 vs 0.66 comparisons and max-loss/pin-profit tables can be generated programmatically for every wing combination on a given short strike.
- **SpotGamma**: the short strike sits at a technical target; cross-check against the Call Wall / high-gamma strikes as pin candidates for the 1/2/1 fly (SPX especially, where Henry runs 0DTE flies).
- **TrendSpider**: Voodoo Lines are proprietary; the nearest scan analog is "price between two long-horizon fib extension levels with ≥15% room to the upper level" plus a squeeze filter (Henry stacks flies on daily squeezes per [WB p.21]).

## 11. Testable hypotheses
1. **Credit-open rule**: for 1/2/1 call flies opened ~50 DTE with the short strike ≥10% OTM, the subset opened for a net credit has a higher win rate (P&L ≥ 0 at close/expiry) than the subset opened for a debit — Henry's "most critical point." [BF p.23]
2. **50-DTE Goldilocks**: same structure at 15 / 50 / 78 DTE; 50 DTE maximizes return-on-margin per calendar day vs. 78 (too slow) and 15 (too little credit). [BF p.11]
3. **Rising-IV penalty**: capped ratio spreads opened in the expiry containing earnings underperform those opened in the next expiry, controlling for DTE. [BF p.11]
4. **Wing choice by objective**: the narrow-debit-wing version (495/500/510) reaches +50% of max profit sooner (higher theta) but the wide-credit-wing version (490/500/515) has higher expected P&L conditional on a pin within ±1% of the short strike. [BF pp.28–29]
5. **Voodoo/fib short strike**: pin frequency within ±1% of the short strike is higher when the strike coincides with a long-horizon fib/Voodoo level than for a random strike at equal moneyness. [BF p.10]
6. **1×3 vs 1×2**: the 1/3/2 unbalanced fly has higher mean return but fatter left tail above the short strike than the 1/2/1 at equal credit — quantify the tail (loss beyond upper long). [BF pp.13, 30]
7. **Never > 3 shorts**: the 1×4 ratio's extra credit ($1.00 vs $6.00 debit) does not compensate for the added tail risk on a Kelly-adjusted basis. [BF p.8]

## 12. Contradictions with other Simpler material or textbooks
- Henry's "The Ultimate Spread" is a **naked** ratio spread; the workbook says his least-risky, signature trade is the unbalanced butterfly and that he "tries to stick with 2:1 or 1:1 … risking no more than 3:1" [WB p.22] — the uncapped versions here violate that until step 7 of the checklist.
- Workbook's "buy unbalanced butterfly = least risky (1 of 8)" [WB p.22] vs. this deck's warning that unbalanced-fly risk "will accumulate quickly above the short strike" [BF p.30]; least-risky is only true at open (credit) not at the tail.
- Bruce Marshall calls the butterfly "the duct tape of tools" for vehicles "that don't move much" [WB p.28]; Henry uses it as a directional target trade on a stock expected to rally ~19%. Same structure, opposite thesis (theta pin vs. directional).
- Sam Shames prefers butterflies "centered at key support or resistance" with "great risk to reward … not uncommon … >100%" [WB p.35] — consistent with Henry, but Sam does not require a credit open.
- Textbook (Natenberg/McMillan): a 1/2/1 fly opened for a credit with the debit wing below spot is by construction a bullish call backspread variant; "no downside risk" is correct only ignoring commissions and assignment on the short calls if ITM at expiry — assignment/early-exercise risk on the 2 short 500 calls is not discussed.
- The deck states the 470/500 1×2 "has no downside risk" [BF p.15] — true for the ratio at expiry, but the margin ($4,600) and unlimited upside risk make "conservative" a stretch; Henry concedes this ("Well, yes") [BF p.19].

## 13. Undisclosed / open questions
- No exit, target, stop, or adjustment-after-entry rules (what to do if NFLX rallies through 510/515 early; whether to roll the upper long).
- No historical stats (win rate, average credit, average days held) for any version.
- How Voodoo Lines are computed (proprietary; "Firelines" values given only as chart labels).
- Put-side application and index (SPX 0DTE) variant only in the workbook, not here.
- Whether "50 DTE" is a fixed rule or an artifact of the April 30 calendar; whether Henry uses monthlies only (chain shows weeklies available).
- Order tickets show prices drifting across slides (credit 0.38 → 0.40; 0.14 → 0.25; NFLX 419.85 → 415.94 → 417.15 → 415.27), so the examples were captured over multiple sessions; treat quoted credits as ±$0.15.
