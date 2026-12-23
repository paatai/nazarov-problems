# Curated by Paata Ivanisvili
"""Hostile audit A, targets/cantor-sums-2: third verification of Proposition 3 of constructor_A.md.

Input: ONLY the numbers S_i and the list of deleted cells of code_A/certificate.txt.xz.  The words of the certificate are not read, and no code
of code_A is used.  Differences from both programs of code_A:
* no moves and no words: a pair of pieces is given by its digits.  The piece of C_a with digits w_0..w_{m-1} is u + a^m C_a, u = (1-a) sum w_i a^i,
  the piece of C_b with digits e_0..e_{n-1} is v + b^n C_b, v = (1-b) sum e_i b^i.  C_a meets s C_b + t as soon as
  u + a^m C_a meets s (v + b^n C_b) + t, that is, C_a meets s' C_b + t' with
        s' = s b^n / a^m,    t' = (t + s v - u) / a^m .                                   (closed form, computed from the digits)
* own search (floating point, only to find candidates); every candidate is then checked in exact rational arithmetic by the closed form,
  at the four corners of the box (the map (s,t) -> (s',t') is affine and boxes are convex in the (s,t) plane).
* the cover of the cells is produced and controlled by this program (recursive quartering; a box that cannot be handled is reported).
usage: python3 third_verifier.py certificate.txt.xz [an ad bn bd]     (other pair: negative control)
"""
import lzma, sys
from bisect import bisect_left, bisect_right
from fractions import Fraction as F

fh = lzma.open(sys.argv[1], "rt")
NU, NX, _ = map(int, fh.readline().split())
S = list(map(int, fh.readline().split())); assert len(S) == NU + 1 and all(x < y for x, y in zip(S, S[1:]))
dele = set()
for _ in range(int(fh.readline())):
    i, j = map(int, fh.readline().split()); assert 0 <= i < NU and 0 <= j < NX; dele.add((i, j))
fh.close()                                    # the rest of the file (the words) is not used
A, B = (F(1413, 5000), F(751, 2000)) if len(sys.argv) < 6 else (F(int(sys.argv[2]), int(sys.argv[3])), F(int(sys.argv[4]), int(sys.argv[5])))
af, bf = float(A), float(B)
SE = [F(x, 10 ** 6) for x in S]; XE = [F(34, 100) + F(32, 100) * F(j, NX) for j in range(NX + 1)]
Sf, Xf = [float(x) for x in SE], [float(x) for x in XE]
bad = [[0] * (NX + 1) for _ in range(NU)]     # number of deleted cells to the left
for i in range(NU):
    c = 0
    for j in range(NX):
        c += (i, j) in dele; bad[i][j + 1] = c

def block_ok(i1, i2, j1, j2):
    return 0 <= i1 < i2 <= NU and 0 <= j1 < j2 <= NX and all(bad[i][j2] == bad[i][j1] for i in range(i1, i2))

stat = dict(boxes=0, maxm=0, maxn=0, depth=0, nodes=0, rejected=0)

def exact(box, m, w, n, e):
    """exact check by the closed form"""
    s1, s2, x1, x2 = box
    u = (1 - A) * sum(A ** i for i in range(m) if w >> i & 1); v = (1 - B) * sum(B ** i for i in range(n) if e >> i & 1)
    am, bn = A ** m, B ** n; xs = []
    for s in (s1, s2):
        for x in (x1, x2):
            t = x * (1 + s) - s; ss = s * bn / am; tt = (t + s * v - u) / am; xs.append((tt + ss) / (1 + ss))
    lo, hi, a1, a2 = min(xs), max(xs), s1 * bn / am, s2 * bn / am
    i1, i2 = bisect_right(SE, a1) - 1, bisect_left(SE, a2); j1, j2 = bisect_right(XE, lo) - 1, bisect_left(XE, hi)
    return i2 <= NU and j2 <= NX and i1 >= 0 and j1 >= 0 and SE[i1] <= a1 and a2 <= SE[i2] and XE[j1] <= lo and hi <= XE[j2] and block_ok(i1, i2, j1, j2)

