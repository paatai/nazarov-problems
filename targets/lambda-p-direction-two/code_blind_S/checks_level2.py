"""Numerical sanity checks for Section 8 of blind_reconstruction_S.md (evidence only).

1. The dual-function bound (8.1): ||f_F||_q >= |F| 2^{-r} ||1+z||_q^r for F in {0,1}^r,
   checked exactly for q = 6 (|f|^6 is a trigonometric polynomial of degree <= 3 in
   each variable, so a grid of 7 points per variable integrates it exactly).
2. The moment formulas E(Re g)^4 = (2 + 8*4^r + 6*6^r)/16 and
   E(Im g)^4 = (2 - 8*4^r + 6*6^r)/16 for g = prod_j (1 + z_j)
   (grid of 9 points per variable is exact for degree <= 4).
3. The entropy inequality H(1/25) < (1/2) log2(3/2).
"""
import itertools
import math

import numpy as np


def grid(r, M):
    t = np.exp(2j * np.pi * np.arange(M) / M)
    return np.meshgrid(*([t] * r), indexing="ij")


def check_dual_bound(r=6, trials=5, seed=1):
    rng = np.random.default_rng(seed)
    Z = grid(r, 7)
    cube = list(itertools.product([0, 1], repeat=r))
    q = 6
    norm1z_q = (math.comb(6, 3)) ** (1 / 6)  # E|1+z|^6 = C(6,3) = 20
    out = []
    for _ in range(trials):
        dens = rng.uniform(0.15, 0.9)
        F = [m for m in cube if rng.random() < dens] or [cube[0]]
        f = np.zeros(Z[0].shape, dtype=complex)
        for m in F:
            term = np.ones_like(f)
            for j, mj in enumerate(m):
                if mj:
                    term = term * Z[j]
            f += term
        lhs = np.mean(np.abs(f) ** q) ** (1 / q)
        rhs = len(F) * 2.0 ** (-r) * norm1z_q ** r
        out.append((len(F), lhs, rhs, lhs >= rhs * (1 - 1e-12)))
    return out


def check_moments(r=3):
    Z = grid(r, 9)
    g = np.ones(Z[0].shape, dtype=complex)
    for j in range(r):
        g = g * (1 + Z[j])
    re4 = np.mean(g.real ** 4)
    im4 = np.mean(g.imag ** 4)
    return (re4, (2 + 8 * 4 ** r + 6 * 6 ** r) / 16, im4, (2 - 8 * 4 ** r + 6 * 6 ** r) / 16)


if __name__ == "__main__":
    print("dual bound (|F|, ||f_F||_6, |F|2^-r||1+z||_6^r, ok):")
    for row in check_dual_bound():
        print("  ", row)
    for r in (1, 2, 3):
        print("moments r=%d:" % r, check_moments(r))
    H = lambda a: -a * math.log2(a) - (1 - a) * math.log2(1 - a)
    print("H(1/25) = %.4f < 0.5*log2(1.5) = %.4f" % (H(1 / 25), 0.5 * math.log2(1.5)))
