"""Refinement check of the second-moment blow-up, and the infinitesimal Bregman constant.

For the lambda -> 0 minimizer g(f) and a real direction psi, Br(g(f - t psi), g(f)) = (t^2/2) q(psi) + o(t^2),
q(psi) = <H^{-1} psi, psi>,  H = Gamma^* Hess Phi^*(Gamma F) Gamma  (dual Hessian at the optimum, H >= I).
A uniform coefficient bound through the Bregman/test-function route needs q(psi) >= c(beta) > 0 whenever
||psi||_2 <= 1 and ||psi||_1 >= beta.  We compute lambda_max(H) on real functions and the L1 norm of the top
eigenvector (unit L2 norm): if lambda_max is large while the top eigenvector has L1 norm >= beta, the
infinitesimal Bregman constant 1/lambda_max is small for an admissible psi.
"""
import sys
import time
import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh
from lifted import Lifted, weights, test_function


def real_coords_maps(Np):
    D = 2 * Np + 1
    def to_full(x):
        c = np.zeros(D, complex)
        c[Np] = x[0]
        z = (x[1::2] + 1j * x[2::2]) / np.sqrt(2)
        c[Np + 1:] = z
        c[:Np] = np.conj(z[::-1])
        return c
    def from_full(c):
        x = np.zeros(D)
        x[0] = c[Np].real
        z = c[Np + 1:]
        x[1::2] = np.sqrt(2) * z.real
        x[2::2] = np.sqrt(2) * z.imag
        return x
    return to_full, from_full


def top_eig(L, A, B):
    to_full, from_full = real_coords_maps(L.Np)
    op = LinearOperator((L.D, L.D), matvec=lambda x: from_full(L.hessvec(A, B, to_full(x))), dtype=float)
    vals, vecs = eigsh(op, k=1, which='LA', tol=1e-8, maxiter=5000)
    e = to_full(vecs[:, 0])
    egrid = e @ L.Z
    l1 = float(np.mean(np.abs(egrid)))
    return float(vals[0]), l1, float(np.abs(egrid.imag).max())


def run(kind, theta, fk, N, Np, K, Mfac):
    M = Mfac * (2 * Np + 1)
    L = Lifted(Np, M, weights(kind, Np, theta))
    f0 = test_function(fk, N, Np, np.random.default_rng(1), K=K)
    t0 = time.time()
    c, A, B, gn = L.solve(f0)
    st = L.stats(c, A, B, f0)
    lam, l1, imag = top_eig(L, A, B)
    print(f"{kind:9s} {theta:.2f} {fk:9s} N={N:2d} Np={Np:3d} K={K:3d} M={Mfac:2d}D | L2={st['L2']:9.3f} "
          f"max|g|={st['maxg']:9.2f} | lam_max(H)={lam:10.3f} L1(top eigvec)={l1:.3f} | {time.time() - t0:.1f}s",
          flush=True)


if __name__ == '__main__':
    part = sys.argv[1]
    if part == 'refine':
        for Mfac in [8, 16, 32]:
            run('geometric', 0.9, 'dirichlet', 4, 16, 12, Mfac)
        for Np in [16, 20, 24, 32]:
            run('geometric', 0.9, 'dirichlet', 4, Np, 12, 16)
        for Mfac in [8, 16, 32]:
            run('cauchy', 0.0, 'dirichlet', 8, 16, 0, Mfac)
        run('cauchy', 0.0, 'dirichlet', 8, 24, 0, 16)
    elif part == 'shift':
        for K in [0, 4, 8, 12, 16, 20, 24]:
            run('geometric', 0.8, 'dirichlet', 4, K + 8, K, 16)
    elif part == 'cauchyN':
        for N in [2, 4, 6, 8, 12]:
            run('cauchy', 0.0, 'dirichlet', N, 2 * N, 0, 16)
