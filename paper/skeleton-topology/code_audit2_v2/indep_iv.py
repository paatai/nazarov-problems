"""Audit 2 (v2): independent interval re-checks in mpmath.iv (128 bits), without ballg/Arb: plain interval Horner
evaluation of g, g', g'' on complex interval boxes, own Krawczyk tests, own mean-value-form segment tests.
(1) Krawczyk for the 7 critical points on squares of half-side r0 <= 10^-10 (exact decimal, rounded down), types,
    w(s2) and w(t2) bounds; (2) Krawczyk for the zeros a, b; (3) the tightest tube walls/gates (selected by float margins)
    re-certified by adaptive bisection.  Needs /tmp/a2v2_objects.pkl (dump_objects.py).
Usage: python3 indep_iv.py > indep_iv.txt"""
import pickle, time
import numpy as np
from mpmath import iv, mp, mpf

iv.prec = 128
mp.prec = 128
coef = [float(x) for x in open('../code/g125_coeffs.txt').read().split()]
C = [iv.mpf(c) for c in coef]                       # binary64 -> exact
CF = np.array(coef, dtype=np.complex128)
d = pickle.load(open('/tmp/a2v2_objects.pkl', 'rb'))
crit, zer, CONES, TUBES = d['crit'], d['zer'], d['CONES'], d['TUBES']


_ROT = {}


def horner(z, nder=2):
    """g, g', g'' on the complex interval z.  To avoid the wrapping effect of rectangular arithmetic, Horner's scheme runs
    in the rotated variable zeta = e^{-i theta} z (theta = argument of the midpoint), where g(z) = sum_k c_k e^{ik theta}
    zeta^k; then g' = e^{-i theta} h', g'' = e^{-2i theta} h''."""
    th = mpf(float(mp.atan2(z.imag.mid, z.real.mid)))
    if th not in _ROT:
        E = iv.mpc(iv.cos(th), iv.sin(th))
        A = []; p = iv.mpc(1)
        for k in range(len(C)):
            A.append(C[k] * p); p = p * E
        _ROT[th] = (E, A)
    E, A = _ROT[th]
    Ec = iv.mpc(E.real, -E.imag)
    zeta = Ec * z
    f = iv.mpc(0); f1 = iv.mpc(0); f2 = iv.mpc(0)
    for k in range(len(A) - 1, -1, -1):
        if nder >= 2:
            f2 = f2 * zeta + 2 * f1
        f1 = f1 * zeta + f
        f = f * zeta + A[k]
    return f, f1 * Ec, f2 * Ec * Ec


def box(xlo, xhi, ylo, yhi):
    return iv.mpc(iv.mpf([xlo, xhi]), iv.mpf([ylo, yhi]))


def pt(z):
    return iv.mpc(iv.mpf(z.real), iv.mpf(z.imag))


def contains0(x):
    return x.a <= 0 <= x.b


def w_of(B):
    f, f1, f2 = horner(B)
    assert not (contains0(f.real) and contains0(f.imag)), 'g may vanish on the box'
    L = f1 / f
    return f2 / f - L * L


def G_of(z):
    f, f1, _ = horner(z, 1)
    return f1 / f - iv.mpc(z.real, -z.imag)


r0 = iv.mpf('1e-10').a                               # largest 128-bit number <= 10^-10 (lower end of the enclosure)
print('r0 = %s  (<= 10^-10)' % mp.nstr(r0, 25))
print('\n(1) Krawczyk tests for the critical points, X = square of half-side r0 around the binary64 centre')
for k in ('m', 's2', 'v', 't2', 's1', 't1', 'u'):
    c = crit[k]
    cx, cy = mpf(c.real), mpf(c.imag)
    X = box(cx - r0, cx + r0, cy - r0, cy + r0)
    w = w_of(X)
    Gc = G_of(pt(c))
    wr, wi = w.real, w.imag
    Jm = [[wr - 1, -wi], [wi, wr + 1]]
    wm = complex(float(wr.mid), float(wi.mid))
    a11, a12, a21, a22 = wm.real - 1, -wm.imag, wm.imag, wm.real + 1
    det = a11 * a22 - a12 * a21
    Y = [[a22 / det, -a12 / det], [-a21 / det, a11 / det]]
    Fc = [Gc.real, Gc.imag]
    h = iv.mpf([-r0, r0])
    Kmax = mpf(0); ok = True
    for i in range(2):
        Ki = -(Y[i][0] * Fc[0] + Y[i][1] * Fc[1])
        for j in range(2):
            Ki += ((1 if i == j else 0) - (Y[i][0] * Jm[0][j] + Y[i][1] * Jm[1][j])) * h
        m_ = max(abs(Ki.a), abs(Ki.b))
        Kmax = max(Kmax, m_)
        ok = ok and m_ < r0
    aw2 = wr ** 2 + wi ** 2
    kind = 'max' if aw2.b < 1 else ('saddle' if aw2.a > 1 else '??')
    extra = ''
    if k == 's2':
        extra = '  Re w >= %.6f' % float(wr.a)
    if k == 't2':
        extra = '  Re w <= %.6f' % float(wr.b)
    print('  %-3s K(X) inside int X: %s  (|K - c|_inf <= %.2e)  |w| in [%.6f, %.6f] -> %s%s' % (
        k, ok, float(Kmax.b), float(iv.sqrt(aw2).a), float(iv.sqrt(aw2).b), kind, extra))

