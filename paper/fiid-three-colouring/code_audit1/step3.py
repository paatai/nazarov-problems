# Curated by Paata Ivanisvili
# Paper audit 1: exact check of the inequalities of Theorem 1.5, Step 3, for small n (all colour vectors, all permutations and
# all fixed-point-free involutions).  y = e^{-theta} runs through rational values; everything is exact.
from fractions import Fraction as F
from itertools import permutations, combinations_with_replacement
from math import factorial
def matchings(L):
    if not L: yield []; return
    a = L[0]
    for i in range(1, len(L)):
        for r in matchings(L[1:i] + L[i + 1:]): yield [(a, L[i])] + r
ok = True; cases = 0
for n, k in ((2, 2), (4, 2), (4, 3), (6, 2), (6, 3), (6, 4)):
    perms = list(permutations(range(n))); mats = list(matchings(list(range(n))))
    for psi in combinations_with_replacement(range(k), n):          # the law depends only on the frequencies
        nc = [psi.count(c) for c in range(k)]; p = [F(c, n) for c in nc]; s2 = sum(x * x for x in p)
        PG = F(factorial(n))
        for c in range(k): PG = PG / factorial(nc[c]) * p[c] ** nc[c]
        ok &= PG >= F(1, (n + 1) ** k) and s2 >= F(1, k)
        hp = {}; hq = {}
        for q in perms: m = sum(psi[q[y]] == psi[y] for y in range(n)); hp[m] = hp.get(m, 0) + 1
        for q in mats: m = 2 * sum(psi[a] == psi[b] for a, b in q); hq[m] = hq.get(m, 0) + 1
        for y in (F(0), F(1, 10), F(1, 3), F(1, 2), F(9, 10)):
            z = 1 - y; Ep = sum(F(c, len(perms)) * y ** m for m, c in hp.items()); Eq = sum(F(c, len(mats)) * y ** m for m, c in hq.items())
            prod = F(1)
            for c in range(k): prod *= (1 - z * p[c]) ** nc[c]
            ok &= Ep <= prod / PG and prod <= (1 - z * s2) ** n <= (1 - z / k) ** n
            ok &= Eq <= (1 - (1 - y * y) * s2) ** (n // 2) / PG and (1 - (1 - y * y) * s2) <= (1 - z / k); cases += 1
print("Theorem 1.5, Step 3: (4.3) and both moment bounds for all colour vectors with n<=6:", ok, f"({cases} cases)")
