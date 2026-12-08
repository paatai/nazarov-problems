"""Parts B-F (rigorous): saddle boxes (cone conditions), max trapping disks, flow-box chains for the ascending
separatrices of s1, s3, s5, and exact winding numbers.  Uses crit_zero_list.txt from cert_crit.py.

Conventions: Y = grad U_g = conj(g'/g) - z (ascending field).  Ascending separatrices of a saddle s are the two
Y-orbits that converge to s in backward Y-time; they "start" at a maximum m if they converge to m in forward Y-time.
"""
import numpy as np, sys, time, math
from fractions import Fraction as Fr
from diskarith import D, fields, load_coeffs, mul, sub, add, conj, mulc, addc, U as UNIT

C = load_coeffs('../code_B/g125_coeffs.txt')
CL = [float(c) for c in C]
R = (2.5, 8.5, -2.4, 2.4)
SQ2 = math.sqrt(2.0) * (1 + 1e-15)
OUT = []


def log(s):
    print(s); OUT.append(s); sys.stdout.flush()


# ---------------- Part A data ----------------
ZER, CRT = [], []
for line in open('crit_zero_list.txt'):
    t = line.split()
    if not t or t[0].startswith('#'):
        continue
    if t[0] == 'ZERO':
        ZER.append((complex(float(t[1]), float(t[2])), float(t[4])))
    elif t[0] == 'CRIT':
        CRT.append((complex(float(t[1]), float(t[2])), float(t[4]), t[5]))
ENCL = [('zero', z, r) for z, r in ZER] + [('crit', z, r) for z, r, _ in CRT]   # bbox half-size r


def find_crit(z):
    for c, r, typ in CRT:
        if abs(c - z) < 1e-6:
            return c, r, typ
    raise ValueError(z)


def find_zero(z):
    for c, r in ZER:
        if abs(c - z) < 1e-6:
            return c, r
    raise ValueError(z)


# ---------------- float evaluation (for constructing approximations only) ----------------
def evalf(z):
    g = 0j; g1 = 0j; g2 = 0j
    for c in reversed(CL):
        g2 = g2 * z + g1; g1 = g1 * z + g; g = g * z + c
    return g, g1, 2 * g2


def Yf(z):
    g, g1, _ = evalf(z)
    return (g1 / g).conjugate() - z


def wf(z):
    g, g1, g2 = evalf(z)
    L = g1 / g
    return g2 / g - L * L


# ---------------- generic rigorous segment positivity check ----------------
def seg_check(P, Q, Nv, maxK=256):
    """For each i verify <Y(z), Nv[i]> > 0 for all z on the exact segment [P[i], Q[i]] (float endpoints).
    Pieces of parameter length 1/K; on a piece f >= min(f(ends)) - |N||dz|^2 sup|w'|/8 (f'' = <conj(w' dz^2), N>).
    Returns (ok array, K used array, min margin array)."""
    P = np.asarray(P, complex); Q = np.asarray(Q, complex); Nv = np.asarray(Nv, complex)
    n = len(P)
    ok = np.zeros(n, bool); Kused = np.zeros(n, int); marg = np.full(n, np.nan)
    todo = np.arange(n); K = 1
    while len(todo) and K <= maxK:
        idx = np.repeat(todo, K); k = np.tile(np.arange(K), len(todo))
        Pi, Qi, Ni = P[idx], Q[idx], Nv[idx]
        dQ = Qi - Pi
        ta = k / K; tb = (k + 1) / K
        za = Pi + dQ * ta; zb = Pi + dQ * tb; zm = Pi + dQ * ((ta + tb) / 2)
        ez = 4 * UNIT * (np.abs(Pi) + np.abs(dQ)) + 1e-300
        Fa = fields(C, D(za, ez)); Fb = fields(C, D(zb, ez))
        hl = np.abs(dQ) / K * (1 + 1e-12)
        Fm = fields(C, D(zm, hl / 2 + ez), need_wp=True)
        fa = mulc(Fa['Y'], np.conj(Ni)); fb = mulc(Fb['Y'], np.conj(Ni))
        fa_lo = fa.c.real - fa.r * (1 + 1e-12); fb_lo = fb.c.real - fb.r * (1 + 1e-12)
        aN = np.abs(Ni) * (1 + 1e-12)
        M = aN * hl * hl * Fm['wp'].absup()
        Ysup = Fa['Y'].absup() + hl * (1 + Fm['w'].absup())
        m = np.minimum(fa_lo, fb_lo) - M / 8 * (1 + 1e-12) - 4 * UNIT * aN * Ysup * 2
        good = m > 0
        # aggregate per segment
        allgood = np.ones(len(todo), bool); mm = np.full(len(todo), np.inf)
        pos = np.repeat(np.arange(len(todo)), K)
        np.logical_and.at(allgood, pos, good)
        np.minimum.at(mm, pos, m)
        done = todo[allgood]
        ok[done] = True; Kused[done] = K; marg[done] = mm[allgood]
        todo = todo[~allgood]; K *= 2
    return ok, Kused, marg


