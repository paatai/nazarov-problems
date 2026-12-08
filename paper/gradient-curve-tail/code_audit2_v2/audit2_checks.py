#!/usr/bin/env python3
"""Paper audit 2 (version 2): independent numerical spot checks of Section 6 (evidence for the audit report).

Written independently of code/check_spiral.py.  Run:  nice -n 10 python3 audit2_checks.py > audit2_checks.txt
  1. parameters and (C1)-(C13) at L = 1e12, and on a log grid up to 1e300 (own formulas);
  2. one-dimensional constants (Lemmas 6.4, 6.5, 6.6, 6.8, 6.9, 6.11);
  3. direct quadrature of F^flat, F^sharp at L = 1e12 in the angle variable theta (window of +-40 in arclength):
     |F^flat| e^{v s0}, drift <X,t0>/v, normal push at y = +-1/2, |grad U_F| (Lemmas 6.6, 6.8);
  4. Remark 6.12: the drift and |grad U_F| at p(C), C = 1, 2, 3, y = 0;
  5. Theorem D / Corollary 1.1 constants; Lemma 6.11 closed-form sum.
"""
import mpmath as mp

mp.mp.dps = 50
M = mp.mpf


def par(L):
    L = M(L)
    g = 2 * mp.sqrt(mp.log(L))
    b = g / (2 * mp.pi)
    rin = L ** M('0.25')
    rout = mp.sqrt(g * L / mp.pi)
    v = 1 / mp.sqrt(g * L)
    thin, thout = rin / b, rout / b
    Fa = lambda u: b / 2 * (u * mp.sqrt(1 + u * u) + mp.asinh(u))
    Larm = Fa(thout) - Fa(thin)
    kb = (1 + thin ** -2) / rin
    kbp = b * (1 + 4 * thin ** -2) / rin ** 3
    sc = 2 * g
    eps1 = v * g / (4 * mp.pi) * mp.log(rout / rin)
    eps2 = kb ** 2 * sc ** 2 / 3 + kb / 2
    Ob = 170 * g ** 2 * mp.exp(M('0.36') * (g - 1) - (g - 1) ** 2 / 2)
    w = M(3) / 2 * g - M(3) / 2
    S2 = 2 * (L + 3 * g + 3) * (3 * L + 3 * g + 2) * (M(3) / 2 * g + 1) ** 2 * mp.exp(M('0.36') * w - w ** 2)
    eta = L ** -2
    epsh = 60 * eta * (rout + M('4.5')) + S2
    # eps0 = int_{|s|>sc} e^{v|s| - s^2/2} ds, closed form via erfc
    eps0 = 2 * mp.sqrt(mp.pi / 2) * mp.exp(v * v / 2) * mp.erfc((sc - v) / mp.sqrt(2))
    return dict(L=L, g=g, b=b, rin=rin, rout=rout, v=v, thin=thin, thout=thout, Fa=Fa, Larm=Larm, kb=kb, kbp=kbp,
                sc=sc, eps1=eps1, eps2=eps2, Ob=Ob, S2=S2, epsh=epsh, eps0=eps0)


def conds(P):
    g, rin, rout, v = P['g'], P['rin'], P['rout'], P['v']
    return [
        ('C1', g >= 10), ('C2', P['kb'] <= M('0.002')), ('C3', P['eps2'] <= M('0.01')), ('C4', v <= M('0.01')),
        ('C5', g <= M('0.3') * rin and g ** 3 <= 16 * rin ** 2), ('C6', P['thin'] >= 10), ('C7', P['eps1'] <= M('0.01')),
        ('C8', M('51.2') * P['kbp'] <= v), ('C9', 20 * P['Ob'] <= v), ('C10', 20 * P['epsh'] <= v),
        ('C11', P['eps0'] <= M('1e-40')), ('C12', M(3) / 2 * g + M('1.5') <= M('1e-4') * rout),
        ('C13', (rout + M(3) / 2 * g) ** 2 + 1 <= M('1.001') * rout ** 2)]


