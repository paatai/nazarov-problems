"""Hostile audit C: independent rigorous recomputation (mpmath interval arithmetic) of the
constant chain of constructor_C.md, from the formulas as written in the md file, using the
Lemma X constants rounded UP (c9 <= 3.3954, c10 <= 5.5007, c11 <= 100.87 for lam0 = 0.4;
5.0453, 8.3880, 214.65 for lam0 = 0.5).  Every printed number is an enclosure [lo, hi];
the decision checks use the safe endpoint.

Checks the QUOTED (rounded) claims, not the scripts' internal floats:
  Prop A: C_A' <= 189.3;  Prop C': contraction < 1 at c0' = 0.0260;
  Thm C4(a): 189.3 * 1.37e-4 <= 0.0260;  Thm C4(b): 357.6 * 3.8e-7 <= 1.37e-4 and the D-range;
  Prop C (c0 = 0.2424), Gamma5 = 3.31e-6, gamma5' = 2.38e-9; variant lam0 = 1/2.
"""
import sys
from mpmath import iv, mpf

iv.dps = 40
out = []


def say(s):
    print(s, flush=True)
    out.append(s)


def I(x):
    return iv.mpf(x)


def _mono(f, x, increasing):
    # mpmath's iv context has no acos/asin: evaluate the monotone function at the endpoints
    # with 60-digit mp arithmetic and widen by 1e-35 (far above mp's few-ulp error)
    from mpmath import mp
    with mp.workdps(60):
        ya, yb = f(mpf(x.a)), f(mpf(x.b))
    lo_, hi_ = (ya, yb) if increasing else (yb, ya)
    return iv.mpf([lo_ - mpf('1e-35'), hi_ + mpf('1e-35')])


def iacos(x):
    from mpmath import mp
    return _mono(mp.acos, x, False)


def iasin(x):
    from mpmath import mp
    return _mono(mp.asin, x, True)


iv.acos = iacos
iv.asin = iasin


def hi(x):
    return float(mpf(x.b))


def lo(x):
    return float(mpf(x.a))


