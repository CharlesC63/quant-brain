# =====================================================================
# Squeeze Timeframe Selector v1.1  (lower study)
# v1.1: intraday compensated lengths corrected to RTH SESSION ratios.
#   v1 used clock ratios (1h=2x, 2h=4x, 4h=8x chart bars), but the 390-min
#   equity session gives 7 / 4 / 2 bars per day for 1h / 2h / 4h, so the
#   true ratios on a 30m chart (13 bars/day) are 1.86x / 3.25x / 6.5x.
#   v1 windows were 8-23% too long on those rows. Daily/Weekly unaffected.
# =====================================================================
# Scores SIX timeframes (30m / 1h / 2h / 4h / Day / Week) for squeeze
# tradability and names the one to trade right now.
#
# Per timeframe (Squeeze Ultra math, replicated via secondary aggregation):
#   - Squeeze tier: BB(EMA basis, 2.0 StDev) inside Keltner(SMA basis,
#     EMA-of-TrueRange shift) at 1.0x (HIGH) / 1.5x (MID) / 2.0x (LOW)
#   - Momentum: reconstructed TTM histogram (Inertia of price minus
#     Donchian/EMA midline), sign + rising/falling
#   - Trend quality: EMA 8/13/21 stack, both slopes confirming
#     (your Ideal Squeeze filter, bull and bear versions)
#   - Fired-recently: tier drops to 0, with a decaying score bonus
#
# Score (0-100): tier(10/20/30) + fired decay(<=25) + momentum/trend
# alignment(<=15) + higher-TF agreement(15) + timeframe weight(<=15,
# favoring higher TFs per the signal-to-noise evidence).
# Labels: one row per TF + "TRADE: <TF> (score)" + stack count + Elder
# pairing (filter / trade / trigger).
#
# =========================== REQUIREMENTS ============================
# CHART: 30-minute, RTH ONLY, with MAXIMUM days loaded (180 days) -
#   the Weekly row needs ~105 days of 30m bars before it validates.
# All lengths below are CHART-BAR compensated for a 30m RTH chart
#   (13 bars/day, 65 bars/week). On a 15m chart, DOUBLE every length
#   and fired-window input. On charts above 30m this study will error
#   ("secondary period cannot be less than primary") by design.
# KNOWN APPROXIMATION: StDev/ATR/EMA over a stepwise higher-TF series
#   sampled in chart bars slightly underestimates true higher-TF values;
#   expect occasional 1-bar tier differences vs a native chart running
#   Squeeze Ultra. Validate rows against native charts before trusting.
# Weekly bars are incomplete until Friday close - W row is provisional
#   intra-week. Scanner/watchlists cannot run this study (secondary
#   aggregation is chart-only).
# =====================================================================

declare lower;

input showRows = yes;
input showMaster = yes;
input tradeThreshold = 55;
input useWeekly = yes;
input alertsOn = yes;

# ---- squeeze lengths (chart bars; 30m-chart compensated) ----
input len30m = 13;
input len1h = 24;
input len2h = 42;
input len4h = 84;
input lenD = 273;
input lenW = 1365;

# ---- EMA stack lengths (8/13/21 compensated) ----
input ef30m = 8;   input em30m = 13;   input es30m = 21;
input ef1h = 15;   input em1h = 24;    input es1h = 39;
input ef2h = 26;   input em2h = 42;    input es2h = 68;
input ef4h = 52;   input em4h = 84;    input es4h = 136;
input efD = 104;   input emD = 169;    input esD = 273;
input efW = 520;   input emW = 845;    input esW = 1365;

# ---- fired-bonus decay windows (chart bars ~ 5 bars of each TF) ----
input fw30m = 5;
input fw1h = 9;
input fw2h = 16;
input fw4h = 32;
input fwD = 65;
input fwW = 325;

def na = Double.NaN;
def barOK = !IsNaN(close);