def section1():
    print('1. Parameters and (C1)-(C13)')
    P = par(M(10) ** 12)
    for k in ['g', 'rin', 'rout', 'v', 'thin', 'Larm', 'kb', 'kbp', 'eps1', 'eps2']:
        print('  %-5s = %s' % (k, mp.nstr(P[k], 10)))
    print('  51.2 kbar\'/v = %s;  log(20 Ob/v) = %s;  log(20 eps_h/v) = %s;  log eps0 = %s' % (
        mp.nstr(M('51.2') * P['kbp'] / P['v'], 6), mp.nstr(mp.log(20 * P['Ob'] / P['v']), 6),
        mp.nstr(mp.log(20 * P['epsh'] / P['v']), 6), mp.nstr(mp.log(P['eps0']), 6)))
    print('  (C12) ratio %s, (C13) excess %s' % (mp.nstr((M(3) / 2 * P['g'] + M('1.5')) / P['rout'], 5),
                                                  mp.nstr(((P['rout'] + M(3) / 2 * P['g']) ** 2 + 1) / P['rout'] ** 2 - 1, 5)))
    print('  all at 1e12:', all(c for _, c in conds(P)))
    bad = []
    worst = {}
    for i in range(0, 2881):
        L = M(10) ** (12 + M(i) / 10)
        Q = par(L)
        for name, ok in conds(Q):
            if not ok:
                bad.append((name, mp.nstr(L, 5)))
        r = M('51.2') * Q['kbp'] / Q['v']
        worst['C8'] = max(worst.get('C8', 0), r)
    print('  grid 10^12..10^300 (2881 pts, step 10^0.1): failures', bad[:5], ' max 51.2 kbar\'/v =', mp.nstr(worst['C8'], 6))
    # monotonicity of the (C10) quantity in x: numerical log-derivative on a grid
    def q10(x):
        L = mp.exp(x); Q = par(L); return mp.log(20 * Q['epsh'] / Q['v'])
    ders = [mp.diff(q10, M(x)) for x in [M('27.631'), 28, 30, 40, 60, 100, 200, 400, 690]]
    print('  d/dx log(20 eps_h/v) at x = 27.63..690:', [mp.nstr(d, 4) for d in ders])


