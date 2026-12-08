"""Independent re-verification (hostile audit B) of (C1) existence/uniqueness/type of the 7 upper critical points and the
zeros a, b, (C2) trapping disks, the region W (own marking + own BFS flood fill), (C5) exclusion of further zeros and
critical points on W (upper half) and on the e1 enclosure, and (C6), with indep_tm (not ballg.py).
Usage: python3 indep_excl.py OUT.txt"""
import sys, math, pickle, time
from collections import deque
from fractions import Fraction as Fr
import numpy as np
from flint import arb, acb
from indep_tm import LS, TM

OUT = open(sys.argv[1], 'w')
S = pickle.load(open('/tmp/hb_state.pkl', 'rb'))
crit, zer, TRAP, KR, TUBES, CONES = S['crit'], S['zer'], S['TRAP'], S['KR'], S['TUBES'], S['CONES']
FAIL = []
SQ2 = 1.4142135623731            # > sqrt(2)


def log(*a):
    s = ' '.join(str(x) for x in a)
    print(s, flush=True); OUT.write(s + '\n'); OUT.flush()


def check(c, msg):
    if not c:
        FAIL.append(msg); log('  FAIL:', msg)
    return c


def up(x):
    return float(arb(x).upper()) * (1 + 1e-12) + 1e-300


# ---------------- (C1) critical points: Brouwer existence in D(p, re) + injectivity on D(p, ru) ----------------
def w_hull(p, r, step=0.007):
    """eps such that w(D(p, r)) is contained in B(w0m, eps); w0m = float w at p (exact complex double)."""
    L0 = LS(p)
    w0m = complex(float(L0.w0.real.mid()), float(L0.w0.imag.mid()))
    n = int(math.ceil(2 * r / step))
    st = 2 * r / n
    eps = (abs(L0.w0 - acb(w0m)) + L0.w_rad(up(r) if r <= 0.02 else 0.02)).upper() if r <= 0.02 else arb(0)
    if r > 0.02:
        for i in range(n):
            for j in range(n):
                c = complex(p.real - r + (i + 0.5) * st, p.imag - r + (j + 0.5) * st)
                if abs(c - p) > r + st:
                    continue
                T = LS(c)
                if not T.ok:
                    return w0m, None
                e = (abs(T.w0 - acb(w0m)) + T.w_rad(st / SQ2 * 1.0000001 + 1e-15)).upper()
                if e > eps:
                    eps = e
    return w0m, eps


UPPER = ['m', 'v', 's2', 't2', 's1', 't1', 'u']
RU = {'m': TRAP['m'], 'v': TRAP['v'], 'u': TRAP['u'], 's1': 0.02, 's2': 0.02, 't1': 0.02, 't2': 0.02}
TYPE = {'m': 'max', 'v': 'max', 'u': 'max', 's1': 'saddle', 's2': 'saddle', 't1': 'saddle', 't2': 'saddle'}
UNI = {}
log('[C1] critical points: existence (Brouwer, D(p,1e-10); the cone checks assume |p* - p| <= 2e-10), type, injectivity of G on D(p, r_u)')
for k in UPPER:
    p = crit[k]
    L0 = LS(p)
    w0m = complex(float(L0.w0.real.mid()), float(L0.w0.imag.mid()))
    re = 1e-10
    eps_e = (abs(L0.w0 - acb(w0m)) + L0.w_rad(re)).upper()
    ex = (abs(L0.G0)).upper() < (arb(re) * (abs(abs(acb(w0m)) - 1) - eps_e)).lower()
    _, eps_u = w_hull(p, RU[k])
    if TYPE[k] == 'max':
        inj = eps_u is not None and (abs(acb(w0m)) + eps_u).upper() < 1
        typ = (abs(acb(w0m)) + eps_e).upper() < 1
    else:
        inj = eps_u is not None and (abs(acb(w0m)) - eps_u).lower() > 1
        typ = (abs(acb(w0m)) - eps_e).lower() > 1
    check(ex and inj and typ, 'critical point %s' % k)
    UNI[k] = (p, RU[k])
    log('  %-2s p=%.12f%+.12fi |G(p)|<=%.1e |w(p)|=%.6f (%s certified: %s) exists: %s; injective on D(p,%g): %s (|w - w(p)| <= %.4f)' % (
        k, p.real, p.imag, float(abs(L0.G0).upper()), abs(w0m), TYPE[k], typ, ex, RU[k], inj, float(eps_u) if eps_u is not None else -1))