EPS = 1e-10
def candidates(box, maxlen):
    """breadth-first search over pairs of pieces; yields (m, w, n, e) whose image seems to lie in L"""
    s1, s2, x1, x2 = map(float, box)
    # state: m, w, n, e, a^m, b^n, u, v
    layer = [(0, 0, 0, 0, 1.0, 1.0, 0.0, 0.0)]
    for L in range(1, maxlen + 1):
        new = {}
        for m, w, n, e, am, bn, u, v in layer:
            if s2 * bn / (am * af) <= Sf[-1]:                                    # split the piece of C_a
                for d in (0, 1): new[(m + 1, w | d << m, n, e)] = (m + 1, w | d << m, n, e, am * af, bn, u + d * (1 - af) * am, v)
            if s1 * bn * bf / am >= Sf[0]:                                       # split the piece of C_b
                for d in (0, 1): new[(m, w, n + 1, e | d << n)] = (m, w, n + 1, e | d << n, am, bn * bf, u, v + d * (1 - bf) * bn)
        layer = []
        for q in new.values():
            m, w, n, e, am, bn, u, v = q; r = []
            for s in (s1, s2):
                for x in (x1, x2):
                    ss = s * bn / am; tt = (x * (1 + s) - s + s * v - u) / am; r.append((tt + ss) / (1 + ss))
            lo, hi = min(r), max(r); stat["nodes"] += 1
            if lo < -EPS or hi > 1 + EPS or hi - lo > 0.33: continue               # images of smaller pieces cannot come back into L
            layer.append(q)
            if lo >= Xf[0] + EPS and hi <= Xf[-1] - EPS:
                i1, i2 = bisect_right(Sf, s1 * bn / am - EPS) - 1, bisect_left(Sf, s2 * bn / am + EPS)
                j1, j2 = bisect_right(Xf, lo - EPS) - 1, bisect_left(Xf, hi + EPS)
                if block_ok(i1, i2, j1, j2): yield m, w, n, e
        if not layer: return

def cover(box, maxlen):
    for m, w, n, e in candidates(box, maxlen):
        if m + n >= 1 and exact(box, m, w, n, e):
            stat["boxes"] += 1; stat["maxm"] = max(stat["maxm"], m); stat["maxn"] = max(stat["maxn"], n); return True
        stat["rejected"] += 1
    return False

def one_cell(box, depth):
    if cover(box, 22): stat["depth"] = max(stat["depth"], depth); return True
    if depth == 8: return False
    s1, s2, x1, x2 = box; sm, xm = (s1 + s2) / 2, (x1 + x2) / 2
    return all(one_cell(b, depth + 1) for b in ((s1, sm, x1, xm), (sm, s2, x1, xm), (s1, sm, xm, x2), (sm, s2, xm, x2)))

done = [bytearray(NX) for _ in range(NU)]     # cells of L that are covered
def region(i1, i2, j1, j2):
    live = sum((j2 - j1) - (bad[i][j2] - bad[i][j1]) for i in range(i1, i2))
    if live == 0: return
    box = (SE[i1], SE[i2], XE[j1], XE[j2])
    if i2 - i1 == 1 and j2 - j1 == 1:
        if not one_cell(box, 0): print("NOT COVERED: cell", i1, j1); sys.exit(1)
        done[i1][j1] = 1; return
    if cover(box, 9):
        for i in range(i1, i2):
            for j in range(j1, j2): done[i][j] = 1
        return
    im, jm = (i1 + i2 + 1) // 2, (j1 + j2 + 1) // 2
    for p in ((i1, im), (im, i2)):
        for q in ((j1, jm), (jm, j2)):
            if p[0] < p[1] and q[0] < q[1]: region(*p, *q)

# start with blocks that are not those of the certificate (40 rows x 16 columns)
for i in range(0, NU, 40):
    for j in range(0, NX, 16): region(i, min(i + 40, NU), j, min(j + 16, NX))
live = NU * NX - len(dele); cov = sum(done[i][j] for i in range(NU) for j in range(NX) if (i, j) not in dele)
print("pair a = %s, b = %s; cells of L: %d, covered: %d; boxes: %d; digits used: at most %d of C_a, %d of C_b; quarterings inside a cell: at most %d; nodes %d; candidates rejected by the exact check: %d"
      % (A, B, live, cov, stat["boxes"], stat["maxm"], stat["maxn"], stat["depth"], stat["nodes"], stat["rejected"]))
assert live == cov
rows = [NX - bad[i][NX] for i in range(NU)]; assert min(rows) > 0
r1 = [i for i in range(NU) if SE[i] <= 1 <= SE[i + 1]]; assert r1 and all(bad[i][NX] == 0 for i in r1)
assert SE[-1] / SE[0] > max(1 / A, 1 / B) and XE[0] == F(34, 100) and XE[-1] == F(66, 100)
print("smallest number of cells of L in a row: %d; row(s) with s = 1: %s, complete; S_N/S_0 = %.4f > max(1/a, 1/b) = %.4f" % (min(rows), r1, float(SE[-1] / SE[0]), float(max(1 / A, 1 / B))))
print("PROPOSITION 3 VERIFIED (closed form, exact rational arithmetic)")
