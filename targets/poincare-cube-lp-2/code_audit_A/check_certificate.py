# Curated by Paata Ivanisvili
"""Audit check of Lemma 3.1 and of the ten matrices in constructor_A.md, independent of code_A.

1. The matrices are read from the printed text of constructor_A.md.  Positive definiteness: exact LDL^T elimination (all pivots > 0).
   The leading minors printed in the text are recomputed.
2. The vectors phi_{beta,I}(A,B) are built from table (3.3) for explicit finite sets, and K(A,B;C,D) is computed as the sum over all index
   tuples I, i.e. from the definition; the reduction (3.6)-(3.7) of the text is not used.
3. Both sides of (3.5) are polynomials of total degree <= 5 in the seven region sizes when no set is empty (degree <= 4 in the three region
   sizes when exactly one set is empty): blocks with r index elements contribute degree r, and the entries of the vectors have degree
   2 | 2,1,1 | 2,1,1 | 1,0,0 | 0,1 | 0,1 | 0 | 0 | 0 | 0.  A polynomial of total degree <= d in m variables that vanishes at all points
   (1+k_1,...,1+k_m), k_i >= 0, k_1+...+k_m <= d, is zero.  So the check at these points proves (3.5).
4. In addition (3.5) is checked for all quadruples of subsets of {1,...,n} with empty symmetric difference, n <= 4 (this includes all
   degenerate positions).
usage: python3 check_certificate.py
"""
import itertools
import os
import re
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
TXT = open(os.path.join(HERE, "..", "constructor_A.md"), encoding="utf-8").read().replace("\u2212", "-")
part = TXT[TXT.index("The matrices:"):TXT.index("(rows separated by semicolons)")]
G = {}
for name, num, den, rows in re.findall(r"G_(\w+) = \((\d+)/(\d+)\)\[([^\]]*)\]", part):
    G[name] = [[Fr(int(num) * int(x), int(den)) for x in r.split(",")] for r in rows.split(";")]
G["3oee"] = [[Fr(re.search(r"G_3oee = (\d+/\d+)", part).group(1))]]
G["3eee"] = [[Fr(re.search(r"G_3eee = (\d+)", part).group(1))]]
assert sorted(G) == sorted(["0", "1e", "1o", "2oo", "2oe", "2ee", "3ooo", "3ooe", "3oee", "3eee"]), sorted(G)


def pivots(M):
    M = [r[:] for r in M]
    out = []
    for k in range(len(M)):
        d = M[k][k]
        out.append(d)
        for i in range(k + 1, len(M)):
            f = M[i][k] / d
            for j in range(k, len(M)):
                M[i][j] -= f * M[k][j]
    return out


printed = TXT[TXT.index("their leading principal minors are"):TXT.index("For sets with A+B = C+D let")]
for name, M in G.items():
    n = len(M)
    assert all(len(r) == n for r in M) and all(M[i][j] == M[j][i] for i in range(n) for j in range(n)), name
    pv = pivots(M)
    assert all(x > 0 for x in pv), name
    minors, prod = [], Fr(1)
    for x in pv:
        prod *= x
        minors.append(prod)
    m = re.search(r"G_" + name + r": ([^;.]*)", printed)
    if m:
        assert [Fr(x) for x in m.group(1).replace("\n", " ").split(",")] == minors, (name, minors, m.group(1))
        note = "minors as printed"
    else:
        note = "1x1"
    print("G_%-4s size %d symmetric, positive definite; %s" % (name, n, note))

L = 288
GI = {k: [[int(x * L) for x in r] for r in M] for k, M in G.items()}
assert all(GI[k][i][j] == G[k][i][j] * L for k in G for i in range(len(G[k])) for j in range(len(G[k])))