DefineGlobalColor("SqzHigh", CreateColor(255, 150, 40));
DefineGlobalColor("SqzMid", CreateColor(230, 70, 70));
DefineGlobalColor("SqzLow", CreateColor(130, 130, 130));
DefineGlobalColor("Fired", CreateColor(0, 255, 255));
DefineGlobalColor("IdealBull", CreateColor(0, 230, 118));
DefineGlobalColor("IdealBear", CreateColor(255, 80, 255));
DefineGlobalColor("Idle", CreateColor(95, 95, 95));
DefineGlobalColor("Go", CreateColor(0, 230, 118));
DefineGlobalColor("Wait", CreateColor(150, 150, 150));

# =====================================================================
# Per-timeframe engine (Squeeze Ultra math on a passed series).
# Returns one encoded number: tier + momoCode*10 + trendCode*100
#   tier: 0 none / 1 low / 2 mid / 3 high compression
#   momoCode: 0 dn-falling / 1 dn-rising / 2 up-falling / 3 up-rising
#   trendCode: 0 none / 1 bull stack / 2 bear stack
# Returns -1 while any window is still warming up (insufficient data).
# =====================================================================
script tfBlock {
    input c = close;
    input h = high;
    input l = low;
    input sqzLen = 13;
    input eFast = 8;
    input eMid = 13;
    input eSlow = 21;
    def bbUp = ExpAverage(c, sqzLen) + 2.0 * StDev(c, sqzLen);
    def shiftV = ExpAverage(TrueRange(h, c, l), sqzLen);
    def smaB = Average(c, sqzLen);
    def tierV = if bbUp - (smaB + shiftV * 1.0) <= 0 then 3
        else if bbUp - (smaB + shiftV * 1.5) <= 0 then 2
        else if bbUp - (smaB + shiftV * 2.0) <= 0 then 1
        else 0;
    def momoV = Inertia(c - ((Highest(h, sqzLen) + Lowest(l, sqzLen)) / 2 + ExpAverage(c, sqzLen)) / 2, sqzLen);
    def e8 = ExpAverage(c, eFast);
    def e13 = ExpAverage(c, eMid);
    def e21 = ExpAverage(c, eSlow);
    def bull = e8 > e13 and e13 > e21 and e13 > e13[1] and e21 > e21[1];
    def bear = e8 < e13 and e13 < e21 and e13 < e13[1] and e21 < e21[1];
    def trendV = if bull then 1 else if bear then 2 else 0;
    def momoCode = if momoV >= 0 then (if momoV > momoV[1] then 3 else 2)
        else (if momoV > momoV[1] then 1 else 0);
    def okV = !IsNaN(bbUp) and !IsNaN(shiftV) and !IsNaN(smaB) and !IsNaN(momoV) and !IsNaN(e21);
    plot encoded = if !okV then -1 else tierV + momoCode * 10 + trendV * 100;
}

# ---------- per-timeframe encoded values ----------
def code1 = tfBlock(close(period = AggregationPeriod.THIRTY_MIN), high(period = AggregationPeriod.THIRTY_MIN), low(period = AggregationPeriod.THIRTY_MIN), len30m, ef30m, em30m, es30m);
def code2 = tfBlock(close(period = AggregationPeriod.HOUR), high(period = AggregationPeriod.HOUR), low(period = AggregationPeriod.HOUR), len1h, ef1h, em1h, es1h);
def code3 = tfBlock(close(period = AggregationPeriod.TWO_HOURS), high(period = AggregationPeriod.TWO_HOURS), low(period = AggregationPeriod.TWO_HOURS), len2h, ef2h, em2h, es2h);
def code4 = tfBlock(close(period = AggregationPeriod.FOUR_HOURS), high(period = AggregationPeriod.FOUR_HOURS), low(period = AggregationPeriod.FOUR_HOURS), len4h, ef4h, em4h, es4h);
def code5 = tfBlock(close(period = AggregationPeriod.DAY), high(period = AggregationPeriod.DAY), low(period = AggregationPeriod.DAY), lenD, efD, emD, esD);
def code6 = tfBlock(close(period = AggregationPeriod.WEEK), high(period = AggregationPeriod.WEEK), low(period = AggregationPeriod.WEEK), lenW, efW, emW, esW);

