# =====================================================================
# Operative Mean Detector v1  (upper / overlay study)
# =====================================================================
# Detects which moving average is currently acting as the "operative
# mean" of the trend - the line price is riding - and names the regime:
#   POWER    (fast MA, default 8 EMA)  - very strong trend rides the fast
#   TREND    (mid MA, default 21 EMA)  - normal uptrend, the default mean
#   POSITION (slow MA, default 50 SMA) - slower / position-grade trend
#   NO MEAN  (below the slow MA)       - downtrend / broken; no long mean
#
# Design notes (see Operative_Mean_Research_and_Design_Plan.md):
#   - The operative mean is a READOUT of trend velocity, not a support
#     level that "holds" (Grimes: no MA length is special; bounces are
#     generic mean reversion). Use it to: choose the trailing stop (exit
#     on first CLOSE below the operative mean, per Qullamaggie), locate
#     the pullback entry zone (band around the mean), and measure
#     extension (ATRs above the mean).
#   - POWER trigger is IBD Power-Trend style: powerBars consecutive bars
#     with the LOW above the mid MA, plus quality filters (stacked MAs,
#     % closes above fast MA, rising mid MA).
#   - Hysteresis: demotions are fast (risk events, act immediately);
#     promotions require confirmBars of continuous qualification and
#     must step through states (no jumping straight to POWER).
#
# TIMEFRAMES (see Operative_Mean_Timeframes_Addendum.md):
#   WEEKLY  : works; trend persistence is strongest at multi-week
#             horizons. Suggested: powerBars 6, pctLookback 13,
#             confirmBars 2.
#   DAILY   : native home of the 8/21/50 ladder (defaults).
#   4H/2H/1H: usable, noisier; use RTH-only charts; suggested
#             demoteBufferATR 0.75.
#   30/15MIN: ladder becomes the 9/20 EMA day-trading convention but is
#             subordinate to VWAP; RTH-only chart mandatory (overnight
#             gaps distort EMAs and ATR).
#   <15MIN  : prefer VWAP / anchored VWAP as the operative mean (use the
#             VWAP Sigma Bands study); EMAs are secondary there.
# All lookbacks count CHART BARS of the current timeframe (gotcha #3).
# =====================================================================

declare upper;

input fastLength = 8;
input fastType = AverageType.EXPONENTIAL;
input midLength = 21;
input midType = AverageType.EXPONENTIAL;
input slowLength = 50;
input slowType = AverageType.SIMPLE;
input powerBars = 10;
input pctLookback = 21;
input pctAbovePower = 0.85;
input touchBandATR = 0.25;
input entryBandATR = 0.50;
input demoteBufferATR = 0.50;
input confirmBars = 3;
input atrLength = 14;
input slopeLookback = 3;
input showGhostMAs = yes;
input showEntryBand = yes;
input showStats = yes;
input showBubbles = no;
input alertsOn = yes;

def na = Double.NaN;
def barOK = !IsNaN(close);

DefineGlobalColor("Power", CreateColor(255, 80, 255));
DefineGlobalColor("Trend", CreateColor(245, 215, 70));
DefineGlobalColor("Position", CreateColor(170, 170, 170));
DefineGlobalColor("NoMean", CreateColor(230, 70, 70));
DefineGlobalColor("Good", CreateColor(0, 200, 120));
DefineGlobalColor("Ghost", CreateColor(90, 90, 90));

# ---------- candidate means & volatility ----------
def fastMA = MovingAverage(fastType, close, fastLength);
def midMA = MovingAverage(midType, close, midLength);
def slowMA = MovingAverage(slowType, close, slowLength);
def atrVal = MovingAverage(AverageType.WILDERS, TrueRange(high, close, low), atrLength);

# ---------- warm-up guard (unseeded windows lie early - gotcha #4/#8) ----------
def barCount = CompoundValue(1, barCount[1] + 1, 1);
def warmBars = Max(slowLength, Max(pctLookback, atrLength)) + 5;
def ready = barCount >= warmBars and !IsNaN(slowMA) and !IsNaN(atrVal);

# ---------- respect metrics ----------
def aboveFast = if close > fastMA then 1 else 0;
def aboveMid = if close > midMA then 1 else 0;
def aboveSlow = if close > slowMA then 1 else 0;
def pctFast = Sum(aboveFast, pctLookback) / pctLookback;
def pctMid = Sum(aboveMid, pctLookback) / pctLookback;
def pctSlow = Sum(aboveSlow, pctLookback) / pctLookback;

