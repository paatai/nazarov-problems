"""Cross-checks of the closed formulas used in the written proof.

(1) S_J = 1 + 2<P><1/P> + (2/sqrt N) A_n + B_n/(4N) for an active J with n = N - j remaining steps,
    A_n = G_n + <P><beta^2>, B_n = 2<P>F_n + 6 G_n^2, compared with tr(<W><V>) from the 3x3 recursion.
(2) G_n <= n+1, F_n <= 14n/3, and the explicit upper bound 47/6 + 41N/12 + (10/3)sqrt N + (14/3)/sqrt N + 3/(2N).
(3) dense SVD of the finite model vs Lanczos (opnorm.py) for small N.
"""
import numpy as np
from recursion import Mmat, Wpt, Vpt, K, Ki
from opnorm import make_ops


def GF(nmax):
    G = [0.0]
    F = [0.0]
    for n in range(1, nmax + 1):
        G.append(1 + n / 2 + G[-1] / 2)
        F.append(0.5 + (1 + (n - 1) / 2) + 3 * G[n - 1] + F[n - 1] / 4)
    return G, F


def S_formula(n, N, G, F):
    P = 1 + n / 2
    iP = 2 / 3 + 4.0 ** (-n) / 3
    b2 = 4 / 3 * (1 - 4.0 ** (-n))
    A = G[n] + P * b2
    B = 2 * P * F[n] + 6 * G[n] ** 2
    return 1 + 2 * P * iP + 2 / np.sqrt(N) * A + B / (4 * N)


def S_recursion(N):
    p0 = 1 / np.sqrt(N)
    Wn = Wpt(p0, 0.0)
    Vn = Vpt(p0, 0.0)
    out = {}
    for n in range(1, N + 1):
        Wc = 0.5 * Ki @ Wn @ Ki
        Vc = 2.0 * K @ Vn @ K
        Wnew = np.zeros((3, 3))
        Vnew = np.zeros((3, 3))
        for s in (-1.0, 1.0):
            M = Mmat(s)
            Mi = Mmat(-s)
            Wnew += 0.25 * (Wpt(p0, s) + M.T @ Wc @ M)
            Vnew += 0.25 * (Vpt(p0, s) + Mi @ Vc @ Mi.T)
        out[n] = np.trace(Wnew @ Vnew)
        Wn, Vn = Wnew, Vnew
    return out


if __name__ == "__main__":
    G, F = GF(6000)
    print("max_n (G_n-(n+1)) =", max(G[n] - (n + 1) for n in range(1, 6001)),
          " max_n (F_n - 14n/3) =", max(F[n] - 14 * n / 3 for n in range(1, 6001)))
    for N in [2, 3, 6, 10, 50, 200, 1000, 5000]:
        rec = S_recursion(N)
        err = max(abs(rec[n] - S_formula(n, N, G, F)) / rec[n] for n in range(1, N + 1))
        Smax = max(rec.values())
        bound = 47 / 6 + 41 * N / 12 + 10 / 3 * np.sqrt(N) + 14 / 3 / np.sqrt(N) + 1.5 / N
        print(f"N={N}: rel.err formula vs recursion = {err:.2e}; max_j S_J = {Smax:.4f}; explicit bound = {bound:.4f};"
              f" bound/N = {bound / N:.4f}; ok={Smax <= bound}")
    for N in [2, 3, 4, 5]:
        op, m = make_ops(N)
        D = np.column_stack([op.matvec(e) for e in np.eye(3 * m)])
        s_dense = np.linalg.svd(D, compute_uv=False)[0]
        import scipy.sparse.linalg as sla
        s_l = sla.svds(op, k=1, return_singular_vectors=False, tol=1e-12)[0]
        print(f"N={N}: dense top singular value {s_dense:.10f}, Lanczos {s_l:.10f}")