# ---------------- exact geometry helpers ----------------
def cross_sign(ax, ay, bx, by):
    v = Fr(ax) * Fr(by) - Fr(ay) * Fr(bx)
    return (v > 0) - (v < 0)


def orient_quad(V):
    """exact orientation of quad V[0..3] (floats complex): +1 ccw convex, -1 cw convex, 0 otherwise"""
    s = []
    for k in range(4):
        a, b, c = V[k], V[(k + 1) % 4], V[(k + 2) % 4]
        # (b - a) x (c - b) with exact rationals
        v = (Fr(b.real) - Fr(a.real)) * (Fr(c.imag) - Fr(b.imag)) - (Fr(b.imag) - Fr(a.imag)) * (Fr(c.real) - Fr(b.real))
        s.append((v > 0) - (v < 0))
    if all(t == 1 for t in s):
        return 1
    if all(t == -1 for t in s):
        return -1
    return 0


def winding(poly, x):
    """exact winding number of the closed polygon poly (list of float complex) about float complex x"""
    px, py = Fr(x.real), Fr(x.imag)
    wn = 0
    n = len(poly)
    for i in range(n):
        a = poly[i]; b = poly[(i + 1) % n]
        ay, by = a.imag, b.imag
        if ay <= x.imag:
            if by > x.imag:
                v = (Fr(b.real) - Fr(a.real)) * (py - Fr(ay)) - (px - Fr(a.real)) * (Fr(by) - Fr(ay))
                if v > 0:
                    wn += 1
                elif v == 0:
                    raise ValueError('point on polygon')
        else:
            if by <= x.imag:
                v = (Fr(b.real) - Fr(a.real)) * (py - Fr(ay)) - (px - Fr(a.real)) * (Fr(by) - Fr(ay))
                if v < 0:
                    wn -= 1
                elif v == 0:
                    raise ValueError('point on polygon')
    return wn


# ---------------- Part D: max trapping disks ----------------
MAXD = {}


def cert_maxdisk(name, approx, rm, K=256):
    c, rc, typ = find_crit(approx)
    assert typ == 'max'
    th = 2 * np.pi * (np.arange(K) + 0.5) / K
    zk = c + rm * np.exp(1j * th)
    delta = rm * np.pi / K * 1.01 + 1e-13
    Fp = fields(C, D(zk, np.full(K, 1e-15)))
    Fd = fields(C, D(zk, np.full(K, delta)))
    Yd = D(Fp['Y'].c, Fp['Y'].r + delta * (1 + Fd['w'].absup()) * (1 + 1e-12))
    Zd = D(zk - c, np.full(K, delta + 1e-13))
    f = mul(Yd, conj(Zd))
    fhi = f.c.real + f.r * (1 + 1e-12)
    inward = bool(np.all(fhi < 0))
    # isolation: disk inside R, meets no zero disk, meets only its own crit square, which lies inside it
    insideR = (c.real - rm > R[0]) and (c.real + rm < R[1]) and (c.imag - rm > R[2]) and (c.imag + rm < R[3])
    iso = True
    for kind, z, r in ENCL:
        if kind == 'crit' and abs(z - c) < 1e-9:
            if not (math.hypot(r, r) * SQ2 + 1e-12 < rm):
                iso = False
            continue
        # bbox of enclosure vs disk: distance from c to the square/disk
        dx = max(abs(z.real - c.real) - r, 0); dy = max(abs(z.imag - c.imag) - r, 0)
        if not (math.hypot(dx, dy) > rm * (1 + 1e-9)):
            iso = False
    MAXD[name] = (c, rm)
    log('max disk %s: center %.12f%+.12fi radius %.3f: inward on circle %s (max <Y,z-c> upper bound %.3e), inside R %s, isolated %s'
        % (name, c.real, c.imag, rm, inward, fhi.max(), insideR, iso))
    return inward and insideR and iso


