# Curated by Paata Ivanisvili
"""Dimensions below 115: cover of 0<a<=a_n by cells [Q,P] (0<=H_f/a<=1, split only if necessary).  On each cell the following loop produces a
decreasing sequence of PROVED bounds: (1) bounds u of p/a and V of n^2<(z-1)^2>/a (scalar chain or joint semidefinite comparison);
(2) restriction of the long rays by isoperimetry (caps.py), radial linear programs, fourth cumulant bound of |T_4|, averaged tails (avgtail.py);
(3) again (1).  The cell is finished when the score Psi^+(u)<1."""
import sys, time
import hi_ind
hi_ind.REPAIR = True
from joint2 import *
import caps
import avgtail as AT
import moments
KE = sorted(ROWS)
RT = {}
MOM = False              # marginal moments of order 6,8,10 (moments.py) in the joint comparison: small gain only


def radinfo(C, D, c, dat, V, u):
    n = D.n; e = dat['e']
    rad = C.radial(D, c[0], c[1], c[3], dat['L'], V, u)
    R = caps.RadLP(n, dat['L'], amin(e['Vt'], rad['Vt']), amin(e['ds'], rad['ds']), C.r, rad['M'])
    ph = lambda t: ((t + 2) / 2 + 3 / (4 * t + 2)) * (t - 1) ** 2
    d1 = caps.monotone_sup(R, ph); v1 = caps.monotone_sup(R, lambda t: np.where(t <= 1, (t * t - 1) ** 2, t * (t * t - 1) ** 2))
    rad['ds'] = amin(rad['ds'], Q(Fraction(d1))); rad['Vt'] = amin(rad['Vt'], Q(Fraction(v1)))
    rad['T4'] = caps.t4_data(R, dat['L'])
    if c[0] > 0 and float(c[1]) * n > 4:
        if n not in RT:
            RT[n] = AT.rho_table(n, R)
        rad['S'], rad['mst'] = AT.avg_data(n, dat, R, RT[n], np.sqrt(up(dat['M'][4])))
    if MOM and c[0] > 0 and float(c[1]) * n > 5:
        rad['mom'] = moments.mom_data(R, dat['L'], up(dat['A'][2]), caps)
    return rad


def chainV(D, dat):
    n = D.n; w = dat['w']
    return sum((w[j] / Q(Fraction(ell(j, n), n)) ** 2 for j in w), arb(0)) + dat['tl'][14] / Q(Fraction(ell(14, n), n)) ** 2


def refresh(C, D, c, rad, V, u, k=2):
    for _ in range(k):
        dat = {}; bound(D, *c, data=dat, rad=rad)
        cv = chainV(D, dat); assert cv < Q("0.2")               # so the starting value V=0.2 of cell() is never used
        V = amin(V, cv); rad = radinfo(C, D, c, dat, V, u)
    return rad, V


def sdp(J, c, dat, e, obj=None):
    P, ob, dat = build(J, *c, e, dat=dat); extend(J, P, dat, *c)
    if obj == "V":
        ob = objV(J, P, dat)
    sol, lr, psd, sz = solve(P, ob)
    if "Solved" not in str(sol.status) and "Insufficient" not in str(sol.status):
        return None
    return certify(P, ob, sol.z, lr, psd, sz)[0]


