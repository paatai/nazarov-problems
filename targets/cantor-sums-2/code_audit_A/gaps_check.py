# Curated by Paata Ivanisvili
"""Exact check: C_a+C_b is not an interval for the pair of Theorem 1 (consistent with Mendes-Oliveira 1994, Theorem D(i)).
The points of C_a+C_b are the subsums of the terms (1-a)a^i, (1-b)b^j.  If a term x is larger than the sum r of all smaller terms, then (r, x) is a gap."""
from fractions import Fraction as F
a, b = F(1413, 5000), F(751, 2000)
T = sorted([((1 - a) * a ** i, 'a', i) for i in range(400)] + [((1 - b) * b ** j, 'b', j) for j in range(520)], reverse=True)
found = []
for x, k, i in T:
    if x < F(1, 10 ** 150): break
    # sum of all terms smaller than x: tails a^{i'} and b^{j'} of the two geometric sums
    ia = min(m for m in range(420) if (1 - a) * a ** m < x or (k == 'a' and m == i + 1)); jb = min(m for m in range(540) if (1 - b) * b ** m < x or (k == 'b' and m == i + 1))
    r = a ** ia + b ** jb
    if r < x: found.append((k, i, float(r), float(x), float(1 - r / x)))
print("number of gaps of this kind with x > 1e-150:", len(found)); print("first ones (family, index, r, x, 1-r/x):")
for q in found[:6]: print("  ", q)
