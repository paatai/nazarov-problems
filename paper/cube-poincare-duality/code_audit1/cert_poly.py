# Curated by Paata Ivanisvili
"""Audit 1.  Lemma 3.3 as an identity of polynomials in the seven region counts.

Written from the printed text only (Table 1, (V1)-(V3), the ten matrices, (3.3), (3.5), (3.6)).
Nothing is sampled: the indices I are grouped by the regions of their entries, the group sizes are
polynomials, and the difference of the two sides is expanded in Q[n_AB, ..., n_4].
"""
import os, re, sys, itertools
from fractions import Fraction as Fr
from sympy import ring, QQ

HERE = os.path.dirname(os.path.abspath(__file__))
TEX = sys.argv[1] if __name__ == "__main__" and len(sys.argv) > 1 else os.path.join(HERE, "..", "main.tex")
tex = open(TEX).read()

# ---------- the matrices are read from the displayed formula, not from the appendix ----------
disp = tex.split("\\noindent The matrices are", 1)[1].split("\\end{gather*}", 1)[0]
G = {}
for m in re.finditer(r"G_\{\\bl\{?([0-9a-z]+)\}?\}=(?:\\frac\{?(\d+)\}?\{?(\d+)\}?)?\s*(?:\\begin\{pmatrix\}(.*?)\\end\{pmatrix\})?(1 \.)?", disp, re.S):
    name, num, den, body, one = m.groups()
    if one:
        G[name] = [[Fr(1)]]
    elif body is None:
        G[name] = [[Fr(int(num), int(den))]]
    else:
        G[name] = [[Fr(int(x) * int(num), int(den)) for x in row.split("&")] for row in body.split("\\\\")]
names = ["0", "1e", "1o", "2oo", "2oe", "2ee", "3ooo", "3ooe", "3oee", "3eee"]
assert sorted(G) == sorted(names), sorted(G)
size = {"0": 2, "1e": 3, "1o": 4, "2oo": 3, "2oe": 2, "2ee": 2, "3ooo": 3, "3ooe": 2, "3oee": 1, "3eee": 1}
for b in names:
    M = G[b]
    assert len(M) == size[b] and all(len(r) == size[b] for r in M)
    assert all(M[i][j] == M[j][i] for i in range(size[b]) for j in range(size[b])), b


def exchangeable():
    """Step 1 of Lemma 3.3: the indices of the block 3ooo may be counted as sets only because of these equalities."""
    M = G["3ooo"]
    return len({M[i][i] for i in range(3)}) == 1 and len({M[i][j] for i in range(3) for j in range(3) if i != j}) == 1


assert exchangeable()


def det(M):
    n = len(M)
    if n == 0:
        return Fr(1)
    return sum((-1) ** j * M[0][j] * det([r[:j] + r[j + 1:] for r in M[1:]]) for j in range(n))


print("leading principal minors of d*G (exact, cofactor expansion) and all principal minors > 0:")
dd = {"0": 48, "1e": 48, "1o": 288, "2oo": 288, "2oe": 3, "2ee": 6, "3ooo": 72, "3ooe": 8, "3oee": 3, "3eee": 1}
for b in names:
    k = size[b]
    lead = [det([[x * dd[b] for x in r[:i]] for r in G[b][:i]]) for i in range(1, k + 1)]
    allm = [det([[G[b][i][j] for j in S] for i in S]) for r in range(1, k + 1) for S in itertools.combinations(range(k), r)]
    assert min(allm) > 0
    piv = [lead[0] / dd[b]] + [lead[i] / (dd[b] * lead[i - 1]) for i in range(1, k)]
    print("  %-5s d=%-4d minors %s   pivots %s" % (b, dd[b], [str(x) for x in lead], [str(x) for x in piv]))

R, nAB, nCD, nAC, nBD, nAD, nBC, n4 = ring("nAB,nCD,nAC,nBD,nAD,nBC,n4", QQ)
q = lambda fr: QQ(fr.numerator, fr.denominator)


def form(y, M, z):
    return sum((y[i] * z[j] * q(M[i][j]) for i in range(len(M)) for j in range(len(M))), R(0))


def card(present, cnt):
    """|S| for the four sets: cnt maps a region (frozenset of letters) to its (polynomial) size."""
    return {L: sum((c for reg, c in cnt.items() if L in reg), R(0)) for L in "ABCD"}


def inter(cnt, P, Q_):
    return sum((c for reg, c in cnt.items() if P in reg and Q_ in reg), R(0))


