"""Constants for constructor_B.md (perturbation of the glued pair of Theorem D of the paper).

Single-threaded; exact rational arithmetic where possible, otherwise 40-digit mpmath.
Every number quoted in constructor_B.md, sections 2-7, is printed here.
"""
from fractions import Fraction as Fr
import mpmath as mp

mp.mp.dps = 40


def M(x):
    if isinstance(x, Fr):
        return mp.mpf(x.numerator) / x.denominator
    return mp.mpf(x)


c0 = Fr(1, 3**6)
rho = c0 / 8
kappa = Fr(1, 100)
alpha = mp.log(2) / mp.log(3)
pi = mp.pi


def eps(N): return c0**2 * Fr(1, 9**N) / 16
def lam(N): return Fr(1, 8**N)
def ell(N): return (c0 / 4) * Fr(1, 24**N)
def uN(N): return eps(N) / 16
def aN(N): return kappa * N**2 * Fr(1, 8**N)
def bN(N): return M(kappa) * mp.mpf(2) ** (-mp.mpf(N) / 2)


def Xi_over_8N(N):
    """Xi_N = (4/pi)(a_N/l_N + b_N 8^N + 4 kappa 2^N), divided by 8^N."""
    t1 = M(aN(N) / ell(N)) / mp.mpf(8) ** N
    t2 = bN(N)
    t3 = 4 * M(kappa) * mp.mpf(2) ** N / mp.mpf(8) ** N
    return 4 / pi * (t1 + t2 + t3)


def p(*a):
    print(" ".join(str(x) for x in a))


p("=== Section 2: geometry (exact rationals, N=1..60) ===")
ok = True
for N in range(1, 61):
    gap = Fr(1, 2**N) / 8 - Fr(25, 128) * Fr(1, 8**N)          # left end B_N - right end B_{N+1}
    ok &= gap >= Fr(39, 512) * Fr(1, 2**N)
    ok &= Fr(1, 8**N) <= Fr(1, 2 ** (N + 2))                      # A_N inside B_N
    ok &= 2 * ell(N) < 2 * c0 * lam(N) * Fr(1, 3**N)              # dips disjoint
    ok &= lam(N) * eps(N) <= ell(N) / 2                           # T_N(J_z) deep inside its dip
    ok &= ell(N) <= lam(N) / 16                                   # dip inside L_N
    ok &= uN(N) <= aN(N) and M(aN(N)) <= bN(N) and bN(N) <= M(kappa)
    ok &= 32 * eps(N) <= rho * Fr(1, 3**N) / 4                    # 8 lam eps <= (rho lam |G_z|/2)/2
ok &= rho / 3 < Fr(1, 16)
p("all geometric inequalities hold:", ok)

p("\n=== Section 3: integrability of U^{-1} ===")
S_dips = sum(M((2**N - 1) * 2 * ell(N) / uN(N)) for N in range(1, 400))
S_A = sum(M(Fr(25, 8) * Fr(1, 8**N) / aN(N)) for N in range(1, 20000))
S_B = sum(((mp.mpf(9) / 8) * mp.mpf(8) ** (-N) + mp.mpf(2) ** (-N - 1)) / bN(N) for N in range(1, 400))
p("sum_N (2^N-1) 2 l_N/u_N =", mp.nstr(S_dips, 8), "<= 384/c0 =", mp.nstr(M(384 / c0), 8))
p("sum_N |A_N|/a_N         =", mp.nstr(S_A, 8), "<= (25/8)(pi^2/6)/kappa =", mp.nstr(mp.mpf(25) / 8 * pi**2 / 6 / M(kappa), 8))
p("sum_N |B_N|/b_N         =", mp.nstr(S_B, 8))
total = M(384 / c0) + mp.mpf(25) / 8 * pi**2 / 6 / M(kappa) + S_B + pi / M(kappa)
p("int_R U^{-1} dt/(1+t^2) <=", mp.nstr(total, 8), "; int_T u^{-1} dm <=", mp.nstr(total / pi, 8))

