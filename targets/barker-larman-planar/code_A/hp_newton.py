"""High-precision (mpmath) refinement of the R_{pi/2} ansatz at beta = pi/4 (radius sqrt 2).

Body: rho(phi) = sum_{m even, m <= M} c_m cos(m phi) (symmetric in both axes), c_2 = delta fixed.
Equations: cosine coefficients of ell at m = 2 (mod 4), 2 <= m < G/2.  Regularized Gauss-Newton in
DPS-digit arithmetic, started from a double-precision solution.  Purpose: does the residual keep
decreasing with M (exact solution) or stall (obstruction)?  Evidence only.

Usage: python hp_newton.py coeffs.npy delta M G DPS ITERS
"""
import sys
import numpy as np
import mpmath as mp

f0, delta, M, G, DPS, ITERS = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
mp.mp.dps = DPS
c0 = np.load(f0)
ms = list(range(0, M + 1, 2))
c = [mp.mpf(float(c0[m])) if m < len(c0) else mp.mpf(0) for m in ms]
c[1] = mp.mpf(delta)
unk = [i for i, m in enumerate(ms) if m != 2]
eqm = [m for m in range(2, G // 2, 4)]
thetas = [2 * mp.pi * j / G for j in range(G)]
cosmj = {(m, j): mp.cos(m * thetas[j]) for m in range(0, G // 2 + 1) for j in range(G)}


def rho(cc, phi):
    s, ds = mp.mpf(0), mp.mpf(0)
    for k, m in enumerate(ms):
        if cc[k] != 0:
            s += cc[k] * mp.cos(m * phi)
            ds -= m * cc[k] * mp.sin(m * phi)
    return s, ds


def ell(cc, phis_init):
    rr, phis = [], []
    for j, th in enumerate(thetas):
        phi = phis_init[j]
        for _ in range(60):
            r, dr = rho(cc, phi)
            al = mp.acos(1 / r)
            f = phi + al - th
            step = f / (1 + dr / (r * mp.sqrt(r * r - 1)))
            phi -= step
            if abs(step) < mp.mpf(10) ** (-DPS + 5):
                break
        r, _ = rho(cc, phi)
        rr.append(mp.sqrt(r * r - 1))
        phis.append(phi)
    out = [rr[j] + rr[(-j) % G] for j in range(G)]
    return out, phis


def coeffs(vals):
    return [2 * mp.fsum(vals[j] * cosmj[(m, j)] for j in range(G)) / G for m in eqm]


phis = [th - mp.pi / 4 for th in thetas]
_, phis = ell(c, phis)
for it in range(ITERS):
    L, phis = ell(c, phis)
    F = coeffs(L)
    res = max(abs(x) for x in F)
    print(f"it {it} residual (max |ell_m|, m=2 mod 4, m<{G//2}) = {mp.nstr(res, 5)}", flush=True)
    J = mp.matrix(len(eqm), len(unk))
    h = mp.mpf(10) ** (-(DPS * 3) // 8)
    for k, i in enumerate(unk):
        cp = list(c); cp[i] += h
        cm = list(c); cm[i] -= h
        Fp = coeffs(ell(cp, phis)[0]); Fm = coeffs(ell(cm, phis)[0])
        for r_ in range(len(eqm)):
            J[r_, k] = (Fp[r_] - Fm[r_]) / (2 * h)
    W = [mp.mpf(1 + ms[i]) ** 2 for i in unk]
    JT = J.T
    Amat = JT * J
    lam = mp.mpf(10) ** (-(DPS - 10))
    for k in range(len(unk)):
        Amat[k, k] += lam * W[k] ** 2
    rhs = -(JT * mp.matrix(F))
    step = mp.lu_solve(Amat, rhs)
    for k, i in enumerate(unk):
        c[i] += step[k]
L, phis = ell(c, phis)
F = coeffs(L)
print(f"final residual = {mp.nstr(max(abs(x) for x in F), 5)}")
print("|c_m|:", " ".join(f"{m}:{mp.nstr(abs(c[k]), 3)}" for k, m in enumerate(ms)))
