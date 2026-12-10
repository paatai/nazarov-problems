"""Bregman term at the sign maximizer for the two-element systems of exp_pair.py.

At lambda = 0: I(g) = Psi(f) (dual value), grad Phi(g) = Gamma F, and Re<Gamma F, g' - g> = Re<F, f' - f>, so
Br(g'_2, g) = Psi(f'_2) - Psi(f) - Re<F, f'_2 - f> = Psi(f'_2) - Psi(f) + 2 eps_2 a_2 (F, psi_2).
Prints Br/a_2^2 (a uniform Bregman lower bound would need Br >= c a_2^2) next to the coefficient ratio eps_2 (F,psi_2)/a_2.
"""
import sys
import numpy as np
from lifted import Lifted, weights, test_function
from exp_pair import top_vec_orth


def run(kind, theta, N, Np, K, a2_list, Mfac=16):
    M = Mfac * (2 * Np + 1)
    L = Lifted(Np, M, weights(kind, Np, theta))
    psi1 = test_function('dirichlet', N, Np, np.random.default_rng(1), K=K)
    for a2 in a2_list:
        a1 = np.sqrt(1 - a2 ** 2)
        c, A, B, _ = L.solve(a1 * psi1)
        lam, psi2 = top_vec_orth(L, A, B, psi1)
        res = {}
        for e2 in [1, -1]:
            f = a1 * psi1 + e2 * a2 * psi2
            c, A, B, gn = L.solve(f)
            res[e2] = (-L.energy(c, f), c)
        e2 = 1 if res[1][0] >= res[-1][0] else -1
        val, c = res[e2]
        valp = res[-e2][0]
        co2 = np.real(np.vdot(psi2, c))
        br = valp - val + 2 * e2 * a2 * co2
        print(f"{kind:9s} N={N:2d} Np={Np:3d} K={K:3d} a2={a2:.3f} | lam_max(restricted)={lam:9.2f} | "
              f"Br/a2^2={br / a2 ** 2:9.5f}  eps2(F,psi2)/a2={e2 * co2 / a2:8.4f}  check 2a2*eps2(F,psi2) >= Br: "
              f"{2 * a2 * e2 * co2 >= br - 1e-12}", flush=True)


if __name__ == '__main__':
    for K in [0, 4, 8, 12]:
        run('geometric', 0.8, 4, K + 8, K, [0.2, 0.05, 0.01])
    for N in [2, 4, 6, 8]:
        run('cauchy', 0.0, N, 2 * N, 0, [0.2, 0.05, 0.01])
