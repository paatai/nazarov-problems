# Curated by Paata Ivanisvili
"""Cell-wise proof of (Q0), (Q1), (Q2) (constructor_A4.md, Section 4) on rectangles [rho0,rho1] x [X0,X1]; own program,
python-flint (arb); uses the routines of qpoint.py.  Method (derived in check_upper_and_Q.md, Section 3):

For p = sum lambda_i p_i (bilinear weights of the four corners p_i) and every phi:
  zhat(p) >= sum lambda_i zhat(p_i) - e_z,  W(p) <= sum lambda_i W(p_i) + e_W,  l(p) >= sum lambda_i l(p_i) - E_l,
with e = h_rho^2/8 sup|d^2/drho^2| + h_X^2/8 sup|d^2/dX^2| over the cell.  As t -> t_- is convex and decreasing,
  W^+(p) zhat(p)_- <= sum lambda_i W_i^+ b_i + 3/8 max_ij |W_i-W_j| |zhat_i-zhat_j| + e_W max_i b_i + e_z max_i W_i^+ + e_W e_z,
b_i = zhat(p_i)_- (identity (sum l_i W_i)(sum l_j b_j) = sum l_i W_i b_i - 1/2 sum l_i l_j (W_i-W_j)(b_i-b_j), sum_{i!=j} l_i l_j <= 3/4).
So the value at p is at least the minimum of the corner values minus an explicit error.  Second derivatives of zhat
in rho and X: second derivatives of the samples by jets (value, first, second derivative) with the whole cell as
input, Fourier coefficients by the trapezoidal rule, aliasing from Cauchy estimates; sup_phi |d^2 zhat| <= sum m |d^2 a_m|.
In every phi-cell one lambda for all four corners, so W is one smooth function of (rho, X) on the cell; d^2W/drho^2 = 0
(L is linear between its nodes; cells do not cross nodes), d^2W/dX^2 = -2 rho cos^4(phi) (log Sigma)_tt.
(1+mu)(rho-1)^2/X is jointly convex for X > 0: replaced by its tangent plane at the centre.
usage: python3 cellcheck.py EL rho0 rho1 nrho X0 X1 nX  [target]"""
import sys, math, time
import numpy as np
from flint import arb, arb_mat, ctx
import qpoint as Q
from qpoint import PI, NS, MM, C2, S2, SC, Dcos, Dsin

KEYS_Z = ('z0', 'z11', 'z22', 'z12', 'zd')
KEYS_M = ('z0o', 'mA', 'mB', 'mC', 'mD', 'mE', 'mF')


class Jet:
    """value, first and second derivative in one variable (all arb balls)"""
    __slots__ = ('a', 'b', 'c')

    def __init__(s, a, b=None, c=None):
        s.a = a
        s.b = arb(0) if b is None else b
        s.c = arb(0) if c is None else c

    def __add__(s, o):
        if isinstance(o, Jet):
            return Jet(s.a + o.a, s.b + o.b, s.c + o.c)
        return Jet(s.a + o, s.b, s.c)
    __radd__ = __add__

    def __neg__(s):
        return Jet(-s.a, -s.b, -s.c)

    def __sub__(s, o):
        if isinstance(o, Jet):
            return Jet(s.a - o.a, s.b - o.b, s.c - o.c)
        return Jet(s.a - o, s.b, s.c)

    def __rsub__(s, o):
        return Jet(o - s.a, -s.b, -s.c)

    def __mul__(s, o):
        if isinstance(o, Jet):
            return Jet(s.a * o.a, s.a * o.b + s.b * o.a, s.a * o.c + 2 * s.b * o.b + s.c * o.a)
        return Jet(s.a * o, s.b * o, s.c * o)
    __rmul__ = __mul__

    def inv(s):
        i = 1 / s.a
        i2 = i * i
        return Jet(i, -s.b * i2, 2 * s.b * s.b * i2 * i - s.c * i2)

    def __truediv__(s, o):
        if isinstance(o, Jet):
            return s * o.inv()
        return Jet(s.a / o, s.b / o, s.c / o)

    def __rtruediv__(s, o):
        return s.inv() * o

    def __pow__(s, n):
        r = Jet(arb(1))
        for _ in range(n):
            r = r * s
        return r

    def sqrt(s):
        r = s.a.sqrt()
        return Jet(r, s.b / (2 * r), s.c / (2 * r) - s.b * s.b / (4 * r * s.a))

    def log(s):
        i = 1 / s.a
        return Jet(s.a.log(), s.b * i, s.c * i - s.b * s.b * i * i)


