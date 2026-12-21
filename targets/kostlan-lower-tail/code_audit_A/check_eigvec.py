"""Hostile audit A: adversarial check of Lemma 7.1(b) of constructor_A.md.  [numerical] evidence only.

Curated by Paata Ivanisvili.

Claim: for z = w x + zeta (x a real unit vector, zeta in the complexification of x^perp, w != 0) and l(z) a top unit
eigenvector of M(z) = Re z Re z^T + Im z Im z^T,   sin delta(x, l(z)) <= 2 |zeta| / |w|.
The ratio is invariant under z -> lambda z (lambda in C \\ {0}), so we take x = e_0, w = 1 and maximise
    rho(zeta) = sin delta(e_0, l(e_0 + zeta)) * 1 / (2 |zeta|)
over zeta in C^m with |zeta| < 1/2 (for |zeta| >= 1/2 the claim is trivial), by random search and Nelder-Mead restarts.
The proof gives the sharper tan(delta/2) <= |zeta|/|w|; we also record max tan(delta/2) |w| / |zeta|.

Run:  OMP_NUM_THREADS=1 nice -n 10 python3 check_eigvec.py
"""
import math
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(7202)


def top(z):
    a, b = z.real, z.imag
    M = np.outer(a, a) + np.outer(b, b)
    w, v = np.linalg.eigh(M)
    return v[:, -1], w


def ratios(zeta):
    m = zeta.shape[0]
    z = np.concatenate([[1.0 + 0j], zeta])
    l, ev = top(z)
    c = min(1.0, abs(l[0]))
    delta = math.acos(c)
    nz = np.linalg.norm(zeta)
    return math.sin(delta) / (2 * nz), math.tan(delta / 2) / nz, ev


def neg(p, m, which):
    zeta = p[:m] + 1j * p[m:]
    nz = np.linalg.norm(zeta)
    if nz >= 0.5 or nz < 1e-9:
        return 0.0
    return -ratios(zeta)[which]


if __name__ == "__main__":
    for m in (1, 2, 3, 5):
        best = [0.0, 0.0]
        # random search over radii spanning many scales
        for _ in range(20000):
            rad = 0.5 * rng.uniform() ** 3
            v = rng.normal(size=2 * m)
            v *= rad / np.linalg.norm(v)
            zeta = v[:m] + 1j * v[m:]
            if np.linalg.norm(zeta) < 1e-9:
                continue
            r0, r1, _ = ratios(zeta)
            best[0] = max(best[0], r0)
            best[1] = max(best[1], r1)
        # local optimisation restarts
        for which in (0, 1):
            for _ in range(60):
                rad = 0.5 * rng.uniform()
                p0 = rng.normal(size=2 * m)
                p0 *= rad / np.linalg.norm(p0)
                res = minimize(neg, p0, args=(m, which), method="Nelder-Mead",
                               options={"xatol": 1e-10, "fatol": 1e-12, "maxiter": 4000})
                best[which] = max(best[which], -res.fun)
        print(f"m={m}: sup sin(delta)/(2|zeta|/|w|) found = {best[0]:.6f} (claim <= 1);"
              f"  sup tan(delta/2)/(|zeta|/|w|) found = {best[1]:.6f} (proof gives <= 1)")
