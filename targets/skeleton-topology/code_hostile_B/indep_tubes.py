"""Independent re-verification (hostile audit B) of the constructor's flow tubes (C4) and cones (C3)
for the five upper ascending separatrices, using indep_tm.LS (Taylor series of L = g'/g by exact ball recurrence,
Cauchy tail bound from an order-22 Lagrange model of g), not ballg.py.  Geometry (cones, P1, quadrilaterals, centres) is read from the pickled certificate data /tmp/hb_state.pkl
produced by dump_state.py; every property used in the proof is re-checked here.
Usage: python3 indep_tubes.py OUT.txt [keys...]"""
import sys, math, pickle, time
from fractions import Fraction
from flint import arb, acb
from indep_tm import LS

OUT = open(sys.argv[1], 'w')
ONLY = sys.argv[2:]
S = pickle.load(open('/tmp/hb_state.pkl', 'rb'))
crit, TRAP, KR = S['crit'], S['TRAP'], S['KR']
FAIL = []
NEVAL = [0]
MARG = []          # (relative margin, key, label) for the tightest segments


def log(*a):
    s = ' '.join(str(x) for x in a)
    print(s, flush=True); OUT.write(s + '\n'); OUT.flush()


def check(c, msg):
    if not c:
        FAIL.append(msg); log('  FAIL:', msg)
    return c


def rho_float(r_arb):
    return float(r_arb.upper()) * (1 + 1e-12) + 1e-300


def seg_check(P, Q, n, maxdepth=22):
    """certify Re(G(z) n) > 0 on the closed segment [P, Q] (P, Q exact doubles, n exact acb)."""
    Pa, Qa = acb(P), acb(Q)
    d = Qa - Pa
    absn = abs(n).upper()
    stack = [(Fraction(0), Fraction(1), 0)]
    worst = None
    L0 = abs(Q - P)
    # initial split into pieces of length <= 1e-2 (sub-disk radius <= 5e-3 = R/10)
    k0 = max(1, int(math.ceil(L0 / 1e-2)))
    stack = [(Fraction(i, k0), Fraction(i + 1, k0), 0) for i in range(k0)]
    while stack:
        s0, s1, dep = stack.pop()
        sm = (s0 + s1) / 2
        Zm = Pa + d * arb(sm.numerator) / sm.denominator
        c = complex(float(Zm.real.mid()), float(Zm.imag.mid()))
        half = abs(d) * arb((s1 - s0).numerator) / (2 * (s1 - s0).denominator)
        r = half + abs(Zm - acb(c))
        T = LS(c)
        NEVAL[0] += 1
        ok = False
        if T.ok:
            val = (T.G0 * n).real - T.G_rad(rho_float(r)) * absn
            if val.lower() > 0:
                ok = True
                rel = float(val.lower()) / float(absn)
                if worst is None or rel < worst:
                    worst = rel
        if not ok:
            if dep >= maxdepth:
                return False, None
            stack.append((s0, sm, dep + 1)); stack.append((sm, s1, dep + 1))
    return True, worst


def fr(z):
    return Fraction(z.real), Fraction(z.imag)


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def strictly_convex_ccw(q):
    p = [fr(z) for z in q]
    return all(cross(p[i], p[(i + 1) % 4], p[(i + 2) % 4]) > 0 for i in range(4))


def strictly_inside(q, z):
    p = [fr(x) for x in q]; zz = fr(z)
    return all(cross(p[i], p[(i + 1) % len(p)], zz) > 0 for i in range(len(p)))


def poly_checks(q, key, label, which):
    """which: subset of 'E','R','X','L' = entrance, right wall, exit gate, left wall for q = [A-, B-, B+, A+] (ccw).
    Inward normal of a ccw edge V->V' is i (V' - V)."""
    Am, Bm, Bp, Ap = q
    I = acb(0, 1)
    edges = {'R': (Am, Bm, +1), 'X': (Bm, Bp, -1), 'L': (Bp, Ap, +1), 'E': (Ap, Am, +1)}
    res = True
    for e in which:
        V, V2, sg = edges[e]
        n = sg * I * (acb(V2) - acb(V))          # inward (sg=+1) or outward (sg=-1) normal
        ok, worst = seg_check(V, V2, n)
        if ok:
            MARG.append((worst, key, '%s:%s' % (label, e)))
        res = res and ok
        if not ok:
            log('   segment check failed: %s %s %s' % (key, label, e))
    return res


SEPS = [('s1', 'v'), ('s1', 'm'), ('t1', 'u'), ('t1', 'm'), ('t2', 'u')]
if ONLY:
    SEPS = [k for k in SEPS if '%s-%s' % k in ONLY]
