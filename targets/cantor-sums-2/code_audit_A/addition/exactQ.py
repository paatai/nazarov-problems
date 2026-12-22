# Curated by Paata Ivanisvili
"""Exact check (rational arithmetic) of the return property for one set L and ALL pairs (a,b) of a small rectangle Q (addition to hostile audit A).
Input: a file with the grid and the list of deleted cells only.  Pieces are described by their digits:
  u + a^m C_a, u = (1-a) sum w_i a^i;   s (v + b^n C_b) + t, v = (1-b) sum e_i b^i;
  s' = s b^n/a^m,   x' = (x(1+s) - s v' - u)/(a^m + s b^n),   v' = (1-b) sum (1-e_i) b^i.
For fixed (a,b) the four corners of a box suffice (Lemma 2); the dependence on (a,b) in Q is bounded with the monotonicity of 1-c, and of (1-c)c^i (i>=1, c<1/2).
usage: python3 exactQ.py file a_lo a_hi b_lo b_hi denominator"""
import sys, math
from bisect import bisect_left, bisect_right
from fractions import Fraction as F
from functools import lru_cache
fh = open(sys.argv[1]) if not sys.argv[1].endswith('.xz') else __import__('lzma').open(sys.argv[1], 'rt')
NU, NX, X0, HX = map(int, fh.readline().split()); S = [F(int(v), 2 ** 30) for v in fh.readline().split()]; assert len(S) == NU + 1 and all(p < q for p, q in zip(S, S[1:]))
dele = [set() for _ in range(NU)]; nd = int(fh.readline())
for _ in range(nd):
    i, j = map(int, fh.readline().split()); assert 0 <= i < NU and 0 <= j < NX and j not in dele[i]; dele[i].add(j)
X = [F(X0 + j, 2 ** HX) for j in range(NX + 1)]; assert X0 > 0 and X[0] + X[-1] == 1
D = int(sys.argv[6]); A1, A2, B1, B2 = (F(int(v), D) for v in sys.argv[2:6]); assert 0 < A1 < A2 < F(1, 2) and 0 < B1 < B2 < F(1, 2)
Sf = [float(v) for v in S]; Xf = [float(v) for v in X]; am = float((A1 + A2) / 2); bm = float((B1 + B2) / 2)
bad = [[0] * (NX + 1) for _ in range(NU)]
for i in range(NU):
    c = 0
    for j in range(NX): c += j in dele[i]; bad[i][j + 1] = c
def block_ok(i1, i2, j1, j2): return 0 <= i1 < i2 <= NU and 0 <= j1 < j2 <= NX and all(bad[i][j2] == bad[i][j1] for i in range(i1, i2))
@lru_cache(None)
def term(iv, i): lo, hi = iv; return (1 - hi, 1 - lo) if i == 0 else ((1 - lo) * lo ** i, (1 - hi) * hi ** i)
@lru_cache(None)
def pw(iv, i): return iv[0] ** i, iv[1] ** i
stat = dict(boxes=0, m=0, n=0, depth=0, qdepth=0, rejected=0)
def exact(box, Q, m, w, n, e):
    s1, s2, x1, x2 = box; IA, IB = Q; u = [sum(term(IA, i)[k] for i in range(m) if w >> i & 1) for k in (0, 1)]; v = [sum(term(IB, i)[k] for i in range(n) if not e >> i & 1) for k in (0, 1)]
    a_, b_ = pw(IA, m), pw(IB, n); lo = hi = None
    for s in (s1, s2):
        p1 = x1 * (1 + s) - s * v[1] - u[1]; p2 = x2 * (1 + s) - s * v[0] - u[0]
        if p1 <= 0: return False
        l, h = p1 / (a_[1] + s * b_[1]), p2 / (a_[0] + s * b_[0]); lo = l if lo is None or l < lo else lo; hi = h if hi is None or h > hi else hi
    r1, r2 = s1 * b_[0] / a_[1], s2 * b_[1] / a_[0]
    if r1 < S[0] or r2 > S[-1] or lo < X[0] or hi > X[-1]: return False
    return block_ok(bisect_right(S, r1) - 1, bisect_left(S, r2), bisect_right(X, lo) - 1, bisect_left(X, hi))
