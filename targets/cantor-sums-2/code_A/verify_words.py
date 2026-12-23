# Curated by Paata Ivanisvili
"""Exact verification of the certificate for Theorem 1 of constructor_A.md (a = 1413/5000, b = 751/2000).

Only integers and rational numbers (fractions.Fraction) are used.  usage: python3 verify_words.py certificate.txt.xz

Coordinates (s,x), x = (t+s)/(1+s), i.e. t = x(1+s)-s.  Grid: S_0 < ... < S_NU (multiples of 10^-6), X_j = 0.34 + 0.32 j/NX.
Cells Q_ij = [S_i,S_{i+1}] x [X_j,X_{j+1}].  L = union of all cells except the "deleted" ones listed in the file.

The four moves, in the coordinates (s,t):
  0: (s/a, t/a)     1: (s/a, (t-1+a)/a)     2: (b s, t)     3: (b s, t+(1-b)s).
For each block of BL x BL cells the file contains a tree in prefix notation:
  q  : the box is divided into four parts, in the order (lower s, lower x), (lower s, upper x), (upper s, lower x), (upper s, upper x);
       a box of several cells is divided along the grid, a box inside one cell at the arithmetic means;
  w + digits : a nonempty word, first move first;     d : all cells of the box are deleted.
VERIFIED for every box B with a word: the word maps B into a rectangular block of cells of L.  The boxes are closed and
cover all cells of L.  (A word acts as an affine map of (s,t); boxes are trapezoids with vertical sides in the (s,t) plane,
and blocks of cells are convex there, so it is enough to check the four corners.)
"""
import lzma
import sys
from bisect import bisect_left, bisect_right
from fractions import Fraction as Fr

a, b = Fr(1413, 5000), Fr(751, 2000)
SC = 10 ** 6
fn = sys.argv[1]
fh = lzma.open(fn, "rt") if fn.endswith(".xz") else open(fn)
NU, NX, BL = map(int, fh.readline().split())
S = list(map(int, fh.readline().split()))
assert len(S) == NU + 1 and all(S[i] < S[i + 1] for i in range(NU)) and NU % BL == 0 and NX % BL == 0
assert BL & (BL - 1) == 0
nd = int(fh.readline())
live = [[1] * NX for _ in range(NU)]
for _ in range(nd):
    i, j = map(int, fh.readline().split())
    assert live[i][j] == 1
    live[i][j] = 0
pre = []
for row in live:
    p = [0]
    for v in row:
        p.append(p[-1] + v)
    pre.append(p)
XD = Fr(NX) / Fr(32, 100)                       # x = 0.34 + j/XD
X0 = Fr(34, 100)


def Xg(j):
    return X0 + j / XD


