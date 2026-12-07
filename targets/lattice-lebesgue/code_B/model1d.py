"""1D model constant for the corner computation of constructor_B.md, section 3.

g_L^{(N)}(s) = sum_{j=0}^{N-1} betahat(j/L) e(js), betahat(xi) = (sin(pi xi/8)/(pi xi/8))^2.
c1(L, N) = int_{S_L} |g|, S_L = {1/(2L) <= ||s|| < 1/L}. The proof claims c1 >= 0.0975 for 8 <= L <= (N-1)/200,
and the pointwise bound |g(s)| >= 0.0975 L on S_L. Here: numerical values (Gauss-Legendre in s, exact sums in j).
"""
import numpy as np


def betahat(x):
    x = np.asarray(x, dtype=float)
    y = np.pi * x / 8.0
    out = np.ones_like(y)
    nz = y != 0
    out[nz] = (np.sin(y[nz]) / y[nz]) ** 2
    return out


def g_vals(L, N, s):
    j = np.arange(N)
    w = betahat(j / L)
    return np.exp(2j * np.pi * np.outer(s, j)) @ w


def c1(L, N, nodes=400):
    xg, wg = np.polynomial.legendre.leggauss(nodes)
    a, b = 1.0 / (2 * L), 1.0 / L
    s = 0.5 * (b - a) * xg + 0.5 * (b + a)
    g = g_vals(L, N, s)
    integral_pos = 0.5 * (b - a) * np.sum(wg * np.abs(g))
    # g(-s) = conj(g(s)) for the real even window, so the negative side gives the same integral
    return 2 * integral_pos, np.min(np.abs(g)) / L


if __name__ == "__main__":
    print("L  N  c1(L,N)  min_{S_L}|g|/L   [claims: c1 >= 0.0975, min|g|/L >= 0.0975 when L <= (N-1)/200]")
    for L, N in [(8, 1601), (16, 3201), (32, 6401), (64, 12801), (8, 100000), (64, 100000), (256, 100000),
                 (8, 64), (8, 32), (16, 64)]:
        v, m = c1(L, N)
        print(f"{L} {N} {v:.4f} {m:.4f}")