# ---------------- Part B: saddle boxes ----------------
SAD = {}


def cert_saddle(name, approx, r, mu, k=40):
    s, rc, typ = find_crit(approx)
    assert typ == 'saddle'
    w0 = wf(s)
    hu = complex(math.cos(-0.5 * np.angle(w0)), math.sin(-0.5 * np.angle(w0)))
    hs = 1j * hu
    ahu = abs(hu)
    # |zeta_s| <= |s - s~|/|h_u| <= sqrt2*rc/|h_u|
    zs = SQ2 * rc / ahu * (1 + 1e-12)
    rhoN = (zs + mu * (r + zs)) * 1.05 + 1e-9
    assert rhoN < r
    # cover N (zeta in [-r,r]x[-rhoN,rhoN]) by k x k small rectangles -> disks
    hx, hy = r / k, rhoN / k
    xi = -r + hx * (2 * np.arange(k) + 1); et = -rhoN + hy * (2 * np.arange(k) + 1)
    XI, ET = np.meshgrid(xi, et)
    zc = s + (XI.ravel() + 1j * ET.ravel()) * hu
    rad = math.hypot(hx, hy) * ahu * (1 + 1e-9) + 1e-13
    Fp = fields(C, D(zc, np.full(len(zc), 1e-15)))
    Fd = fields(C, D(zc, np.full(len(zc), rad)), need_wp=True)
    wdisk = D(Fp['w'].c, Fp['w'].r + rad * Fd['wp'].absup() * (1 + 1e-12))
    h2 = hu * hu / (hu * hu.conjugate()).real
    om = mulc(wdisk, h2)
    om = D(om.c, om.r + 16 * UNIT * np.abs(om.c))     # rounding of h2 (normalisation)
    p_lo = float(np.min(om.c.real - om.r)); q_max = float(np.max(np.abs(om.c.imag) + om.r))
    alpha = p_lo - 1; beta = p_lo + 1; b = c_ = q_max
    cond1 = alpha > 0
    cond2 = mu * (alpha + beta) > mu * mu * b + c_
    cond3 = beta > c_ / mu
    # isolation: disk containing N meets only the own crit square, no zero disk, inside R
    RN = math.hypot(r, rhoN) * ahu * (1 + 1e-9) + 1e-12
    iso = True
    for kind, z, rr in ENCL:
        if kind == 'crit' and abs(z - s) < 1e-9:
            continue
        dx = max(abs(z.real - s.real) - rr, 0); dy = max(abs(z.imag - s.imag) - rr, 0)
        if not (math.hypot(dx, dy) > RN):
            iso = False
    insideR = (s.real - RN > R[0]) and (s.real + RN < R[1]) and (s.imag - RN > R[2]) and (s.imag + RN < R[3])
    V = lambda a, bb: s + complex(a, bb) * hu      # float vertex
    SAD[name] = dict(s=s, hu=hu, hs=hs, r=r, rhoN=rhoN, mu=mu, V=V, rc=rc)
    log('saddle box %s: s~=%.12f%+.12fi |w(s~)|=%.5f r=%.3g rho_N=%.4g mu=%.2f: Re(omega)>=%.4f, |Im omega|<=%.4f;'
        ' alpha>0 %s, cone-invariance %s, vertical-expansion %s; isolated %s, inside R %s'
        % (name, s.real, s.imag, abs(w0), r, rhoN, mu, p_lo, q_max, cond1, cond2, cond3, iso, insideR))
    return cond1 and cond2 and cond3 and iso and insideR


# ---------------- Part C: flow-box chains ----------------
CHAINS = {}