def section2():
    print('2. One-dimensional constants')
    f1 = lambda s: (s * s / 4 + abs(s) ** 3 / 6) * mp.exp(M('0.01') * abs(s) - M('0.495') * s * s)
    f2 = lambda s: (M('0.834') * abs(s) ** 3 + s * s / 4) * mp.exp(M('0.01') * abs(s) - M('0.495') * s * s)
    print('  Lemma 6.6 window integral  = %s (claimed <= 1.4)' % mp.nstr(2 * mp.quad(f1, [0, 5, 20, mp.inf]), 10))
    print('  Lemma 6.8 window integral  = %s (claimed <= 4.12)' % mp.nstr(2 * mp.quad(f2, [0, 5, 20, mp.inf]), 10))
    G = lambda x: (1 + x) ** 2 * mp.exp(M('0.36') * x - x * x / 2)
    xs = mp.findroot(lambda x: 2 / (1 + x) + M('0.36') - x, 1.2)
    print('  G argmax %s, max %s (claimed <= 3.6351); G(1) = %s' % (mp.nstr(xs, 9), mp.nstr(G(xs), 10), mp.nstr(G(1), 8)))
    s1 = mp.nsum(lambda i: G(i), [1, mp.inf]); s2 = mp.nsum(lambda i: (i + 1) * G(i), [1, mp.inf])
    s3 = mp.nsum(lambda i: G(i), [2, mp.inf]); s4 = mp.nsum(lambda i: (i + 2) * G(i), [2, mp.inf])
    print('  sum_{i>=1} G = %s (<= 6.54), sum (i+1)G = %s (<= 16.74)' % (mp.nstr(s1, 8), mp.nstr(s2, 8)))
    print('  lattice bounds: 6*3.6351 + 2 sum_{i>=2} G = %s (<= 28);  8*3.6351 + 2(3*3.6351 + sum_{i>=2}(i+2)G) = %s (<= 77)'
          % (mp.nstr(6 * M('3.6351') + 2 * s3, 8), mp.nstr(8 * M('3.6351') + 2 * (3 * M('3.6351') + s4), 8)))
    print('  int_0^oo (1+w)^2 e^{-8w} dw = %s' % mp.nstr(mp.quad(lambda w: (1 + w) ** 2 * mp.exp(-8 * w), [0, mp.inf]), 10))
    print('  e^{0.01+sqrt(pi)/10+1/8} = %s (<= 1.367);  2.01*1.367 = %s (<= 2.75)' % (
        mp.nstr(mp.exp(M('0.01') + mp.sqrt(mp.pi) / 10 + M(1) / 8), 8), mp.nstr(M('2.01') * M('1.367'), 6)))
    # |chi| constant: 1/2 + (2 + kbar/2)/6 with kbar <= 0.002
    print('  1/2 + (2 + 0.001)/6 = %s (<= 0.834)' % mp.nstr(M(1) / 2 + (2 + M('0.001')) / 6, 8))
    # Remark 6.12: J^tr range and Re(e^zeta/J) worst case
    Jtr = lambda C, v: mp.quad(lambda s: mp.exp(-v * s - s * s / 2), [-C, 0, 10, mp.inf])
    lo = min(Jtr(0, M('0.01')), Jtr(0, 0)); hi = mp.sqrt(2 * mp.pi) * mp.exp(M('0.01') ** 2 / 2)
    print('  J^tr: C = 0, v = 0.01 -> %s;  sup <= sqrt(2pi)e^{v^2/2} = %s' % (mp.nstr(lo, 8), mp.nstr(hi, 8)))
    worst = mp.exp(M('-0.01')) * mp.cos(M('0.01') + mp.asin(M('0.0034') / lo)) / (hi + M('0.0034'))
    print('  worst Re(e^zeta/J), |zeta| <= 0.01, |J - J^tr| <= 0.0034: %s (claimed >= 0.389)' % mp.nstr(worst, 8))
    print('  |v + Xi| at p(C), C >= 1: 1.107*0.01 + e^{0.02-1/2}/1.23 = %s (claimed <= 0.52)' % mp.nstr(
        M('1.107') * M('0.01') + mp.exp(M('0.02') - M('0.5')) / M('1.23'), 8))
    print('  perturbation at p(C): 1.22/(1.23 - 0.00061) = %s eps_h, times 1/20: %s v (claimed <= 0.05 v)' % (
        mp.nstr(M('1.22') / (M('1.23') - M('0.00061')), 8), mp.nstr(M('1.22') / (M('1.23') - M('0.00061')) / 20, 6)))


