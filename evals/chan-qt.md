# Evals — Chan, *Quantitative Trading* (2nd ed., 2021)
Notes: `domains/strategy-design/books/chan-quantitative-trading.md` · source `/tmp/books/chanqt/pages.txt` · written 2026-08-27

> **Scope limit.** The source file contains only the front matter (PDF pp. 1–27). All questions below are answerable from the contents pages, the two prefaces, and the acknowledgments. Chapter-body evals (5 per chapter, Ch. 1–8) are PENDING a genuine copy — see the placeholder block at the end. Do not add chapter questions from memory.

## Answerable now (front matter)

1. **Q:** What does Chan say is the key to applying AI/ML successfully to finance, and what is his reason?
   **A:** Focus on *metalabeling* — predicting the probability of profit of your own simple trading strategy — not on predicting the market directly. Your own track record is private, whereas millions watch the same public market, so competition and arbitrage make its signal-to-noise ratio very low. [p.18 (xii)]

2. **Q:** According to the 2nd-edition preface, what are the two causes of alpha decay, and which author does he quote on adapting strategies?
   **A:** Competition (too many people trading the same strategy) and, "equally often," regime shift caused by market-structure or macroeconomic changes. He quotes Andrew Lo (2019, *Adaptive Markets*): "Adapt and evolve your strategies, or watch them die." [p.18 (xii)]

3. **Q:** How does Chan characterise the decision to abandon a strategy during a prolonged drawdown?
   **A:** As "the most agonizing decision a quantitative trader needs to make" and "ultimately a discretionary decision" — you judge from market knowledge whether there is a fundamental reason the strategy stopped working. He builds that knowledge with an hour a day on his Twitter feed. [p.19 (xiii)]

4. **Q:** Name the two mathematical additions to Chapter 3 in the 2nd edition.
   **A:** (1) "A mathematically rigorous way to decide how much backtest data and how long a paper trading period is needed"; (2) a referenced technique "that determines how data snooping will affect your live Sharpe ratio." [p.19 (xiii)]

5. **Q:** What novel technique does the revised Example 7.1 present, who demonstrated it, and what does it do?
   **A:** Conditional Parameter Optimization (CPO), demonstrated by Sergei Belov and Radu Ciobanu of PredictNow.ai; it uses machine learning to optimize a strategy's trading parameters based on market regimes. [p.20 (xiv); p.27 (xxi)]

6. **Q:** What did Chan change his mind about regarding loss aversion in Chapter 6, and what does he attribute the change to?
   **A:** He now argues that loss aversion is *not* a behavioral bias (the opposite of his earlier view), attributing this to "a profound mathematical insight that threatens to upend the economics profession." (The insight itself is not named in the front matter.) [p.20 (xiv)]

7. **Q:** Are options strategies covered in this book? Where does Chan send the reader for options backtesting?
   **A:** No — "I did not include options because those are quite complicated to backtest for someone new to algorithmic trading." He refers readers to Chan (2017), *Machine Trading*. [p.24 (xviii)]

8. **Q:** What share of equity trading volume does the preface attribute to quantitative/algorithmic trading, and on what source?
   **A:** "Over 80 percent," citing *The Economist* (October 5, 2019, "March of the Machines"). [p.21 (xv); p.25 (xix)]

9. **Q:** What is Chan's argument for becoming a $100,000 trader before a $100 million one, and which two managers does he cite as having started with their own money?
   **A:** It is "much more logical and sensible" to be profitable at small scale first; independent trading forces focus on simple profitable strategies, cheap order-entry infrastructure, and risk management (personal bankruptcy is possible). He cites Edward Thorp (Princeton-Newport Partners) and Jim Simons (Renaissance Technologies). [p.21–22 (xv–xvi)]

10. **Q:** List the printed page numbers of the eight sections of Chapter 7, "Special Topics."
    **A:** Mean-Reverting versus Momentum Strategies 134; Regime Change and Conditional Parameter Optimization 137; Stationarity and Cointegration 147; Factor Models 160; What Is Your Exit Strategy? 169; Seasonal Trading Strategies 174; High-Frequency Trading Strategies 186; Is it Better to Have a High-Leverage versus a High-Beta Portfolio? 188. [p.15 (ix)]

11. **Q:** What does the Chapter 6 appendix derive, and under what distributional assumption?
    **A:** "A Simple Derivation of the Kelly Formula when Return Distribution Is Gaussian" (printed p. 131). [p.15 (ix)]

12. **Q:** In what order does the book present the steps of setting up a quant trading business?
    **A:** Find a viable strategy (Ch. 2) → backtest it (Ch. 3) → set up business and technology infrastructure (Ch. 4) → build an automated execution system (Ch. 5) → manage money and risk (Ch. 6) → advanced concepts (Ch. 7) → conclusions on niche and growth (Ch. 8). [p.24 (xviii)]

13. **Q:** Which seven "pitfall" questions does Chapter 2 pose about a plausible strategy (from the contents)?
    **A:** How does it compare with a benchmark and how consistent are its returns; how deep and long is the drawdown; how will transaction costs affect it; does the data suffer from survivorship bias; how did performance change over the years; does it suffer from data-snooping bias; does it "fly under the radar" of institutional money managers. [p.13–14 (vii–viii)]

14. **Q:** What claim does the 2nd-edition preface make about the strategies from the 1st edition, and what evidence does it cite?
    **A:** That "many still work after all these years"; evidence is that the author and colleagues traded some live since 2009 and ran "true out-of-sample backtests" on others. No figures are given. [p.17–18 (xi–xii)]

15. **Q:** Which three languages carry code for every example in the 2nd edition, and which is the author's favorite?
    **A:** MATLAB, Python, and R; MATLAB is his favorite ("costs about as much as Microsoft Office"; Python and R are free). [p.19 (xiii); p.23 (xvii)]

## Source-integrity eval (for anyone re-running the distillation)

16. **Q:** How can you tell within one minute whether a copy of this book is the defective spam PDF?
    **A:** The defective copy has 220 pages, `pdfinfo` Creator "LibreOffice Writer 7.6.4.1" / Author "Benjamin Russell" / created 2024-12-17, opens with "Turn Your Study Notes Into Cash" and "Similar Ebooks" pages, and from PDF p. 28 on the pages render blank while the text layer is English/Hungarian word salad with zero hits for "Sharpe", "Kelly", or "backtest". A genuine copy has body text beginning at printed p. 1 (PDF p. ≈ 27–28). [p.1–4; p.28–220]

## PENDING — chapter-body evals (write only from a genuine copy)

| Chapter | Slots | Topics the questions must cover (from §3 of the notes) |
|---|---|---|
| Ch. 1 | 0/5 | business case; Covid-19 episode |
| Ch. 2 | 0/5 | Sharpe threshold; drawdown depth/duration; capital → strategy fit; snooping; institutional radar |
| Ch. 3 | 0/5 | performance measures and annualization; backtest-length and paper-trading-duration rule; snooping → live Sharpe; data adjustment; high/low caution |
| Ch. 4 | 0/5 | broker criteria; infrastructure |
| Ch. 5 | 0/5 | semi- vs fully automated; paper trading; divergence causes |
| Ch. 6 | 0/5 | Kelly leverage formula (exact symbols); growth rate; fraction of Kelly; drawdown control; loss aversion argument |
| Ch. 7 | 0/5 | MR vs momentum diagnostic; CPO; stationarity/cointegration tests; exits; seasonality OOS; HFT feasibility; leverage vs beta |
| Ch. 8 | 0/5 | next steps |
