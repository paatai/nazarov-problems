"""Hostile audit C: spot checks of the (H)-dependent golden route and of Section 6 of blind_reconstruction_B.md.

(1) golden stacks Y'_m = Y_{m,3}(g^(F_m)), F_m in the paper's indexing (F_1 = 1, F_2 = 2): exact log I_1 vs the bounds
    of Lemma 2.4(c), (d); the target quotes 30.08, 29.23, 34.77 at m = 9.
(2) Lemma 4.2: sigma(g^(N)) >= 4 / (sqrt5 (N-1) + 1/2) >= 1/N.
(3) Section 6 threshold: log((2/3) f_alpha(2)) / log 3 with f_alpha(2) = I_1(g^(3)) = P_2(alpha).
(4) Section 5.4(1): a tau-Leja continuation (..., 0, r w) inside the closed disc forces r >= tau; illustrated on the
    example of Remark rem:C(2) (4th roots of unity, then 0).
"""
import math
import numpy as np
from itau_core import log_itau, stack, min_sep

ALPHA = (math.sqrt(5) - 1) / 2


def golden_block(N):
    return np.concatenate([[0.0], np.exp(2j * np.pi * ALPHA * np.arange(N))])


def PF(m):
    a, b = 1, 2
    for _ in range(m - 1):
        a, b = b, a + b
    return a


if __name__ == "__main__":
    print("(1) golden stacks")
    for m in range(2, 10):
        N = PF(m)
        w = golden_block(N)
        lw = log_itau(w)
        y, _ = stack(w, m, 3.0)
        ly = log_itau(y)
        lo = (m - 1) * math.log(2 / 3) + m * lw
        hi = (m - 1) * math.log(4 / 3) + m * lw
        print("   m = %d, F_m = %3d, q = %4d: log I_1 = %.4f ; Lemma 2.4(c) %.4f ; Lemma 2.4(d) %.4f" % (m, N, m * N, ly, lo, hi))

    print("(2) Lemma 4.2")
    worst = np.inf
    for N in range(2, 400):
        s = min_sep(golden_block(N)[1:], N - 1)
        b = 4 / (math.sqrt(5) * (N - 1) + 0.5)
        worst = min(worst, s / b)
        assert b >= 1 / N
    print("   N < 400: min sigma(g^(N)) / [4 / (sqrt5 (N-1) + 1/2)] = %.4f (>= 1 required)" % worst)

    print("(3) Section 6 threshold")
    f2 = math.exp(log_itau(golden_block(3)))
    print("   f_alpha(2) = I_1(g^(3)) = %.6f ; log((2/3) f_alpha(2)) / log 3 = %.4f" % (f2, math.log(2 / 3 * f2) / math.log(3)))

    print("(4) tau-Leja continuation through the centre")
    x = np.array([1, 1j, -1, -1j, 0], dtype=complex)
    th = np.linspace(0, 2 * np.pi, 20001)
    for tau in (0.5, 0.3, 0.1):
        best = 0.0
        for r in np.linspace(0.001, 1, 1000):
            z = r * np.exp(1j * th)
            ok = np.max(np.prod(np.abs(z[:, None] - x[None, :]), axis=1))
            m = np.max(np.prod(np.abs(np.exp(1j * th)[:, None] - x[None, :]), axis=1))
            if ok >= tau * m:
                best = r
                break
        print("   tau = %.1f: smallest admissible radius of x_6 after (1, i, -1, -i, 0) = %.3f (claim: >= tau)" % (tau, best))
