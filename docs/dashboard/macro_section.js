(function(){
  const $ = s => document.querySelector(s); const NS = 'http://www.w3.org/2000/svg';
  const el = (t, a, p) => { const e = document.createElementNS(NS, t); for (const k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; };
  const D = MACRO.dates, S = MACRO.series; const NALL = D.length; let range = 'all', hov = NALL - 1;
  const fmt = (v, d) => v == null ? '—' : Number(v).toFixed(d == null ? 2 : d); const pct = (v, d) => v == null ? '—' : (100 * v).toFixed(d == null ? 1 : d) + '%';
  const ma = (arr, n) => arr.map((v, i) => { if (i < n - 1) return null; let s = 0, c = 0; for (let k = i - n + 1; k <= i; k++) { if (arr[k] == null) return null; s += arr[k]; c++; } return s / c; });
  S.pct50_ma200 = ma(S.pct50, 200);
  const CHARTS = [
    { t: 'VIX', sub: 'CBOE · playbook lines 20 / 25 / 35', s: [['VIX', 'var(--accent)']], refs: [20, 25, 35] },
    { t: 'VIX ÷ VIX3M', sub: 'above 1 = backwardation (S4 vix_ratio)', s: [['vix_ratio', 'var(--accent)']], refs: [1.0], d: 3 },
    { t: 'VVIX', sub: 'CBOE vol of VIX', s: [['VVIX', 'var(--accent)']] },
    { t: 'SKEW', sub: 'CBOE SKEW index', s: [['SKEW', 'var(--accent)']] },
    { t: 'SPY', sub: 'split-adjusted close · EMA 21 dashed', s: [['SPY', 'var(--accent)'], ['SPY_e21', 'var(--muted)', '4 3']] },
    { t: 'QQQ', sub: 'close · EMA 21', s: [['QQQ', 'var(--accent)'], ['QQQ_e21', 'var(--muted)', '4 3']] },
    { t: 'IWM', sub: 'close · EMA 21', s: [['IWM', 'var(--accent)'], ['IWM_e21', 'var(--muted)', '4 3']] },
    { t: 'TLT · IEF (10-year stand-ins)', sub: 'TLT solid · IEF dashed, right scale', s: [['TLT', 'var(--c3)'], ['IEF', 'var(--c3)', '4 3', 'r']] },
    { t: 'UUP (dollar stand-in)', sub: 'Invesco DB US Dollar Bullish', s: [['UUP', 'var(--c2)']] },
    { t: 'HYG', sub: 'high-yield credit (Sam\'s list)', s: [['HYG', 'var(--c2)']] },
    { t: 'GLD', sub: 'gold', s: [['GLD', 'var(--c3)']] },
    { t: 'SPY distance to Zero Gamma', sub: '% of spot; sign = dealer gamma regime (S2 v2)', s: [['dist_zg', 'var(--accent)']], refs: [0] },
    { t: 'Breadth · % above 50-day and 200-day', sub: 'universe · 50-day solid, 200-day dashed · 200-period average of the 50-day line dotted (rotation trigger)', s: [['pct50', 'var(--accent)'], ['pct200', 'var(--accent)', '4 3'], ['pct50_ma200', 'var(--muted)', '2 2']], refs: [0.5], p: true },
    { t: 'Advance–decline line', sub: 'cumulative advances − declines, universe, from 2016-07', s: [['ad_line', 'var(--accent)']], d: 0 },
    { t: 'TRIN (daily, universe)', sub: '(adv ÷ dec) ÷ (up-volume ÷ down-volume) · 1 = neutral · > 1 selling pressure', s: [['trin', 'var(--accent)']], refs: [1.0], d: 2, clip: [0, 4] },
    { t: 'New 52-week highs − lows', sub: 'share of the universe at a 252-day closing high minus share at a low', s: [['nhnl', 'var(--accent)']], refs: [0], p: true },
    { t: 'Average realized correlation to SPY', sub: '252-day, mean over the universe · a realized stand-in for COR1M', s: [['corr', 'var(--c2)']], d: 3 },
    { t: 'Universe IV percentile · IV−RV gap', sub: 'medians over the universe · IV percentile (1y) solid · IV−RV gap 30d dashed, right scale', s: [['ivp', 'var(--accent)'], ['ivrv', 'var(--c3)', '4 3', 'r']], p: true },
  ];
  function bounds() { const n = range === 'all' ? NALL : range === '3y' ? 756 : range === '1y' ? 252 : 126; return [Math.max(0, NALL - n), NALL - 1]; }
  function drawStrips() { const box = $('#macroStrips'); box.innerHTML = ''; const [a, b] = bounds(); const n = b - a + 1; const W = 1100, H = 54, m = { l: 8, r: 8 }; const svg = el('svg', { viewBox: '0 0 ' + W + ' ' + H, role: 'img' }, box); const x = i => m.l + (i - a) / n * (W - m.l - m.r); const w = Math.max(0.6, (W - m.l - m.r) / n);
    const vc = ['var(--good)', 'var(--warn)', 'var(--crit)', '#5B1A1A'];
    for (let i = a; i <= b; i++) { const vb = S.vix_bucket[i]; if (vb != null) el('rect', { x: x(i), y: 2, width: w + 0.2, height: 14, fill: vc[vb] }, svg); const g = S.gamma[i]; if (g != null) el('rect', { x: x(i), y: 20, width: w + 0.2, height: 14, fill: g > 0 ? 'var(--pos)' : 'var(--neg)' }, svg); const r = S.vix_ratio[i]; if (r != null && r > 1) el('rect', { x: x(i), y: 38, width: w + 0.2, height: 14, fill: 'var(--ink-2)' }, svg); }
    ['VIX', 'γ', 'term'].forEach((s, k) => { const t = el('text', { x: W - 2, y: 13 + 18 * k, 'text-anchor': 'end', class: 'tsmall' }, svg); t.textContent = s; });
    el('line', { x1: x(hov), x2: x(hov), y1: 0, y2: H, stroke: 'var(--ink)', 'stroke-width': 1 }, svg); hoverable(svg, a, n, W, m); }
  function hoverable(svg, a, n, W, m) { svg.style.cursor = 'crosshair'; svg.addEventListener('mousemove', e => { const r = svg.getBoundingClientRect(); const px = (e.clientX - r.left) * W / r.width; const i = a + Math.max(0, Math.min(n - 1, Math.round((px - m.l) / (W - m.l - m.r) * n))); if (i !== hov) { hov = i; renderAll(false); } }); }
  function drawChart(c, host) { host.innerHTML = ''; const [a, b] = bounds(); const n = b - a + 1; const W = 360, H = 150, m = { t: 8, r: c.s.some(s => s[3] === 'r') ? 40 : 34, b: 18, l: 8 }; const svg = el('svg', { viewBox: '0 0 ' + W + ' ' + H, role: 'img' }, host);
    const x = i => m.l + (i - a + 0.5) / n * (W - m.l - m.r);
    const scale = side => { const keys = c.s.filter(s => (s[3] || 'l') === side).map(s => s[0]); if (!keys.length) return null; let vals = []; keys.forEach(k => { for (let i = a; i <= b; i++) { let v = S[k][i]; if (v == null) continue; if (c.clip) v = Math.min(c.clip[1], Math.max(c.clip[0], v)); vals.push(v); } }); if (side === 'l' && c.refs) c.refs.forEach(r => vals.push(r)); if (!vals.length) return null; let lo = Math.min(...vals), hi = Math.max(...vals); if (hi === lo) hi = lo + 1; const p = (hi - lo) * 0.06; lo -= p; hi += p; return { lo, hi, y: v => m.t + (hi - v) / (hi - lo) * (H - m.t - m.b) }; };
    const L = scale('l'), R = scale('r'); const ax = el('g', { class: 'axis' }, svg);
    if (L) { [L.lo + (L.hi - L.lo) * 0.1, (L.lo + L.hi) / 2, L.hi - (L.hi - L.lo) * 0.1].forEach(v => { el('line', { x1: m.l, x2: W - m.r, y1: L.y(v), y2: L.y(v), class: 'gridline' }, ax); const t = el('text', { x: W - m.r + 4, y: L.y(v) + 3.5 }, ax); t.textContent = c.p ? pct(v, 0) : Number(v).toFixed(c.d == null ? (Math.abs(v) >= 100 ? 0 : 1) : c.d); }); }
    (c.refs || []).forEach(r => { if (!L || r < L.lo || r > L.hi) return; el('line', { x1: m.l, x2: W - m.r, y1: L.y(r), y2: L.y(r), class: 'refline' }, svg); });
    c.s.forEach(s => { const sc = (s[3] || 'l') === 'r' ? R : L; if (!sc) return; let p = ''; for (let i = a; i <= b; i++) { let v = S[s[0]][i]; if (v == null) { continue; } if (c.clip) v = Math.min(c.clip[1], Math.max(c.clip[0], v)); p += (p ? ' L' : 'M') + x(i).toFixed(1) + ',' + sc.y(v).toFixed(1); } if (p) el('path', { d: p, fill: 'none', stroke: s[1], 'stroke-width': 1.3, 'stroke-dasharray': s[2] || 'none' }, svg); });
    let lastY = null; for (let i = a; i <= b; i++) { const y = D[i].slice(0, 4); if (y !== lastY) { if (lastY !== null) { el('line', { x1: x(i), x2: x(i), y1: m.t, y2: H - m.b, class: 'gridline' }, ax); if (n < 1300 || y.endsWith('0') || y.endsWith('5') || range !== 'all') { const t = el('text', { x: x(i) + 2, y: H - 5 }, ax); t.textContent = range === 'all' ? y : D[i].slice(2, 7); } } lastY = y; } }
    el('line', { x1: x(hov), x2: x(hov), y1: m.t, y2: H - m.b, stroke: 'var(--ink)', 'stroke-width': 1, opacity: 0.8 }, svg);
    const v0 = S[c.s[0][0]][hov]; const lab = el('text', { x: m.l + 2, y: m.t + 10, class: 'dlabel' }, svg); lab.textContent = c.s.map(s => { const v = S[s[0]][hov]; return v == null ? '—' : c.p ? pct(v, 1) : Number(v).toFixed(c.d == null ? (Math.abs(v) >= 100 ? 1 : 2) : c.d); }).join(' · ');
    hoverable(svg, a, n, W, m); }
  function renderAll(rebuild) { const grid = $('#macroGrid'); if (rebuild || !grid.children.length) { grid.innerHTML = ''; CHARTS.forEach((c, k) => { const d = document.createElement('div'); d.className = 'chart'; d.innerHTML = '<div class="ct"><h3>' + c.t + '</h3><span class="sub">' + c.sub + '</span></div><div class="mc" data-k="' + k + '"></div>'; grid.appendChild(d); }); }
    CHARTS.forEach((c, k) => drawChart(c, grid.querySelector('[data-k="' + k + '"]'))); drawStrips();
    const g = S.gamma[hov], vb = S.vix_bucket[hov], vr = S.vix_ratio[hov];
    const regime = (vb == null ? '' : ['VIX below 20', 'VIX 20–25', 'VIX 25–35', 'VIX above 35 (S4 row 13)'][vb]) + (g == null ? '' : ' · ' + (g > 0 ? 'positive' : 'negative') + ' dealer gamma on SPY') + (vr == null ? '' : ' · ' + (vr > 1 ? 'backwardation' : 'contango') + ' (VIX/VIX3M ' + fmt(vr, 2) + ')');
    $('#macroNote').textContent = D[hov] + ' · ' + regime;
    $('#macroRead').innerHTML = '<b>' + D[hov] + '</b> — ' + regime + '<br>VIX ' + fmt(S.VIX[hov], 2) + ' · VIX3M ' + fmt(S.VIX3M[hov], 2) + ' · VVIX ' + fmt(S.VVIX[hov], 1) + ' · SKEW ' + fmt(S.SKEW[hov], 1) + '<br>SPY ' + fmt(S.SPY[hov]) + ' · QQQ ' + fmt(S.QQQ[hov]) + ' · IWM ' + fmt(S.IWM[hov]) + ' · TLT ' + fmt(S.TLT[hov]) + ' · IEF ' + fmt(S.IEF[hov]) + ' · UUP ' + fmt(S.UUP[hov]) + ' · HYG ' + fmt(S.HYG[hov]) + ' · GLD ' + fmt(S.GLD[hov]) + '<br>Zero Gamma ' + fmt(S.zg[hov]) + ' (' + fmt(S.dist_zg[hov], 1) + '% from spot)<br>Breadth: ' + fmt(S.n[hov], 0) + ' names · adv ' + fmt(S.adv[hov], 0) + ' / dec ' + fmt(S.dec[hov], 0) + ' · TRIN ' + fmt(S.trin[hov], 2) + ' · above 50-day ' + pct(S.pct50[hov], 0) + ' · above 200-day ' + pct(S.pct200[hov], 0) + ' · new highs ' + pct(S.nh[hov], 1) + ' / lows ' + pct(S.nl[hov], 1) + '<br>Avg realized corr to SPY ' + fmt(S.corr[hov], 3) + ' · universe IV percentile ' + pct(S.ivp[hov], 0) + ' · IV−RV gap ' + pct(S.ivrv[hov], 1) + '<br><span style="color:var(--muted)">Built ' + MACRO.meta.built + ' · last date ' + MACRO.meta.last + ' · CBOE runs a week past the bars; strikes-based fields end 2026-06-24.</span>'; }
  document.querySelectorAll('[data-range]').forEach(b => b.addEventListener('click', () => { document.querySelectorAll('[data-range]').forEach(q => q.setAttribute('aria-pressed', 'false')); b.setAttribute('aria-pressed', 'true'); range = b.dataset.range; const [a, bb] = bounds(); if (hov < a) hov = bb; renderAll(true); }));
  renderAll(true);
})();