def stacked = fastMA > midMA and midMA > slowMA;
def midUp = midMA > midMA[slopeLookback];
def slowUp = slowMA > slowMA[slopeLookback];

# IBD power-trend style count: consecutive bars with LOW above the mid MA
def consecPower = CompoundValue(1,
    if !barOK then consecPower[1]
    else if low > midMA then consecPower[1] + 1
    else 0,
    0);

# touches (price came into the MA +/- band)
def touchFast = barOK and low <= fastMA + touchBandATR * atrVal and high >= fastMA - touchBandATR * atrVal;
def touchMid = barOK and low <= midMA + touchBandATR * atrVal and high >= midMA - touchBandATR * atrVal;
def barsSinceFastTouch = CompoundValue(1, if touchFast then 0 else barsSinceFastTouch[1] + 1, 0);
def barsSinceMidTouch = CompoundValue(1, if touchMid then 0 else barsSinceMidTouch[1] + 1, 0);

# touch-and-hold scoreboard for the fast MA (held = close back above within 2 bars)
def fastTouchEvent = touchFast and close[1] > fastMA[1];
def fastTouchHeld = fastTouchEvent[2] and (close[2] >= fastMA[2] or close[1] >= fastMA[1] or close >= fastMA);
def fastTouches = Sum(if fastTouchEvent[2] then 1 else 0, pctLookback);
def fastHolds = Sum(if fastTouchHeld then 1 else 0, pctLookback);

# ---------- state machine conditions ----------
def fastBreak = close < fastMA - demoteBufferATR * atrVal;
def midBreak = close < midMA - demoteBufferATR * atrVal;
def slowBreak = close < slowMA - demoteBufferATR * atrVal;
def demoteFromPower = (fastBreak and fastBreak[1]) or close < midMA;
def demoteFromTrend = (midBreak and midBreak[1]) or (close < midMA and close[1] < midMA[1] and !midUp);
def demoteToNone = slowBreak and slowBreak[1];

def qualifyPower = ready and consecPower >= powerBars and pctFast >= pctAbovePower and stacked and midUp;
def qualifyTrend = ready and close > midMA and close[1] > midMA[1] and midUp;
def qualifyPosition = ready and close > slowMA and close[1] > slowMA[1] and slowUp;

def powerRun = CompoundValue(1, if qualifyPower then powerRun[1] + 1 else 0, 0);
def trendRun = CompoundValue(1, if qualifyTrend then trendRun[1] + 1 else 0, 0);
def posRun = CompoundValue(1, if qualifyPosition then posRun[1] + 1 else 0, 0);

# ---------- state machine: 3=POWER 2=TREND 1=POSITION 0=NO MEAN ----------
# demotions immediate (can skip down); promotions need dwell, step-wise only
def meanState = CompoundValue(1,
    if !barOK or !ready then meanState[1]
    else if meanState[1] == 3 then
        (if demoteToNone then 0
         else if demoteFromTrend then 1
         else if demoteFromPower then 2
         else 3)
    else if meanState[1] == 2 then
        (if demoteToNone then 0
         else if demoteFromTrend then 1
         else if powerRun >= confirmBars then 3
         else 2)
    else if meanState[1] == 1 then
        (if demoteToNone then 0
         else if trendRun >= confirmBars then 2
         else 1)
    else
        (if posRun >= confirmBars then 1 else 0),
    0);

def stateRun = CompoundValue(1, if meanState == meanState[1] then stateRun[1] + 1 else 1, 1);

# ---------- operative mean, extension, entry band ----------
def opMean = if meanState == 3 then fastMA else if meanState == 2 then midMA else slowMA;
def extATR = if atrVal > 0 then (close - opMean) / atrVal else 0;
def bandUp = opMean + entryBandATR * atrVal;
def bandDn = opMean - entryBandATR * atrVal;

# ---------- plots ----------
plot OperativeMean = if barOK and ready then opMean else na;
OperativeMean.SetLineWeight(3);
OperativeMean.AssignValueColor(
    if meanState == 3 then GlobalColor("Power")
    else if meanState == 2 then GlobalColor("Trend")
    else if meanState == 1 then GlobalColor("Position")
    else GlobalColor("NoMean"));

plot GhostFast = if barOK and showGhostMAs then fastMA else na;
GhostFast.SetDefaultColor(GlobalColor("Ghost")); GhostFast.SetStyle(Curve.SHORT_DASH); GhostFast.HideBubble();
plot GhostMid = if barOK and showGhostMAs then midMA else na;
GhostMid.SetDefaultColor(GlobalColor("Ghost")); GhostMid.SetStyle(Curve.SHORT_DASH); GhostMid.HideBubble();
plot GhostSlow = if barOK and showGhostMAs then slowMA else na;
GhostSlow.SetDefaultColor(GlobalColor("Ghost")); GhostSlow.SetStyle(Curve.SHORT_DASH); GhostSlow.HideBubble();