def model_point(P, s0, y, W=40, npieces=24):
    """Direct quadrature of F^flat(z) e^{v s0 - theta(s0)} and F^sharp(z)/F^flat(z) at z = p(s0) + y n(s0).

    Integration in the angle theta; contributions with |s - s0| > W (other turns, ends) are below Omegabar."""
    b, v, thout, Fa, Larm = P['b'], P['v'], P['thout'], P['Fa'], P['Larm']
    S = lambda th: Fa(thout) - Fa(th)                       # arclength from the outer end
    th_of = lambda s: mp.findroot(lambda t: S(t) - s, thout - s / (b * thout) if s < Larm / 2 else mp.sqrt(
        max(thout ** 2 - 2 * s / b, M(1))))
    Pp = lambda th: b * th * mp.expj(th)
    th0 = th_of(s0)
    p0 = Pp(th0)
    t0 = -mp.expj(th0) * (1 + 1j * th0) / mp.sqrt(1 + th0 ** 2)
    n0 = 1j * t0
    z = p0 + y * n0
    psi = lambda th: b * b / 3 * (th ** 3 - thout ** 3)
    vt = lambda th: z * mp.conj(Pp(th)) - abs(Pp(th)) ** 2 / 2 + 1j * psi(th) - abs(z) ** 2 / 2
    vt0 = vt(th0)
    lo_s, hi_s = max(s0 - W, 0), min(s0 + W, Larm)
    th_hi, th_lo = th_of(lo_s), th_of(hi_s)
    def integrand(th, sharp):
        s = S(th)
        e = mp.exp(-v * (s - s0) + vt(th) - vt0) * b * mp.sqrt(1 + th * th)
        return -e * mp.conj(z - Pp(th)) if sharp else e
    nodes = [th_lo + (th_hi - th_lo) * M(i) / npieces for i in range(npieces + 1)]
    J = mp.quad(lambda th: integrand(th, False), nodes)
    Fs = mp.quad(lambda th: integrand(th, True), nodes)
    gradU = mp.conj(Fs / J)                                   # grad U_F = conj(F^sharp/F^flat)
    X = -gradU
    ip = lambda u, w: mp.re(u * mp.conj(w))
    return dict(absFflat=abs(J) * mp.exp(-y * y / 2), drift=ip(X, t0) / v, normal=ip(X, n0), absgrad=abs(gradU),
                th0=th0)


def section3():
    print('3. Direct quadrature of the model function at L = 1e12 (window |s - s0| <= 40)')
    P = par(M(10) ** 12)
    g, v, Larm = P['g'], P['v'], P['Larm']
    for s0 in [2 * g, Larm / 2, Larm - 2 * g]:
        for y in [M(-1) / 2, 0, M(1) / 2]:
            r = model_point(P, s0, y)
            pred = mp.sqrt(2 * mp.pi) * mp.exp(-y * y + v * v / 2)
            print('  s0 = %-14s y = %4s: |F^flat|e^{vs0} = %s (sqrt(2pi)e^{-y^2} = %s), drift/v = %s, <X,n0> = %s, |grad U_F| = %s'
                  % (mp.nstr(s0, 10), mp.nstr(y, 2), mp.nstr(r['absFflat'], 8), mp.nstr(pred, 8), mp.nstr(r['drift'], 8),
                     mp.nstr(r['normal'], 8), mp.nstr(r['absgrad'], 8)))


def section4():
    print('4. Remark 6.12: the untapered end of the arm, z = p(C), y = 0, L = 1e12')
    P = par(M(10) ** 12)
    v = P['v']
    for C in [1, 2, 3]:
        r = model_point(P, M(C), 0)
        Jtr = mp.quad(lambda s: mp.exp(-v * s - s * s / 2), [-C, 0, 10, mp.inf])
        pred = 1 - mp.exp(v * C - M(C) ** 2 / 2) / Jtr / v
        bound = (M('1.107') * v - M('0.389') * mp.exp(-M(C) ** 2 / 2)) / v
        print('  C = %d: drift/v = %s (v - e^{vC-C^2/2}/J^tr: %s; bound 1.107 - 0.389e^{-C^2/2}/v = %s), <X,n> = %s, |grad U_F| = %s (<= 0.52)'
              % (C, mp.nstr(r['drift'], 10), mp.nstr(pred, 10), mp.nstr(bound, 10), mp.nstr(r['normal'], 6),
                 mp.nstr(r['absgrad'], 8)))


