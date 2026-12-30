# Curated by Paata Ivanisvili
# (A) Remark 1.1: number of different polynomials (1-t^p)E(t^p)+(1-t^q)F(t^q), deg E<nq, deg F<np, coefficients 0/1:
#     must be (2^{p+q}-1)^n (this is N_n for transcendental t).
# (B) growth of N_n beyond the n of Theorem 3 (upper bounds log N_n/(n pq log theta) for the dimension; consistency).
# (C) null pairs of Theorem 1 with a non-PV base: no gaps modulo 1, i.e. the sentence "every known proof ... type H" is false
#     for commensurable logarithms: smallest gap statistics of T(C_a+C_b) mod 1 for a=0.365, b=a^2 (log ratio 2, null set).
import numpy as np
from math import log
from own_counts import powers_mod
def polys(p, q, n):
    K = n * p * q
    U = np.zeros((1, K + 1), dtype=np.int8)
    for j in range(n * q):
        g = np.zeros(K + 1, dtype=np.int8); g[p * j] += 1; g[p * (j + 1)] -= 1
        U = np.concatenate([U, U + g])
    for i in range(n * p):
        g = np.zeros(K + 1, dtype=np.int8); g[q * i] += 1; g[q * (i + 1)] -= 1
        U = np.concatenate([U, U + g])
    return len(np.unique(U, axis=0))
for (p, q, n) in ((1, 1, 6), (1, 2, 5), (1, 3, 4), (2, 3, 3), (3, 4, 2), (2, 5, 2), (1, 4, 3)):
    print('(A)', (p, q, n), polys(p, q, n), (2 ** (p + q) - 1) ** n)
def growth(P, p, q, nmax):
    D = len(P) - 1; pq = p * q; K = pq
    pw = powers_mod(P, K)
    M = np.array(powers_mod(P, K + D)[K:K + D], dtype=object)     # theta^{pq}*theta^i in the basis
    dig = set()
    from itertools import product
    for e in product((0, 1), repeat=q):
        for f in product((0, 1), repeat=p):
            v = [0] * D
            for j in range(q):
                if e[j]: v = [x + y - z for x, y, z in zip(v, pw[K - p * j], pw[K - p * (j + 1)])]
            for i in range(p):
                if f[i]: v = [x + y - z for x, y, z in zip(v, pw[K - q * i], pw[K - q * (i + 1)])]
            dig.add(tuple(v))
    dig = np.array(sorted(dig), dtype=np.int64); M = M.astype(np.int64)
    X = np.zeros((1, D), dtype=np.int64); out = []
    for n in range(nmax):
        Y = (X @ M)[:, None, :] + dig[None, :, :]
        X = np.unique(Y.reshape(-1, D), axis=0); out.append(len(X))
    return out
for name, P, p, q, th, nm in (('phi^2', [1, -3, 1], 1, 2, 2.618033988749895, 7), ('2.5468', [-1, -1, -2, 1], 1, 2, 2.546818276884082, 7), ('1.4656', [-1, 0, -1, 1], 3, 4, 1.465571231876768, 3), ('phi', [-1, -1, 1], 2, 5, 1.618033988749895, 3)):
    N = growth(P, p, q, nm)
    print('(B)', name, (p, q), N, 'dim <=', round(log(N[-1]) / (nm * p * q * log(th)), 5), ' last growth:', round(log(N[-1] / N[-2]) / (p * q * log(th)), 5))
# (C)
a = 0.365; b = a * a
assert 1 / 8 <= a ** 2 < 1 / 7
lev = 11
A = np.zeros(1); B = np.zeros(1)
for j in range(2 * lev): A = np.concatenate([A, A + (1 - a) * a ** j]) if j < 13 else A
for j in range(lev): B = np.concatenate([B, B + (1 - b) * b ** j]) if j < 7 else B
S = np.unique((A[:, None] + B[None, :]).ravel())
for T in (50.0, 200.0, 800.0, 3000.0, 12000.0):
    y = np.sort((T * S) % 1.0); gaps = np.diff(np.concatenate([y, [y[0] + 1]]))
    print('(C) a=0.365,b=a^2 (null set, log ratio 2): T=%g largest gap of T(C_a+C_b) mod 1 about %.4f' % (T, gaps.max()))
