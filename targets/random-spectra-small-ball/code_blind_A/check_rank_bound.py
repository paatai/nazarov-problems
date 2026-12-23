# Curated by Paata Ivanisvili
# Test of Lemma 4: beta(M) = min rank(Y)/|Y| > 1/2 implies R(M) <= 1/(2 beta(M) - 1).  Exact, all subsets Y.
import itertools, random
from fractions import Fraction
from check_torus import rank
random.seed(11)
def beta(M):
    return min(Fraction(rank([list(v) for v in Y]), len(Y)) for m in range(1, len(M) + 1) for Y in itertools.combinations(M, m))
def R(M):
    c = {}
    for v in M:
        for w in M:
            if v != w:
                r = tuple(a - b for a, b in zip(v, w)); c[r] = c.get(r, 0) + 1
    return max(c.values(), default=0)
n = sharp = 0; seen = {}
while n < 1500:
    t = random.choice([2, 3, 4]); k = random.randint(2, 7)
    M = set()
    base = tuple(random.randint(-1, 1) for _ in range(t))
    while len(M) < k:
        v = tuple(random.randint(-1, 2) for _ in range(t)); M.add(v)
        if any(base) and random.random() < .5 and len(M) < k: M.add(tuple(a + b for a, b in zip(v, base)))
    M = sorted(M)
    if (0,) * t in M: continue
    b = beta(M)
    if b <= Fraction(1, 2): continue
    n += 1; q = 1 / (2 * b - 1); assert R(M) <= q, (M, b, R(M)); sharp += R(M) == q
    seen[str(b)] = max(seen.get(str(b), 0), R(M))
e = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0)]; r = (0, 0, 0, 1)
M = e + [tuple(a + b for a, b in zip(v, r)) for v in e]
print("random sets with beta > 1/2:", n, " equality R = 1/(2 beta - 1):", sharp, "\nbeta -> largest R:", seen, "\nexample of Remark 1: beta", beta(M), "R", R(M))