def build_and_cert_chain(name, sad, side, maxname, hmax=0.002, dtmax=0.01, eps=1.5, dmin=0.0015, hq=0.002, tq=0.05, nrot=20):
    S = SAD[sad]; s, hu, hs, r, rhoN, V = S['s'], S['hu'], S['hs'], S['r'], S['rhoN'], S['V']
    cm, rm = MAXD[maxname]
    # exit segment S_0 = side of N: xi = side*r, eta in [-rhoN, rhoN]
    E1, E2 = V(side * r, -rhoN), V(side * r, rhoN)
    p0 = V(side * r, 0.0)
    # numerical centre path (RK4, not rigorous; only defines the polygon)
    P = [p0]; DT = [0.0]; z = p0
    while abs(z - cm) > 0.6 * rm:
        y = Yf(z); dt = min(hmax / abs(y), dtmax)
        k1 = y; k2 = Yf(z + 0.5 * dt * k1); k3 = Yf(z + 0.5 * dt * k2); k4 = Yf(z + dt * k3)
        z = z + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        P.append(z); DT.append(dt)
        if len(P) > 60000:
            log('chain %s: path did not reach the max disk' % name); return False
    P = np.array(P); TT = np.cumsum(np.array(DT))
    # decimate: quads of arc length ~hq
    keep = [0]; acc = 0.0; tacc = 0.0
    for i in range(1, len(P)):
        acc += abs(P[i] - P[i - 1]); tacc += DT[i]
        if acc >= hq or tacc >= tq or i == len(P) - 1:
            keep.append(i); acc = 0.0; tacc = 0.0
    P = P[keep]; TT = TT[keep]
    Yp = np.array([Yf(z) for z in P])
    n = len(P) - 1
    # widths: natural transversal transport (Liouville, div Y = -2): kappa = |Y_i|/|Y_j| e^{-2 dt};
    # the tube shrinks at most at 70% of the natural rate, grows e^{eps dt} faster than natural, floor dmin
    d = np.empty(n + 1); d[0] = rhoN
    for i in range(n):
        dt = TT[i + 1] - TT[i]
        kappa = abs(Yp[i]) / abs(Yp[i + 1]) * math.exp(-2 * dt)
        fac = max(kappa ** 0.7, kappa * math.exp(eps * dt)) if kappa < 1 else kappa * math.exp(eps * dt)
        d[i + 1] = max(d[i] * fac, dmin)
    nu = 1j * Yp / np.abs(Yp)
    # transversal directions: rotate gradually from the side direction of N (at i = 0) to the flow normal
    nu0 = hs if (hs * np.conj(nu[1])).real > 0 else -hs
    lam = np.minimum(1.0, np.arange(n + 1) / nrot)
    nu = (1 - lam) * nu0 + lam * nu
    nu = nu / np.abs(nu)
    Ap = P + d * nu; Am = P - d * nu
    # S_0 is exactly the side of N; orient so that '+' is on the side of nu_1
    if ((E2 - E1) * np.conj(nu[1])).real > 0:
        Ap[0], Am[0] = E2, E1
    else:
        Ap[0], Am[0] = E1, E2
    # last segment must lie in the open max disk
    endin = (abs(Ap[n] - cm) < rm * (1 - 1e-9)) and (abs(Am[n] - cm) < rm * (1 - 1e-9))
    # exact convexity and common orientation of all quads
    sig = None; convex = True
    for i in range(n):
        o = orient_quad([Am[i], Ap[i], Ap[i + 1], Am[i + 1]])
        if o == 0 or (sig is not None and o != sig):
            convex = False; break
        sig = o
    if not convex:
        log('chain %s: quad %d not convex/consistently oriented' % (name, i)); return False
    sg = 1j * sig
    # segment checks: transversal S_i (forward), lateral sides (inward)
    segP = np.concatenate([Am, Ap[:-1], Am[1:]])
    segQ = np.concatenate([Ap, Ap[1:], Am[:-1]])
    segN = np.concatenate([sg * (Ap - Am), sg * (Ap[1:] - Ap[:-1]), sg * (Am[:-1] - Am[1:])])
    ok, Ku, mg = seg_check(segP, segQ, segN)
    # bounding boxes of quads: inside R and disjoint from all enclosures (crit squares, zero disks)
    QX = np.stack([Am[:-1].real, Ap[:-1].real, Ap[1:].real, Am[1:].real]); QY = np.stack([Am[:-1].imag, Ap[:-1].imag, Ap[1:].imag, Am[1:].imag])
    x0, x1, y0, y1 = QX.min(0), QX.max(0), QY.min(0), QY.max(0)
    inR = bool(np.all((x0 > R[0]) & (x1 < R[1]) & (y0 > R[2]) & (y1 < R[3])))
    disj = True; closest = np.inf
    for kind, zc, rr in ENCL:
        sep = np.maximum(np.maximum(zc.real - rr - x1, x0 - zc.real - rr), np.maximum(zc.imag - rr - y1, y0 - zc.imag - rr))
        closest = min(closest, sep.min())
        if not np.all(sep > 1e-12):
            disj = False
    CHAINS[name] = dict(P=P, Ap=Ap, Am=Am, sad=sad, side=side, maxname=maxname, sig=sig)
    good = bool(ok.all()) and endin and inR and disj
    log('chain %s (%s side %+d -> %s): %d quads, path length %.3f, width in [%.2e, %.2e]; segment checks %d/%d ok '
        '(max pieces %d, min margin %.2e); last segment in max disk %s; quads in R %s; quads disjoint from all '
        'zero disks/crit squares %s (min bbox gap %.3f)  => %s'
        % (name, sad, side, maxname, n, np.sum(np.abs(np.diff(P))), d.min(), d.max(), ok.sum(), len(ok), Ku.max(),
           np.nanmin(mg) if ok.any() else np.nan, endin, inR, disj, closest, 'OK' if good else 'FAIL'))
    if not ok.all():
        bad = np.where(~ok)[0][:10]
        log('   failing segments (first): %s' % bad)
        for b_ in bad[:3]:
            F1 = fields(C, D(np.array([segP[b_], segQ[b_]])))
            fv = (F1['Y'].c * np.conj(segN[b_])).real
            log('     seg %d: P=%.6f%+.6fi Q=%.6f%+.6fi |Q-P|=%.2e f(P),f(Q)=%.3e,%.3e |N|=%.2e' % (b_, segP[b_].real, segP[b_].imag, segQ[b_].real, segQ[b_].imag, abs(segQ[b_]-segP[b_]), fv[0], fv[1], abs(segN[b_])))
    return good


