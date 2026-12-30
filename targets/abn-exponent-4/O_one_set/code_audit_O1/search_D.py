# Curated by Paata Ivanisvili
# Own search: sets T for which neither (H') d(T) >= h(T) nor (F) holds with the bounds (B1) (all fillings) and pairs (P1), (P2).  margin(T) = max(d-h, 1/2 - value of (F)).
import sys, time, math, numpy as np
from check_thm21 import info
rng = np.random.default_rng(int(sys.argv[1])); t0 = time.time(); lim = float(sys.argv[2])
def Fval(T, beta):
    n = len(T); best = 9
    for i in range(n):
        for j in range(i, n):
            al, be = T[i][0], T[j][1]; l = be-al; out = [beta[k] for k in range(n) if k < i or k > j]
            if out and max(out) > .5: continue
            a = l*(np.arange(1, 200)/200); b = l-a; v = np.sqrt(a*b)
            for side in (1, -1):
                ks = range(j+1, n) if side == 1 else range(i-1, -1, -1); A, B_ = (a, b) if side == 1 else (b, a); prev = 0
                for k in ks:
                    far = T[k][1]-be if side == 1 else al-T[k][0]; F = 2/np.pi*np.arctan(np.sqrt(A*far/(B_*(far+l)))); mx = max(beta[q] for q in (range(k, n) if side == 1 else range(k, -1, -1))); v = v+(F-prev)*mx; prev = F
            best = min(best, v.max())
    return best
def build(l, g): l = l/l.sum(); T = []; y = 0; [T.append((float(y+(g[i-1] if i else 0)), float(y := y+(g[i-1] if i else 0)+l[i]))) for i in range(len(l))]; return T
def margin(l, g): T = build(l, g); I = info(T); f = Fval(T, I['beta']); return max(I['d']-I['h'], .5-f), I['d']-I['h'], .5-f, I['d'], T
best = (9,)
while time.time()-t0 < lim:
    n = int(rng.integers(3, 6)); l = np.exp(rng.uniform(-4, 0, n)); g = np.exp(rng.uniform(-5, 0, n-1)); cur = margin(l, g)
    for it in range(60):
        if time.time()-t0 > lim: break
        l2 = l*np.exp(rng.normal(0, .3, n)); g2 = g*np.exp(rng.normal(0, .3, n-1)); m = margin(l2, g2)
        if m[0] < cur[0]: cur, l, g = m, l2, g2
    if cur[0] < best[0]: best = cur; print(f'{time.time()-t0:.0f} s, n={n}: margin {cur[0]:.4f} (d-h = {cur[1]:.4f}, 1/2-F = {cur[2]:.4f}), d = {cur[3]:.4f}, T =', [(round(a, 4), round(b, 4)) for a, b in cur[4]], flush=True)
