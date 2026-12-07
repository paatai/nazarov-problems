"""Shared numerics for blind reconstruction A (evidence only, not proof)."""
import numpy as np
from scipy import fft as sfft

WORKERS = 2  # at most 2 cores


def frac_coeffs_rational(p, q, lam):
    v = np.arange(lam + 1, dtype=np.int64)
    return ((p * v) % q).astype(np.float64) / q


def frac_coeffs_irrational(alpha_num, lam):
    """{alpha v} for v=0..lam; alpha_num is a float (double precision is enough for lam <= 1e8)."""
    v = np.arange(lam + 1, dtype=np.float64)
    x = alpha_num * v
    return x - np.floor(x)


def l1_norm_trigpoly(a, oversample=8):
    """Approximate int_0^1 |sum_v a_v e(vt)| dt by an equispaced Riemann sum with M = oversample*len(a) nodes
    (M even).  For real a_v, |S(k/M)| = |rfft(a)[k]| and |S| is symmetric about 1/2."""
    n = len(a)
    M = int(oversample * n)
    M += M % 2
    X = np.abs(sfft.rfft(a, n=M, workers=WORKERS))
    return (X[0] + 2.0 * X[1:M // 2].sum() + X[M // 2]) / M


def I_lambda_rational(p, q, lam, oversample=8):
    return l1_norm_trigpoly(frac_coeffs_rational(p, q, lam), oversample)


def I_lambda_irrational(alpha, lam, oversample=8):
    return l1_norm_trigpoly(frac_coeffs_irrational(alpha, lam), oversample)


def target(lam, q=None):
    """(2/pi^3)[log^2 lam - (log^+(lam/q))^2]  (q=None: irrational main term (2/pi^3) log^2 lam)."""
    L2 = np.log(lam) ** 2
    if q is not None:
        L2 -= max(np.log(lam / q), 0.0) ** 2
    return 2.0 / np.pi ** 3 * L2


def D(lam, t):
    v = np.arange(lam + 1)
    return np.exp(2j * np.pi * np.outer(np.atleast_1d(t), v)).sum(axis=1)
