"""Constructor E: every constant of sections 3-6 of constructor_E.md, in mpmath interval arithmetic
(outward rounding, 40 digits).  Upper bounds are the right endpoints .b, lower bounds the left endpoints .a.
lambda_0 = 2/5, eta_0 = 1/100 throughout (the paper's Table tab:constants, first column).
"""
from mpmath import iv, mp

iv.dps = 40
mp.dps = 40
out = []


def say(s):
    print(s, flush=True)
    out.append(s)


def up(x):
    return float(x.b)


def cu(x, nd=5):
    """decimal string >= the right endpoint of x (directed rounding)"""
    from mpmath import mpf, ceil
    v = ceil(mpf(x.b) * 10 ** nd) / mpf(10) ** nd
    return ("%." + str(nd) + "f") % float(v) if float(v) * 10 ** nd == int(round(float(v) * 10 ** nd)) else str(v)


def cd(x, nd=5):
    """decimal string <= the left endpoint of x"""
    from mpmath import mpf, floor
    v = floor(mpf(x.a) * 10 ** nd) / mpf(10) ** nd
    return ("%." + str(nd) + "f") % float(v)


def lo(x):
    return float(x.a)


def chk(name, cond):
    say("  [%s] %s" % ("OK" if cond else "FAIL", name))
    assert cond, name


I = iv.mpf
pi = iv.pi
eta0 = I(1) / 100
lam0 = I(2) / 5

# ---------------- the paper's standing constants (Section ss:setup, Lemmas xi, E, defect, stability, Rprime)
hp, hm = 1 + eta0, 1 - eta0
rp, rm = hp, hm                                   # rho_+-
Rx = iv.sqrt(hp ** 2 + eta0 ** 2)
u0 = lam0 * hp
Cp = u0 + eta0
Sm = iv.sqrt(1 - Cp ** 2)
kS = Cp / Sm
Fm, Fp = hm ** 2, hp * Rx
Qm, Qp = Fm ** 3 / (rp * hp ** 3), Fp ** 3 / (rm * hm ** 3)
xi0 = 1 / (rm * Sm ** 3)
xi1 = 1 / (rm ** 2 * Sm ** 3) + eta0 / (rm ** 3 * Sm ** 4) + 3 * Cp / (rm ** 2 * Sm ** 5)
CE2 = hp ** 2 * xi0 / 2 + hp ** 3 * xi1 / 6
r, R = hm, Rx
gam0 = iv.atan2(iv.sqrt(R ** 2 - r ** 2), r)     # arccos(r/R)
c1g = iv.sin(2 * gam0) / (2 * gam0)
Lphi = R ** 2 / (rm * r)
Cstar = R * rp * Lphi ** 2 / (2 * c1g ** 2 * r ** 4)
sig0 = iv.sqrt((pi ** 2 / 12 - I(11) / 16) / 8)
sig1 = iv.sqrt(I(3) / 8 + 4 * sig0 ** 2)
stot = 4 + 5 * sig0 + sig1
cnl = 6 + 4 * eta0 + eta0 ** 2
CS = stot / (1 - stot * cnl * eta0)
dmax = (pi / 2) * CE2 * lam0 ** 2 * eta0 / Fm
kap3 = ((1 + dmax) ** 3 / (1 - dmax) - 1) / dmax
M4B = 6 * (1 + 4 * u0 ** 2) * (1 - u0 ** 2) ** (-I(7) / 2)
Cl = 2 * (1 + kS) + lam0 ** 2 * (2 + eta0) / Sm
Ca = (1 + lam0) / Sm
c0p = I(26) / 1000                                # c_0' of prop:Cprime (lambda_0 = 2/5)
Gam3 = I(258) / 10 ** 6                           # Theorem D.8(a) (verified fourth pass)
C3 = I(12224) / 100                               # lem:normalise, M = 3, eta <= 0.01 (verified fourth pass)

say("Paper constants (lambda_0 = 2/5):")
for nm, v in [("S_-", Sm), ("C_+", Cp), ("xi_0", xi0), ("xi_1", xi1), ("C_E2", CE2), ("C_*", Cstar), ("C_S", CS),
              ("F_-", Fm), ("F_+", Fp), ("Q_-", Qm), ("Q_+", Qp), ("delta_max", dmax), ("kappa_3", kap3),
              ("M_4^B", M4B), ("C_ell", Cl), ("C_alpha", Ca)]:
    say("  %-10s in [%s, %s]" % (nm, cd(v, 6), cu(v, 6)))
