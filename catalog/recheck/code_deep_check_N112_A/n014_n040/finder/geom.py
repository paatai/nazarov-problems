# Curated by Paata Ivanisvili
# Floating point geometry helpers (used only to FIND certificates; the verifier has its own exact versions).
import numpy as np
from math import lgamma, exp, sqrt, pi, log
from functools import lru_cache


def a0(n):
    """kappa_n / (2 kappa_{n-1})"""
    return 0.5 * sqrt(pi) * exp(lgamma((n + 1) / 2) - lgamma(n / 2 + 1))


def I_mom(n, k, i):
    """int_0^1 v^i (1-k v)^(n-1) dv for i=0,2,4,.. via e'=1-k (closed form of l.1857)"""
    e = 1.0 - k
    from math import comb
    return sum(comb(l + i, i) * e ** l for l in range(n)) / (n * comb(n + i, i))


def J2_plateau(n, Y0):
    b = (n * Y0 - 1) / (n - 1)
    return b ** 3 / 3 + (1 - b) * (b * b / n + 2 * b * (1 - b) / (n * (n + 1)) + 2 * (1 - b) ** 2 / (n * (n + 1) * (n + 2)))


@lru_cache(maxsize=None)
def k_of_Y0(n, Y0):
    lo, hi = 0.0, 1.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if I_mom(n, mid, 0) > Y0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


@lru_cache(maxsize=None)
def L0(n, C):
    Y0 = a0(n) / C
    if Y0 >= 1:
        return sqrt(3.0 / (n + 2))
    if Y0 <= 1.0 / n:
        return sqrt((n + 1) / 2)
    k = k_of_Y0(n, Y0)
    return sqrt(Y0 / ((n + 2) * I_mom(n, k, 2)))


@lru_cache(maxsize=None)
def H0(n, C):
    Y0 = a0(n) / C
    Y0 = min(1.0, max(1.0 / n, Y0))
    return sqrt(Y0 / ((n + 2) * J2_plateau(n, Y0)))


def r_mult(n, J):
    """r_j for even j=0..J (dict)"""
    r = {0: 1.0}
    j = 0
    while j < J:
        r[j + 2] = -(j + 1) / (j + n - 1) * r[j]
        j += 2
    return r


def lam(n, j):
    return j * (j + n - 2)


def P_gegen(n, J, xi):
    """normalised zonal polynomials P_j(xi), P_j(1)=1, j=0..J, dimension n"""
    P = [1.0, xi]
    for j in range(1, J):
        # (j+n-2) P_{j+1} = (2j+n-2) xi P_j - j P_{j-1}
        P.append(((2 * j + n - 2) * xi * P[j] - j * P[j - 1]) / (j + n - 2))
    return P


def S_n(n):
    return exp((n / 2 * log(pi * (n + 2)) - lgamma(1 + n / 2) - 1.2296 * n) / (n - 1))


if __name__ == "__main__":
    for n in range(16, 26):
        print(n, "a0", round(a0(n), 5), "S_n", round(S_n(n), 4))
    n = 16
    for C in [0.7, 0.8, 0.85, 0.9, 0.95, 1.0, 1.05, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7]:
        print(C, "L0", round(L0(n, C), 4), "H0", round(H0(n, C), 4), "smax=1/L0", round(1 / L0(n, C), 4))
    print({j: round(v, 6) for j, v in r_mult(16, 12).items()})
    print({j: round(-lam(16, j) * v, 4) for j, v in r_mult(16, 24).items()})