def K(P, Q_, S, T, cnt, empty):
    """K(P,Q;S,T) as a polynomial; `empty` = set of letters whose sets are empty."""
    size_ = card(None, cnt)
    if {P, Q_} <= empty or {S, T} <= empty:
        return R(0)
    full = frozenset("ABCD")
    odd = [frozenset(x) for x in ((P, S), (P, T), (Q_, S), (Q_, T))]
    n = lambda reg: cnt.get(reg, R(0))
    pairs = ((P, Q_), (S, T))

    # --- the entries of y for one pair ---
    def info(pair):
        X, Y = pair
        a, b = size_[X], size_[Y]
        r = inter(cnt, X, Y)
        U = sum((c for reg, c in cnt.items() if (X in reg) != (Y in reg)), R(0))
        one_empty = (X in empty) or (Y in empty)
        side = {reg: (X in reg) for reg in odd}               # True: element lies in the first set
        ell = {reg: (b if side[reg] else a) for reg in odd}
        return dict(a=a, b=b, r=r, U=U, e=one_empty, side=side, ell=ell, sig=a + b)

    I1, I2 = info(pairs[0]), info(pairs[1])
    zero, one = R(0), R(1)

    def y0(i):
        return (zero, i["sig"]) if i["e"] else (i["a"] * i["b"] - i["r"], zero)

    def y1e(i):
        return None if i["e"] else (i["a"] * i["b"] - 1, i["r"] - 1, i["U"])

    def y1o(i, reg):
        return (i["sig"], zero, zero, one) if i["e"] else (i["a"] * i["b"], i["r"], i["ell"][reg] - i["r"], zero)

    def y2oo(i, s, t):
        if i["e"]:
            return (zero, zero, one)
        return (i["ell"][s], zero, zero) if i["side"][s] == i["side"][t] else (zero, one, zero)

    def y2oe(i, s):
        return None if i["e"] else (one, i["ell"][s])

    def y2ee(i):
        return None if i["e"] else (one, i["a"] + i["b"])

    def y3ooo(i, trip):
        if i["e"]:
            return None
        s = [i["side"][x] for x in trip]
        if len(set(s)) == 1:
            return None
        nu = [k for k in range(3) if s.count(s[k]) == 1]
        assert len(nu) == 1
        return tuple(one if k == nu[0] else zero for k in range(3))

    def y3ooe(i, s, t):
        if i["e"]:
            return None
        return (one, zero) if i["side"][s] == i["side"][t] else (zero, one)

    def y3c(i):
        return None if i["e"] else (one,)

    tot = form(y0(I1), G["0"], y0(I2))
    c4 = n(full)

    def add(num, u, M, v):
        nonlocal tot
        if u is not None and v is not None:
            tot += num * form(u, M, v)

    half, sixth = QQ(1, 2), QQ(1, 6)
    add(c4, y1e(I1), G["1e"], y1e(I2))
    for s in odd:
        add(n(s), y1o(I1, s), G["1o"], y1o(I2, s))
        add(n(s) * c4, y2oe(I1, s), G["2oe"], y2oe(I2, s))
        add(n(s) * c4 * (c4 - 1) * half, y3c(I1), G["3oee"], y3c(I2))
        for t in odd:                                         # ordered pairs (i,j), i != j
            num = n(s) * (n(t) - (1 if s == t else 0))
            add(num, y2oo(I1, s, t), G["2oo"], y2oo(I2, s, t))
    for s, t in itertools.combinations_with_replacement(odd, 2):   # unordered pairs
        num = n(s) * (n(s) - 1) * half if s == t else n(s) * n(t)
        add(num * c4, y3ooe(I1, s, t), G["3ooe"], y3ooe(I2, s, t))
    add(c4 * (c4 - 1), y2ee(I1), G["2ee"], y2ee(I2))
    add(c4 * (c4 - 1) * (c4 - 2) * sixth, y3c(I1), G["3eee"], y3c(I2))
    for trip in itertools.combinations_with_replacement(odd, 3):   # unordered triples
        num = R(1)
        for s in set(trip):
            k = trip.count(s)
            num *= {1: n(s), 2: n(s) * (n(s) - 1) * half, 3: n(s) * (n(s) - 1) * (n(s) - 2) * sixth}[k]
        add(num, y3ooo(I1, trip), G["3ooo"], y3ooo(I2, trip))
    return tot


def left(cnt, empty):
    c = card(None, cnt)
    w = {L: (R(1) if L in empty else c[L]) for L in "ABCD"}
    s = sum(c.values(), R(0))
    X = 3 * w["A"] * w["B"] * w["C"] * w["D"]
    for (P, Q_), (S, T) in ((("A", "B"), ("C", "D")), (("A", "C"), ("B", "D")), (("A", "D"), ("B", "C"))):
        X -= inter(cnt, P, Q_) * inter(cnt, S, T)
    return (s * QQ(1, 4) + 4) * X


def right(cnt, empty):
    return K("A", "B", "C", "D", cnt, empty) + K("A", "C", "B", "D", cnt, empty) + K("A", "D", "B", "C", cnt, empty)


deg = lambda p: max((sum(m) for m in p.keys()), default=-1)
F_ = frozenset
full = {F_("AB"): nAB, F_("CD"): nCD, F_("AC"): nAC, F_("BD"): nBD, F_("AD"): nAD, F_("BC"): nBC, F_("ABCD"): n4}
L0, R0 = left(full, set()), right(full, set())
print("no empty set       : degrees", deg(L0), deg(R0), " terms", len(L0), len(R0), " difference =", L0 - R0)
assert L0 - R0 == 0 and deg(L0) == 5
for K1 in (K("A", "B", "C", "D", full, set()),):
    print("   degree of the single term K(A,B;C,D):", deg(K1))

for E in "ABCD":
    cnt = {k: v for k, v in full.items() if E not in k}
    l, r = left(cnt, {E}), right(cnt, {E})
    print("only %s empty       : degrees" % E, deg(l), deg(r), " terms", len(l), len(r), " difference =", l - r)
    assert l - r == 0

for E in itertools.combinations("ABCD", 2):
    rest = [c for c in "ABCD" if c not in E]
    cnt = {F_(rest): nAB}
    l, r = left(cnt, set(E)), right(cnt, set(E))
    print("%s and %s empty      : left =" % E, l, " right =", r)
    assert l - r == 0
print("ALL POLYNOMIAL IDENTITIES HOLD")