p("\n=== Section 4: cross pairs ===")
CV = 2 * (16 / M(c0) ** 2) ** (1 - alpha)
p("C_V = 2(16/c0^2)^(1-alpha) =", mp.nstr(CV, 8), "; 9^(1-alpha) =", mp.nstr(mp.mpf(9) ** (1 - alpha), 12))
loc_uv = max(CV * M(aN(m)) * (mp.mpf(9) / 4) ** m for m in range(1, 300))
far_uv = sum(2 * bN(m) + 8 * M(kappa) * mp.mpf(4) ** (-m) for m in range(1, 400))
Buv2 = 2 * loc_uv + 2 / pi**2 * far_uv
p("max_M C_V (9/4)^M a_M =", mp.nstr(loc_uv, 8), "; sum_M (2b_M + 8 kappa 4^-M) =", mp.nstr(far_uv, 8))
p("B_uv^2 <= 2 max + (2/pi^2) sum =", mp.nstr(Buv2, 8))
S1 = sum(M(lam(N) * aN(N) / ell(N)) for N in range(1, 3000))
p("sum_N 8^-N a_N/l_N =", mp.nstr(S1, 10), " closed form (4 kappa/c0)(264/125) =", mp.nstr(M(4 * kappa / c0 * Fr(264, 125)), 10))
far_wu = sum(mp.mpf(9) / 5 * (4 * M(lam(N) * aN(N) / ell(N)) + 2 * bN(N) + 8 * M(kappa) * mp.mpf(4) ** (-N)) for N in range(1, 3000))
dip_wu = sum(M(uN(N) * (2**N - 1) * 2 * ell(N)) for N in range(1, 400))
Bwu2 = mp.mpf(1) / 16 + mp.mpf(2304) / (35 * pi**2) * dip_wu + far_wu / pi**2
p("sum_N (9/5)(4 8^-N a_N/l_N + 2 b_N + 8 kappa 4^-N) =", mp.nstr(far_wu, 8), "; sum_N u_N|D_N| =", mp.nstr(dip_wu, 4))
p("B_wu^2 <= 1/16 + (2304/(35 pi^2)) sum u_N|D_N| + (1/pi^2) sum(...) =", mp.nstr(Bwu2, 8))
p("B_uu^2 <= kappa^2 =", mp.nstr(M(kappa) ** 2, 4))
p("B_uv^2 + B_wu^2 + B_uu^2 <=", mp.nstr(Buv2 + Bwu2 + M(kappa) ** 2, 8))

p("\n=== Section 5: cone condition Xi_N <= 8^N/25 ===")
N0 = None
for N in range(1, 41):
    r = Xi_over_8N(N)
    if r <= mp.mpf(1) / 25 and N0 is None:
        N0 = N
    if N <= 16 or N % 8 == 0:
        p(f"N={N:2d}: Xi_N/8^N = {mp.nstr(r, 6)}")
p("first N with Xi_N <= 8^N/25:", N0)
p("Xi_N/8^N decreasing for 3<=N<=400:", all(Xi_over_8N(N + 1) <= Xi_over_8N(N) for N in range(3, 400)))
d1 = 2 * pi * M(rho) ** 2 / 225
d2 = pi * M(c0) ** 2 * M(rho) / 384 * mp.mpf(6) ** (-13)
d3 = d1 / 6 + d2 / 3
th_a = (1 - d1) / (1 + d3)
th_b = 1 - 25 * pi / 192
Vfac = 2 + 25 * pi / (512 * mp.sqrt(2)) + pi / 16
th_d = 2 / Vfac
theta = th_a * th_b * th_d
p("delta_1 = 2 pi rho^2/225 =", mp.nstr(d1, 6), "; delta_2(N>=13) <=", mp.nstr(d2, 6))
p("theta_a =", mp.nstr(th_a, 12), "; theta_b = 1-25pi/192 =", mp.nstr(th_b, 8),
  "; 2+25pi/(512 sqrt2)+pi/16 =", mp.nstr(Vfac, 8), "; theta_d =", mp.nstr(th_d, 8))
