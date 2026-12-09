# Part 2 of the certification (appended logically to cert_theta.py; run after it in the same process): the facts (C5)
# and (C6) of Proposition 8.3 of the paper.
# Uses: crit, zer, TRAP, KR, TUBES, CONES, log, check, PhiBox, PlainBox, arb, acb, np, math, inside_convex
from fractions import Fraction
import scipy.ndimage as ndi

log('\n[4] Region W: grid flood fill around the enclosure of the triangle T = f1 u f2 u f3 (and mirror images)')
HG = 1.0 / 64
X0, X1, Y1 = 1.5, 9.5, 3.5
NX = int(round((X1 - X0) / HG)); NY = int(round(2 * Y1 / HG))
# box (i,j) = [X0 + i HG, X0 + (i+1) HG] x [-Y1 + j HG, -Y1 + (j+1) HG]; the grid is symmetric about R
mark = np.zeros((NX, NY), dtype=bool)


DELTA = Fraction(1, 10 ** 9)          # enlargement of every bounding box
FX0, FY1, FHG = Fraction(X0), Fraction(Y1), Fraction(1, 64)


def bbox_mark(xmin, xmax, ymin, ymax, arr):
    """mark the squares that meet the closed box [xmin - DELTA, xmax + DELTA] x [ymin - DELTA, ymax + DELTA]; exact, in
    rational arithmetic on the binary64 data."""
    i0 = math.ceil((xmin - DELTA - FX0) / FHG) - 1; i1 = math.floor((xmax + DELTA - FX0) / FHG)
    j0 = math.ceil((ymin - DELTA + FY1) / FHG) - 1; j1 = math.floor((ymax + DELTA + FY1) / FHG)
    check(0 < i0 and i1 < NX - 1 and 0 < j0 and j1 < NY - 1, 'enclosure leaves the grid')
    arr[max(i0, 0):i1 + 1, max(j0, 0):j1 + 1] = True


def poly_bbox(pts):
    xs = [Fraction(p.real) for p in pts]; ys = [Fraction(p.imag) for p in pts]
    return min(xs), max(xs), min(ys), max(ys)


def disk_bbox(zc, r):
    cx, cy, rr = Fraction(zc.real), Fraction(zc.imag), Fraction(r)
    return cx - rr, cx + rr, cy - rr, cy + rr


def enclosure_pieces(keys, discs):
    """list of the exact bounding boxes of all pieces (and mirror images) of the given separatrices and trap disks."""
    out = []
    for key in keys:
        sc, ep, kap, A, P1 = CONES[key]
        cK = sc + (A / 2) * ep
        rK = math.sqrt((A / 2) ** 2 + (kap * A) ** 2) + 4 * KR
        out.append(disk_bbox(cK, rK))
        out.append(poly_bbox(P1))
        for quad in TUBES[key]:
            out.append(poly_bbox(quad))
    for (zc, r) in discs:
        out.append(disk_bbox(zc, r))
    full = []
    for (a, b, c, d) in out:
        full.append((a, b, c, d))
        full.append((a, b, -d, -c))
    return full


TKEYS = [('t1', 'u'), ('t1', 'm'), ('t2', 'u')]
CKEYS = [('s1', 'v'), ('s1', 'm')]
Tbb = enclosure_pieces(TKEYS, [(crit['m'], TRAP['m']), (crit['u'], TRAP['u'])])
for bb in Tbb:
    bbox_mark(*bb, mark)
free = ~mark
lab, nlab = ndi.label(free, structure=[[0, 1, 0], [1, 1, 1], [0, 1, 0]])
outside_labels = set(np.unique(np.concatenate([lab[0, :], lab[-1, :], lab[:, 0], lab[:, -1]]))) - {0}
outside = np.isin(lab, list(outside_labels))
W = ~outside
check(not W[0, :].any() and not W[-1, :].any() and not W[:, 0].any() and not W[:, -1].any(), 'frame outside W')
check(np.array_equal(W, W[:, ::-1]), 'W symmetric')
log('  grid %d x %d boxes of side 1/64 over [%.1f,%.1f]x[%.1f,%.1f]; marked (T-enclosure) %d; W = %d boxes (area %.3f)' % (
    NX, NY, X0, X1, -Y1, Y1, mark.sum(), W.sum(), W.sum() * HG * HG))
