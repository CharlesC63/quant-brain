# Evals — Kaufman, *Trading Systems and Methods* (5th ed.), part 1: Ch. 2, 7, 8, 9

Source notes: `domains/technical-systems/books/kaufman-tsam-part1-ch02-07-08-09.md`. Range: PDF 45–98, 299–328, 329–388, 389–446 (printed 25–78, 279–308, 309–368, 369–426). Citations `[p.PDF (printed)]`; printed = PDF − 20. Every question is answerable only from the book and carries the exact numbers.

---

## Ch. 2 — Basic Concepts and Calculations

**Q2.1** Kaufman gives a formula for sample error and three worked cases. What is the formula, and how many trades are needed to reduce the error to 5 %?
**A** `Sample error = 1/√N` where N is the number of items sampled. One item → 100 % error; four items → 50 %; **400 trades → 5 %**. Kaufman notes this "presents a dilemma for a very slow trend-following method that may only generate two or three trades each year," and the remedy is to apply the identical method across many markets and pool the trades. [p.48–49 (28–29)]

**Q2.2** How does Kaufman map kurtosis onto market state, and at what kurtosis value does he say a system's daily returns look overfitted?
**A** A **flatter, wider distribution — negative kurtosis — means prices are trending**; **clustering around the mean — positive kurtosis — means the market is rangebound**. Normal kurtosis is 3, so excess kurtosis `K_E = K − 3`. For system tests, "if the kurtosis is above **7 or 8**, then it begins to look as though the trading method is overfitted … Any high value of kurtosis should make you immediately suspicious." [p.62–63 (42–43)]

**Q2.3** Using 25 years of wheat, what four numbers does Kaufman use to show that the standard deviation fails on skewed price data?
**A** Average price **$3.62**, standard deviation **$1.16**; one standard deviation below the mean is **$2.46**, "a bin which has no data"; and 3.5 standard deviations above — which should contain 100 % of the data — is **$7.68**, "far below the actual high price." His conclusion: "using the standard deviation can fail on both ends of the distribution for highly skewed data, while the frequency distribution gives a very clear and useful picture." [p.63 (43)]

**Q2.4** What annualized volatilities does Kaufman report for the S&P from 1990 through 2010 computed from daily versus monthly returns, and by what percentage does the monthly figure understate risk?
**A** **18.6 %** from daily returns and **15.3 %** from monthly returns — "the risk based on monthly returns is **17.7 % lower**, but the annualized rate of return would be the same because it only uses the beginning and ending values." Monthly reporting works "to the advantage of the person publishing the performance" because the highest and lowest NAVs rarely fall on a month end. [p.73 (53)]

**Q2.5** Kaufman standardizes every result in the book to one risk level. What is it, and what is the exact arithmetic for deleveraging a strategy whose annualized volatility is 23.8 % on a $100,000 investment?
**A** A **12 % target volatility** ("a modest risk level, which can be as high as 18 % for some hedge funds"). To correct 23.8 % to 12 %, multiply the investment by **23.8/12.0 = 1.98**, i.e. hold the same position size against **$198,000** — or equivalently divide the position size by 1.98 and keep the investment the same. [p.72–73 (52–53)]

---

## Ch. 7 — Time-Based Trend Calculations

**Q7.1** Using ten years of General Electric prices and a 20-day rolling regression, what standard deviations of forecast error does Kaufman report at 1, 2, 3, 5 and 10 days ahead, and what rule does he draw from them?
**A** **1-day 1.137, 2-day 1.336, 3-day 1.519, 5-day 1.860, 10-day 2.672**. "This confirms the expectation that forecasting accuracy decreases with time and that confidence bands will get wider with time. For this reason, **any forecasts used in strategies will be 1-day ahead**." [p.302–303 (282–283)]

**Q7.2** In Kaufman's 1→15→1 test series, what is the lag of a 5-day simple moving average during a constant rise, what does the "equivalent" 20 % exponential smoothing achieve, and how many prices after the peak does each turn?
**A** The 5-day SMA "stabilizes and follows the price series with **constant lag of 1**, equal to the price change." The 20 % exponential "approaches the lag of 1 but **only gets as close as 0.95**." The **moving average changes direction three prices after the peak; the exponential changes direction four prices after** — "exponential smoothing never quite reaches a constant lag and changes direction one period after the moving average trendline." [p.318–319 (298–299)]

