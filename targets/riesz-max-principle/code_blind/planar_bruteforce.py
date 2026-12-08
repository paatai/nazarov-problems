"""Evidence only: brute-force planar check (m=2, d=3) for a non-symmetric density.

f(y) = sum_i a_i (1 - |y-c_i|^2/r_i^2)_+^2 on R^2. Field R(x) = int f(z) (z-x)/|z-x|^{s+1} dz, x in R^3.
Checks (a) in-plane MP: max over a grid of the plane of |F| is attained on supp f;
(b) sup over R^3 of |R| <= rho_2(s) * sup_{supp}|F|.
Integrals in polar coordinates centred at the projection of the target point.  Single-threaded.
"""
import math

import numpy as np
from scipy import integrate, optimize, special

BUMPS = [(1.0, np.array([0.0, 0.0]), 1.0), (2.5, np.array([2.6, 0.4]), 0.35), (0.7, np.array([-0.5, 1.9]), 0.6)]


def f(y):
    tot = 0.0
    for a, c, r in BUMPS:
        q = 1 - ((y - c) @ (y - c)) / r ** 2
        if q > 0:
            tot += a * q * q
    return tot


def field(x2, t, s):
    """R at (x2, t); returns 3-vector. For t = 0 this is the in-plane field (integrable singularity)."""
    def integ(rho, a, comp):
        e = np.array([math.cos(a), math.sin(a)])
        val = f(x2 + rho * e)
        if val == 0.0:
            return 0.0
        den = (rho * rho + t * t) ** (-(s + 1) / 2)
        if comp < 2:
            return val * e[comp] * rho * den * rho
        return -val * t * den * rho
    out = []
    # break the rho-range at the distances to bump centres +- radius for accuracy
    brk = sorted(set([0.0] + [max(np.linalg.norm(x2 - c) + d, 0.0) for _, c, r in BUMPS for d in (-r, r)]))
    brk = [b for b in brk if b >= 0] + [6.0]
    for comp in range(3):
        v = 0.0
        for lo, hi in zip(brk[:-1], brk[1:]):
            if hi > lo:
                v += integrate.dblquad(lambda rho, a: integ(rho, a, comp), 0, 2 * math.pi, lo, hi,
                                       epsabs=1e-7, epsrel=1e-6)[0]
        out.append(v)
    return np.array(out)


def rho2(s):
    m = 2
    return math.exp(special.gammaln((m - s) / 2) + special.gammaln((m + 1) / 2) - special.gammaln(m / 2)
                    - special.gammaln((m + 1 - s) / 2))


if __name__ == "__main__":
    for s in (1.0, 1.5):
        xs = np.linspace(-1.5, 3.3, 25)
        ys = np.linspace(-1.2, 2.8, 21)
        best_on, best_off_plane = 0.0, 0.0
        for X in xs:
            for Y in ys:
                p = np.array([X, Y])
                F = np.linalg.norm(field(p, 0.0, s)[:2])
                if f(p) > 0:
                    best_on = max(best_on, F)
                else:
                    best_off_plane = max(best_off_plane, F)
        # off-plane maximisation from several starts
        best_3d = 0.0
        for start in [(0.0, 0.0, 0.3), (2.6, 0.4, 0.1), (-0.5, 1.9, 0.3), (1.3, 0.2, 0.5), (2.6, 0.4, 0.3)]:
            obj = lambda z: -np.linalg.norm(field(np.array(z[:2]), abs(z[2]) + 1e-3, s))
            res = optimize.minimize(obj, start, method="Nelder-Mead", options={"xatol": 1e-3, "fatol": 1e-5,
                                                                               "maxiter": 150})
            best_3d = max(best_3d, -res.fun)
        print(f"s={s}: max_supp|F|~{best_on:.5f}  max_(plane minus supp)|F|~{best_off_plane:.5f}  "
              f"max_offplane|R|~{best_3d:.5f}  ratio={max(best_3d, best_off_plane) / best_on:.4f}  "
              f"rho_2(s)={rho2(s):.4f}")
