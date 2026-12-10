"""Hostile audit E: independent interval re-enclosure of every constant of constructor_E.md, sections 2-6,
and of the inputs taken from the paper / fourth pass (C_A' = C''_A, Gamma_3, c_0', C_3).

Written from the formulas in constructor_E.md and main.tex only (code_E/ not imported or read).
Interval arithmetic: mpmath.iv (outward rounding).  Monotone transcendental functions that iv lacks
(asin, acos) are evaluated at point arguments with mp.dps = 60 and widened by 1e-45 (far above the
error of mpmath at that precision).  cosh/sinh are built from iv.exp.
Run:  nice -n 10 python3 constants_hostile_E.py > constants_hostile_E_output.txt
"""
from mpmath import iv, mp
import itertools, math

iv.dps = 50
mp.dps = 60
EPS = mp.mpf('1e-45')


def I(x):
    return iv.mpf(x)


def point_fn(fn, x):
    """Interval enclosure of a monotone mp function at an exact point argument x (string/rational)."""
    v = fn(mp.mpf(x) if not isinstance(x, mp.mpf) else x)
    return iv.mpf([v - EPS, v + EPS])


def hi(x):
    return float(mp.mpf(x.b)) if hasattr(x, 'b') else float(x)


def lo(x):
    return float(mp.mpf(x.a))


def show(name, x, claim=None, kind='ub'):
    s = f"{name:34s} [{lo(x):.10g}, {hi(x):.10g}]"
    ok = None
    if claim is not None:
        if kind == 'ub':
            ok = x.b <= iv.mpf(claim).a
            s += f"   claimed <= {claim}: {'OK' if ok else 'FAIL'}"
        else:
            ok = x.a >= iv.mpf(claim).b
            s += f"   claimed >= {claim}: {'OK' if ok else 'FAIL'}"
    print(s)
    return ok


checks = []


def chk(name, x, claim=None, kind='ub'):
    ok = show(name, x, claim, kind)
    if ok is not None:
        checks.append((name, ok))


def imax(*xs):
    return iv.mpf([max(mp.mpf(x.a) for x in xs), max(mp.mpf(x.b) for x in xs)])


def imin(*xs):
    return iv.mpf([min(mp.mpf(x.a) for x in xs), min(mp.mpf(x.b) for x in xs)])


def icosh(x):
    return (iv.exp(x) + iv.exp(-x)) / 2


def isinh(x):
    return (iv.exp(x) - iv.exp(-x)) / 2


PI = iv.pi

# ---------------------------------------------------------------- paper base constants (lambda_0 = 2/5)
eta0 = I(1) / 100
lam0 = I(2) / 5
hp = rp = 1 + eta0
hm = rm = 1 - eta0
Rx = iv.sqrt(hp ** 2 + eta0 ** 2)
u0 = lam0 * hp
Cp = u0 + eta0
Sm = iv.sqrt(1 - Cp ** 2)
kS = Cp / Sm
Fm = hm ** 2
Fp = hp * Rx
Qm = Fm ** 3 / (rp * hp ** 3)
Qp = Fp ** 3 / (rm * hm ** 3)
xi0 = 1 / (rm * Sm ** 3)
xi1 = 1 / (rm ** 2 * Sm ** 3) + eta0 / (rm ** 3 * Sm ** 4) + 3 * Cp / (rm ** 2 * Sm ** 5)
CE2 = hp ** 2 * xi0 / 2 + hp ** 3 * xi1 / 6
M4B = 6 * (1 + 4 * u0 ** 2) * (1 - u0 ** 2) ** I('-3.5')
# lem:defect
r_, R_ = hm, Rx
gam0 = point_fn(mp.acos, mp.mpf('0.99') / mp.sqrt(mp.mpf('1.01') ** 2 + mp.mpf('0.01') ** 2))
c1d = iv.sin(2 * gam0) / (2 * gam0)
Lphi = R_ ** 2 / (rm * r_)
Cstar = R_ * rp * Lphi ** 2 / (2 * c1d ** 2 * r_ ** 4)
# lem:stability
s0 = iv.sqrt((PI ** 2 / 12 - I(11) / 16) / 8)
s1 = iv.sqrt(I(3) / 8 + 4 * s0 ** 2)
stot = 4 + 5 * s0 + s1
cnl = 6 + 4 * eta0 + eta0 ** 2
CS = stot / (1 - stot * cnl * eta0)
dmax = PI / 2 * CE2 * lam0 ** 2 * eta0 / Fm
k3 = ((1 + dmax) ** 3 / (1 - dmax) - 1) / dmax
Cl = 2 * (1 + kS) + lam0 ** 2 * (2 + eta0) / Sm
Ca = (1 + lam0) / Sm

