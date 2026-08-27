# =====================================================================
# OptionsUltra v10.2 Regime Detector  (lower study)
# Fix for the false "CRISIS" reading. Built for SWING trading.
# =====================================================================
# v10.2 (2026-07-07) - patches from the full-suite audit:
#   - KAMA properly seeded via CompoundValue. The old line used
#     "if IsNaN(kama[1]) then spy ..." but unseeded recursive defs init
#     to 0 (not NaN), so the branch never fired: KAMA started near 0 and
#     the first ~30-50 daily bars of trend/regime history were wrong.
#   - VIX percentile warm-up guard: red warning until the chart has 252+
#     bars. Below 169/227 bars the Elevated/Crisis percentile gates are
#     mathematically unreachable (missing history counts as rank 0).
#   - Daily-chart guard is now == DAY (was >= DAY, which passed weekly/
#     monthly charts where the windows would be 200 WEEKS etc.).
# =====================================================================
# WHAT WAS WRONG IN v10 (found by live test: it printed CRISIS while VIX
# was ~18 and the curve was in contango - a clear false positive):
#
#  CAUSE 1 - pure percentile over-fires in calm regimes. When VIX has
#    been at multi-year lows, a benign VIX of 18 still ranks in the top
#    decile of its trailing 252-day range, so a percentile-only gate
#    reads "elevated/crisis" even though 18 is absolutely calm. FIX:
#    every vol gate now needs the percentile AND an ABSOLUTE VIX floor.
#    Crisis now requires real backwardation (VIX/VIX3M>1.05) OR VIX>=27
#    with a top-decile rank. VIX 18 + contango => NOT crisis.
#
#  CAUSE 2 - lookback windows count CHART BARS, not days. Pinning the
#    VALUES to daily aggregation (v10) did NOT fix this: Average(spy,200)
#    on a 30-min chart still averages 200 thirty-min bars (~15 days), and
#    the 252-"day" VIX percentile spans ~19 days. So the trend axis and
#    percentile are wrong on intraday charts. FIX: this study must run on
#    a DAILY chart; it now shows a red warning if it isn't. The absolute
#    VIX floors and the VIX/VIX3M ratio are timeframe-independent, so the
#    vol read is robust either way, but TREND needs daily bars.
#
#  Also: crisis label is now DIAGNOSTIC (shows which condition fired), and
#  credit (HYG/LQD) is informational only - it no longer triggers crisis.
# =====================================================================

declare lower;

input aggPeriod = AggregationPeriod.DAY;
input spySymbol = "SPY";
input vixSymbol = "VIX";
input vix3mSymbol = "VIX3M";
input hygSymbol = "HYG";
input lqdSymbol = "LQD";

input maLength = 200;
input kamaLength = 10;
input kamaFast = 2;
input kamaSlow = 30;
input kamaSlopeLookback = 5;
input slopeBandPct = 0.20;
input erTrendThreshold = 0.30;

input vixPercentileLength = 252;
input volEnterPct = 0.67;
input volExitPct = 0.50;
input crisisPct = 0.90;
input backwardationRatio = 1.05;
# absolute VIX floors (combine with percentile so calm VIX can't read hot)
input vixElevatedFloor = 19.0;
input vixCrisisFloor = 27.0;

input confirmBars = 3;
input rvLength = 21;
input showLabels = yes;

def na = Double.NaN;
def eps = 0.0000001;

# chart-timeframe guard: windows are only correct on daily-or-higher bars
def isDailyChart = GetAggregationPeriod() == AggregationPeriod.DAY;

# =====================================================================
# DAILY-PINNED DATA (NaN forward-filled)
# =====================================================================
def spyRaw = close(spySymbol, period = aggPeriod);
def spy = CompoundValue(1, if IsNaN(spyRaw) then spy[1] else spyRaw, spyRaw);
def vixRaw = close(vixSymbol, period = aggPeriod);
def vix = CompoundValue(1, if IsNaN(vixRaw) then vix[1] else vixRaw, vixRaw);
def vix3mRaw = close(vix3mSymbol, period = aggPeriod);
def vix3m = CompoundValue(1, if IsNaN(vix3mRaw) then vix3m[1] else vix3mRaw, vix3mRaw);
def hygRaw = close(hygSymbol, period = aggPeriod);
def hyg = CompoundValue(1, if IsNaN(hygRaw) then hyg[1] else hygRaw, hygRaw);
def lqdRaw = close(lqdSymbol, period = aggPeriod);
def lqd = CompoundValue(1, if IsNaN(lqdRaw) then lqd[1] else lqdRaw, lqdRaw);

def dataOK = !IsNaN(spy) and !IsNaN(vix);

# =====================================================================
# TREND AXIS
# =====================================================================
def ma200 = Average(spy, maLength);

def erNum = AbsValue(spy - spy[kamaLength]);
def erDen = fold i = 1 to kamaLength + 1 with s = 0
    do s + AbsValue(GetValue(spy, i - 1) - GetValue(spy, i));
