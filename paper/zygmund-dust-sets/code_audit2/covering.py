# Curated by Paata Ivanisvili
# Optional remark on Section 1.4: complete covering of one cell of level 1 by holes.  (i) exact check of three explicit patterns;
# (ii) every union of cells [k/N,(k+1)/N) is dust with two scales of ratio 2 and hole sizes 1/2 (random sets S, checked from the definition);
from fractions import Fraction as F
import random
def covers(pat, Q, rho):                       # pat[j] = holes of level j+1 inside [0,1]
    iv = []; d = F(1)
    for j, H in enumerate(pat):
        if j: d /= Q
        cells = set()
        for p, q in H:
            c = p // d; assert q <= (c + 1) * d and 0 < q - p <= rho * d and c not in cells, (j, p, q); cells.add(c)
        iv += H
    x = F(0)
    for p, q in sorted(iv):
        if p > x: return False
        x = max(x, q)
    return x == 1
mir = lambda H: H + [(1 - q, 1 - p) for p, q in H]
f = F
print("ratio 2, rho = 1/2, two scales:  ", covers([[(f(1, 4), f(3, 4))], mir([(f(0), f(1, 4))])], 2, f(1, 2)))
print("ratio 2, rho = 1/3, three scales:", covers([[(f(1, 3), f(2, 3))], mir([(f(1, 12), f(1, 4))]), mir([(f(0), f(1, 12)), (f(1, 4), f(1, 3))])], 2, f(1, 3)))
print("ratio 3, rho = 1/2, three scales:", covers([[(f(1, 4), f(3, 4))], mir([(f(1, 18), f(2, 9))]), mir([(f(0), f(1, 18)), (f(2, 9), f(1, 4))])], 3, f(1, 2)))
rng = random.Random(3); ok = True
for _ in range(200):
    N = rng.randint(1, 40); S = {k for k in range(N) if rng.random() < rng.choice([.1, .5, .9])} or {0}; holes = []
    for k in range(N):
        if k not in S: a = f(k, N); d1 = f(1, N); holes += [(a + d1 / 4, a + 3 * d1 / 4), (a, a + d1 / 4), (a + 3 * d1 / 4, a + d1)]
    pts = [f(2 * i + 1, 16 * N) for i in range(8 * N)]; ok &= all((not any(p <= x < q for p, q in holes)) == (int(x * N) in S) for x in pts)
print("arbitrary unions of cells are dust with two scales:", ok)
