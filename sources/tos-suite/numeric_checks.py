import numpy as np
rng = np.random.default_rng(7)

print("=== 1. KAMA unseeded-recursion impact (Study 1) ===")
# thinkScript: unseeded recursive def -> kama[1] == 0 on bar 1, so IsNaN(kama[1]) never true.
# kama starts at sc*spy instead of spy. Simulate SPY ~620 with daily noise.
n = 400
spy = 620 + np.cumsum(rng.normal(0, 3, n))
def kama_series(seed_mode):
    er_len, fast, slow = 10, 2, 30
    fastSC, slowSC = 2/(fast+1), 2/(slow+1)
    k = np.zeros(n)
    for i in range(n):
        if i < er_len:
            er = 0.0
        else:
            num = abs(spy[i]-spy[i-er_len])
            den = sum(abs(spy[i-j]-spy[i-j-1]) for j in range(er_len))
            er = num/den if den>1e-7 else 0
        sc = (er*(fastSC-slowSC)+slowSC)**2
        prev = (spy[0] if i==0 else k[i-1]) if seed_mode=='correct' else (0.0 if i==0 else k[i-1])
        k[i] = prev + sc*(spy[i]-prev)
    return k
k_bug = kama_series('tos_actual')  # starts from 0
k_fix = kama_series('correct')
for bar in [5, 20, 50, 100, 200]:
    print(f"  bar {bar:3d}: buggy KAMA={k_bug[bar]:8.2f} correct={k_fix[bar]:8.2f} err={k_bug[bar]-k_fix[bar]:+9.2f}")

print("\n=== 2. VIX percentile early-history ceiling (Study 1) ===")
# fold counts NaN (missing) history as 0 -> pctile <= bars_available/252
for bars in [50, 100, 169, 227, 252]:
    print(f"  {bars:3d} daily bars of history: max possible pctile = {bars/252:.3f}"
          f"  (volEnter .67 reachable: {bars/252>0.67}, crisis .90 reachable: {bars/252>=0.90})")

print("\n=== 3. Expected-move annualization (Study 7) ===")
S, v = 6200, 15.0
em252 = S*(v/100)*np.sqrt(1/252)
em365 = S*(v/100)*np.sqrt(1/365)
print(f"  SPX {S}, VIX1D {v}: EM(sqrt252)={em252:.1f} pts, EM(sqrt365)={em365:.1f} pts, ratio={em252/em365:.4f} (+{(em252/em365-1)*100:.1f}%)")

print("\n=== 4. VWAP variance identity (Study 8) ===")
tp = rng.normal(500, 2, 500); vol = rng.integers(1000, 50000, 500).astype(float)
vwap = np.sum(vol*tp)/np.sum(vol)
var_formula = np.sum(vol*tp**2)/np.sum(vol) - vwap**2
var_direct = np.sum(vol*(tp-vwap)**2)/np.sum(vol)
print(f"  E[x2]-E[x]^2 = {var_formula:.6f}  direct weighted var = {var_direct:.6f}  match: {np.isclose(var_formula, var_direct)}")

print("\n=== 5. ER / efficiency ratio bounds (Study 1) ===")
# trending series -> ER ~1; noise -> ER ~ small
trend = np.arange(100.0); noise = rng.normal(0,1,100).cumsum()*0 + rng.normal(0,1,100)+100
def er_calc(x):
    num = abs(x[-1]-x[-11]); den = sum(abs(x[-j]-x[-j-1]) for j in range(1,11)); return num/den
print(f"  pure trend ER={er_calc(trend):.3f} (expect 1.0), pure noise ER={er_calc(noise):.3f} (expect <<1)")

print("\n=== 6. Z-score composite sanity (Studies 3/4/5) ===")
x = rng.normal(0, 400, 1000)
z = (x - x.mean())/x.std()
print(f"  z mean={z.mean():.3f} std={z.std():.3f}; averaging 3 correlated z's keeps sigma-unit scale (corr=1 -> std 1, corr=0 -> std {np.sqrt(1/3):.2f})")

print("\n=== 7. MAG7 default cap-weight sum (Study 5) ===")
w = [20.1,12.7,22.5,11.8,19.7,6.6,6.6]
print(f"  sum = {sum(w):.1f}")
