# Curated by Paata Ivanisvili
# Exact d(K), L(K) for polytopes K = conv{+-w_i} in R^m, m = 2, 3, 4 (normalizations; L >= 1/d; size of L - 1).
# d(K) = min_b max_i <b,|w_i|>;  for a >= 0: lambda(a) = min_tau max{ <a,x> : x >= 0, |<tau x, w_i>| <= 1 for all i }.
import itertools
import numpy as np
from scipy.optimize import linprog, minimize
rng = np.random.default_rng(7)

def simplex_dirs(m, k):
    pts = [np.array(p, float) for p in itertools.product(range(k + 1), repeat=m) if sum(p) == k]
    return [np.sqrt(p / k) for p in pts]            # squares form a grid of the simplex

def dK(W, grid):
    A = np.abs(W)
    f = lambda b: (A @ np.abs(b)).max() / np.linalg.norm(b)
    vals = [f(b) for b in grid]
    best, arg = min(vals), grid[int(np.argmin(vals))]
    for i in np.argsort(vals)[:12]:
        r = minimize(lambda b: f(b), grid[i] + 1e-9, method='Nelder-Mead', options=dict(xatol=1e-9, fatol=1e-11, maxiter=4000))
        if r.fun < best: best, arg = r.fun, np.abs(r.x) / np.linalg.norm(r.x)
    return best, arg

def lam(W, a):
    m = len(a); out = np.inf
    for s in itertools.product((1.0, -1.0), repeat=m - 1):
        t = np.array((1.0,) + s)
        M = W * t
        r = linprog(-a, A_ub=np.vstack([M, -M]), b_ub=np.ones(2 * len(W)), bounds=[(0, None)] * m, method='highs')
        out = min(out, -r.fun if r.status == 0 else np.inf)
    return out

def LK(W, grid, b0):
    # lambda(b0) >= 1/d for the minimizing b0, so b0 belongs to the grid
    grid = grid + [b0]
    vals = [(lam(W, a), i) for i, a in enumerate(grid)]
    best, i = max(vals)
    a = grid[i]
    for h in (0.05, 0.02, 0.007, 0.002):           # local search
        for _ in range(25):
            c = np.abs(a + h * rng.normal(size=len(a))); c /= np.linalg.norm(c)
            v = lam(W, c)
            if v > best: best, a = v, c
    return best

for m, kb, ka in ((2, 60, 60), (3, 14, 10), (4, 7, 5)):
    gb, ga = simplex_dirs(m, kb), simplex_dirs(m, ka)
    for eta in (0.0, 0.05, 0.15, 0.3):
        rec = []
        for trial in range(4):
            W = []
            for b in gb:
                e = rng.normal(size=m); e *= eta * rng.uniform(0.5, 1) / np.linalg.norm(e)
                w = (b + e) * rng.choice([-1, 1], size=m)
                W.append(w / max(1, np.linalg.norm(w)))
            W = np.array(W)
            d, b0 = dK(W, simplex_dirs(m, 2 * kb)); L = LK(W, ga, b0)
            rec.append((d, L))
        d, L = min(r[0] for r in rec), max(r[1] for r in rec)
        ok = all(r[1] >= 1 / r[0] - 1e-6 and r[0] <= 1 + 1e-9 and r[1] >= 1 - 1e-6 for r in rec)
        print('m=%d eta=%.2f: min d = %.4f (eps = %.4f), max L = %.4f, L >= max(1, 1/d) always: %s, (max L - 1)/eps^(1/2) = %.2f'
              % (m, eta, d, 1 - d, L, ok, (L - 1) / max(1 - d, 1e-12) ** 0.5))