def box(a, b):
    """arb ball containing [a, b] (a, b floats or decimal strings)"""
    lo, hi = arb(a), arb(b)
    return lo.union(hi)


def strip_bound2(ce, mag, Xabs, R):
    """|function| on |Im theta| <= ln 2 for complex X with |X| <= Xabs and Re(1+X c^2) >= R > 0; mag: bounds of |rho|,
       |h|, |h'|, |g_j|, |g_j'|"""
    assert R > 0
    cb, scb = arb(9) / 8, arb(5) / 8
    ic = 1 / R.sqrt()
    cm = (1 + Xabs * cb).sqrt()
    wb = Xabs * cb / R
    mu = arb(ce['mu'].abs_upper())
    J = ce['J']
    rh, h, hp = mag['rh'], mag['h'], mag['hp']
    gs0 = arb(0); Gcb = arb(0)
    for j in range(1, J + 1):
        gj, gpj = mag['g'][j - 1], mag['gp'][j - 1]
        br = (2 * j + 1) + 2 * j * wb
        gs0 += gpj * cb * wb ** j + gj * cb * wb ** (j - 1) * br
        Gcb += gj * cb * wb ** (j - 1) * br * (1 + wb)
    z0o = rh * cb * ic + mu * rh * cb + gs0
    B = dict(z0=z0o + (hp / 2 + 2 * h) * Xabs * cb * cb + h / 2 * cb * (1 + Xabs * cb), z0o=z0o,
             z11=arb(3) / 2 * h * cb * cb + Gcb * cb, z22=2 * rh * cb * ic ** 3 + h * (arb(5) / 2) * cb * cb + Gcb * cb,
             z12=scb * (2 * rh * ic ** 3 + 3 * h * cb + 2 * Gcb), zd=rh * cb * (1 + cm + 1 + Xabs * cb) * ic ** 3,
             mA=cb * (cm + 2) * ic, mB=2 * ic, mC=cb * (2 * cm + 1) * ic ** 3, mD=cb * ic ** 3, mE=Gcb * cb, mF=Gcb * cb)
    return {k: arb(v.upper()) for k, v in B.items()}


def mag_real(mp, rho):
    return dict(rh=arb(rho.abs_upper()), h=arb(mp['h'].abs_upper()), hp=arb(mp['hp'].abs_upper()),
                g=[arb(x.abs_upper()) for x in mp['g']], gp=[arb(x.abs_upper()) for x in mp['gp']])


def mag_complex_rho(ce, rlo, rhi, r):
    """bounds of the multipliers for complex rho with |rho - rc| <= r, rc in [rlo, rhi]"""
    yb = arb(max(abs(math.log(rlo - r)), abs(math.log(rhi + r))) + math.asin(r / rlo) + 1e-12)

    def pb(c):
        return arb(sum(abs(float(ci.abs_upper())) * float(yb.upper()) ** i for i, ci in enumerate(c)) * (1 + 1e-12))

    def dpb(c):
        return arb(sum(i * abs(float(ci.abs_upper())) * float(yb.upper()) ** (i - 1) for i, ci in enumerate(c) if i > 0) * (1 + 1e-12))
    J = ce['J']
    G = ce['g']
    return dict(rh=arb(rhi + r), h=pb(ce['h']), hp=dpb(ce['h']),
                g=[pb([G[i][j] for i in range(len(G))]) for j in range(J)],
                gp=[dpb([G[i][j] for i in range(len(G))]) for j in range(J)])


def lfuns(ce, mp, rho, X, mean):
    """the functions l_bullet of Section 2.4 (generic: arb or Jet)"""
    mu = ce['mu']
    w = rho - 1
    h, hp, F, Fy, FX, e, ey, eX = (mp[k] for k in ('h', 'hp', 'F', 'Fy', 'FX', 'e', 'ey', 'eX'))
    l0 = (w * mean['z0o'] + w / 16 * (hp * X + h * (4 + 3 * X)) + rho * (3 * rho - 2) / 2 + X * Fy + (2 + X) * F
          + 2 * (1 + X) * (F + X * FX))
    l11 = -rho * w * mean['mA'] / 2 - arb(3) / 16 * w * h - w * mean['mE'] + e / 2 - 3 * F - 2 * X * FX
    l22 = (-rho * w * mean['mA'] / 2 + rho * (4 * rho - 3) / 2 * mean['mB'] - (1 + X) * rho * w * mean['mC']
           - 2 * rho * w * mean['mD'] - w * h / 16 - w * mean['mF'] + e / 2 + X * (2 * e + ey) / 2
           + (1 + X) * (e + X * eX) - F)
    ld = -2 * e - X * eX
    return dict(l0=l0, l11=l11, l22=l22, ld=ld)