def section5():
    print('5. Theorem D, Corollary 1.1, Lemma 6.11')
    R = M(5) * M(10) ** 11
    L = 2 * R + 2 * mp.sqrt(R)
    P = par(L)
    g, Larm = P['g'], P['Larm']
    lam = (Larm - 4 * g - 1) / 2
    B = (6 + 1 / mp.pi) * mp.sqrt(g) * L ** M('1.5') + M('1.28') * g * L * mp.log(L) + M('5.1') * L + 3 * mp.sqrt(L) \
        + 2 * mp.log(L) + 2
    print('  R = 5e11: L = %s, lambda(L) - R = %s, B(L)/(R^1.5 (log R)^0.25) = %s' % (
        mp.nstr(L, 12), mp.nstr(lam - R, 8), mp.nstr(B / (R ** M('1.5') * mp.log(R) ** M('0.25')), 10)))
    print('  log L / log R = %s, 4th root %s; (L/2R)^1.5 - 1 = %s' % (
        mp.nstr(mp.log(L) / mp.log(R), 12), mp.nstr((mp.log(L) / mp.log(R)) ** M('0.25'), 10),
        mp.nstr((L / (2 * R)) ** M('1.5') - 1, 6)))
    for e in [12, 15, 20, 50, 100, 300]:
        R = M(10) ** e; L = 2 * R + 2 * mp.sqrt(R); Q = par(L)
        B = (6 + 1 / mp.pi) * mp.sqrt(Q['g']) * L ** M('1.5') + M('1.28') * Q['g'] * L * mp.log(L) + M('5.1') * L \
            + 3 * mp.sqrt(L) + 2 * mp.log(L) + 2
        print('    R = 1e%d: ratio %s, lambda(L) > R: %s' % (e, mp.nstr(B / (R ** M('1.5') * mp.log(R) ** M('0.25')), 9),
                                                         (Q['Larm'] - 4 * Q['g'] - 1) / 2 > R))
    R1 = M(5) * M(10) ** 11
    print('  Corollary 1.1: 26 R1^1.5 (log R1)^0.25 / (2^1.5 (log 2)^0.25) = %s (<= 8.2e18 <= 1e19)' % mp.nstr(
        26 * R1 ** M('1.5') * mp.log(R1) ** M('0.25') / (2 ** M('1.5') * mp.log(2) ** M('0.25')), 8))
    print('  4(6 + 1/pi) = %s;  x 1.0064 x (1 + 2.2e-6) = %s' % (mp.nstr(4 * (6 + 1 / mp.pi), 10),
                                                               mp.nstr(4 * (6 + 1 / mp.pi) * M('1.0064') * (1 + M('2.2e-6')), 10)))
    P = par(M(10) ** 12)
    N = P['rout'] ** 2
    Nf = mp.floor(N)
    exact = (Nf + 1) * N - Nf * (Nf + 1) / 2
    print('  Lemma 6.11: sum_{0<=k<=rout^2}(rout^2 - k) = %s <= (rout^2+1)^2/2 = %s: %s' % (
        mp.nstr(exact, 15), mp.nstr((N + 1) ** 2 / 2, 15), exact <= (N + 1) ** 2 / 2))
    print('  -D(sqrt(K0)) <= 3 sqrt(pi)(1 + 3g/(4 rout)) = %s (<= 5.32)' % mp.nstr(
        3 * mp.sqrt(mp.pi) * (1 + 3 * P['g'] / (4 * P['rout'])), 8))
    ct = mp.nsum(lambda k: -mp.log(1 - mp.exp(-(1 + mp.log(k)) ** 2)), [2, mp.inf])
    print('  c_t = %s (<= 0.26)' % mp.nstr(ct, 8))
    c = mp.sqrt(6 * mp.pi)
    print('  (optional remark) 6/c + c/pi at c = 1: %s; minimum over c (c = sqrt(6 pi) = %s): %s' % (
        mp.nstr(6 + 1 / mp.pi, 6), mp.nstr(c, 6), mp.nstr(6 / c + c / mp.pi, 6)))


if __name__ == '__main__':
    section1(); section2(); section3(); section4(); section5()