def run(lam0, c9, c10, c11, c0p_q, CAp_q, Gam4_q, gam4_q, eps_q, C4n_q, c0_q, Gam5_q, gam5_q, C5n_q, c0p_true):
    say("=" * 100)
    say("lam0 = %s; Lemma X inputs (rounded up) c9=%s c10=%s c11=%s" % (lam0, c9, c10, c11))
    eta, lam = I('0.01'), I(lam0)
    hm, hp = 1 - eta, 1 + eta
    rm, rp = hm, hp
    pi = iv.pi
    Rx = iv.sqrt(hp ** 2 + eta ** 2)
    u0 = lam * hp
    Cp = u0 + eta
    Sm = iv.sqrt(1 - Cp ** 2)
    kS = Cp / Sm
    Fm, Fp = hm ** 2, hp * Rx
    qm, qp = rm * hm ** 3, rp * hp ** 3
    Qm, Qp = Fm ** 3 / qp, Fp ** 3 / qm
    # Lemma D (paper rem:defect with r=hm, R=Rx, r-=rm, r+=rp); C_* increasing in gamma0 bounds -> use enclosure
    g0 = iv.acos(hm / Rx)
    c1 = iv.sin(2 * g0) / (2 * g0)
    Lam = Rx ** 2 / (rm * hm)
    Cstar = Rx * rp * Lam ** 2 / (2 * c1 ** 2 * hm ** 4)
    say("S- in [%.7f,%.7f], kS <= %.6f, C_* <= %.6f (claimed 0.6069/0.607)" % (lo(Sm), hi(Sm), hi(kS), hi(Cstar)))
    Xi0 = 1 / (rm * Sm ** 3)
    c9, c10, c11 = I(c9), I(c10), I(c11)
    C2 = hp ** 2 * Xi0 / 2 + hp ** 3 * c9 / 6
    C3 = Xi0 * hp * eta + Xi0 * hp ** 2 + 2 * c9 * hp ** 2 * eta + c10 * hp ** 3 / 6
    C3_tight = Xi0 * hp * eta + Xi0 * hp ** 2 / 2 + c9 * hp ** 2 * eta + c10 * hp ** 3 / 6
    M4B = 6 * (1 + 4 * u0 ** 2) / (1 - u0 ** 2) ** 3 / iv.sqrt(1 - u0 ** 2)
    CE4 = 2 * (c11 * hp ** 5 / 120 + M4B * hp ** 4 / 48)
    say("Xi0 <= %.6f  C2 <= %.6f  C3 <= %.6f (direct recount of (E3) gives %.6f: md value is conservative)"
        % (hi(Xi0), hi(C2), hi(C3), hi(C3_tight)))
    say("M4B <= %.5f  C_(E4) <= %.6f" % (hi(M4B), hi(CE4)))
    # Lemma S
    z2 = pi ** 2 / 6
    s0 = iv.sqrt((z2 / 2 - I(11) / 16) / 8)
    s1 = iv.sqrt(I(3) / 8 + 4 * s0 ** 2)
    stot = 4 + 5 * s0 + s1
    cnl = 6 + 4 * eta + eta ** 2
    CS = stot / (1 - stot * cnl * eta)
    say("Lemma S: sigma0^2=%.7f sigma1^2=%.7f s_tot<=%.6f c_nl*s_tot<=%.5f C_S<=%.6f (claimed 7.83)"
        % (hi(s0 ** 2), hi(s1 ** 2), hi(stot), hi(stot * cnl), hi(CS)))
    # Prop A
    A1 = 6 * (Cstar * C2 ** 2 * eta + CE4)
    E1 = (2 * hp * lam ** 2 * C2 ** 2 * eta + hp * Fp * C3 + 2 * Fp * C2 * eta) / (Fm ** 2 * rm)
    dmax = (pi / 2) * C2 * lam ** 2 * eta / Fm
    kap3 = ((1 + dmax) ** 3 / (1 - dmax) - 1) / dmax
    A2 = Fp ** 2 * (kap3 * (pi / 2) * C2 / Fm + (1 + kap3 * dmax) * E1)
    A3 = (A2 + Qp * A1) / (Qm + Fm)
    A4 = (3 * Fp ** 2 * (pi / 2) * C2 + Fp ** 2 * A3) / Qm
    CAp = CS * A4
    say("Prop A: A1<=%.4f E1<=%.4f kap3<=%.5f A2<=%.4f A3<=%.4f A4<=%.4f  C_A' <= %.4f  (quoted %s): %s"
        % (hi(A1), hi(E1), hi(kap3), hi(A2), hi(A3), hi(A4), hi(CAp), CAp_q, hi(CAp) <= CAp_q))
    # variant d2 <= C_A lam^2 (d4 + d3^2)
    A1b = 6 * iv.mpf([max(lo(Cstar * C2 ** 2), lo(CE4)), max(hi(Cstar * C2 ** 2), hi(CE4))])
    A3b = (A2 + Qp * A1b) / (Qm + Fm)
    CAb = CS * (3 * Fp ** 2 * (pi / 2) * C2 + Fp ** 2 * A3b) / Qm
    say("Prop A variant (d4 + d3^2 form): C_A <= %.4f%s" % (hi(CAb), " (quoted 188.9)" if lam0 == 0.4 else " (not quoted in the md)"))

    # Prop C'
    def propCp(c0p):
        c0p = I(c0p)
        br = iv.asin(lam) / lam
        Cl = 2 * (1 + kS) + lam ** 2 * (2 + eta) / Sm
        Ca = (1 + lam) / Sm
        Cw = 2 * hp * (1 + kS) / (rm * Sm ** 2) + 2 / Sm
        db = (1 + lam) * c0p * lam ** 2 / (rm * Sm)
        Caw = (Cw + 2 * br * (1 + lam) / (rm * Sm)) / (1 - db)
        n12 = Cl / 2 + (br + Ca * c0p * lam) / iv.sqrt(1 - db)
        sa = iv.sqrt((2 * z2 - 3) / 128)
        sb = iv.sqrt(I(1) / 8 + 4 * sa ** 2)
        Kl = (pi ** 2 / 16) * n12 + 2 * pi ** 2 * sb * Ca + pi ** 2 * sb * Ca * Caw * c0p * lam ** 2 + pi ** 2 * sa * Caw
        mus = iv.sqrt(3) / 2 - I(1) / 3
        hm_ = (n12 * lam ** 2 + Ca * lam) / mus
        th = c0p * (Kl + hm_)
        return dict(br=br, Cl=Cl, Ca=Ca, Cw=Cw, db=db, Caw=Caw, n12=n12, sa=sa, sb=sb, Kl=Kl, hi=hm_, th=th)

    d = propCp(c0p_q)
    say("Prop C' at c0' = %s: br<=%.5f C_l<=%.5f C_al<=%.5f C_w<=%.5f C_aw<=%.5f n12<=%.5f K_low<=%.4f hi<=%.4f"
        % (c0p_q, hi(d['br']), hi(d['Cl']), hi(d['Ca']), hi(d['Cw']), hi(d['Caw']), hi(d['n12']), hi(d['Kl']), hi(d['hi'])))
    say("         sigma_a^2 = %.8f sigma_b^2 = %.7f ; contraction c0'(K_low+hi) <= %.5f  (<1: %s)"
        % (hi(d['sa'] ** 2), hi(d['sb'] ** 2), hi(d['th']), hi(d['th']) < 1))
    # largest c0' with contraction <= 0.999 (informative)
    a_, b_ = 0.0, 0.2
    for _ in range(60):
        m_ = (a_ + b_) / 2
        if hi(propCp(m_)['th']) < 0.999:
            a_ = m_
        else:
            b_ = m_
    say("         (informative) Prop C' closes for every c0' <= %.5f (contraction < 0.999)" % a_)
    # Theorem C4(a)
    ok_a = hi(I(CAp_q) * I(Gam4_q)) <= c0p_q and Gam4_q <= 0.01 and hi(CAp) <= CAp_q
    say("Thm C4(a) with the md's rounded numbers: C_A'(quoted %s)*Gamma4 = %.6f <= c0' = %s : %s"
        % (CAp_q, hi(I(CAp_q) * I(Gam4_q)), c0p_q, ok_a))
    say("Thm C4(a) with the computed enclosure:  C_A'(<= %.4f)*Gamma4 = %.7f <= c0' = %s (contraction %.4f) : %s"
        % (hi(CAp), hi(CAp * I(Gam4_q)), c0p_true, hi(propCp(c0p_true)['th']),
           hi(CAp * I(Gam4_q)) <= c0p_true and hi(propCp(c0p_true)['th']) < 1))
    # Theorem C4(b)
    G4 = I(Gam4_q)
    lam_max = pi * ((1 + G4) / (1 - G4)) ** 2 * I(eps_q)
    ok_b = hi(I(C4n_q) * I(gam4_q)) <= Gam4_q and hi(lam_max) <= lam0
    say("Thm C4(b): C_4*gamma4 = %.6e <= Gamma4 = %s : %s ;  lambda <= pi((1+G)/(1-G))^2 eps = %.5f <= %s"
        % (hi(I(C4n_q) * I(gam4_q)), Gam4_q, hi(I(C4n_q) * I(gam4_q)) <= Gam4_q, hi(lam_max), lam0))
    say("           -> C4(b) arithmetic: %s" % ok_b)

    # Prop C (blind route)
    def propC(c0):
        c0 = I(c0)
        dd = propCp(0.0)
        db = (1 + lam) * c0 * lam ** 2 / (rm * Sm)
        return (pi ** 2 / 16) * c0 * (dd['Cl'] / 2 * lam + (dd['br'] + dd['Ca'] * c0 * lam ** 2) / iv.sqrt(1 - db) + dd['Ca'])

    say("Prop C at c0 = %s: contraction <= %.5f (<1: %s); note c0*lam0^2 = %.4f > eta0 = 0.01, so the md's"
        " statement of Prop C must add d2 <= eta0" % (c0_q, hi(propC(c0_q)), hi(propC(c0_q)) < 1, c0_q * lam0 ** 2))
    kint = 9 + 25 * eta
    G5 = I(c0_q) / (kint * I(hi(CAb))) ** iv.mpf(1.5)
    say("Thm C5 route 2: Gamma5 = c0 (9.25 C_A)^(-3/2) >= %.5e (quoted %s : %s)" % (lo(G5), Gam5_q, lo(G5) >= Gam5_q))
    say("    gamma5' from the md's rounded Gamma5 and C_5 <= %s: %.4e (quoted %s : %s)"
        % (C5n_q, lo(I(Gam5_q) / C5n_q), gam5_q, lo(I(Gam5_q) / C5n_q) >= gam5_q))
    for C5x in (1394.0085, 1393.8879):
        say("    gamma5' from the enclosure Gamma5 >= %.6e and C_5 <= %s: %.5e (quoted %s : %s)"
            % (lo(G5), C5x, lo(G5 / I(C5x)), gam5_q, lo(G5 / I(C5x)) >= gam5_q))


run(0.4, '3.3954', '5.5007', '100.87', 0.0260, 189.3, 1.37e-4, 3.8e-7, 1 / 9, 357.6, 0.2424, 3.31e-6, 2.38e-9, 1394, 0.02604)
run(0.5, '5.0453', '8.3880', '214.65', 0.0217, 310.0, 7.0e-5, 1.95e-7, 0.152, 357.6, 0.2064, 1.34e-6, 9.6e-10, 1394, 0.02173)
open(__file__.replace('.py', '.txt'), 'w').write("\n".join(out) + "\n")