# ---------- decode (no modulo operator in thinkScript) ----------
def ok1 = code1 >= 0;
def tier1 = if ok1 then code1 - Floor(code1 / 10) * 10 else 0;
def mc1 = if ok1 then Floor(code1 / 10) - Floor(code1 / 100) * 10 else 0;
def tc1 = if ok1 then Floor(code1 / 100) else 0;
def ok2 = code2 >= 0;
def tier2 = if ok2 then code2 - Floor(code2 / 10) * 10 else 0;
def mc2 = if ok2 then Floor(code2 / 10) - Floor(code2 / 100) * 10 else 0;
def tc2 = if ok2 then Floor(code2 / 100) else 0;
def ok3 = code3 >= 0;
def tier3 = if ok3 then code3 - Floor(code3 / 10) * 10 else 0;
def mc3 = if ok3 then Floor(code3 / 10) - Floor(code3 / 100) * 10 else 0;
def tc3 = if ok3 then Floor(code3 / 100) else 0;
def ok4 = code4 >= 0;
def tier4 = if ok4 then code4 - Floor(code4 / 10) * 10 else 0;
def mc4 = if ok4 then Floor(code4 / 10) - Floor(code4 / 100) * 10 else 0;
def tc4 = if ok4 then Floor(code4 / 100) else 0;
def ok5 = code5 >= 0;
def tier5 = if ok5 then code5 - Floor(code5 / 10) * 10 else 0;
def mc5 = if ok5 then Floor(code5 / 10) - Floor(code5 / 100) * 10 else 0;
def tc5 = if ok5 then Floor(code5 / 100) else 0;
def ok6 = useWeekly and code6 >= 0;
def tier6 = if ok6 then code6 - Floor(code6 / 10) * 10 else 0;
def mc6 = if ok6 then Floor(code6 / 10) - Floor(code6 / 100) * 10 else 0;
def tc6 = if ok6 then Floor(code6 / 100) else 0;

# ---------- fired tracking (tier drops to 0) ----------
def fired1 = ok1 and tier1 == 0 and tier1[1] > 0;
def snf1 = CompoundValue(1, if fired1 then 0 else snf1[1] + 1, 9999);
def fired2 = ok2 and tier2 == 0 and tier2[1] > 0;
def snf2 = CompoundValue(1, if fired2 then 0 else snf2[1] + 1, 9999);
def fired3 = ok3 and tier3 == 0 and tier3[1] > 0;
def snf3 = CompoundValue(1, if fired3 then 0 else snf3[1] + 1, 9999);
def fired4 = ok4 and tier4 == 0 and tier4[1] > 0;
def snf4 = CompoundValue(1, if fired4 then 0 else snf4[1] + 1, 9999);
def fired5 = ok5 and tier5 == 0 and tier5[1] > 0;
def snf5 = CompoundValue(1, if fired5 then 0 else snf5[1] + 1, 9999);
def fired6 = ok6 and tier6 == 0 and tier6[1] > 0;
def snf6 = CompoundValue(1, if fired6 then 0 else snf6[1] + 1, 9999);

def fp1 = if snf1 <= fw30m then 25 * (fw30m - snf1) / fw30m else 0;
def fp2 = if snf2 <= fw1h then 25 * (fw1h - snf2) / fw1h else 0;
def fp3 = if snf3 <= fw2h then 25 * (fw2h - snf3) / fw2h else 0;
def fp4 = if snf4 <= fw4h then 25 * (fw4h - snf4) / fw4h else 0;
def fp5 = if snf5 <= fwD then 25 * (fwD - snf5) / fwD else 0;
def fp6 = if snf6 <= fwW then 25 * (fwW - snf6) / fwW else 0;

