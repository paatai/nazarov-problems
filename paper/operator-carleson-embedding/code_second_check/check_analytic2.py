"""More evidence for the analytic rank one example.
 (a) the intermediate bound (16/15) max_k || diag((n_l/(n_l+n_k))^(1/2)) (1/(l-j))_{j<l, j<=k} ||^2  for large d (hand bound 12.3991)
 (b) direct power iteration for d=5 and for the measure itself (d=3,4), to see the two constants C(conj mu) and C(mu) side by side
"""
import numpy as np
from math import pi, log

print("== (a) intermediate bound for C(conj mu)")
for d in (2, 5, 10, 20, 40, 80, 160):
    e = np.arange(d)                              # n_{l}=4*16^e ; ratios n_l/n_k = 16^(l-k)
    J, L = np.meshgrid(np.arange(1, d + 1), np.arange(2, d + 1))
    best = 0.0
    for k in range(1, d + 1):
        T = np.where((J < L) & (J <= k), 1.0 / np.where(L > J, L - J, 1), 0.0)
        ratio = 16.0 ** np.clip(np.arange(2, d + 1) - k, -250, 250)      # n_l/n_k
        W = np.sqrt(ratio / (1 + ratio))
        best = max(best, np.linalg.norm(W[:, None] * T, 2) ** 2)
    print(f"   d={d:4d}: {16 / 15 * best:.4f}")


def power(d, S, conj, iters, seed=5):
    """largest eigenvalue; conj=True: f -> sum f_j phi_j ; conj=False: f -> sum f_j conj(phi_j) (radial exponents kept exactly)"""
    nn = [int(4 * 16 ** (j - 1)) for j in range(1, d + 1)]
    rng = np.random.default_rng(seed)
    f = np.abs(rng.normal(size=(d, S + 1))) / (1.0 + np.arange(S + 1))
    f /= np.sqrt((f ** 2).sum())
    Lg = S + 1 + 2 * nn[-1]
    q = np.arange(Lg, dtype=float)
    wq = 1.0 / ((q + 1) * (q + 2))
    lam = 0.0
    for it in range(iters):
        g = np.zeros(Lg)
        for l in range(2, d + 1):
            for j in range(1, l):
                s = nn[l - 1] + nn[j - 1]
                g[s:s + S + 1] += nn[l - 1] / (l - j) * f[j - 1]
        g *= wq
        h = np.zeros_like(f)
        for l in range(2, d + 1):
            for j in range(1, l):
                s = nn[l - 1] + nn[j - 1]
                h[j - 1] += nn[l - 1] / (l - j) * g[s:s + S + 1]
        lam = float(np.sqrt((h ** 2).sum()))
        f = h / lam
    return lam


print("== (b) direct: C(conj mu)")
for d, S, it in ((3, 32768, 600), (4, 300000, 300), (5, 1300000, 150)):
    print(f"   d={d}: {power(d, S, True, it):.5f}")

print("== (b') direct: lower bound of C(mu) with the best coefficients b in f=(b_j z^(n_j)) (mode with angular exponents -n_l)")
for d in (2, 3, 4, 5, 10, 20, 40, 80):
    J = 4.0 * 16.0 ** np.arange(d)
    G = np.zeros((d, d))
    for l in range(2, d + 1):
        c = 1.0 / (l - np.arange(1, l))
        a = J[l - 1] + J[: l - 1, None] + J[None, : l - 1]
        G[: l - 1, : l - 1] += np.outer(c, c) * (J[l - 1] / (a + 1)) * (J[l - 1] / (a + 2))
    print(f"   d={d:3d}: {np.linalg.eigvalsh(G)[-1]:8.4f}   ratio to log^2 d: {np.linalg.eigvalsh(G)[-1] / log(d) ** 2:.4f}")
