"""Interval-arithmetic check of every constant quoted in Section 5 of the paper (version 3).

Adapted from targets/flotation-homothety/code_hostile_C/hostile_chain.py (the hostile audit's independent
re-implementation of the constant chain from the written formulas) and from part (1) of
code_hostile_C/hostile_normalise.py (the normalisation constant C_4).  Changes: the quoted values are those of
the paper (C_A <= 310.1 and c_0' = 0.02173 for lambda_0 = 1/2, audit fix m1); the parts on Proposition C,
Gamma_5 and gamma_5' (not in the paper) are omitted; the interval computations of C_4, C_9 (and C_5, for the
record) are added; the last block prints the entries of Table 1 of the paper, rounded in the safe direction.
Names: "Lemma D", "Lemma S", "Prop A", "Prop C'" are Lemmas 5.6, 5.7 and Propositions 5.10, 5.12 of the paper;
K_low, K_high are Theta_low, Theta_high of the paper; C_a, C_aw are C_alpha, C_{alpha omega}.

Inputs: the Lemma X constants of constants_c4_output.txt and constants_c4_lam05_output.txt, rounded UP
(xi_1 <= 3.3954, xi_2 <= 5.5007, xi_3 <= 100.87 for lambda_0 = 0.4; 5.0453, 8.3880, 214.65 for lambda_0 = 1/2).
Every printed number is the upper (or, where stated, lower) endpoint of an mpmath interval with 40 digits;
every decision uses the safe endpoint.
"""
import math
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
        lo_, hi_ = lo_ - mpf('1e-35'), hi_ + mpf('1e-35')
    return iv.mpf([lo_, hi_])


def iacos(x):
    from mpmath import mp
    return _mono(mp.acos, x, False)


def iasin(x):
    from mpmath import mp
    return _mono(mp.asin, x, True)


def hi(x):
    return float(mpf(x.b))


def lo(x):
    return float(mpf(x.a))


def rup(x, nd):
    """upper endpoint rounded up to nd decimals (the safe direction for an upper bound)"""
    return "%.*f" % (nd, math.ceil(hi(x) * 10 ** nd * (1 + 1e-14)) / 10 ** nd)


def rdn(x, nd):
    """lower endpoint rounded down to nd decimals (the safe direction for a lower bound)"""
    return "%.*f" % (nd, math.floor(lo(x) * 10 ** nd * (1 - 1e-14)) / 10 ** nd)


TABLE = {}


