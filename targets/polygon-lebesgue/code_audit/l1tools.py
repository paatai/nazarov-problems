"""Hostile audit: independent tools for L^1 norms of trigonometric polynomials and exact fractional parts.

Fractional parts {alpha v} are computed EXACTLY as (v*P mod Q)/Q for a convergent P/Q of alpha with
lam < Q < 2^49 (by Lemma 2-type reasoning {v alpha} = {vP/Q} + gamma v exactly for v < q_{N+1}, and
|gamma v| < 2^-60 here, far below float resolution, so no wrap-around errors occur).
L^1 norms: Riemann sum of |P| on R*M equispaced points (M >= deg+1, FFT length), coset by coset.
"""
import numpy as np
import scipy.fft as sfft
import mpmath as mp

WORKERS = 2


def cf_value(a, dps=80):
    mp.mp.dps = dps
    x = mp.mpf(0)
    for ai in reversed(a[1:]):
        x = 1 / (ai + x)
    return a[0] + x


def convergents(a):
    p0, q0, p1, q1 = 1, 0, a[0], 1
    out = [(p1, q1)]
    for ai in a[1:]:
        p0, q0, p1, q1 = p1, q1, ai * p1 + p0, ai * q1 + q0
        out.append((p1, q1))
    return out


def big_convergent(a, lo=2 ** 40, hi=2 ** 49):
    """A convergent P/Q of [a0;a1,...] with lo <= Q < hi (a must be long enough)."""
    for (p, q) in convergents(a):
        if lo <= q < hi:
            return p, q
    raise ValueError("no convergent with denominator in range; extend the partial quotients")


def frac_exact(P, Q, m1, m2, theta_num=0, theta_den=1):
    """{(P/Q) m + theta} for m = m1..m2 exactly (theta = theta_num/theta_den), returned as float64.
    Requires Q*theta_den < 2^49."""
    QQ = Q * theta_den
    PP = (P * theta_den) % QQ
    T = (theta_num * Q) % QQ
    assert QQ < 2 ** 49
    m = np.arange(m1, m2 + 1, dtype=np.int64)
    mm = np.mod(m, QQ)  # nonnegative, < 2^49
    lo = mm & ((1 << 13) - 1)
    mid = (mm >> 13) & ((1 << 13) - 1)
    hi = mm >> 26
    P13 = (PP << 13) % QQ
    P26 = (PP << 26) % QQ
    r = (lo * PP) % QQ
    r = (r + (mid * P13) % QQ) % QQ
    r = (r + (hi * P26) % QQ) % QQ
    r = (r + T) % QQ
    return r.astype(np.float64) / float(QQ)


def fft_len(n):
    m = 1
    while m < n:
        m *= 2
    for c in sorted({m, 3 * m // 4, 5 * m // 8, 9 * m // 16}):
        if c >= n:
            return c
    return m


def l1_norm(coef, R=8, M=None):
    """int_0^1 |sum_{v=0}^{n-1} coef[v] e(vt)| dt by a Riemann sum on R*M points."""
    n = len(coef)
    if M is None:
        M = fft_len(n)
    N = R * M
    v = np.arange(n, dtype=np.float64)
    tot = 0.0
    buf = np.zeros(M, dtype=np.complex128)
    for r in range(R):
        buf[:] = 0
        buf[:n] = coef * np.exp(2j * np.pi * v * (r / N))
        vals = sfft.ifft(buf, workers=WORKERS, overwrite_x=True) * M
        tot += np.abs(vals).sum()
        del vals
    return tot / N


def values_on_grid(coef, M):
    """P(j/M), j=0..M-1, for P(t) = sum_v coef[v] e(vt) (len(coef) <= M)."""
    buf = np.zeros(M, dtype=np.complex128)
    buf[:len(coef)] = coef
    return sfft.ifft(buf, workers=WORKERS) * M
