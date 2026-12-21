#!/usr/bin/env python3
"""Evidence for B8 (polynomials in a fixed class) and B9 (analytic functions on G_r).

1. exact identity 2^j T_d^{(j)}(1)/j! = 4^j (d/(d+j)) C(d+j,2j), and T_d^{(j)}(1) against numpy;
2. V. A. Markov spot check on [0,1] for random real polynomials;
3. Lambda_A(d) for A = j/r versus 2 arcsinh(sqrt r) d, and N_A(e^{-Lambda}) versus e^{e/r} 2 arcsinh(sqrt r) d;
4. B9: e^{e/r} m - 1 <= N_{j/r}(e^{-L}) < e^{e/r}(m+1), m = floor(L);
5. A = j log(j+e): Lambda_A(d) <= d log 16 and log Lambda_A(d)/log d -> 1.

Usage: nice -n 10 python3 b8_b9_checks.py
"""
import math
from fractions import Fraction

import mpmath as mp
import numpy as np
from numpy.polynomial import Chebyshev

mp.mp.dps = 40
rng = np.random.default_rng(2026)


def Tdj1(d, j):
    v = Fraction(1)
    for k in range(j):
        v *= Fraction(d * d - k * k, 2 * k + 1)
    return v


def check_identity():
    for d in range(1, 41):
        for j in range(0, d + 1):
            lhs = Fraction(2 ** j) * Tdj1(d, j) / math.factorial(j)
            rhs = Fraction(4 ** j) * Fraction(d, d + j) * math.comb(d + j, 2 * j)
            assert lhs == rhs, (d, j)
    for d in range(1, 21):
        T = Chebyshev.basis(d)
        for j in range(0, d + 1):
            val = T.deriv(j)(1.0) if j else T(1.0)
            ex = float(Tdj1(d, j))
            assert abs(val - ex) <= 1e-9 * max(1.0, abs(ex)), (d, j, val, ex)
    print("identity 2^j T_d^(j)(1)/j! = 4^j d/(d+j) C(d+j,2j): verified exactly for d <= 40; numpy check d <= 20")


def markov_spot_check(trials=400):
    x = np.linspace(0.0, 1.0, 20001)
    worst = 0.0
    for _ in range(trials):
        d = int(rng.integers(1, 11))
        P = Chebyshev(rng.normal(size=d + 1), domain=[0, 1])
        normP = np.max(np.abs(P(x)))
        for j in range(1, d + 1):
            ratio = np.max(np.abs(P.deriv(j)(x))) / (2 ** j * float(Tdj1(d, j)) * normP)
            worst = max(worst, ratio)
    print(f"V. A. Markov on [0,1], {trials} random polynomials of degree <= 10: max ratio = {worst:.4f} (theorem: <= 1)")


def Lambda_cauchy(d, r):
    j = np.arange(0, d + 1, dtype=float)
    from scipy.special import gammaln  # noqa: E402

    vals = j * math.log(4 * r) + np.log(d / (d + j)) + gammaln(d + j + 1) - gammaln(2 * j + 1) - gammaln(d - j + 1)
    return float(np.max(vals))


def N_cauchy(L, r, theta=math.e):
    """max{N >= m : r (H_N - H_m) < theta}, m = floor(L)."""
    m = int(math.floor(L))
    Hm = mp.harmonic(m)
    lo, hi = m, int(math.exp(theta / r) * (m + 1)) + 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if r * (mp.harmonic(mid) - Hm) < theta:
            lo = mid
        else:
            hi = mid
    return lo


def cauchy_tables():
    print("\nB8, A = j/r: Lambda(d) vs 2 asinh(sqrt r) d, and N_A(e^{-Lambda}) vs e^{e/r} 2 asinh(sqrt r) d")
    print(" r | d | Lambda | (2asinh(sqrt r)d - Lambda)/log d | N_A(e^-Lambda) | N/(e^{e/r} 2asinh d) | (N e^{-e/r} - 2asinh d)/log d")
    for r in (0.25, 1.0, 4.0):
        s = 2 * math.asinh(math.sqrt(r))
        for d in (10, 100, 1000, 10000, 100000):
            Lam = Lambda_cauchy(d, r)
            N = N_cauchy(Lam, r)
            print(
                f"{r} | {d} | {Lam:.2f} | {(s * d - Lam) / math.log(d):.3f} | {N} | {N / (math.exp(math.e / r) * s * d):.5f} | "
                f"{(N * math.exp(-math.e / r) - s * d) / math.log(d):.3f}"
            )


def b9_check():
    print("\nB9: e^{e/r} m - 1 <= N_{j/r}(e^{-L}) < e^{e/r}(m+1)")
    ms = list(range(0, 301)) + [500, 1000, 5000, 10 ** 5, 10 ** 7]
    for r in (0.1, 0.3, 1.0, 3.0, 10.0):
        E = math.exp(math.e / r)
        lo_slack, hi_slack, ok = float("inf"), float("inf"), True
        for m in ms:
            N = N_cauchy(m + 0.5, r)
            lower, upper = E * m - 1, E * (m + 1)
            ok &= (N >= lower - 1e-9) and (N < upper)
            lo_slack = min(lo_slack, N - lower)
            hi_slack = min(hi_slack, upper - N)
        print(f"r = {r}: inequalities hold for all {len(ms)} values of m: {ok}; min slack lower {lo_slack:.3f}, upper {hi_slack:.3f}")


def jlogj_table():
    print("\nB8, A = j log(j+e): Lambda(d) <= d log 16 and log Lambda / log d")
    from scipy.special import gammaln  # noqa: E402

    for d in (10, 100, 1000, 10 ** 4, 10 ** 5, 10 ** 6):
        j = np.arange(0, d + 1, dtype=float)
        loglog_cum = np.concatenate([[0.0], np.cumsum(np.log(np.log(np.arange(1, d + 1) + math.e)))])
        vals = j * math.log(4) + np.log(d / (d + j)) + gammaln(d + j + 1) - gammaln(2 * j + 1) - gammaln(d - j + 1) - loglog_cum
        Lam = float(np.max(vals))
        jstar = int(np.argmax(vals))
        print(f"d = {d}: Lambda = {Lam:.4g}, Lambda/(d log 16) = {Lam / (d * math.log(16)):.4f}, "
              f"log Lambda/log d = {math.log(Lam) / math.log(d):.4f}, argmax j/d = {jstar / d:.4f}")


if __name__ == "__main__":
    check_identity()
    markov_spot_check()
    cauchy_tables()
    b9_check()
    jlogj_table()