def cell(J, C, c, log):
    D = J.D; rad = None; u, V = Q(3), Q("0.2"); prev = 99.0
    # stage 1: scalar chain with caps
    for it in range(9):
        r = bound(D, *c, info=True, rad=rad)
        assert it or r[1] < 3                              # so the starting value u=3 is never used
        sc = up(r[0]); u = amin(u, r[1])
        if sc < 1:
            return True, sc, "scalar %d" % it
        if sc > prev - .02 or (it and float(c[1]) * D.n > 5.5):      # the scalar chain will not finish this cell
            break
        prev = sc
        rad, V = refresh(C, D, c, rad, V, u, 1)
        if float(c[1]) * D.n > 5.5:
            break
    # stage 2: joint comparison
    a = float(c[1]) * D.n
    e = 33 if a > 9 else 27 if a > 6 else 22
    prev = up(u); best = 99.0
    for it in range(14):
        dat = {}; bound(D, *c, data=dat, rad=rad)
        res = {}

        def attempt(e_):
            b = sdp(J, c, dat, e_)
            if b is not None:
                res[e_] = up(b)
                return b
            return u
        u = amin(u, attempt(e)); sc = up(score(u, c[0]))
        if sc < 1:
            return True, sc, "joint %d eps %d" % (it, e)
        v = sdp(J, c, dat, e, "V"); V = amin(V, v) if v is not None else V          # needed only if the loop goes on
        i = KE.index(e)
        if up(u) > prev - .01 or it == 0:                     # little progress (or first round): try the neighbouring eps
            for j in (i - 1, i + 1):
                if 0 <= j < len(KE):
                    u = amin(u, attempt(KE[j])); sc = up(score(u, c[0]))
                    if sc < 1:
                        return True, sc, "joint %d eps %d" % (it, KE[j])
            if res:
                e = KE[KE.index(min(res, key=res.get))]
        elif i > 0 and it % 2 == 1:
            e = KE[i - 1]                                        # the best eps decreases with u
        best = min(best, sc)
        print("      it", it, "p/a<=%.4f" % up(u), "score %.4f" % sc, "V %.4f" % up(V), "eps", e, file=log, flush=True)
        if up(u) > prev - .003:
            break
        prev = up(u)
        rad, V = refresh(C, D, c, rad, V, u)
    return False, best, "joint stalled"


def run(n, grid=None, hsplit=True, start=0):
    t0 = time.time(); log = open(os.path.join(os.environ.get("LOGDIR", "."), "caps_%d.log" % n), "w")
    J = JDim(n); C = caps.Caps(n); caps.check_ratio()
    rmax = J.D.rmax
    g = grid or ([0, 1.5, 2.5, 3.25, 4.25, 5.25, 6.5, 8, 10, 12.5, 15] if n >= 109 else
                 [0, 1.5, 2.5, 3.25, 4.25, 5.25, 6.5, 8, 9.25, 10.5, 11.75, 13, 14.5, 16] if n >= 105 else
                 [0, 1.5, 2.5, 3.25, 3.75, 4.25, 4.75, 5.25, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16])      # narrower cells give better bounds
    g = [x for x in g if x >= start]
    pts = [Fraction(str(x)) / n for x in g if x < float(rmax) * n - .5] + [rmax]
    st = [(pts[i], pts[i + 1], Fraction(0), Fraction(1)) for i in range(len(pts) - 1)][::-1]
    cells = []; worst = 0; fail = []
    while st:
        c = st.pop()
        ok, s, how = cell(J, C, c, log)
        print("a in [%.3f,%.3f] h in [%.2f,%.2f]" % (c[0] * n, c[1] * n, c[2], c[3]), ok, "%.5f" % s, how, "t=%.0fs" % (time.time() - t0), file=log, flush=True)
        if ok:
            cells.append(how.split()[0]); worst = max(worst, s); continue
        if s > 1.05 and c[2] == 0 and c[3] == 1 and hsplit and (c[1] - c[0]) * n < 2:
            st += [(c[0], c[1], Fraction(0), Fraction(17, 20)), (c[0], c[1], Fraction(17, 20), Fraction(1))]
        elif (c[1] - c[0]) * n > .3:
            m = (c[0] + c[1]) / 2; st += [(m, c[1], c[2], c[3]), (c[0], m, c[2], c[3])]
        else:
            fail.append(tuple(round(float(x), 4) for x in c)); print("FAIL", fail[-1], file=log, flush=True)
            if len(fail) > 3:
                break
    print("n=%d%s proved=%s cells=%d (scalar %d, joint %d) worst=%.6f time=%.0fs %s" % (n, " a>=%s" % start if start else "", not fail and not st, len(cells), cells.count("scalar"), cells.count("joint"), worst, time.time() - t0, fail or ""), flush=True)


if __name__ == "__main__":
    args = sys.argv[1:]; start = 0
    if args[0] == "--from":                                  # only the cells with a >= start
        start = float(args[1]); args = args[2:]
    for x in args:
        run(int(x), start=start)
