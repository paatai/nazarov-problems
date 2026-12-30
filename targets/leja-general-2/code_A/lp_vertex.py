# Curated by Paata Ivanisvili
# Linear programme for the far reference measure at a vertex c (evidence only; the proof uses duality).
# Find lambda>=0 on a grid of Gamma, N(x)=int log|(x-Y)/(x-c)| dlambda(Y), with N(x)<=eps/|x-c| for |x-c|<r0 on the two
# sides at c and N(x)<=-1 on the rest of Gamma.  Feasible for convex corners, infeasible for re-entrant corners when eps is small
# and the grid is fine near c.
import numpy as np
from scipy.optimize import linprog


def poly_points(P, c, npts, rmin):
    pts = []
    n = len(P)
    for i in range(n):
        a, b = P[i], P[(i + 1) % n]
        L = abs(b - a)
        if abs(a - c) < 1e-12:
            s = np.geomspace(rmin, 1, npts)
        elif abs(b - c) < 1e-12:
            s = 1 - np.geomspace(rmin, 1, npts)
        else:
            s = np.linspace(0, 1, npts)
        pts += list(a + (b - a) * s)
    X = np.unique(np.round(np.array(pts), 13))
    return X[np.abs(X - c) > rmin / 2]


def run(name, P, c, eps, r0=0.45, npts=60, rmin=1e-4):
    X = poly_points(P, c, npts, rmin)
    n = len(P)
    i = [k for k in range(n) if abs(P[k] - c) < 1e-12][0]
    e = [(P[(i + 1) % n] - c), (P[i - 1] - c)]
    e = [z / abs(z) for z in e]
    r = np.abs(X - c)
    near = (r < r0) & ((np.abs(((X - c) / e[0]).imag) < 1e-9) | (np.abs(((X - c) / e[1]).imag) < 1e-9))
    D0 = np.abs(X[:, None] - X[None, :])
    D1 = D0.copy()
    D1[D1 < 1e-14] = np.inf
    sp = D1.min(axis=1)
    d = np.maximum(D0, sp[:, None] / 2)
    A = np.log(d / r[:, None])
    b = np.where(near, eps / r, -1.0)
    res = linprog(np.ones(len(X)), A_ub=A * r[:, None], b_ub=b * r, bounds=(0, None), method='highs')
    print(name, 'eps', eps, 'rmin', rmin, 'status', res.status, 'mass', None if res.x is None else round(res.x.sum(), 3))


sq = np.array([0, 1, 1 + 1j, 1j], dtype=complex)
Lsh = np.array([0, 2, 2 + 1j, 1 + 1j, 1 + 2j, 2j], dtype=complex) / 2
for rmin in [1e-3, 1e-5]:
    for eps in [0.3, 0.05, 0.01]:
        run('square corner', sq, 0j, eps, rmin=rmin)
        run('L re-entrant', Lsh, 0.5 + 0.5j, eps, r0=0.3, rmin=rmin)
