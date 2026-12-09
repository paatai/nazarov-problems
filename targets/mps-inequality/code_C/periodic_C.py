"""Proposition 5.3 of constructor_C.md: periodic patterns.  rho >= C_Z / (g * ||V^+||_{1->1}),
V = (z_i^m), z_i = e(r_i/g), 0 <= m < floor(g), V^+ = Moore-Penrose left inverse (any left inverse works).
Prints g*||V^+|| (so rho >= C_Z / that number) for some patterns."""
import numpy as np


def bound(r, g):
    r = np.asarray(r, float)
    M = int(np.floor(g + 1e-12))
    V = np.exp(2j * np.pi * np.outer(np.arange(M), r / g))
    Vp = np.linalg.pinv(V)
    n11 = np.abs(Vp).sum(axis=0).max()       # l1->l1 norm = max column sum
    return g * n11


if __name__ == "__main__":
    print("pattern                                   g      g*||V^+||_{1->1}   (rho >= C_Z / this)")
    for L in [1, 2, 4, 8, 16]:
        r = list(range(L)) + [L + 0.5 + i for i in range(L)]
        g = 2 * L + 1
        print("Z/Z+1/2 alternating runs of %-3d          %5.1f   %10.2f" % (L, g, bound(r, g)))
    for L, th in [(4, 0.5), (4, 0.1), (16, 0.5), (16, 0.1)]:
        r = list(range(L))
        g = L + th
        print("runs of %-3d with jump %.1f (period L+th)   %5.1f   %10.2f" % (L, th, g, bound(r, g)))