def cell_check(ce, Ltab, EL, r0, r1, X0, X1, nphi=512, nbeta=90, verbose=False):
    t_start = time.time()
    rho_b = box(repr(r0), repr(r1)); X_b = box(repr(X0), repr(X1))
    hr = arb(repr(r1)) - arb(repr(r0)); hX = arb(repr(X1)) - arb(repr(X0))
    rc, Xc = 0.5 * (r0 + r1), 0.5 * (X0 + X1)
    # one lambda per phi-cell for the whole cell (chosen at the centre; any lambda in [0.3,4] is admissible)
    lams = []
    for k in range(nphi):
        kk = k if k < nphi // 2 else nphi - 1 - k
        tmid = Xc * math.cos(math.pi * (kk + 0.5) / nphi) ** 2
        lk = Q.best_lambda(rc, tmid)
        if lk is None:
            return None
        lams.append(lk)
    # ---- corners
    corners = []
    for (r, X) in ((r0, X0), (r1, X0), (r0, X1), (r1, X1)):
        corners.append(Q.evaluate_full(ce, Ltab, arb(repr(r)), arb(repr(X)), EL=EL, nphi=nphi, nbeta=nbeta, lams=lams))
    # ---- second derivatives over the cell (jets), aliasing by Cauchy estimates
    rr = 0.02; rX = 0.05
    mpb = Q.multipliers(ce, rho_b, X_b)
    B0 = strip_bound2(ce, mag_real(mpb, rho_b), arb(X_b.upper()), 1 - arb(X_b.upper()) / 8)
    BX = strip_bound2(ce, mag_real(mpb, rho_b), arb(X_b.upper()) + rX, 1 - (arb(X_b.upper()) + rX) / 8 - arb('0.375') * rX)
    BR = strip_bound2(ce, mag_complex_rho(ce, r0, r1, rr), arb(X_b.upper()), 1 - arb(X_b.upper()) / 8)
    BsecX = {k: 2 * BX[k] / rX ** 2 for k in BX}; BsecX['_B0'] = B0
    BsecR = {k: 2 * BR[k] / rr ** 2 for k in BR}; BsecR['_B0'] = B0
    jX = jet_data2(ce, rho_b, Jet(X_b, arb(1), arb(0)), BsecX, B0)
    jR = jet_data2(ce, Jet(rho_b, arb(1), arb(0)), X_b, BsecR, B0)
    ezc = {k: arb((hr * hr / 8 * jR['d2'][k] + hX * hX / 8 * jX['d2'][k]).upper()) for k in KEYS_Z}
    El = {k: arb((hr * hr / 8 * jR['l'][k].c.abs_upper() + hX * hX / 8 * jX['l'][k].c.abs_upper()).upper()) for k in ('l0', 'l11', 'l22', 'ld')}
    # ---- W on the cell: e_W (interpolation in rho, X) per phi-cell, D_W = sup |W_i - W_j|
    hphi = PI / nphi
    Lslope = Q.L_slope(rho_b, Ltab)
    eWc = []
    DW = arb(0)
    SeW = arb(0)
    Wmax_box = arb(0)
    rho_hi = arb(rho_b.upper()); rho_lo = arb(rho_b.lower())
    Lmin = arb(min(Q.L_of(arb(repr(r0)), Ltab, EL).lower(), Q.L_of(arb(repr(r1)), Ltab, EL).lower()))
    for k in range(nphi):
        lam = arb(lams[k]) / 1000
        ca, cbb = Q._COS2[nphi][k], Q._COS2[nphi][k + 1]
        cmax = arb(max(ca.upper(), cbb.upper())); cmin = arb(min(ca.lower(), cbb.lower())).nonnegative_part()
        tlo = (arb(X_b.lower()) * cmin).nonnegative_part(); thi = arb(X_b.upper()) * cmax
        slo, shi = Q.Sigma(lam, tlo), Q.Sigma(lam, thi)
        th_hi = lam * lam * thi / (1 + thi)
        St = lam * Q.Sser(th_hi) / (1 + tlo).sqrt()
        Stt = lam * (Q.Sser(th_hi) / (2 * (1 + tlo) ** arb(1.5)) + lam * lam * Q.Sser(th_hi, True) / (1 + tlo) ** arb(2.5))
        lt = St / slo
        ltt = Stt / slo + lt * lt
        e = arb((hX * hX / 8 * 2 * rho_hi * cmax * cmax * ltt).upper())
        eWc.append(e)
        SeW += hphi * e
        lnlo, lnhi = slo.log(), shi.log()
        dr = arb(max((2 * lnlo + Lslope).abs_upper(), (2 * lnhi + Lslope).abs_upper()))
        dX = 2 * rho_hi * cmax * lt
        DW = arb(max(DW, (hr * dr + hX * dX).upper()))
        Wm = lam * PI - 2 * rho_lo * lnlo - Lmin
        Wmax_box = arb(max(Wmax_box, Wm.upper(), arb(0)))
    # ---- assemble
    res = {}
    # integrals of max_ij |zhat_i - zhat_j| (from the nodes, plus the phi-interpolation errors)
    Imax = {}
    for key in KEYS_Z:
        s = arb(0)
        M = []
        for l in range(nphi + 1):
            vs = [c['zh'][key][l] for c in corners]
            mx = max((vs[i] - vs[j]).abs_upper() for i in range(4) for j in range(i + 1, 4))
            M.append(arb(mx))
        for k in range(nphi):
            s += hphi * (M[k] + M[k + 1]) / 2
        s += PI * 2 * arb(max(c['ez'][key].upper() for c in corners))
        Imax[key] = s
    # sup over phi of max_i |zhat_i| (for e_W * max b) and the W^+ integral
    Zabs = {key: arb(max(max(v.abs_upper() for v in c['zh'][key]) for c in corners)) + arb(max(c['ez'][key].upper() for c in corners)) for key in KEYS_Z}
    IW = arb(0)
    for k in range(nphi):
        IW += hphi * (arb(max(max(c['Wnode'][k][0].upper(), c['Wnode'][k][1].upper()) for c in corners)) + arb(max(c['eWphi'][k].upper() for c in corners)))

    def err(ez_c, Im, Zmax):
        return (arb(3) / 8 * DW * Im + SeW * Zmax + ez_c * IW + ez_c * SeW) / PI
    # (Q0): tangent plane of (1+mu)(rho-1)^2/X at the centre (X0 > 0), or 0
    mu = ce['mu']
    q0c = []
    for c, (r, X) in zip(corners, ((r0, X0), (r1, X0), (r0, X1), (r1, X1))):
        if X0 > 0:
            rcA, XcA = arb(repr(rc)), arb(repr(Xc))
            T = (1 + mu) * (rcA - 1) ** 2 / XcA
            Tr = 2 * (1 + mu) * (rcA - 1) / XcA
            TX = -(1 + mu) * (rcA - 1) ** 2 / XcA ** 2
            Ttan = T + Tr * (arb(repr(r)) - rcA) + TX * (arb(repr(X)) - XcA)
        else:
            Ttan = arb(0)
        q0c.append(c['q0core'] + Ttan)
    res['Q0'] = arb(min(v.lower() for v in q0c)) - El['l0'] - err(ezc['z0'], Imax['z0'], Zabs['z0'])
    res['Q2'] = arb(min(c['q2'].lower() for c in corners)) - El['ld'] - err(ezc['zd'], Imax['zd'], Zabs['zd'])
    # (Q1)
    hb = PI / 2 / nbeta
    best = None
    for i in range(nbeta + 1):
        b = hb * i
        c2b, s2b = b.cos() ** 2, b.sin() ** 2
        scb = (b.sin() * b.cos()).abs_upper()
        ezb = c2b * ezc['z11'] + s2b * ezc['z22'] + scb * ezc['z12']
        Imb = c2b * Imax['z11'] + s2b * Imax['z22'] + scb * Imax['z12']
        Zmb = c2b * Zabs['z11'] + s2b * Zabs['z22'] + scb * Zabs['z12']
        Elb = c2b * El['l11'] + s2b * El['l22']
        v = arb(min(c['vals1'][i].lower() for c in corners)) - Elb - err(ezb, Imb, Zmb)
        if best is None or v.lower() < best.lower():
            best = v; ib = i
    # beta-interpolation over the whole cell
    sa_ = arb(0); sb2 = arb(0)
    ca = jX['coef0']
    for m in range(1, MM + 1):
        sa_ += m * (ca['z11'][m] - ca['z22'][m]).abs_upper()
        sb2 += m * ca['z12'][m].abs_upper()
    errb, _, _ = Q.alias_errors(B0['z11'] + B0['z22'] + B0['z12'])
    dl = (jX['l']['l11'].a - jX['l']['l22'].a).abs_upper()
    Gam = dl / 2 + (Wmax_box + arb(max(eWc, key=lambda x: x.upper()).upper())) * (sa_ + sb2 + 2 * errb.rad()) / 2
    res['Q1'] = best - hb * hb / 2 * Gam
    res['info'] = dict(beta=ib * 90 / nbeta, ezc={k: float(v.upper()) for k, v in ezc.items()}, El={k: float(v.upper()) for k, v in El.items()},
                       DW=float(DW.upper()), time=time.time() - t_start,
                       corners=[(float(c['q0core'].lower()), min(float(v.lower()) for v in c['vals1']), float(c['q2'].lower())) for c in corners])
    return res


