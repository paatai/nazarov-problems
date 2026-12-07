"""Direct computation of L_lambda and tL_lambda for the ellipses E_{t,1} = {x1^2/t^2 + x2^2 <= 1}.

L_lambda: the Dirichlet kernel is summed in closed form along the columns k1 = const,
    D(xi) = sum_{|k1| <= t*lam} e(k1 xi1) * sin((2m+1) pi xi2) / sin(pi xi2),  m = m(k1),
and |D| is integrated over Q by the midpoint rule on an N1 x N2 grid (FFT in xi1), with
N1 >= OS*(2*t*lam+1) and N2 >= OS*(2*lam+1), OS = 8; D is even in xi2, so only xi2 > 0 is used.
tL_lambda: tL = (2/pi) int_0^{pi/2} G(2 pi lam r(psi)) dpsi, where r(psi) is the distance
from 0 to the boundary of [-t/2,t/2]x[-1/2,1/2] in the direction psi and
G(X) = int_0^X |J_1|, computed exactly from the zeros of J_1 and int J_1 = -J_0.

Single-threaded (set OMP_NUM_THREADS=1); a few minutes.  Usage: python3 direct.py > direct.txt
"""
import math
import sys

import numpy as np
from scipy.special import j0, jn_zeros


def next_pow2(n):
    return 1 << (int(n) - 1).bit_length()


def L_direct(t, lam, os=8, chunk=32):
    K1 = int(math.floor(t * lam))
    k1 = np.arange(-K1, K1 + 1)
    m = np.floor(np.sqrt(np.maximum(lam * lam - (k1 / t) ** 2, 0.0))).astype(np.int64)
    N1 = next_pow2(os * (2 * K1 + 1))
    N2 = next_pow2(os * (2 * int(math.floor(lam)) + 1))
    # midpoints of the xi2 grid lying in (0, 1/2)
    s = (np.arange(N2 // 2, N2) + 0.5) / N2 - 0.5
    # e(k1 * xi1) at xi1 = -1/2 + (i + 1/2)/N1 equals shift(k1) * e(k1 i / N1)
    shift = np.exp(2j * np.pi * k1 * (-0.5 + 0.5 / N1))
    idx = np.mod(k1, N1)
    total = 0.0
    for start in range(0, len(s), chunk):
        sc = s[start:start + chunk]
        C = np.sin((2 * m[:, None] + 1) * np.pi * sc[None, :]) / np.sin(np.pi * sc[None, :])
        A = np.zeros((N1, len(sc)), dtype=complex)
        A[idx, :] = C * shift[:, None]
        D = np.fft.ifft(A, axis=0) * N1
        total += np.abs(D).sum()
    return 2.0 * total / (N1 * N2)


_zeros_cache = {}


def G_factory(Xmax):
    K = int(Xmax / math.pi) + 10
    if K not in _zeros_cache:
        z = np.concatenate(([0.0], jn_zeros(1, K)))
        S = np.concatenate(([0.0], np.cumsum(np.abs(j0(z[:-1]) - j0(z[1:])))))
        _zeros_cache[K] = (z, S)
    z, S = _zeros_cache[K]

    def G(X):
        k = np.searchsorted(z, X, side="right") - 1
        return S[k] + np.abs(j0(z[k]) - j0(X))

    return G


def tL_direct(t, lam, panels=4000, nodes=16):
    """Composite Gauss-Legendre rule with `panels` panels of `nodes` nodes on each of the two pieces."""
    G = G_factory(2 * math.pi * lam * math.hypot(t, 1) / 2 + 10)
    pc = math.atan(1.0 / t)
    x, w = np.polynomial.legendre.leggauss(nodes)
    total = 0.0
    for a, b, r in ((0.0, pc, lambda p: t / (2 * np.cos(p))), (pc, math.pi / 2, lambda p: 1 / (2 * np.sin(p)))):
        edges = np.linspace(a, b, panels + 1)
        h = 0.5 * np.diff(edges)
        mid = 0.5 * (edges[1:] + edges[:-1])
        p = (mid[:, None] + h[:, None] * x[None, :]).ravel()
        ww = (h[:, None] * w[None, :]).ravel()
        total += np.sum(ww * G(2 * math.pi * lam * r(p)))
    return 2.0 / math.pi * total


def brute_L(t, lam, N=512):
    """Brute force on an N x N midpoint grid (small cases only)."""
    K1 = int(math.floor(t * lam))
    pts = [(a, b) for a in range(-K1, K1 + 1) for b in range(-int(lam), int(lam) + 1)
           if (a / t) ** 2 + b * b <= lam * lam]
    g = (np.arange(N) + 0.5) / N - 0.5
    X1, X2 = np.meshgrid(g, g, indexing="ij")
    D = np.zeros_like(X1)
    for a, b in pts:
        D += np.cos(2 * np.pi * (a * X1 + b * X2))
    return np.abs(D).mean()


if __name__ == "__main__":
    out = sys.stdout
    out.write("checks\n")
    out.write("  brute force t=1, lam=6.37, 512^2 grid:  L = %.6f\n" % brute_L(1, 6.37))
    out.write("  column/FFT  t=1, lam=6.37, OS=4 / 8:    L = %.6f / %.6f\n" % (L_direct(1, 6.37, os=4), L_direct(1, 6.37)))
    out.write("  column/FFT  t=1, lam=6.37, OS=16:       L = %.6f\n" % L_direct(1, 6.37, os=16))
    out.write("  column/FFT  t=4, lam=25.37, OS=4/8/16: L = %.6f / %.6f / %.6f\n" % (L_direct(4, 25.37, os=4), L_direct(4, 25.37), L_direct(4, 25.37, os=16)))
    out.write("  tL t=4, lam=25.37, 2000 / 4000 panels:  %.8f / %.8f\n" % (tL_direct(4, 25.37, panels=2000), tL_direct(4, 25.37)))
    out.flush()
    out.write("\n  t     lambda      L/sqrt(lam)  tL/sqrt(lam)  L/tL\n")
    for t in (1, 4, 16, 64):
        for lam in (25.37, 50.37, 100.37, 200.37):
            L = L_direct(t, lam)
            tL = tL_direct(t, lam)
            out.write("  %-4d  %-9.2f  %10.4f  %12.4f  %8.4f\n" % (t, lam, L / math.sqrt(lam), tL / math.sqrt(lam), L / tL))
            out.flush()
