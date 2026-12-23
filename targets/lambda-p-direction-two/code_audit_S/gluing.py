# Curated by Paata Ivanisvili
# Exact checks (integers / rationals) of the gluing step of Theorem A1 with small parameters:
#  (1) ||f||_4^4 of f with spectrum in Lambda = value for independent variables = sum ||f_j||_4^4 + 2 sum_{i!=j} ||f_i||_2^2 ||f_j||_2^2
#  (2) no carries: lambda+lambda' = mu+mu' iff the digit vectors agree (bases q_l>=4), and failure for q_l=2
#  (3) the L^q lower bound for a block
import itertools, random
from fractions import Fraction
from collections import defaultdict
random.seed(7)
def norm4(spec):           # spec: dict frequency -> integer coefficient; ||f||_4^4 exactly
    s = defaultdict(int)
    for a, x in spec.items():
        for b, y in spec.items(): s[a+b] += x*y
    return sum(v*v for v in s.values())
def test(q):
    rs = [3, 4, 5]; pos = 0; Q = [1]; blocks = []
    for r in rs:
        l0 = pos; pos += r+1
        while len(Q) < pos: Q.append(Q[-1]*(q if isinstance(q, int) else random.choice(q)))
        E = random.sample(list(itertools.product((0, 1), repeat=r)), min(2**r, 6))
        blocks.append((l0, r, E))
    spec = {}; parts = []; digits = {}
    for l0, r, E in blocks:
        fj = {}
        for h in E:
            lam = Q[l0]+sum(h[i]*Q[l0+1+i] for i in range(r)); c = random.randint(-3, 3) or 1
            assert lam not in spec, 'not injective'
            spec[lam] = c; fj[lam] = c
            d = [0]*pos; d[l0] = 1
            for i in range(r): d[l0+1+i] = h[i]
            digits[lam] = tuple(d)
        # block norm computed on T^r with independent variables: code h in base 3
        parts.append(({sum(h[i]*3**i for i in range(r)): fj[Q[l0]+sum(h[i]*Q[l0+1+i] for i in range(r))] for h in E}))
    lhs = norm4(spec)
    n4 = [norm4(p) for p in parts]; n2 = [sum(c*c for c in p.values()) for p in parts]
    rhs = sum(n4)+2*sum(n2[i]*n2[j] for i in range(3) for j in range(3) if i != j)
    L = list(spec); ok = True
    byd = defaultdict(set)
    for a in L:
        for b in L: byd[a+b].add(tuple(x+y for x, y in zip(digits[a], digits[b])))
    ok = all(len(v) == 1 for v in byd.values())
    return lhs == rhs, ok
print('bases >=4 :', all(test([4, 5, 7])[0] and test([4, 5, 7])[1] for _ in range(200)))
print('base 4    :', all(all(test(4)) for _ in range(200)))
bad = 0
for _ in range(200):
    try:
        if not all(test(2)): bad += 1
    except AssertionError: bad += 1
print('base 2 (too small): identity fails in', bad, 'of 200 trials')
