"""Paper audit 1 (version 3): independent interval evaluation of the constant chain of Sections 5.2-5.9 of main.tex.

Written from the formulas in the text (Lemmas 5.6, 5.7, 5.9, 5.11, Propositions 5.10, 5.12, the proofs of Theorem
1.5), not from code/chain_interval.py.  mpmath iv, 30 digits.  arcsin and arccos enclosures are certified with iv.sin
and iv.cos (outward rounding).  Inputs xi_1, xi_2, xi_3: the Table 1 values (rounded up); my own enclosures are in
audit_xi_output.txt and are smaller.
"""
from mpmath import iv, mpf, mp

iv.dps = 30
I = iv.mpf


def lo(x):
    return mpf(x.a)


def hi(x):
    return mpf(x.b)


def iasin(x):
    with mp.workdps(50):
        a, b = mp.asin(lo(x)) - mpf('1e-28'), mp.asin(hi(x)) + mpf('1e-28')
    assert hi(iv.sin(I(a))) <= lo(x) and lo(iv.sin(I(b))) >= hi(x)
    return I([a, b])


def iacos(x):
    with mp.workdps(50):
        a, b = mp.acos(hi(x)) - mpf('1e-28'), mp.acos(lo(x)) + mpf('1e-28')
    assert lo(iv.cos(I(a))) >= hi(x) and hi(iv.cos(I(b))) <= lo(x)
    return I([a, b])


TABLE1 = {  # (lambda_0): entries of Table 1 as printed (upper bounds unless marked lower)
    '2/5': dict(u0=0.404, Cp=0.414, Sm_lo=0.91027, kS=0.45481, xi0=1.3392, xi1=3.3954, xi2=5.5007, xi3=100.87,
                M4B=18.503, CE2=1.2662, CE3=2.3935, CE4=2.5692, A1=15.474, E1=2.6259, dmax=0.0033, kap3=4.0229,
                A2=11.264, A3=15.050, A4=24.174, CA=189.3, c0p=0.026, br=1.0288, Cl=3.2630, Ca=1.5380, Cw=5.7796,
                db=0.0065, Caw=9.0345, n12=2.6797, Tlow=17.221, Thigh=1.9598, contr=0.4987,
                Gam=1.37e-4, gam=3.8e-7, eps='1/9', lam_claim=0.3493),
    '1/2': dict(u0=0.505, Cp=0.515, Sm_lo=0.85719, kS=0.60081, xi0=1.6038, xi1=5.0453, xi2=8.3880, xi3=214.65,
                M4B=33.965, CE2=1.6844, CE3=3.1955, CE4=5.2327, A1=31.500, E1=3.5134, dmax=0.0068, kap3=4.0477,
                A2=15.128, A3=26.497, A4=39.609, CA=310.1, c0p=0.02173, br=1.0472, Cl=3.7879, Ca=1.7500, Cw=6.7785,
                db=0.0097, Caw=10.583, n12=2.9653, Tlow=19.810, Thigh=3.0342, contr=0.4965,
                Gam=7.0e-5, gam=1.95e-7, eps='0.152', lam_claim=0.4777),
}
COMMON = dict(Rx=1.01005, Fm=0.9801, Fp=1.02015, Qm_lo=0.90474, Qp=1.10523, Cstar=0.6069, CS=7.8273,
              s0sq=0.016871, s1sq=0.442484, sasq=0.0022646, sbsq=0.134059, mus_lo=0.53269)

bad = []


def check(name, val, printed, lower=False):
    ok = (lo(val) >= mpf(str(printed))) if lower else (hi(val) <= mpf(str(printed)))
    if not ok:
        bad.append((name, float(lo(val)), float(hi(val)), printed))
    return ok


