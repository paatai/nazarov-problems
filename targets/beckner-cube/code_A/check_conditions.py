"""Sanity checks (evidence only) for the hypotheses of the stochastic two-point lemma applied to M_p:
 (i)  A = [[M_xx + M_y/y, M_xy],[M_xy, M_yy]] <= 0           (via the exact (z,s) parametrisation, no finite differences)
 (ii) M_y = -s < 0
 (iii) tau -> M(x, sqrt(tau)) convex  <=>  F'(t)/t nondecreasing  <=>  psi(z) = H_k^{1-1/k}/H_{k-1} increasing on (R_k, oo)
 plus a brute-force test of the cube inequality E M_p(f,|grad f|) <= (E f)^p for random f >= 0 on {-1,1}^n, n <= 4.
"""
import itertools
import numpy as np
from fastM import FastM, H

rng = np.random.default_rng(1)


def A_exact(fm, z, s):
    k, c = fm.k, fm.c
    # U(P,s) = -c s^(k+1) H_{k+1}(P/s);  derivatives at P = z s
    UPP = -c * (k + 1) * k * s ** (k - 1) * H(k - 1, z)
    UPs = -c * (k + 1) * k * (k - 1) * s ** (k - 2) * (-z * H(k - 2, z)) * 0  # placeholder, replaced below
    # U_s = c (k+1) k s^k H_{k-1}(P/s) ;  d/dP U_s = c (k+1) k (k-1) s^(k-1) H_{k-2}(z)
    UPs = c * (k + 1) * k * (k - 1) * s ** (k - 1) * H(k - 2, z)
    # U_ss = c (k+1) k s^(k-1) [H_{k-1} - (k-1)(k-2) H_{k-3}]
    Uss = c * (k + 1) * k * s ** (k - 1) * (H(k - 1, z) - (k - 1) * (k - 2) * H(k - 3, z))
    detJ = UPs ** 2 - UPP * Uss
    Mxx, Mxy, Myy = Uss / detJ, UPs / detJ, UPP / detJ
    y = c * (k + 1) * k * s ** k * H(k - 1, z)
    My = -s
    return np.array([[Mxx + My / y, Mxy], [Mxy, Myy]]), detJ, UPP


def psi(fm, z):
    k = fm.k
    return H(k, z) ** (1 - 1 / k) / H(k - 1, z)


def gradnorm_cube(f, n):
    # f: array of length 2^n indexed by bits; |grad f|^2(x) = sum_j ((f(x)-f(x^j))/2)^2
    N = 1 << n
    g2 = np.zeros(N)
    for j in range(n):
        idx = np.arange(N) ^ (1 << j)
        g2 += ((f - f[idx]) / 2.0) ** 2
    return np.sqrt(g2)


if __name__ == '__main__':
    for p in [1.1, 1.2, 1.3, 1.4, 1.45, 1.6, 1.8, 1.95]:
        fm = FastM(p)
        worst_eig, worst_det, mono_ok = -np.inf, 0.0, True
        zs = fm.R + np.concatenate([np.logspace(-6, 0, 40), np.linspace(1, 30, 60)])
        for z in zs:
            A, detJ, UPP = A_exact(fm, z, 1.0)
            w = np.linalg.eigvalsh(A)
            rel = w[1] / max(abs(w[0]), 1e-300)
            worst_eig = max(worst_eig, rel)
            worst_det = min(worst_det, detJ)
        ps = [psi(fm, z) for z in zs]
        mono_ok = all(np.diff(ps) > 0)
        # brute-force cube test
        worst = -np.inf
        for n in [1, 2, 3, 4]:
            for _ in range(300 if n < 4 else 150):
                f = rng.exponential(1.0, 1 << n) * (rng.random(1 << n) < 0.85)
                if f.sum() == 0:
                    continue
                g = gradnorm_cube(f, n)
                lhs = np.mean([fm(fi, gi) for fi, gi in zip(f, g)])
                rhs = np.mean(f) ** p
                worst = max(worst, (lhs - rhs) / rhs)
        print('p=%.2f  max(lambda_max/|lambda_min|)=%.1e  min detJ=%.3e  psi increasing=%s  cube: max (lhs-rhs)/rhs = %.3e'
              % (p, worst_eig, worst_det, mono_ok, worst))
