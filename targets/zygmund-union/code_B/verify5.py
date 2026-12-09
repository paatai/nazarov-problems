"""Independent checks for exp5: (1) brute force over all 2^L labelings that {0..L-1} splits as Sidon u (R<=2) exactly
for L <= 9; (2) the certified configurations: R(J_A) <= 1, R(J_B) <= 2, disjoint, and lambda_min in 60 digits."""
import itertools
from collections import Counter
import mpmath as mp


def R(S):
    c = Counter(x - y for x in S for y in S if x != y)
    return max(c.values()) if c else 0


for L in range(2, 12):
    ok = any(R([j for j in range(L) if lab[j]]) <= 1 and R([j for j in range(L) if not lab[j]]) <= 2
             for lab in itertools.product((0, 1), repeat=L))
    print("L = %2d: splits = %s" % (L, ok))

mp.mp.dps = 60
m = mp.mpf(1) / 4
for JA, JB in (([0, 5, 9, 11, 12], [2, 6, 7, 8, 10, 13]),
               ([1, 5, 6, 8, 14, 24], [2, 3, 4, 7, 10, 12, 16, 26]),
               ([1, 5, 6, 8, 14, 24, 35], [2, 3, 4, 7, 10, 12, 16, 23, 33]),
               ([1, 5, 6, 8, 14, 24, 35, 49, 61], [2, 3, 4, 7, 10, 12, 16, 23, 33, 47, 59])):
    S = sorted(JA + JB)
    assert not set(JA) & set(JB)
    n = len(S)
    T = mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            r = S[i] - S[j]
            T[i, j] = m if r == 0 else mp.sin(mp.pi * r * m) / (mp.pi * r)
    lam = min(mp.eigsy(T, eigvals_only=True))
    print("R(J_A) = %d, R(J_B) = %d, R(S) = %d, #S = %d, diam = %d, lambda_min (60 digits) = %s" % (
        R(JA), R(JB), R(S), n, S[-1] - S[0], mp.nstr(lam, 15)))