p("theta = theta_a theta_b theta_d =", mp.nstr(theta, 8), "(> 1/2:", theta > 0.5, ")")
c4 = mp.mpf(128) / (15625 * pi**2)
cstar = pi * c4 * M(rho) / (27 * mp.sqrt(2))
p("c_star =", mp.nstr(cstar, 6), "; theta c_star =", mp.nstr(theta * cstar, 6))

p("\n=== Section 6: (8.2), (8.3), (8.5), (8.6) at z_N = Phi(T_N(1/2+i)), N >= 13 ===")
Wmax = 9 / (5 * pi) + M(kappa) + mp.mpf(1152) / (35 * pi) * mp.mpf(8) ** (-13)
Vmax = 1 / pi + M(kappa) + mp.mpf(128) / (7 * pi) * mp.mpf(8) ** (-13)
p("tilde W(zeta_0) <=", mp.nstr(Wmax, 8), "; tilde V(zeta_0) <=", mp.nstr(Vmax, 8))
X_hi = 4 * (M(rho) / 3) / (1 - M(rho) / 3) ** 2
coef = 4 / ((mp.mpf(1) / 2 + M(rho) / 3) ** 2 + 1)
p("X >= coef*eta/lambda with coef =", mp.nstr(coef, 8), "; X <=", mp.nstr(X_hi, 6),
  "; (coef/2)/(1+X_hi) =", mp.nstr(coef / 2 / (1 + X_hi), 8), ">= 3/2:", coef / 2 / (1 + X_hi) >= 1.5)
sec = pi / 4 + mp.mpf(1) / 2
c82 = mp.mpf(1) / 25 * th_b**2 * (mp.mpf(96) / 625) ** 2 * sec * M(rho) ** 2 / pi**3
c83 = mp.mpf(3) / 25 * (1 - d1) ** 2 * sec * mp.log(3) / pi**3
cd = (1 - d1) * th_b * 24 / (625 * pi**2)
Xmin = 4 * (mp.sqrt(3) / 2) * (mp.sqrt(3) / 2 - mp.mpf(1) / 20) * 400
cK_over_cd = mp.log(1 + Xmin) / 2 * pi / (400 * mp.mpf('1.05') ** 2)
cK = cK_over_cd * cd
Cup = (mp.mpf(14) / 13) ** 2 * 8 / (2 - alpha) * (7 * M(c0) / 24) ** (alpha - 2)
c86 = pi**2 / 576 * cK * cd * M(rho) ** 2 / (1 + d3)
c85 = pi**2 * mp.log(3) * cK * cd / (Vfac * Cup)
p("c_d =", mp.nstr(cd, 6), "; X_min =", mp.nstr(Xmin, 6), "; c_K/c_d =", mp.nstr(cK_over_cd, 6), "; c_K =", mp.nstr(cK, 6))
p("C_up = (14/13)^2 (8/(2-alpha)) (7c0/24)^(alpha-2) =", mp.nstr(Cup, 8))
p("numerators >= c N: c_82 =", mp.nstr(c82, 6), " c_83 =", mp.nstr(c83, 6), " c_85 =", mp.nstr(c85, 6), " c_86 =", mp.nstr(c86, 6))
p("ratios >= c' N: (8.2)", mp.nstr(c82 / Vmax, 6), "; (8.3)", mp.nstr(c83 / Wmax, 6),
  "; (8.5)", mp.nstr(c85 / Wmax, 6), "; (8.6)", mp.nstr(c86 / Vmax, 6))

p("\n=== Section 7.1: S3 verbatim ===")
for N in (1, 5, 10, 20, 40, 80):
    val = (mp.log(2) / (2 * pi)) ** 2 * 8 / M(c0) ** 2 * N**2 * (mp.mpf(9) / 8) ** N
    p(f"N={N}: lower bound for ||H||^2 of the S3 pair: {mp.nstr(val, 6)}")