def phi(A, B):
    """all vectors of table (3.3) that are not identically 0 by definition"""
    A, B = frozenset(A), frozenset(B)
    r = {}
    if not A and not B:
        return r
    if not A or not B:
        S = sorted(A | B)
        r[("0",)] = (0, len(S))
        for i in S:
            r[("1o", i)] = (len(S), 0, 0, 1)
            for j in S:
                if j != i:
                    r[("2oo", i, j)] = (0, 0, 1)
        return r
    a, b = len(A), len(B)
    I, U = sorted(A & B), sorted(A ^ B)
    p, u = len(I), len(U)
    side = {i: ("A" if i in A else "B") for i in U}
    o = {i: (b if side[i] == "A" else a) for i in U}             # cardinality of the set that does not contain i
    r[("0",)] = (a * b - p, 0)
    for i in I:
        r[("1e", i)] = (a * b - 1, p - 1, u)
    for i in U:
        r[("1o", i)] = (a * b, p, o[i] - p, 0)
    for i in U:
        for j in U:
            if i != j:
                r[("2oo", i, j)] = (o[i], 0, 0) if side[i] == side[j] else (0, 1, 0)
        for j in I:
            r[("2oe", i, j)] = (1, o[i])
    for i in I:
        for j in I:
            if i != j:
                r[("2ee", i, j)] = (1, a + b)
    for i, j, k in itertools.combinations(U, 3):
        si, sj, sk = side[i], side[j], side[k]
        if si == sj == sk:
            continue
        r[("3ooo", i, j, k)] = (1, 0, 0) if sj == sk else ((0, 1, 0) if si == sk else (0, 0, 1))
    for i, j in itertools.combinations(U, 2):
        for k in I:
            r[("3ooe", i, j, k)] = (1, 0) if side[i] == side[j] else (0, 1)
    for i in U:
        for j, k in itertools.combinations(I, 2):
            r[("3oee", i, j, k)] = (1,)
    for t in itertools.combinations(I, 3):
        r[("3eee",) + t] = (1,)
    return r


def K(A, B, C, D):
    """288 K(A,B;C,D)"""
    x, y = phi(A, B), phi(C, D)
    tot = 0
    for key, v in x.items():
        w = y.get(key)
        if w is None:
            continue
        M = GI[key[0]]
        for i, vi in enumerate(v):
            if vi:
                tot += vi * sum(M[i][j] * w[j] for j in range(len(w)))
    return tot


def defect(A, B, C, D):
    """4*288 times (left side - right side) of (3.5)"""
    A, B, C, D = map(frozenset, (A, B, C, D))
    W = lambda S: max(1, len(S))
    s = len(A) + len(B) + len(C) + len(D)
    X = (3 * W(A) * W(B) * W(C) * W(D) - len(A & B) * len(C & D) - len(A & C) * len(B & D) - len(A & D) * len(B & C))
    return L * (s + 16) * X - 4 * (K(A, B, C, D) + K(A, C, B, D) + K(A, D, B, C))


REG = ["AB", "CD", "AC", "BD", "AD", "BC", "ABCD"]


def realize(n):
    S = {c: set() for c in "ABCD"}
    t = 0
    for reg, m in zip(REG, n):
        for _ in range(m):
            for c in reg:
                S[c].add(t)
            t += 1
    return S["A"], S["B"], S["C"], S["D"]


def simplex(m, d):
    if m == 0:
        yield ()
        return
    for k in range(d + 1):
        for r in simplex(m - 1, d - k):
            yield (k,) + r


cnt = 0
for k in simplex(7, 5):
    assert defect(*realize([1 + x for x in k])) == 0, k
    cnt += 1
print("(a) no empty set: (3.5) holds at %d points, a unisolvent set for degree <= 5 in 7 variables" % cnt)
cnt = 0
for k in simplex(3, 5):                                          # A empty: only CD, BD, BC
    kCD, kBD, kBC = (1 + x for x in k)
    assert defect(*realize([0, kCD, 0, kBD, 0, kBC, 0])) == 0, k
    cnt += 1
print("(b) one empty set: (3.5) holds at %d points, a unisolvent set for degree <= 5 in 3 variables" % cnt)
for sigma in range(1, 8):
    assert defect(*realize([0, 0, 0, 0, 0, sigma, 0])) == 0
print("(c) two empty sets: (3.5) holds for sigma = 1,...,7 (degree <= 3 in 1 variable)")
for n in range(1, 5):
    subs = [frozenset(j for j in range(n) if m >> j & 1) for m in range(1 << n)]
    cnt = 0
    for A in subs:
        for B in subs:
            for C in subs:
                D = A ^ B ^ C
                if A or B or C:
                    assert defect(A, B, C, D) == 0
                    cnt += 1
    print("brute force, n = %d: (3.5) holds for all %d quadruples" % (n, cnt))
print("ALL CHECKS PASSED")
