"""Interval enclosures (mpmath.iv, 40 digits) of the constants of blind reconstruction E.
Part A: R2 constants (lambda0 = 2/5, eta0 = 1/100)."""
from mpmath import iv, mp
iv.dps = 40

def up(x):   # upper endpoint as float string
    return "%.6f" % float(x.b)

eta0 = iv.mpf(1) / 100
lam0 = iv.mpf(2) / 5
hp = 1 + eta0
u0 = lam0 * hp
Cp = u0 + eta0
Sm = iv.sqrt(1 - Cp ** 2)
rm = 1 - eta0
c1 = Cp + lam0

print("Part A (R2): C+ =", up(Cp), " S- >= %.6f" % float(Sm.a), " c1 =", up(c1))
dmax = eta0 / (rm * Sm)
p = (1 + dmax) ** 2
r = (2 + dmax) / (rm * Sm)
w = Cp * eta0 / (rm * Sm ** 3)
w2 = eta0 / (rm * Sm ** 3)
K1 = 1 / Sm
K2c = [p / 2, p + r, (r * c1 + c1 / Sm + w) / 2, 1 / Sm + w * c1]
K2 = max(K2c, key=lambda z: float(z.b))
K3 = (1 + lam0 ** 2 * (2 + eta0) / 2) / Sm
K4c = [Cp + Cp / Sm + w2 * c1, (1 + c1 * Cp / Sm + w2 + 2 * (1 + c1 * Cp / Sm)) / 2, 2 * (Cp + Cp / Sm)]
K4 = max(K4c, key=lambda z: float(z.b))
K2p = K2 + lam0 * K4
CN = max([K1, K2p, K3], key=lambda z: float(z.b))
print("  delta_max <=", up(dmax), " p <=", up(p), " r <=", up(r), " w <=", up(w), " w2 <=", up(w2))
print("  K2 candidates:", [up(z) for z in K2c])
print("  K4 candidates:", [up(z) for z in K4c])
print("  K1 <=", up(K1), " K2 <=", up(K2), " K3 <=", up(K3), " K4 <=", up(K4))
print("  K2' = K2 + lam0 K4 <=", up(K2p), " ; C_N = max(K1, K2', K3) <=", up(CN))
print("  (claimed: K1 3.7252, K2 4.1626, K3 5.5059, C_N 5.9276)")
print("  d1d3/lam coefficient if K3 d1d3 is folded in: K1 + lam0 K3 <=", up(K1 + lam0 * K3))

# ---------------- Part B: R4 (two-scale step) ----------------
# paper's constants (Table tab:constants, lambda0 = 2/5), used as given (rounded-up / rounded-down values)
CS = iv.mpf('7.8273'); Qm = iv.mpf('0.90474'); Qp = iv.mpf('1.10523'); Fm = iv.mpf('0.9801')
Fp = iv.mpf('1.02015'); kap3 = iv.mpf('4.0229'); Cst = iv.mpf('0.6069'); CE2 = iv.mpf('1.2662')
xi0 = iv.mpf('1.3392'); M4B = iv.mpf('18.503'); Rx = iv.mpf('1.01005'); dmaxF = iv.mpf('0.0033')
pi = iv.pi
print("\nPart B (R4):")
# chain of prop:A3 written as d2 <= al0 lam^2 d3 + al3 ||lam^2 E''|| + al4 osc(E - Psi2)
pre = CS / Qm * Fp ** 2 / (Qm + Fm)
al3 = pre * Fp ** 2 * (1 + kap3 * dmaxF) * hp * Fp / (Fm ** 2 * rm)
al4 = pre * 6 * Qp
al0 = CS / Qm * (3 * Fp ** 2 * pi / 2 * CE2) + pre * (Fp ** 2 * (kap3 * pi / 2 * CE2 / Fm
      + (1 + kap3 * dmaxF) * (2 * hp * lam0 ** 2 * CE2 ** 2 * eta0 + 2 * Fp * CE2 * eta0) / (Fm ** 2 * rm))
      + 6 * Qp * Cst * CE2 ** 2 * eta0)
print("  alpha0 <=", up(al0), " alpha3 <=", up(al3), " alpha4 <=", up(al4))
b1 = 2 / (rm * Sm)
kbar = 1 / (rm ** 3 * Sm ** 4)
wbar = Rx ** 2 / (rm ** 3 * Sm ** 4)
c_om = 2 * Rx * Cp / (rm ** 3 * Sm ** 5) + Rx ** 2 * (3 * eta0 / (rm ** 5 * Sm ** 5) + 4 * Cp / (rm ** 4 * Sm ** 6))
c_nu = (Cp / (rm ** 2 * Sm ** 4) + eta0 / (rm ** 3 * Sm ** 4) + 3 * Cp / (rm ** 2 * Sm ** 5)
        + 6 * eta0 * Cp / (rm ** 3 * Sm ** 5) + 3 * eta0 / (rm ** 3 * Sm ** 5)
        + 6 * eta0 ** 2 * Cp / (rm ** 4 * Sm ** 6) + 15 * eta0 * Cp ** 2 / (rm ** 3 * Sm ** 7))