chk("C_S <= 7.8273", up(CS) <= 7.8273)
chk("C_* <= 0.6069", up(Cstar) <= 0.6069)
chk("C_E2 <= 1.2662", up(CE2) <= 1.2662)

# ---------------- Section 2-3: Lemma E.2 and Theorem E.3
db = (1 + lam0) * eta0 / (rm * Sm)
kt = rp * Cp * db * (1 + lam0) / (rm * Sm)
cand = [(1 + db) ** 2, Cp + lam0 + kt, db * (2 + db) + kt]
ctau_num = max(up(c) for c in cand)
ctau = I(ctau_num) / (rm * Sm)                    # max of upper ends, then divided (upper bound)
K3 = (3 + db + 3 * lam0 * Cp + lam0 * db) / Sm + (1 + lam0 * Cp) * Cp * db / Sm ** 2 + Cl / 2
K1 = Ca + ctau * (1 + eta0) + (1 + db) ** 2
K2 = (1 + lam0) * (2 + db) / (rm * Sm) + (1 + db) ** 2
CN = max(up(K1 + lam0 * K3), up(K2))
say("Theorem E.3:")
for nm, v in [("delta_bar", db), ("kappa_t", kt), ("c_tau", ctau), ("K_1", K1), ("K_2", K2), ("K_3", K3),
              ("K_1+lam0 K_3", K1 + lam0 * K3)]:
    say("  %-14s <= %s" % (nm, cu(v)))
say("  C_N = max(K_1 + lam0 K_3, K_2) <= %s" % cu(I(CN)))

# ---------------- Section 5: Proposition E.5 (two-scale expansion step)
Amax = 1 / (rm * Sm ** 2) + 2 * eta0 / (rm ** 2 * Sm ** 3) + eta0 ** 2 / (rm ** 3 * Sm ** 4)
aA = (eta0 / (rm ** 3 * Sm ** 3) + 2 * Cp / (rm ** 2 * Sm ** 4)
      + 2 * (eta0 / (rm ** 3 * Sm ** 3) + eta0 * (2 * eta0 / (rm ** 4 * Sm ** 4) + 3 * Cp / (rm ** 3 * Sm ** 5)))
      + 2 * eta0 ** 2 / (rm ** 4 * Sm ** 4) + eta0 ** 2 * (3 * eta0 / (rm ** 5 * Sm ** 5) + 4 * Cp / (rm ** 4 * Sm ** 6)))
aV = Cp / (rm ** 2 * Sm ** 4) + eta0 / (rm ** 3 * Sm ** 4) + 3 * Cp / (rm ** 2 * Sm ** 5)
aU = eta0 * (2 * Cp / (rm ** 3 * Sm ** 5) + 1 / (rm ** 3 * Sm ** 5) + 2 * Cp * eta0 / (rm ** 4 * Sm ** 6)
             + 5 * Cp ** 2 / (rm ** 3 * Sm ** 7))
aW = aA + aV + 3 * aU
aP = 3 * eta0 / (rm ** 5 * Sm ** 5) + 4 * Cp / (rm ** 4 * Sm ** 6)
aD = 3 * (1 + 4 * Cp ** 2) / (rm ** 4 * Sm ** 7) + Cp * (15 + 20 * Cp ** 2) / (rm ** 3 * Sm ** 9) + 2 * Cp / (rm ** 4 * Sm ** 6)
aL = aP + 3 * aD
e30 = xi0 * hp ** 2 / 2 + xi0 * hp * eta0 + hp ** 3 * aW / 6
e3lt = hp ** 3 * Amax / (6 * rm * Sm)
e3gt = hp ** 2 * Amax / 2
e3q = 2 * xi0 * hp
e40 = hp ** 5 * aL / 60 + M4B * hp ** 4 / 24
e4lt = hp ** 5 / (60 * rm ** 4 * Sm ** 5)
e4gt = hp ** 4 / (12 * rm ** 3 * Sm ** 4)
Om = CS * Fp ** 2 / (Qm * (Qm + Fm))
al3 = Om * Fp ** 2 * (1 + kap3 * dmax) * hp * Fp / (Fm ** 2 * rm)
al4 = Om * 6 * Qp
al0 = (CS / Qm) * 3 * Fp ** 2 * (pi / 2) * CE2 + Om * (
    Fp ** 2 * kap3 * (pi / 2) * CE2 / Fm
    + Fp ** 2 * (1 + kap3 * dmax) * (2 * hp * lam0 ** 2 * CE2 ** 2 * eta0 + 2 * eta0 * Fp * CE2) / (Fm ** 2 * rm)
    + 6 * Qp * Cstar * CE2 ** 2 * eta0)
