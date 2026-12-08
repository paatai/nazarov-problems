"""Constants for blind reconstruction B (H3, H4). All quantities are explicit closed forms; mpmath for tiny numbers.
Usage: nice -n 10 python3 constants_B.py  > constants_B.txt
"""
import mpmath as mp

mp.mp.dps = 50
pi = mp.pi


def params(L):
    L = mp.mpf(L)
    ell = mp.log(L)
    g = 2 * mp.sqrt(ell)
    b = g / (2 * pi)
    rin = L ** mp.mpf('0.25')
    rout = mp.sqrt(g * L / pi)
    v = 1 / mp.sqrt(g * L)
    sc = 2 * g
    eta = L ** -2
    a = 3 * mp.sqrt(ell)
    thin = rin / b
    kb = (1 + thin ** -2) / rin
    kbp = b * (1 + 4 * thin ** -2) / rin ** 3
    return dict(L=L, ell=ell, g=g, b=b, rin=rin, rout=rout, v=v, sc=sc, eta=eta, a=a, thin=thin, kb=kb, kbp=kbp)


def tail_int(j, d0, nu):
    """upper bound for int_{d0}^inf (1+d)^j exp(-d^2/2+nu d) dd via log-derivative (needs mu>0)."""
    mu = d0 - nu - j / (1 + d0)
    assert mu > 0
    return (1 + d0) ** j * mp.e ** (-d0 ** 2 / 2 + nu * d0) / mu


def h(j, d):
    return (1 + d) ** j * mp.e ** (-d ** 2 / 2)


