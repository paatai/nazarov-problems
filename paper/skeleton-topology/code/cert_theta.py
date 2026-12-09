"""Computer-assisted certification of the configuration Theta for the explicit real polynomial g of degree 199 whose
coefficients are the binary64 numbers in g125_coeffs.txt: the facts (C1)-(C6) of Proposition 8.3 of the paper, which
give Theorem 1.11.  Numerical steps (float64) only *propose* objects (centres, cone axes, tubes); every claim used in
the proof is checked with Arb ball arithmetic through ballg.py, or with exact rational arithmetic on binary64 data.
Part 2 (region W, exclusion of zeros and critical points, the segment test) is cert_theta_W.py, run in the same process.
Single-threaded.  Usage (in this folder): python3 cert_theta.py [OUT.txt]   (default output: cert_theta.txt)"""
import sys, math, time
from fractions import Fraction
import numpy as np
from flint import arb, acb
import ballg
from ballg import PhiBox, PlainBox, up

OUT = open(sys.argv[1] if len(sys.argv) > 1 else 'cert_theta.txt', 'w')
FAIL = []


def log(*a):
    s = ' '.join(str(x) for x in a)
    print(s, flush=True)
    OUT.write(s + '\n'); OUT.flush()


def check(cond, msg):
    if not cond:
        FAIL.append(msg)
        log('  FAIL:', msg)
    return cond


coef = ballg.load('g125_coeffs.txt')
CF = np.array(coef, dtype=np.complex128)
KDEG = len(CF)


def ev(z):
    z = np.asarray(z, dtype=np.complex128)
    f = np.zeros_like(z); f1 = np.zeros_like(z); f2 = np.zeros_like(z)
    for k in range(KDEG - 1, -1, -1):
        f2 = f2 * z + 2 * f1
        f1 = f1 * z + f
        f = f * z + CF[k]
    return f, f1, f2


def Gf(z):
    f, f1, _ = ev(z)
    return f1 / f - np.conj(z)


def wf(z):
    f, f1, f2 = ev(z)
    L = f1 / f
    return f2 / f - L * L


def newton_crit(z):
    for _ in range(60):
        G = complex(Gf(z)); w = complex(wf(z))
        a11, a12, a21, a22 = (w - 1).real, -w.imag, w.imag, (w + 1).real
        det = a11 * a22 - a12 * a21
        dx = (a22 * G.real - a12 * G.imag) / det
        dy = (-a21 * G.real + a11 * G.imag) / det
        z = z - complex(dx, dy)
        if abs(complex(dx, dy)) < 1e-15:
            break
    return z


def newton_zero(z):
    for _ in range(60):
        f, f1, _ = ev(z)
        d = complex(f / f1)
        z -= d
        if abs(d) < 1e-15:
            break
    return z


# ---------------------------------------------------------------- Krawczyk
def krawczyk_crit(zc, r):
    """2D Krawczyk for G = L - conj(z) on the square [zc +- r]^2. Returns (ok, w ball, ew)."""
    c = complex(zc)
    t = ballg.taylor(c)
    G0 = t[1] / t[0] - acb(c).conjugate()
    B = PhiBox(c, r * math.sqrt(2) * (1 + 1e-9))
    if not B.ok:
        return False, None, None
    w0, ew = B.w_ball()
    wn = complex(wf(c))
    a11, a12, a21, a22 = (wn - 1).real, -wn.imag, wn.imag, (wn + 1).real
    det = a11 * a22 - a12 * a21
    Y = [[a22 / det, -a12 / det], [-a21 / det, a11 / det]]
    re_w = w0.real + arb(0, 1) * ew; im_w = w0.imag + arb(0, 1) * ew
    Jm = [[re_w - 1, -im_w], [im_w, re_w + 1]]
    F = [G0.real, G0.imag]
    rr = arb(0, r)
    ok = True
    for i in range(2):
        k = -(arb(Y[i][0]) * F[0] + arb(Y[i][1]) * F[1])
        for j in range(2):
            mij = (1 if i == j else 0) - (arb(Y[i][0]) * Jm[0][j] + arb(Y[i][1]) * Jm[1][j])
            k += mij * rr
        ok = ok and (abs(k).upper() < arb(r))
    return ok, w0, ew


def krawczyk_zero(zc, r):
    c = complex(zc)
    t = ballg.taylor(c)
    PB = PlainBox(c, r)
    t1, e1 = PB.gprime_ball()
    y = 1 / complex(ev(c)[1])
    ya = acb(y)
    q = up(abs(1 - ya * t1) + abs(ya) * e1)
    lhs = up(abs(ya * t[0]) + q * arb(r))
    return lhs < arb(r), t1, e1