**Q7.3** What is the standard days-to-smoothing-constant conversion, what residual impact does it carry, and why does Kaufman say it does *not* give a true equivalent?
**A** Hutson's `c = 2/(n+1)`, which "can be shown to have a consistent residual impact of between **13 and 14 %**" (n = 5 → 13.17 %, 10 → 13.44 %, 15 → 13.49 %, 20 → 13.51 %). It is not a true equivalent because "it ignores the lag, which can be substantial" — since exponential smoothing never discards old data, "**a 10 % smoothing is slower than a 10-day moving average, and a 5 % smoothing is slower than a 20-day moving average**." The fully calculated equivalents (within 1 %) are 0.10 ↔ 20 days, 0.20 ↔ 10, 0.30 ↔ 6, 0.40 ↔ 4, 0.50 ↔ 3, 0.60 ↔ 2.25, 0.70 ↔ 1.75, 0.80 ↔ 1.40, 0.90 ↔ 1.15. [p.315–319 (295–299)]

**Q7.4** Kaufman gives the "average-off" (average-modified) method. State the formula, and say which well-known indicator in the book is updated by it.
**A** `AvgOff_t = [(n − 1) × AvgOff_{t−1} + p_t] / n`. "It is computationally convenient because you only need to keep the old average value rather than all the data … The substitution of the moving average value for the oldest data item tends to smooth the results even more than a simple moving average and dampens the end-off impact." Wilder's **RSI** is updated by exactly this method — "this method essentially subtracts an average value and adds the new value, if any (see 'Average-Off Method' in Chapter 7)." [p.307 (287); p.406 (386)]

**Q7.5** Write the Hull Moving Average calculation and its suggested period, defining each term.
**A** `WAVG1 = WAVG(close, p)`; `WAVG2 = WAVG(close, int(p/2))`; `HMA = WAVG(2 × WAVG2 − WAVG1, int(sqrt(p)))`, where `close` = weekly closing prices, `p` = the calculation period, `WAVG` = a linearly weighted average function, `int` = integer truncation, `sqrt` = square root. The suggested period is **p = 16 weeks**; the three averages use the original period, half the period and the square root of the period, "with the goal of shorting the period and reducing the lag." [p.326 (306)]

---

## Ch. 8 — Trend Systems

**Q8.1** State Chester Keltner's original channel exactly as Kaufman gives it — period, basis, band, and the trading rule — and Kaufman's one-sentence modernization.
**A** From Keltner's *How to Make Money in Commodities* (1960): "a **10-day** moving average using the average of the daily **high, low, and closing prices**, with a band on each side formed from the **10-day moving average of the high-low range** (similar to a 10-day average true range). A buy signal occurs on penetration of the upper band and a sell signal when the lower band is broken; **positions are always reversed**." Formally `AP_t = (H_t + L_t + C_t)/3`, `UB_t = MA_t + AP_t`, `LB_t = MA_t − AP_t`. Kaufman's modernization: "**These days we would tend to use true range, rather than the high-low range as a better representation of volatility.**" Keltner preferred it for "identification of minor rather than medium- or long-term trends." [p.341, 353 (321, 333)]

**Q8.2** What exactly does Kaufman say defines a Bollinger band, what empirical confidence level does he attach to two standard deviations, and how does Bollinger himself use the bands?
**A** "John Bollinger has popularized the combination of a **20-day moving average** with bands formed using **2 standard deviations** … **if it's not a 20-day average and 2 standard deviations, it's not a Bollinger band**." Because prices are not normally distributed, "the choice of two standard deviations equates to an **87 % confidence band** (if prices were normally distributed, two standard deviations would contain 95.4 % of the data)." Bollinger's own use "is usually **mean-reverting**, or counter to the price direction," confirmed with volume and market breadth; he also treats volatility as cyclic — very low volatility forecasts high volatility and vice versa. [p.343–344, 349 (323–324, 329)]

**Q8.3** Kaufman quotes a published rule that puts Bollinger bands inside a Keltner Channel. Name the three indicators, their exact parameters, and both entry conditions.
**A** Billy Williams' method (*Futures*, October 2010): (1) a **standard 20-day, 2-standard-deviation Bollinger band**; (2) a **20-day Keltner Channel**; (3) a **21-day Chaikin Oscillator**. Long: "the Bollinger bands constrict to inside the Keltner Channel while the Chaikin Oscillator is **below zero**," then "the Chaikin Oscillator crosses **above** the zero line." Short: the Bollinger bands constrict inside the Keltner Channel while the Chaikin Oscillator is **above zero**, then the Chaikin crosses **below** zero. [p.350 (330)]

**Q8.4** Give the complete performance profile Kaufman reports for a 40-day moving average on NASDAQ 100 futures over the ten years ending February 2011, and the four generalizations he draws from it.
**A** Total profit **$11,880**; **150 trades**; **52 winning trades = 34.7 %**; win/loss ratio **2.22**; average bars in winners **31.65** versus **6.64** in losers; **6** consecutive winners versus **10** consecutive losses. Generalized: "the percentage of profitable trades is low — often **less than 30 %**"; "the average winning trade must be significantly larger than the average losing trade; actually, given only 30 % profitable trades, the **ratio must be greater than 100:30**"; "the average winning trades are held much longer than losses"; and "there is a high frequency of losing trades; therefore, there are also long sequences of losing trades." Kaufman calls the category **conservation of capital**. [p.339 (319)]

