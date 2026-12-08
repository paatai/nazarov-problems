"""Numerical check of the key inequality behind R1 (evidence only).

For m >= 1, nu = (m+1-s)/2, P_1(y) = c (1+|y|^2)^{-(m+2 nu)/2} on R^m (probability density),
J(phi) = int P_1(y) |cos(phi) u + sin(phi) y| dy.
R1 (upper bound) <=> max_phi J(phi) = J(pi/2) = rho_m(s).
Single-threaded, small output.
"""
import math
import sys

import numpy as np
from scipy import integrate, special


def rho(m, s):
    return math.exp(special.gammaln((m - s) / 2) + special.gammaln((m + 1) / 2)
                    - special.gammaln(m / 2) - special.gammaln((m + 1 - s) / 2))


def J(m, s, phi):
    nu = (m + 1 - s) / 2.0
    c = math.exp(special.gammaln(m / 2 + nu) - (m / 2) * math.log(math.pi) - special.gammaln(nu))
    cp, sp = math.cos(phi), math.sin(phi)
    # r = tan(a): r^{m-1}(1+r^2)^{-(m+2nu)/2} dr = sin^{m-1}a cos^{2nu-1}a da, and
    # |cp u + sp r th| = (1/cos a) sqrt(cp^2 cos^2 a + sp^2 sin^2 a + 2 sp cp sin a cos a t)
    if m == 1:
        def inner(a):
            ca, sa = math.cos(a), math.sin(a)
            v1 = abs(cp * ca + sp * sa)
            v2 = abs(cp * ca - sp * sa)
            return (v1 + v2)
        sphere = 1.0  # S^0 = {+1,-1}, handled by v1+v2
        f = lambda a: inner(a) * math.cos(a) ** (2 * nu - 2)
        val, _ = integrate.quad(f, 0, math.pi / 2, limit=400)
        return c * val
    wS = 2 * math.pi ** ((m - 1) / 2) / math.gamma((m - 1) / 2)  # |S^{m-2}|

    def inner(a):
        ca, sa = math.cos(a), math.sin(a)
        A = cp * cp * ca * ca + sp * sp * sa * sa
        B = 2 * sp * cp * sa * ca
        if m == 2:
            g = lambda al: math.sqrt(max(A + B * math.cos(al), 0.0))
            v, _ = integrate.quad(g, 0, math.pi, limit=200)
        else:
            g = lambda t: math.sqrt(max(A + B * t, 0.0)) * (1 - t * t) ** ((m - 3) / 2)
            v, _ = integrate.quad(g, -1, 1, limit=200)
        return v * sa ** (m - 1)

    f = lambda a: inner(a) * math.cos(a) ** (2 * nu - 2)
    val, _ = integrate.quad(f, 0, math.pi / 2, limit=400)
    return c * wS * val


if __name__ == "__main__":
    cases = [(1, 0.3), (1, 0.7), (1, 0.95), (2, 1.0), (2, 1.3), (2, 1.6), (2, 1.9), (3, 2.0), (3, 2.5), (3, 2.9),
             (2, 0.5), (3, 1.0), (5, 4.0), (5, 4.7)]
    for (m, s) in cases:
        phis = np.unique(np.concatenate([np.linspace(0, math.pi / 2, 19),
                                         math.pi / 2 - np.array([0.2, 0.1, 0.05, 0.02, 0.01, 0.005])]))
        vals = [J(m, s, p) for p in phis]
        imax = int(np.argmax(vals))
        print(f"m={m} s={s}: rho={rho(m, s):.6f}  J(pi/2)={vals[-1]:.6f}  J(0)={vals[0]:.6f}  "
              f"max J={max(vals):.6f} at phi={phis[imax]:.4f}")
        sys.stdout.flush()