# ---------------------------------------------------------------- segment checks
NSEG = [0]


def seg_ok(P, Q, side, depth=0, maxdepth=14, na=None):
    """certify <grad U, n> = Re(G n) > 0 on the closed segment [P,Q] (P, Q doubles), where
    n = side * i * (Q - P) is computed exactly in Arb from the endpoints of the top-level segment."""
    NSEG[0] += 1
    if na is None:
        na = acb(0, side) * (acb(Q) - acb(P))
    c = (P + Q) / 2
    rho = abs(Q - P) / 2 * (1 + 1e-9) + 1e-13      # covers the float rounding of the midpoint
    try:
        B = PhiBox(c, rho)
    except ValueError:
        B = None
    if B is not None and B.ok:
        G0, rG = B.G_ball()
        val = (G0 * na).real - rG * abs(na)
        if val.lower() > 0:
            return True
    if depth >= maxdepth:
        return False
    return (seg_ok(P, c, side, depth + 1, maxdepth, na) and seg_ok(c, Q, side, depth + 1, maxdepth, na))


# ---------------------------------------------------------------- geometry (exact on doubles)
def fr(z):
    return Fraction(z.real), Fraction(z.imag)


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def convex_ccw(quad):
    """exact test that the polygon (list of complex, ccw) is strictly convex."""
    pts = [fr(z) for z in quad]
    n = len(pts)
    return all(cross(pts[i], pts[(i + 1) % n], pts[(i + 2) % n]) > 0 for i in range(n))


def inside_convex(quad, z):
    pts = [fr(q) for q in quad]
    p = fr(z)
    n = len(pts)
    return all(cross(pts[i], pts[(i + 1) % n], p) > 0 for i in range(n))


def seg_dist2(p, q, z):
    """exact squared distance from z to the segment [p, q] (binary64 data, rational arithmetic)."""
    (px, py), (qx, qy), (zx, zy) = fr(p), fr(q), fr(z)
    dx, dy = qx - px, qy - py
    t = min(Fraction(1), max(Fraction(0), ((zx - px) * dx + (zy - py) * dy) / (dx * dx + dy * dy)))
    ex, ey = px + t * dx - zx, py + t * dy - zy
    return ex * ex + ey * ey


# ---------------------------------------------------------------- numerical flow
def unitflow(z):
    g = np.conj(Gf(z))
    return g / abs(g)


def rk4_curve(z0, drift, h, nmax, stop, hmin=1e-6, amax=0.004):
    """integrate dz/ds = T + drift*i*T (T unit ascending direction) with step control on the turning
    angle per step (<= amax); returns array of points."""
    pts = [z0]
    z = z0
    hmax = h
    def F(z):
        T = complex(unitflow(z))
        return T + drift * 1j * T
    hc = min(hmax, 1e-4)
    for _ in range(nmax):
        while True:
            k1 = F(z); k2 = F(z + hc / 2 * k1); k3 = F(z + hc / 2 * k2); k4 = F(z + hc * k3)
            zn = z + hc / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            ang = abs(np.angle(F(zn) / k1))
            if ang > amax and hc > hmin:
                hc /= 2
                continue
            break
        z = zn
        pts.append(z)
        if ang < amax / 4:
            hc = min(hmax, hc * 1.5)
        if stop(z):
            break
    return np.array(pts)


def cross_line(poly, z0, t, i0, win=3000):
    """first crossing (from index i0, within a window) of the polyline poly with the line through z0
    normal to t: returns (signed coordinate along i*t, index)."""
    n = 1j * t
    i0 = max(i0, 0)
    seg = poly[i0:i0 + win]
    s = ((seg - z0) * np.conj(t)).real
    idx = np.nonzero((s[:-1] <= 0) & (s[1:] > 0) | (s[:-1] >= 0) & (s[1:] < 0))[0]
    if len(idx) == 0:
        return None, None
    best = None
    for i in idx:
        th = s[i] / (s[i] - s[i + 1])
        p = seg[i] + th * (seg[i + 1] - seg[i])
        lam = ((p - z0) * np.conj(n)).real
        if best is None or abs(lam) < abs(best[0]):
            best = (lam, i0 + i)
    if abs(best[0]) > 0.2:
        return None, None
    return best


