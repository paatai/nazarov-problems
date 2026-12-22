# Curated by Paata Ivanisvili
"""Floating point table (evidence only): for windows (d,D)
  sdp   = largest lam that the dimension-free certificates of this folder can reach (optimum of the semidefinite program),
  up    = smallest quotient found among f = Y_l(x) g(|x|^2/2) on R^m (Y_l harmonic of degree l, all m <= 60, l <= d), an upper bound for the best dimension-free constant,
  line  = smallest quotient of functions of one variable (local optimization)."""
import sys, time
import numpy as np
from math import lgamma, sqrt
from scipy.optimize import minimize
from sdp import solve_sdp
rng = np.random.default_rng(2)
def opt(B, W, lev, st=12):
    B = B / np.array([((b ** 4) @ W) ** .25 for b in B])[:, None]
    def F(c):
        f = c @ B; g = (c * lev) @ B; f2 = f * f * W; N = (f2 * f) @ g; De = (f2 * f) @ f
        return N / De, (B @ (3 * f2 * g) + lev * (B @ (f2 * f))) / De - N / De ** 2 * 4 * (B @ (f2 * f))
    b = 1e9
    for k in range(st):
        c = rng.normal(size=len(lev)); 
        if k == 0: c = np.eye(len(lev))[0]
        r = minimize(F, c / np.linalg.norm(c), jac=True, method='L-BFGS-B', options={'maxiter': 800, 'ftol': 1e-14}); b = min(b, r.fun)
    return b
def line(d, D):
    x, w = np.polynomial.hermite_e.hermegauss(2 * D + 1); w = w / w.sum(); H = [np.ones_like(x), x]
    for n in range(1, D): H.append((x * H[n] - sqrt(n) * H[n - 1]) / sqrt(n + 1))
    return opt(np.array(H[d:D + 1]), w, np.arange(d, D + 1.0), 25)
def rad(d, D, m, l):
    from scipy.special import roots_genlaguerre
    n0 = (d - l + 1) // 2; n1 = (D - l) // 2
    if n1 < n0: return 1e9
    s, w = roots_genlaguerre(2 * n1 + 2, m / 2 - 1 + 2 * l); w = w / w.sum(); al = m / 2 - 1 + l
    L = [np.ones_like(s), 1 + al - s]
    for n in range(1, n1): L.append(((2 * n + 1 + al - s) * L[n] - (n + al) * L[n - 1]) / (n + 1))
    return opt(np.array(L[n0:n1 + 1]), w, np.array([2.0 * n + l for n in range(n0, n1 + 1)]), 6)
def up(d, D):
    b = (1e9, None)
    for l in range(0, d + 1):
        for m in list(range(1, 13)) + [16, 20, 30, 40, 60]:
            if m == 1 and l > 1: continue
            v = rad(d, D, m, l)
            if v < b[0] - 1e-9: b = (v, (m, l))
    return b
if __name__ == '__main__':
    L = [(1, 3), (2, 4), (3, 5), (4, 6), (5, 7), (6, 8), (7, 9), (8, 10), (1, 5), (2, 6), (3, 7), (4, 8), (5, 9), (6, 10), (1, 7), (2, 8), (3, 9), (4, 10), (1, 9), (2, 10), (1, 11), (9, 11), (10, 12)]
    print('  d  D     sdp       up (m,l)            line      sdp/line  up/line    sdp/d    up/d', flush=True)
    for d, D in L:
        t0 = time.time(); st, s, _, _ = solve_sdp(d, D); u = up(d, D); li = line(d, D)
        print('%3d %2d  %.5f  %.5f %-9s  %.5f   %.4f    %.4f    %.4f   %.4f   %s %.0fs' % (d, D, s, u[0], u[1], li, s / li, u[0] / li, s / d, u[0] / d, st, time.time() - t0), flush=True)
