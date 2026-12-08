"""Evidence only: brute-force planar check (m=2, d=3) for a non-symmetric density.

f(y) = sum_i a_i (1 - |y-c_i|^2/r_i^2)_+^2 on R^2. Field R(x) = int f(z) (z-x)/|z-x|^{s+1} dz, x in R^3.
Checks (a) in-plane MP: max over a grid of the plane of |F| is attained on supp f;
(b) sup over R^3 of |R| <= rho_2(s) * sup_{supp}|F|.
Fixed (vectorised) quadrature in polar coordinates centred at the projection of the target point;
radial variable u = rho^{2-s} removes the singularity of the in-plane kernel.  Single-threaded.
"""
import math

import numpy as np
from scipy import optimize, special

BUMPS = [(1.0, (0.0, 0.0), 1.0), (2.5, (2.6, 0.4), 0.35), (0.7, (-0.5, 1.9), 0.6)]
RMAX = 6.0
NA = 512
ALPHA = (np.arange(NA) + 0.5) * 2 * math.pi / NA
EA = np.stack([np.cos(ALPHA), np.sin(ALPHA)], axis=1)          # (NA,2)


def f_vec(P):
    tot = np.zeros(P.shape[:-1])
    for a, c, r in BUMPS:
        q = 1 - ((P[..., 0] - c[0]) ** 2 + (P[..., 1] - c[1]) ** 2) / r ** 2
        tot += a * np.where(q > 0, q * q, 0.0)
    return tot


def gl(n, a, b):
    x, w = np.polynomial.legendre.leggauss(n)
    return 0.5 * (b - a) * x + 0.5 * (b + a), 0.5 * (b - a) * w


def inplane(x2, s, n=1500):
    # F(x) = int_0^RMAX int f(x+rho e) e rho^{1-s} d alpha d rho, u = rho^{2-s}, rho^{1-s} d rho = du/(2-s)
    U = RMAX ** (2 - s)
    # graded panels in u
    edges = np.concatenate([[0.0], U * np.geomspace(1e-6, 1.0, 40)])
    us, ws = [], []
    for lo, hi in zip(edges[:-1], edges[1:]):
        x, w = gl(max(n // 40, 8), lo, hi)
        us.append(x); ws.append(w)
    u = np.concatenate(us); w = np.concatenate(ws)
    rho = u ** (1 / (2 - s))
    P = x2[None, None, :] + rho[:, None, None] * EA[None, :, :]
    fv = f_vec(P)                                                # (nu, NA)
    F = (w[:, None, None] * fv[:, :, None] * EA[None, :, :]).sum(axis=(0, 1)) * (2 * math.pi / NA) / (2 - s)
    return F


def offplane(x2, t, s, n=1500):
    edges = np.concatenate([[0.0], np.geomspace(max(t, 1e-4) * 1e-3, RMAX, 60)])
    rs, ws = [], []
    for lo, hi in zip(edges[:-1], edges[1:]):
        x, w = gl(max(n // 60, 8), lo, hi)
        rs.append(x); ws.append(w)
    rho = np.concatenate(rs); w = np.concatenate(ws)
    P = x2[None, None, :] + rho[:, None, None] * EA[None, :, :]
    fv = f_vec(P)
    den = (rho ** 2 + t * t) ** (-(s + 1) / 2) * rho * w            # includes Jacobian rho
    T = (den[:, None, None] * fv[:, :, None] * (rho[:, None, None] * EA[None, :, :])).sum(axis=(0, 1))
    N = -t * (den[:, None] * fv).sum()
    return np.array([T[0], T[1], N]) * (2 * math.pi / NA)


def rho2(s):
    m = 2
    return math.exp(special.gammaln((m - s) / 2) + special.gammaln((m + 1) / 2) - special.gammaln(m / 2)
                    - special.gammaln((m + 1 - s) / 2))


if __name__ == "__main__":
    for s in (1.0, 1.5, 1.8):
        xs = np.linspace(-1.6, 3.4, 41)
        ys = np.linspace(-1.3, 2.9, 35)
        best_on, best_gap = 0.0, 0.0
        for X in xs:
            for Y in ys:
                p = np.array([X, Y])
                F = np.linalg.norm(inplane(p, s))
                if f_vec(p[None, :])[0] > 0:
                    best_on = max(best_on, F)
                else:
                    best_gap = max(best_gap, F)
        best_3d, arg = 0.0, None
        for start in [(0.0, 0.0, 0.3), (2.6, 0.4, 0.1), (-0.5, 1.9, 0.3), (1.3, 0.2, 0.5), (2.6, 0.4, 0.3),
                      (0.9, 0.0, 0.05), (2.3, 0.4, 0.05)]:
            obj = lambda z: -np.linalg.norm(offplane(np.array(z[:2]), abs(z[2]) + 1e-3, s))
            res = optimize.minimize(obj, start, method="Nelder-Mead",
                                    options={"xatol": 1e-4, "fatol": 1e-7, "maxiter": 300})
            if -res.fun > best_3d:
                best_3d, arg = -res.fun, res.x
        print(f"s={s}: max_supp|F|={best_on:.5f}  max_(grid off supp)|F|={best_gap:.5f}  "
              f"max_offplane|R|={best_3d:.5f} at {np.round(arg, 3)}  ratio={best_3d / best_on:.4f}  "
              f"rho_2(s)={rho2(s):.4f}", flush=True)
