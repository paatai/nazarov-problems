"""Shared helpers for the numerical illustrations in Section 8 of main.tex.

Fractional parts: an irrational alpha is given by partial quotients; we replace it by a
convergent P/Q with 2^40 <= Q < 2^49.  For 0 < v < Q one has {v alpha} = {vP/Q} + gamma v with
|gamma v| < v/(Q^2), and no wrap-around occurs, so r_v/Q with r_v = vP mod Q (computed exactly in
int64 arithmetic) agrees with {v alpha} to about 1e-16 for the ranges used here.

L^1 norms: Riemann sums of |P| on 32M equispaced points (M >= number of coefficients, an FFT
length), computed coset by coset; the sum over the even cosets is the Riemann sum on 16M points,
and the difference of the two is reported as an accuracy indicator.
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")

import numpy as np
import scipy.fft as sfft

WORKERS = 2
TWO_OVER_PI3 = 2.0 / np.pi ** 3


def convergents(a):
    """Convergents p_n/q_n of [a_0; a_1, a_2, ...] as a list of (p_n, q_n)."""
    p0, q0, p1, q1 = 1, 0, a[0], 1
    out = [(p1, q1)]
    for an in a[1:]:
        p0, q0, p1, q1 = p1, q1, an * p1 + p0, an * q1 + q0
        out.append((p1, q1))
    return out


def big_convergent(a, lo=2 ** 40, hi=2 ** 49):
    for p, q in convergents(a):
        if lo <= q < hi:
            return p, q
    raise ValueError("extend the partial quotients")


def residues(P, Q, n):
    """r_v = vP mod Q for v = 0..n-1, exactly, for 0 <= P < Q < 2^49 and n <= 2^24."""
    assert 0 <= P < Q < 2 ** 49 and n <= 2 ** 24
    B = 2 ** 12
    j = np.arange(B, dtype=np.int64)
    base = (j * P) % Q
    nb = (n + B - 1) // B
    b = np.arange(nb, dtype=np.int64)
    off = (b * ((B * P) % Q)) % Q
    r = (off[:, None] + base[None, :]) % Q
    return r.reshape(-1)[:n]


def frac_parts(P, Q, n, theta=0.0):
    """{vP/Q + theta}, v = 0..n-1, as float64."""
    x = residues(P, Q, n).astype(np.float64) / float(Q)
    if theta:
        x = x + theta
        x -= np.floor(x)
    return x


def fft_len(n):
    m = 1
    while m < n:
        m *= 2
    for c in sorted({m, 3 * m // 4, 5 * m // 8}):
        if c >= n:
            return c
    return m


def l1_norm(coef, R=32):
    """Riemann sums of |sum_v coef[v] e(vt)| on R*M and (R/2)*M points."""
    n = len(coef)
    M = fft_len(n)
    N = R * M
    v = np.arange(n, dtype=np.float64)
    sums = np.zeros(R)
    buf = np.zeros(M, dtype=np.complex128)
    for r in range(R):
        buf[:] = 0
        buf[:n] = coef * np.exp(2j * np.pi * v * (r / N))
        vals = sfft.ifft(buf, workers=WORKERS, overwrite_x=True)
        sums[r] = np.abs(vals).sum()
    fine = sums.sum() / R
    coarse = sums[0::2].sum() / (R // 2)
    return fine, coarse


MAX_ACC = [0.0]


def sawtooth_l1(P, Q, lam, theta=0.0):
    """||sum_{0<=v<=lam} {v alpha + theta} e(vt)||_1 with alpha replaced by P/Q."""
    fine, coarse = l1_norm(frac_parts(P, Q, lam + 1, theta))
    MAX_ACC[0] = max(MAX_ACC[0], abs(fine - coarse))
    return fine, coarse
