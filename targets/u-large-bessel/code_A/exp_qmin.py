"""Infinitesimal Bregman constant q(psi) = <H^{-1} psi, psi> (Br = (t^2/2) q + o(t^2) for f -> f - t psi), assembled densely.

q_all  = min over real unit psi of q              (= 1 / lambda_max(H)),
q_perp = min over real unit psi orthogonal to f of q (smallest eigenvalue of P H^{-1} P on f^perp),
together with the L1 norms of the minimizing directions (admissibility: ||psi||_1 >= beta).
"""
import numpy as np
from lifted import Lifted, weights, test_function
from exp_hessian import real_coords_maps


def dense_H(L, A, B):
    to_full, from_full = real_coords_maps(L.Np)
    Hm = np.zeros((L.D, L.D))
    for i in range(L.D):
        e = np.zeros(L.D)
        e[i] = 1.0
        Hm[:, i] = from_full(L.hessvec(A, B, to_full(e)))
    return 0.5 * (Hm + Hm.T), to_full, from_full


def run(kind, theta, N, Np, K, Mfac=16):
    L = Lifted(Np, Mfac * (2 * Np + 1), weights(kind, Np, theta))
    f0 = test_function('dirichlet', N, Np, np.random.default_rng(1), K=K)
    c, A, B, _ = L.solve(f0)
    Hm, to_full, from_full = dense_H(L, A, B)
    w, V = np.linalg.eigh(Hm)
    l1_top = float(np.mean(np.abs(to_full(V[:, -1]) @ L.Z)))
    Hinv = np.linalg.inv(Hm)
    u = from_full(f0)
    u /= np.linalg.norm(u)
    Q, _ = np.linalg.qr(np.column_stack([u, np.eye(L.D)]))
    Pb = Q[:, 1:L.D]                       # orthonormal basis of f0^perp
    S = Pb.T @ Hinv @ Pb
    ws, Vs = np.linalg.eigh(0.5 * (S + S.T))
    psi = Pb @ Vs[:, 0]
    l1_perp = float(np.mean(np.abs(to_full(psi) @ L.Z)))
    print(f"{kind:9s} N={N:2d} Np={Np:3d} K={K:3d} | q_all=1/lam_max={1 / w[-1]:.2e} (||e||_1={l1_top:.3f}) | "
          f"q_perp={ws[0]:.2e} (||psi||_1={l1_perp:.3f}) | lam_min(H)={w[0]:.3f}", flush=True)


if __name__ == '__main__':
    for K in [0, 4, 8, 12]:
        run('geometric', 0.8, 4, K + 8, K)
    for N in [2, 4, 6, 8]:
        run('cauchy', 0.0, N, 2 * N, 0)
    for K in [0, 8, 16]:
        run('uniform', 0.0, 4, K + 8, K)
