"""Full lifted construction on adversarial orthonormal systems (numerical evidence only).

psi_j = 2cos(K_j theta) D_N(theta) / norm (real, spectra in [K_j - N, K_j + N], pairwise disjoint, so orthonormal; all share
the Dirichlet peak at theta = 0).  Signs: single-flip local maximum of Psi(f_eps) = dual value (this is all the proof uses).
Output: min_j eps_j (F, psi_j)/a_j for the dual optimum F (||F||_U <= 2 max|Gamma F| < pi), and ||psi_j||_1.
Usage: python3 exp_system.py <nu-kind> <theta> <n> <N> <gap> <a-profile: flat|geom>
"""
import sys
import time
import numpy as np
from lifted import Lifted, weights


def system(n, N, gap, Np, Mgrid):
    D = 2 * Np + 1
    psis = []
    for j in range(n):
        K = gap * (j + 1)
        c = np.zeros(D, complex)
        for k in range(-N, N + 1):
            c[Np + K + k] += 1.0
            c[Np - K + k] += 1.0
        psis.append(c / np.linalg.norm(c))
    return psis


def main():
    kind, theta, n, N, gap, prof = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
    Np = gap * n + N + 4
    M = 8 * (2 * Np + 1)
    L = Lifted(Np, M, weights(kind, Np, theta))
    psis = system(n, N, gap, Np, M)
    l1 = [float(np.mean(np.abs(p @ L.Z))) for p in psis]
    if prof == 'flat':
        a = np.ones(n)
    else:
        a = 0.5 ** np.arange(n)
    a = a / np.linalg.norm(a)
    cache = {}

    def evaluate(eps):
        key = tuple(eps)
        if key not in cache:
            f = sum(e * aj * p for e, aj, p in zip(eps, a, psis))
            c, A, B, gn = L.solve(f, tol=1e-9)
            cache[key] = (-L.energy(c, f), c, float(max(np.abs(A).max(), np.abs(B).max())))
        return cache[key]

    t0 = time.time()
    eps = np.ones(n, int)
    val = evaluate(eps)[0]
    improved = True
    while improved:
        improved = False
        for j in range(n):
            e2 = eps.copy()
            e2[j] = -e2[j]
            v2 = evaluate(e2)[0]
            if v2 > val + 1e-12:
                eps, val, improved = e2, v2, True
    v, c, mw = evaluate(eps)
    ratios = [e * np.real(np.vdot(p, c)) / aj for e, p, aj in zip(eps, psis, a)]
    print(f"{kind:9s} theta={theta:.2f} n={n} N={N} gap={gap} Np={Np} a={prof:4s} | ||psi||_1 min={min(l1):.3f} | "
          f"eps={''.join('+' if e > 0 else '-' for e in eps)} min ratio={min(ratios):.4f} "
          f"ratios={np.round(ratios, 3).tolist()} max|GammaF|={mw:.4f} solves={len(cache)} {time.time() - t0:.0f}s",
          flush=True)


if __name__ == '__main__':
    main()
