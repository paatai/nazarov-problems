# Curated by Paata Ivanisvili
"""Hostile audit A3: T1_b = l T0 (Lemma 3) with three blocks, exact rational arithmetic. All blocks tilted in all directions, places permuted.
T in P_a, component in P_b. The first-order coefficient T1_b is taken as the exact limit (T_b(F)-T_b(-F))/(2F) for two values of F (Richardson); the error must be O(F^2)."""
import random
from fractions import Fraction as Q
random.seed(21)
def det(M):
    M = [r[:] for r in M]; n = len(M); s = Q(1)
    for i in range(n):
        p = next((k for k in range(i, n) if M[k][i] != 0), None)
        if p is None: return Q(0)
        if p != i: M[i], M[p] = M[p], M[i]; s = -s
        s *= M[i][i]
        for k in range(i+1, n):
            f = M[k][i]/M[i][i]
            if f: M[k] = [x-f*y for x, y in zip(M[k], M[i])]
    return s
def star(R): d = len(R)+1; return [(-1)**i*det([r[:i]+r[i+1:] for r in R]) for i in range(d)]
def solve(A, B):   # A X = B, B matrix
    n = len(A); M = [a[:]+b[:] for a, b in zip(A, B)]
    for i in range(n):
        p = next(k for k in range(i, n) if M[k][i] != 0); M[i], M[p] = M[p], M[i]; v = M[i][i]; M[i] = [x/v for x in M[i]]
        for k in range(n):
            if k != i and M[k][i]: f = M[k][i]; M[k] = [x-f*y for x, y in zip(M[k], M[i])]
    return [r[n:] for r in M]
rnd = lambda: Q(random.randint(-9, 9))
def test(m, a, b, reps=6):
    d = sum(m); off = [sum(m[:i]) for i in range(len(m)+1)]; blk = lambda c: range(off[c], off[c+1]); e1 = e2 = z = 0.
    done = 0
    while done < reps:
        normals = [c for c in range(len(m)) for _ in range(m[c]-(c == a))]; fam, ell, order = [], [], []
        try:
            for e in normals:
                rows = []
                for c in range(len(m)):
                    k = m[c]-(c == e); U = [[rnd() if i in blk(c) else Q(0) for i in range(d)] for _ in range(k)]; T = [[Q(0) if i in blk(c) else rnd() for i in range(d)] for _ in range(k)]; rows += list(zip(U, T))
                    if c == a and e == b: X = solve([[u[i] for i in blk(a)] for u in U], [[t[i] for i in blk(b)] for t in T]); ell.append(X)   # rows: images of the basis vectors of P_a (l^T)
                random.shuffle(rows); fam.append(rows)
            order = list(range(d-1)); random.shuffle(order)
            def Tof(F): return star([star([[x+F*y for x, y in zip(u, t)] for u, t in fam[i]]) for i in order])
            T0 = Tof(Q(0)); n0 = [star([u for u, t in rows]) for rows in fam]; nb = [[n[i] for i in blk(b)] for n, e in zip(n0, normals) if e == b]; t0 = [T0[i] for i in blk(a)]
            if all(x == 0 for x in t0): continue
            # l T0: n_i . (l T0) = n_i . (l^(i) T0)
            rhs = [[sum(nb[i][q]*sum(ell[i][p][q]*t0[p] for p in range(m[a])) for q in range(m[b]))] for i in range(m[b])]; w = [r[0] for r in solve(nb, rhs)]
        except StopIteration: continue
        z = max(z, max((abs(T0[i]) for c in range(len(m)) if c != a for i in blk(c)), default=0))
        size = max(abs(x) for x in w+t0)
        for F, slot in ((Q(1, 10**6), 0), (Q(1, 10**7), 1)):
            p, q = Tof(F), Tof(-F); err = float(max(abs((p[i]-q[i])/(2*F)-w[j]) for j, i in enumerate(blk(b)))/size)
            if slot == 0: e1 = max(e1, err)
            else: e2 = max(e2, err)
        done += 1
    return e1, e2, float(z)
for m in ((2, 2, 1), (2, 1, 2), (2, 2, 2), (3, 2, 1), (1, 2, 3)):
    r = [(a, b)+test(m, a, b) for a in range(3) for b in range(3) if a != b]
    print(m, 'T0 outside P_a: %g' % max(x[4] for x in r), '| largest error F=1e-6: %.1e, F=1e-7: %.1e' % (max(x[2] for x in r), max(x[3] for x in r)))
