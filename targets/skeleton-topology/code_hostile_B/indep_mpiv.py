"""Library-independent spot checks (hostile audit B) with mpmath interval arithmetic (no python-flint):
  (1) 2D Krawczyk for the 7 upper critical points (boxes of half-width 1e-10), complex Krawczyk for the zeros a, b;
      enclosures over a box from the full Taylor shift at its centre (point intervals; g is a polynomial, so
      g^{(i)}(c+h)/i! = sum_j binom(i+j,i) t_{i+j} h^j exactly), which avoids the wrapping effect of rectangular
      complex-interval Horner on wide boxes;
  (2) w(s2) > 1 and w(t2) < -1 on the Krawczyk boxes (signs used in the topology);
  (3) the tightest tube-wall conditions found by indep_tubes.py, by a second-order centred form on sub-segments:
      G(c+h) = G(c) + w(c) h - conj(h) + E,  |E| <= sup |w'| |h|^2 / 2  (g != 0 there),
      so Re(G n) >= min over the two endpoints h of Re((G(c) + w(c) h - conj(h)) n) - sup|w'| max|h|^2 |n| / 2;
      sup |w'| over a chunk (length <= 0.01) of the segment from the Taylor shift at the chunk centre.
Usage: python3 indep_mpiv.py OUT.txt [float_scan_out.txt]"""
import sys, pickle, math, time
from mpmath import iv, mpf

iv.prec = 160
OUT = open(sys.argv[1], 'w')
S = pickle.load(open('/tmp/hb_state.pkl', 'rb'))
crit, zer, TUBES = S['crit'], S['zer'], S['TUBES']
COEF = [float(x) for x in open('g125_coeffs.txt').read().split()]
CI = [iv.mpf(c) for c in COEF]
FAIL = []


def log(*a):
    s = ' '.join(str(x) for x in a)
    print(s, flush=True); OUT.write(s + '\n'); OUT.flush()


def check(c, msg):
    if not c:
        FAIL.append(msg); log('  FAIL:', msg)
    return c


def derivs(z, nd):
    """[g, g', g''/2, ..., g^{(nd)}/nd!] at the complex interval z, by repeated synthetic division (Horner)."""
    acc = [iv.mpc(0)] * (nd + 1)
    for c in reversed(CI):
        for k in range(nd, 0, -1):
            acc[k] = acc[k] * z + acc[k - 1]
        acc[0] = acc[0] * z + c
    return acc


def box(c, r):
    return iv.mpc(iv.mpf([c.real - r, c.real + r]), iv.mpf([c.imag - r, c.imag + r]))


def pt(c):
    return iv.mpc(iv.mpf(c.real), iv.mpf(c.imag))


def conj(z):
    return iv.mpc(z.real, -z.imag)


def zero_free(z):
    return not (0 in z.real and 0 in z.imag)


def GW(z):
    d = derivs(z, 3)
    g, g1, g2, g3 = d[0], d[1], 2 * d[2], 6 * d[3]
    L = g1 / g
    w = g2 / g - L * L
    wp = g3 / g - 3 * g1 * g2 / (g * g) + 2 * L * L * L
    return g, L - conj(z), w, wp


def inside(a, b):
    """interval a strictly inside interval b."""
    return a.a > b.a and a.b < b.b


def taylor_shift(c):
    """all Taylor coefficients t_j = g^{(j)}(c)/j! at the point c (repeated synthetic division)."""
    b = [iv.mpc(x) for x in CI]
    t = []
    while b:
        acc = iv.mpc(0); q = [None] * (len(b) - 1)
        for k in range(len(b) - 1, -1, -1):
            acc = acc * c + b[k]
            if k > 0:
                q[k - 1] = acc
        t.append(acc); b = q
    return t


def enclose(t, rho, nd):
    """boxes E_i containing g^{(i)}(c+h)/i! for |h| <= rho, i = 0..nd, and the lower bound of |g| there."""
    E = []; lo = None
    for i in range(nd + 1):
        rad = iv.mpf(0)
        for j in range(1, len(t) - i):
            rad += math.comb(i + j, i) * abs(t[i + j]) * iv.mpf(rho) ** j
        rad = rad.b
        E.append(t[i] + iv.mpc(iv.mpf([-rad, rad]), iv.mpf([-rad, rad])))
        if i == 0:
            lo = (abs(t[0]) - rad).a
    return E, lo


def lo_(x):
    return float(x.a)


log('[1] Krawczyk (mpmath iv, prec 160)')
r = 1e-10
for k in ('m', 'v', 's2', 't2', 's1', 't1', 'u'):
    p = crit[k]
    B = box(p, r)
    E, glo = enclose(taylor_shift(pt(p)), r * 1.4142135623731 * (1 + 1e-12), 2)
    gB = E[0]
    wB = 2 * E[2] / E[0] - (E[1] / E[0]) ** 2
    gp, Gp, wp_, _ = GW(pt(p))
    # J = [[Re w - 1, -Im w], [Im w, Re w + 1]] ; Y = inverse of the float midpoint Jacobian
    wm = complex(float(wp_.real.mid), float(wp_.imag.mid))
    a11, a12, a21, a22 = wm.real - 1, -wm.imag, wm.imag, wm.real + 1
    det = a11 * a22 - a12 * a21
    Y = [[a22 / det, -a12 / det], [-a21 / det, a11 / det]]
    J = [[wB.real - 1, -wB.imag], [wB.imag, wB.real + 1]]
    F = [Gp.real, Gp.imag]
    dx = [iv.mpf([-r, r]), iv.mpf([-r, r])]
    K = []
    for i in range(2):
        s = -(Y[i][0] * F[0] + Y[i][1] * F[1])
        for j in range(2):
            M = (1 if i == j else 0) - (Y[i][0] * J[0][j] + Y[i][1] * J[1][j])
            s += M * dx[j]
        K.append(s)
    ok = glo > 0 and inside(K[0], iv.mpf([-r, r])) and inside(K[1], iv.mpf([-r, r]))
    absw = abs(wm)
    typ = (absw > 1)
    check(ok, 'mpmath Krawczyk %s' % k)
    extra = ''
    if k == 's2':
        extra = '; Re w(B) = [%.6f, %.6f] > 1: %s' % (float(wB.real.a), float(wB.real.b), wB.real.a > 1)
        check(wB.real.a > 1, 'w(s2) > 1')
    if k == 't2':
        extra = '; Re w(B) = [%.6f, %.6f] < -1: %s' % (float(wB.real.a), float(wB.real.b), wB.real.b < -1)
        check(wB.real.b < -1, 'w(t2) < -1')
    log('  %-2s K(B) in int B: %s; |K - p| <= %.2e%s' % (k, ok, max(float(abs(K[0]).b), float(abs(K[1]).b)), extra))