# ---------------------------------------------------------------- data
log('cert_theta: polynomial of degree', KDEG - 1, 'coefficients g125_coeffs.txt (exact doubles), Arb prec 128, J =', ballg.J)
crit0 = {'m': 2.786870, 'v': 5.055160, 's2': 4.763096, 's1': 5.294019 + 0.659764j, 't1': 6.158094 + 0.785686j,
         't2': 6.972121, 'u': 8.092893 + 1.983233j}
zero0 = {'a': 4.465769 + 0.731926j, 'b': 6.273705}
crit = {}
for k, z in crit0.items():
    zz = newton_crit(complex(z))
    if not isinstance(z, complex):
        zz = complex(zz.real, 0.0)
    crit[k] = zz
zer = {k: newton_zero(z) for k, z in zero0.items()}
zer['b'] = complex(zer['b'].real, 0.0)

log('\n[1] Krawczyk enclosures (square half-width r around the float centre)')
KR = 1e-10
wval = {}
wball = {}
for k, z in crit.items():
    ok, w0, ew = krawczyk_crit(z, KR)
    if w0 is None:
        check(False, 'Krawczyk crit ' + k + ' (no enclosure)')
        continue
    aw = abs(w0)
    kind = 'max' if (aw + ew).upper() < 1 else ('saddle' if (aw - ew).lower() > 1 else '??')
    wval[k] = complex(wf(z))
    wball[k] = (w0, ew)          # w(p) lies in the ball B(w0, ew) for the critical point p in the square
    check(ok and kind != '??', 'Krawczyk crit ' + k)
    log('  %-3s centre %.15f%+.15fi  r=%g  unique zero of G: %s  |w| in [%.6f, %.6f] -> %s' % (
        k, z.real, z.imag, KR, ok, float((aw - ew).lower()), float((aw + ew).upper()), kind))
    if k in ('m', 'v', 'u'):
        check(kind == 'max', k + ' is max')
    else:
        check(kind == 'saddle', k + ' is saddle')
for k, z in zer.items():
    ok, t1, e1 = krawczyk_zero(z, KR)
    check(ok, 'Krawczyk zero ' + k)
    log('  %-3s zero centre %.15f%+.15fi r=%g unique simple zero of g: %s  |g\'| ~ %.3e' % (k, z.real, z.imag, KR, ok, float(abs(t1).mid())))
for k in ('m', 's2', 'v', 't2'):
    log('  %s is real (symmetric Krawczyk square contains a unique, hence real, critical point); w = %.6f' % (k, wval[k].real))
# w is real at the real critical points s2, t2 (real coefficients); its sign is certified from the Arb ball of w
# over the Krawczyk square, not from the float value.
ws2_lo = (wball['s2'][0].real - wball['s2'][1]).lower()
wt2_hi = (wball['t2'][0].real + wball['t2'][1]).upper()
check(ws2_lo > 1 and wt2_hi < -1, 'types of s2 (w>1) and t2 (w<-1), from the Arb enclosure of w')
log('  certified from the Arb enclosure of w on the Krawczyk squares: w(s2) >= %.6f > 1, w(t2) <= %.6f < -1' % (
    float(ws2_lo), float(wt2_hi)))
order = [crit['m'].real, crit['s2'].real, crit['v'].real, zer['b'].real, crit['t2'].real]
check(all(order[i] + 1e-9 < order[i + 1] for i in range(4)), 'order m<s2<v<b<t2')
log('  real order m < s2 < v < b < t2:', ['%.6f' % x for x in order])
check(crit['m'].real + 1e-9 < zer['a'].real < crit['v'].real - 1e-9, 'm < Re a < v')

log('\n[2] Trapping disks at the maxima: sup|w| over the disk (single phi-box) and inward flow')
TRAP = {'m': 0.1, 'v': 0.08, 'u': 0.1}
for k, r in TRAP.items():
    B = PhiBox(crit[k], r)
    w0, ew = B.w_ball()
    q = up(abs(w0) + ew)
    cond = B.ok and q < 1 and arb(KR * 1.5) < arb(r) * (1 - q) / (1 + q)
    check(cond, 'trap disk ' + k)
    log('  D(%s, %g): g != 0: %s, sup|w| <= %.4f < 1 -> forward invariant, unique critical point, all orbits -> %s' % (
        k, r, B.ok, float(q), k))

log('\n[3] Saddle cones, initial boxes and flow tubes for the five upper ascending separatrices')
SEPS = [('s1', 'v'), ('s1', 'm'), ('t1', 'u'), ('t1', 'm'), ('t2', 'u')]
PAR = {'s1': (0.05, 0.015), 't1': (0.1, 0.05), 't2': (0.1, 0.05)}   # kappa, A
TUBES = {}
CONES = {}


