# Curated by Paata Ivanisvili
"""Audit 1.  (3.6) for all quadruples of actual subsets of {1..n}, n <= 5, with the vectors typed from Table 1 (yvec), and
independence of the names of the elements (random relabelling with arbitrary integers), as claimed in Step 1."""
import os, io, contextlib, importlib.util, itertools, random
from fractions import Fraction as Fr
spec = importlib.util.spec_from_file_location("nz", os.path.join(os.path.dirname(os.path.abspath(__file__)), "normalisation.py"))
nz = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(nz)
G, yvec = nz.G, nz.yvec
L = 288 * 3
GI = {b: [[int(x * L) for x in r] for r in M] for b, M in G.items()}
assert all(Fr(GI[b][i][j], L) == G[b][i][j] for b in G for i in range(len(G[b])) for j in range(len(G[b])))

def K(y, z):
    s = 0
    for t, u in y.items():
        w = z.get(t)
        if w is not None:
            M = GI[t[0]]
            s += sum(u[i] * M[i][j] * w[j] for i in range(len(u)) for j in range(len(w)) if u[i] and w[j])
    return s

def X(A, B, C, D):
    w = lambda S: max(1, len(S))
    return 3 * w(A) * w(B) * w(C) * w(D) - len(A & B) * len(C & D) - len(A & C) * len(B & D) - len(A & D) * len(B & C)

for n in range(1, 6):
    subs = [frozenset(c) for k in range(n + 1) for c in itertools.combinations(range(1, n + 1), k)]
    Y = {(A, B): yvec(A, B) for A in subs for B in subs}
    cnt = 0
    for A in subs:
        for B in subs:
            for C in subs:
                D = A ^ B ^ C
                if A or B or C or D:
                    s = len(A) + len(B) + len(C) + len(D)
                    assert (s + 16) * X(A, B, C, D) * (L // 4) == K(Y[A, B], Y[C, D]) + K(Y[A, C], Y[B, D]) + K(Y[A, D], Y[B, C])
                    cnt += 1
    print("n=%d: (3.6) holds for all %d quadruples" % (n, cnt), flush=True)
random.seed(3)
for _ in range(3000):
    N = random.randint(1, 9)
    names = random.sample(range(-50, 51), N)
    reg = [random.choice(("AB", "CD", "AC", "BD", "AD", "BC", "ABCD")) for _ in range(N)]
    A, B, C, D = (frozenset(x for x, r in zip(names, reg) if c in r) for c in "ABCD")
    s = len(A) + len(B) + len(C) + len(D)
    assert (s + 16) * X(A, B, C, D) * (L // 4) == K(yvec(A, B), yvec(C, D)) + K(yvec(A, C), yvec(B, D)) + K(yvec(A, D), yvec(B, C))
print("(3.6) holds for 3000 random quadruples with up to 9 elements and arbitrary integer names")