def candidates(box, Q, maxlen):
    am, bm = float(sum(Q[0]) / 2), float(sum(Q[1]) / 2); s1, s2, x1, x2 = map(float, box); layer = [(0, 0, 0, 0, 1.0, 1.0, 0.0, 0.0)]
    for _ in range(maxlen):
        new = {}
        for m, w, n, e, pa, pb, u, v in layer:
            if s2 * pb / (pa * am) <= Sf[-1]:
                for d in (0, 1): new[(m + 1, w | d << m, n, e)] = (m + 1, w | d << m, n, e, pa * am, pb, u + d * (1 - am) * pa, v)
            if s1 * pb * bm / pa >= Sf[0]:
                for d in (0, 1): new[(m, w, n + 1, e | d << n)] = (m, w, n + 1, e | d << n, pa, pb * bm, u, v + (1 - d) * (1 - bm) * pb)
        layer = []
        for q in new.values():
            m, w, n, e, pa, pb, u, v = q; r = [(x * (1 + s) - s * v - u) / (pa + s * pb) for s in (s1, s2) for x in (x1, x2)]; lo, hi = min(r), max(r)
            if lo < -1e-10 or hi > 1 + 1e-10 or hi - lo > 0.34: continue
            layer.append(q)
            if lo >= Xf[0] and hi <= Xf[-1]:
                if block_ok(bisect_right(Sf, s1 * pb / pa) - 1, bisect_left(Sf, s2 * pb / pa), bisect_right(Xf, lo) - 1, bisect_left(Xf, hi)): yield m, w, n, e
        if not layer: return
def cover(box, Q, maxlen):
    for q in candidates(box, Q, maxlen):
        if exact(box, Q, *q): stat['boxes'] += 1; stat['m'] = max(stat['m'], q[0]); stat['n'] = max(stat['n'], q[2]); return True
        stat['rejected'] += 1
    return False
def one_cell(box, Q, depth, qd):
    if cover(box, Q, 24): stat['depth'] = max(stat['depth'], depth); stat['qdepth'] = max(stat['qdepth'], qd); return True
    s1, s2, x1, x2 = box; (p1, p2), (q1, q2) = Q
    if (2 * (p2 - p1) + 2 * s2 * (q2 - q1) > (1 + s2) * (x2 - x1) and qd < 12) or depth == 9:
        if qd == 12: return False
        pm, qm = (p1 + p2) / 2, (q1 + q2) / 2
        return all(one_cell(box, R, depth, qd + 1) for R in (((p1, pm), (q1, qm)), ((pm, p2), (q1, qm)), ((p1, pm), (qm, q2)), ((pm, p2), (qm, q2))))
    sm, xm = (s1 + s2) / 2, (x1 + x2) / 2
    return all(one_cell(b, Q, depth + 1, qd) for b in ((s1, sm, x1, xm), (sm, s2, x1, xm), (s1, sm, xm, x2), (sm, s2, xm, x2)))
cov = 0; QQ = ((A1, A2), (B1, B2))
def region(i1, i2, j1, j2):
    global cov
    live = sum((j2 - j1) - (bad[i][j2] - bad[i][j1]) for i in range(i1, i2))
    if live == 0: return
    box = (S[i1], S[i2], X[j1], X[j2])
    if i2 - i1 == 1 and j2 - j1 == 1:
        if not one_cell(box, QQ, 0, 0): print("NOT COVERED: cell", i1, j1); sys.exit(1)
        cov += 1; return
    if live == (i2 - i1) * (j2 - j1) and cover(box, QQ, 10): cov += live; return
    im, jm = (i1 + i2 + 1) // 2, (j1 + j2 + 1) // 2
    for p in ((i1, im), (im, i2)):
        for q in ((j1, jm), (jm, j2)):
            if p[0] < p[1] and q[0] < q[1]: region(*p, *q)
for i in range(0, NU, 40):
    for j in range(0, NX, 16): region(i, min(i + 40, NU), j, min(j + 16, NX))
assert cov == NU * NX - nd; rows = [NX - bad[i][NX] for i in range(NU)]; assert min(rows) > 0; r1 = [i for i in range(NU) if S[i] <= 1 <= S[i + 1]]; assert r1 and all(bad[i][NX] == 0 for i in r1); assert S[-1] / S[0] > 1 / min(A1, B1)
print("Q = [%s,%s]x[%s,%s]; cells of L: %d, all covered; boxes %d; digits at most %d of C_a, %d of C_b; quarterings of a cell <= %d, of Q <= %d; candidates rejected by the exact check: %d; every row >= %d cells; row s=1 complete; S_N/S_0 = %.4f > 1/a, 1/b"
      % (A1, A2, B1, B2, cov, stat['boxes'], stat['m'], stat['n'], stat['depth'], stat['qdepth'], stat['rejected'], min(rows), float(S[-1] / S[0])))
print("RETURN PROPERTY VERIFIED FOR ALL (a,b) IN Q (exact rational arithmetic)")
