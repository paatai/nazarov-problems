"""Audit 2 (v2): exact rational re-checks of the floating-point bookkeeping in (C4), (C5), (C6) of Proposition 8.3, on the
objects produced by code/cert_theta.py (dumped by dump_objects.py to /tmp/a2v2_objects.pkl).  Own code: own exact distance,
own exact marking from the paper's definition, own flood fill (BFS), own exact strip test for (C6).
Usage: python3 exact_checks.py > exact_checks.txt"""
import pickle, math
from fractions import Fraction as Fr
from collections import deque

d = pickle.load(open('/tmp/a2v2_objects.pkl', 'rb'))
crit, zer, TRAP, KR, CONES, TUBES = d['crit'], d['zer'], d['TRAP'], d['KR'], d['CONES'], d['TUBES']
mark_code, W_code, EXTRA_code = d['mark'], d['W'], d['EXTRA']
NX, NY, X0, Y1 = d['NX'], d['NY'], d['X0'], d['Y1']
print('code FAIL list:', d['FAIL'], ' KR =', repr(KR), ' Fraction(KR) - 10^-10 =', float(Fr(KR) - Fr(1, 10**10)))


def F(z):
    return (Fr(z.real), Fr(z.imag))


def dist2_seg(p, q, z):
    """exact squared distance from z to the segment [p, q] (all binary64, exact rationals)."""
    (px, py), (qx, qy), (zx, zy) = F(p), F(q), F(z)
    dx, dy = qx - px, qy - py
    t = ((zx - px) * dx + (zy - py) * dy) / (dx * dx + dy * dy)
    t = min(Fr(1), max(Fr(0), t))
    ex, ey = px + t * dx - zx, py + t * dy - zy
    return ex * ex + ey * ey


