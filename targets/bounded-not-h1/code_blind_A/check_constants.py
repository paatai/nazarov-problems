"""Curated by Paata Ivanisvili

Sanity checks for the blind reconstruction A (NOT part of any proof):
 1. the bound C_alpha = (1+eps(2 alpha))^{1/2} of Lemma 2 for S_1 g(t) = int_0^t e^{-(t-u)} g(u) du on L^2(t^{2 alpha} dt),
    compared with the norm of a discretization;
 2. the logistic example B(x,x)_n = x_n^2 of Section 6 (closed formula against the equation);
 3. the growth of the matrix Gamma in Section 6 (no bounded solution for some data in H_+).
"""
import numpy as np
from scipy.integrate import quad


def eps_beta(beta):
    f = lambda u: ((1 - u) ** (-beta) - 1) / u
    return (quad(f, 0, 0.5)[0] + quad(lambda w: ((w) ** (-beta) - 1) / (1 - w), 0, 0.5)[0]) / np.e


def norm_S1(alpha, n=1400, lo=-12.0, hi=6.0):
    """L^2(t^{2 alpha}dt) norm of S_1 on a log grid (midpoint rule in s = log2 t, exact kernel weights)."""
    s = np.linspace(lo, hi, n + 1)
    edges = 2.0 ** s
    mid = 2.0 ** (0.5 * (s[1:] + s[:-1]))
    w = np.diff(edges)
    K = np.zeros((n, n))
    for i in range(n):
        up = np.minimum(edges[1:], mid[i])
        dn = np.minimum(edges[:-1], mid[i])
        K[i] = np.exp(up - mid[i]) - np.exp(dn - mid[i])          # int over the cell of e^{-(t-u)}
    W = mid ** alpha * np.sqrt(w)
    return np.linalg.norm((W[:, None] * K) / W[None, :], 2)


if __name__ == "__main__":
    print("alpha   discretized norm of S_1   bound C_alpha")
    for al in (0.0, 0.05, 0.1, 0.2, 0.3, 0.4, 0.45):
        c = 1.0 if al == 0 else np.sqrt(1 + eps_beta(2 * al))
        print(f"{al:5.2f} {norm_S1(al):16.5f} {c:20.5f}")

    a, c = 2.0 ** -7, 0.3
    t = np.linspace(1e-4, 0.05, 2001)
    x = lambda t: c * np.exp(-t / a) / (1 + c * np.exp(-t / a))
    d = 1e-6
    res = a * (x(t + d) - x(t - d)) / (2 * d) + x(t) - x(t) ** 2
    print("\nlogistic mode: max residual", np.abs(res).max(), "  kappa =", x(0) - x(0) ** 2, "=", c / (1 + c) ** 2)

    print("\n   N    |Gamma h^N|   lower bound 2^{-1/2}(ln(N/2)/2 - 1)   norm of T_N")
    for N in (16, 64, 256, 1024, 4096):
        i = np.arange(1, N + 1.0)
        D = i[:, None] - i[None, :]                                # j - i
        np.fill_diagonal(D, np.inf)
        T = 1.0 / D
        with np.errstate(over="ignore", under="ignore"):
            den = 1 + 2.0 ** np.minimum(i[None, :] - i[:, None], 1000) + 2.0 ** (-i)[:, None]
        G = T / den
        h = np.ones(N) / np.sqrt(N)
        nT = np.linalg.norm(T, 2) if N <= 1024 else float("nan")
        print(f"{N:5d} {np.linalg.norm(G @ h):12.4f} {(np.log(N/2)/2-1)/np.sqrt(2):22.4f} {nT:24.4f}")
