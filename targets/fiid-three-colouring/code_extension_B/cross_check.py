# Curated by Paata Ivanisvili
"""Cross checks for Theorem B (information, not part of the proof):
 (1) the reformulation of Section 4.1: P(M>=2) - (2/k)(1+N x)P(M=2) equals g(x) - x g'(x), with g computed as a polynomial by an
     independent recursion (number of distinct colours among d-1 children), at rational points, exactly;
 (2) (*) is positive at all points j/400 for d = floor(k ln k)+1, 3 <= k <= 40, exactly;
 (3) tau is nondecreasing on the grid j/100 (Lemma 4.1), exactly, for some (N,k)."""
from fractions import Fraction as Fr
from math import comb
from table import exact_gap
from closed_bound import floor_k_ln_k

def g_poly(m, k):
    """coefficients (in x) of P(at most k-2 distinct colours among m children)"""
    p = [[Fr(1)]] + [[Fr(0)]] * k
    def add(a, b):
        n = max(len(a), len(b)); return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]
    def mul(a, b):
        r = [Fr(0)] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b): r[i + j] += x * y
        return r
    for _ in range(m):
        q = []
        for r in range(k + 1):
            s = mul(p[r], [Fr(r, k), 1 - Fr(r, k)])                 # child blank (x) or shows an old colour
            if r: s = add(s, mul(p[r - 1], [Fr(k - r + 1, k), -Fr(k - r + 1, k)]))
            q.append(s)
        p = q
    g = [Fr(0)]
    for r in range(k - 1): g = add(g, p[r])
    return g
def ev(c, x):
    v = Fr(0)
    for a in reversed(c): v = v * x + a
    return v
for d, k in ((4, 3), (6, 4), (9, 5), (12, 6), (13, 6), (10, 5), (20, 9)):
    g = g_poly(d - 1, k); dg = [i * g[i] for i in range(1, len(g))]
    for j in range(0, 11):
        x = Fr(j, 10); assert ev(g, x) - x * ev(dg, x) == exact_gap(d, k, x)
print("(1) reformulation agrees exactly with g - x g' at 11 points for 7 pairs (d,k)")
for k in range(3, 41):
    d = floor_k_ln_k(k) + 1
    assert all(exact_gap(d, k, Fr(j, 400)) > 0 for j in range(0, 400))
print("(2) (*) > 0 at j/400, d = floor(k ln k)+1, 3 <= k <= 40")
def tau(N, k, x):
    S = [comb(k, r) * (1 - r * (1 - x) / k) ** N for r in range(k + 1)]
    return sum((-1) ** r * (r - 1) * S[r] for r in range(2, k + 1)) / sum((-1) ** r * comb(r, 2) * S[r] for r in range(2, k + 1))
for N, k in ((2, 3), (4, 4), (7, 5), (9, 6), (30, 12), (50, 15), (1, 3), (100, 25)):
    v = [tau(N, k, Fr(j, 100)) for j in range(0, 100)]
    assert all(v[i] <= v[i + 1] for i in range(99)), (N, k)
print("(3) tau nondecreasing on j/100 for 8 pairs (N,k)")
