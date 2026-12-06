"""Numerical sanity check of the explicit constants in Lemmas 3.1, 3.2 and Theorem 1.2(b) of the paper.

|D_N(x)| = |sin(pi N x) / sin(pi x)| is integrated by Gauss-Legendre on panels [k/N, (k+1)/N], so every kink of |.| sits at a
panel boundary.
Usage: python3 -u check_constants.py
"""
import numpy as np

X16, W16 = np.polynomial.legendre.leggauss(16)
KAPPA0 = 3 - 2 / np.pi + 4 / np.pi**2 * (1 - np.log(2))


def int_absD(N, a, b):
    """int_a^b |D_N(x)| dx for 0 <= a < b, panels aligned with the zeros k/N."""
    edges = np.arange(np.ceil(a * N), np.floor(b * N) + 1) / N
    edges = np.unique(np.concatenate(([a], edges[(edges > a) & (edges < b)], [b])))
    lo, hi = edges[:-1, None], edges[1:, None]
    x = 0.5 * (hi - lo) * X16[None, :] + 0.5 * (hi + lo)
    f = np.abs(np.sin(np.pi * N * x) / np.sin(np.pi * x))
    return float(np.sum(0.5 * (hi - lo)[:, 0] * (f @ W16)))


def L(N):
    return 2 * int_absD(N, 0.0, 0.5)


def dilated(N, g):
    """int_{-1/2}^{1/2} |D_N(g t)| dt = (2/g) int_0^{g/2} |D_N|."""
    return 2 / g * int_absD(N, 0.0, g / 2)


if __name__ == "__main__":
    print("kappa0 = %.6f" % KAPPA0)
    for N in [8, 16, 64, 256, 1024, 4096, 65536]:
        LN = L(N)
        bnd22 = 4 / np.pi**2 * np.log(N) + KAPPA0
        eps = 1 / np.log(N)
        g = 2 - 2 * eps
        exact = dilated(N, g)
        tail = 2 * int_absD(N, eps, 0.5)
        ident = (LN + tail) / g
        tail_bnd = 2 / np.pi * np.log(2 / (np.pi * eps))
        proof_bnd = (2 / np.pi**2 * np.log(N) + KAPPA0 / 2 + np.log(2 / (np.pi * eps)) / np.pi) / (1 - eps)
        eq13 = (2 / np.pi**2 * np.log(N) + np.log(np.log(N)) / np.pi + 1.11) / (1 - eps)
        H = float(np.sum(1.0 / np.arange(1, N + 1)))
        print("N=%6d  L_N=%.5f <= %.5f %s | tail %.4f <= %.4f %s | Lemma3.1 |exact-ident|=%.1e | "
              "dilated %.5f <= proof %.5f <= (1.3) %.5f %s | dilated/H_N=%.4f  L_N/H_N=%.4f"
              % (N, LN, bnd22, LN <= bnd22, tail, tail_bnd, tail <= tail_bnd, abs(exact - ident),
                 exact, proof_bnd, eq13, exact <= proof_bnd <= eq13, exact / H, LN / H), flush=True)