# ---------- momentum/trend alignment (your Ideal Squeeze condition) ----------
def mt1 = if (mc1 == 3 and tc1 == 1) or (mc1 == 0 and tc1 == 2) then 15 else if (mc1 >= 2 and tc1 == 1) or (mc1 <= 1 and tc1 == 2) then 8 else 0;
def mt2 = if (mc2 == 3 and tc2 == 1) or (mc2 == 0 and tc2 == 2) then 15 else if (mc2 >= 2 and tc2 == 1) or (mc2 <= 1 and tc2 == 2) then 8 else 0;
def mt3 = if (mc3 == 3 and tc3 == 1) or (mc3 == 0 and tc3 == 2) then 15 else if (mc3 >= 2 and tc3 == 1) or (mc3 <= 1 and tc3 == 2) then 8 else 0;
def mt4 = if (mc4 == 3 and tc4 == 1) or (mc4 == 0 and tc4 == 2) then 15 else if (mc4 >= 2 and tc4 == 1) or (mc4 <= 1 and tc4 == 2) then 8 else 0;
def mt5 = if (mc5 == 3 and tc5 == 1) or (mc5 == 0 and tc5 == 2) then 15 else if (mc5 >= 2 and tc5 == 1) or (mc5 <= 1 and tc5 == 2) then 8 else 0;
def mt6 = if (mc6 == 3 and tc6 == 1) or (mc6 == 0 and tc6 == 2) then 15 else if (mc6 >= 2 and tc6 == 1) or (mc6 <= 1 and tc6 == 2) then 8 else 0;

# ---------- higher-timeframe agreement (momentum sign vs next TF up) ----------
def dir1 = if mc1 >= 2 then 1 else -1;
def dir2 = if mc2 >= 2 then 1 else -1;
def dir3 = if mc3 >= 2 then 1 else -1;
def dir4 = if mc4 >= 2 then 1 else -1;
def dir5 = if mc5 >= 2 then 1 else -1;
def dir6 = if mc6 >= 2 then 1 else -1;
def agr1 = if ok2 and dir1 == dir2 then 15 else 0;
def agr2 = if ok3 and dir2 == dir3 then 15 else 0;
def agr3 = if ok4 and dir3 == dir4 then 15 else 0;
def agr4 = if ok5 and dir4 == dir5 then 15 else 0;
def agr5 = if ok6 and dir5 == dir6 then 15 else if !ok6 and tc5 <> 0 then 15 else 0;
def agr6 = if tc6 <> 0 then 15 else 0;

# ---------- scores ----------
def sc1 = if !ok1 then -1 else tier1 * 10 + fp1 + mt1 + agr1 + 2;
def sc2 = if !ok2 then -1 else tier2 * 10 + fp2 + mt2 + agr2 + 4;
def sc3 = if !ok3 then -1 else tier3 * 10 + fp3 + mt3 + agr3 + 6;
def sc4 = if !ok4 then -1 else tier4 * 10 + fp4 + mt4 + agr4 + 8;
def sc5 = if !ok5 then -1 else tier5 * 10 + fp5 + mt5 + agr5 + 12;
def sc6 = if !ok6 then -1 else tier6 * 10 + fp6 + mt6 + agr6 + 15;

# ---------- best timeframe (ties go to the higher timeframe) ----------
def best = if sc6 >= sc5 and sc6 >= sc4 and sc6 >= sc3 and sc6 >= sc2 and sc6 >= sc1 then 6
    else if sc5 >= sc4 and sc5 >= sc3 and sc5 >= sc2 and sc5 >= sc1 then 5
    else if sc4 >= sc3 and sc4 >= sc2 and sc4 >= sc1 then 4
    else if sc3 >= sc2 and sc3 >= sc1 then 3
    else if sc2 >= sc1 then 2
    else 1;
def bestScore = if best == 6 then sc6 else if best == 5 then sc5 else if best == 4 then sc4 else if best == 3 then sc3 else if best == 2 then sc2 else sc1;

# ---------- stack count ----------
def stackCount = (if ok1 and tier1 >= 1 then 1 else 0) + (if ok2 and tier2 >= 1 then 1 else 0)
    + (if ok3 and tier3 >= 1 then 1 else 0) + (if ok4 and tier4 >= 1 then 1 else 0)
    + (if ok5 and tier5 >= 1 then 1 else 0) + (if ok6 and tier6 >= 1 then 1 else 0);

# ---------- plot: stack histogram ----------
plot StackHist = if barOK then stackCount else na;
StackHist.SetPaintingStrategy(PaintingStrategy.HISTOGRAM);
StackHist.SetLineWeight(4);
StackHist.AssignValueColor(if bestScore >= tradeThreshold then GlobalColor("Go") else GlobalColor("Wait"));
plot ZeroLine = if barOK then 0 else na;
ZeroLine.SetDefaultColor(Color.GRAY);
ZeroLine.SetStyle(Curve.SHORT_DASH);
ZeroLine.HideBubble();
ZeroLine.HideTitle();

