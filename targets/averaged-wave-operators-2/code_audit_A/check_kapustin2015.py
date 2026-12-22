"""Curated by Paata Ivanisvili.  Hostile audit A of averaged-wave-operators-2 (N013): consistency with a published theorem.

Kapustin 2015, Theorem 1.1: a bounded X with XU-UX = K (kernel k, no atoms) exists if and only if the operators with the kernels
conj(z'-z) k/(|z'-z|^2+eps^2) are bounded uniformly in eps > 0.  So for the kernels of Theorems B and B_3 these norms must be bounded in eps
and in the depth of the tree.  As a control the same is computed for kernels for which X should not exist: the kernel with g = 0 (no cancellation of X1).
Run: OPENBLAS_NUM_THREADS=1 nice -n 10 python3 -u check_kapustin2015.py   (needs check_trees.py, check_all_N.py)
"""
import contextlib, io
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import check_trees as ct, check_all_N as ca

d = ct.d
for delta in (0.1,):
    lam, l0 = delta ** 2 / 4, delta ** 4 / 16; l1 = l0 / 7.3
    for n in (4, 6, 8, 10):
        T = ct.Tree(n, lam, l0, l1); N = 2 ** n
        A = np.zeros((N, len(T.nodes))); f0 = np.zeros(N); Rs = {}
        for l in range(1, n + 1):
            Rs[l] = T.R(l); W = 2 * T.Z[l - 1] * d(T.a[l]); A += W.sum(1)[:, None] * Rs[l] - W @ Rs[l]; f0 += (T.Z[l - 1] * d(T.a0[l]) ** 2).sum(1)
        c = np.linalg.solve(T.P @ A, -T.P @ f0)
        ker = {"B  ": {l: d(T.a0[l]) ** 2 + 2 * d(T.a[l]) * d(Rs[l] @ c) for l in Rs}, "g=0": {l: d(T.a0[l]) ** 2 for l in Rs}}
        if n <= 8:
            ks, ka, e, E = ca.b3_parts(T); ker["B3 "] = {l: ks[l] + ka[l] for l in ks}
        dist = np.zeros((N, N))
        for l in range(1, n + 1): m = T.L == l; dist[m] = (np.abs(T.tau) * np.exp(T.lr[l - 1])[:, None])[m]
        for name, kh in ker.items():
            K = sum(T.Z[l - 1] * kh[l] for l in kh); out = []
            for j in range(0, n + 1):
                eps = np.exp(np.median(T.lr[j])); out.append(ct.norm(K * dist ** 2 / (dist ** 2 + eps ** 2)))
            print(f"n={n:2d} {name}: norms for eps = typical rho_0..rho_n:", " ".join(f"{v:.2f}" for v in out))
