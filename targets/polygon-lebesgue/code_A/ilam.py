"""Numerical evaluation of I_lambda(alpha) = int_0^1 |sum_{0<=v<=lambda} {alpha v} e(vt)| dt.

Evidence only.  The L^1 norm is computed by a Riemann sum on N = R*M equispaced points
(M >= lambda+1 a fast FFT length, R the oversampling factor), coset by coset, so memory is O(M).
"""
import numpy as np
from fractions import Fraction
import mpmath as mp


def frac_parts(alpha_num, alpha_den, lam):
    """{alpha v}, v=0..lam, for alpha = alpha_num/alpha_den given as Python ints (exact rational arithmetic
    on int64 blocks).  alpha_den may be huge (a good rational approximation of an irrational)."""
    v = np.arange(lam + 1, dtype=object)
    r = (v * alpha_num) % alpha_den
    return np.array([Fraction(int(x), alpha_den) for x in r], dtype=float)


def frac_parts_float(alpha, lam):
    v = np.arange(lam + 1, dtype=np.float64)
    a_hi = np.float64(alpha)
    a_lo = np.float64(mp.mpf(alpha) - mp.mpf(float(a_hi))) if isinstance(alpha, mp.mpf) else 0.0
    x = v * a_hi
    x = x - np.floor(x)
    x = x + v * a_lo
    return x - np.floor(x)


def good_fft_len(n):
    m = 1
    while m < n:
        m *= 2
    for cand in sorted({m, 3 * m // 4, 5 * m // 8, 9 * m // 16}):
        if cand >= n:
            return cand
    return m


def l1_norm(coef, R=8):
    """int_0^1 |sum_v coef[v] e(vt)| dt via Riemann sum on R*M points."""
    n = len(coef)
    M = good_fft_len(n)
    N = R * M
    v = np.arange(n)
    tot = 0.0
    for r in range(R):
        c = np.zeros(M, dtype=np.complex128)
        c[:n] = coef * np.exp(2j * np.pi * v * r / N)
        vals = np.fft.ifft(c) * M
        tot += np.abs(vals).sum()
    return tot / N


def I_lambda(alpha, lam, R=8):
    return l1_norm(frac_parts_float(alpha, lam), R)


def S_rational_formula(p, q, lam, t):
    """Exact formula C1: S_lambda(p/q; t) = (q-1)/(2q) D(t) + sum_{k=1}^{q-1} D(t - pk/q) / (q (e(k/q)-1))."""
    t = np.asarray(t, dtype=float)

    def D(x):
        return np.sum(np.exp(2j * np.pi * np.outer(x, np.arange(lam + 1))), axis=1)

    out = (q - 1) / (2 * q) * D(t)
    for k in range(1, q):
        w = 1.0 / (q * (np.exp(2j * np.pi * k / q) - 1))
        out = out + w * D(t - p * k / q)
    return out


def S_direct(alpha_frac, lam, t):
    v = np.arange(lam + 1)
    return np.exp(2j * np.pi * np.outer(np.asarray(t), v)) @ alpha_frac


if __name__ == "__main__":
    # check C1 on random rationals
    rng = np.random.default_rng(1)
    for (p, q, lam) in [(3, 7, 20), (5, 13, 40), (8, 21, 21), (34, 89, 200), (17, 60, 7)]:
        t = rng.random(5)
        fp = np.array([(p * v % q) / q for v in range(lam + 1)])
        a = S_direct(fp, lam, t)
        b = S_rational_formula(p, q, lam, t)
        print("C1 check p/q=%d/%d lam=%d  max|diff|=%.2e  max|S|=%.2e" % (p, q, lam, np.max(np.abs(a - b)), np.max(np.abs(a))))
    # oversampling convergence
    mp.mp.dps = 40
    phi = (mp.sqrt(5) - 1) / 2
    for lam in [1000, 10000]:
        print(lam, [round(I_lambda(phi, lam, R), 6) for R in (4, 8, 16, 32)])