# every piece of e1 (and its cones, initial boxes, the disk at v) must lie in W
Cbb = enclosure_pieces(CKEYS, [(crit['v'], TRAP['v'])])
tmp = np.zeros_like(mark)
for bb in Cbb:
    bbox_mark(*bb, tmp)
EXTRA = tmp & ~W
log('  enclosure of e1 = sep(s1->m) u sep(s1->v) (with cones, initial boxes, D(v)): grid boxes in W: %d, outside W: %d' % (
    (tmp & W).sum(), EXTRA.sum()))
if EXTRA.any():
    ii, jj = np.nonzero(EXTRA)
    log('    boxes outside W have centres with x in [%.4f, %.4f], y in [%.4f, %.4f]; they are added to the exclusion below' % (
        X0 + (ii.min() + 0.5) * HG, X0 + (ii.max() + 0.5) * HG, -Y1 + (jj.min() + 0.5) * HG, -Y1 + (jj.max() + 0.5) * HG))

log('\n[5] Exclusion of zeros and critical points on W (upper half; the lower half follows by symmetry)')
# uniqueness disks
UNI_C = {}
for k in ('m', 'v', 'u'):
    UNI_C[k] = (crit[k], TRAP[k])            # sup|w|<1 there: G injective
for k in ('s1', 's2', 't1', 't2'):
    r = 0.04
    B = PhiBox(crit[k], r)
    w0, ew = B.w_ball()
    okk = B.ok and (abs(w0) - ew).lower() > 1
    check(okk, 'uniqueness disk ' + k)
    UNI_C[k] = (crit[k], r)
    log('  D(%s, %g): |w| >= %.4f > 1 on it -> G injective (at most one critical point)' % (k, r, float((abs(w0) - ew).lower())))
UNI_Z = {}
for k in ('a', 'b'):
    r = 0.02
    PB = PlainBox(zer[k], r)
    t1, e1 = PB.gprime_ball()
    okk = (abs(t1).lower() > e1)
    check(okk, 'uniqueness disk zero ' + k)
    UNI_Z[k] = (zer[k], r)
    log('  D(%s, %g): |g\'-g\'(centre)| < |g\'(centre)| on it -> g injective (at most one zero): %s' % (k, r, okk))


def box_in_disk(cx, cy, hq, disk):
    """exact test, in rational arithmetic on the binary64 data, that the closed square [cx +- hq] x [cy +- hq] lies in
    the open disk D(zc, r) (a disk is convex, so it suffices to test the four corners)."""
    zc, r = disk
    X, Y, H = Fraction(cx), Fraction(cy), Fraction(hq)
    ZX, ZY, R2 = Fraction(zc.real), Fraction(zc.imag), Fraction(r) ** 2
    for sx in (-1, 1):
        for sy in (-1, 1):
            if not ((X + sx * H - ZX) ** 2 + (Y + sy * H - ZY) ** 2 < R2):
                return False
    return True


STATS = {'boxes': 0, 'evals': 0, 'fail': 0, 'crit_known': set(), 'zero_known': set()}


def excl(cx, cy, hq, depth):
    STATS['evals'] += 1
    rho = hq * math.sqrt(2) * (1 + 1e-9)
    c = complex(cx, cy)
    try:
        B = PhiBox(c, rho)
    except ValueError:
        B = None
    if B is not None and B.ok:
        G0, rG = B.G_ball()
        if (abs(G0) - rG).lower() > 0:
            return True
        for k, d in UNI_C.items():
            if box_in_disk(cx, cy, hq, d):
                STATS['crit_known'].add(k)
                return True
    else:
        # plain Taylor form: no zero (or inside a zero-uniqueness disk) and no zero of H = g' - conj(z) g
        PB = PlainBox(c, rho)
        inZ = [k for k, d in UNI_Z.items() if box_in_disk(cx, cy, hq, d)]
        if (PB.g_excl() or inZ) and PB.H_excl():
            if inZ and not PB.g_excl():
                STATS['zero_known'].add(inZ[0])
            return True
    if depth >= 7:
        STATS['fail'] += 1
        if STATS['fail'] <= 10:
            log('   exclusion failed at box centre %.6f%+.6fi half-side %.2e' % (cx, cy, hq))
        return False
    h2 = hq / 2
    ok = True
    for sx in (-1, 1):
        for sy in (-1, 1):
            ok = excl(cx + sx * h2, cy + sy * h2, h2, depth + 1) and ok
    return ok