# ---------- per-row labels ----------
AddLabel(showRows,
    "30m: " + (if !ok1 then "..." else if tier1 == 3 then "HIGH SQZ" else if tier1 == 2 then "MID SQZ" else if tier1 == 1 then "LOW SQZ" else if snf1 <= fw30m then "FIRED " + snf1 else "-") + (if ok1 then (if mc1 == 3 then " +^" else if mc1 == 2 then " +v" else if mc1 == 1 then " -^" else " -v") else ""),
    if !ok1 then GlobalColor("Idle") else if mt1 == 15 and tier1 >= 1 and tc1 == 1 then GlobalColor("IdealBull") else if mt1 == 15 and tier1 >= 1 and tc1 == 2 then GlobalColor("IdealBear") else if tier1 == 3 then GlobalColor("SqzHigh") else if tier1 == 2 then GlobalColor("SqzMid") else if tier1 == 1 then GlobalColor("SqzLow") else if snf1 <= fw30m then GlobalColor("Fired") else GlobalColor("Idle"));
AddLabel(showRows,
    "1h: " + (if !ok2 then "..." else if tier2 == 3 then "HIGH SQZ" else if tier2 == 2 then "MID SQZ" else if tier2 == 1 then "LOW SQZ" else if snf2 <= fw1h then "FIRED " + snf2 else "-") + (if ok2 then (if mc2 == 3 then " +^" else if mc2 == 2 then " +v" else if mc2 == 1 then " -^" else " -v") else ""),
    if !ok2 then GlobalColor("Idle") else if mt2 == 15 and tier2 >= 1 and tc2 == 1 then GlobalColor("IdealBull") else if mt2 == 15 and tier2 >= 1 and tc2 == 2 then GlobalColor("IdealBear") else if tier2 == 3 then GlobalColor("SqzHigh") else if tier2 == 2 then GlobalColor("SqzMid") else if tier2 == 1 then GlobalColor("SqzLow") else if snf2 <= fw1h then GlobalColor("Fired") else GlobalColor("Idle"));
AddLabel(showRows,
    "2h: " + (if !ok3 then "..." else if tier3 == 3 then "HIGH SQZ" else if tier3 == 2 then "MID SQZ" else if tier3 == 1 then "LOW SQZ" else if snf3 <= fw2h then "FIRED " + snf3 else "-") + (if ok3 then (if mc3 == 3 then " +^" else if mc3 == 2 then " +v" else if mc3 == 1 then " -^" else " -v") else ""),
    if !ok3 then GlobalColor("Idle") else if mt3 == 15 and tier3 >= 1 and tc3 == 1 then GlobalColor("IdealBull") else if mt3 == 15 and tier3 >= 1 and tc3 == 2 then GlobalColor("IdealBear") else if tier3 == 3 then GlobalColor("SqzHigh") else if tier3 == 2 then GlobalColor("SqzMid") else if tier3 == 1 then GlobalColor("SqzLow") else if snf3 <= fw2h then GlobalColor("Fired") else GlobalColor("Idle"));
AddLabel(showRows,
    "4h: " + (if !ok4 then "..." else if tier4 == 3 then "HIGH SQZ" else if tier4 == 2 then "MID SQZ" else if tier4 == 1 then "LOW SQZ" else if snf4 <= fw4h then "FIRED " + snf4 else "-") + (if ok4 then (if mc4 == 3 then " +^" else if mc4 == 2 then " +v" else if mc4 == 1 then " -^" else " -v") else ""),
    if !ok4 then GlobalColor("Idle") else if mt4 == 15 and tier4 >= 1 and tc4 == 1 then GlobalColor("IdealBull") else if mt4 == 15 and tier4 >= 1 and tc4 == 2 then GlobalColor("IdealBear") else if tier4 == 3 then GlobalColor("SqzHigh") else if tier4 == 2 then GlobalColor("SqzMid") else if tier4 == 1 then GlobalColor("SqzLow") else if snf4 <= fw4h then GlobalColor("Fired") else GlobalColor("Idle"));
