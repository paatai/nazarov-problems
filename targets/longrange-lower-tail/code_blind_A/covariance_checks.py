"""Numerical evidence (not proof) for blind_reconstruction_A.md, dimension m = 1.

Kernel q(x) = (1+|x|)^(-beta), 1/2 < beta <= 1, covariance K = I_beta (Lemma 2.1).
1. I_beta(y) / kappa_beta(y) stays bounded (Lemma 2.1).
2. Largest eigenvalue and row sum of (K(j-k))_{|j|,|k|<=R} grow like Phi_beta(R)
   = R^(2-2beta) (beta < 1), log^2 R (beta = 1): the variance proxy of Lemma 2.2 has exactly this order
   for a positive kernel, so the Borell-TIS step cannot give more than speed Psi_beta = R / Phi_beta.
3. Cameron-Martin cost ||h_R||^2 of the flat shift of Theorem 6.1 (q*h >= 1 on [-R,R]) divided by Psi_beta(R).

Run: OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 nice -n 10 python3 -B covariance_checks.py
"""
import math

import numpy as np
from scipy import integrate
from scipy.linalg import matmul_toeplitz


def I_beta(y, beta):
    f = lambda w: (1.0 + abs(y + w)) ** (-beta) * (1.0 + abs(w)) ** (-beta)
    total, err = 0.0, 0.0
    for a, b in ((-np.inf, -y), (-y, 0.0), (0.0, np.inf)):
        v, e = integrate.quad(f, a, b, limit=500, epsabs=1e-12, epsrel=1e-10)
        total += v
        err += e
    return total, err


def kappa(y, beta):
    if beta < 1:
        return (1.0 + y) ** (1.0 - 2.0 * beta)
    return (1.0 + y) ** (-1.0) * math.log(2.0 + y)


def Phi(R, beta):
    return R ** (2.0 - 2.0 * beta) if beta < 1 else math.log(R) ** 2


def Psi(R, beta):
    return R / Phi(R, beta)


def prim(z, beta):
    """int_0^z (1+|t|)^(-beta) dt, odd in z."""
    a = abs(z)
    v = math.log1p(a) if beta == 1 else ((1.0 + a) ** (1.0 - beta) - 1.0) / (1.0 - beta)
    return math.copysign(v, z)


def top_eigenvalue(col, iters=400):
    v = np.ones(len(col))
    lam = 0.0
    for _ in range(iters):
        w = matmul_toeplitz((col, col), v)
        lam = float(np.linalg.norm(w) / np.linalg.norm(v))
        v = w / np.linalg.norm(w)
    return lam


def limit_constant(beta):
    """lim I_beta(y)/kappa_beta(y): int |t|^-b |1+t|^-b dt = 2B(1-b,2b-1)+B(1-b,1-b) for b<1, and 4 for b=1."""
    if beta == 1:
        return 4.0
    B = lambda a, b: math.exp(math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b))
    return 2.0 * B(1 - beta, 2 * beta - 1) + B(1 - beta, 1 - beta)


def main():
    betas = (0.6, 0.75, 0.9, 1.0)
    print("1. I_beta(y)/kappa_beta(y)  [quad error estimate]; exact limit as y -> infinity in braces")
    for beta in betas:
        row = []
        for y in (10.0, 100.0, 1000.0, 10000.0):
            v, e = I_beta(y, beta)
            row.append(f"y={y:>7.0f}: {v / kappa(y, beta):8.4f} [{e:.1e}]")
        print(f"  beta={beta}: " + "; ".join(row) + f"  {{{limit_constant(beta):.3f}}}")

    print("2. variance proxy: lambda_max / max row sum of (K(j-k)), |j|,|k|<=R, each divided by Phi_beta(R);")
    print("   row-sum limit in braces: 2C/(2-2beta) for beta<1, C=4 -> 4 for beta=1 (C = limit of part 1)")
    for beta in betas:
        Rmax = 2000
        table = np.array([I_beta(float(y), beta)[0] for y in range(2 * Rmax + 1)])
        out = []
        for R in (125, 250, 500, 1000, 2000):
            col = table[: 2 * R + 1]
            lam = top_eigenvalue(col)
            rowsum = col[0] + 2.0 * col[1 : R + 1].sum()
            out.append(f"R={R}: {lam / Phi(R, beta):.3f}/{rowsum / Phi(R, beta):.3f}")
        lim = 4.0 if beta == 1 else 2.0 * limit_constant(beta) / (2.0 - 2.0 * beta)
        print(f"  beta={beta}: " + "; ".join(out) + f"  {{{lim:.2f}}}")

    print("3. flat shift of Theorem 6.1: ||h_R||^2 / Psi_beta(R)  (q*h_R >= 1 on [-R,R]);")
    print("   limit in braces: 4(1-beta)^2/(3^(1-beta)+1)^2 for beta<1, 1 for beta=1")
    for beta in betas:
        out = []
        for R in (1e2, 1e3, 1e4, 1e5, 1e6):
            gain = prim(3 * R, beta) - prim(-R, beta)  # min over |x|<=R of int_{x-2R}^{x+2R} q
            norm2 = 4.0 * R / gain ** 2
            out.append(f"R=1e{int(round(math.log10(R)))}: {norm2 / Psi(R, beta):.3f}")
        lim = 1.0 if beta == 1 else 4 * (1 - beta) ** 2 / (3 ** (1 - beta) + 1) ** 2
        print(f"  beta={beta}: " + "; ".join(out) + f"  {{{lim:.4f}}}")


if __name__ == "__main__":
    main()
