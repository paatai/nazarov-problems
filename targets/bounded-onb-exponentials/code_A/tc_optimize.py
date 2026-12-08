"""Two-cluster test case TC (constructor_A §6.3): is the growth of Gram-Schmidt an artifact of that basis?
For the weight 1_{[-1,2]} we compute an L^2 ONB V of H (two clusters of n points, spacing eps, gap D) on a grid of I in
high precision, then minimise max_{x in grid, j} |(V U)(x, j)| over unitary U by Riemannian gradient descent on a
smoothed max (L^p norm, p increasing). Lower bound: max_x sqrt(K(x,x)/N) (since sum_j |u_j(x)|^2 = K(x,x)).
Usage: python3 tc_optimize.py dps n1 n2 ...
"""
import sys
import numpy as np
import mpmath as mp
import gs_test
from gs_test import hat

mp.mp.dps = int(sys.argv[1]) if len(sys.argv) > 1 else 300
gs_test.DPS = mp.mp.dps


def onb_on_grid(xis, ngrid):
    n = len(xis)
    G = mp.matrix(n, n)
    for j in range(n):
        for k in range(j, n):
            G[j, k] = hat(xis[k] - xis[j], 'leb')
            G[k, j] = mp.conj(G[j, k])
    L = mp.cholesky(G)
    A = mp.inverse(L).H
    V = np.zeros((ngrid, n), complex)
    for i in range(ngrid):
        x = mp.mpf(i) / (ngrid - 1)
        ex = [mp.expj(xi * x) for xi in xis]
        for m in range(n):
            V[i, m] = complex(mp.fsum(A[j, m] * ex[j] for j in range(m + 1)))
    return V


def optimise(V, iters=3000, seed=0):
    rng = np.random.default_rng(seed)
    N = V.shape[1]
    U = np.eye(N, dtype=complex)
    best = np.abs(V).max()
    for p in [8, 16, 32, 64]:
        lr = 0.5
        for it in range(iters // 4):
            M = V @ U
            Aabs = np.abs(M)
            s = Aabs.max()
            Wt = (Aabs / s) ** (p - 2)
            Gr = V.conj().T @ (Wt * M)                # Euclidean gradient (up to constants) w.r.t. conj(U)
            Om = U.conj().T @ Gr
            Om = (Om - Om.conj().T) / 2               # skew-Hermitian tangent direction
            Om /= max(np.abs(Om).max(), 1e-300)
            for _ in range(20):
                # Cayley retraction
                Cm = np.eye(N) + lr / 2 * Om
                Un = U @ np.linalg.solve(Cm, np.eye(N) - lr / 2 * Om)
                val = np.sum((np.abs(V @ Un) / s) ** p) ** (1 / p)
                if val < np.sum((Aabs / s) ** p) ** (1 / p):
                    U = Un
                    lr *= 1.2
                    break
                lr /= 2
            best = min(best, np.abs(V @ U).max())
    return best, U


def configs(n):
    e = mp.mpf('0.05')
    yield "two clusters D=n", [e * j for j in range(n)] + [n + e * j for j in range(n)]
    yield "two clusters D=n/2", [e * j for j in range(n)] + [mp.mpf(n) / 2 + e * j for j in range(n)]
    yield "AP step 0.05", [e * j for j in range(2 * n)]
    yield "geometric", [mp.mpf(2) ** (mp.mpf(j) / 3) for j in range(2 * n)]


if __name__ == "__main__":
    for n in [int(a) for a in sys.argv[2:]] or [8, 16, 32]:
        for name, xis in configs(n):
            N = len(xis)
            V = onb_on_grid(xis, 161)
            opt, U = optimise(V)
            Vf = onb_on_grid(xis, 1601)
            lb = np.sqrt((np.abs(Vf) ** 2).sum(axis=1).max() / N)
            print(f"n={n:3d} N={N:3d} {name:20s}: GS={np.abs(Vf).max():.4f}  optimised(coarse grid)={opt:.4f}"
                  f"  same U on fine grid={np.abs(Vf @ U).max():.4f}  lower bound={lb:.4f}", flush=True)