def er = if erDen > eps then erNum / erDen else 0;

def fastSC = 2.0 / (kamaFast + 1);
def slowSC = 2.0 / (kamaSlow + 1);
def sc = Power(er * (fastSC - slowSC) + slowSC, 2);
def kama = CompoundValue(1, kama[1] + sc * (spy - kama[1]), spy);
def kamaSlopePct = if kama[kamaSlopeLookback] > eps
    then (kama - kama[kamaSlopeLookback]) / kama[kamaSlopeLookback] * 100 else 0;

def trending = er >= erTrendThreshold;
def dirUp = spy > ma200 and kamaSlopePct > slopeBandPct;
def dirDown = spy < ma200 and kamaSlopePct < -slopeBandPct;
def trend = if !trending then 0 else if dirUp then 1 else if dirDown then -1 else 0;

# =====================================================================
# VOL AXIS: adaptive percentile AND absolute floor (with hysteresis)
# =====================================================================
def vixRankCount = fold r = 1 to vixPercentileLength + 1 with cc = 0
    do cc + (if GetValue(vix, r) <= vix then 1 else 0);
def vixPctile = vixRankCount / vixPercentileLength;
def chartBars = CompoundValue(1, chartBars[1] + 1, 1);
def pctileReady = chartBars > vixPercentileLength;

def elevTrigger = vixPctile > volEnterPct and vix >= vixElevatedFloor;
def elevHold = vixPctile > volExitPct and vix >= vixElevatedFloor - 2;
def volElevated = CompoundValue(1,
    if IsNaN(volElevated[1]) then (if elevTrigger then 1 else 0)
    else if volElevated[1] == 1 then (if elevHold then 1 else 0)
    else (if elevTrigger then 1 else 0),
    0);

# =====================================================================
# TERM STRUCTURE + CREDIT + VRP
# =====================================================================
def ivts = if vix3m > eps then vix / vix3m else Double.NaN;   # NaN if no VIX3M data
def backwardation = !IsNaN(ivts) and ivts > backwardationRatio;

def hygLqd = if lqd > eps then hyg / lqd else 0;
def creditMA = Average(hygLqd, 50);
def creditRiskOff = hygLqd < creditMA;

def logRet = if spy[1] > eps then Log(spy / spy[1]) else 0;
def sumSq = fold q = 0 to rvLength with s2 = 0 do s2 + Power(GetValue(logRet, q), 2);
def realizedVol = Sqrt(sumSq / rvLength) * Sqrt(252) * 100;
def vrp = vix - realizedVol;

# crisis: real backwardation, OR absolute high VIX at a top-decile rank
def crisisByBackwardation = backwardation;
def crisisByVix = vix >= vixCrisisFloor and vixPctile >= crisisPct;
def crisis = crisisByBackwardation or crisisByVix;

# =====================================================================
# RAW REGIME (Trend x Vol) -> 5 states
#   1 Bull-Quiet  2 Neutral  3 Bull-Volatile  4 Bear  5 Crisis
# =====================================================================
def rawRegime =
    if !dataOK then 2
    else if crisis then 5
    else if trend > 0 and volElevated then 3
    else if trend > 0 then 1
    else if trend < 0 then 4
    else 2;

def rawRun = CompoundValue(1, if rawRegime == rawRegime[1] then rawRun[1] + 1 else 1, 1);
def regime = CompoundValue(1,
    if IsNaN(regime[1]) then rawRegime
    else if rawRegime == 5 then 5
    else if rawRun >= confirmBars then rawRegime
    else regime[1],
    rawRegime);

def regimeScore =
    if regime == 1 then 2
    else if regime == 3 then 1
    else if regime == 2 then 0
    else if regime == 4 then -1
    else -2;

def confidence =
    if regime == 5 then Min(100, 60 + vixPctile * 40)
    else if regime == 2 then Min(100, 40 + Max(0, (erTrendThreshold - er) / erTrendThreshold) * 60)
    else Min(100, 40 + Min(er / 0.40, 1) * 60);

# =====================================================================
# PLOTS
# =====================================================================
DefineGlobalColor("BullQuiet", CreateColor(0, 230, 118));
DefineGlobalColor("BullVol", CreateColor(76, 175, 80));
DefineGlobalColor("Neutral", CreateColor(255, 193, 7));
DefineGlobalColor("Bear", CreateColor(255, 100, 100));
DefineGlobalColor("Crisis", CreateColor(255, 40, 40));

def barOK = !IsNaN(close) and dataOK;

plot RegimeHist = if barOK then regimeScore else na;
RegimeHist.SetPaintingStrategy(PaintingStrategy.HISTOGRAM);
RegimeHist.SetLineWeight(4);
RegimeHist.AssignValueColor(
    if regime == 1 then GlobalColor("BullQuiet")
    else if regime == 3 then GlobalColor("BullVol")
    else if regime == 2 then GlobalColor("Neutral")
    else if regime == 4 then GlobalColor("Bear")
    else GlobalColor("Crisis"));

