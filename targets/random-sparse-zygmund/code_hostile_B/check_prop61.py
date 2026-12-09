"""Hostile check of Proposition 6.1(a),(b) of constructor_B.md.

(1) Laguerre (Hille-Hardy) covariance: for the bivariate exponential (|X|^2, |Y|^2), (X,Y) circular complex Gaussian,
    E|X|^2 = E|Y|^2 = 1, E X conj(Y) = rho:  P(U<=lam, V<=lam) = sum_k |rho|^{2k} b_k^2,  b_k = int_0^lam L_k(u) e^{-u} du,
    and sum_{k>=1} b_k^2 = m(1-m) for lam = log(1/(1-m)).  Monte Carlo vs. series.
(2) E|hat chi_E(r)|^2 <= m(1-m)/N for r != 0, and E int_E |f|^2 = N phi(m): Monte Carlo over the Gaussian coefficients
    (E is evaluated on a fine grid, cell version).
"""
import sys
import numpy as np
from scipy.integrate import quad
from scipy.special import eval_laguerre

from hb_common import random_A


def b_coeffs(lam, K):
    """b_k = int_0^lam L_k(u) e^{-u} du = e^{-lam}(L_{k-1}(lam) - L_k(lam)) for k >= 1 (from L_k' = L_{k-1}' - L_{k-1})."""
    Lk = np.empty(K)
    Lk[0], Lk[1] = 1.0, 1.0 - lam
    for j in range(1, K - 1):
        Lk[j + 1] = ((2 * j + 1 - lam) * Lk[j] - j * Lk[j - 1]) / (j + 1)
    b = np.empty(K)
    b[0] = 1 - np.exp(-lam)
    b[1:] = np.exp(-lam) * (Lk[:-1] - Lk[1:])
    return b


def part1(rng):
    print("(1) Hille-Hardy covariance check")
    ok = True
    for m in (0.25, 0.5):
        lam = np.log(1 / (1 - m))
        b = b_coeffs(lam, 200_000)
        q5 = quad(lambda u: eval_laguerre(5, u) * np.exp(-u), 0, lam)[0]
        tail = np.sum(b[1:] ** 2)
        print(f"  m={m}: b_0={b[0]:.6f} (=m); b_5 closed form {b[5]:.8f} vs quadrature {q5:.8f};"
              f" sum_(1<=k<2e5) b_k^2 = {tail:.6f} vs m(1-m) = {m*(1-m):.6f}")
        ok &= abs(b[0] - m) < 1e-12 and abs(b[5] - q5) < 1e-10 and abs(tail - m * (1 - m)) < 2e-3
        for rho in (0.3, 0.7, 0.95):
            M = 4_000_000
            X = (rng.standard_normal(M) + 1j * rng.standard_normal(M)) / np.sqrt(2)
            Z = (rng.standard_normal(M) + 1j * rng.standard_normal(M)) / np.sqrt(2)
            Y = rho * X + np.sqrt(1 - rho ** 2) * Z
            ind = (np.abs(X) ** 2 <= lam) & (np.abs(Y) ** 2 <= lam)
            mc = ind.mean() - m * m
            se = ind.std() / np.sqrt(M)
            series = np.sum(rho ** (2 * np.arange(1, len(b))) * b[1:] ** 2)
            bound = m * (1 - m) * rho ** 2
            print(f"    |rho|={rho}: Cov MC = {mc:.5f} (+-{se:.5f}), series = {series:.5f}, bound m(1-m)|rho|^2 = {bound:.5f}")
            ok &= abs(mc - series) < 5 * se + 1e-4 and series <= bound + 1e-12 and series >= 0
    return ok


def part2(rng):
    print("(2) Monte Carlo of E|hat chi_E(r)|^2 and E int_E |f|^2 / N")
    ok = True
    n, p, G, R = 300, 0.6, 1 << 13, 3000
    A = random_A(n, p, rng)
    N = len(A)
    t = np.arange(G)
    E_ = np.exp(2j * np.pi * np.outer(A, t) / G)  # N x G
    for m in (0.25, 0.5):
        lam = np.log(1 / (1 - m))
        acc = np.zeros(n - 1)
        acc_int = 0.0
        acc_mu = 0.0
        r = np.arange(1, n)
        corr = (1 - np.exp(-2j * np.pi * r / G)) / (2j * np.pi * r / G)
        for _ in range(R):
            g = (rng.standard_normal(N) + 1j * rng.standard_normal(N)) / np.sqrt(2)
            f = g @ E_
            ind = (np.abs(f) ** 2 <= N * lam).astype(float)
            Fh = np.fft.fft(ind) / G
            chi = Fh[r] * corr
            acc += np.abs(chi) ** 2
            acc_int += np.mean(ind * np.abs(f) ** 2) / N
            acc_mu += ind.mean()
        acc /= R
        phi = 1 - (1 - m) * (1 + lam)
        print(f"  n={n}, N={N}, m={m}: mean mu(E) = {acc_mu/R:.4f}; max_r E|hat chi_E(r)|^2 * N/(m(1-m)) = {acc.max()*N/(m*(1-m)):.3f} (<= 1 claimed);"
              f" E int_E|f|^2/N = {acc_int/R:.4f} vs phi(m) = {phi:.4f}")
        ok &= acc.max() * N / (m * (1 - m)) <= 1.1 and abs(acc_int / R - phi) < 0.01
    return ok


if __name__ == "__main__":
    rng = np.random.default_rng(61)
    ok1 = part1(rng)
    ok2 = part2(rng)
    print("PROP 6.1(a,b) CHECK:", "PASS" if (ok1 and ok2) else "FAIL")
    sys.exit(0 if (ok1 and ok2) else 1)