# pairwise disjoint existence disks (distinct points) and real points on R
pts = [crit[k] for k in UPPER]
check(min(abs(a - b) for i, a in enumerate(pts) for b in pts[i + 1:]) > 1e-6, 'distinct critical points')

# ---------------- zeros: Rouche on D(z0, rz) + H != 0 on D(z0, rz) ----------------
log('[C1] zeros: exactly one zero of g in D(z0, rz) (Rouche vs g\'(z0)(z-z0)); no critical point there (H = g\' - conj(z) g != 0)')
ZD = {}
for k in ('a', 'b'):
    z0 = zer[k]; rz = 0.02
    T = TM(z0, rz, 22)
    t = T.t; r = arb(rz)
    lhs = abs(t[0]) + sum((abs(t[j]) * r ** j for j in range(2, 23)), arb(0)) + (T.rad[0] - sum((abs(t[j]) * r ** j for j in range(1, 23)), arb(0)))
    rou = lhs.upper() < (abs(t[1]) * r).lower()
    # H != 0: cover the disk by sub-disks
    n = 8; st = 2 * rz / n; hok = True
    for i in range(n):
        for j in range(n):
            c = complex(z0.real - rz + (i + 0.5) * st, z0.imag - rz + (j + 0.5) * st)
            if abs(c - z0) > rz + st:
                continue
            rho = st / SQ2 * 1.0000001 + 1e-15
            Tc = TM(c, rho, 22)
            cz = acb(c)
            Hc = Tc.t[1] - cz.conjugate() * Tc.t[0]
            Hr = Tc.rad[1] + abs(cz) * Tc.rad[0] + arb(rho) * (abs(Tc.t[0]) + Tc.rad[0])
            hok = hok and (abs(Hc) - Hr).lower() > 0
    check(rou and hok, 'zero %s' % k)
    ZD[k] = (z0, rz)
    log('  %s z0=%.12f%+.12fi: Rouche %s; H != 0 on D(z0,%g): %s' % (k, z0.real, z0.imag, rou, rz, hok))

# ---------------- (C2) trapping disks ----------------
log('[C2] trapping disks: sup|w| < 1 on the disk (from [C1]) and Re(G(z)(z - m)) < 0 on the circle')
for k in ('v', 'm', 'u'):
    p, r = crit[k], TRAP[k]
    N = 600; okc = True; worst = -1e9
    for i in range(N):
        th = 2 * math.pi * (i + 0.5) / N
        c = p + r * complex(math.cos(th), math.sin(th))
        rho = r * math.pi / N * 1.0000001 + 1e-14
        T = LS(c)
        dz = acb(c) - acb(p)
        rG = T.G_rad(rho)
        val = (T.G0 * dz).real + abs(T.G0) * rho + rG * (abs(dz) + rho)
        okc = okc and T.ok and val.upper() < 0
        worst = max(worst, float(val.upper()))
    check(okc, 'trap circle %s' % k)
    log('  D(%s, %g): inflow on the circle %s (max upper bound of Re(G (z-m)) = %.3e)' % (k, r, okc, worst))

# ---------------- region W: own marking and BFS ----------------
HG = 1.0 / 64; X0, X1, Y1 = 1.5, 9.5, 3.5
NX = int(round((X1 - X0) / HG)); NY = int(round(2 * Y1 / HG))


def mark_bbox(arr, xmin, xmax, ymin, ymax):
    i0 = int(math.floor((xmin - X0) / HG)) - 1; i1 = int(math.floor((xmax - X0) / HG)) + 1
    j0 = int(math.floor((ymin + Y1) / HG)) - 1; j1 = int(math.floor((ymax + Y1) / HG)) + 1
    # one extra box on each side: conservative against rounding in the index computation
    assert 0 < i0 and i1 < NX - 1 and 0 < j0 and j1 < NY - 1
    arr[i0:i1 + 1, j0:j1 + 1] = True