plot ZeroLine = if barOK then 0 else na;
ZeroLine.SetDefaultColor(Color.GRAY);
ZeroLine.SetStyle(Curve.SHORT_DASH);
ZeroLine.HideBubble();
ZeroLine.HideTitle();

# =====================================================================
# LABELS
# =====================================================================
AddLabel(!isDailyChart,
    "WARNING: put this on a DAILY chart - intraday lookback windows (200d MA, VIX percentile) are wrong",
    Color.RED);
AddLabel(!pctileReady,
    "WARNING: VIX percentile warming up - load 252+ daily bars (Elevated/Crisis gates unreliable until then)",
    Color.RED);

AddLabel(showLabels,
    if regime == 1 then "REGIME: BULL QUIET - Uptrend, Calm Vol"
    else if regime == 3 then "REGIME: BULL VOLATILE - Uptrend, Elevated Vol"
    else if regime == 2 then "REGIME: NEUTRAL / CHOP - No Trend Edge"
    else if regime == 4 then "REGIME: BEAR - Downtrend"
    else "REGIME: CRISIS",
    if regime == 1 then GlobalColor("BullQuiet")
    else if regime == 3 then GlobalColor("BullVol")
    else if regime == 2 then GlobalColor("Neutral")
    else if regime == 4 then GlobalColor("Bear")
    else GlobalColor("Crisis"));

# diagnostic: only shows in crisis, says WHY
AddLabel(showLabels and regime == 5,
    "Crisis trigger: " +
    (if crisisByBackwardation then "VIX/VIX3M backwardation (" + AsText(ivts, NumberFormat.TWO_DECIMAL_PLACES) + ")"
     else "VIX " + AsText(vix, NumberFormat.TWO_DECIMAL_PLACES) + " >= " + AsText(vixCrisisFloor, NumberFormat.TWO_DECIMAL_PLACES) + " at " + AsText(vixPctile * 100, NumberFormat.TWO_DECIMAL_PLACES) + " pctile"),
    GlobalColor("Crisis"));

AddLabel(showLabels,
    "VIX " + AsText(vix, NumberFormat.TWO_DECIMAL_PLACES)
    + " (" + AsText(vixPctile * 100, NumberFormat.TWO_DECIMAL_PLACES) + " pctile)"
    + (if volElevated then " ELEVATED" else " calm"),
    if crisis then GlobalColor("Crisis")
    else if volElevated then GlobalColor("Neutral")
    else GlobalColor("BullQuiet"));

AddLabel(showLabels,
    "Term VIX/VIX3M " + (if IsNaN(ivts) then "n/a" else AsText(ivts, NumberFormat.TWO_DECIMAL_PLACES))
    + (if IsNaN(ivts) then " (no VIX3M data)" else if backwardation then " BACKWARDATION (stress)" else " contango (calm)"),
    if backwardation then GlobalColor("Crisis") else GlobalColor("BullQuiet"));

AddLabel(showLabels,
    "Trend " + (if trend > 0 then "UP" else if trend < 0 then "DOWN" else "FLAT")
    + " | ER " + AsText(er, NumberFormat.TWO_DECIMAL_PLACES)
    + (if trending then " (trending)" else " (chop)")
    + " | SPY " + (if spy > ma200 then "above" else "below") + " 200d",
    if trend > 0 then GlobalColor("BullQuiet")
    else if trend < 0 then GlobalColor("Bear")
    else GlobalColor("Neutral"));

AddLabel(showLabels,
    "VRP " + (if vrp >= 0 then "+" else "") + AsText(vrp, NumberFormat.TWO_DECIMAL_PLACES)
    + " (implied vs trailing realized)"
    + (if vrp > 4 then " rich/sell-vol" else if vrp < 0 then " NEG: realized>implied" else " fair"),
    if vrp > 4 then GlobalColor("BullQuiet")
    else if vrp < 0 then GlobalColor("Bear")
    else GlobalColor("Neutral"));

AddLabel(showLabels,
    "Credit HYG/LQD " + AsText(hygLqd, NumberFormat.TWO_DECIMAL_PLACES)
    + (if creditRiskOff then " risk-off (below 50d)" else " risk-on") + " [info]",
    if creditRiskOff then GlobalColor("Bear") else GlobalColor("BullQuiet"));

AddLabel(showLabels,
    "Confidence " + AsText(confidence, NumberFormat.TWO_DECIMAL_PLACES) + "%",
    if confidence >= 70 then GlobalColor("BullQuiet")
    else if confidence >= 45 then GlobalColor("Neutral")
    else Color.GRAY);

AddLabel(showLabels,
    if regime == 1 then "Playbook: LEAPS, bull call spreads, sell puts, diagonals"
    else if regime == 3 then "Playbook: bull call spreads, reduce size, wider stops"
    else if regime == 2 then "Playbook: iron condors, short premium, range fades"
    else if regime == 4 then "Playbook: bear put spreads, hedges, trim longs"
    else "Playbook: minimal exposure, hedges, VIX calls, cash",
    CreateColor(150, 150, 150));