def H3_constants(L, verbose=True):
    P = params(L)
    g, b, rin, rout, v, sc, eta, a, kb, kbp, thin = (P[k] for k in
                                                    ['g', 'b', 'rin', 'rout', 'v', 'sc', 'eta', 'a', 'kb', 'kbp', 'thin'])
    out = {}
    # geometry
    eps_a = kb ** 2 * sc ** 2 / 12 + kb / 2
    beta = 1 - eps_a
    lamA = rin / (rin + b * (1 + pi / 2))
    cA = (2 * mp.sqrt(2) / pi) * lamA
    cB = 1 / mp.sqrt(1 + pi ** 2 * b ** 2 / (8 * rin ** 2))
    omega = (1 + b / rout) / mp.sqrt(pi)
    inj = (pi / (2 * mp.sqrt(2))) * (1 + (1 + b) / rin)     # bound for |s-s'| when |p(s)-p(s')|<=1
    out.update(kb=kb, kbp=kbp, eps_a=eps_a, cA=cA, cB=cB, omega=omega, inj=inj, inj_cond=kb * (mp.mpf(1) / 2 + inj))
    # far field, relative to exp(-v s0)
    far = {}
    for j in (0, 1):
        dc = cA * sc - mp.mpf(1) / 2
        nu = v / cA
        I1 = 2 / cA * mp.e ** (v / (2 * cA)) * tail_int(j, dc, nu)
        # I2: (rout+b) * exp(-0.98 rin^2) * 2 * sqrt(pi/(0.49 b^2)) * exp(omega^2/(1.96 b^2))
        I2 = (rout + b) * mp.e ** (-mp.mpf('0.98') * rin ** 2) * 2 * mp.sqrt(pi / (mp.mpf('0.49') * b ** 2)) * \
            mp.e ** (omega ** 2 / (mp.mpf('1.96') * b ** 2))
        I3 = 0
        for m in range(1, 60):
            I3 += pi * (rout + b) * (mp.e ** (omega * (2 * pi * m + pi / 2)) + 1) * h(j, cB * g * m - mp.mpf(1) / 2)
        far[j] = I1 + I2 + I3
        out['I1_%d' % j], out['I2_%d' % j], out['I3_%d' % j] = I1, I2, I3
    # pointwise far bound (boundary term)
    PB = max(mp.e ** (v * sc - beta * sc ** 2 / 2),
             mp.e ** (v * sc - (cA * sc - mp.mpf(1) / 2) ** 2 / 2),
             mp.e ** (-mp.mpf('0.98') * rin ** 2 + omega ** 2 / (mp.mpf('1.96') * b ** 2)),
             max(mp.e ** (omega * (2 * pi * m + pi / 2) - (cB * g * m - mp.mpf(1) / 2) ** 2 / 2) for m in range(1, 60)))
    out['PB'] = PB
    # near field
    s2pi = mp.sqrt(2 * pi)
    A3 = mp.mpf(1) / 2 + (2 + kb / 2) / 6
    A2 = mp.mpf(1) / 4
    Jeps = mp.e ** (v * sc) * (A3 * 4 * beta ** -2 + A2 * s2pi * beta ** mp.mpf(-1.5))
    JF = mp.e ** (v * sc) * kb * (kb * 3 * s2pi * beta ** mp.mpf(-2.5) / 24 + s2pi * beta ** mp.mpf(-1.5) / 4 +
                                 (1 + kb / 2) * 4 * beta ** -2 / 6)
    T0 = 2 * mp.e ** (v * sc - sc ** 2 / 2) / (sc - v)
    epsF = (mp.e ** (mp.mpf(1) / 8) * (JF + T0) + mp.e ** (mp.mpf(1) / 4) * far[0]) / s2pi
    Xi = (mp.e ** (mp.mpf(1) / 8) * kbp * Jeps + mp.e ** (mp.mpf(1) / 4) * (mp.mpf('2.001') * far[1] + 2 * PB)) / \
        (s2pi * (1 - epsF))
    out.update(A3=A3, Jeps=Jeps, JF=JF, T0=T0, epsF=epsF, Xi=Xi, Xi_over_v=Xi / v, Jeps_coef=mp.e ** (mp.mpf(1) / 8) * Jeps / (s2pi * (1 - epsF)))
    # perturbation
    eps1 = v * g / (4 * pi) * mp.log(rout / rin)
    epsr = v * pi / g * (rout + mp.mpf(1) / 4)
    epsD = eps1 + epsr + 3 * v * b / (16 * thin ** 2)
    beta1 = 2 * v * pi * (rout + mp.mpf(1) / 2) / g
    nu2 = v * pi / g
    Gp = lambda u: mp.e ** (beta1 * u - (1 - nu2) * u ** 2)
    m0 = mp.quad(Gp, [0, mp.inf])
    m1 = mp.quad(lambda u: u * Gp(u), [0, mp.inf])
    m2 = mp.quad(lambda u: u ** 2 * Gp(u), [0, mp.inf])
    m3 = mp.quad(lambda u: u ** 3 * Gp(u), [0, mp.inf])
    supG = mp.e ** (beta1 ** 2 / (4 * (1 - nu2)))
    r_hi = rout + mp.mpf(1) / 2
    r_lo = rin - mp.mpf(1) / 2
    # sup of |u|(2+u+/r)G(u): u<0 part <= 2 e^{-1/2}; u>0 part: maximise numerically on a grid (crude upper bound)
    sup_u = max(2 * mp.e ** mp.mpf(-0.5), max(u * (2 + u / r_lo) * Gp(u) for u in [mp.mpf(k) / 100 for k in range(0, 1000)]) * mp.mpf('1.01'))
    S_flat = 2 * r_hi * (mp.sqrt(pi / 2) + m0) + 2 * m1 + supG
    S_sharp = 4 * r_hi + 4 * r_hi * m1 + 6 * m2 + 2 / r_lo * m3 + 4 * sup_u
    # tail k>K0
    beta0 = 2 * mp.sqrt(pi) / g
    u0 = a - mp.mpf(1) / 2
    A = 2 + 2 * mp.log(r_hi)

    def htail(u, sharp):
        base = (A + 2 * u) * mp.e ** (beta0 * u - u ** 2)
        return base * (u * (2 + u / r_lo) if sharp else 1)
    tails = {}
    for sharp in (False, True):
        val = htail(u0, sharp) + mp.quad(lambda u: 2 * (r_hi + u) * htail(u, sharp), [u0, mp.inf])
        tails[sharp] = mp.e ** epsD * val
    Larm_up = P['L']  # L_arm <= L (shown in text)
    out['ck_tail_factor'] = Larm_up * mp.e ** (-a ** 2)
    epsP_flat = eta * mp.e ** epsD * S_flat + tails[False]
    epsP_sharp = eta * mp.e ** epsD * S_sharp + tails[True]
    lowF = s2pi * mp.e ** mp.mpf(-0.25) * (1 - epsF)
    deltaP = (epsP_sharp + mp.mpf('1.01') * epsP_flat) / (lowF - epsP_flat)
    out.update(eps1=eps1, epsr=epsr, epsD=epsD, beta1=beta1, S_flat=S_flat, S_sharp=S_sharp, tail_flat=tails[False],
               tail_sharp=tails[True], epsP_flat=epsP_flat, epsP_sharp=epsP_sharp, deltaP=deltaP,
               deltaP_over_v=deltaP / v, total_over_v=(Xi + deltaP) / v, kbp_over_v=kbp / v)
    # item-4 margin
    Rmin = 1 / kb
    out['item4'] = (2 * Rmin + mp.mpf(1) / 2) / (2 * Rmin + 1) - (1 + 1 / (2 * Rmin - 1)) * Xi - deltaP
    out['ratio_lo'] = 1 - 1 / (2 * Rmin + 1)
    out['ratio_hi'] = 1 + 1 / (2 * Rmin - 1)
    # geometry misc
    out['sb_minus_sa_lower'] = P['L'] - pi * mp.sqrt(P['L']) / g - 3 * b / (16 * thin ** 2) - 4 * g
    out['kb_sc'] = kb * sc
    out['CK'] = mp.sqrt(2 * pi / beta) + far[0]
    return P, out