def enclosure(keys, disks):
    bbs = []
    for key in keys:
        sc, ep, kap, A, P1 = CONES[key]
        tri = [sc, sc + A * (ep + kap * 1j * ep), sc + A * (ep - kap * 1j * ep)]
        for poly in [tri, P1] + TUBES[key]:
            xs = [z.real for z in poly]; ys = [z.imag for z in poly]
            pad = 1e-8
            bbs.append((min(xs) - pad, max(xs) + pad, min(ys) - pad, max(ys) + pad))
    for (zc, r) in disks:
        bbs.append((zc.real - r, zc.real + r, zc.imag - r, zc.imag + r))
    return bbs + [(a, b, -d, -c) for (a, b, c, d) in bbs]


markT = np.zeros((NX, NY), bool)
for bb in enclosure([('t1', 'u'), ('t1', 'm'), ('t2', 'u')], [(crit['m'], TRAP['m']), (crit['u'], TRAP['u'])]):
    mark_bbox(markT, *bb)
outside = np.zeros_like(markT)
dq = deque()
for i in range(NX):
    for j in (0, NY - 1):
        if not markT[i, j] and not outside[i, j]:
            outside[i, j] = True; dq.append((i, j))
for j in range(NY):
    for i in (0, NX - 1):
        if not markT[i, j] and not outside[i, j]:
            outside[i, j] = True; dq.append((i, j))
while dq:
    i, j = dq.popleft()
    for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        a, b = i + di, j + dj
        if 0 <= a < NX and 0 <= b < NY and not markT[a, b] and not outside[a, b]:
            outside[a, b] = True; dq.append((a, b))
Wm = ~outside
check(not Wm[0, :].any() and not Wm[-1, :].any() and not Wm[:, 0].any() and not Wm[:, -1].any(), 'frame outside W')
check(np.array_equal(Wm, Wm[:, ::-1]), 'W_mine symmetric about R')
Wc = S['W']
log('[W] own marking (1-box safety layer) + BFS; symmetric: %s; |W_mine| = %d boxes; constructor |W| = %d; W_mine contains W: %s; boxes of W_mine not in W: %d' % (
    bool(np.array_equal(Wm, Wm[:, ::-1])), Wm.sum(), Wc.sum(), bool((Wc & ~Wm).sum() == 0), int((Wm & ~Wc).sum())))
markE = np.zeros_like(markT)
for bb in enclosure([('s1', 'v'), ('s1', 'm')], [(crit['v'], TRAP['v'])]):
    mark_bbox(markE, *bb)
EXm = markE & ~Wm
log('    e1 enclosure (1-box safety layer): %d boxes, outside W_mine: %d' % (markE.sum(), EXm.sum()))
DOM = Wm | EXm
jm = NY // 2

# ---------------- (C5) exclusion on DOM, upper half ----------------
def in_disk(cx, cy, hq, disk):
    p, r = disk
    px, py, rr = Fr(p.real), Fr(p.imag), Fr(r) ** 2
    return all((Fr(cx) + sx * Fr(hq) - px) ** 2 + (Fr(cy) + sy * Fr(hq) - py) ** 2 < rr for sx in (-1, 1) for sy in (-1, 1))


ST = {'boxes': 0, 'ls': 0, 'tm': 0, 'fail': 0, 'uni': set(), 'zero': set()}


