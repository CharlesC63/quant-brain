"""Classify Squeeze Ultra dots (G/R/O/K) along the dot row of a thinkorswim screenshot and index them
in bars relative to the crosshair. Used for gate 2b-2 (2026-09-04). Coordinates assume the operator's
27_MainGrid layout at 3456x2234; the S factor rescales from the 2000-px view they were designed on."""
from PIL import Image
import numpy as np
S = 3456 / 2000.0
sc = lambda v: int(v * S)
def classify(px):
    r, g, b = [int(v) for v in px]
    if g > 170 and r < 120 and b < 120: return 'G'
    if r > 170 and g < 90 and b < 90: return 'R'
    if r > 170 and 100 <= g <= 200 and b < 90: return 'O'
    if r < 12 and g < 12 and b < 12: return 'K'
    return ' '
def read(path):
    a = np.asarray(Image.open(path).convert('RGB')); x0 = sc(18)
    pane = a[sc(778):sc(900), x0:sc(645)]
    band = a[sc(905):sc(1040), x0:sc(645)].astype(int)
    gray = (abs(band[:, :, 0] - band[:, :, 1]) < 8) & (abs(band[:, :, 1] - band[:, :, 2]) < 8) & (band[:, :, 0] > 90) & (band[:, :, 0] < 215)
    cx = int(gray.sum(axis=0).argmax())
    best = (0, 0)
    for y in range(pane.shape[0]):
        s = ''.join(classify(p) for p in pane[y]); n = sum(1 for i in range(1, len(s)) if s[i] != s[i - 1] and s[i] in 'GKRO')
        if n > best[0]: best = (n, y)
    y = best[1]; blobs = []
    for dy in range(-3, 4):
        s = ''.join(classify(p) for p in pane[y + dy]); cur = s[0]; st = 0
        for i, c in enumerate(s[1:] + ' ', 1):
            if c != cur:
                if cur in 'GKRO' and 6 <= i - st <= 16: blobs.append(((st + i) / 2, cur))
                cur = c; st = i
    blobs.sort(); merged = []
    for x, c in blobs:
        if merged and abs(merged[-1][0] - x) < 6: continue
        merged.append((x, c))
    xs = np.array([m[0] for m in merged]); d = np.diff(xs); pitch = float(np.median(d[d > 8]))
    pitch = 16.9 if abs(pitch - 16.9) < 4 else (33.8 if abs(pitch - 33.8) < 6 else pitch)
    return {int(round((x - cx) / pitch)): c for x, c in merged}
if __name__ == '__main__':
    import sys
    for p in sys.argv[1:]:
        seq = read(p); ks = sorted(seq); i0 = -ks[0]; s = ''.join(seq.get(k, '.') for k in range(ks[0], ks[-1] + 1))
        print(p, f'[{s[:i0]}|{s[i0]}|{s[i0+1:]}]')
