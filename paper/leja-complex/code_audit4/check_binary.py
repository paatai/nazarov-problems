"""(B1), (B2) and Lemma 8.1 of main.tex, Section 8.

Exact part: in Z[zeta], zeta a primitive 2^P-th root of unity (basis 1, zeta, ..., zeta^{n-1}, n = 2^{P-1},
zeta^n = -1), we compute omega_k(v_k) = prod_{j<k} (v_k - v_j) for every k < 2^P and check that it equals
+-2^{sigma_1(k)} zeta^m for some m (exactly one non-zero coordinate, of absolute value 2^{sigma_1(k)}).
This proves |omega_k(v_k)| = 2^{sigma_1(k)} for these k.
Numerical part: max over a grid of 2^16 points of T of |omega_k| <= 2^{sigma_1(k)} (sanity check of the upper bound,
which holds on the closed disc by the maximum principle).
"""
from fractions import Fraction
import cmath
import math
import sys

import numpy as np

from lib4 import sigma1, theta_num, theta_frac

P = int(sys.argv[1]) if len(sys.argv) > 1 else 8
n = 2 ** (P - 1)

# (B1): bit reversal is a bijection of {0,...,2^h-1}; (B2): theta_{2^h+r} = theta_r + 2^{-h-1}.
for h in range(0, 13):
    assert sorted(theta_num(k, h) if h > 0 else 0 for k in range(2 ** h)) == list(range(2 ** h)), h
for h in range(0, 11):
    for r in range(2 ** h):
        assert theta_frac(2 ** h + r) == theta_frac(r) + Fraction(1, 2 ** (h + 1)), (h, r)
    if h <= P:
        # theta_k * 2^h is an integer for k < 2^h, i.e. v_0..v_{2^h-1} are 2^h-th roots of unity
        assert all((theta_frac(k) * 2 ** h).denominator == 1 for k in range(2 ** h))
print("(B1) bijection checked for h <= 12; (B2) checked exactly for h <= 10, all r < 2^h")


def zeta_pow(e):
    """Coordinates of zeta^e in Z[zeta] (negacyclic)."""
    e %= 2 * n
    vec = np.zeros(n, dtype=object)
    if e < n:
        vec[e] = 1
    else:
        vec[e - n] = -1
    return vec


def mul_monomial_diff(vec, a, b):
    """vec * (zeta^a - zeta^b), negacyclic shifts."""
    def shift(x, e):
        e %= 2 * n
        sgn = 1
        if e >= n:
            e -= n
            sgn = -1
        out = np.empty(n, dtype=object)
        out[e:] = x[: n - e]
        out[:e] = -x[n - e:]
        return sgn * out
    return shift(vec, a) - shift(vec, b)


exps = [theta_num(k, P) for k in range(2 ** P)]  # v_k = zeta^{exps[k]}, zeta = exp(2 pi i / 2^P)
bad = 0
for k in range(2 ** P):
    vec = zeta_pow(0)
    for j in range(k):
        vec = mul_monomial_diff(vec, exps[k], exps[j])
    nz = [(i, c) for i, c in enumerate(vec) if c != 0]
    if not (len(nz) == 1 and abs(nz[0][1]) == 2 ** sigma1(k)):
        bad += 1
        print("FAIL exact", k, nz[:4])
print(f"Lemma 8.1 equality |omega_k(v_k)| = 2^sigma1(k): exact in Z[zeta_(2^{P})] for all k < {2 ** P}; failures: {bad}")

# numerical upper bound on T
M = 2 ** 16
z = np.exp(2j * np.pi * np.arange(M) / M)
vk = np.array([cmath.exp(2j * math.pi * float(theta_frac(k))) for k in range(2 ** P)])
logw = np.zeros(M)
worst = -1.0
for k in range(2 ** P):
    # here logw = log|omega_k(z)| on the grid
    ratio = float(np.max(logw)) - sigma1(k) * math.log(2)
    worst = max(worst, ratio)
    with np.errstate(divide="ignore"):  # grid points that coincide with nodes give log 0 = -inf
        logw += np.log(np.abs(z - vk[k]))
print(f"max over 2^16-point grid of log(|omega_k|/2^sigma1(k)) for k < {2 ** P}: {worst:.3e} (should be <= ~0)")
