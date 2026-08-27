# =====================================================================
# VWAP + Standard-Deviation Bands  (upper / overlay study)
# =====================================================================
# Session-anchored VWAP with volume-weighted +/-1/2/3 sigma bands - the
# core 0DTE intraday reference.
#   Positive-gamma days: price oscillates VWAP <-> +/-1 sigma; fade the
#     +/-1 / +/-2 sigma touches back toward VWAP.
#   Negative-gamma days: price "walks" an outer band; band touches are
#     continuation, not fades. (The gamma-levels study tells you which.)
#
# Resets every session (DAY). Bands are volume-weighted std dev of the
# typical price (hlc3), the standard ToS construction.
#
# NOTE: needs real volume, so use on SPY / QQQ / ES (/ES) - NOT on $SPX
# or $NDX (cash indices have no volume; VWAP is undefined there).
# =====================================================================

input timeFrame = {default DAY, WEEK, MONTH};
input show1 = yes;
input show2 = yes;
input show3 = no;
input showLabels = yes;

def na = Double.NaN;
def tp = hlc3;                 # typical price
def vol = volume;

# period index for the chosen reset frame
def periodIndx;
switch (timeFrame) {
case DAY:
    periodIndx = GetDay();
case WEEK:
    periodIndx = GetWeek();
case MONTH:
    periodIndx = GetMonth();
}
def isNew = CompoundValue(1, periodIndx != periodIndx[1], yes);

# volume-weighted running sums (reset each period)
def volSum = CompoundValue(1, if isNew then vol else volSum[1] + vol, vol);
def volTpSum = CompoundValue(1, if isNew then vol * tp else volTpSum[1] + vol * tp, vol * tp);
def volTp2Sum = CompoundValue(1, if isNew then vol * Sqr(tp) else volTp2Sum[1] + vol * Sqr(tp), vol * Sqr(tp));

def price = if volSum > 0 then volTpSum / volSum else na;
def variance = volTp2Sum / volSum - Sqr(price);
def dev = Sqrt(Max(variance, 0));

def barOK = !IsNaN(close) and volSum > 0;

plot VWAP = if barOK then price else na;
VWAP.SetDefaultColor(CreateColor(245, 215, 70));
VWAP.SetLineWeight(2);
VWAP.HideBubble();

plot Up1 = if barOK and show1 then price + dev else na;
Up1.SetDefaultColor(CreateColor(120, 200, 255)); Up1.HideBubble();
plot Dn1 = if barOK and show1 then price - dev else na;
Dn1.SetDefaultColor(CreateColor(120, 200, 255)); Dn1.HideBubble();

plot Up2 = if barOK and show2 then price + 2 * dev else na;
Up2.SetDefaultColor(CreateColor(90, 160, 210)); Up2.SetStyle(Curve.SHORT_DASH); Up2.HideBubble();
plot Dn2 = if barOK and show2 then price - 2 * dev else na;
Dn2.SetDefaultColor(CreateColor(90, 160, 210)); Dn2.SetStyle(Curve.SHORT_DASH); Dn2.HideBubble();

plot Up3 = if barOK and show3 then price + 3 * dev else na;
Up3.SetDefaultColor(CreateColor(70, 120, 160)); Up3.SetStyle(Curve.SHORT_DASH); Up3.HideBubble();
plot Dn3 = if barOK and show3 then price - 3 * dev else na;
Dn3.SetDefaultColor(CreateColor(70, 120, 160)); Dn3.SetStyle(Curve.SHORT_DASH); Dn3.HideBubble();

AddLabel(showLabels and barOK,
    "VWAP " + AsText(price, NumberFormat.TWO_DECIMAL_PLACES)
    + "  +/-1s " + AsText(dev, NumberFormat.TWO_DECIMAL_PLACES),
    CreateColor(245, 215, 70));
