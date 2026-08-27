# =====================================================================
# 0DTE Expected Move + Vol Regime  (upper / overlay study)
# =====================================================================
# Draws today's expected-move rails from VIX1D - the 1-day VIX, the
# correct volatility input for 0DTE. Anchored at the regular-session
# open and held for the day, so the rails are a fixed "fence":
#   1-sigma move (pts) = openPrice * (VIX1D/100) / sqrt(252)
#   +/-1 sigma  ~ the ~68% expected range edges
#   +/-2 sigma  ~ the outer/tail edges
# Pair with gamma walls: a wall inside the +/-1 sigma band is reachable
# and likely to pin; a wall beyond +/-2 sigma rarely trades to.
#
# Use on SPX/SPY/ES (VIX1D tracks SPX). For QQQ/NDX set volSymbol = VXN
# (no 1-day NDX vol exists, so VXN is the practical substitute).
# Regime label flags premium-selling vs directional days by VIX1D level.
# =====================================================================

input volSymbol = "VIX1D";
input sigma1Mult = 1.0;
input sigma2Mult = 2.0;
# Annualization for de-annualizing the vol index to 1 day (audit note):
#   252 (default) = trader "rule of 16"; consistent with VIX1D's
#       business-time methodology. This is the WIDER fence (~20% wider
#       rails than 365).
#   365 = Cboe calendar-day convention (their published expected-move
#       math: VIX/sqrt(365)). Use 365 when volSymbol = VXN - VXN uses the
#       standard calendar-time VIX methodology.
input tradingDaysPerYear = 252;
input lowVol = 12.0;       # below = quiet (directional / buy premium)
input highVol = 20.0;      # above = stressed (sell premium / condors)
input showCloud = yes;
input showLabels = yes;

def na = Double.NaN;
def newDay = GetDay() != GetDay()[1];

# session open, fixed for the day
def dayOpen = open(period = AggregationPeriod.DAY);

# VIX1D captured at the day's first bar and held (stable rails)
def vRaw = close(volSymbol);
def vDay = CompoundValue(1, if newDay or IsNaN(vDay[1]) then vRaw else vDay[1], vRaw);

# 1-sigma daily expected move in points
def emPts = dayOpen * (vDay / 100) * Sqrt(1.0 / tradingDaysPerYear);

def barOK = !IsNaN(close) and !IsNaN(emPts) and emPts > 0;

def u1 = dayOpen + sigma1Mult * emPts;
def u2 = dayOpen + sigma2Mult * emPts;
def d1 = dayOpen - sigma1Mult * emPts;
def d2 = dayOpen - sigma2Mult * emPts;

plot Anchor = if barOK then dayOpen else na;
Anchor.SetDefaultColor(Color.GRAY);
Anchor.SetStyle(Curve.SHORT_DASH);
Anchor.HideBubble();

plot Up1 = if barOK then u1 else na;
Up1.SetDefaultColor(CreateColor(120, 200, 255)); Up1.SetStyle(Curve.LONG_DASH); Up1.SetLineWeight(2); Up1.HideBubble();
plot Dn1 = if barOK then d1 else na;
Dn1.SetDefaultColor(CreateColor(120, 200, 255)); Dn1.SetStyle(Curve.LONG_DASH); Dn1.SetLineWeight(2); Dn1.HideBubble();

plot Up2 = if barOK then u2 else na;
Up2.SetDefaultColor(CreateColor(90, 150, 200)); Up2.SetStyle(Curve.SHORT_DASH); Up2.HideBubble();
plot Dn2 = if barOK then d2 else na;
Dn2.SetDefaultColor(CreateColor(90, 150, 200)); Dn2.SetStyle(Curve.SHORT_DASH); Dn2.HideBubble();

AddCloud(if showCloud and barOK then u2 else na, if barOK then u1 else na, CreateColor(30, 60, 90), CreateColor(30, 60, 90));
AddCloud(if showCloud and barOK then d1 else na, if barOK then d2 else na, CreateColor(60, 30, 40), CreateColor(60, 30, 40));

# ---------- labels ----------
AddLabel(showLabels and barOK,
    volSymbol + " " + AsText(vDay, NumberFormat.TWO_DECIMAL_PLACES)
    + "  EM +/-" + AsText(emPts, NumberFormat.TWO_DECIMAL_PLACES) + " pts",
    CreateColor(120, 200, 255));

AddLabel(showLabels and barOK,
    if vDay >= highVol then "HIGH vol: sell premium / fade extremes"
    else if vDay <= lowVol then "LOW vol: directional / buy premium"
    else "NORMAL vol regime",
    if vDay >= highVol then CreateColor(230, 70, 70)
    else if vDay <= lowVol then CreateColor(0, 200, 120)
    else Color.LIGHT_GRAY);
