r"""Blind reconstruction A, tests of Theorem 1.

Notation: F = R^n \ U, d = dist(., F), u = d^(2-n)/(n-2) (n>=3), -log d (n=2), -d (n=1), nu = Laplacian of u >= 0 on U.
Claim: nu({a : |a-y| < d(a)}) = |S^(n-1)| for almost every y in U.

(1) F finite: nu is |z_i-z_j| d^(-n) times surface measure on the Voronoi facets of F, so the mass of a set of facets is the
    sum of the solid angles under which it is seen from the two sites. For a direction w at z_i let R_i(w) be the distance
    at which the ray leaves the Voronoi cell of z_i. Then nu(Omega_y) = sum_i |{w : |z_i + R_i(w) w - y| < R_i(w)}|.
(2) U = (-1,1)^2: density 1/(2 pi d^2) on U and (1-|x|)dx/(pi d^2) on the two diagonals.
(3) U = unit disc without the centre, U = annulus, U = unit ball in R^n (radial formulas), by quadrature.
(4) all touching balls of U and only those are used: B(a, d(a))."""
import numpy as np
from math import gamma, pi
from scipy.integrate import quad, dblquad

rng = np.random.default_rng(1)
sph = lambda n: 2 * pi ** (n / 2) / gamma(n / 2)


def leave(z, i, w):
    """distance at which z_i + r w leaves the Voronoi cell of z_i"""
    v = np.delete(z, i, 0) - z[i]; c = w @ v.T; q = (v ** 2).sum(1)[None] / 2
    with np.errstate(divide='ignore', invalid='ignore'):
        return np.where(c > 0, q / c, np.inf).min(1)


def bounded_cell(z, y):
    """Omega_y bounded iff y is in the interior of conv F"""
    from scipy.optimize import linprog
    n = z.shape[1]; A = (z - y); s = linprog(np.zeros(len(z)), A_eq=np.vstack([A.T, np.ones(len(z))]), b_eq=np.r_[np.zeros(n), 1], bounds=[(1e-6, None)] * len(z))
    return s.status == 0


print('(1) nu(Omega_y)/|S^(n-1)| for finite sets F')
for n, N, M in ((2, 5, 400000), (2, 30, 400000), (3, 8, 400000), (3, 40, 200000), (4, 30, 200000), (5, 40, 200000)):
    res = []
    for trial in range(4):
        while True:
            z = rng.normal(size=(N, n)) * (1 if trial % 2 else 1 + 3 * rng.random((N, 1))); y = rng.normal(size=n) * .3
            if bounded_cell(z, y): break
        tot = 0; var = 0
        for i in range(N):
            if n == 2:
                th = (np.arange(M) + rng.random()) * 2 * pi / M; w = np.c_[np.cos(th), np.sin(th)]
            else:
                w = rng.normal(size=(M, n)); w /= np.linalg.norm(w, axis=1)[:, None]
            R = leave(z, i, w); ok = np.isfinite(R); a = z[i] + R[ok, None] * w[ok]
            f = (np.linalg.norm(a - y, axis=1) < R[ok]).sum() / M; tot += f; var += f * (1 - f) / M
        res.append((tot, var ** .5 if n > 2 else 0))
    print(f'  n={n}, #F={N}:', ', '.join(f'{t:.5f}' + (f' (+-{s:.5f})' if s else '') for t, s in res))

print('(2) square (-1,1)^2, several y')
d = lambda x, y: 1 - max(abs(x), abs(y))
for Y in ((0, 0), (.3, .1), (.8, .75), (-.95, .2), (.5, .5)):
    G = np.linspace(-1, 1, 2401); g = (G[1:] + G[:-1]) / 2; X1, X2 = np.meshgrid(g, g, indexing='ij'); D = 1 - np.maximum(abs(X1), abs(X2))
    ac = np.sum(((X1 - Y[0]) ** 2 + (X2 - Y[1]) ** 2 < D ** 2) / (2 * pi * D ** 2)) * (G[1] - G[0]) ** 2
    x = (np.arange(4000000) + .5) / 2000000 - 1; dd = 1 - abs(x); si = 0
    for s in (1, -1): si += np.sum(((x - Y[0]) ** 2 + (s * x - Y[1]) ** 2 < dd ** 2) / (pi * dd)) / 2000000
    print(f'  y={Y}: {ac:.5f} + {si:.5f} = {ac + si:.5f}')

print('(3a) unit ball of R^n: m = (n-1)/(n |a|) da')
for n in (2, 3, 5):
    vol = sph(n) / n
    for r in (0, .3, .7, .95):
        # fraction of the sphere |a|=s with |a-y| < 1-s:  cos(angle) > (s^2+r^2-(1-s)^2)/(2 s r)
        def cap(c):
            if c >= 1: return 0.
            if c <= -1: return 1.
            return quad(lambda t: (1 - t * t) ** ((n - 3) / 2), c, 1)[0] / quad(lambda t: (1 - t * t) ** ((n - 3) / 2), -1, 1)[0]
        F = lambda s: (n - 1) / (n * s) * sph(n) * s ** (n - 1) / (vol * (1 - s) ** n) * (cap((s * s + r * r - (1 - s) ** 2) / (2 * s * r)) if r else float(s < .5))
        lo, hi = (1 - r) / 2, (1 + r) / 2
        v = quad(F, 0, lo, limit=200)[0] + (quad(F, lo, hi, limit=400)[0] if r else 0)
        print(f'  n={n}, |y|={r}: {v:.6f}')

print('(3b) punctured disc: m = da/(2|a|) for 1/2<|a|<1 and length/2 on |a|=1/2')
for r in (.05, .3, .6, .9):
    ang = lambda s, R: np.arccos(np.clip((s * s + r * r - R * R) / (2 * s * r), -1, 1)) / pi
    v = quad(lambda s: 2 * pi * s / (2 * s) / (pi * (1 - s) ** 2) * ang(s, 1 - s), .5, (1 + r) / 2, limit=400, points=[max(.5, (1 - r) / 2)])[0] + (pi / 2) / (pi / 4) * ang(.5, .5)
    print(f'  |y|={r}: {v:.6f}')