def run(lam0, xi1, xi2, xi3, c0p, CA_q, Gam_q, gam_q, eps_q, C4n_q):
    say("=" * 100)
    say("lambda_0 = %s; Lemma X inputs (rounded up) xi_1=%s xi_2=%s xi_3=%s" % (lam0, xi1, xi2, xi3))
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
    say("R_x <= %.6f  u_0 = %.4f  C_+ = %.4f  S_- >= %.6f  kappa_S <= %.6f" % (hi(Rx), hi(u0), hi(Cp), lo(Sm), hi(kS)))
    say("F_- >= %.6f  F_+ <= %.6f  Q_- >= %.6f  Q_+ <= %.6f" % (lo(Fm), hi(Fp), lo(Qm), hi(Qp)))
    # Lemma D (paper lem:defect with r = h_-, R = R_x, r_- = 1 - eta, r_+ = 1 + eta)
    g0 = iacos(hm / Rx)
    c1 = iv.sin(2 * g0) / (2 * g0)
    Lam = Rx ** 2 / (rm * hm)
    Cstar = Rx * rp * Lam ** 2 / (2 * c1 ** 2 * hm ** 4)
    say("Lemma D: C_* <= %.6f" % hi(Cstar))
    xi0 = 1 / (rm * Sm ** 3)
    xi1, xi2, xi3 = I(xi1), I(xi2), I(xi3)
    C2 = hp ** 2 * xi0 / 2 + hp ** 3 * xi1 / 6
    C3 = xi0 * hp * eta + xi0 * hp ** 2 + 2 * xi1 * hp ** 2 * eta + xi2 * hp ** 3 / 6
    C3_tight = xi0 * hp * eta + xi0 * hp ** 2 / 2 + xi1 * hp ** 2 * eta + xi2 * hp ** 3 / 6
    M4B = 6 * (1 + 4 * u0 ** 2) / (1 - u0 ** 2) ** 3 / iv.sqrt(1 - u0 ** 2)
    CE4 = 2 * (xi3 * hp ** 5 / 120 + M4B * hp ** 4 / 48)
    say("xi_0 <= %.6f  C_E2 <= %.6f  C_E3 <= %.6f (the integration in Lemma E gives %.6f; the larger value is used)"
        % (hi(xi0), hi(C2), hi(C3), hi(C3_tight)))
    say("M_4^B <= %.5f  C_E4 <= %.6f" % (hi(M4B), hi(CE4)))
    # Lemma S
    z2 = pi ** 2 / 6
    s0 = iv.sqrt((z2 / 2 - I(11) / 16) / 8)
    s1 = iv.sqrt(I(3) / 8 + 4 * s0 ** 2)
    stot = 4 + 5 * s0 + s1
    cnl = 6 + 4 * eta + eta ** 2
    CS = stot / (1 - stot * cnl * eta)
    say("Lemma S: sigma_0^2 <= %.7f sigma_1^2 <= %.7f s_tot <= %.6f c_nl <= %.4f C_S <= %.6f"
        % (hi(s0 ** 2), hi(s1 ** 2), hi(stot), hi(cnl), hi(CS)))
    # Proposition A
    A1 = 6 * (Cstar * C2 ** 2 * eta + CE4)
    E1 = (2 * hp * lam ** 2 * C2 ** 2 * eta + hp * Fp * C3 + 2 * Fp * C2 * eta) / (Fm ** 2 * rm)
    dmax = (pi / 2) * C2 * lam ** 2 * eta / Fm
    kap3 = ((1 + dmax) ** 3 / (1 - dmax) - 1) / dmax
    A2 = Fp ** 2 * (kap3 * (pi / 2) * C2 / Fm + (1 + kap3 * dmax) * E1)
    A3 = (A2 + Qp * A1) / (Qm + Fm)
    A4 = (3 * Fp ** 2 * (pi / 2) * C2 + Fp ** 2 * A3) / Qm
    CA = CS * A4
    say("Prop A: A_1 <= %.4f E_1 <= %.4f delta_max <= %.6f kappa_3 <= %.5f A_2 <= %.4f A_3 <= %.4f A_4 <= %.4f"
        % (hi(A1), hi(E1), hi(dmax), hi(kap3), hi(A2), hi(A3), hi(A4)))
    say("        C_A = C_S A_4 <= %.4f  (quoted %s): %s" % (hi(CA), CA_q, hi(CA) <= CA_q))
    assert hi(CA) <= CA_q

    # Proposition C'
    def propCp(c0p):
        c0p = I(c0p)
        br = iasin(lam) / lam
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
        return dict(br=br, Cl=Cl, Ca=Ca, Cw=Cw, db=db, Caw=Caw, n12=n12, sa=sa, sb=sb, Kl=Kl, hi=hm_, th=th, mus=mus)

    d = propCp(c0p)
    say("Prop C' at c_0' = %s: beta_0/lambda <= %.5f C_l <= %.5f C_a <= %.5f C_w <= %.5f delta_b <= %.6f C_aw <= %.5f"
        % (c0p, hi(d['br']), hi(d['Cl']), hi(d['Ca']), hi(d['Cw']), hi(d['db']), hi(d['Caw'])))
    say("        n_12 <= %.5f K_low <= %.4f K_high <= %.4f mu_* >= %.6f sigma_a^2 <= %.8f sigma_b^2 <= %.7f"
        % (hi(d['n12']), hi(d['Kl']), hi(d['hi']), lo(d['mus']), hi(d['sa'] ** 2), hi(d['sb'] ** 2)))
    say("        contraction c_0'(K_low + K_high) <= %.5f  (< 1: %s)" % (hi(d['th']), hi(d['th']) < 1))
    assert hi(d['th']) < 1
    # Theorem 1.5(a): C_A Gamma <= c_0' and Gamma <= eta_0
    ok_a = hi(I(CA_q) * I(Gam_q)) <= c0p and Gam_q <= 0.01
    say("Thm 1.5(a): C_A (quoted %s) * Gamma (%s) = %.7f <= c_0' = %s and Gamma <= eta_0 : %s"
        % (CA_q, Gam_q, hi(I(CA_q) * I(Gam_q)), c0p, ok_a))
    assert ok_a
    # Theorem 1.5(b): C_4 gamma <= Gamma, gamma <= 0.01, and the lambda-range
    G = I(Gam_q)
    lam_max = pi * ((1 + G) / (1 - G)) ** 2 * I(eps_q)
    ok_b = hi(I(C4n_q) * I(gam_q)) <= Gam_q and gam_q <= 0.01 and hi(lam_max) <= lam0
    say("Thm 1.5(b): C_4 (quoted %s) * gamma (%s) = %.6e <= Gamma = %s ; lambda <= pi((1+Gamma)/(1-Gamma))^2 eps = %.5f <= %s : %s"
        % (C4n_q, gam_q, hi(I(C4n_q) * I(gam_q)), Gam_q, hi(lam_max), lam0, ok_b))
    assert ok_b
    TABLE[lam0] = [
        ("S_- >=", rdn(Sm, 5)), ("kappa_S <=", rup(kS, 5)), ("xi_0 <=", rup(xi0, 4)),
        ("xi_1 <=", "%s" % mpf(xi1.b)), ("xi_2 <=", "%s" % mpf(xi2.b)), ("xi_3 <=", "%s" % mpf(xi3.b)),
        ("M_4^B <=", rup(M4B, 3)), ("C_E2 <=", rup(C2, 4)), ("C_E3 <=", rup(C3, 4)), ("C_E4 <=", rup(CE4, 4)),
        ("A_1 <=", rup(A1, 3)), ("E_1 <=", rup(E1, 4)), ("delta_max <=", rup(dmax, 4)), ("kappa_3 <=", rup(kap3, 4)),
        ("A_2 <=", rup(A2, 3)), ("A_3 <=", rup(A3, 3)), ("A_4 <=", rup(A4, 3)), ("C_A <=", rup(CA, 2)),
        ("beta_0/lambda <=", rup(d['br'], 4)), ("C_l <=", rup(d['Cl'], 4)), ("C_a <=", rup(d['Ca'], 4)),
        ("C_w <=", rup(d['Cw'], 4)), ("bar delta_b <=", rup(d['db'], 4)), ("C_aw <=", rup(d['Caw'], 4)),
        ("n_12 <=", rup(d['n12'], 4)), ("Theta_low <=", rup(d['Kl'], 3)), ("Theta_high <=", rup(d['hi'], 4)),
        ("c_0'(Theta_low+Theta_high) <=", rup(d['th'], 4)), ("lambda bound in (b) <=", rup(lam_max, 4))]
    TABLE['common'] = [("F_- >=", rdn(Fm, 4)), ("F_+ <=", rup(Fp, 5)), ("Q_- >=", rdn(Qm, 5)), ("Q_+ <=", rup(Qp, 5)),
                       ("R_x <=", rup(Rx, 5)), ("C_* <=", rup(Cstar, 4)), ("C_S <=", rup(CS, 4)),
                       ("sigma_0^2 <=", rup(s0 ** 2, 6)), ("sigma_1^2 <=", rup(s1 ** 2, 6)),
                       ("sigma_a^2 <=", rup(d['sa'] ** 2, 7)), ("sigma_b^2 <=", rup(d['sb'] ** 2, 6)),
                       ("mu_* >=", rdn(d['mus'], 5))]