def excl(cx, cy, hq, depth):
    for k, d in UNI.items():
        if in_disk(cx, cy, hq, d):
            ST['uni'].add(k); return True
    for k, d in ZD.items():
        if in_disk(cx, cy, hq, d):
            ST['zero'].add(k); return True
    c = complex(cx, cy)
    rho = hq * SQ2 * (1 + 1e-12)
    T = LS(c); ST['ls'] += 1
    if T.ok:
        if (abs(T.G0) - T.G_rad(rho)).lower() > 0:
            return True
    else:
        Tc = TM(c, rho, 22); ST['tm'] += 1
        if Tc.gfree:
            cz = acb(c)
            Hc = Tc.t[1] - cz.conjugate() * Tc.t[0]
            Hr = Tc.rad[1] + abs(cz) * Tc.rad[0] + arb(rho) * (abs(Tc.t[0]) + Tc.rad[0])
            if (abs(Hc) - Hr).lower() > 0:
                return True
    if depth >= 8:
        ST['fail'] += 1
        log('   exclusion failed at box centre %.8f%+.8fi half-side %.2e' % (cx, cy, hq))
        return False
    h2 = hq / 2
    return all([excl(cx + sx * h2, cy + sy * h2, h2, depth + 1) for sx in (-1, 1) for sy in (-1, 1)])


t0 = time.time()
allok = True
for i in range(NX):
    for j in range(jm, NY):
        if DOM[i, j]:
            ST['boxes'] += 1
            allok = excl(X0 + (i + 0.5) * HG, -Y1 + (j + 0.5) * HG, HG / 2, 0) and allok
check(allok, 'exclusion')
log('[C5] exclusion on the upper half of W_mine u (e1 enclosure): %d boxes, %d L-series and %d Taylor evaluations, %d failures, %.0fs' % (
    ST['boxes'], ST['ls'], ST['tm'], ST['fail'], time.time() - t0))
log('     boxes accepted through critical-point uniqueness disks of', sorted(ST['uni']), 'and zero disks of', sorted(ST['zero']))
inW = {k: bool(DOM[int((crit[k].real - X0) // HG), int((crit[k].imag + Y1) // HG)]) for k in UPPER}
inWz = {k: bool(DOM[int((zer[k].real - X0) // HG), int((zer[k].imag + Y1) // HG)]) for k in ('a', 'b')}
log('     known points lying in W_mine:', inW, inWz)
log('     (a disk not inside W does not matter: each disk contains exactly one zero/critical point, counted once)')


# ---------------- (C6) exact: vertical segment x = Re a, 0 <= y <= Im a misses the e1 enclosure ----------------
def seg_poly_disjoint(x0, y0, y1, poly):
    """exact: the vertical segment {x0} x [y0, y1] is disjoint from the closed convex polygon."""
    P = [(Fr(z.real), Fr(z.imag)) for z in poly]
    ys = []
    n = len(P)
    for k in range(n):
        (ax, ay), (bx, by) = P[k], P[(k + 1) % n]
        if (ax - x0) * (bx - x0) <= 0:
            if ax == bx:
                ys += [ay, by]
            else:
                ys.append(ay + (x0 - ax) / (bx - ax) * (by - ay))
    if not ys:
        return True
    return max(ys) < y0 or min(ys) > y1


x0 = Fr(zer['a'].real); y1 = Fr(zer['a'].imag) + Fr(1, 10 ** 8)
ok6 = True
for key in [('s1', 'v'), ('s1', 'm')]:
    sc, ep, kap, A, P1 = CONES[key]
    # padded cone: triangle with vertices moved outward by 1e-8
    tri = [sc - 1e-8 * ep, sc + A * (ep + kap * 1j * ep) + 1e-8 * (ep + 1j * ep), sc + A * (ep - kap * 1j * ep) + 1e-8 * (ep - 1j * ep)]
    for poly in [tri, P1] + TUBES[key]:
        ok6 = ok6 and seg_poly_disjoint(x0, Fr(0), y1, poly)
for k in ('v', 'm'):
    ok6 = ok6 and abs(Fr(crit[k].real) - x0) > Fr(TRAP[k])
ok6 = ok6 and Fr(crit['m'].real) < x0 < Fr(crit['v'].real)
check(ok6, '(C6)')
log('[C6] exact: segment x = Re a, 0 <= y <= Im a + 1e-8 disjoint from the e1 enclosure, and m < Re a < v: %s' % ok6)
log('FAILURES:', FAIL)
log('RESULT:', 'INDEPENDENTLY VERIFIED' if not FAIL else 'NOT VERIFIED')
