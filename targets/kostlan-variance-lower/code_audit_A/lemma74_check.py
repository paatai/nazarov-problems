#!/usr/bin/env python3
"""Numerical check of Lemma 7.4 of constructor_A.md: for b = T rho_n, rho_n(u) = (1+|u|^2/n)^(-n/2),
I(T,R) = int_{B(0,R)} prod_l (1+|lambda_l(D^2 b)|+|Db|) exp(-lambda |Db|^2/2) du
should be O(R^(m-1)) when T R^(m+2) e^(-R^2/2) = 1 (the (9.1) endpoint) and at the minimal T = e^(R^2/2-1) R^(-(m+2)) allowed by
Lemma 7.4, but of order R^m without the lower bound on T (e.g. T = 1).
Radial quadrature; eigenvalues from the exact formulas: tangential -b/q (mult. m-1), radial (b/q)((1+2/n)|u|^2/q - 1).
Usage: python3 lemma74_check.py"""
import numpy as np
from scipy.special import gamma

lam = 0.5


def I(logT, R, m, n):
    rho = np.concatenate([np.logspace(-14, 0, 400001)[:-1], np.linspace(1.0, R, 800001)])
    q = 1.0 + rho ** 2 / n
    logb = logT - 0.5 * n * np.log1p(rho ** 2 / n) - np.log(q)          # log(b/q)
    loggrad = logb + np.log(rho)
    alive = loggrad < 20.0                     # elsewhere exp(-lam |Db|^2/2) < exp(-1e17)
    bq = np.exp(np.where(alive, logb, 0.0))
    grad = np.exp(np.where(alive, loggrad, 0.0))
    lt = bq
    lr = bq * np.abs((1 + 2.0 / n) * rho ** 2 / q - 1)
    integrand = (1 + lr + grad) * (1 + lt + grad) ** (m - 1) * np.exp(-lam * grad ** 2 / 2) * rho ** (m - 1)
    integrand = np.where(alive, integrand, 0.0)
    area = 2 * np.pi ** (m / 2) / gamma(m / 2)
    return area * np.trapezoid(integrand, rho)


for m in (2, 3, 4):
    print("m=%d" % m)
    for R in (4, 8, 16, 32, 64, 128):
        n = R ** 4
        logT = max(0.0, R * R / 2 - (m + 2) * np.log(R))
        logTmin = max(0.0, R * R / 2 - 1 - (m + 2) * np.log(R))
        v = I(logT, R, m, n)
        vmin = I(logTmin, R, m, n)
        v1 = I(0.0, R, m, n)
        print("  R=%3d  T=e^%.1f: I=%.4g  I/R^(m-1)=%.3f  |  T=e^%.1f (min): I/R^(m-1)=%.3f  |  T=1: I/R^m=%.3f"
              % (R, logT, v, v / R ** (m - 1), logTmin, vmin / R ** (m - 1), v1 / R ** m))
