# Curated by Paata Ivanisvili
# Exact (rational) check of the block structure used in Theorem 3: enumerate all first-return
# words w of length n (letters: two maps of ratio 1/16, two maps of ratio 1/36) and all words v
# of length n of the second system, form h_{w,v}(z) = z*24^{-n} + f_w(0) + g_v(0), count multiplicities.
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import comb
A = {('a', 0): (F(1, 16), F(0)), ('a', 1): (F(1, 16), F(1, 2)),
     ('b', 0): (F(1, 36), F(1, 4)), ('b', 1): (F(1, 36), F(3, 4))}
for n in (2, 4, 6):
    vs = Counter()
    for e in product((0, 1), repeat=n):
        vs[sum(F(1, 24) ** j * F(e[j], 2) for j in range(n))] += 1
    assert len(vs) == 2 ** n
    maps = Counter(); types = 0; words = 0
    for ty in product('ab', repeat=n):
        S = 0; ok = True
        for j, t in enumerate(ty):
            S += 1 if t == 'a' else -1
            if S == 0 and j < n - 1: ok = False; break
        if not ok or S != 0: continue
        types += 1
        for e in product((0, 1), repeat=n):
            lam, tr = F(1), F(0)
            for t, d in zip(ty, e):
                l, s = A[(t, d)]
                tr += lam * s; lam *= l
            assert lam == F(1, 24) ** n
            words += 1
            for x, m in vs.items():
                maps[tr + x] += m
    k = n // 2
    assert types * F(1, 2 ** n) == F(comb(2 * k, k), (2 * k - 1) * 4 ** k)
    tot = sum(maps.values()); sq = sum(m * m for m in maps.values())
    print(f"n={n}: types {types}, pairs (w,v) {tot}, distinct maps {len(maps)}, sum mult^2 / pairs = {F(sq, tot)} (claimed at least 3/2)")
    assert F(sq, tot) >= F(3, 2)
print("OK")