for k in ('a', 'b'):
    z0 = zer[k]
    B = box(z0, r)
    d0 = derivs(pt(z0), 1); dB = derivs(B, 1)
    gp = d0[1]
    Yc = 1 / complex(float(gp.real.mid), float(gp.imag.mid))
    Yi = iv.mpc(Yc.real, Yc.imag)
    K = pt(z0) - Yi * d0[0] + (1 - Yi * dB[1]) * (B - pt(z0))
    ok = inside(K.real, B.real) and inside(K.imag, B.imag)
    check(ok, 'mpmath Krawczyk zero %s' % k)
    log('  %s (zero) K(B) in int B: %s' % (k, ok))

log('[3] tightest tube walls, second-order centred form (mpmath iv)')
SEG = [(('s1', 'v'), 100, 'R'), (('s1', 'm'), 51, 'L'), (('s1', 'm'), 69, 'L'), (('s1', 'v'), 52, 'R'), (('s1', 'v'), 75, 'L'),
       (('s1', 'v'), 57, 'L'), (('t1', 'm'), 89, 'R'), (('s1', 'v'), 101, 'R'), (('t1', 'u'), 0, 'X'), (('t2', 'u'), 0, 'E'),
       (('s1', 'm'), 528, 'X'), (('t1', 'm'), 655, 'L')]
if len(sys.argv) > 2:
    SEG = []
    for line in open(sys.argv[2]).read().splitlines()[1:13]:
        v, a, b, k, e = line.split()
        SEG.append(((a, b), int(k), e))
    log('    (segments: the 12 smallest approximate minima from %s)' % sys.argv[2])
I = iv.mpc(0, 1)
for key, kp, e in SEG:
    t0 = time.time()
    Am, Bm, Bp, Ap = TUBES[key][kp] if kp >= 0 else S['CONES'][key][4]
    V, V2, sg = {'R': (Am, Bm, 1), 'X': (Bm, Bp, -1), 'L': (Bp, Ap, 1), 'E': (Ap, Am, 1)}[e]
    P, Q = pt(V), pt(V2)
    n = sg * I * (Q - P)
    absn = abs(n).b
    L0 = abs(V2 - V)
    NC = max(1, int(math.ceil(L0 / 0.01)))
    worst = None; ok = True; nsub = 0; M2max = 0
    for ic in range(NC):
        u0, u1 = iv.mpf(ic) / NC, iv.mpf(ic + 1) / NC
        za, zb = P + (Q - P) * u0, P + (Q - P) * u1
        cc = complex(float(((za + zb) / 2).real.mid), float(((za + zb) / 2).imag.mid))
        rho = float(max(abs(za - pt(cc)).b, abs(zb - pt(cc)).b)) * 1.000001 + 1e-15
        E, glo = enclose(taylor_shift(pt(cc)), rho, 3)
        if not glo > 0:
            ok = False; break
        g, g1, g2, g3 = E[0], E[1], 2 * E[2], 6 * E[3]
        Lb = g1 / g
        M2 = abs(g3 / g - 3 * g1 * g2 / (g * g) + 2 * Lb * Lb * Lb).b
        M2max = max(M2max, float(M2))
        hmt = math.sqrt(2e-7 / float(M2))
        N = max(2, int(math.ceil(L0 / NC / (2 * hmt))))
        for i in range(N):
            s0 = u0 + (u1 - u0) * i / N; s1 = u0 + (u1 - u0) * (i + 1) / N
            z0 = P + (Q - P) * s0; z1 = P + (Q - P) * s1
            cm = complex(float(((z0 + z1) / 2).real.mid), float(((z0 + z1) / 2).imag.mid))
            c = pt(cm)
            h0, h1 = z0 - c, z1 - c
            hmax = max(abs(h0).b, abs(h1).b)
            _, Gc, wc, _ = GW(c)
            rem = M2 * hmax ** 2 / 2 * absn
            v = min(lo_(((Gc + wc * h - conj(h)) * n).real - rem) for h in (h0, h1)) / float(absn.b if hasattr(absn, 'b') else absn)
            nsub += 1
            if not v > 0:
                ok = False
            worst = v if worst is None or v < worst else worst
    check(ok, 'mpmath segment %s %d %s' % (key, kp, e))
    log('  %s piece %d %s: length %.4f, sup|w\'| <= %.0f, %d sub-segments, Re(G n)/|n| >= %.3e: %s (%.0fs)' % (
        key, kp, e, L0, M2max, nsub, worst, ok, time.time() - t0))
log('FAILURES:', FAIL)
log('RESULT:', 'VERIFIED (mpmath)' if not FAIL else 'NOT VERIFIED')
