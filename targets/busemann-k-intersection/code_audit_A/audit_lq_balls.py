# Curated by Paata Ivanisvili
r"""Hostile audit A of constructor_A.md (N118): Theorem 1(b) for bodies far from ellipsoids, K = unit ball of l_q^n.

||x||_q^{-(n-k)} = (1/Gamma((n-k)/q)) int_0^infty t^{(n-k)/q-1} exp(-t sum |x_i|^q) dt   gives, with
g_q(s) = int exp(-|x|^q - 2 pi i x s) dx,
    T_k f(xi) = (q/Gamma((n-k)/q)) int_0^infty r^{k-1} prod_i g_q(r xi_i) dr,   f = rho_K^{n-k}.
No spherical harmonics are used.  For convex K and k = 1,2,3 one has T_k f >= 0 (Brunn's theorem), so I_kK exists up to approximation.
Printed: |I_kK|/|I_kB_K| = int (T_k f)^{n/k} d sigma / ( lam(k)^{n/k} (|K|/kappa_n)^{n/k-1} ).  Claim: <= 1 when k | n, k < n/2.
The mean over S^{n-1} is a Monte Carlo mean (error bars shown).
k = 1 (Busemann's inequality) is included as a test of the code and of the constants.
"""
import numpy as np
from scipy.special import gammaln, gamma

rng = np.random.default_rng(5)


def g_table(q):
    s = np.concatenate([np.linspace(0, 12, 6001)])
    if q == 1:
        return s, 2 / (1 + 4 * np.pi ** 2 * s ** 2)
    x, w = np.polynomial.legendre.leggauss(600)
    top = 40.0 ** (1 / q)
    x, w = (x + 1) * top / 2, w * top / 2
    return s, 2 * (np.cos(2 * np.pi * np.outer(s, x)) * np.exp(-x ** q)) @ w


def g_val(q, tab, s):
    if q == 1:
        return 2 / (1 + 4 * np.pi ** 2 * s ** 2)
    tail = 2 * gamma(1 + q) * np.sin(np.pi * q / 2) / (2 * np.pi * np.maximum(s, 1e-9)) ** (1 + q)
    return np.where(s < 12, np.interp(s, *tab), tail)


def ratio(n, k, q, M=20000):
    tab = g_table(q)
    th = np.abs(rng.normal(size=(M, n)))
    th /= np.linalg.norm(th, axis=1)[:, None]
    u, wu = np.polynomial.legendre.leggauss(700)
    lo, hi = -14.0 / k, 9.0                                      # r = e^u
    u, wu = lo + (hi - lo) * (u + 1) / 2, wu * (hi - lo) / 2
    r = np.exp(u)
    T = np.empty(M)
    for i in range(0, M, 1000):
        P = np.ones((len(th[i:i + 1000]), len(r)))
        for j in range(n):
            P *= g_val(q, tab, np.outer(th[i:i + 1000, j], r))
        T[i:i + 1000] = P @ (wu * r ** k)
    T *= q / gamma((n - k) / q)
    lam = np.exp((n / 2 - k) * np.log(np.pi) + gammaln(k / 2) - gammaln((n - k) / 2))
    vol = np.exp(n * np.log(2 * gamma(1 + 1 / q)) - gammaln(1 + n / q))
    kap = np.exp(n / 2 * np.log(np.pi) - gammaln(1 + n / 2))
    # control: int f d sigma, computed in two ways: T_k has the eigenvalue lam on constants
    f = (th ** q).sum(1) ** (-(n - k) / q)
    a = np.maximum(T, 0) ** (n / k) / (lam ** (n / k) * (vol / kap) ** (n / k - 1))
    print("n=%2d k=%d q=%-4s min T_kf/lam %.4f   control int T_kf/(lam int f) = %.4f   |I_kK|/|I_kB_K| = %.4f +- %.4f"
          % (n, k, q, T.min() / lam, T.mean() / lam / f.mean(), a.mean(), a.std() / np.sqrt(M)))


if __name__ == "__main__":
    for n in (3, 6):                                         # rho_{I_1 B} = lam(1)/(n-1) must be kappa_{n-1}/2
        lam1 = np.pi ** (n / 2 - 1) * gamma(0.5) / gamma((n - 1) / 2)
        print("k=1, n=%d: lam(1)/(n-1) - kappa_{n-1}/2 = %.1e" % (n, lam1 / (n - 1) - np.pi ** ((n - 1) / 2) / gamma((n + 1) / 2) / 2))
    for n, k in [(3, 1), (6, 1), (6, 2), (8, 2), (9, 3), (12, 3), (5, 2), (7, 2), (7, 3), (8, 3)]:
        for q in (1, 1.5, 2, 4):
            ratio(n, k, q)