# ---------------- Part F: pieces and winding numbers ----------------
def chain_pieces(ch, conjugate=False):
    """convex pieces (as polygons/disks) for 'outside' tests and the polygon vertices from saddle to max."""
    S = SAD[ch['sad']]
    f = (lambda z: np.conj(z)) if conjugate else (lambda z: z)
    s, r, rhoN, V = S['s'], S['r'], S['rhoN'], S['V']
    Npoly = [f(V(-r, -rhoN)), f(V(r, -rhoN)), f(V(r, rhoN)), f(V(-r, rhoN))]
    quads = [(f(ch['Am'][i]), f(ch['Ap'][i]), f(ch['Ap'][i + 1]), f(ch['Am'][i + 1])) for i in range(len(ch['P']) - 1)]
    cm, rm = MAXD[ch['maxname']]
    # exact shared vertices Am[i] (in both adjacent pieces); Am[0] is a vertex of N, Am[n] lies in the max disk
    verts = [f(s)] + [f(z) for z in ch['Am']] + [f(cm)]
    return dict(N=Npoly, quads=quads, disk=(f(cm), rm), verts=verts)


def outside_all(box, pieces_list, realseg=None):
    """box = (x0,x1,y0,y1) enclosure of a test point; True if the box is disjoint from every piece (bbox test)."""
    bx0, bx1, by0, by1 = box
    def disjoint_poly(poly):
        xs = [p.real for p in poly]; ys = [p.imag for p in poly]
        return bx1 < min(xs) - 1e-12 or bx0 > max(xs) + 1e-12 or by1 < min(ys) - 1e-12 or by0 > max(ys) + 1e-12
    for pc in pieces_list:
        if not disjoint_poly(pc['N']):
            return False
        for q in pc['quads']:
            if not disjoint_poly(q):
                return False
        (c, rm) = pc['disk']
        dx = max(bx0 - c.real, c.real - bx1, 0); dy = max(by0 - c.imag, c.imag - by1, 0)
        if not math.hypot(dx, dy) > rm * (1 + 1e-9):
            return False
    if realseg is not None:
        a, b = realseg
        if by0 <= 0 <= by1 and not (bx1 < a or bx0 > b):
            return False
    return True


