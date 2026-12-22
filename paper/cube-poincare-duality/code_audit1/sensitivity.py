# Curated by Paata Ivanisvili
"""Audit 1.  The checks are not vacuous: every single change of a matrix entry, and several changes of Table 1 / (V2),
destroy the identity (3.6)."""
import os, io, contextlib, importlib.util, itertools
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))


def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(mod)
    return mod


nz = load("normalisation")
cp = nz.cp
G = cp.G


def holds():
    """the polynomial check of cert_poly.py, which includes the condition exchangeable() of Step 1"""
    if not cp.exchangeable():
        return False
    if cp.left(cp.full, set()) != cp.right(cp.full, set()):
        return False
    cnt = {k: v for k, v in cp.full.items() if "A" not in k}
    if cp.left(cnt, {"A"}) != cp.right(cnt, {"A"}):
        return False
    cnt = {frozenset("BC"): cp.nAB}
    return cp.left(cnt, {"A", "D"}) == cp.right(cnt, {"A", "D"})


assert holds()
tested = undetected = 0
for b in G:
    for i in range(len(G[b])):
        for j in range(i, len(G[b])):
            old = G[b][i][j]
            G[b][i][j] = G[b][j][i] = old + Fr(1, 288)
            tested += 1
            if holds():
                undetected += 1
                print("   not detected:", b, i, j)
            G[b][i][j] = G[b][j][i] = old
print("changes of one matrix entry (with its mirror image): %d tested, %d not detected" % (tested, undetected))


def K(y, z):
    return sum(u * G[t[0]][i][j] * w for t in y if t in z for i, u in enumerate(y[t]) for j, w in enumerate(z[t]))


def X(A, B, C, D):
    w = lambda S: max(1, len(S))
    return 3 * w(A) * w(B) * w(C) * w(D) - len(A & B) * len(C & D) - len(A & C) * len(B & D) - len(A & D) * len(B & C)


def first_failure(yv, nmax=4):
    for n in range(1, nmax + 1):
        subs = [frozenset(c) for k in range(n + 1) for c in itertools.combinations(range(1, n + 1), k)]
        Y = {(A, B): yv(A, B) for A in subs for B in subs}
        for A in subs:
            for B in subs:
                for C in subs:
                    D = A ^ B ^ C
                    if A or B or C or D:
                        s = len(A) + len(B) + len(C) + len(D)
                        if (Fr(s, 4) + 4) * X(A, B, C, D) != K(Y[A, B], Y[C, D]) + K(Y[A, C], Y[B, D]) + K(Y[A, D], Y[B, C]):
                            return n
    return None


# the one entry that the polynomial check sees only through exchangeable(): tested on actual sets
old = G["3ooo"][1][1]
G["3ooo"][1][1] = old + Fr(1, 288)
print("change of the middle diagonal entry of G_3ooo, tested on sets: fails at n = %s" % first_failure(nz.yvec))
G["3ooo"][1][1] = old


def mutate(block, fun, only=None):
    def yv(A, B):
        y = nz.yvec(A, B)
        empty = not A or not B
        return {t: (fun(v, t, A, B) if t[0] == block and (only is None or only == empty) else v) for t, v in y.items()}
    return yv


big = lambda i, A, B: len(A) if i in A else len(B)                     # size of the set that DOES contain i
cases = {
    "none (control)": nz.yvec,
    "2oe: size of the set that contains i": mutate("2oe", lambda v, t, A, B: (1, big(t[1][0], A, B))),
    "2oo: size of the set that contains i": mutate("2oo", lambda v, t, A, B: (big(t[1][0], A, B) if v[0] else 0, v[1], v[2])),
    "1o: l(i)-r replaced by l(i)": mutate("1o", lambda v, t, A, B: (v[0], v[1], v[2] + v[1], v[3]), only=False),
    "1e: |U| replaced by |U|+1": mutate("1e", lambda v, t, A, B: (v[0], v[1], v[2] + 1)),
    "2ee: a+b replaced by a+b+1": mutate("2ee", lambda v, t, A, B: (v[0], v[1] + 1)),
    "0: ab-r replaced by ab": mutate("0", lambda v, t, A, B: (len(A) * len(B), 0), only=False),
    "3ooe: together/apart exchanged": mutate("3ooe", lambda v, t, A, B: (v[1], v[0])),
    "(V2) 1o: last entry 0": mutate("1o", lambda v, t, A, B: (v[0], 0, 0, 0), only=True),
}
for name, yv in cases.items():
    f = first_failure(yv)
    print("table change %-42s -> %s" % (name, "(3.6) holds for n <= 4" if f is None else "fails at n = %d" % f))