t0 = time.time()
allok = True
j_mid = NY // 2           # rows j >= j_mid have y >= 0
for i in range(NX):
    for j in range(j_mid, NY):
        if W[i, j]:
            STATS['boxes'] += 1
            cx = X0 + (i + 0.5) * HG; cy = -Y1 + (j + 0.5) * HG
            allok = excl(cx, cy, HG / 2, 0) and allok
ne = 0
for i in range(NX):
    for j in range(NY):
        if EXTRA[i, j]:
            ne += 1
            cx = X0 + (i + 0.5) * HG; cy = -Y1 + (j + 0.5) * HG
            allok = excl(cx, cy, HG / 2, 0) and allok
log('  additional boxes (e1 enclosure outside W) checked:', ne)
check(allok, 'exclusion on W and on the e1 enclosure')
log('  W boxes (upper half) %d, box evaluations %d, failures %d, time %.0fs' % (STATS['boxes'], STATS['evals'], STATS['fail'], time.time() - t0))
log('  boxes accepted only through uniqueness disks of critical points:', sorted(STATS['crit_known']))
log('  boxes accepted only through uniqueness disks of zeros:', sorted(STATS['zero_known']))
log('  => in W (and in the e1 enclosure) the zeros of g are exactly a, conj(a), b, and the critical points of U are exactly')
log('     m, v, u, conj(u), s1, conj(s1), s2, t1, conj(t1), t2 (each in its uniqueness disk, located by Krawczyk).')

log('\n[6] The segment from Re(a) up to a misses the enclosure of e1')
x0 = zer['a'].real
RX0, RX1 = Fraction(x0) - Fraction(KR), Fraction(x0) + Fraction(KR)
RY0, RY1 = Fraction(0), Fraction(zer['a'].imag) + 2 * Fraction(KR)
CORNERS = [(RX0, RY0), (RX1, RY0), (RX1, RY1), (RX0, RY1)]


def disk_misses_rect(c, r):
    cx, cy = Fraction(c.real), Fraction(c.imag)
    dx = max(RX0 - cx, Fraction(0), cx - RX1); dy = max(RY0 - cy, Fraction(0), cy - RY1)
    return dx * dx + dy * dy > Fraction(r) ** 2


def poly_misses_rect(quad):
    P = [(Fraction(q.real), Fraction(q.imag)) for q in quad]
    n = len(P)
    if (max(p[0] for p in P) < RX0 or min(p[0] for p in P) > RX1 or
            max(p[1] for p in P) < RY0 or min(p[1] for p in P) > RY1):
        return True
    sg = 1 if sum(P[k][0] * P[(k + 1) % n][1] - P[(k + 1) % n][0] * P[k][1] for k in range(n)) > 0 else -1
    for k in range(n):
        (ax, ay), (bx, by) = P[k], P[(k + 1) % n]
        if all(sg * ((by - ay) * (x - ax) - (bx - ax) * (y - ay)) > 0 for (x, y) in CORNERS):
            return True
    return False


hit = False
for key in CKEYS:
    sc, ep, kap, A, P1 = CONES[key]
    cK = sc + (A / 2) * ep
    rK = math.sqrt((A / 2) ** 2 + (kap * A) ** 2) + 4 * KR
    if not disk_misses_rect(cK, rK) or not all(poly_misses_rect(q) for q in [P1] + TUBES[key]):
        hit = True
for (zc, r) in [(crit['v'], TRAP['v']), (crit['m'], TRAP['m'])]:
    if not disk_misses_rect(zc, r):
        hit = True
check(not hit, 'segment from Re a to a avoids e1')
log('  rectangle [Re a~ - %g, Re a~ + %g] x [0, Im a~ + %g], which contains the segment from Re a to a: '
    'disjoint from all pieces of the e1 enclosure (exact test): %s' % (KR, KR, 2 * KR, not hit))
log('  Re a = %.6f lies in (m, v) = (%.6f, %.6f)' % (x0, crit['m'].real, crit['v'].real))

log('\nALL FAILURES:', FAIL)
log('RESULT:', 'CERTIFIED' if not FAIL else 'NOT CERTIFIED')
