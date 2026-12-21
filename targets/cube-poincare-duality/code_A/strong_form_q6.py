# Curated by Paata Ivanisvili
"""Exact rational check: the inequality E(|E g|^2+|T g|^2)^{q/2} <= E|g|^q (the strong form, Theorem H of constructor_A.md) is FALSE for q = 6, n = 2.

g(1,1) = 19/20, g(1,-1) = 1, g(-1,1) = -1, g(-1,-1) = 19/20   (in some labelling of the square).
The script also evaluates the weaker inequality |E g|^6 + E|T g|^6 <= E g^6 at the same g (it holds there).
"""
from fractions import Fraction as Fr
from itertools import product

pts = list(product([1, -1], repeat=2))
vals = [Fr(19, 20), Fr(1), Fr(-1), Fr(19, 20)]
best = None
for perm in [(0, 1, 2, 3)]:
    g = {p: vals[i] for p, i in zip(pts, perm)}
    c0 = sum(g.values()) / 4
    c1 = sum(g[p] * p[0] for p in pts) / 4
    c2 = sum(g[p] * p[1] for p in pts) / 4
    c12 = sum(g[p] * p[0] * p[1] for p in pts) / 4
    strong = weak = Fr(0)
    for x1, x2 in pts:
        t1 = c1 * x1 + c12 / 2 * x1 * x2
        t2 = c2 * x2 + c12 / 2 * x1 * x2
        strong += (c0 ** 2 + t1 ** 2 + t2 ** 2) ** 3 / 4
        weak += (t1 ** 2 + t2 ** 2) ** 3 / 4
    weak += abs(c0) ** 6
    rhs = sum(v ** 6 for v in g.values()) / 4
    print("Walsh coefficients:", c0, c1, c2, c12)
    print("E(|Eg|^2+|Tg|^2)^3 =", strong, "=", float(strong))
    print("|Eg|^6 + E|Tg|^6   =", weak, "=", float(weak))
    print("E g^6              =", rhs, "=", float(rhs))
    print("strong form violated:", strong > rhs, " ratio", float(strong / rhs))
    print("weak form holds here:", weak <= rhs, " ratio", float(weak / rhs))
