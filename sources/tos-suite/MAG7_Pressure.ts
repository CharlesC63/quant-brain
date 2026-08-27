# =====================================================================
# MAG7 Pressure / Synthetic TICK   (lower study)
# =====================================================================
# There is NO exchange TICK for 7 stocks, so this is built synthetically
# from the 7 names. Two display modes:
#
#   Momentum (default): each name's short ROC is z-scored over the
#     lookback (so a $230 NVDA move and a $190 META move are comparable),
#     then weighted-averaged into one "MAG7 pressure" score in sigma
#     units, with +/-1 and +/-2 guide lines. Continuous and readable.
#
#   SyntheticTick: net count of the 7 up vs down this bar = sum of
#     sign(close - close[1]), range -7..+7 (a true "tick" analog).
#     Coarse, so it is EMA-smoothed; guide lines at +/-5 and +/-7.
#
# Weighting (Momentum mode): Equal (matches the Roundhill MAGS index,
#   the balanced "is participation broad" read) or MarketCap (NVDA/AAPL/
#   GOOG dominate ~62% - the "are the giants moving the tape" read).
#   Cap weights are inputs you can update as caps drift.
#
# Notes from research:
#   - Use GOOGL OR GOOG, never both (double-counts Alphabet). Default GOOGL.
#   - Optional 8th = AVGO (the "Magnificent Eight" candidate), off by default.
#   - All 7 are NASDAQ-listed, so $TIKND (NASDAQ-100 TICK) is a reasonable
#     confirmation; shown in a label. MAG7 strong while TIKND weak = a
#     narrow mega-cap-only push.
#   - NaN forward-fill + RTH/expansion guards (no "future" prints).
# =====================================================================

declare lower;

input displayMode = {default Momentum, SyntheticTick};
input weightMode = {default Equal, MarketCap};
input momLength = 10;          # ROC lookback (bars)
input normLength = 50;         # z-score lookback (bars)
input smoothLength = 5;        # EMA on momentum composite / synthetic tick
input extremeSigma = 2.0;
input showSignal = yes;
input showLabels = yes;

# Cap weights refreshed 2026-07 from live caps (NVDA ~5.0T, GOOGL ~4.3T,
# AAPL ~4.3T, MSFT ~2.8T, AMZN ~2.6T, META ~1.7T, TSLA ~1.4T; AVGO ~1.9T).
# Update as caps drift; only MarketCap mode uses these.
input sym1 = "AAPL";  input w1 = 19.4;
input sym2 = "MSFT";  input w2 = 12.8;
input sym3 = "NVDA";  input w3 = 22.6;
input sym4 = "AMZN";  input w4 = 11.7;
input sym5 = "GOOGL"; input w5 = 19.5;
input sym6 = "META";  input w6 = 7.7;
input sym7 = "TSLA";  input w7 = 6.3;
input use8th = no;
input sym8 = "AVGO";  input w8 = 8.6;

input ndxTickSymbol = "$TIKND";   # confirmation only (label)

def eps = 0.0000001;
def barOK = !IsNaN(close);

DefineGlobalColor("Up", CreateColor(0, 200, 120));
DefineGlobalColor("UpDim", CreateColor(120, 220, 170));
DefineGlobalColor("Down", CreateColor(230, 70, 70));
DefineGlobalColor("DownDim", CreateColor(240, 150, 150));

# ---------- per-name script: forward-filled close, z-scored ROC, tick dir ----------
script nameZ {
    input sym = "AAPL";
    input momLen = 10;
    input nLen = 50;
    def e = 0.0000001;
    def c = close(sym);
    def ok = !IsNaN(c);
    def f = CompoundValue(1, if ok then c else f[1], c);
    def roc = (f / f[momLen] - 1) * 100;
    plot z = (roc - Average(roc, nLen)) / Max(StDev(roc, nLen), e);
}
script nameDir {
    input sym = "AAPL";
    def c = close(sym);
    def ok = !IsNaN(c);
    def f = CompoundValue(1, if ok then c else f[1], c);
    plot dir = if !ok then 0 else if f > f[1] then 1 else if f < f[1] then -1 else 0;
}
script nameOK {
    input sym = "AAPL";
    plot ok = !IsNaN(close(sym));
}

