# Curated by Paata Ivanisvili
# Hostile audit of N108 (n = 3), numerical attack on Theorem 3 (evidence only): for fixed point sets w_1..w_n in R^3 with many collinear triples
# minimise H(side) - H(vertex) over all weights b_j > 0 for the triangle law ~ b_x b_y b_z |det(w_x,w_y,w_z)|. The theorem says: never negative,
# and the infimum 0 is approached only if the weights concentrate on a near-pencil. Incidences are decided in exact arithmetic (integers, or a+b*sqrt5).
import numpy as np, itertools, math, sys
from scipy.optimize import minimize
rng = np.random.default_rng(108)
class Q5:                                                     # numbers a + b sqrt5
    __slots__ = ('a', 'b')
    def __init__(s, a, b=0): s.a, s.b = a, b
    def __add__(s, o): return Q5(s.a + o.a, s.b + o.b)
    def __sub__(s, o): return Q5(s.a - o.a, s.b - o.b)
    def __mul__(s, o): return Q5(s.a * o.a + 5 * s.b * o.b, s.a * o.b + s.b * o.a)
    def zero(s): return s.a == 0 and s.b == 0
    def __float__(s): return s.a + s.b * math.sqrt(5)
def det(u, v, w): return u[0] * (v[1] * w[2] - v[2] * w[1]) - u[1] * (v[0] * w[2] - v[2] * w[0]) + u[2] * (v[0] * w[1] - v[1] * w[0])
def setup(P):
    P = [tuple(Q5(*c) if isinstance(c, tuple) else Q5(c) for c in p) for p in P]; n = len(P)
    D = {t: det(*(P[k] for k in t)) for t in itertools.combinations(range(n), 3)}
    line = {}; L = 0
    for i, j in itertools.combinations(range(n), 2):
        if (i, j) in line: continue
        on = [i, j] + [k for k in range(n) if k not in (i, j) and D[tuple(sorted((i, j, k)))].zero()]
        for a, b in itertools.combinations(sorted(on), 2): line[a, b] = L
        L += 1
    nrm = [math.sqrt(sum(float(c) ** 2 for c in p)) for p in P]
    T = np.array([t for t in D if not D[t].zero()]); d = np.array([abs(float(D[t])) / (nrm[t[0]] * nrm[t[1]] * nrm[t[2]]) for t in D if not D[t].zero()])
    S = np.array([[line[a, b], line[a, c], line[b, c]] for a, b, c in T]); return n, L, T, d, S, line
def diff(x, n, L, T, d, S):
    x = x - x.max(); lw = x[T].sum(1); w = d * np.exp(lw - lw.max()); W = w.sum(); p = np.bincount(T.ravel(), np.repeat(w, 3), n) / (3 * W); q = np.bincount(S.ravel(), np.repeat(w, 3), L) / (3 * W)
    h = lambda r: -(r[r > 0] * np.log(r[r > 0])).sum()
    lp, lq = np.where(p > 0, np.log(np.maximum(p, 1e-300)), 0), np.where(q > 0, np.log(np.maximum(q, 1e-300)), 0)
    F = h(q) - h(p); c = (lp[T].sum(1) - lq[S].sum(1)) / 3; E = (w * c).sum() / W      # F = E(c); gradient of F with respect to log-weights
    g = np.bincount(T.ravel(), np.repeat(w * (c - E), 3), n) / W; return F, g
cyc = lambda v: [(v[0], v[1], v[2]), (v[1], v[2], v[0]), (v[2], v[0], v[1])]
sg = [(1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1)]
phi, psi = (0.5, 0.5), (-0.5, 0.5)                            # golden ratio phi and phi - 1
neg = lambda c: (-c[0], -c[1]) if isinstance(c, tuple) else -c
H3 = [(1, 0, 0), (0, 1, 0), (0, 0, 1)] + [q for a in (1, -1) for b in (1, -1) for q in cyc((1, phi if a > 0 else neg(phi), psi if b > 0 else neg(psi)))]
conf = {'A3 (6 points)': [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, -1, 0), (0, 1, -1), (1, 0, -1)],
 'B3 (9 points)': [(1, 0, 0), (0, 1, 0), (0, 0, 1)] + [q for s in (1, -1) for q in cyc((1, s, 0))],
 'B3 and (1,1,1) (13 points)': [(1, 0, 0), (0, 1, 0), (0, 0, 1)] + [q for s in (1, -1) for q in cyc((1, s, 0))] + sg,
 'H3 (15 points)': H3, 'grid 3x3': [(i, j, 1) for i in range(3) for j in range(3)], 'grid 4x4': [(i, j, 1) for i in range(4) for j in range(4)],
 'two lines, 4 and 4 points': [(i, 0, 1) for i in range(1, 5)] + [(0, i, 1) for i in range(1, 5)], 'general position (7)': [tuple(int(t) for t in rng.integers(-9, 10, 3)) for _ in range(7)]}
low = np.inf; ev = 0
for name, P in conf.items():
    n, L, T, d, S, line = setup(P); best = np.inf; bx = None; mn = np.inf
    for k in range(60):                                       # random starts, some very uneven
        x0 = rng.normal(size=n) * 10 ** rng.uniform(-1, 1); f0, g0 = diff(x0, n, L, T, d, S)
        num = [(diff(x0 + 1e-6 * e, n, L, T, d, S)[0] - diff(x0 - 1e-6 * e, n, L, T, d, S)[0]) / 2e-6 for e in np.eye(n)]
        assert np.abs(np.array(num) - g0).max() < 1e-6
        r = minimize(diff, x0, args=(n, L, T, d, S), jac=True, method='L-BFGS-B', bounds=[(-60, 60)] * n, options={'maxiter': 3000}); mn = min(mn, f0, r.fun); ev += r.nfev
        if r.fun < best: best, bx = r.fun, r.x
    w = np.exp(bx - bx.max()); on = {}
    for (a, b), l in line.items(): on.setdefault(l, set()).update((a, b))
    pen = max(np.sort([1 - w[list(s)].sum() / w.sum() - max([w[j] for j in range(n) if j not in s], default=0) / w.sum() for s in on.values()])[0:1])
    fu = diff(np.zeros(n), n, L, T, d, S)[0]
    print("%-28s %2d points, %2d lines: equal weights %.4f, smallest value found %.2e; mass outside the best near-pencil at the minimum: %.1e" % (name, n, L, fu, mn, pen)); low = min(low, mn)
print("smallest value over all runs: %.2e (%d evaluations)" % (low, ev))