Alt = al3 * e3lt + al4 * e4lt
Agt = al3 * e3gt + al4 * e4gt
A0 = al0 + al3 * e30 + al4 * e40
Aq = al3 * e3q
say("Proposition E.5:")
for nm, v in [("A_max", Amax), ("a_A", aA), ("a_V", aV), ("a_U", aU), ("a_W", aW), ("a_P", aP), ("a_Delta", aD),
              ("a_Lambda", aL), ("e_30", e30), ("e_3<", e3lt), ("e_3>", e3gt), ("e_3q", e3q), ("e_40", e40),
              ("e_4<", e4lt), ("e_4>", e4gt), ("alpha_3", al3), ("alpha_4", al4), ("alpha_0", al0),
              ("A_<", Alt), ("A_>", Agt), ("A_0", A0), ("A_q", Aq)]:
    say("  %-10s <= %s" % (nm, cu(v)))


# ---------------- Section 4: Proposition E.4 (inversion on high frequencies), as a function of kappa
def CL_of(kap):
    kap = I(kap)
    be1 = kap / 16
    lam1 = iv.sin(be1)
    c1 = iv.cos(be1)
    b1 = be1 / lam1
    xc = I(3)
    mlo = I(71) / 480
    mmid = 1 - I(1) / 1536 - iv.sin(I(1))
    mhi = c1 - b1 / pi
    s75 = I(3) / 4
    n2a = 2 * (8 / (3 * mlo ** 2 * kap ** 3) + (pi - 1) / mmid ** 2 + (6 - pi) / mhi ** 2)
    n2b = 4 * (28 / (3 * mlo ** 2 * kap ** 5) + 1 / (xc * mmid ** 2) + 32 * b1 ** 2 / (45 * mlo ** 4 * kap ** 5)
               + (pi - 1) * (s75 * b1) ** 2 / mmid ** 4 + (6 - pi) * (s75 * b1) ** 2 / mhi ** 4)
    m0v = mhi if up(mhi) < lo(c1) else c1
    n0a = 2 * (pi / c1 ** 2 + (6 - pi) / mhi ** 2)
    n0b = 4 * ((4 / kap ** 2) * (kap / 2) / c1 ** 2 + 1 / (xc * m0v ** 2) + b1 ** 2 / (27 * c1 ** 4)
               + (pi - 1) * (s75 * b1) ** 2 / c1 ** 4 + (6 - pi) * (s75 * b1) ** 2 / mhi ** 4)
    high = 4 / (c1 - pi * b1 / (2 * xc))
    CL = high + iv.sqrt(iv.sqrt(n0a * n0b)) + iv.sqrt(iv.sqrt(n2a * n2b))
    return dict(lam1=lam1, c1=c1, b1=b1, mlo=mlo, mmid=mmid, mhi=mhi, high=high, n0a=n0a, n0b=n0b, n2a=n2a,
                n2b=n2b, CL=CL, xc=xc)


# ---------------- Section 6: assembly (Theorem E.6), choose kappa
def assemble(kap):
    d = CL_of(kap)
    lam1 = d['lam1']
    kapI = I(kap)
    Blt = 3 * (lam1 ** 2 + 4 * (kapI + lam1) ** 2)
    Bgt = 1 + (pi * lam1 / (2 * kapI)) ** 2
    absorb_low = Alt * Blt
    KK = K1 + lam1 * K3 + K2
    g_abs = 1 / (4 * (4 * Agt * Bgt * d['CL'] * KK + Aq * lam1))
    g_A0 = c0p / (2 * A0)
    g_D8 = Gam3 * lam1
    gam_u = min(up(eta0), lo(g_abs), lo(g_A0), lo(g_D8))
    return dict(d, Blt=Blt, Bgt=Bgt, absorb_low=absorb_low, KK=KK, g_abs=g_abs, g_A0=g_A0, g_D8=g_D8, gam_u=gam_u)


say("Choice of kappa: largest kappa on the grid 0.001*j with A_< B_<(kappa) <= 1/4")
best = None
for j in range(1, 300):
    kap = j / 1000.0
    a = assemble(kap)
    if up(a['absorb_low']) <= 0.25:
        best = (kap, a)
