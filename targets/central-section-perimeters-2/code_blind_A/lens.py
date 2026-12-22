# Curated by Paata Ivanisvili
"""Bodies built from two shifted balls (centres -+a e_3, radius 1): gauge (g1^p+g2^p)^{1/p}, stretched by h.  Sign of the determinant.  Exploration only."""
import numpy as np, sys
from nullspace import detA


def lens(a, p):
    c = 1 - a * a
    def g(z, s):
        q = np.sqrt(a * a * z * z + c); return (s * a * z + q) / c, (s * a + a * a * z / q) / c, (a * a / q - a ** 4 * z * z / q ** 3) / c
    def f(z):
        F = F1 = F2 = 0
        for s in (1, -1):
            g0, g1, g2 = g(z, s); F = F + g0 ** p; F1 = F1 + p * g0 ** (p - 1) * g1; F2 = F2 + p * (p - 1) * g0 ** (p - 2) * g1 ** 2 + p * g0 ** (p - 1) * g2
        e = -1 / p; r = F ** e; return r, e * F ** (e - 1) * F1, e * F ** (e - 1) * F2 + e * (e - 1) * F ** (e - 2) * F1 ** 2
    return f


if __name__ == '__main__':
    for m in (4, 5):
        for p in (1, 8, 30):
            for a in (.3, .6, .8, .95):
                bd = lens(a, p); out = []
                for h in (.5, 1, 2, 4, 8, 16):
                    out.append("%g:%s" % (h, " ".join("%+.1e" % detA(bd, h, m, n, 8) for n in (200, 300))))
                print("m=%d p=%d a=%.2f  " % (m, p, a) + "  ".join(out), flush=True)
