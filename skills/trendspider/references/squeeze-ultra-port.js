// Squeeze Ultra — clean-room TrendSpider port written from the functional spec
//   domains/technical-systems/simpler/indicators/squeeze-ultra.md §3 (2026-09-06).
// Not Simpler source. This is the indicator on the operator's thinkorswim chart (EMA-basis Bollinger,
// SMA-basis Keltner with an EMA-smoothed true range, four tiers, LinReg momentum, ideal states), NOT the
// TTM Squeeze Pro port in SKILL.md (which uses one SMA basis and an SMA true range).
//
// Use: (1) chart conformance — the (o) gate for S9/S10: overlay on the same symbol/timeframe as ToS and
// compare dot colour and fire dates on ≥ 20 sampled bars across 5 names before any output counts;
// (2) Scanner: "Fire Long / Fire Short signal emerged (1 candle ago)"; (3) Strategy Tester entry signal.
// Spec §6 caveat: TrendSpider's stdev may be sample or population; S1b-v2 used population (ddof 0) — verify
// tier boundaries at the margin against the ToS chart before trusting them.

describe_indicator('Squeeze Ultra (spec port)', 'lower', { shortName: 'SqzUltra', decimals: 3 });

// Spec §2: L = 13 below DAY, else 21. No aggregation switch in-script; set per chart.
const L      = input.number('Length (13 intraday / 21 daily+)', 21, { min: 2 });
const nBB    = 2.0;                        // hard-wired in the spec
const kHigh  = 1.0, kMid = 1.5, kLow = 2.0; // Keltner factors: tier 3 / 2 / 1
const minSqz = input.number('Min in-squeeze bars before a fire', 3, { min: 1 });

// True range, EMA-smoothed (the spec's hybrid: SMA basis, EMA shift)
const tr = series_of(null);
tr[0] = high[0] - low[0];
for (let i = 1; i < close.length; i += 1) {
  tr[i] = Math.max(high[i], close[i - 1]) - Math.min(low[i], close[i - 1]);
}
const shiftTR = ema(tr, L);

// Bollinger upper band on an EMA basis; Keltner upper bands on an SMA basis
const bbUp   = add(ema(close, L), mult(stdev(close, L), nBB));
const smaC   = sma(close, L);
const kcHigh = add(smaC, mult(shiftTR, kHigh));
const kcMid  = add(smaC, mult(shiftTR, kMid));
const kcLow  = add(smaC, mult(shiftTR, kLow));

// Tier: 3 orange (BB inside 1.0 KC), 2 red (inside 1.5), 1 black (inside 2.0), 0 green — priority order per spec
const tier = for_every(bbUp, kcHigh, kcMid, kcLow, (b, h, m, l) => {
  if (b === null || h === null) return null;
  if (b - h <= 0) return 3;
  if (b - m <= 0) return 2;
  if (b - l <= 0) return 1;
  return 0;
});

// Momentum: LinReg end point of close − ½·[ ½·(Highest_L(high) + Lowest_L(low)) + EMA_L(close) ]
function lsma(series, n) {
  const sumX = n * (n - 1) / 2, sumXX = (n - 1) * n * (2 * n - 1) / 6;
  return sliding_window_function(series, n, values => {
    if (values.length < n || values.some(v => v === null || v === undefined || Number.isNaN(v))) return null;
    let sumY = 0, sumXY = 0;
    for (let x = 0; x < n; x += 1) { sumY += values[x]; sumXY += x * values[x]; }
    const slope = (n * sumXY - sumX * sumY) / (n * sumXX - sumX * sumX);
    return (sumY - slope * sumX) / n + slope * (n - 1);
  });
}
const donch = div(add(highest(high, L), lowest(low, L)), 2);
const basis = mult(add(donch, ema(close, L)), 0.5);
const hist  = lsma(sub(close, basis), L);

// Trend structure (spec: the bear side also requires close ≤ SMA50; the bull side does not)
const e8 = ema(close, 8), e13 = ema(close, 13), e21 = ema(close, 21), s50 = sma(close, 50);
const isBull = for_every(e8, e13, e21, (a, b, c) => a > b && b > c);
const isBear = for_every(e8, e13, e21, close, s50, (a, b, c, px, s) => a < b && b < c && px <= s);
const slopeUp   = for_every(e13, shift(e13, 1), e21, shift(e21, 1), (a, a1, b, b1) => a > a1 && b > b1);
const slopeDown = for_every(e13, shift(e13, 1), e21, shift(e21, 1), (a, a1, b, b1) => a < a1 && b < b1);
const idealBull = for_every(isBull, slopeUp, tier, (t, u, q) => t && u && q === 2);   // exactly the Mid tier
const idealBear = for_every(isBear, slopeDown, tier, (t, d, q) => t && d && q === 2);

// Fire: tier → 0 after ≥ minSqz consecutive in-squeeze bars (S1b-v2's taught event; operator ruling 2026-09-04)
const run = series_of(null);
for (let i = 0; i < tier.length; i += 1) {
  if (tier[i] === null) { run[i] = null; continue; }
  run[i] = tier[i] > 0 ? ((i > 0 && run[i - 1] !== null) ? run[i - 1] + 1 : 1) : 0;
}
const fired = for_every(tier, shift(tier, 1), shift(run, 1), (t, p, r) => t === 0 && p !== null && p > 0 && r !== null && r >= minSqz);

// Paint
const histColor = for_every(hist, shift(hist, 1), (m, p) => {
  if (m === null || p === null) return null;
  if (m >= 0) return m > p ? '#00e5ff' : '#1e40ff';   // cyan rising / blue falling
  return m > p ? '#ffd600' : '#ff1744';               // yellow rising / red falling
});
paint(hist, { name: 'Momentum', style: 'histogram', color: histColor });
const DOT = { 3: '#ff9100', 2: '#ff1744', 1: '#000000', 0: '#00c853' };
paint(tier.map(t => (t === null ? null : 0)), { name: 'Squeeze', style: 'dotted', thickness: 3, color: tier.map(t => (t === null ? null : DOT[t])) });
paint(horizontal_line(0), { name: 'Zero', color: 'gray', thickness: 1, hideInLegend: true });

// Signals for the Scanner and the Strategy Tester
register_signal(tier.map(t => t !== null && t > 0), 'In Squeeze (any tier)');
register_signal(tier.map(t => t === 2), 'Mid Tier (red)');
register_signal(idealBull, 'Ideal Bull');
register_signal(idealBear, 'Ideal Bear');
register_signal(fired, 'Fire (tier to 0 after 3+ bars)');
register_signal(for_every(fired, hist, (f, m) => f && m > 0), 'Fire Long');
register_signal(for_every(fired, hist, (f, m) => f && m < 0), 'Fire Short');
