# Curated by Paata Ivanisvili
# Hostile audit A of N132: brute-force test of special case (e) of Theorem 1 (levels c(lambda), exempted dyadic scales, constant 4R),
# and of Remark (iii) (separation <=> no relation a_1+..+a_s = b_1+..+b_s) and Remark (v) (graphs without 4-cycles: M(k) <= 1 for k < 0).
import itertools, random
from collections import Counter
from fractions import Fraction
random.seed(3)
def R(S):
    c = Counter(a - b for a in S for b in S if a != b); return max(c.values()) if c else 0
def b2(size, L):
    S = []
    for _ in range(3000):
        if len(S) == size: break
        x = random.randrange(-L, L)
        if x not in S and R(S + [x]) <= 1: S.append(x)
    return S
print("Curated by Paata Ivanisvili")
worst = Fraction(0); levels = Counter(); bad = 0; nontrivial = 0
for trial in range(400):
    A = b2(random.randrange(8, 18), 400)
    ts = [random.choice([-1, 1]) * random.choice([1, 2, 5, 9, 17, 40, 77, 150]) for _ in range(random.randrange(1, 4))]
    L2 = list(A); L1 = [a + ts[i % len(ts)] for i, a in enumerate(A)] + b2(3, 500)
    L1 = [a for a in dict.fromkeys(L1) if a not in L2]
    r = max(1, R(L1), R(L2)); M = Counter(a - b for a in L1 for b in L2)
    dy = lambda k: abs(k).bit_length() - 1
    big = {dy(k) for k, v in M.items() if v > r}
    S = set(random.sample(sorted(big), random.randrange(0, len(big) + 1))) if big else set()
    s1, s2 = set(L1), set(L2)
    def ess(x, y):
        for a, b in ((x, y), (y, x)):
            if a in s1 and b in s2 and M[a - b] > r and dy(a - b) not in S: return True
        return False
    lam = sorted(s1 | s2); c = {}
    for i, x in enumerate(lam):
        c[x] = 1 + max([c[y] for y in lam[:i] if ess(y, x)], default=0)
    J = max(c.values()); levels[J] += 1; nontrivial += J > 1
    cnt = Counter((c[x], c[y], y - x) for x in lam for y in lam if y < x and c[x] <= c[y])
    for (i, j, k), v in cnt.items():
        if dy(k) not in S:
            worst = max(worst, Fraction(v, r)); bad += v > 4 * r
print("(e): number of levels", dict(levels), " violations of '<= 4R':", bad, " largest multiplicity / R at non-exempt k < 0:", worst)
# Remark (iii)
bad = 0
for _ in range(400):
    A = random.sample(range(-12, 13), random.randrange(1, 4)); B = [b for b in random.sample(range(-12, 13), 3) if b not in A]
    if not B: continue
    sep = max(A) < min(B) or max(B) < min(A)
    # a relation exists iff the convex hulls of A and B meet (rational weights); search for s <= 24 (common denominators of small integers)
    rel = False
    SA, SB = {0}, {0}
    for s in range(1, 25):
        SA = {x + a for x in SA for a in A}; SB = {x + b for x in SB for b in B}
        if SA & SB: rel = True; break
    bad += (rel == sep)
print("(iii): disagreements between 'separated' and 'no relation of length <= 24':", bad)
# Remark (v): incidence graphs of projective planes of order 2 and 3, r_v = 10^v in random order
def plane(q):
    pts = [p for p in itertools.product(range(q), repeat=3) if any(p) and p[next(i for i in range(3) if p[i])] == 1]
    return len(pts), [(i, len(pts) + j) for i, p in enumerate(pts) for j, l in enumerate(pts) if sum(x * y for x, y in zip(p, l)) % q == 0]
for q in (2, 3, 5):
    n, E = plane(q); perm = list(range(2 * n)); random.shuffle(perm); r = [10 ** (perm[v] + 1) for v in range(2 * n)]
    L2 = r; L1 = [r[u] + r[v] for u, v in E]; M = Counter(a - b for a in L1 for b in L2)
    print("(v): q = %d: R(L1) = %d R(L2) = %d disjoint %s  max M(k), k<0: %d  max M(k), k>0: %d = q+1" % (q, R(L1), R(L2), not set(L1) & set(L2),
          max(v for k, v in M.items() if k < 0), max(v for k, v in M.items() if k > 0)))