# ---------------------------------------------------------------- normalisation constant C_4 (interval version)
def bell_table(M, x):
    """B[n][k] for 0<=k<=n<=M, x[1..M] intervals (x[0] unused); B_{n,k} = sum_i binom(n-1,i-1) x_i B_{n-i,k-1}."""
    B = [[iv.mpf(0)] * (M + 1) for _ in range(M + 1)]
    B[0][0] = iv.mpf(1)
    for n in range(1, M + 1):
        for k in range(1, n + 1):
            s = iv.mpf(0)
            for i in range(1, n - k + 2):
                s += math.comb(n - 1, i - 1) * x[i] * B[n - i][k - 1]
            B[n][k] = s
    return B


def icosh(x):
    return (iv.exp(x) + iv.exp(-x)) / 2


def isinh(x):
    return (iv.exp(x) - iv.exp(-x)) / 2


def C_bound(M, eta, s):
    eta = iv.mpf(eta)
    nu = 3 * eta
    W0 = (icosh(2 * nu) - 1) + isinh(2 * nu)
    W = (icosh(2 * nu) - 1) + isinh(2 * nu) * icosh(iv.mpf(s))
    assert float(mpf(W.b)) < 1
    rho = iv.mpf(s) / 2
    Ma0 = W0 / (1 + iv.sqrt(1 - W0))
    Ma = W / (1 + iv.sqrt(1 - W))
    Mt0 = W0 / (1 - W0)
    Mt = W / (1 - W)
    a_der = [1 + Ma0] + [math.factorial(j) * Ma / rho ** j for j in range(1, M + 1)]   # |a^(j)|
    am1_CM = Ma0 + sum(a_der[1:], iv.mpf(0))                                        # ||a-1||_{C^M}
    x = [None, 1 + Mt0] + [math.factorial(j - 1) * Mt / rho ** (j - 1) for j in range(2, M + 1)]
    Bt = bell_table(M, x)
    beta = max((sum((Bt[n][k] for n in range(k, M + 1)), iv.mpf(0)) for k in range(M + 1)), key=lambda z: float(mpf(z.b)))
    Lm = max((sum((math.comb(n, k) * a_der[n - k] for n in range(k, M + 1)), iv.mpf(0)) for k in range(M + 1)),
             key=lambda z: float(mpf(z.b)))
    m0 = Ma0 + (1 + Ma0) * eta
    tot = (am1_CM + Lm * beta * eta) / (1 - m0) + m0 / (1 - m0)
    return float(mpf((tot / eta).b)), dict(W=float(mpf(W.b)), beta=float(mpf(beta.b)), L=float(mpf(Lm.b)),
                                           m0=float(mpf(m0.b)), A=float(mpf((am1_CM / eta).b)))