def inside_closed(quad, z):
    pts = [F(q) for q in quad]; p = F(z); n = len(pts)
    def cr(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    return all(cr(pts[i], pts[(i + 1) % n], p) >= 0 for i in range(n))


# ---------------------------------------------------------------- (C4) exact distances, ten points and three zeros
print('\n[C4] exact distance from the centres to P1 and the tube pieces (upper tubes; the point set is symmetric)')
pts10 = {}
for k, z in crit.items():
    pts10[k] = z
    if z.imag != 0:
        pts10[k + '_bar'] = z.conjugate()
zeros3 = {'a': zer['a'], 'a_bar': zer['a'].conjugate(), 'b': zer['b']}
print('  ten points:', sorted(pts10))
for key in CONES:
    sc, ep, kap, A, P1 = CONES[key]
    quads = [P1] + TUBES[key]
    best = {}
    for name, z in list(pts10.items()) + list(zeros3.items()):
        dm = None; ins = False
        for q in quads:
            if inside_closed(q, z):
                ins = True
            dd = min(dist2_seg(q[i], q[(i + 1) % 4], z) for i in range(4))
            dm = dd if dm is None or dd < dm else dm
        best[name] = (math.sqrt(float(dm)), ins)
    c10 = min((v[0], k) for k, v in best.items() if k in pts10)
    cz = min((v[0], k) for k, v in best.items() if k in zeros3)
    anyin = [k for k, v in best.items() if v[1]]
    print('  %s->%s: %d quads; min exact dist to the ten points %.6f (%s); to the zeros %.6f (%s); centres inside a closed quad: %s'
          % (key[0], key[1], len(quads), c10[0], c10[1], cz[0], cz[1], anyin))

# ---------------------------------------------------------------- (C5) exact marking from the paper's definition
DELTA = Fr(1, 10**9)
FX0, FY1, H = Fr(X0), Fr(Y1), Fr(1, 64)


def cone_disk(key):
    sc, ep, kap, A, P1 = CONES[key]
    cK = sc + (A / 2) * ep                                   # same binary64 operations as the certificate
    rK = math.sqrt((A / 2) ** 2 + (kap * A) ** 2) + 4 * KR
    return cK, rK


def boxes_of(keys, discs):
    """exact bounding boxes (x1, x2, y1, y2) of all pieces and their mirror images."""
    out = []
    for key in keys:
        cK, rK = cone_disk(key)
        out.append((Fr(cK.real) - Fr(rK), Fr(cK.real) + Fr(rK), Fr(cK.imag) - Fr(rK), Fr(cK.imag) + Fr(rK)))
        for q in [CONES[key][4]] + TUBES[key]:
            xs = [Fr(z.real) for z in q]; ys = [Fr(z.imag) for z in q]
            out.append((min(xs), max(xs), min(ys), max(ys)))
    for (zc, r) in discs:
        out.append((Fr(zc.real) - Fr(r), Fr(zc.real) + Fr(r), Fr(zc.imag) - Fr(r), Fr(zc.imag) + Fr(r)))
    return out + [(a, b, -dd, -c) for (a, b, c, dd) in out]


def index_range(lo, hi, origin):
    """indices i of the closed squares [origin + i/64, origin + (i+1)/64] that meet [lo, hi] (exact)."""
    i0 = math.ceil((lo - origin) / H) - 1
    i1 = math.floor((hi - origin) / H)
    return i0, i1


def mark_exact(bbs, delta):
    m = [[False] * NY for _ in range(NX)]
    inner = True
    for (x1, x2, y1, y2) in bbs:
        i0, i1 = index_range(x1 - delta, x2 + delta, FX0)
        j0, j1 = index_range(y1 - delta, y2 + delta, -FY1)
        if not (1 <= i0 and i1 <= NX - 2 and 1 <= j0 and j1 <= NY - 2):
            inner = False
        for i in range(max(i0, 0), min(i1, NX - 1) + 1):
            for j in range(max(j0, 0), min(j1, NY - 1) + 1):
                m[i][j] = True
    return m, inner


TKEYS = [('t1', 'u'), ('t1', 'm'), ('t2', 'u')]
CKEYS = [('s1', 'v'), ('s1', 'm')]
Tbb = boxes_of(TKEYS, [(crit['m'], TRAP['m']), (crit['u'], TRAP['u'])])
print('\n[C5] exact marking (squares meeting the bounding boxes enlarged by exactly 10^-9), %d boxes incl. mirror images' % len(Tbb))
for delta, name in ((DELTA, '10^-9 exact'), (Fr(1e-9), 'binary64 1e-9'), (Fr(0), 'no enlargement')):
    mk, inner = mark_exact(Tbb, delta)
    same = all(mk[i][j] == bool(mark_code[i, j]) for i in range(NX) for j in range(NY))
    print('  enlargement %-15s: marked %d, identical to the code\'s marking: %s; all boxes inside the non-frame squares: %s'
          % (name, sum(map(sum, mk)), same, inner))
mk, inner = mark_exact(Tbb, DELTA)
# own flood fill (4-neighbours) from the unmarked frame squares
O = [[False] * NY for _ in range(NX)]
dq = deque()
for i in range(NX):
    for j in range(NY):
        if (i in (0, NX - 1) or j in (0, NY - 1)) and not mk[i][j]:
            O[i][j] = True; dq.append((i, j))
while dq:
    i, j = dq.popleft()
    for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
        if 0 <= a < NX and 0 <= b < NY and not mk[a][b] and not O[a][b]:
            O[a][b] = True; dq.append((a, b))
Wx = [[not O[i][j] for j in range(NY)] for i in range(NX)]
nW = sum(map(sum, Wx))
sameW = all(Wx[i][j] == bool(W_code[i, j]) for i in range(NX) for j in range(NY))
sym = all(Wx[i][j] == Wx[i][NY - 1 - j] for i in range(NX) for j in range(NY))
print('  own flood fill: |W| = %d, identical to the code\'s W: %s, symmetric: %s, marked squares %d' % (nW, sameW, sym, sum(map(sum, mk))))
Cbb = boxes_of(CKEYS, [(crit['v'], TRAP['v']), (crit['m'], TRAP['m'])])
mC, innerC = mark_exact(Cbb, DELTA)
extra = [(i, j) for i in range(NX) for j in range(NY) if mC[i][j] and not Wx[i][j]]
sameE = sorted(extra) == sorted(zip(*[list(x) for x in __import__('numpy').nonzero(EXTRA_code)]))
print('  W+ \\ W (exact): %d squares, identical to the code\'s: %s; E_s1 boxes inside the non-frame squares: %s' % (len(extra), sameE, innerC))
for (i, j) in extra:
    print('    square [%.6f, %.6f] x [%.6f, %.6f]' % (X0 + i / 64, X0 + (i + 1) / 64, -Y1 + j / 64, -Y1 + (j + 1) / 64))

# where do the enclosures of s1->m and t1->m come closest, and where do the s1->m pieces leave W?
print('\n[geometry] the s1->m enclosure near the 4 extra squares')
qs = [CONES[('s1', 'm')][4]] + TUBES[('s1', 'm')]
qt = [CONES[('t1', 'm')][4]] + TUBES[('t1', 'm')]
best = (9, None, None)
for q in qs:
    cq = sum(q) / 4
    for r in qt:
        cr_ = sum(r) / 4
        if abs(cq - cr_) < best[0]:
            best = (abs(cq - cr_), cq, cr_)
print('  closest centres of s1->m and t1->m pieces: distance %.5f at %.4f%+.4fi / %.4f%+.4fi' % (best[0], best[1].real, best[1].imag, best[2].real, best[2].imag))
for (i, j) in extra:
    if j >= NY // 2:
        sq = (Fr(X0) + Fr(i, 64), Fr(X0) + Fr(i + 1, 64), -FY1 + Fr(j, 64), -FY1 + Fr(j + 1, 64))
        hits = []
        for idx, q in enumerate(qs):
            xs = [Fr(z.real) for z in q]; ys = [Fr(z.imag) for z in q]
            if min(xs) - DELTA <= sq[1] and max(xs) + DELTA >= sq[0] and min(ys) - DELTA <= sq[3] and max(ys) + DELTA >= sq[2]:
                hits.append(idx)
        print('  extra square at (%.4f, %.4f): meets the enlarged boxes of s1->m pieces %s (0 = P1)' % (float(sq[0] + H / 2), float(sq[2] + H / 2), hits))
print('  distance from m to these squares: %.3f' % min(abs(complex(X0 + (i + .5) / 64, -Y1 + (j + .5) / 64) - crit['m']) for (i, j) in extra))

# ---------------------------------------------------------------- (C6) exact strip test
print('\n[C6] exact strip test: every piece of E_{s1,v}, E_{s1,m} whose x-range meets [Re a~ - 1e-9, Re a~ + 1e-9]')
x0 = Fr(zer['a'].real); ytop = Fr(zer['a'].imag) + 2 * Fr(KR)
pieces = []
for key in CKEYS:
    cK, rK = cone_disk(key)
    pieces.append(('disk ' + key[0] + key[1], Fr(cK.real) - Fr(rK), Fr(cK.real) + Fr(rK), Fr(cK.imag) - Fr(rK), Fr(cK.imag) + Fr(rK)))
    for n_, q in enumerate([CONES[key][4]] + TUBES[key]):
        xs = [Fr(z.real) for z in q]; ys = [Fr(z.imag) for z in q]
        pieces.append(('%s->%s piece %d' % (key[0], key[1], n_), min(xs), max(xs), min(ys), max(ys)))
for k in ('v', 'm'):
    zc, r = crit[k], TRAP[k]
    pieces.append(('D_' + k, Fr(zc.real) - Fr(r), Fr(zc.real) + Fr(r), Fr(zc.imag) - Fr(r), Fr(zc.imag) + Fr(r)))
near = [p for p in pieces if p[1] - DELTA <= x0 <= p[2] + DELTA]
ok = all(p[3] > ytop + DELTA or p[4] < -DELTA for p in near)
gap = min(float(p[3] - ytop) if p[3] > ytop else float(-p[4]) for p in near)
print('  pieces meeting the strip: %d (%s ... ); all have y-range disjoint from [-1e-9, Im a~ + 2 rho0 + 1e-9]: %s; '
      'smallest vertical gap of their bounding boxes %.4f' % (len(near), ', '.join(p[0] for p in near[:3]), ok, gap))