log('independent tube check: L-series order 16, R = 0.05, Lagrange order 22, prec 192; geometry from the certificate data')
for key in SEPS:
    t0 = time.time()
    s, tg = key
    sc, ep, kap, A, P1 = S['CONES'][key]
    pcs = S['TUBES'][key]
    log(' separatrix %s -> %s: %d pieces' % (s, tg, len(pcs)))
    # --- cone (C3): eps = sup |w - w~| over the cone of every saddle within 2e-10 of sc
    th = math.atan2(ep.imag, ep.real)
    epa = acb(arb(th).cos(), arb(th).sin())
    wabs = abs(S['wval'][s])
    wt = arb(wabs) * epa.conjugate() ** 2
    # cover the cone {sc + d + al e+ + be e-: 0 <= al <= A, |be| <= kap al, |d| <= 2e-10} by disks
    nA = 40
    eps = arb(0)
    for i in range(nA):
        al0, al1 = A * i / nA, A * (i + 1) / nA
        nb = max(1, int(math.ceil(2 * kap * al1 / (al1 - al0))))
        for jb in range(nb):
            be0 = -kap * al1 + 2 * kap * al1 * jb / nb
            be1 = be0 + 2 * kap * al1 / nb
            cm = sc + 0.5 * (al0 + al1) * ep + 0.5 * (be0 + be1) * 1j * ep
            rr = 0.5 * math.hypot(al1 - al0, be1 - be0) * (1 + 1e-9) + 1e-12 + 2e-10
            T = LS(cm)
            check(T.ok, 'cone disk g != 0')
            e_ = (abs(T.w0 - wt) + T.w_rad(rr)).upper()
            if e_ > eps:
                eps = e_
    c1 = (eps * (1 + arb(kap) ** 2)).upper() < (2 * arb(kap) * arb(wabs)).lower()
    c2 = (eps * (1 + arb(kap) ** 2).sqrt()).upper() < (arb(wabs) - 1).lower()
    check(c1 and c2, 'cone %s->%s' % key)
    log('   cone |w|=%.4f kappa=%g A=%g: eps <= %.4f; side condition %s, expansion condition %s' % (wabs, kap, A, float(eps), c1, c2))
    # --- P1: convex, contains the cone exit face of every saddle within 1.5e-10 of sc, four face conditions
    cor = lambda al, be: sc + al * ep + be * 1j * ep
    RF = [cor(A + a_ * 2.5e-10, b_ * (kap * A + 2.5e-10)) for a_, b_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    okP1 = strictly_convex_ccw(P1) and all(strictly_inside(P1, z) for z in RF)
    # P1 = [entrance-low, exit-low, exit-high, entrance-high]; as [A-, B-, B+, A+] its edges are E, R, X, L
    okP1 = okP1 and poly_checks(P1, key, 'P1', 'ERXL')
    check(okP1, 'P1 %s->%s' % key)
    # --- chain of pieces
    okchain = (pcs[0][0] == P1[1] and pcs[0][3] == P1[2])
    for k in range(len(pcs) - 1):
        okchain = okchain and pcs[k][1] == pcs[k + 1][0] and pcs[k][2] == pcs[k + 1][3]
    check(okchain, 'chain %s->%s' % key)
    okconv = all(strictly_convex_ccw(q) for q in pcs)
    check(okconv, 'convexity %s->%s' % key)
    oksegs = True
    for k, q in enumerate(pcs):
        oksegs = poly_checks(q, key, 'piece%d' % k, 'RXLE') and oksegs
    check(oksegs, 'tube segments %s->%s' % key)
    # --- last gate inside the trapping disk; trapping disk: inward flow on its circle (checked separately)
    last = pcs[-1]
    okend = all((abs(acb(p) - acb(crit[tg])).upper() < arb(TRAP[tg]) - arb(2e-10)) for p in (last[1], last[2]))
    check(okend, 'last gate in D(%s)' % tg)
    # --- the 10 known critical points are not in any piece or in P1 (distance > 1e-6 to every closed piece)
    known = []
    for k2, z in crit.items():
        known += [z, z.conjugate()]
    def dist_seg(p, q, z):
        dd = q - p; tt = max(0.0, min(1.0, ((z - p) * dd.conjugate()).real / abs(dd) ** 2)); return abs(p + tt * dd - z)
    dmin = min(min(dist_seg(q[i], q[(i + 1) % 4], z) for i in range(4)) for q in pcs + [P1] for z in known)
    okin = all(not strictly_inside(q, z) for q in pcs + [P1] for z in known) and dmin > 1e-6
    check(okin, 'known critical points outside pieces %s->%s' % key)
    log('   P1 ok %s; chain %s; convex %s; all %d segment conditions %s; last gate in D(%s,%g) %s; '
        'known crit pts outside pieces/P1 %s (min dist %.4f); time %.0fs, L-series evaluations so far %d' % (
            okP1, okchain, okconv, 4 * len(pcs), oksegs, tg, TRAP[tg], okend, okin, dmin, time.time() - t0, NEVAL[0]))

MARG.sort()
log(' smallest slack of an accepted sub-disk, (Re(G0 n) - rad |n|)/|n| (an artefact of the adaptive bisection, NOT the true minimum'
    ' of Re(G n)/|n|; for the true minima see float_scan_out.txt and indep_mpiv_out_B.txt):')
for m_, k_, l_ in MARG[:8]:
    log('   %.3e  %s %s' % (m_, k_, l_))
log('FAILURES:', FAIL)
log('RESULT:', 'INDEPENDENTLY VERIFIED' if not FAIL else 'NOT VERIFIED')