AddLabel(showRows,
    "D: " + (if !ok5 then "..." else if tier5 == 3 then "HIGH SQZ" else if tier5 == 2 then "MID SQZ" else if tier5 == 1 then "LOW SQZ" else if snf5 <= fwD then "FIRED " + snf5 else "-") + (if ok5 then (if mc5 == 3 then " +^" else if mc5 == 2 then " +v" else if mc5 == 1 then " -^" else " -v") else ""),
    if !ok5 then GlobalColor("Idle") else if mt5 == 15 and tier5 >= 1 and tc5 == 1 then GlobalColor("IdealBull") else if mt5 == 15 and tier5 >= 1 and tc5 == 2 then GlobalColor("IdealBear") else if tier5 == 3 then GlobalColor("SqzHigh") else if tier5 == 2 then GlobalColor("SqzMid") else if tier5 == 1 then GlobalColor("SqzLow") else if snf5 <= fwD then GlobalColor("Fired") else GlobalColor("Idle"));
AddLabel(showRows and useWeekly,
    "W: " + (if !ok6 then "..." else if tier6 == 3 then "HIGH SQZ" else if tier6 == 2 then "MID SQZ" else if tier6 == 1 then "LOW SQZ" else if snf6 <= fwW then "FIRED " + snf6 else "-") + (if ok6 then (if mc6 == 3 then " +^" else if mc6 == 2 then " +v" else if mc6 == 1 then " -^" else " -v") else ""),
    if !ok6 then GlobalColor("Idle") else if mt6 == 15 and tier6 >= 1 and tc6 == 1 then GlobalColor("IdealBull") else if mt6 == 15 and tier6 >= 1 and tc6 == 2 then GlobalColor("IdealBear") else if tier6 == 3 then GlobalColor("SqzHigh") else if tier6 == 2 then GlobalColor("SqzMid") else if tier6 == 1 then GlobalColor("SqzLow") else if snf6 <= fwW then GlobalColor("Fired") else GlobalColor("Idle"));

# ---------- master labels ----------
def bestName = best;
AddLabel(showMaster,
    (if bestScore >= tradeThreshold then "TRADE: " else "NO SETUP - best: ") +
    (if bestName == 6 then "W" else if bestName == 5 then "D" else if bestName == 4 then "4h" else if bestName == 3 then "2h" else if bestName == 2 then "1h" else "30m") +
    " (" + Round(bestScore, 0) + ")",
    if bestScore >= tradeThreshold then GlobalColor("Go") else GlobalColor("Wait"));
AddLabel(showMaster, "STACK: " + stackCount + " squeezing",
    if stackCount >= 3 then GlobalColor("SqzHigh") else if stackCount >= 1 then GlobalColor("SqzLow") else GlobalColor("Idle"));
AddLabel(showMaster,
    if bestName == 6 then "filter: Monthly | trade: W | trigger: D"
    else if bestName == 5 then "filter: W | trade: D | trigger: 1h"
    else if bestName == 4 then "filter: D | trade: 4h | trigger: 30m"
    else if bestName == 3 then "filter: D | trade: 2h | trigger: 30m"
    else if bestName == 2 then "filter: D | trade: 1h | trigger: 15m"
    else "filter: D | trade: 30m | trigger: 5m",
    Color.LIGHT_GRAY);

AddLabel(GetAggregationPeriod() != AggregationPeriod.THIRTY_MIN,
    "WARNING: lengths assume a 30m RTH chart - on 15m double all length/window inputs; above 30m this study cannot run", Color.RED);

# ---------- alerts ----------
def idealFireAny =
    (fired1 and mt1 == 15) or (fired2 and mt2 == 15) or (fired3 and mt3 == 15)
    or (fired4 and mt4 == 15) or (fired5 and mt5 == 15) or (fired6 and mt6 == 15);
Alert(alertsOn and stackCount >= 3 and stackCount[1] < 3, "Squeeze stack: 3+ timeframes squeezing", Alert.BAR, Sound.Chimes);
Alert(alertsOn and best != best[1] and bestScore >= tradeThreshold, "Best timeframe changed", Alert.BAR, Sound.Ding);
Alert(alertsOn and idealFireAny, "Squeeze fired with ideal trend alignment", Alert.BAR, Sound.Bell);
