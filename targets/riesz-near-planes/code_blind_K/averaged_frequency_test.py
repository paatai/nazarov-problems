# Curated by Paata Ivanisvili
# Key claim of the blind report n045_EK, Section 3.3: the frequency averaged over the centres with weight lambda,
# N(r) = r avg D / avg H, is nondecreasing (the pointwise frequencies are not).
# Toy case of identity_B_test.py: k = 1, 0<s<1, masses 1 (even) and 3 (odd) at the integers, centres 0 and 1.
import numpy as np
import identity_B_test as T
from math import pi
from scipy.integrate import quad


def DH(s, r):
    al, a = 2 - s, s - 1
    v0 = T.V(0.0, 0.0, s)

    def integ(fun):
        g = lambda u: fun(u ** (1 / s)) * (np.sin(u ** (1 / s)) / u ** (1 / s)) ** (s - 1) / s
        return 2 * r ** (2 - al) * quad(g, 0, (pi / 2) ** s, limit=200, epsabs=1e-10, epsrel=1e-8)[0]

    def parts(t):
        x, y = r * np.cos(t), r * np.sin(t)
        gx, gy = T.grad(x, y, s)
        return gx * np.cos(t) + gy * np.sin(t), gx * gx + gy * gy, T.V(x, y, s) - v0

    Dp, JJ = integ(lambda t: parts(t)[1]), integ(lambda t: parts(t)[0] ** 2)
    return (r / a) * (Dp - 2 * JJ), integ(lambda t: parts(t)[2] ** 2)


even = np.arange(-T.N, T.N + 1) % 2 == 0
for s in (0.4, 0.6):
    print(f"s={s}: limits expected: 1-s={1-s:.2f} (r->0) and alpha=2-s={2-s:.2f} (r->oo)")
    for r in (0.02, 0.1, 0.3, 0.6, 0.9, 1.1, 1.5, 1.9, 2.1, 2.5, 3.5, 6.5, 12.5):
        T.MASS = np.where(even, 1.0, 3.0)
        D0, H0 = DH(s, r)
        T.MASS = np.where(even, 3.0, 1.0)
        D1, H1 = DH(s, r)
        print(f"  r={r:5.2f}  N(centre 0)={r*D0/H0:.4f}  N(centre 1)={r*D1/H1:.4f}  averaged N={r*(D0+3*D1)/(H0+3*H1):.4f}")
