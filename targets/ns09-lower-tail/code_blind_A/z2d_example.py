"""Curated by Paata Ivanisvili

Numerical illustration for Z2(d) of blind_reconstruction_A.md (evidence only; the proof does not use it).

Spectral density p = sum_n sum_{j in J_n} (1_{B(2 pi j e_1, eps_n)} + 1_{B(-2 pi j e_1, eps_n)}), eps_n = e^{-n},
J_n = n consecutive positive integers. Test function h = h_g with g = 1_{E_n} (the n-th block):
    h(x) = 2 eps^m psi(eps x) sum_{j in J_n} cos(2 pi j x_1),    ||h||_H^2 = rho(E_n) = 2 n omega_m eps^m,
where psi(y) = int_{|mu|<1} e^{i mu.y} d mu (psi = 2 sin(y)/y for m = 1, 2 pi J_1(|y|)/|y| for m = 2).
At k in Z^m every cosine equals 1, and Poisson summation gives exactly
    sum_{k in Z^m} h(k)^2 / ||h||_H^2 = 2 (2 pi)^m n     (eps_n < pi),
so the (CM) ratio sum_k sup_{Q_k}|h|^2 / ||h||_H^2 is at least linear in n.

Checks printed:
  1. the closed form of psi for m = 2 against direct polar quadrature;
  2. the truncated lattice sums for m = 1, 2 against 2 (2 pi)^m n;
  3. for m = 1 and small n, sum_k sup_{Q_k}|h|^2 / ||h||_H^2 computed on a fine grid.
Run: OMP_NUM_THREADS=2 nice -n 10 python3 z2d_example.py
"""
import numpy as np
from scipy.special import j1


def psi1(y):
    out = np.full_like(y, 2.0)
    nz = y != 0
    out[nz] = 2.0 * np.sin(y[nz]) / y[nz]
    return out


def psi2(r):
    out = np.full_like(r, np.pi)
    nz = r != 0
    out[nz] = 2.0 * np.pi * j1(r[nz]) / r[nz]
    return out


def check_psi2():
    rr, wr = np.polynomial.legendre.leggauss(200)
    rr, wr = 0.5 * (rr + 1.0), 0.5 * wr
    th = np.linspace(0.0, 2.0 * np.pi, 400, endpoint=False)
    worst = 0.0
    for y in [0.3, 1.0, 2.5, 7.0, 15.0]:
        vals = np.cos(y * np.outer(rr, np.cos(th)))  # imaginary part integrates to 0 by symmetry
        quad = np.sum(wr[:, None] * rr[:, None] * vals) * (2.0 * np.pi / th.size)
        worst = max(worst, abs(quad - psi2(np.array([y]))[0]))
    return worst


def lattice_ratio_m1(n, Y=2000.0, chunk=2_000_000):
    eps = np.exp(-n)
    K = int(Y / eps)
    s = psi1(np.array([0.0]))[0] ** 2
    for a in range(1, K + 1, chunk):
        k = np.arange(a, min(a + chunk, K + 1), dtype=float)
        s += 2.0 * np.sum(psi1(eps * k) ** 2)
    tail = 8.0 / (eps ** 2 * K)  # sum_{|k|>K} psi1(eps k)^2 <= 8/(eps^2 K)
    return n * eps * s, n * eps * tail


def lattice_ratio_m2(n, Y=150.0, rows=400):
    eps = np.exp(-n)
    K = int(Y / eps)
    k2 = np.arange(-K, K + 1, dtype=float)
    s = 0.0
    for a in range(-K, K + 1, rows):
        k1 = np.arange(a, min(a + rows, K + 1), dtype=float)
        r = eps * np.hypot(k1[:, None], k2[None, :])
        s += np.sum(psi2(r) ** 2)
    return (2.0 * n / np.pi) * eps ** 2 * s


def sup_ratio_m1(n, Y=100.0, per_unit=None):
    eps = np.exp(-n)
    J = np.arange(n * (n - 1) // 2 + 1, n * (n + 1) // 2 + 1)
    per_unit = per_unit or 60 * int(J[-1]) + 1
    K = int(Y / eps)
    t = np.linspace(0.0, 1.0, per_unit)
    D = np.cos(2.0 * np.pi * np.outer(J, t)).sum(axis=0)  # sum_j cos(2 pi j x) is 1-periodic
    total = 0.0
    for k in range(-K, K + 1):
        h = 2.0 * eps * psi1(eps * (k + t)) * D
        total += np.max(np.abs(h)) ** 2
    return total / (2.0 * n * 2.0 * eps)


if __name__ == "__main__":
    print("1. max |psi2 closed form - quadrature| on 5 points: %.2e" % check_psi2())
    print("2. lattice ratio sum_k h(k)^2/||h||_H^2 versus exact 2(2pi)^m n")
    for n in range(1, 8):
        val, tail = lattice_ratio_m1(n)
        print("   m=1 n=%d  computed %.4f (+ tail <= %.4f)  exact %.4f" % (n, val, tail, 4.0 * np.pi * n))
    for n in range(1, 4):
        print("   m=2 n=%d  computed %.3f (truncated at |eps k| <= 150)  exact %.3f"
              % (n, lattice_ratio_m2(n), 8.0 * np.pi ** 2 * n))
    print("3. m=1: sum_k sup_{Q_k}|h|^2/||h||_H^2 (fine grid, truncated at |eps k| <= 100)")
    for n in range(1, 5):
        print("   n=%d  %.4f   (lattice lower bound 4 pi n = %.4f)" % (n, sup_ratio_m1(n), 4.0 * np.pi * n))
