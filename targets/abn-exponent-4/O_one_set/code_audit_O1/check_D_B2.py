# Curated by Paata Ivanisvili
# The exceptional sets of search_D.py again, now also with the cluster bound (25.1) for all partitions into consecutive clusters (A*_+(C) <= |C|/2 for at most two components, else min(|hull C|/2, (4 log 2/pi)|C|)), before and after filling gaps.
import itertools, math, sys, numpy as np
sys.argv = ['x', '1', '0']
from check_thm21 import universal, hull
from search_D import Fval
from martin import Martin
from rfun import Rfun
def beta2(T):
    beta, P = universal(T); n = len(T); me = [b-a for a, b in T]
    for cut in itertools.product((0, 1), repeat=n-1):
        C = [[0]]
        for i in range(1, n): C.append([i]) if cut[i-1] else C[-1].append(i)
        if len(C) < 2: continue
        H = [(T[c[0]][0], T[c[-1]][1]) for c in C]; h = sorted((b-a for a, b in H), reverse=True); g = min(H[i+1][0]-H[i][1] for i in range(len(H)-1)); R = Rfun(h[0]-h[1], h[1], g)
        for c, (a, b) in zip(C, H):
            m = sum(me[i] for i in c); k = len(c); A = m/2 if k <= 2 else min((b-a)/2, 4*math.log(2)/math.pi*m)
            for i in c: beta[i] = min(beta[i], A*R)
    for i in range(n):
        for j in range(i, n): P.append((T[j][1]-T[i][0], max([0.]+[beta[k] for k in range(n) if k < i or k > j])))
    return beta, P
if __name__ == '__main__':
    for T in ([(0.0, 0.8822), (1.003, 1.0261), (1.0536, 1.1483)], [(0.0, 0.0517), (0.061, 0.1115), (0.1986, 0.2071), (0.2401, 1.1295)], [(0.0, 0.8307), (0.8312, 0.8619), (0.9005, 0.9159), (1.0453, 1.0717), (1.0843, 1.1812)]):
        s = sum(b-a for a, b in T); T = [(a/s, b/s) for a, b in T]; be, P = beta2(T); d = 1-2*Martin(T).max(); hh, k, b = min((1-(1-2*b)/k, k, b) for k, b in P if k > 0); print(f'd = {d:.4f}, h = {hh:.4f} (kappa={k:.4f}, beta={b:.4f}), d-h = {d-hh:.4f}; value of (F) = {Fval(T, be):.4f}; beta_i = {[round(float(x), 4) for x in be]}, |K_i|/2 = {[round((b-a)/2, 4) for a, b in T]}')
