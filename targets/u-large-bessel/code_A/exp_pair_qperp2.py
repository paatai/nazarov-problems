"""Two-element systems {psi_1 = f0, psi_2 = argmin of q on {f0, F_0}^perp} (zero base correlation) (orthonormal, real) for the lifted construction.

q(psi) = <H^{-1} psi, psi> at f = a_1 f0 (H = dual Hessian).  For the sign maximizer we print the coefficient ratios,
Br/a_2^2 (from dual values), and the base correlation (F_0, psi_2) of the dual optimum F_0 at f = a_1 f0.
"""
import sys
import numpy as np
from lifted import Lifted, weights, test_function
from exp_qmin import dense_H


def qperp_direction(L, A, B, f0, to_full, from_full, c0):
    Hm, _, _ = dense_H(L, A, B)
    Hinv = np.linalg.inv(Hm)
    u = from_full(f0)
    u /= np.linalg.norm(u)
    v = from_full(c0)
    Q, _ = np.linalg.qr(np.column_stack([u, v, np.eye(L.D)]))
    Pb = Q[:, 2:L.D]
    S = Pb.T @ Hinv @ Pb
    ws, Vs = np.linalg.eigh(0.5 * (S + S.T))
    psi = Pb @ Vs[:, 0]
    return ws[0], to_full(psi / np.linalg.norm(psi))


def run(kind, theta, N, Np, K, a2_list, Mfac=16):
    L = Lifted(Np, Mfac * (2 * Np + 1), weights(kind, Np, theta))
    f0 = test_function('dirichlet', N, Np, np.random.default_rng(1), K=K)
    for a2 in a2_list:
        a1 = np.sqrt(1 - a2 ** 2)
        c0, A, B, _ = L.solve(a1 * f0)
        _, to_full, from_full = dense_H(L, A, B)
        q, psi2 = qperp_direction(L, A, B, f0, to_full, from_full, c0)
        base = np.real(np.vdot(psi2, c0))
        l1 = float(np.mean(np.abs(psi2 @ L.Z)))
        res = {}
        for e2 in [1, -1]:
            f = a1 * f0 + e2 * a2 * psi2
            c, A2, B2, _ = L.solve(f)
            res[e2] = (-L.energy(c, f), c)
        e2 = 1 if res[1][0] >= res[-1][0] else -1
        val, c = res[e2]
        co1 = np.real(np.vdot(f0, c))
        co2 = np.real(np.vdot(psi2, c))
        br = res[-e2][0] - val + 2 * e2 * a2 * co2
        print(f"{kind:9s} N={N:2d} Np={Np:3d} K={K:3d} a2={a2:.3f} | q_perp={q:.2e} ||psi2||_1={l1:.3f} "
              f"(F0,psi2)={base:+.2e} | (F,psi1)/a1={co1 / a1:.4f} eps2(F,psi2)/a2={e2 * co2 / a2:.5f} "
              f"Br/a2^2={br / a2 ** 2:.2e}", flush=True)


if __name__ == '__main__':
    part = sys.argv[1]
    if part == 'geom':
        for K in [4, 8, 12]:
            run('geometric', 0.8, 4, K + 8, K, [0.05])
    elif part == 'unif':
        for K in [8, 16]:
            run('uniform', 0.0, 4, K + 8, K, [0.05])
    elif part == 'cauchy':
        for N in [4, 6, 8]:
            run('cauchy', 0.0, N, 2 * N, 0, [0.05])