def ceil(q):
    return -((-q.numerator) // q.denominator)


def floor(q):
    return q.numerator // q.denominator


cache = {}


def wordmap(w):
    m = cache.get(w)
    if m is None:
        c, al, be, de = Fr(1), Fr(1), Fr(0), Fr(0)          # (s,t) -> (c s, al t + be s + de)
        for ch in w:
            if ch == "0":
                c, al, be, de = c / a, al / a, be / a, de / a
            elif ch == "1":
                c, al, be, de = c / a, al / a, be / a, (de - 1 + a) / a
            elif ch == "2":
                c = c * b
            else:
                be, c = be + c * (1 - b), c * b
        m = cache[w] = (c, al, be, de)
    return m


stat = {"words": 0, "maxlen": 0, "maxsplit": 0}


def check(s1, s2, x1, x2, w):
    assert w, "empty word"
    c, al, be, de = wordmap(w)
    xs = []
    for s in (s1, s2):
        for x in (x1, x2):
            t = x * (1 + s) - s
            sp, tp = c * s, al * t + be * s + de
            xs.append((tp + sp) / (1 + sp))
    lo, hi, u1, u2 = min(xs), max(xs), c * s1 * SC, c * s2 * SC
    i1 = bisect_right(S, floor(u1)) - 1                      # S[i1] <= u1
    i2 = bisect_left(S, ceil(u2))                            # u2 <= S[i2]
    j1 = floor((lo - X0) * XD)                               # Xg(j1) <= lo
    j2 = ceil((hi - X0) * XD)                                # hi <= Xg(j2)
    assert 0 <= i1 < i2 <= NU and 0 <= j1 < j2 <= NX, "image outside of the grid"
    assert S[i1] <= u1 and u2 <= S[i2] and Xg(j1) <= lo and hi <= Xg(j2)
    for i in range(i1, i2):
        assert pre[i][j2] - pre[i][j1] == j2 - j1, "image meets a deleted cell"
    stat["words"] += 1
    stat["maxlen"] = max(stat["maxlen"], len(w))


def tree(i1, i2, j1, j2, st, k):                             # box made of cells; returns the new position
    ch = st[k]
    if ch == "d":
        assert all(pre[i][j2] == pre[i][j1] for i in range(i1, i2)), "live cell marked as deleted"
        return k + 1
    if ch == "w":
        e = k + 1
        while e < len(st) and st[e] in "0123":
            e += 1
        check(Fr(S[i1], SC), Fr(S[i2], SC), Xg(j1), Xg(j2), st[k + 1:e])
        return e
    assert ch == "q"
    if i2 - i1 > 1:
        im, jm, k = (i1 + i2) // 2, (j1 + j2) // 2, k + 1
        for r in ((i1, im, j1, jm), (i1, im, jm, j2), (im, i2, j1, jm), (im, i2, jm, j2)):
            k = tree(*r, st, k)
        return k
    return sub(Fr(S[i1], SC), Fr(S[i2], SC), Xg(j1), Xg(j2), st, k, 0)


def sub(s1, s2, x1, x2, st, k, depth):
    stat["maxsplit"] = max(stat["maxsplit"], depth)
    ch = st[k]
    if ch == "w":
        e = k + 1
        while e < len(st) and st[e] in "0123":
            e += 1
        check(s1, s2, x1, x2, st[k + 1:e])
        return e
    assert ch == "q"
    sm, xm, k = (s1 + s2) / 2, (x1 + x2) / 2, k + 1
    for r in ((s1, sm, x1, xm), (s1, sm, xm, x2), (sm, s2, x1, xm), (sm, s2, xm, x2)):
        k = sub(*r, st, k, depth + 1)
    return k


for bi in range(NU // BL):
    for bj in range(NX // BL):
        st = fh.readline().strip()
        assert tree(bi * BL, (bi + 1) * BL, bj * BL, (bj + 1) * BL, st, 0) == len(st)
assert fh.readline() == ""
print("Curated by Paata Ivanisvili")
print("Output of verify_words.py (exact rational arithmetic)")
print("grid %d x %d, s from %s to %s, x from %s to %s; deleted cells: %d (%.4f %%)" % (
    NU, NX, Fr(S[0], SC), Fr(S[NU], SC), Xg(0), Xg(NX), nd, 100.0 * nd / (NU * NX)))
print("every cell of L is covered by closed boxes, each mapped into L by a nonempty word")
print("boxes with words: %d, longest word: %d, subdivision inside a cell: at most %d times" % (stat["words"], stat["maxlen"], stat["maxsplit"]))
assert all(pre[i][NX] > 0 for i in range(NU))
print("every row of cells contains a cell of L; smallest number of cells of L in a row: %d of %d" % (min(p[NX] for p in pre), NX))
assert Fr(S[NU], S[0]) > max(1 / a, 1 / b)
print("S_NU/S_0 = %.6f > max(1/a,1/b) = %.6f" % (S[NU] / S[0], float(max(1 / a, 1 / b))))
rows = [i for i in range(NU) if S[i] <= SC <= S[i + 1]]
assert rows and all(pre[i][NX] == NX for i in rows)
print("the row(s) containing s = 1 (rows %s) are complete: L contains {1} x [%s, %s]" % (rows, Xg(0), Xg(NX)))
assert a > Fr(1, 4) and b > Fr(1, 4) and a * b / ((1 - 2 * a) * (1 - 2 * b)) < 1
print("a > 1/4, b > 1/4, tau(a) tau(b) = %s = %.6f < 1" % (a * b / ((1 - 2 * a) * (1 - 2 * b)), float(a * b / ((1 - 2 * a) * (1 - 2 * b)))))
print("ALL CHECKS PASSED")
