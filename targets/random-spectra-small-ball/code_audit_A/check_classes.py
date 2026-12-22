# Curated by Paata Ivanisvili
# Hostile audit, remark for the author (Section 8 of audit_hostile_A.md): let M in C_beta and let D be a subspace of rank r.
# Classes of M modulo D: every class has at most (r+1)/beta elements, and the classes with at least 2/beta elements
# contain together at most 2r/beta elements. Tested on random sets M, with the exact hereditary rank constant beta.
import itertools, random
from fractions import Fraction
import sympy as sp
random.seed(8)


def rank(rows):
    return sp.Matrix(rows).rank() if rows else 0


def hered_beta(M):
    b = Fraction(1)
    for r in range(1, len(M) + 1):
        for Y in itertools.combinations(M, r):
            b = min(b, Fraction(rank([list(v) for v in Y]), r))
    return b


viol = tested = 0
for trial in range(200):
    t = random.randint(2, 4)
    s = random.randint(3, 8)
    M = set()
    while len(M) < s:
        v = tuple(random.randint(-1, 2) for _ in range(t))
        if any(v):
            M.add(v)
    M = sorted(M)
    beta = hered_beta(M)
    r = random.randint(1, t - 1)
    D = [[random.randint(-1, 1) for _ in range(t)] for _ in range(r)]
    r = rank(D)
    if r == 0:
        continue
    # classes: v ~ u iff v - u in span_Q(D)
    classes = []
    for v in M:
        for C in classes:
            if rank(D + [[a - b for a, b in zip(v, C[0])]]) == r:
                C.append(v)
                break
        else:
            classes.append([v])
    tested += 1
    big = sum(len(C) for C in classes if len(C) >= 2 / beta)
    if max(map(len, classes)) > (r + 1) / beta or big > 2 * r / beta:
        viol += 1
print(f'{tested} random pairs (M, D): violations of |C| <= (r+1)/beta or of "large classes contain <= 2r/beta elements": {viol}')
