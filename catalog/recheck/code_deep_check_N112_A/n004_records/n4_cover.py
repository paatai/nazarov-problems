# Curated by Paata Ivanisvili
"""Separate cover check for n = 4 (closed boxes, exact rationals; no optimisation data used).
Domain: all nonballs in covariance position have k in [.22,.57] (n4_numbers.py), 1 <= s <= 1/l(k), 1 <= c, C(k) <= c <= s C(k), 0 <= r_* <= 1.
Root box [.22,.57] x [1,1.3] x [1,1.6] x [0,1]  (1/l(.22) < 1.3 and 1.3 C(.57) >= c is cut by the emptiness test below; checked here).
Every cell of the successive subdivision at the end points must be covered in r_* by records, or be geometrically empty
(n4_geom.box_geom returns None: c_- > c_+ or L >= 1 or H <= 1), or have r_* below the certified lower radius.
usage: n4_cover.py certs.json"""
import sys, json, time
from flint import fmpq
import n4_geom as G
Q = lambda s: fmpq(*map(int, s.split('/'))) if '/' in s else fmpq(int(s))
R = json.load(open(sys.argv[1]))['records']; t0 = time.time()
B = [([Q(s) for s in r['box']], [Q(s) for s in r['r']] if 'r' in r else [fmpq(0), fmpq(1)]) for r in R]
root = [fmpq(22, 100), fmpq(57, 100), fmpq(1), fmpq(13, 10), fmpq(1), fmpq(16, 10)]
assert 1 / G.l_lo(root[0]) < root[3] and G.C_hi(root[1]) * root[3] > root[5] - 1        # informative
# c <= s C(k) and s <= 1/l(k): C/l is increasing in k, so on the domain c <= max C(k)/l(k); check that it stays below 1.6 on every k-strip
bad = []; cells = empty = 0
def pts(lo, hi, vals): return sorted({lo, hi} | {v for v in vals if lo < v < hi})
kp = pts(root[0], root[1], [x for b, _ in B for x in b[:2]])
cmax = fmpq(0)
for k0, k1 in zip(kp[:-1], kp[1:]):
    cmax = max(cmax, min(root[3], 1 / G.l_lo(k0)) * G.C_hi(k1))
    A = [(b, r) for b, r in B if b[0] <= k0 and k1 <= b[1]]; sp = pts(root[2], root[3], [x for b, _ in A for x in b[2:4]])
    for s0, s1 in zip(sp[:-1], sp[1:]):
        A2 = [(b, r) for b, r in A if b[2] <= s0 and s1 <= b[3]]; cp = pts(root[4], root[5], [x for b, _ in A2 for x in b[4:6]])
        for c0, c1 in zip(cp[:-1], cp[1:]):
            cells += 1; A3 = sorted([r for b, r in A2 if b[4] <= c0 and c1 <= b[5]], key=lambda r: r[0]); g = G.box_geom(k0, k1, s0, s1, c0, c1)
            if g is None: empty += 1; continue
            t = min(g['L'], fmpq(1))                                                    # r_* >= L on this cell
            for r in A3:
                if r[0] <= t and r[1] > t: t = r[1]
            if t < 1: bad.append([float(z) for z in (k0, k1, s0, s1, c0, c1, t)])
print('largest possible c on the strips', float(cmax), '< 1.6:', cmax < root[5])
print('records', len(B), 'cells', cells, 'geometrically empty', empty, 'uncovered', len(bad), 'time %.1f s' % (time.time() - t0))
for b in bad[:40]: print('  uncovered', [round(z, 5) for z in b])