AddCloud(if showEntryBand and barOK and ready and meanState > 0 then bandUp else na,
         if showEntryBand and barOK and ready and meanState > 0 then bandDn else na,
         CreateColor(45, 55, 65), CreateColor(45, 55, 65));

# ---------- labels ----------
AddLabel(barOK and ready,
    if meanState == 3 then "MEAN: FAST EMA - POWER (" + stateRun + " bars)"
    else if meanState == 2 then "MEAN: MID EMA - TREND (" + stateRun + " bars)"
    else if meanState == 1 then "MEAN: SLOW MA - POSITION (" + stateRun + " bars)"
    else "NO MEAN - below slow MA (" + stateRun + " bars)",
    if meanState == 3 then GlobalColor("Power")
    else if meanState == 2 then GlobalColor("Trend")
    else if meanState == 1 then GlobalColor("Position")
    else GlobalColor("NoMean"));

AddLabel(barOK and ready and meanState > 0,
    "Ext " + (if extATR >= 0 then "+" else "") + AsText(extATR, NumberFormat.TWO_DECIMAL_PLACES) + " ATR" +
    (if extATR >= 2.5 then " EXTENDED - poor entry" else if extATR <= 0.5 then " AT MEAN - entry zone" else ""),
    if extATR >= 2.5 then GlobalColor("NoMean")
    else if extATR <= 0.5 then GlobalColor("Good")
    else Color.LIGHT_GRAY);

AddLabel(showStats and barOK and ready,
    "Above F/M/S: " + AsText(pctFast * 100, NumberFormat.TWO_DECIMAL_PLACES) + "% / " +
    AsText(pctMid * 100, NumberFormat.TWO_DECIMAL_PLACES) + "% / " +
    AsText(pctSlow * 100, NumberFormat.TWO_DECIMAL_PLACES) + "%",
    Color.GRAY);

AddLabel(showStats and barOK and ready, "Mid MA last touch " + barsSinceMidTouch + " bars ago", Color.GRAY);

AddLabel(showStats and barOK and ready and fastTouches > 0,
    "Fast MA touches held " + fastHolds + "/" + fastTouches,
    if fastHolds * 2 >= fastTouches then GlobalColor("Good") else GlobalColor("NoMean"));

AddLabel(!ready, "WARM-UP: needs " + warmBars + "+ bars of history - regime unreliable", Color.RED);

AddLabel(GetAggregationPeriod() < AggregationPeriod.DAY,
    "Intraday: use an RTH-only chart (overnight gaps distort EMA/ATR)", Color.GRAY);
AddLabel(GetAggregationPeriod() < AggregationPeriod.FIFTEEN_MIN,
    "Sub-15min: prefer VWAP / anchored VWAP as the operative mean", Color.ORANGE);

# ---------- state-change bubbles ----------
AddChartBubble(showBubbles and barOK and ready and meanState != meanState[1], opMean,
    if meanState == 3 then "POWER" else if meanState == 2 then "TREND" else if meanState == 1 then "POSN" else "NONE",
    if meanState == 3 then GlobalColor("Power")
    else if meanState == 2 then GlobalColor("Trend")
    else if meanState == 1 then GlobalColor("Position")
    else GlobalColor("NoMean"),
    meanState > meanState[1]);

# ---------- alerts ----------
def promoted = ready and meanState > meanState[1];
def demoted = ready and meanState < meanState[1];
def opTouch = barOK and ready and meanState > 0 and low <= opMean + touchBandATR * atrVal;
def barsSinceOpTouch = CompoundValue(1, if opTouch then 0 else barsSinceOpTouch[1] + 1, 0);
def opCloseBreak = ready and meanState > 0 and close < opMean and close[1] >= opMean[1];

Alert(alertsOn and promoted, "Operative mean promoted - trend accelerating", Alert.BAR, Sound.Chimes);
Alert(alertsOn and demoted, "Operative mean demoted - trend decelerating", Alert.BAR, Sound.Bell);
Alert(alertsOn and opTouch and barsSinceOpTouch[1] >= 10, "First touch of operative mean after 10+ bars", Alert.BAR, Sound.Ding);
Alert(alertsOn and opCloseBreak, "First CLOSE below operative mean - trail exit signal", Alert.BAR, Sound.Ring);
