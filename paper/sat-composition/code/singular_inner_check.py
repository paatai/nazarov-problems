"""Hostile-audit check (evidence only) of Theorem A / Cor. 6.3 for the atomic singular inner function
    S_c(z) = exp(-c (1+z)/(1-z)),  S_c(0) = e^{-c}.
Exact Taylor coefficients: S_c^n = exp(-x (1+z)/(2(1-z)))... with x = 2nc,
    [z^k] S_c^n = e^{-x/2} L_k^{(-1)}(x)        (generating function of Laguerre polynomials, alpha = -1).
On T minus {1}: S_c(e^{it}) = exp(-i c cot(t/2)), so beta = |S_c'| = c / (2 sin^2(t/2)); beta(1) = infinity.
Prediction of Theorem A: lim_n sum_{k>=n} |[z^k] S_c^n|^2 = m{beta > 1} = arccos(1-c)/pi (c < 2), = 1 (c >= 2).
Lower bound of Cor. 6.3(iii) / Prop. 6.3': arccos(e^{-c})/pi.
The recurrence (k+1) L_{k+1} = (2k - x) L_k - (k-1) L_{k-1} is run with running rescaling (log-scale bookkeeping),
cross-checked against mpmath (50 digits) at small n and against an FFT on |z| = r < 1.
Single-threaded.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import mpmath as mp


def coeffs_laguerre(n, c, kmax):
    """|[z^k] S_c^n|^2 for k = 0..kmax-1, by the scaled forward recurrence."""
    x = 2.0 * n * c
    out = np.empty(kmax)
    # true value = val * exp(logs - x/2)
    a_prev, a_cur = 1.0, -x          # L_0, L_1 (unscaled start)
    logs = 0.0
    out[0] = np.exp(2 * (logs - x / 2)) * a_prev ** 2
    if kmax > 1:
        out[1] = np.exp(2 * (logs - x / 2)) * a_cur ** 2
    for k in range(1, kmax - 1):
        a_next = ((2 * k - x) * a_cur - (k - 1) * a_prev) / (k + 1)
        a_prev, a_cur = a_cur, a_next
        s = max(abs(a_prev), abs(a_cur))
        if s > 1e100 or (0 < s < 1e-100):
            a_prev /= s
            a_cur /= s
            logs += np.log(s)
        out[k + 1] = np.exp(2 * (logs - x / 2) + 2 * np.log(abs(a_cur))) if a_cur != 0 else 0.0
    return out


def coeffs_mpmath(n, c, kmax, dps=60):
    mp.mp.dps = dps
    x = mp.mpf(2) * n * c
    return np.array([float((mp.exp(-x / 2) * mp.laguerre(k, -1, x)) ** 2) for k in range(kmax)])


def coeffs_fft(n, c, M=2**20, L=30.0):
    r = 1.0 - L / M
    t = 2 * np.pi * np.arange(M) / M
    z = r * np.exp(1j * t)
    v = np.exp(-n * c * (1 + z) / (1 - z))
    cc = np.fft.fft(v) / M
    k = np.arange(n)
    return np.abs(cc[:n] * r ** (-k.astype(float))) ** 2


def predicted(c):
    return 1.0 if c >= 2 else np.arccos(1 - c) / np.pi


if __name__ == "__main__":
    # cross-checks of the recurrence
    for (n, c) in [(20, 0.7), (60, 1.5)]:
        a = coeffs_laguerre(n, c, n)
        b = coeffs_mpmath(n, c, n)
        f = coeffs_fft(n, c, M=2**16)
        print("check n=%d c=%.1f: max|rec-mp| = %.2e, max|fft-mp| = %.2e, S_n(rec) = %.8f, S_n(mp) = %.8f"
              % (n, c, np.max(np.abs(a - b)), np.max(np.abs(f - b)), 1 - a.sum(), 1 - b.sum()))
    for (n, c) in [(400, 0.7), (1000, 2.5)]:
        a = coeffs_laguerre(n, c, n)
        f = coeffs_fft(n, c, M=2**20)
        print("check n=%d c=%.1f: S_n(rec) = %.8f, S_n(fft) = %.8f" % (n, c, 1 - a.sum(), 1 - f.sum()))
    print()
    print("Singular inner S_c: S_n = sum_{k>=n} |[z^k]S_c^n|^2 vs prediction arccos(1-c)/pi (1 if c >= 2)")
    for c in [0.1, 0.3, 0.7, 1.0, 1.5, 1.9, 2.5]:
        pred = predicted(c)
        low = np.arccos(np.exp(-c)) / np.pi
        row = []
        for n in [100, 400, 1600, 6400, 25600]:
            S = 1.0 - coeffs_laguerre(n, c, n).sum()
            row.append("n=%5d: %.6f (%+.1e)" % (n, S, S - pred))
        print("c=%.1f pred=%.6f lower bound=%.6f | " % (c, pred, low) + " | ".join(row))
