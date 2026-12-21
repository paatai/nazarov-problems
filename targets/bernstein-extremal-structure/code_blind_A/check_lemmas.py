# Curated by Paata Ivanisvili
"""Numerical evidence (NOT proof) for Lemmas 3, 4, 5 of blind_reconstruction_A.md, small degree, both families.

 (a) sign pattern eps_j = sigma (-1)^j a_j of the power coefficients (Lemma 3(iv));
 (b) G omits [-1,1] in the open quadrant: min distance of G to [-1,1] on a grid is positive;
 (c) 0 <= Re phi_m - 2 ell Re arcsin z <= pi on a grid of the quadrant, phi_m = arccos G continued from (0, y_1)  (inequality (1.1)).
Usage: nice -n 10 python3 check_lemmas.py
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np
from numpy.polynomial import chebyshev as Ch
from check_families import solve, ev


def branch(G, prev):
    w = np.arccos(G + 0j)
    best = None
    for sgn in (1, -1):
        c = sgn * w
        c = c + 2 * np.pi * np.round((prev - c).real / (2 * np.pi))
        if best is None or abs(c - prev) < abs(best - prev):
            best = c
    return best


def run(p, m, ell, M=None):
    k = int(np.floor(p / 2)); sg = (-1) ** k
    c, amp, y = solve(p, m, ell, M=M)
    amp = abs(amp)
    a = Ch.Chebyshev(c, domain=[0, 1]).convert(kind=np.polynomial.Polynomial).coef
    eps = [int(q) for q in np.sign(sg * (-1.0) ** np.arange(m + 1) * a)]
    G = lambda z: sg * (ev(c, z ** 2) - z ** p) / amp
    lo, hi, dist = np.inf, -np.inf, np.inf
    x0 = 0.5 * y[1]
    for h in (0.003, 0.02, 0.1, 0.3, 1.0, 3.0):          # horizontal lines Im z = h
        phi = np.arccos(G(x0 + 0j))
        phi = complex(phi.real, abs(phi.imag))
        for t in np.linspace(0, h, 4000)[1:]:
            phi = branch(G(x0 + 1j * t), phi)
        start = phi
        for xs in (np.linspace(x0, 1e-4, 4000)[1:], np.linspace(x0, 2.5, 12000)[1:]):
            phi = start
            for x in xs:
                z = x + 1j * h
                g = G(z)
                phi = branch(g, phi)
                d = phi.real - 2 * ell * np.arcsin(z).real
                lo, hi = min(lo, d), max(hi, d)
                dist = min(dist, abs(g.imag) if abs(g.real) <= 1 else min(abs(g - 1), abs(g + 1)))
    print(f"p={p} m={m} ell={ell} M/E_2m={amp/E0:.3f}: eps_j={eps}")
    print(f"      Re phi - 2 ell Re arcsin in [{lo:.4f}, {hi:.4f}] (pi = {np.pi:.4f});  min dist(G,[-1,1]) on grid = {dist:.2e}")


if __name__ == "__main__":
    for p in (0.5, 1.0, 3.0, 4.5):
        m = 7
        c, E0, _ = solve(p, m, m + 1)
        E0 = abs(E0)
        run(p, m, m + 1)
        _, Em1, _ = solve(p, m - 1, m)
        for r in (1.05, 1.5, 6.0):
            run(p, m, m, M=r * abs(Em1))