print("== paper constants (Table tab:constants, lambda_0 = 2/5) ==")
chk("S_-", Sm, '0.91027', 'lb')
chk("S_- (constructor: >= 0.910276)", Sm, '0.910276', 'lb')
chk("kappa_S", kS, '0.45481')
chk("xi_0", xi0, '1.3392')
chk("xi_1", xi1, '3.3954')
chk("C_E2", CE2, '1.2662')
chk("M_4^B", M4B, '18.503')
chk("C_* (lem:defect)", Cstar, '0.6069')
chk("C_S (lem:stability)", CS, '7.8273')
chk("delta_max", dmax, '0.0033')
chk("kappa_3", k3, '4.0229')
chk("C_ell", Cl, '3.26292')
chk("C_alpha", Ca, '1.53800')
chk("Q_-", Qm, '0.90474', 'lb')
chk("Q_+", Qp, '1.10523')
chk("F_+", Fp, '1.02015')

# ---------------------------------------------------------------- constructor E, sections 2-3
dbar = (1 + lam0) * eta0 / (rm * Sm)
kt = rp * Cp * dbar * (1 + lam0) / (rm * Sm)
ctau = imax((1 + dbar) ** 2, Cp + lam0 + kt, dbar * (2 + dbar) + kt) / (rm * Sm)
K3 = (3 + dbar + 3 * lam0 * Cp + lam0 * dbar) / Sm + (1 + lam0 * Cp) * Cp * dbar / Sm ** 2 + Cl / 2
K1 = Ca + ctau * (1 + eta0) + (1 + dbar) ** 2
K2 = (1 + lam0) * (2 + dbar) / (rm * Sm) + (1 + dbar) ** 2
CN = imax(K1 + lam0 * K3, K2)
print("\n== constructor E, sections 2-3 ==")
chk("dbar", dbar, '0.01554')
chk("kappa_t", kt, '0.01010')
chk("c_tau", ctau, '1.14441')
chk("K_1", K1, '3.72516')
chk("K_2", K2, '4.16251')
chk("K_3", K3, '5.50587')
chk("C_N = max(K1+lam0 K3, K2)", CN, '5.92751')
chk("C_N (rounded, stated 5.9276)", CN, '5.9276')
chk("K1 (stated 3.7252)", K1, '3.7252')
chk("K2 (stated 4.1626)", K2, '4.1626')
chk("K3 (stated 5.5059)", K3, '5.5059')


# ---------------------------------------------------------------- Prop E.4
def CL_of(kappa_str, verbose=False):
    kap = I(kappa_str)
    b1_ = kap / 16
    # lambda_1 = sin(beta_1), c_1 = cos(beta_1): iv.sin / iv.cos on an interval argument are rigorous
    lam1_ = iv.sin(b1_)
    c1_ = iv.cos(b1_)
    bb1 = b1_ / lam1_
    xc = I(3)
    mlo = I(71) / 480
    sin1 = iv.sin(I(1))
    mmid = 1 - I(1) / 1536 - sin1
    mhi = c1_ - bb1 / PI
    n2a = 2 * (8 / (3 * mlo ** 2 * kap ** 3) + (PI - 1) / mmid ** 2 + (6 - PI) / mhi ** 2)
    n2b = 4 * (28 / (3 * mlo ** 2 * kap ** 5) + 32 * bb1 ** 2 / (45 * mlo ** 4 * kap ** 5) + 1 / (xc * mmid ** 2)
               + (3 * bb1 / 4) ** 2 * ((PI - 1) / mmid ** 4 + (6 - PI) / mhi ** 4))
    n0a = 2 * (PI / c1_ ** 2 + (6 - PI) / mhi ** 2)
    n0b = 4 * (2 / (kap * c1_ ** 2) + 1 / (xc * mhi ** 2) + bb1 ** 2 / (27 * c1_ ** 4)
               + (3 * bb1 / 4) ** 2 * ((PI - 1) / c1_ ** 4 + (6 - PI) / mhi ** 4))
    high = 4 / (c1_ - PI * bb1 / (2 * xc))
    t0 = (n0a * n0b) ** (I(1) / 4)
    t2 = (n2a * n2b) ** (I(1) / 4)
    CL = high + t0 + t2
    d = dict(kap=kap, b1=b1_, lam1=lam1_, c1=c1_, bb1=bb1, mlo=mlo, mmid=mmid, mhi=mhi, n2a=n2a, n2b=n2b,
             n0a=n0a, n0b=n0b, high=high, t0=t0, t2=t2, CL=CL)
    return d