def z1 = nameZ(sym1, momLength, normLength); def ok1 = nameOK(sym1); def d1 = nameDir(sym1);
def z2 = nameZ(sym2, momLength, normLength); def ok2 = nameOK(sym2); def d2 = nameDir(sym2);
def z3 = nameZ(sym3, momLength, normLength); def ok3 = nameOK(sym3); def d3 = nameDir(sym3);
def z4 = nameZ(sym4, momLength, normLength); def ok4 = nameOK(sym4); def d4 = nameDir(sym4);
def z5 = nameZ(sym5, momLength, normLength); def ok5 = nameOK(sym5); def d5 = nameDir(sym5);
def z6 = nameZ(sym6, momLength, normLength); def ok6 = nameOK(sym6); def d6 = nameDir(sym6);
def z7 = nameZ(sym7, momLength, normLength); def ok7 = nameOK(sym7); def d7 = nameDir(sym7);
def z8 = nameZ(sym8, momLength, normLength); def ok8 = nameOK(sym8); def d8 = nameDir(sym8);

def on8 = use8th and ok8;

# ---------- effective weights ----------
def eq = weightMode == weightMode.Equal;
def ew1 = if eq then 1 else w1;
def ew2 = if eq then 1 else w2;
def ew3 = if eq then 1 else w3;
def ew4 = if eq then 1 else w4;
def ew5 = if eq then 1 else w5;
def ew6 = if eq then 1 else w6;
def ew7 = if eq then 1 else w7;
def ew8 = if eq then 1 else w8;

def wsum = (if ok1 then ew1 else 0) + (if ok2 then ew2 else 0) + (if ok3 then ew3 else 0)
         + (if ok4 then ew4 else 0) + (if ok5 then ew5 else 0) + (if ok6 then ew6 else 0)
         + (if ok7 then ew7 else 0) + (if on8 then ew8 else 0);
def zsum = (if ok1 then ew1 * z1 else 0) + (if ok2 then ew2 * z2 else 0) + (if ok3 then ew3 * z3 else 0)
         + (if ok4 then ew4 * z4 else 0) + (if ok5 then ew5 * z5 else 0) + (if ok6 then ew6 * z6 else 0)
         + (if ok7 then ew7 * z7 else 0) + (if on8 then ew8 * z8 else 0);
def comp = if wsum > 0 then zsum / wsum else Double.NaN;

# ---------- synthetic tick: net up vs down (dir is already 0 when invalid) ----------
def tickRaw = d1 + d2 + d3 + d4 + d5 + d6 + d7 + (if on8 then d8 else 0);
def tickSmooth = MovingAverage(AverageType.EXPONENTIAL, tickRaw, smoothLength);

# ---------- count up (for label) ----------
def nUp = (if d1 > 0 then 1 else 0) + (if d2 > 0 then 1 else 0) + (if d3 > 0 then 1 else 0)
        + (if d4 > 0 then 1 else 0) + (if d5 > 0 then 1 else 0) + (if d6 > 0 then 1 else 0)
        + (if d7 > 0 then 1 else 0) + (if on8 and d8 > 0 then 1 else 0);
def nTot = (if ok1 then 1 else 0) + (if ok2 then 1 else 0) + (if ok3 then 1 else 0)
         + (if ok4 then 1 else 0) + (if ok5 then 1 else 0) + (if ok6 then 1 else 0)
         + (if ok7 then 1 else 0) + (if on8 then 1 else 0);

def isMom = displayMode == displayMode.Momentum;
def rising = comp > comp[1];
def tickRising = tickSmooth > tickSmooth[1];

# ---------- main plot: Momentum (sigma units) ----------
plot Pressure = if barOK and isMom and !IsNaN(comp) then comp else Double.NaN;
Pressure.SetPaintingStrategy(PaintingStrategy.HISTOGRAM);
Pressure.SetLineWeight(4);
Pressure.AssignValueColor(
    if comp >= 0 then (if rising then GlobalColor("Up") else GlobalColor("UpDim"))
    else (if !rising then GlobalColor("Down") else GlobalColor("DownDim")));

# ---------- main plot: Synthetic tick (-N..+N) ----------
plot TickNet = if barOK and !isMom and !IsNaN(tickSmooth) then tickSmooth else Double.NaN;
TickNet.SetLineWeight(3);
TickNet.AssignValueColor(if tickRising then GlobalColor("Up") else GlobalColor("Down"));

