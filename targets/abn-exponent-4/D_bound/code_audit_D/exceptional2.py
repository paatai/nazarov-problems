# Curated by Paata Ivanisvili
# Search as in exceptional.py, but a set is also "good" if it satisfies the reach conditions quoted from weighted_reflection.md (black box, not audited here).
import sys, time, numpy as np
from exceptional import margin
rng = np.random.default_rng(int(sys.argv[1])); lim = float(sys.argv[2]); t0 = time.time(); best = (9,); cnt = 0; neg = 0
def reach(T):
    n = len(T); best = -9
    for i, (a, b) in enumerate(T):
        l = b-a; eR, eL = T[-1][1]-b, a-T[0][0]; c = [l/2-eR-eL/2, l/2-eL-eR/2]
        if i < n-1: c.append(l+2*(T[i+1][0]-b)-3*eR)
        if i > 0: c.append(l+2*(a-T[i-1][1])-3*eL)
        best = max(best, min(c))
    return best
def val(T): r = reach(T); return (1+r, 0, 0, 1) if r >= 0 else margin(T)
def bld(l, g): l = l/l.sum(); c = np.cumsum(l); G = np.r_[0, np.cumsum(g)]; return [(float(c[i]-l[i]+G[i]), float(c[i]+G[i])) for i in range(len(l))]
while time.time()-t0 < lim:
    n = int(rng.integers(3, 7)); l = np.exp(rng.uniform(-4, 0, n)); g = np.exp(rng.uniform(-7, .3, n-1)); cur = val(bld(l, g))
    for it in range(100):
        l2, g2 = l*np.exp(rng.normal(0, .25, n)), g*np.exp(rng.normal(0, .25, n-1)); m = val(bld(l2, g2)); cnt += 1
        if m[0] < cur[0]: cur, l, g = m, l2, g2
    if cur[0] < 0: neg += 1
    if cur[0] < best[0]: best = cur; print(f'{time.time()-t0:.0f} s, {cnt} sets: margin {cur[0]:.5f} (d-h = {cur[1]:.5f}, 1/2-F = {cur[2]:.5f}), d = {cur[3]:.5f}, T = {[(round(a, 4), round(b, 4)) for a, b in bld(l, g)]}', flush=True)
print(f'{cnt} sets, {neg} local searches ended with a negative margin')