E4 = CL_of('0.091')
print("\n== Prop E.4, kappa = 0.091 ==")
chk("lambda_1 = sin(kappa/16) >= 5.6874e-3", E4['lam1'], '5.6874e-3', 'lb')
chk("lambda_1 in [5.68746e-3, ...]", E4['lam1'], '5.68746e-3', 'lb')
chk("lambda_1 <= 5.68747e-3", E4['lam1'], '5.68747e-3', 'ub')
chk("m_mid >= 0.15787", E4['mmid'], '0.15787', 'lb')
chk("m_hi >= 0.68167", E4['mhi'], '0.68167', 'lb')
chk("high part 4/(c1 - pi b1/(2 x_c))", E4['high'])
chk("(n0a n0b)^(1/4) <= 7.0", E4['t0'], '7.0')
chk("(n2a n2b)^(1/4) <= 4462.9", E4['t2'], '4462.9')
chk("C_L(0.091) <= 4478.3", E4['CL'], '4478.3')
# asymptotic constant 36.95 kappa^-2 : leading term of (n2a n2b)^(1/4) kappa^2
mlo = I(71) / 480
lead = ((16 / (3 * mlo ** 2)) * 4 * (28 / (3 * mlo ** 2) + 32 / (45 * mlo ** 4))) ** (I(1) / 4)
chk("leading coefficient (claimed 36.95)", lead)
for ks in ['0.02', '0.04', '0.06', '0.08', '0.091', '0.2', '0.5']:
    d = CL_of(ks)
    print(f"   kappa={ks:6s} C_L <= {hi(d['CL']):.6g}   C_L*kappa^2 = {hi(d['CL'])*float(ks)**2:.5g}   "
          f"(n2a n2b)^(1/4) kappa^2 = {hi(d['t2'])*float(ks)**2:.6g}   m_hi>={lo(d['mhi']):.5f}")

# ---------------------------------------------------------------- Prop E.5
Amax = 1 / (rm * Sm ** 2) + 2 * eta0 / (rm ** 2 * Sm ** 3) + eta0 ** 2 / (rm ** 3 * Sm ** 4)
aA = (3 * eta0 / (rm ** 3 * Sm ** 3) + 2 * Cp / (rm ** 2 * Sm ** 4)
      + 2 * eta0 * (2 * eta0 / (rm ** 4 * Sm ** 4) + 3 * Cp / (rm ** 3 * Sm ** 5))
      + 2 * eta0 ** 2 / (rm ** 4 * Sm ** 4)
      + eta0 ** 2 * (3 * eta0 / (rm ** 5 * Sm ** 5) + 4 * Cp / (rm ** 4 * Sm ** 6)))
aV = Cp / (rm ** 2 * Sm ** 4) + eta0 / (rm ** 3 * Sm ** 4) + 3 * Cp / (rm ** 2 * Sm ** 5)
aU = eta0 * ((1 + 2 * Cp) / (rm ** 3 * Sm ** 5) + 2 * Cp * eta0 / (rm ** 4 * Sm ** 6) + 5 * Cp ** 2 / (rm ** 3 * Sm ** 7))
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
al3 = Om * Fp ** 3 * hp * (1 + k3 * dmax) / (Fm ** 2 * rm)
al4 = 6 * Om * Qp
al0 = (3 * PI / 2) * CS * Fp ** 2 * CE2 / Qm + Om * (
    (PI / 2) * Fp ** 2 * k3 * CE2 / Fm
    + Fp ** 2 * (1 + k3 * dmax) * (2 * hp * lam0 ** 2 * CE2 ** 2 + 2 * Fp * CE2) * eta0 / (Fm ** 2 * rm)
    + 6 * Qp * Cstar * CE2 ** 2 * eta0)
