# Curated by Paata Ivanisvili
"""Evidence only.  Finite-size pressure of F_N on the disc |z|^2 < N (N-dimensional Gaussian):
   p_N(s) = (pi N)^{-1} log E exp( s int (log|F_N^| + gamma/2) dA ).
The radial part is integrated exactly, the direction by simulation.  Printed: p_N(s) - Gamma-part(s)
(a convex function of s) and, for s < 0, the proved upper bound
   p(s) - p_G(s) <= (|s|/2)(log 2pi - 1 - gamma)."""
import numpy as np
from scipy.special import gammaln

rng = np.random.default_rng(11)
g = np.euler_gamma


def nodes(N, nr=60, nt=128):
    x, w = np.polynomial.legendre.leggauss(nr)
    t, wt = (x + 1) / 2 * N, w * N / 4
    th = 2 * np.pi * np.arange(nt) / nt
    return (np.sqrt(t)[:, None] * np.exp(1j * th)).ravel(), np.repeat(wt, nt) * 2 * np.pi / nt


for N in (4, 8, 16):
    z, w = nodes(N)
    k = np.arange(N)
    V = np.exp(np.outer(k, np.log(z)) - gammaln(k + 1)[:, None] / 2) * np.exp(-np.abs(z) ** 2 / 2)
    I = []
    for _ in range(60):
        Z = rng.normal(size=(1500, N)) + 1j * rng.normal(size=(1500, N))
        W = Z / np.linalg.norm(Z, axis=1, keepdims=True)
        I.append(np.log(np.abs(W @ V)) @ w)
    I = np.concatenate(I)
    A = np.pi * N
    out = []
    for s in (-0.6, -0.4, -0.2, 0.2, 0.5, 1.0):
        x = s * A / 2
        m = (s * I).max()
        c = (m + np.log(np.mean(np.exp(s * I - m))) + s * A * g / 2 + x * np.log(N)) / A
        out.append("s=%+.1f: %.4f (bound %s)" % (s, c, "%.4f" % (-s / 2 * (np.log(2 * np.pi) - 1 - g)) if s < 0 else "-"))
    print("N=%2d  p_N - Gamma part:  " % N + "  ".join(out))