print('\n(2) Krawczyk tests for the zeros (complex form), X = square of half-side r0')
for k in ('a', 'b'):
    c = zer[k]
    cx, cy = mpf(c.real), mpf(c.imag)
    X = box(cx - r0, cx + r0, cy - r0, cy + r0)
    f, f1, _ = horner(X, 1)
    fc, f1c, _ = horner(pt(c), 1)
    yv = 1 / complex(float(f1c.real.mid), float(f1c.imag.mid))
    y = iv.mpc(yv.real, yv.imag)
    K = -y * fc + (1 - y * f1) * box(-r0, r0, -r0, r0)
    m_ = max(abs(K.real.a), abs(K.real.b), abs(K.imag.a), abs(K.imag.b))
    g1z = contains0(f1.real) and contains0(f1.imag)
    print('  %s: K(X) inside int X: %s (|K - c|_inf <= %.2e), 0 not in g\'(X): %s' % (k, m_ < r0, float(iv.mpf(m_).b), not g1z))
print('  real order of the centres m < s2 < v < b < t2 and m < Re a < v (gaps >> 1e-9):',
      crit['m'].real < crit['s2'].real < crit['v'].real < zer['b'].real < crit['t2'].real,
      crit['m'].real < zer['a'].real < crit['v'].real)

# ---------------------------------------------------------------- (3) tightest tube sides
print('\n(3) tube sides: float margins Re(G n)/|n| at midpoints (selection only), then interval re-certification')


def Gf(z):
    z = np.asarray(z, dtype=np.complex128)
    f = np.zeros_like(z); f1 = np.zeros_like(z)
    for k in range(len(CF) - 1, -1, -1):
        f1 = f1 * z + f
        f = f * z + CF[k]
    return f1 / f - np.conj(z)


segs = []
for key in CONES:
    P1 = CONES[key][4]
    segs += [(P1[3], P1[0], 1, key, 'P1 entrance'), (P1[0], P1[1], 1, key, 'P1 wall'), (P1[2], P1[3], 1, key, 'P1 wall'),
             (P1[1], P1[2], -1, key, 'P1 exit')]
    for q in TUBES[key]:
        Ga0, Gb0, Gb1, Ga1 = q
        segs += [(Gb0, Gb1, -1, key, 'gate'), (Ga1, Gb1, -1, key, 'left wall'), (Ga0, Gb0, 1, key, 'right wall')]
P = np.array([s[0] for s in segs]); Q = np.array([s[1] for s in segs]); S = np.array([s[2] for s in segs])
n = S * 1j * (Q - P)
marg = (Gf((P + Q) / 2) * n).real / np.abs(n)
ratio = marg / (np.abs(Q - P) / 2)
print('  %d sides; smallest float margin %.3e; smallest margin / half-length %.3f' % (len(segs), marg.min(), ratio.min()))
sel = list(dict.fromkeys(list(np.argsort(marg)[:8]) + list(np.argsort(ratio)[:6])))
NEV = [0]


def seg_iv(Pz, Qz, nz, depth=0):
    """Re(G n) > 0 on [Pz, Qz] by the mean value form G(z) - G(c) = w0 (z - c) - conj(z - c), w0 in hull w(box).
    Endpoints are pairs of mpf; bisection is exact (dyadic midpoints, 128 bits)."""
    NEV[0] += 1
    (px, py), (qx, qy) = Pz, Qz
    cx, cy = (px + qx) / 2, (py + qy) / 2
    B = box(min(px, qx), max(px, qx), min(py, qy), max(py, qy))
    w = w_of(B)
    wsup = iv.sqrt(iv.mpf(max(abs(w.real.a), abs(w.real.b))) ** 2 + iv.mpf(max(abs(w.imag.a), abs(w.imag.b))) ** 2).b
    Gc = G_of(iv.mpc(iv.mpf(cx), iv.mpf(cy)))
    hl = iv.sqrt((iv.mpf(qx) - px) ** 2 + (iv.mpf(qy) - py) ** 2).b / 2
    nabs = iv.sqrt(nz.real ** 2 + nz.imag ** 2).b
    lower = (Gc * nz).real.a - (wsup + 1) * hl * nabs
    if lower > 0:
        return True, depth
    if depth >= 22:
        return False, depth
    mz = (cx, cy)
    o1, d1 = seg_iv(Pz, mz, nz, depth + 1)
    if not o1:
        return False, d1
    o2, d2 = seg_iv(mz, Qz, nz, depth + 1)
    return o2, max(d1, d2)


t0 = time.time()
allok = True
for idx in sel:
    Pz, Qz, sd, key, kind = segs[idx]
    nz = iv.mpc(0, sd) * (pt(Qz) - pt(Pz))
    NEV[0] = 0
    ok, dep = seg_iv((mpf(Pz.real), mpf(Pz.imag)), (mpf(Qz.real), mpf(Qz.imag)), nz)
    allok = allok and ok
    print('  %s->%s %-11s at %.4f%+.4fi, length %.2e: float margin %.3e; interval check %s (%d evaluations, depth %d)' % (
        key[0], key[1], kind, Pz.real, Pz.imag, abs(Qz - Pz), marg[idx], ok, NEV[0], dep))
print('  all selected sides re-certified: %s  (%.0f s)' % (allok, time.time() - t0))