def H4_bound(R, CK):
    """returns Lambda(R)-bound / (R^{3/2} (log R)^{1/4}) with L = 2R + 2 sqrt R."""
    R = mp.mpf(R)
    L = 2 * R + 2 * mp.sqrt(R)
    P = params(L)
    g, b, rin, rout, v, a, thin = (P[k] for k in ['g', 'b', 'rin', 'rout', 'v', 'a', 'thin'])
    ell = P['ell']
    # lambda > R check
    lam_low = (L - pi * mp.sqrt(L) / g - 3 * b / (16 * thin ** 2) - 4 * g - 1) / 2
    cost_E = (v * pi / g) * (rout ** 2 + mp.mpf(1) / 2) ** 2 + 4 * ((rout + a) ** 2 + 1) * ell + CK * mp.sqrt(g * L) + 1
    cost_geo = mp.log(8 * pi * (rout + mp.mpf(1) / 2) ** 2)
    cost_flow = 6 * mp.sqrt(g) * L ** mp.mpf(1.5)
    total = cost_E + cost_geo + cost_flow
    return dict(R=R, L=L, lam_low_minus_R=lam_low - R, total=total, Q=total / (R ** mp.mpf(1.5) * mp.log(R) ** mp.mpf(0.25)),
                main_ratio=(6 + 1 / pi) * mp.sqrt(g) * L ** mp.mpf(1.5) / (R ** mp.mpf(1.5) * mp.log(R) ** mp.mpf(0.25)),
                lower_ratio=(4 * ((rout + a) ** 2 + 1) * ell) / (R ** mp.mpf(1.5) * mp.log(R) ** mp.mpf(0.25)))


if __name__ == '__main__':
    for L in ['1e12', '1e13', '1e15', '1e20', '1e30', '1e50', '1e100', '1e200', '1e300']:
        P, o = H3_constants(L)
        print('==== L =', L)
        for k in ['g', 'b', 'rin', 'rout', 'v', 'thin', 'a']:
            print('  %-6s = %s' % (k, mp.nstr(P[k], 8)))
        for k, val in o.items():
            print('  %-16s = %s' % (k, mp.nstr(val, 6)))
    print()
    P, o = H3_constants('1e12')
    CK = o['CK']
    print('H4 with CK =', mp.nstr(CK, 6))
    for R in ['5e11', '1e12', '1e13', '1e15', '1e20', '1e40', '1e80', '1e150', '1e299']:
        d = H4_bound(R, mp.mpf('2.52'))
        print('  R=%s  L=%s  lam_low-R=%s  Q=%s  main=%s  lower=%s' % (R, mp.nstr(d['L'], 8), mp.nstr(d['lam_low_minus_R'], 6),
              mp.nstr(d['Q'], 8), mp.nstr(d['main_ratio'], 8), mp.nstr(d['lower_ratio'], 4)))
    print('  4(6+1/pi) =', mp.nstr(4 * (6 + 1 / pi), 8))
