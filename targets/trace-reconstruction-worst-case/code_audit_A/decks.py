# Curated by Paata Ivanisvili
# Hostile audit A, test 1 (own code): deck thresholds kappa(n) and S(k) by exhaustive computation; lower-deck lemma; Thue-Morse words; padding.
import numpy as np, itertools
from math import comb
def deck_table(n, k):
    """N(u,x) for all x in {0,1}^n (rows; bit i of the row number, most significant first) and all |u| <= k; dict j -> array (2^n, 2^j)"""
    D = {j: np.zeros((1, 2**j), dtype=np.int64) for j in range(k+1)}; D[0][0, 0] = 1
    for _ in range(n):                                   # append a letter b: N(ua, xb) = N(ua, x) + [a = b] N(u, x)
        E = {}
        for j in range(k+1):
            A = D[j]; B = np.empty((2*A.shape[0], A.shape[1]), dtype=np.int64)
            for b in (0, 1):
                C = A.copy()
                if j >= 1: C[:, b::2] += D[j-1]
                B[b::2] = C
            E[j] = B
        D = E
    return D
def n_classes(T): return len(np.unique(T.view([('', T.dtype)]*T.shape[1])))
kap = {}
for n in range(1, 17):
    for k in range(1, n+1):
        T = deck_table(n, k)[k]
        if n_classes(np.ascontiguousarray(T)) == 2**n: kap[n] = k; break
print('kappa(n), n = 1..16:', [kap[n] for n in range(1, 17)])
print('S(k) = least n with two different words of length n with equal k-decks:', {k: min(n for n in kap if kap[n] > k) for k in range(1, max(kap.values()))})
# Lemma 1: the k-deck determines all lower decks: C(n-j,k-j) N(u,x) = sum_v N(u,v) N(v,x)
for n, k in ((6, 4), (8, 5), (9, 3)):
    D = deck_table(n, k)
    for j in range(k+1):
        V = deck_table(k, j)[j]                          # N(u,v), v in {0,1}^k
        assert (D[k] @ V == comb(n-j, k-j)*D[j]).all()
print('Lemma 1 verified for (n,k) = (6,4), (8,5), (9,3) and all words')
# Thue-Morse words: equal k-decks, different (k+1)-decks; also after padding by zeros
def N_all(x, k):
    D = [np.zeros(2**j, dtype=object) for j in range(k+1)]; D[0][0] = 1
    for b in x:
        for j in range(k, 0, -1): D[j][b::2] = D[j][b::2] + D[j-1]
    return D
x, y = [0], [1]
for k in range(1, 6):
    x, y = x+y, y+x
    for pad in (0, 3, 11):
        P, Q = N_all(x+[0]*pad, k+1), N_all(y+[0]*pad, k+1)
        assert all((P[j] == Q[j]).all() for j in range(k+1)) and (P[k+1] != Q[k+1]).any()
print('Thue-Morse words of length 2^k: equal decks up to k, different (k+1)-decks, k = 1..5, also after padding by 3 or 11 zeros')