Alt = al3 * e3lt + al4 * e4lt
Agt = al3 * e3gt + al4 * e4gt
A0 = al0 + al3 * e30 + al4 * e40
Aq = al3 * e3q
print("\n== Prop E.5 ==")
for nm, x, c in [("A_max", Amax, '1.24625'), ("a_W", aW, '4.11353'), ("a_Lambda", aL, '93.09236'),
                 ("e_30", e30, '1.40295'), ("e_3<", e3lt, '0.23747'), ("e_3>", e3gt, '0.63565'), ("e_3q", e3q, '2.70518'),
                 ("e_40", e40, '2.43295'), ("e_4<", e4lt, '0.02918'), ("e_4>", e4gt, '0.13017'),
                 ("alpha_3", al3, '5.45645'), ("alpha_4", al4, '31.67664'), ("alpha_0", al0, '94.77009'),
                 ("A_<", Alt, '2.21998'), ("A_>", Agt, '7.59166'), ("A_0", A0, '179.49268'), ("A_q", Aq, '14.76064')]:
    chk(nm, x, c)
chk("a_A (no claim)", aA)
chk("a_V (no claim)", aV)
chk("a_U (no claim)", aU)
chk("a_P (no claim)", aP)
chk("a_Delta (no claim)", aD)
# Remark 0 / Remark 1 of section 5
den = 1 - Aq * lam0 * eta0
chk("Rem0: A_</(1-A_q lam0 eta0) <= 2.3593", Alt / den, '2.3593')
chk("Rem0: A_>(1+pi^2/16)/(..) <= 13.045", Agt * (1 + PI ** 2 / 16) / den, '13.045')
chk("Rem0: A_0/(..) <= 190.76", A0 / den, '190.76')
chk("Rem1: (A_<+A_0)/(..) <= 193.2", (Alt + A0) / den, '193.2')
chk("Rem1: A_> + A_0 lam0 + A_q eta0 <= 79.6", Agt + A0 * lam0 + Aq * eta0, '79.6')

# ---------------------------------------------------------------- inputs from the paper / fourth pass
# (i) w_0, xi_3', C_E3', C_E4', chain of prop:A3 -> C_A' (= C''_A)
w0 = 1 / (rm * Sm ** 2) + 1 / (rm * Sm ** 3) + 2 * eta0 / (rm ** 2 * Sm ** 3) + eta0 ** 2 / (rm ** 3 * Sm ** 4) + 3 * eta0 * Cp / (rm ** 2 * Sm ** 5)
aCp = point_fn(mp.acos, mp.mpf('0.414'))
alpha_lo = aCp - I('1e-12')
alpha_hi = PI - aCp + I('1e-12')
Pint = iv.mpf([mp.mpf('0.99'), mp.mpf('1.01')])
P1int = iv.mpf([-mp.mpf('0.01'), mp.mpf('0.01')])
ncell = 400
supP = supP1 = supA = mp.mpf(0)
A0e, A1e = mp.mpf(alpha_lo.a), mp.mpf(alpha_hi.b)
for i in range(ncell):
    a = iv.mpf([A0e + (A1e - A0e) * i / ncell, A0e + (A1e - A0e) * (i + 1) / ncell])
    S, C = iv.sin(a), iv.cos(a)
    gP = (3 * P1int * S + 6 * Pint * C) / (Pint ** 4 * S ** 5)
    gP1 = -1 / (Pint ** 3 * S ** 4)
    ga = (4 * P1int * S * C + 3 * Pint * S ** 2 + 15 * Pint * C ** 2) / (Pint ** 3 * S ** 6)
    supP = max(supP, abs(mp.mpf(gP.a)), abs(mp.mpf(gP.b)))
    supP1 = max(supP1, abs(mp.mpf(gP1.a)), abs(mp.mpf(gP1.b)))
    supA = max(supA, abs(mp.mpf(ga.a)), abs(mp.mpf(ga.b)))
