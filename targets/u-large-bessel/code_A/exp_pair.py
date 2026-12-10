"""Two-element systems for the lifted construction itself (not only for its proof).

psi_1 = f0 (normalized test function), psi_2 = real unit vector orthogonal to psi_1, chosen as the top eigenvector
of the dual Hessian H at f = a_1 psi_1 (projected orthogonally to psi_1).  {psi_1, psi_2} is orthonormal, hence
Bessel.  For a = (a_1, a_2), a_1^2 + a_2^2 = 1, the lifted construction takes the sign pattern maximizing
Psi(f_eps) = I(g(f_eps)) (= dual value) and outputs F = dual optimum, ||F||_U <= 2 max|Gamma F| < pi.
We print eps_j (F, psi_j) / a_j for both j, and ||psi_2||_1.
"""
import sys
import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh
from lifted import Lifted, weights, test_function
from exp_hessian import real_coords_maps


def top_vec_orth(L, A, B, u):
    to_full, from_full = real_coords_maps(L.Np)
    ur = from_full(u)
    ur = ur / np.linalg.norm(ur)
    def proj(x):
        return x - ur * (ur @ x)
    op = LinearOperator((L.D, L.D), matvec=lambda x: proj(from_full(L.hessvec(A, B, to_full(proj(x))))),
                        dtype=float)
    vals, vecs = eigsh(op, k=1, which='LA', tol=1e-8, maxiter=5000)
    v = proj(vecs[:, 0])
    return float(vals[0]), to_full(v / np.linalg.norm(v))


def run(kind, theta, N, Np, K, a2_list, Mfac=16):
    M = Mfac * (2 * Np + 1)
    L = Lifted(Np, M, weights(kind, Np, theta))
    psi1 = test_function('dirichlet', N, Np, np.random.default_rng(1), K=K)
    for a2 in a2_list:
        a1 = np.sqrt(1 - a2 ** 2)
        c, A, B, _ = L.solve(a1 * psi1)
        lam, psi2 = top_vec_orth(L, A, B, psi1)
        l1 = float(np.mean(np.abs(psi2 @ L.Z)))
        best = None
        for e2 in [1, -1]:
            f = a1 * psi1 + e2 * a2 * psi2
            c, A, B, gn = L.solve(f)
            val = -L.energy(c, f)
            co1 = np.real(np.vdot(psi1, c))   # (F, psi_1) for real psi_1 = Re sum F^(k) conj(psi^(k))
            co2 = np.real(np.vdot(psi2, c))
            if best is None or val > best[0]:
                best = (val, e2, co1, co2, float(max(np.abs(A).max(), np.abs(B).max())))
        val, e2, co1, co2, mw = best
        print(f"{kind:9s} N={N:2d} Np={Np:3d} K={K:3d} a2={a2:.3f} | lam_max={lam:9.2f} ||psi2||_1={l1:.3f} | "
              f"(F,psi1)/a1={co1 / a1:7.4f} eps2(F,psi2)/a2={e2 * co2 / a2:8.5f} max|GammaF|={mw:.4f}",
              flush=True)


if __name__ == '__main__':
    part = sys.argv[1]
    if part == 'shift':
        for K in [0, 4, 8, 12]:
            run('geometric', 0.8, 4, K + 8, K, [0.2, 0.05])
    elif part == 'cauchy':
        for N in [2, 4, 6, 8]:
            run('cauchy', 0.0, N, 2 * N, 0, [0.2, 0.05])
