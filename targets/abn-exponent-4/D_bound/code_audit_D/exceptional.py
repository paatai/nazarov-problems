# Curated by Paata Ivanisvili
# The sets T of audit O1 for which neither (F) nor (H') held with the old bounds, now with Theorem 1 for all groupings into consecutive clusters; then a new search with (F), (H') and the new bounds only.
import itertools, math, sys, time, numpy as np
from martin import Martin
from bound import *
def new_bounds(T, taus=16):
    n = len(T); me = [b-a for a, b in T]; beta = [9.]*n; pairs = []
    for cut in itertools.product((0, 1), repeat=n-1):
        C = [[0]]
        for i in range(1, n): C.append([i]) if cut[i-1] else C[-1].append(i)
        if len(C) < 2: continue
        C.sort(key=lambda c: T[c[0]][0]-T[c[-1]][1]); K = [[(T[c[0]][0], T[c[-1]][1])] for c in C]; A = partA(K); M = levels(K)[2]; h1 = K[0][0][1]-K[0][0][0]; Bb = min(partB(K, float(t)) for t in np.linspace(0, M, taus)); fD = factorD(K); pairs.append((h1-M, Bb))
        for j, c in enumerate(C):
            m = sum(me[i] for i in c); h = K[j][0][1]-K[j][0][0]; As = m/2 if len(c) <= 2 else min(h/2, 4*math.log(2)/math.pi*m); v = min(As*fD, min(A[j-1], Bb) if j else (h1-M)/2+Bb)
            for i in c: beta[i] = min(beta[i], v)
    for i in range(n):
        for j in range(i, n): pairs.append((T[j][1]-T[i][0], max([0.]+[beta[k] for k in range(n) if k < i or k > j])))
    return beta, pairs
def Fval(T, beta):                                  # condition (F): min over B of max over x of u_B + E l~
    n = len(T); best = 9
    for i in range(n):
        for j in range(i, n):
            al, be = T[i][0], T[j][1]; l = be-al; out = [beta[k] for k in range(n) if k < i or k > j]
            if out and max(out) > .5: continue
            a = l*(np.arange(1, 200)/200); b = l-a; v = np.sqrt(a*b)
            for side in (1, -1):
                ks = range(j+1, n) if side == 1 else range(i-1, -1, -1); A, B_ = (a, b) if side == 1 else (b, a); prev = 0
                for k in ks: far = T[k][1]-be if side == 1 else al-T[k][0]; F = 2/np.pi*np.arctan(np.sqrt(A*far/(B_*(far+l)))); mx = max(beta[q] for q in (range(k, n) if side == 1 else range(k, -1, -1))); v = v+(F-prev)*mx; prev = F
            best = min(best, v.max())
    return best
def margin(T): be, P = new_bounds(T); d = 1-2*Martin(T).max(); h = min(1-(1-2*b)/k for k, b in P if k > 0); f = Fval(T, be); return max(d-h, .5-f), d-h, .5-f, d
norm = lambda T: [(a/sum(q-p for p, q in T), b/sum(q-p for p, q in T)) for a, b in T]
if __name__ == '__main__':
    for T in ([(0., .037), (.088, .2484), (.269, .2984), (.3176, .3292), (.5819, 1.3435)], [(0., .8125), (1.0014, 1.1194), (1.16, 1.2203), (1.243, 1.2524)], [(0., .8263), (1.045, 1.1056), (1.1518, 1.2157), (1.2246, 1.2739)], [(0., .8822), (1.003, 1.0261), (1.0536, 1.1483)], [(0., .0517), (.061, .1115), (.1986, .2071), (.2401, 1.1295)]):
        m = margin(norm(T)); print(f'O1 set with {len(T)} components: d-h = {m[1]:.4f}, 1/2-F = {m[2]:.4f}, d = {m[3]:.4f}: {"covered" if m[0] >= 0 else "NOT covered"}')
    rng = np.random.default_rng(5); t0 = time.time(); best = (9,); cnt = 0
    while time.time()-t0 < float(sys.argv[1]):
        n = int(rng.integers(3, 6)); l = np.exp(rng.uniform(-4, 0, n)); g = np.exp(rng.uniform(-7, 0, n-1)); bld = lambda l, g: [(float(np.r_[0, np.cumsum(l/l.sum())][i]+g[:i].sum()), float(np.cumsum(l/l.sum())[i]+g[:i].sum())) for i in range(n)]; cur = margin(bld(l, g))
        for it in range(90):
            l2, g2 = l*np.exp(rng.normal(0, .25, n)), g*np.exp(rng.normal(0, .25, n-1)); m = margin(bld(l2, g2)); cnt += 1
            if m[0] < cur[0]: cur, l, g = m, l2, g2
        r = cur[0]/cur[3] if cur[3] > 0 else 9
        if cur[0] < best[0]: best = cur; print(f'{time.time()-t0:.0f} s, {cnt} sets: margin {cur[0]:.5f} (d-h = {cur[1]:.5f}, 1/2-F = {cur[2]:.5f}), d = {cur[3]:.5f}, T = {[(round(a, 4), round(b, 4)) for a, b in bld(l, g)]}', flush=True)
