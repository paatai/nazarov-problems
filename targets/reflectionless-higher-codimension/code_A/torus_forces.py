# Curated by Paata Ivanisvili
"""n = 2, d = 4: forces (2-Riesz transform) between orbits |z1|=a, |z2|=b of the torus T^2 in C^2.
Each orbit carries surface measure times a constant density.  Force on p from q:
  F_a = kappa a'b' int int (a - a' cos al) D^{-3/2} dal dbe,   D = |X-Y|^2,   and F_b alike.
Exploration only (no proof)."""
import numpy as np
from scipy.special import ellipk, ellipe

M = 256
BE = (np.arange(M) + 0.5) * 2 * np.pi / M
CB = np.cos(BE)


def pair(p, q):
    """force on p from q (unit density), p != q; vectorized in q (arrays a2,b2)."""
    a, b = p
    a2, b2 = np.atleast_1d(q[0])[:, None], np.atleast_1d(q[1])[:, None]
    A = a * a + a2 * a2 + b * b + b2 * b2 - 2 * b * b2 * CB[None, :]
    B = 2 * a * a2
    m = 2 * B / (A + B)
    s = np.sqrt(A + B)
    I3 = 4 * ellipe(m) / ((A - B) * s)
    I1 = 4 * ellipk(m) / s
    C = (A * I3 - I1) / B
    w = a2[:, 0] * b2[:, 0] * 2 * np.pi / M
    Fa = w * np.sum(a * I3 - a2 * C, axis=1)
    Fb = w * np.sum((b - b2 * CB[None, :]) * I3, axis=1)
    return Fa, Fb


def self_force(p):
    def comp(a, b):          # component in the b direction
        A = 2 * a * a + 2 * b * b * (1 - CB)
        B = 2 * a * a
        m = 2 * B / (A + B)
        return a * b * np.sum(2 * ellipe(m) / (b * np.sqrt(A + B))) * 2 * np.pi / M
    a, b = p
    return comp(b, a), comp(a, b)


def total(p, pts, dens):
    a2, b2 = np.array([x[0] for x in pts]), np.array([x[1] for x in pts])
    Fa, Fb = pair(p, (a2, b2))
    d = np.array(dens)
    return np.sum(d * Fa), np.sum(d * Fb)


def lattice(phi, lam, swap, K=60):
    p = (np.cos(phi), np.sin(phi))
    pts = []
    for k in range(-K, K + 1):
        if k == 0:
            continue
        s = lam ** k
        q = p if (not swap or k % 2 == 0) else (p[1], p[0])
        pts.append((s * q[0], s * q[1]))
    return p, pts


if __name__ == "__main__":
    for swap in (False, True):
        print("swap =", swap, "   (Fa, Fb) in units of 2 pi")
        for lam in (1.15, 1.3, 1.5, 2.0, 3.0, 6.0):
            row = []
            for phi in (0.05, 0.1, 0.2, 0.35, 0.5, 0.65, np.pi / 4):
                K = int(np.ceil(np.log(1e5) / np.log(lam)))
                p, pts = lattice(phi, lam, swap, K)
                fa, fb = total(p, pts, np.ones(len(pts)))
                sa, sb = self_force(p)
                row.append("(%6.2f,%6.2f)" % ((fa + sa) / 2 / np.pi, (fb + sb) / 2 / np.pi))
            print("lam %5.2f " % lam, " ".join(row))
    # check: plane limit, field of a circle-invariant plane is tested by a dense set of thin orbits elsewhere