e3l = hp ** 3 * wbar * b1 / 12
e3g = hp ** 2 * wbar / 2
e30 = xi0 * hp ** 2 / 2 + xi0 * hp * eta0 + hp ** 3 * (c_om + c_nu) / 6
e3q = 2 * xi0 * hp
c_ka = 3 * eta0 / (rm ** 5 * Sm ** 5) + 4 * Cp / (rm ** 4 * Sm ** 6)
k1m = 1 / Sm ** 5 + 5 * Cp ** 2 / Sm ** 7
k3m = 15 / Sm ** 7 + 210 * Cp ** 2 / Sm ** 9 + 315 * Cp ** 4 / Sm ** 11
c40 = (2 * c_ka + 6 * k1m * (2 + eta0) / rm ** 3 + 6 * Cp * b1 / (Sm ** 5 * rm ** 3) + 6 * k1m / rm
       + 3 * k3m * eta0)
e4l = hp ** 5 * kbar * b1 / 120
e4g = hp ** 4 * kbar / 12
e40 = hp ** 5 * c40 / 120 + M4B * hp ** 4 / 24
e4q = hp ** 4 * k3m * eta0 / 8
print("  b1 <=", up(b1), " kbar <=", up(kbar), " wbar <=", up(wbar), " c_omega <=", up(c_om), " c_nu <=", up(c_nu))
print("  c_kappa <=", up(c_ka), " k'max <=", up(k1m), " k'''max <=", up(k3m), " c40 <=", up(c40))
print("  (E3'') e3< <=", up(e3l), " e3> <=", up(e3g), " e30 <=", up(e30), " e3q <=", up(e3q))
print("  (E4'') e4< <=", up(e4l), " e4> <=", up(e4g), " e40 <=", up(e40), " e4q <=", up(e4q))
Al = al3 * e3l + al4 * e4l
Ag = al3 * e3g + al4 * e4g
A0 = al0 + al3 * e30 + al4 * e40
Aq = al3 * e3q + al4 * e4q
print("  A_< <=", up(Al), " A_> <=", up(Ag), " A_0 <=", up(A0), " A_q <=", up(Aq))
print("  (claimed: A_< 2.2200, A_> 7.5917, A_0 179.50, A_q 14.761)")

# ---------------- Part C: R5 (gamma_u, gamma_u') ----------------
print("\nPart C (R5):")
c0p = iv.mpf('0.026'); CAp = iv.mpf('100.75'); Gam3 = iv.mpf('2.58e-4'); C3 = iv.mpf('122.24')
def gamma_u(kap, CL, Al, Ag, A0, Aq, lamKtot):
    l1 = iv.sin(kap / 16)
    th_lt = 3 * Al * (l1 ** 2 + (2 * kap + l1) ** 2)
    coef = 4 * Ag * CL * (1 + (pi * l1 / (2 * kap)) ** 2) * lamKtot(l1) + Aq * l1 + A0 / c0p
    g_small = (1 - th_lt) / coef
    g_large = Gam3 * l1
    return th_lt, g_small, g_large
kap = iv.mpf('0.091'); CLc = iv.mpf('4478.3')
print("  case lam >= sin(kap/16): needs C_A' Gamma3 <= c0':", up(CAp * Gam3), "<= 0.026")
mine_K = lambda l1: K1 + K2 + l1 * (K3 + K4)
clm_K = lambda l1: iv.mpf('3.7252') + iv.mpf('4.1626') + l1 * iv.mpf('5.5059')
for name, consts in [("my R2 + my R4 + claimed C_L(0.091)", (Al, Ag, A0, Aq, mine_K)),
                     ("claimed R2 + claimed R4 + claimed C_L(0.091)",
                      (iv.mpf('2.22'), iv.mpf('7.5917'), iv.mpf('179.50'), iv.mpf('14.761'), clm_K))]:
    th, gs, gl = gamma_u(kap, CLc, *consts)
    g = min(float(gs.a), float(gl.a))
    print("  %s: theta_< <= %s, gamma_small >= %.4e, Gamma3 sin(kap/16) >= %.4e -> gamma_u = %.4e, gamma_u' = gamma_u/C3 = %.4e"
          % (name, up(th), float(gs.a), float(gl.a), g, g / float(C3.b)))
print("  (claimed: gamma_u = 2.29e-7, gamma_u' = 1.87e-9)")