xi3p = I(supP) + I(supP1) + I(supA) / Sm
CE3p = lam0 * xi0 * hp ** 2 / 2 + 2 * hp * eta0 * xi0 + lam0 * hp * xi0 * eta0 + hp ** 2 * w0 / 2
CE4p = 2 * hp ** 4 * (xi3p / 24 + lam0 * M4B / 48)
A1p = 6 * (Cstar * CE2 ** 2 * lam0 * eta0 + CE4p)
E1p = (2 * hp * lam0 ** 3 * CE2 ** 2 * eta0 + hp * Fp * CE3p + 2 * lam0 * Fp * CE2 * eta0) / (Fm ** 2 * rm)
A2p = Fp ** 2 * (k3 * PI * CE2 * lam0 / (2 * Fm) + (1 + k3 * dmax) * E1p)
A3p = (A2p + Qp * A1p) / (Qm + Fm)
A4p = (3 * Fp ** 2 * PI / 2 * CE2 * lam0 + Fp ** 2 * A3p) / Qm
CAp = CS * A4p
print("\n== fourth-pass constants used by E.6 ==")
chk("w_0", w0, '2.6058')
print(f"   sup|d_P g| <= {float(supP):.6f} (paper 4.2245), sup|d_P1 g| <= {float(supP1):.6f} (1.5011), "
      f"sup|d_alpha g| <= {float(supA):.6f} (9.2884)")
chk("xi_3'", xi3p, '15.9295')
chk("C_E3'", CE3p, '1.6348')
chk("C_E4'", CE4p, '1.7023')
chk("C_A' = C''_A (prop:A3)", CAp, '100.75')
chk("Gamma_3 = 2.58e-4 <= c0'/C_A'", I('0.026') / CAp, '2.58e-4', 'lb')
chk("c0'/C''_A >= 2.5806e-4 (constructor)", I('0.026') / I('100.75'), '2.5806e-4', 'lb')

# (ii) prop:Cprime with c0' = 0.026
c0p = I('0.026')
mus = iv.sqrt(I(3)) / 2 - I(1) / 3
b0l = point_fn(mp.asin, mp.mpf('0.4')) / lam0  # beta_0/lambda <= asin(lam0)/lam0
Cw = 2 * hp * (1 + kS) / (rm * Sm ** 2) + 2 / Sm
dbb = (1 + lam0) * c0p * lam0 ** 2 / (rm * Sm)
Caw = (Cw + 2 * b0l * (1 + lam0) / (rm * Sm)) / (1 - dbb)
n12 = Cl / 2 + (b0l + Ca * c0p * lam0) / iv.sqrt(1 - dbb)
sa = iv.sqrt((PI ** 2 / 3 - 3) / 128)
sb = iv.sqrt(I(1) / 8 + 4 * sa ** 2)
Th_hi = (n12 * lam0 ** 2 + Ca * lam0) / mus
Th_lo = PI ** 2 / 16 * n12 + 2 * PI ** 2 * sb * Ca + PI ** 2 * sb * Ca * Caw * c0p * lam0 ** 2 + PI ** 2 * sa * Caw
chk("beta_0/lambda <= 1.0288", b0l, '1.0288')
chk("C_w", Cw, '5.7796')
chk("C_alpha_omega", Caw, '9.0345')
chk("n_12", n12, '2.6797')
chk("Theta_low", Th_lo, '17.221')
chk("Theta_high", Th_hi, '1.9598')
chk("c0'(Theta_low+Theta_high) <= 0.4987", c0p * (Th_lo + Th_hi), '0.4987')


# (iii) lem:normalise C_3(0.01) with s = 2.284
def CM_bound(M, eta_s, s_s):
    eta = I(eta_s)
    s = I(s_s)
    nu = 3 * eta
    W0 = (icosh(2 * nu) - 1) + isinh(2 * nu)
    Ws = (icosh(2 * nu) - 1) + isinh(2 * nu) * icosh(s)
    assert Ws.b < 1
    Ma = Ws / (1 + iv.sqrt(1 - Ws))
    Mt = Ws / (1 - Ws)
    Ma0 = W0 / (1 + iv.sqrt(1 - W0))
    Mt0 = W0 / (1 - W0)
    alpha = [1 + Ma0] + [iv.factorial(j) * Ma / (s / 2) ** j for j in range(1, M + 1)]
    x = [None, 1 + Mt0] + [iv.factorial(j) * Mt / (s / 2) ** j for j in range(1, M + 1)]  # x[j+1]

    B = {}

    def bell(n, k):
        if (n, k) in B:
            return B[(n, k)]
        if n == 0 and k == 0:
            v = I(1)
        elif n == 0 or k == 0:
            v = I(0)
        else:
            v = I(0)
            for i in range(1, n - k + 2):
                v += math.comb(n - 1, i - 1) * x[i] * bell(n - i, k - 1)
        B[(n, k)] = v
        return v

    betaM = imax(*[sum((bell(n, k) for n in range(k, M + 1)), I(0)) for k in range(0, M + 1)])
    LM = imax(*[sum((math.comb(n, k) * alpha[n - k] for n in range(k, M + 1)), I(0)) for k in range(0, M + 1)])
    AM = Ma0 + sum(alpha[1:M + 1], I(0))
    m0 = Ma0 + (1 + Ma0) * eta
    return (AM + LM * betaM * eta + m0) / (1 - m0) / eta


