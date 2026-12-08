"""Normalised Ferrers functions p_n^mu(theta), int_0^pi p^2 sin = 1, p > 0 near 0.

Upward recurrence in the degree with per-point rescaling (float64), returning
(sign, log|p|) and p'/p.  Used only as numerical evidence.
"""
import numpy as np
from math import lgamma, log


def log_cm(m):
    # c_m^2 = (2m+1)/2 * (2m-1)!!/(2m)!!  ;  (2m-1)!!/(2m)!! = Gamma(m+1/2)/(sqrt(pi) Gamma(m+1))
    return 0.5 * (log((2 * m + 1) / 2.0) + lgamma(m + 0.5) - 0.5 * log(np.pi) - lgamma(m + 1))


def pnm(n, m, theta):
    """Return sign(p), log|p|, p'(theta)/p(theta) for normalised p_n^m at theta (array)."""
    th = np.asarray(theta, dtype=float)
    c, s = np.cos(th), np.sin(th)
    logscale = log_cm(m) + m * np.log(s)
    a = np.zeros_like(th)          # p_{k-1}
    b = np.ones_like(th)           # p_k, k = m
    if n == m:
        pn, pn1, k = b, a, m
    else:
        a, b = b, np.sqrt(2 * m + 3) * c * b   # k = m+1
        k = m + 1
        while k < n:
            k += 1
            ak = np.sqrt((4.0 * k * k - 1) / (k * k - m * m))
            bk = np.sqrt((2.0 * k + 1) * ((k - 1) ** 2 - m * m) / ((2.0 * k - 3) * (k * k - m * m)))
            a, b = b, ak * c * b - bk * a
            big = np.abs(b) > 1e150
            if np.any(big):
                a[big] *= 1e-150
                b[big] *= 1e-150
                logscale[big] += 150 * np.log(10.0)
        pn, pn1 = b, a
    # sin(theta) p_n' = n cos p_n - sqrt((2n+1)(n^2-m^2)/(2n-1)) p_{n-1}
    coef = np.sqrt((2.0 * n + 1) * (n * n - m * m) / (2.0 * n - 1)) if n > m else 0.0
    dp_over_p = (n * c * pn - coef * pn1) / (s * pn)
    with np.errstate(divide="ignore"):
        logabs = np.log(np.abs(pn)) + logscale
    return np.sign(pn), logabs, dp_over_p


def p_and_dp(n, m, theta):
    sg, la, r = pnm(n, m, theta)
    p = sg * np.exp(la)
    return p, r * p


def zeros(n, m, lo, hi, npts=200000):
    th = np.linspace(lo, hi, npts)
    sg = pnm(n, m, th)[0]
    idx = np.nonzero(sg[:-1] * sg[1:] < 0)[0]
    a, b = th[idx].copy(), th[idx + 1].copy()
    sa = sg[idx].copy()
    for _ in range(50):
        c = 0.5 * (a + b)
        sc = pnm(n, m, c)[0]
        same = sc == sa
        a = np.where(same, c, a)
        b = np.where(same, b, c)
    return 0.5 * (a + b)
