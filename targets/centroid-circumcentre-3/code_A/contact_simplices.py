# Curated by Paata Ivanisvili
"""Numerical lower bounds for Delta_d = sup |g-o|/diam K (table in Section 6 of constructor_A.md; floating point, evidence only).

k = 3: Q = conv(P x {0} u {x in S^2: y >= h, below the planes through the edges of P with the inclination psi}), optimised over (h, psi);
k = 4: Q = conv(P x {0} u {(xi, sqrt(1-|xi|^2)): xi in aP}), optimised over a coarse grid of a.  Weight y^{d-k}; Q is replaced by an inscribed polytope,
so the printed values are (up to rounding) true lower bounds."""
import math
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize
from scipy.spatial import ConvexHull


def c(d):
    X = lambda h: (d - 1) * d * quad(lambda a: np.cos(a) ** (d - 2) * (np.cos(a) - h), 0, np.arccos(h), epsabs=1e-13)[0] - h ** d
    return d * brentq(X, 0.3, 1 - 1e-9) / (d + 1)


def simplex(k):
    E = np.eye(k) - 1.0 / k; P = (E @ np.linalg.svd(E)[2].T)[:, :k - 1]
    return P / np.linalg.norm(P, axis=1)[:, None]


def ratio(X, m):
    """int y^{m+1} / int y^m over conv X, exact on simplices (complete homogeneous symmetric polynomials)"""
    q = X.shape[1]; H = ConvexHull(X); o = X[H.vertices].mean(0); T = X[H.simplices]
    vol = np.abs(np.linalg.det(T - o)); Y = np.c_[T[:, :, -1], np.full(len(T), o[-1])]
    h = np.zeros((len(T), m + 2)); h[:, 0] = 1
    for j in range(q + 1):
        for a in range(1, m + 2): h[:, a] += Y[:, j] * h[:, a - 1]
    return (vol * h[:, m + 1]).sum() * (m + 1) / ((vol * h[:, m]).sum() * (q + m + 1))


def three(d, h, psi, N=72, L=7):
    P = simplex(3)
    if not (0.2 < h < 0.9999 and math.atan(2.0) < psi <= math.pi / 2): return 0.0
    t = np.arange(N) * 2 * np.pi / N + 0.01; U = np.c_[np.cos(t), np.sin(t)]; r = np.linspace(0, math.sqrt(1 - h * h), 400)
    ok = (U @ -P.T).max(1)[:, None] * r[None] + np.sqrt(1 - r ** 2)[None] / math.tan(psi) <= 0.5 + 1e-12
    ok = np.cumprod(ok, axis=1).astype(bool); rm = r[np.maximum(ok.sum(1) - 1, 0)]
    A = [np.c_[P, np.zeros(3)], [[0, 0, 1.0]]]
    for f in np.linspace(1, 0.15, L):
        xi = U * (rm * f)[:, None]; A.append(np.c_[xi, np.sqrt(1 - (xi ** 2).sum(1))])
    return ratio(np.vstack(A), d - 3)


def four(d, a, N=70):
    P = simplex(4); U = np.random.default_rng(0).normal(size=(N, 3)); U /= np.linalg.norm(U, axis=1)[:, None]; U = np.vstack([U, P, -P])
    rs = np.minimum(1 / (-3 * (U @ P.T)).max(1), 1); A = [np.c_[P, np.zeros(4)], [[0, 0, 0, 1.0]]]
    for f in (1, .66, .33):
        xi = U * (a * rs * f)[:, None]; A.append(np.c_[xi, np.sqrt(1 - (xi ** 2).sum(1))])
    return ratio(np.vstack(A), d - 4)


if __name__ == "__main__":
    for d in (3, 4, 5, 6, 8, 10):
        best = (0, None)
        for s in ((0.8, 1.3), (0.9, 1.25), (0.7, 1.45)):
            r = minimize(lambda z: -three(d, z[0], min(z[1], math.pi / 2)), s, method="Nelder-Mead", options=dict(xatol=1e-3, fatol=1e-6, maxiter=80))
            if -r.fun > best[0]: best = (-r.fun, r.x)
        v = three(d, best[1][0], min(best[1][1], math.pi / 2), 240, 14) / math.sqrt(3)
        k4 = "%.4f" % (max(four(d, a) for a in (0.35, 0.5, 0.65, 0.8, 0.95)) / math.sqrt(8 / 3)) if d >= 4 else "-"
        print("d = %2d: k=2: %.4f   k=3: %.4f (h = %.3f, psi = %.1f deg)   k=4: %s" % (d, c(d) / 2, v, best[1][0], math.degrees(min(best[1][1], math.pi / 2)), k4), flush=True)
