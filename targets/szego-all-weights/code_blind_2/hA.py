# Curated by Paata Ivanisvili
"""H_A(x) for finitely supported x by the trace formula (multi-precision)."""
from math import comb
from fractions import Fraction
import numpy as np
import mpmath as mp

mp.mp.dps = 60


def catalan(j):
    return comb(2 * j, j) // (j + 1)


def mom(j):
    """(1/pi) int_{-2}^2 t^j sqrt(4-t^2) dt"""
    return 0 if j % 2 else 2 * catalan(j // 2)


def polymul(a, b):
    r = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            r[i + j] += u * v
    return r


def phi_poly(A):
    """A: list of coefficients (ascending).  Returns Phi (ascending) and c_A."""
    d = len(A) - 1
    dphi = [Fraction(0)] * (d + 2)
    for i, a in enumerate(A):
        dphi[i + 1] += a
    # (A(t)-A(z))/(t-z) = sum_i a_i sum_{l=0}^{i-1} t^l z^{i-1-l}
    for i, a in enumerate(A):
        for l in range(i):
            dphi[i - 1 - l] -= a * mom(l)
    phi = [Fraction(0)] + [c / (i + 1) for i, c in enumerate(dphi)]
    cA = sum(a * mom(i) for i, a in enumerate(A))
    return phi, cA


def tomp(c):
    c = Fraction(c)
    return mp.mpf(c.numerator) / mp.mpf(c.denominator)


def bandmul(D, p, q, n):
    """D: dict offset -> array M[i, i+off]; multiply by J (p[i] couples i-1,i)."""
    R = {}
    zero = np.array([mp.mpf(0)] * n, dtype=object)

    def add(off, idx, vals):
        if off not in R:
            R[off] = zero.copy()
        R[off][idx] = R[off][idx] + vals
    for off, v in D.items():
        i = np.arange(n)
        k = i + off
        ok = (k >= 0) & (k < n)
        ii = i[ok]
        kk = k[ok]
        # (M J)[i, k] = M[i,k] J[k,k]
        add(off, ii, v[ii] * q[kk])
        # to column k+1: J[k,k+1]=p[k+1]
        ok2 = kk + 1 < n
        add(off + 1, ii[ok2], v[ii[ok2]] * p[kk[ok2] + 1])
        ok3 = kk - 1 >= 0
        add(off - 1, ii[ok3], v[ii[ok3]] * p[kk[ok3]])
    return R


def HA(x, j0, A):
    """x: list of values x_{j0}, x_{j0+1}, ...; j0 even."""
    phi, cA = phi_poly(A)
    L = len(phi) + 2
    m = (len(x) + 1) // 2 + 1
    n = m + 2 * L
    p = np.array([mp.mpf(1)] * n, dtype=object)
    q = np.array([mp.mpf(0)] * n, dtype=object)
    assert j0 % 2 == 0
    for i, v in enumerate(x):
        s = i // 2 + L
        if i % 2 == 0:
            p[s] = 1 + mp.mpf(v) / 2
        else:
            q[s] = mp.mpf(v)
    p0 = np.array([mp.mpf(1)] * n, dtype=object)
    q0 = np.array([mp.mpf(0)] * n, dtype=object)
    one = np.array([mp.mpf(1)] * n, dtype=object)
    D = {0: one.copy()}
    D0 = {0: one.copy()}
    tot = mp.mpf(0)
    for k in range(1, len(phi)):
        D = bandmul(D, p, q, n)
        D0 = bandmul(D0, p0, q0, n)
        c = tomp(phi[k])
        lo, hi = L // 2, n - L // 2
        if 0 in D:
            tot += c * mp.fsum((D[0] - D0[0])[lo:hi]) if 0 in D0 else c * mp.fsum(D[0][lo:hi])
    tot -= tomp(cA) * mp.fsum(mp.log(v) for v in p)
    return tot


def poly_from_factors(fs):
    r = [Fraction(1)]
    for f in fs:
        r = polymul(r, [Fraction(c) for c in f])
    return r
