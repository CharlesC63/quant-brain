# Van Der Post, *Next-Gen Algorithmic Trading* — evals
Source: `/tmp/books/next-gen-algo/pages.txt` · notes: `domains/strategy-design/books/vanderpost-next-gen-algorithmic-trading.md` · questions cover only content not already in the tier-1/tier-2 KB (tooling inventory, execution-order terminology, named models, and the book's own errors). [p.N] = PDF page index.

1. **Q:** In the QuantConnect platform comparison, what three programming languages does the book say the Lean Algorithm Framework supports?
   **A:** C#, Python, and F#.
   [p.180]

2. **Q:** What is the name of the scripting language TradeStation offers, and what audience does the book say it targets?
   **A:** EasyLanguage, designed for traders "without a deep background in coding."
   [p.180]

3. **Q:** Which Python library does the book name for calculating logarithmic returns from a NumPy array of daily closing prices, using `np.log(stock_prices[1:] / stock_prices[:-1])`?
   **A:** NumPy.
   [p.73–74]

4. **Q:** What does the book say Anaconda bundles, in terms of the number of scientific/analytical Python/R libraries?
   **A:** "over 1,500 scientific and analytical Python/R libraries."
   [p.76]

5. **Q:** Name the four institutional execution-order-duration or order-type abbreviations the book defines together in its "Understanding the Spectrum of Order Types" section (beyond market/limit/stop-loss/take-profit/iceberg/pegged).
   **A:** GTC (Good Till Canceled), GTD (Good Till Date), FOK (Fill or Kill) — and, in the same family, conditional/algorithmic orders.
   [p.211–212]

6. **Q:** What does the book call the execution system that "intelligently navigat[es] the complex labyrinth of multiple trading venues to find the best possible execution," analyzing price, liquidity, and transaction costs across exchanges and dark pools?
   **A:** Smart Order Routing (SOR).
   [p.213]

7. **Q:** What flat risk-reward ratio does the book state as "a common practice" to aim for in algorithmic trading risk management?
   **A:** A minimum of 2:1 (potential profit at least double the potential loss).
   [p.245]

8. **Q:** Which model does the book name for blending an investor's subjective market views with market-implied equilibrium returns, as an improvement on Mean-Variance Optimization's sensitivity to input error?
   **A:** The Black-Litterman model.
   [p.229]

9. **Q:** What three components does the book's Brinson Model decompose portfolio performance into?
   **A:** Allocation effect, selection effect, and interaction effect.
   [p.240]

10. **Q:** In the book's own `calculate_sharpe_ratio` code example, what value is used for `risk_free_rate`, and what is the error in how it is applied?
    **A:** `risk_free_rate=0.02` (i.e., 2%, an annual figure), but the code subtracts it directly from the daily returns series before annualizing — it is never divided down to a daily rate first, which distorts the resulting ratio.
    [p.238]