C3 = CM_bound(3, '0.01', '2.284')
C4 = CM_bound(4, '0.01', '2.65')
chk("C_3(0.01), s = 2.284", C3, '122.24')
chk("C_4(0.01), s = 2.65 (paper 357.5728)", C4, '357.6')
# a quick scan in s to see the best value of C_3(0.01)
best = min((hi(CM_bound(3, '0.01', str(sv))), sv) for sv in [2.0, 2.1, 2.2, 2.25, 2.284, 2.3, 2.35, 2.4, 2.5])
print(f"   best C_3(0.01) on an s-grid: {best[0]:.6f} at s = {best[1]}")

# ---------------------------------------------------------------- Theorem E.6
kap = I('0.091')
lam1 = E4['lam1']
CL = E4['CL']
Blt = 3 * (lam1 ** 2 + 4 * (kap + lam1) ** 2)
Bgt = 1 + (PI * lam1 / (2 * kap)) ** 2
KS = K1 + lam1 * K3 + K2
G3 = I('2.58e-4')
ent = [eta0, G3 * lam1, c0p / (2 * A0), 1 / (4 * (4 * Agt * Bgt * CL * KS + Aq * lam1))]
print("\n== Theorem E.6 ==")
chk("B_<", Blt, '0.112279')
chk("B_>", Bgt, '1.009639')
chk("K_Sigma", KS, '7.91898')
chk("A_< B_< <= 1/4", Alt * Blt, '0.24926')
chk("Gamma_3 lambda_1 >= 1.4673e-6", ent[1], '1.4673e-6', 'lb')
chk("c0'/(2A_0) >= 7.2426e-5", ent[2], '7.2426e-5', 'lb')
chk("1/(4[4A_>B_>C_L K_S + A_q lam1]) >= 2.29935e-7", ent[3], '2.29935e-7', 'lb')
gu = I('2.29e-7')
chk("gamma_u = 2.29e-7 <= every entry", imin(*ent), '2.29e-7', 'lb')
# the absorption inequality itself with gamma_u = 2.29e-7
chk("A_<B_< + (4A_>B_>C_LK_S + A_q lam1) gamma_u <= 1/2", Alt * Blt + (4 * Agt * Bgt * CL * KS + Aq * lam1) * gu, '0.5')
chk("2 A_0 gamma_u <= c0'", 2 * A0 * gu, '0.026')
# part (b)
gpu = I('1.87e-9')
for C3v, lab in [(I('122.24'), 'C_3 = 122.24'), (C3, 'C_3 enclosed')]:
    Gp = C3v * gpu
    chk(f"Gamma' = C_3 gamma'_u ({lab}) <= 2.2859e-7", Gp, '2.2859e-7')
    chk(f"Gamma' <= gamma_u ({lab})", Gp, '2.29e-7')
    chk(f"lambda bound pi((1+G')/(1-G'))^2/9 ({lab}) <= 0.349066", PI * ((1 + Gp) / (1 - Gp)) ** 2 / 9, '0.349066')
# largest admissible gamma'_u with C_3 = 122.24
print(f"   largest gamma'_u with C_3 = 122.24 and gamma_u = 2.29e-7: {2.29e-7/122.24:.6g}")
print(f"   largest gamma'_u with C_3 = 122.24 and gamma_u = min entry: {lo(imin(*ent))/122.24:.6g}")

print("\nSUMMARY:", sum(1 for _, ok in checks if ok), "OK,", sum(1 for _, ok in checks if not ok), "FAIL")
for n, ok in checks:
    if not ok:
        print("   FAIL:", n)