def jet_data2(ce, rho_in, X_in, Bsec, B0):
    """jets over the cell; returns sup_phi|d2 zhat| for the five z, the l's as jets, box coefficients"""
    mp = Q.multipliers(ce, rho_in, X_in)
    smp = Q.samples(ce, mp, rho_in, X_in)
    d2, coef0, mean = {}, {}, {}
    for key in KEYS_Z + KEYS_M:
        vals = [s if isinstance(s, Jet) else Jet(s) for s in smp[key]]
        D = Dsin if key == 'z12' else Dcos
        a0 = D * arb_mat([[s.a] for s in vals])
        a1 = D * arb_mat([[s.b] for s in vals])
        a2 = D * arb_mat([[s.c] for s in vals])
        _, al0, _ = Q.alias_errors(B0[key])
        _, al2, _ = Q.alias_errors(Bsec[key])
        # mean as a jet (the first derivative component is only used inside products, its aliasing is negligible; add a
        # crude radius: |d1 a_0| aliasing <= sqrt(B0*Bsec), as d1 <= Cauchy with radius r, B0/r vs Bsec r: use max)
        al1 = arb(max(al0.upper(), al2.upper()))
        mean[key] = Jet(a0[0, 0] + al0, a1[0, 0] + al1, a2[0, 0] + al2)
        if key in KEYS_Z:
            errn2, _, _ = Q.alias_errors(Bsec[key])
            errn0, _, _ = Q.alias_errors(B0[key])
            s2 = arb(0)
            for m in range(1, MM + 1):
                s2 += m * a2[m, 0].abs_upper()
            d2[key] = arb((s2 + errn2.rad()).upper())
            coef0[key] = [a0[m, 0] + errn0 for m in range(MM + 1)]
    l = lfuns(ce, mp, rho_in, X_in, mean)
    l = {k: (v if isinstance(v, Jet) else Jet(v)) for k, v in l.items()}
    return dict(d2=d2, coef0=coef0, l=l)