say("=" * 100)
C4v, parts = C_bound(4, 0.01, 2.65)
say("Lemma 5.13 (normalisation, M = 4, eta <= 0.01, s = 2.65): W_s <= %.6f, A_4/eta <= %.4f, L_4 <= %.4f, "
    "beta_4 <= %.4f, m_0 <= %.6f, C_4 <= %.4f (quoted 357.6): %s"
    % (parts['W'], parts['A'], parts['L'], parts['beta'], parts['m0'], C4v, C4v <= 357.6))
assert C4v <= 357.6
for e in (1e-3, 1e-5, 1e-7):
    assert C_bound(4, e, 2.65)[0] <= C4v + 1e-9
say("    spot check of monotonicity in eta: the bound at eta = 1e-3, 1e-5, 1e-7 (same s) is below the value at eta = 0.01")
C9v = C_bound(9, 0.01, 2.80)[0]
gam9 = I(2e-6) / I('1.739e8')
say("Lemma 5.13 (M = 9, eta <= 0.01, s = 2.80): C_9 <= %.6e (quoted 1.739e8): %s ; gamma = 2e-6/1.739e8 >= %.6e (Remark 6.2(i))"
    % (C9v, C9v <= 1.739e8, lo(gam9)))
assert C9v <= 1.739e8 and lo(gam9) >= 1.15e-14
C5v = C_bound(5, 0.01, 2.742)[0]
say("Lemma 5.13 (M = 5, eta <= 0.01, s = 2.742; not quoted in the paper): C_5 <= %.4f" % C5v)

run(0.4, '3.3954', '5.5007', '100.87', 0.0260, 189.3, 1.37e-4, 3.8e-7, 1 / 9, 357.6)
run(0.5, '5.0453', '8.3880', '214.65', 0.02173, 310.1, 7.0e-5, 1.95e-7, 0.152, 357.6)
say("=" * 100)
say("Table 1 of the paper (upper bounds rounded up, lower bounds rounded down):")
say("    %-26s %-12s %-12s" % ("", "lambda_0=0.4", "lambda_0=0.5"))
for (name, v4), (_, v5) in zip(TABLE[0.4], TABLE[0.5]):
    say("    %-26s %-12s %-12s" % (name, v4, v5))
for name, v in TABLE['common']:
    say("    %-26s %-12s (both)" % (name, v))
say("all checks passed")
open('/workspace/paper/flotation-homothety/code_audit2_v3/chain_interval_fixedmono_output.txt', 'w').write("\n".join(out) + "\n")