def main():
    t0 = time.time()
    allok = True
    log('== Part D: max trapping disks ==')
    allok &= cert_maxdisk('m', 2.7868700578102015, 0.04)
    allok &= cert_maxdisk('v', 5.0551603342778373, 0.04)
    allok &= cert_maxdisk('u', 8.0928925915121841 + 1.9832333245825802j, 0.03)
    log('== Part B: saddle boxes ==')
    allok &= cert_saddle('s1', 5.2940194067993511 + 0.65976417117929786j, 0.01, 0.5)
    allok &= cert_saddle('s3', 6.15809436416703 + 0.78568649622118214j, 0.02, 0.5)
    allok &= cert_saddle('s5', 6.972121046665877 + 0j, 0.02, 0.5)
    log('   [%.1fs]' % (time.time() - t0))
    log('== Part C: flow-box chains ==')
    # which side goes where (numerical choice, then certified)
    plan = []
    for sad, targets in (('s1', ('m', 'v')), ('s3', ('m', 'u')), ('s5', ('u',))):
        S = SAD[sad]
        for side in (1, -1):
            z = S['V'](side * S['r'], 0.0)
            for _ in range(20000):
                y = Yf(z); z = z + min(0.004 / abs(y), 0.02) * y
                hit = [nm for nm, (c, rm) in MAXD.items() if abs(z - c) < 0.6 * rm]
                if hit:
                    break
            dest = hit[0] if hit else None
            if dest in targets:
                plan.append(('%s%+d' % (sad, side), sad, side, dest))
    log('plan: ' + ', '.join('%s->%s' % (p[0], p[3]) for p in plan))
    for nm, sad, side, dest in plan:
        allok &= build_and_cert_chain(nm, sad, side, dest)
        log('   [%.1fs]' % (time.time() - t0))
    names = {p[1] + '->' + p[3]: p[0] for p in plan}
    need = ['s1->m', 's1->v', 's3->m', 's3->u', 's5->u']
    if not all(k in names for k in need):
        log('MISSING separatrices: %s' % [k for k in need if k not in names]); allok = False
        log('ALL CHECKS: FAIL'); return
    # ---------- Part F ----------
    log('== Part F: winding numbers (exact rational arithmetic) ==')
    P = {k: chain_pieces(CHAINS[names[k]]) for k in need}
    Pc = {k: chain_pieces(CHAINS[names[k]], conjugate=True) for k in need}
    cm, cv, cu = MAXD['m'][0], MAXD['v'][0], MAXD['u'][0]
    rev = lambda L: list(reversed(L))
    # e1 = s1->m  U  s1->v ; e2 = real segment [m, v]; e3 = conj(e1); e_mu = s3->m U s3->u; e_wm = conj(e_mu);
    # e_uw = s5->u U conj(s5->u)
    e1 = rev(P['s1->m']['verts']) + P['s1->v']['verts'][1:]           # from m to v through s1
    e3 = rev(Pc['s1->m']['verts']) + Pc['s1->v']['verts'][1:]         # from m to v through conj(s1)
    emu = rev(P['s3->m']['verts']) + P['s3->u']['verts'][1:]          # from m to u
    euw = rev(P['s5->u']['verts']) + Pc['s5->u']['verts'][1:]         # from u to w
    ewm = rev(Pc['s3->u']['verts']) + Pc['s3->m']['verts'][1:]        # from w to m
    CA = e1[:-1] + [cv]                       # m -> v via e1, then back to m along the real axis (closing edge)
    CB = e3[:-1] + [cv]
    CC = e1 + rev(e3)[1:-1]
    TT = emu + euw[1:] + ewm[1:-1]
    pieces = {'CA': [P['s1->m'], P['s1->v']], 'CB': [Pc['s1->m'], Pc['s1->v']],
              'CC': [P['s1->m'], P['s1->v'], Pc['s1->m'], Pc['s1->v']],
              'T': [P['s3->m'], P['s3->u'], P['s5->u'], Pc['s5->u'], Pc['s3->u'], Pc['s3->m']]}
    realseg = (cm.real - 0.01, cv.real + 0.01)
    curves = {'CA': CA, 'CB': CB, 'CC': CC, 'T': TT}
    log('polygon sizes: ' + ', '.join('%s %d' % (k, len(v)) for k, v in curves.items()))
    tests = []
    for z, rr in ZER:
        tests.append(('zero %.5f%+.5fi' % (z.real, z.imag), z, rr))
    for z, rr, typ in CRT:
        tests.append(('%s %.5f%+.5fi' % (typ, z.real, z.imag), z, rr))
    table = {}
    for label, z, rr in tests:
        box = (z.real - rr, z.real + rr, z.imag - rr, z.imag + rr)
        row = {}
        for cn in ('CA', 'CB', 'CC', 'T'):
            rs = realseg if cn in ('CA', 'CB') else None
            if outside_all(box, pieces[cn], rs):
                row[cn] = winding(curves[cn], z)
            else:
                row[cn] = None      # on/near the curve (point of the graph)
        table[label] = row
        log('  %-28s wind CA %4s  CB %4s  CC %4s  T %4s' % (label, row['CA'], row['CB'], row['CC'], row['T']))
    log('[%.1fs]' % (time.time() - t0))
    log('ALL CHECKS (B, C, D): %s' % ('PASS' if allok else 'FAIL'))
    open('cert_tubes_output.txt', 'w').write('\n'.join(OUT) + '\n')


if __name__ == '__main__':
    main()
