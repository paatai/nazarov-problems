# Curated by Paata Ivanisvili
"""Numerical sanity tests (not used in the proofs of constructor_A.md).

1. Theorem 1 (ii): the level (m,n) intervals of C_a+C_b must cover [0.68, 1.32]  (necessary condition, floating point).
   Control: for the pair (1/4,1/3) the same test must find gaps.
2. Theorem 2: g(tau) = Leb(C_3 + tau C_4) at tau = 4^m/3^k is at most (5/2) #((A+B) n [0,N))/N; upper bounds from finite levels.
usage: python3 direct_test.py
"""
import numpy as np


def cantor(r, n):
    v = np.zeros(1)
    for j in range(n):
        v = np.concatenate([v, v + (1 - r) * r ** j])
    return np.sort(v), r ** n


def gaps(a, b, m, n, lo, hi):
    u, la = cantor(a, m)
    v, lb = cantor(b, n)
    w = np.sort((u[:, None] + v[None, :]).ravel())
    L = la + lb
    w = w[(w > lo - L) & (w < hi)]
    if len(w) == 0:
        return hi - lo, 0, L
    ends = np.concatenate([[lo], w + L])
    starts = np.concatenate([w, [hi]])
    d = starts - ends
    return float(d.max()), int((d > 0).sum()), L


print("Curated by Paata Ivanisvili")
print("Output of direct_test.py (floating point, sanity tests only)")
for a, b in ((0.2826, 0.3755), (0.25, 1 / 3)):
    for m, n in ((6, 8), (8, 10), (10, 12)):
        d, k, L = gaps(a, b, m, n, 0.68, 1.32)
        print("a=%.4f b=%.4f levels (%d,%d), interval length %.2e: number of gaps in [0.68,1.32]: %d, longest %.2e" % (a, b, m, n, L, k, max(d, 0.0)))


def digits(base, n):
    v = np.zeros(1, dtype=np.int64)
    for j in range(n):
        v = np.concatenate([v, v + base ** j])
    return np.sort(v)


N = 3 ** 15
A, B = digits(3, 15), digits(4, 12)
S = np.zeros(N, dtype=bool)
for y in B[B < N]:
    z = A + y
    S[z[z < N]] = True
C = np.cumsum(S)
for M in (3 ** 5, 3 ** 7, 4 ** 5, 4 ** 7, 3 ** 10, 4 ** 9, 3 ** 14, 4 ** 11, N):
    print("#((A+B) n [0,N))/N = %.4f for N = %d" % (C[M - 1] / M, M))
r = C / np.arange(1, N + 1)
i = int(np.argmin(r[1000:])) + 1000
print("smallest value for 1000 < N <= 3^15: %.4f at N = %d" % (r[i], i + 1))