**Q8.5** In the six-system comparison, what reliability (percentage of profitable trades) does Kaufman report for each method on the euro currency, and which two systems does he conclude are the best choices?
**A** "The moving average and momentum results showing the **lowest reliability at about 34 %** (results are almost identical) and the **breakout system at the top with just under 50 %**. The **slope and exponential smoothing are both about 43 %**." His conclusion: "of the sample of markets and methods, the **moving average and the n-day breakout** seem to be the best choices but with two completely different profiles. The moving average has many more trades and many losses, with a few large profits … The breakout system tends to be more reliable and has much larger profits per trade but does it by taking very large risk. The linear regression slope seems to be somewhere in between … **There is no best system, only trade-offs.**" [p.364, 369 (344, 349)]

---

## Ch. 9 — Momentum and Oscillators

**Q9.1** Wilder chose a 14-day RSI with 30 and 70 thresholds. What did Aan's distribution study find, and what does Kaufman recommend instead?
**A** Peter W. Aan (*Futures*, January 1985) found that "the average RSI top and bottom value consistently grouped near **72 and 32**, respectively. Therefore, **50 % of all RSI values fall between 72 and 32**, which can be interpreted as normally distributed, and equivalent to about **0.675 standard deviations**. This would suggest that the **70-30 levels proposed by Wilder are too close together** to act as selective overbought/oversold values, but should be moved farther apart. **The equivalent of 1.5 standard deviations is a comfortable trade-off** between frequency of trades and risk." If more frequent signals are wanted, shorten the period to 10 days and widen the zones to 80-20. [p.407–408 (387–388)]

**Q9.2** Describe the accidental computer test Kaufman reports on momentum extremes, what it showed, and the two conclusions he draws.
**A** A test was run to enter immediately on penetration of an extreme momentum boundary with a stop-loss at the close for protection. "The first results were thought to have outstanding profits and consistency until it was discovered that the computer had done exactly the opposite of what was intended — **it bought when the momentum crossed the upper bound and placed a close stop-loss below the entry**." Conclusions: "It did prove, for a good sampling of futures markets, that **high momentum periods continued for enough time to capture small but consistent profits**. It also showed that the **aggressive entry trading rule, anticipating an early reversal, would be a losing strategy**. One should never forget that **declining momentum does not mean that prices are falling**." [p.400 (380)]

**Q9.3** Using S&P momentum from 2005 to 2011, what specific band values does Kaufman give to demonstrate that momentum has no stable scale?
**A** For all of 2006 volatility was very low, so the 20-day momentum entry bands "would have been at about **±30**" and the 3-day bands "closer to **±15**." In 2007 volatility increased: "if buy entries were targeted as momentum values of **−30** then traders would have held a **120 point loss** as momentum dropped to **−150**." Widening to **±75** would still have held larger losses. "But then comes 2008, and **any countertrend entry, buying as prices fall, would have caused a complete loss of equity**." Even at **±100** for the 20-day and **±50** for the 3-day, volatility then declined and the bands had to be narrowed again. "**The problem with using momentum for timing is that the scale is unpredictable.**" [p.399 (379)]

**Q9.4** Give the three stochastic calculations exactly as Kaufman writes them for a 5-day period, and state what he says about the raw %K.
**A** Raw `%K_t = 100 × (C_t − L_t(5)) / R_t(5)`, where `C_t` = today's close, `L_t(5)` = the low of the last 5 days, and `R_t(5)` = the range of the last 5 days (highest high minus lowest low) as of today. `%D` ("%K-slow") `= (%K_t + %K_{t−1} + %K_{t−2})/3`. `%D-slow = (%D_t + %D_{t−1} + %D_{t−2})/3` — each is a **3-day simple average** of the prior series. Of the fastest calculation: "**the fastest calculation, %K, is not often used due to its instability**," and by footnote convention "any use of %K in this text also refers to %K-slow unless specifically stated." [p.412, 414 (392, 394)]

**Q9.5** State Kaufman's Strength Oscillator — the indicator meant to distinguish trending from sideways markets — and explain the mechanism he gives for it.
**A** `Strength Oscillator_t = Average(Close_t − Close_{t−1}, n) / Average(High_t − Low_t, n)`. Mechanism: "As the trend increases, the average change in closing prices becomes larger relative to the high-low range for the day. During an unusual period, when the market gaps open, it would be possible for the differences in the closing prices to become larger than the daily range. **In a sideways market, both the change in the closes and daily range will get smaller, but the net price change over period n should be close to zero.**" It can be smoothed by using two- or three-day price changes and the high-low range over the same number of days. It rests on the premise that "the trend component is stronger when price is further from fair value, and the noise (sideways movement) is greater when price is near value." [p.428 (408)]