# ---------- EMA signal (momentum mode) ----------
plot Signal = if showSignal and isMom and barOK then MovingAverage(AverageType.EXPONENTIAL, comp, smoothLength) else Double.NaN;
Signal.SetDefaultColor(Color.WHITE);
Signal.SetLineWeight(1);
Signal.HideBubble();

# ---------- extreme dots (momentum mode) ----------
plot HiDot = if isMom and barOK and comp >= extremeSigma then comp else Double.NaN;
HiDot.SetPaintingStrategy(PaintingStrategy.POINTS);
HiDot.SetDefaultColor(GlobalColor("Up"));
HiDot.SetLineWeight(3); HiDot.HideBubble();
plot LoDot = if isMom and barOK and comp <= -extremeSigma then comp else Double.NaN;
LoDot.SetPaintingStrategy(PaintingStrategy.POINTS);
LoDot.SetDefaultColor(GlobalColor("Down"));
LoDot.SetLineWeight(3); LoDot.HideBubble();

# ---------- reference lines ----------
plot Zero = if barOK then 0 else Double.NaN;
Zero.SetDefaultColor(Color.GRAY);
Zero.SetStyle(Curve.SHORT_DASH);
Zero.HideBubble(); Zero.HideTitle();

# sigma bands (momentum mode)
plot Sig1U = if barOK and isMom then 1 else Double.NaN;
Sig1U.SetDefaultColor(CreateColor(105,105,105)); Sig1U.SetStyle(Curve.SHORT_DASH); Sig1U.HideBubble(); Sig1U.HideTitle();
plot Sig1D = if barOK and isMom then -1 else Double.NaN;
Sig1D.SetDefaultColor(CreateColor(105,105,105)); Sig1D.SetStyle(Curve.SHORT_DASH); Sig1D.HideBubble(); Sig1D.HideTitle();
plot Sig2U = if barOK and isMom then 2 else Double.NaN;
Sig2U.SetDefaultColor(CreateColor(140,140,140)); Sig2U.SetStyle(Curve.SHORT_DASH); Sig2U.HideBubble(); Sig2U.HideTitle();
plot Sig2D = if barOK and isMom then -2 else Double.NaN;
Sig2D.SetDefaultColor(CreateColor(140,140,140)); Sig2D.SetStyle(Curve.SHORT_DASH); Sig2D.HideBubble(); Sig2D.HideTitle();

# tick guide lines (synthetic-tick mode): +/-5 strong, +/-7 unanimous (scaled if 8th on)
def maxN = if on8 then 8 else 7;
def strongN = maxN - 2;
plot TUp = if barOK and !isMom then strongN else Double.NaN;
TUp.SetDefaultColor(CreateColor(105,105,105)); TUp.SetStyle(Curve.SHORT_DASH); TUp.HideBubble(); TUp.HideTitle();
plot TDn = if barOK and !isMom then -strongN else Double.NaN;
TDn.SetDefaultColor(CreateColor(105,105,105)); TDn.SetStyle(Curve.SHORT_DASH); TDn.HideBubble(); TDn.HideTitle();

# ---------- labels ----------
AddLabel(showLabels and isMom and !IsNaN(comp),
    "MAG7 Pressure " + (if rising then "▲ " else "▼ ") + AsText(comp, NumberFormat.TWO_DECIMAL_PLACES) + "σ "
    + (if eq then "(eq)" else "(cap)"),
    if comp >= 0 then GlobalColor("Up") else GlobalColor("Down"));
AddLabel(showLabels and !isMom and !IsNaN(tickSmooth),
    "MAG7 net tick " + (if tickRising then "▲ " else "▼ ") + AsText(tickSmooth, NumberFormat.TWO_DECIMAL_PLACES),
    if tickSmooth >= 0 then GlobalColor("Up") else GlobalColor("Down"));
AddLabel(showLabels and nTot > 0,
    AsText(nUp, NumberFormat.TWO_DECIMAL_PLACES) + "/" + AsText(nTot, NumberFormat.TWO_DECIMAL_PLACES) + " up",
    if nUp * 2 >= nTot then GlobalColor("UpDim") else GlobalColor("DownDim"));
AddLabel(showLabels and !IsNaN(close(ndxTickSymbol)),
    "TIKND " + AsText(close(ndxTickSymbol), NumberFormat.TWO_DECIMAL_PLACES),
    if close(ndxTickSymbol) >= 0 then GlobalColor("UpDim") else GlobalColor("DownDim"));