kap, a = best
say("  kappa = %.3f, lambda_1 = sin(kappa/16) in [%.6e, %.6e], A_< B_< <= %.5f" % (kap, lo(a['lam1']), up(a['lam1']),
                                                                                    up(a['absorb_low'])))
chk("A_< B_< <= 1/4", up(a['absorb_low']) <= 0.25)
say("Proposition E.4 at this kappa:")
for nm in ['c1', 'b1', 'mlo', 'mmid', 'mhi', 'high', 'n0a', 'n0b', 'n2a', 'n2b', 'CL']:
    say("  %-6s in [%.6e, %.6e]" % (nm, lo(a[nm]), up(a[nm])))
chk("m_mid > 0 and m_hi > 0", lo(a['mmid']) > 0 and lo(a['mhi']) > 0)
chk("c_1 - pi b_1/(2 x_c) > 0", lo(a['c1'] - pi * a['b1'] / (2 * a['xc'])) > 0)
chk("kappa <= 1/2", kap <= 0.5)
say("Theorem E.6:")
for nm in ['Blt', 'Bgt', 'KK', 'g_abs', 'g_A0', 'g_D8']:
    say("  %-6s in [%.6e, %.6e]" % (nm, lo(a[nm]), up(a[nm])))
gam_u = a['gam_u']
say("  gamma_u = min(eta_0, g_abs, g_A0, g_D8) >= %.6e" % gam_u)
import math


def floor2(x):
    e = math.floor(math.log10(x))
    return math.floor(x / 10 ** (e - 2)) * 10 ** (e - 2)


gu = floor2(gam_u)
say("  rounded down: gamma_u = %.2e" % gu)
chk("gamma_u(rounded) <= every bound", gu <= gam_u)
gup = gu / up(C3)
gup_r = floor2(gup)
say("  GL(2) form: gamma_u' = gamma_u / C_3 >= %.6e, rounded down %.2e" % (gup, gup_r))
Gp = I(gup_r) * C3
lamb = pi * ((1 + Gp) / (1 - Gp)) ** 2 / 9
say("  Gamma' = C_3 gamma_u' <= %.4e;  lambda <= pi((1+G')/(1-G'))^2/9 <= %.6f" % (up(Gp), up(lamb)))
chk("lambda <= 2/5 in the GL(2) form", up(lamb) <= 0.4)
chk("C_3 gamma_u' <= gamma_u", up(Gp) <= gu)
chk("gamma_u' <= 0.01 (lem:normalise)", gup_r <= 0.01)

# (T1) in the form of the paper's rem:conditional (lambda <= kappa/2, f_< = V_{N0} f, eta_1 = eta_0)
absq = 1 - Aq * lam0 * eta0
chk("A_q lambda_0 eta_0 < 1", lo(absq) > 0)
say("(T1) in the form of rem:conditional (eta_1 = eta_0, no kappa^-3 needed):")
say("  A_<^rc = A_</(1 - A_q lam0 eta0) <= %s" % cu(Alt / absq))
say("  A_>^rc = A_>(1 + pi^2/16)/(1 - A_q lam0 eta0) <= %s" % cu(Agt * (1 + pi ** 2 / 16) / absq))
say("  A_0^rc = A_0/(1 - A_q lam0 eta0) <= %s" % cu(A0 / absq))
say("Special cases of Prop E.5 (Remark 1 of section 5):")
say("  (A_< + A_0)/(1 - A_q lam0 eta0) <= %s   [prop:A form, lambda^2 d_4]" % cu((Alt + A0) / absq))
say("  A_> + A_0 lam0 + A_q eta0 <= %s          [prop:A3 form, lambda d_3]" % cu(Agt + A0 * lam0 + Aq * eta0))

# sensitivity: gamma_u for other kappa (for the record)
say("Sensitivity (kappa, A_< B_<, C_L, gamma_u):")
for kk in [0.02, 0.04, 0.06, 0.08, kap]:
    b = assemble(kk)
    say("  kappa = %.3f: A_<B_< <= %.4f, C_L <= %.4e, gamma_u >= %.4e%s" % (kk, up(b['absorb_low']), up(b['CL']),
                                                                         b['gam_u'],
                                                                         "" if up(b['absorb_low']) <= 0.25 else "  (absorption fails)"))
say("all checks passed")
open(__file__.replace('.py', '_output.txt'), 'w').write("\n".join(out) + "\n")