if __name__ == '__main__':
    EL = arb(sys.argv[1])
    r0, r1, nr = float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
    X0, X1, nX = float(sys.argv[5]), float(sys.argv[6]), int(sys.argv[7])
    target = float(sys.argv[8]) if len(sys.argv) > 8 else 0.0
    D = Q.HERE + '/..'
    ce = Q.read_cert(D + '/code_Q2/certificate_56c.txt')
    Ltab = Q.read_L(D + '/code_Q2/lower_target_56.txt')
    rs = [r0 + (r1 - r0) * i / nr for i in range(nr + 1)]
    Xs = [X0 + (X1 - X0) * j / nX for j in range(nX + 1)]
    worst = [1e9, 1e9, 1e9]
    nfail = 0
    t0 = time.time()
    for i in range(nr):
        for j in range(nX):
            res = cell_check(ce, Ltab, EL, rs[i], rs[i + 1], Xs[j], Xs[j + 1])
            if res is None:
                print('cell %g %g %g %g: no lambda' % (rs[i], rs[i + 1], Xs[j], Xs[j + 1])); nfail += 1; continue
            v = [float(res[k].lower()) for k in ('Q0', 'Q1', 'Q2')]
            for k in range(3):
                worst[k] = min(worst[k], v[k])
            ok = min(v) > target
            nfail += 0 if ok else 1
            print('cell rho [%.5f,%.5f] X [%.5f,%.5f]: Q0 >= %.6f  Q1 >= %.6f  Q2 >= %.6f  %s  (corners min %.6f %.6f %.6f; ez %s; El %s; DW %.2e; %.1fs)' %
                  (rs[i], rs[i + 1], Xs[j], Xs[j + 1], v[0], v[1], v[2], 'PROVED' if ok else 'NOT PROVED',
                   min(c[0] for c in res['info']['corners']), min(c[1] for c in res['info']['corners']), min(c[2] for c in res['info']['corners']),
                   {k: '%.1e' % x for k, x in res['info']['ezc'].items()}, {k: '%.1e' % x for k, x in res['info']['El'].items()},
                   res['info']['DW'], res['info']['time']))
            sys.stdout.flush()
    print('cells %d, not proved %d; minima over the cells: Q0 %.6f  Q1 %.6f  Q2 %.6f   %.0fs' % (nr * nX, nfail, worst[0], worst[1], worst[2], time.time() - t0))