def chain(key):
    T = TABLE1[key]
    lam0 = I(2) / 5 if key == '2/5' else I(1) / 2
    eta0 = I(1) / 100
    hm, hp = 1 - eta0, 1 + eta0
    rm, rp = hm, hp
    Rx = iv.sqrt(hp ** 2 + eta0 ** 2)
    u0 = lam0 * hp
    Cp = u0 + eta0
    Sm = iv.sqrt(1 - Cp ** 2)
    kS = Cp / Sm
    Fm, Fp = hm ** 2, hp * Rx
    Qm, Qp = Fm ** 3 / (rp * hp ** 3), Fp ** 3 / (rm * hm ** 3)
    # Lemma 5.6 with r = h_-, R = R_x
    g0 = iacos(hm / Rx)
    c1 = iv.sin(2 * g0) / (2 * g0)
    Lphi = Rx ** 2 / (rm * hm)
    Cstar = Rx * rp * Lphi ** 2 / (2 * c1 ** 2 * hm ** 4)
    # Lemma 5.7
    pi = iv.pi
    s0 = iv.sqrt((pi ** 2 / 12 - I(11) / 16) / 8)
    s1 = iv.sqrt(I(3) / 8 + 4 * s0 ** 2)
    stot = 4 + 5 * s0 + s1
    cnl = 6 + 4 * eta0 + eta0 ** 2
    assert hi(stot * cnl * eta0) < 0.33
    CS = stot / (1 - stot * cnl * eta0)
    # Lemma 5.8 / 5.9
    xi0 = 1 / (rm * Sm ** 3)
    xi1, xi2, xi3 = I(str(T['xi1'])), I(str(T['xi2'])), I(str(T['xi3']))
    xi1_closed = 1 / (rm ** 2 * Sm ** 3) + eta0 / (rm ** 3 * Sm ** 4) + 3 * Cp / (rm ** 2 * Sm ** 5)
    assert hi(xi1_closed) <= hi(xi1)
    CE2 = hp ** 2 * xi0 / 2 + hp ** 3 * xi1 / 6
    CE3 = xi0 * hp * eta0 + xi0 * hp ** 2 + 2 * xi1 * hp ** 2 * eta0 + xi2 * hp ** 3 / 6
    CE3_br = xi0 * hp * eta0 + xi0 * hp ** 2 / 2 + xi1 * hp ** 2 * eta0 + xi2 * hp ** 3 / 6
    M4B = 6 * (1 + 4 * u0 ** 2) * (1 - u0 ** 2) ** (-3) / iv.sqrt(1 - u0 ** 2)
    CE4 = 2 * (xi3 * hp ** 5 / 120 + M4B * hp ** 4 / 48)
    # Proposition 5.10
    A1 = 6 * (Cstar * CE2 ** 2 * eta0 + CE4)
    E1 = (2 * hp * lam0 ** 2 * CE2 ** 2 * eta0 + hp * Fp * CE3 + 2 * Fp * CE2 * eta0) / (Fm ** 2 * rm)
    dmax = pi / 2 * CE2 * lam0 ** 2 * eta0 / Fm
    kap3 = ((1 + dmax) ** 3 / (1 - dmax) - 1) / dmax
    A2 = Fp ** 2 * (kap3 * pi * CE2 / (2 * Fm) + (1 + kap3 * dmax) * E1)
    A3 = (A2 + Qp * A1) / (Qm + Fm)
    A4 = (3 * Fp ** 2 * pi / 2 * CE2 + Fp ** 2 * A3) / Qm
    CA = CS * A4
    # Lemma 5.11 and Proposition 5.12
    c0p = I(str(T['c0p']))
    br = iasin(lam0) / lam0
    Cl = 2 * (1 + kS) + lam0 ** 2 * (2 + eta0) / Sm
    Ca = (1 + lam0) / Sm
    Cw = 2 * hp * (1 + kS) / (rm * Sm ** 2) + 2 / Sm
    db = (1 + lam0) * c0p * lam0 ** 2 / (rm * Sm)
    assert hi(db) < 1
    Caw = (Cw + 2 * br * (1 + lam0) / (rm * Sm)) / (1 - db)
    n12 = Cl / 2 + (br + Ca * c0p * lam0) / iv.sqrt(1 - db)
    sa = iv.sqrt((pi ** 2 / 3 - 3) / 128)
    sb = iv.sqrt(I(1) / 8 + 4 * sa ** 2)
    mus = iv.sqrt(3) / 2 - I(1) / 3
    Thigh = (n12 * lam0 ** 2 + Ca * lam0) / mus
    Tlow = pi ** 2 / 16 * n12 + 2 * pi ** 2 * sb * Ca + pi ** 2 * sb * Ca * Caw * c0p * lam0 ** 2 + pi ** 2 * sa * Caw
    contr = c0p * (Tlow + Thigh)
    # Theorem 1.5
    Gam, gam = I(str(T['Gam'])), I(str(T['gam']))
    eps = I(1) / 9 if T['eps'] == '1/9' else I(T['eps'])
    a_ok = hi(I(str(T['CA'])) * Gam) < lo(c0p) and hi(Gam) <= lo(eta0)
    b_ok = hi(I('357.6') * gam) < lo(Gam) and hi(gam) < 0.01
    lam_b = pi * ((1 + Gam) / (1 - Gam)) ** 2 * eps
    lam_ok = hi(lam_b) < T['lam_claim'] and T['lam_claim'] < hi(lam0) and lo(lam0) >= T['lam_claim']
    # Table 1 comparison
    checks = [('u0', u0, T['u0']), ('C+', Cp, T['Cp']), ('S- (lower)', Sm, T['Sm_lo'], True), ('kS', kS, T['kS']),
              ('xi0', xi0, T['xi0']), ('M4B', M4B, T['M4B']), ('CE2', CE2, T['CE2']), ('CE3', CE3, T['CE3']),
              ('CE4', CE4, T['CE4']), ('A1', A1, T['A1']), ('E1', E1, T['E1']), ('dmax', dmax, T['dmax']),
              ('kap3', kap3, T['kap3']), ('A2', A2, T['A2']), ('A3', A3, T['A3']), ('A4', A4, T['A4']),
              ('CA', CA, T['CA']), ('br', br, T['br']), ('Cl', Cl, T['Cl']), ('Ca', Ca, T['Ca']), ('Cw', Cw, T['Cw']),
              ('db', db, T['db']), ('Caw', Caw, T['Caw']), ('n12', n12, T['n12']), ('Tlow', Tlow, T['Tlow']),
              ('Thigh', Thigh, T['Thigh']), ('contr', contr, T['contr']),
              ('Rx', Rx, COMMON['Rx']), ('F-', Fm, COMMON['Fm']), ('F+', Fp, COMMON['Fp']), ('Q- (lower)', Qm, COMMON['Qm_lo'], True),
              ('Q+', Qp, COMMON['Qp']), ('C*', Cstar, COMMON['Cstar']), ('CS', CS, COMMON['CS']),
              ('s0^2', s0 ** 2, COMMON['s0sq']), ('s1^2', s1 ** 2, COMMON['s1sq']), ('sa^2', sa ** 2, COMMON['sasq']),
              ('sb^2', sb ** 2, COMMON['sbsq']), ('mu* (lower)', mus, COMMON['mus_lo'], True)]
    res = [check(key + ' ' + c[0], c[1], c[2], *(c[3:] if len(c) > 3 else ())) for c in checks]
    print("lambda_0 = %s:" % key)
    print("   C_* <= %.5f  C_S <= %.5f  xi_0 <= %.5f  C_E2 <= %.5f  C_E3 <= %.5f (bracket %.5f)  C_E4 <= %.5f  M_4^B <= %.4f"
          % (hi(Cstar), hi(CS), hi(xi0), hi(CE2), hi(CE3), hi(CE3_br), hi(CE4), hi(M4B)))
    print("   A_1 <= %.4f E_1 <= %.4f delta_max <= %.6f kappa_3 <= %.5f A_2 <= %.4f A_3 <= %.4f A_4 <= %.4f C_A <= %.4f"
          % (hi(A1), hi(E1), hi(dmax), hi(kap3), hi(A2), hi(A3), hi(A4), hi(CA)))
    print("   beta0/lambda <= %.5f C_l <= %.5f C_alpha <= %.5f C_w <= %.5f bar delta_b <= %.6f C_aw <= %.5f n_12 <= %.5f"
          % (hi(br), hi(Cl), hi(Ca), hi(Cw), hi(db), hi(Caw), hi(n12)))
    print("   Theta_low <= %.4f Theta_high <= %.4f contraction c0'(Theta_low+Theta_high) <= %.5f"
          % (hi(Tlow), hi(Thigh), hi(contr)))
    print("   Thm 1.5: C_A*Gamma = %.7f < c0' = %s: %s ; 357.6*gamma = %.6e < Gamma = %s: %s ; lambda <= %.6f < %s < lambda_0: %s"
          % (hi(I(str(T['CA'])) * Gam), T['c0p'], a_ok, hi(I('357.6') * gam), T['Gam'], b_ok, hi(lam_b), T['lam_claim'], lam_ok))
    print("   all %d Table 1 entries for this lambda_0 (and the common ones) are valid bounds: %s" % (len(res), all(res)))
    return CA, contr


chain('2/5')
chain('1/2')
# D-range thresholds: 1/2 - 1/9 = 7/18; 1/2 - 0.152 = 0.348
print("7/18 = 1/2 - 1/9:", mpf(7) / 18 == mpf(1) / 2 - mpf(1) / 9, "; 1/2 - 0.152 =", mpf('0.5') - mpf('0.152'))
# Theorem 1.5(a): Gamma <= c0'/C_A; normalised form 189.3*1.37e-4
print("0.026/189.3 = %.6e (>= 1.37e-4); 0.02173/310.1 = %.6e (>= 7.0e-5)" % (mpf('0.026') / mpf('189.3'), mpf('0.02173') / mpf('310.1')))
print("failed checks:", bad if bad else "none")