def direction_to(s, target):
    w = wval[s]
    ep = np.exp(-0.5j * np.angle(w))
    # follow both branches numerically and pick the one that reaches target
    for sg in (1, -1):
        z = crit[s] + sg * 1e-4 * ep
        pts = rk4_curve(z, 0.0, 0.01, 3000, lambda z: abs(z - crit[target]) < 0.05 or abs(z - crit['m']) < 0.05
                        or abs(z - crit['u']) < 0.05 or abs(z - crit['v']) < 0.05)
        if abs(pts[-1] - crit[target]) < 0.05:
            return sg * ep, pts
    return None, None


for (s, tg) in SEPS:
    log(' separatrix %s -> %s' % (s, tg))
    sc = crit[s]
    kap, A = PAR[s]
    ep, _ = direction_to(s, tg)
    check(ep is not None, 'numerical branch %s->%s' % (s, tg))
    th = float(np.angle(ep))
    epa = acb(arb(th).cos(), arb(th).sin())
    ema = acb(0, 1) * epa
    wt = arb(abs(wval[s])) * (epa.conjugate() ** 2)     # w~ with e+ an exact eigenvector
    awt = arb(abs(wval[s]))
    # cone disk
    cK = sc + (A / 2) * ep
    rK = math.sqrt((A / 2) ** 2 + (kap * A) ** 2) + 4 * KR
    B = PhiBox(cK, rK)
    w0, ew = B.w_ball()
    eps = up(abs(w0 - wt) + ew)
    c1 = (eps * (1 + arb(kap) ** 2)).upper() < (2 * arb(kap) * awt).lower()
    c2 = (eps * (1 + arb(kap) ** 2).sqrt()).upper() < (awt - 1).lower()
    check(B.ok and c1 and c2, 'cone %s->%s' % (s, tg))
    log('   cone: kappa=%g A=%g eps=sup|w-w~| <= %.4f ; side cond %s, expansion cond %s' % (kap, A, float(eps), c1, c2))
    # initial rectangle P1 in cone coordinates: alpha in [A-eta, A+eta'], |beta| <= H0
    eta, etap, H0 = 0.15 * A, 0.4 * A, 2.0 * kap * A
    cor = lambda al, be: sc + al * ep + be * 1j * ep
    P1 = [cor(A - eta, -H0), cor(A + etap, -H0), cor(A + etap, H0), cor(A - eta, H0)]
    ok1 = seg_ok(P1[3], P1[0], +1)                      # entrance face, normal +i(P1[0]-P1[3]) ~ +e+
    ok2 = seg_ok(P1[0], P1[1], +1)                      # wall beta=-H0, inward ~ +e-
    ok3 = seg_ok(P1[2], P1[3], +1)                      # wall beta=+H0, inward ~ -e-
    ok4 = seg_ok(P1[1], P1[2], -1)                      # exit face (gate Sigma_1), normal ~ +e+
    RF = [cor(A + sg1 * 3 * KR, sg2 * (kap * A + 3 * KR)) for sg1, sg2 in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    ok5 = convex_ccw(P1) and all(inside_convex(P1, z) for z in RF)
    check(ok1 and ok2 and ok3 and ok4 and ok5, 'initial box %s->%s' % (s, tg))
    log('   initial box P1: entrance %s, walls %s %s, exit %s, contains exit face of cone %s' % (ok1, ok2, ok3, ok4, ok5))
    CONES[(s, tg)] = (sc, ep, kap, A, P1)
    # tube from Sigma_1
    zc0 = sc + (A + etap) * ep
    Ap0, Am0 = P1[2], P1[1]
    tgt = crit[tg]
    rT = TRAP[tg]
    drift = 0.05
    h = 0.0025
    stopf = lambda z: abs(z - tgt) < 0.3 * rT
    cen = rk4_curve(zc0, 0.0, h, 200000, stopf)
    lef = rk4_curve(Ap0, drift, h, 200000, lambda z: abs(z - tgt) < 0.2 * rT)
    rig = rk4_curve(Am0, -drift, h, 200000, lambda z: abs(z - tgt) < 0.2 * rT)
    # candidate gates at every centre point
    cand = []
    il = ir = 0
    for k in range(1, len(cen)):
        z = cen[k]
        t = complex(unitflow(z))
        lp, il2 = cross_line(lef, z, t, max(il - 5, 0))
        lm, ir2 = cross_line(rig, z, t, max(ir - 5, 0))
        if lp is None or lm is None:
            continue
        if lp <= 0 or lm >= 0:
            break
        il, ir = il2, ir2
        cand.append((z + lm * 1j * t, z + lp * 1j * t, z, t, lp, -lm))
        if abs(cand[-1][0] - tgt) < 0.9 * rT and abs(cand[-1][1] - tgt) < 0.9 * rT:
            break
    gates = [(Am0, Ap0, zc0, complex(ep), H0, H0)]
    sacc = 0.0
    for k in range(len(cand)):
        Gl = gates[-1]
        Am, Ap, z, t, wp, wm = cand[k]
        trig = (abs(z - Gl[2]) > 0.01 or abs(np.angle(t / Gl[3])) > 0.02
                or abs(wp / Gl[4] - 1) > 0.04 or abs(wm / Gl[5] - 1) > 0.04 or k == len(cand) - 1)
        if trig:
            if k > 0 and cand[k - 1][2] != Gl[2] and k != len(cand) - 1:
                gates.append(cand[k - 1])
            else:
                gates.append(cand[k])
    if gates[-1][2] != cand[-1][2]:
        gates.append(cand[-1])
    last = gates[-1]
    okend = abs(last[0] - tgt) < 0.9 * rT and abs(last[1] - tgt) < 0.9 * rT
    # rigorous check of the last gate inside the trap disk
    if okend:
        okend = all(up(abs(acb(p) - acb(tgt))) < arb(rT) - arb(2 * KR) for p in (last[0], last[1]))
    nbad = 0
    pieces = []

    def verify_piece(Ga, Gb):
        quad = [Ga[0], Gb[0], Gb[1], Ga[1]]
        okq = convex_ccw(quad)
        okg = okq and seg_ok(Gb[0], Gb[1], -1)        # gate A- -> A+, forward normal -i(A+ - A-)
        okl = okg and seg_ok(Ga[1], Gb[1], -1)        # left wall, inward normal -i d
        okr = okl and seg_ok(Ga[0], Gb[0], +1)        # right wall, inward normal +i d
        return okq and okg and okl and okr, quad, (okq, okg, okl, okr)

    ci = {id(c_): i for i, c_ in enumerate(cand)}
    for i in range(1, len(gates)):
        ok, quad, flags = verify_piece(gates[i - 1], gates[i])
        if ok:
            pieces.append(quad)
            continue
        # refine: use all intermediate candidate gates
        ia = ci.get(id(gates[i - 1]), -1)
        ib = ci.get(id(gates[i]), -1)
        sub = [gates[i - 1]] + [cand[j] for j in range(ia + 1, ib)] + [gates[i]]
        good = True
        subp = []
        for j in range(1, len(sub)):
            okj, qj, fj = verify_piece(sub[j - 1], sub[j])
            subp.append(qj)
            if not okj:
                good = False
                nbad += 1
                if nbad <= 6:
                    zb = sub[j][2]
                    log('    piece %d.%d bad: convex %s gate %s left %s right %s at %.5f%+.5fi, widths %.2e %.2e' % (
                        i, j, fj[0], fj[1], fj[2], fj[3], zb.real, zb.imag, sub[j][4], sub[j][5]))
        pieces.extend(subp)
    # the initial box P1 and the tube pieces must avoid all known critical points (and their mirror images): each centre
    # lies outside the polygon at distance > 1e-6 > sqrt(2) KR (exact test)
    okc = True
    d2min = None
    for quad in [P1] + pieces:
        for k2, zc_ in crit.items():
            for zz in (zc_, zc_.conjugate()):
                n_ = len(quad)
                d2 = min(seg_dist2(quad[i_], quad[(i_ + 1) % n_], zz) for i_ in range(n_))
                if inside_convex(quad, zz) or d2 <= Fraction(1, 10 ** 12):
                    okc = False
                if d2min is None or d2 < d2min:
                    d2min = d2
    log('   min distance from the 10 known critical points to P1 and the tube pieces (exact): %.6f' % math.sqrt(d2min))
    check(nbad == 0 and okend and okc, 'tube %s->%s' % (s, tg))
    wid = max(abs(g[1] - g[0]) for g in gates)
    log('   tube: %d pieces, max gate width %.4f, all pieces certified: %s, last gate inside D(%s,%g): %s, no critical point in P1 and pieces: %s' % (
        len(pieces), wid, nbad == 0, tg, rT, okend, okc))
    TUBES[(s, tg)] = pieces

log('  segment checks performed (incl. subdivisions):', NSEG[0])
log('\nFAILURES so far:', FAIL)
exec(open('cert_theta_W.py').read())
