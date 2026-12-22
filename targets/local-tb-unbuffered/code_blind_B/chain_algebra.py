"""Check of the chain algebra of Section 3 (S and S*, truncation at every exit) in coordinates.

Basis of the span: (1_R, w_R, theta_1^1, theta_1^2, theta_2^1, ...); all pairings are diagonal: eps^d, eps^d, r_i^d, ...
Kernels are matrices K_ab with S(x,y) = sum K_ab f_a(x) f_b(y); chi_R is identified with 1_R (int = eps^d).
"""
import numpy as np
rng = np.random.default_rng(1)
d, lam, epsd = 3, 0.37, 1.0
I, N = 6, 14
r = np.array([1.0] + [2.0 ** (-min(i, I) - 5) for i in range(1, N + 1)])
al = (1 / r) ** (d * lam); alp = (1 / r) ** (d * (1 - lam)); al[0] = alp[0] = 1
exits = [8, 10, 12, N - 1]                                   # k_1 < k_2 < ... ; N = k_t + 1
X = {k: rng.normal(size=2) * 10 ** rng.uniform(-2, 2) for k in exits}
sharp = lambda e: np.array([e[1], -e[0]])
e = [np.array([0.0, 1.0]) for _ in range(N)]
for k in exits:
    e[k] = X[k] / np.linalg.norm(X[k])
G = np.array([epsd, epsd] + [r[i] ** d for i in range(1, N + 1) for _ in (0, 1)])   # pairings
idx = lambda i: slice(2 * i, 2 * i + 2)
K = np.zeros((2 * N + 2, 2 * N + 2))
K[0, 1] = K[1, 0] = -1 / epsd                                 # S_00
K[1, 2] = 1 / (al[1] * r[1] ** d); K[2, 1] = 1 / (alp[1] * r[1] ** d)
for i in range(1, N):
    K[idx(i), idx(i + 1)] = al[i] / (al[i + 1] * r[i + 1] ** d) * np.outer(e[i], sharp(e[i]))
    K[idx(i + 1), idx(i)] = al[i + 1] / (al[i] * r[i] ** d) * np.outer(sharp(e[i]), e[i])
    M = np.outer(sharp(e[i - 1]), e[i - 1]) + np.outer(e[i], sharp(e[i]))
    assert np.allclose(M, M.T)
    K[idx(i), idx(i)] = -M / r[i] ** d
size = max(abs(K[idx(i), idx(j)]).max() * r[i] ** d for i in range(N + 1) for j in range(max(0, i - 1), min(N, i + 1) + 1))
print('largest normalized kernel coefficient:', size)
for name, KK, a in (('S', K, al), ('S*', K.T, alp)):
    for k in exits:
        b = np.zeros(2 * N + 2)
        for i in range(k + 1):
            b[idx(i)] = a[i] * X[k]
        out = KK @ (G * b)                                    # coefficients of S b
        want = np.zeros_like(out); want[0] = -X[k][1]          # -X^2 chi_R on the cell, 0 on B_1..B_k
        inside = slice(0, 2 * k + 2)
        print(name, 'exit after ball', k, ': error on cell and B_1..B_k =', np.abs((out - want)[inside] / (a.repeat(2)[inside] * np.linalg.norm(X[k]))).max(),
              '; output on B_k+1 (outside):', np.abs(out[idx(k + 1)]).max() / (a[k + 1] * np.linalg.norm(X[k])))
