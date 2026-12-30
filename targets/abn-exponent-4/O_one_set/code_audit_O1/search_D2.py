# Curated by Paata Ivanisvili
# Search for sets T that are not covered by: (F), (H') with (B1), (B2), (P1), (P2), nor by the reach conditions quoted from weighted_reflection.md (used as a black box, not audited here).
import sys, time, numpy as np
seed, lim = int(sys.argv[1]), float(sys.argv[2])
from check_D_B2 import beta2, Fval
from martin import Martin
rng = np.random.default_rng(seed); t0 = time.time()
def reach(T):
    n = len(T); best = -9
    for i, (a, b) in enumerate(T):
        l = b-a; eR, eL = T[-1][1]-b, a-T[0][0]; c = [l/2-eR-eL/2, l/2-eL-eR/2]
        if i < n-1: c.append(l+2*(T[i+1][0]-b)-3*eR)
        if i > 0: c.append(l+2*(a-T[i-1][1])-3*eL)
        best = max(best, min(c))
    return best
def build(l, g): l = l/l.sum(); T = []; y = 0; [T.append((float(y+(g[i-1] if i else 0)), float(y := y+(g[i-1] if i else 0)+l[i]))) for i in range(len(l))]; return T
def margin(l, g):
    T = build(l, g); r = reach(T)
    if r >= 0: return (1+r, 0, 0, 0, T)
    be, P = beta2(T); d = 1-2*Martin(T).max(); h = min(1-(1-2*b)/k for k, b in P if k > 0); f = Fval(T, be); return max(d-h, .5-f), d-h, .5-f, d, T
best = (9,); cnt = 0
while time.time()-t0 < lim:
    n = int(rng.integers(3, 6)); l = np.exp(rng.uniform(-4, 0, n)); g = np.exp(rng.uniform(-6, 0, n-1)); cur = margin(l, g); cnt += 1
    for it in range(70):
        if time.time()-t0 > lim: break
        l2 = l*np.exp(rng.normal(0, .25, n)); g2 = g*np.exp(rng.normal(0, .25, n-1)); m = margin(l2, g2); cnt += 1
        if m[0] < cur[0]: cur, l, g = m, l2, g2
    if cur[0] < best[0]: best = cur; print(f'{time.time()-t0:.0f} s, {cnt} sets, n={n}: margin {cur[0]:.4f} (d-h = {cur[1]:.4f}, 1/2-F = {cur[2]:.4f}), d = {cur[3]:.4f}, T =', [(round(a, 4), round(b, 4)) for a, b in cur[4]], flush=True)
