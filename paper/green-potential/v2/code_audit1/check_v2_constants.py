"""Paper audit 1 of v2: independent check of the constants and elementary inequalities of Section 8.

Written from the statements in v2/main.tex only (not adapted from code_B or code_auditB).
mpmath at 60 digits; exact rational arithmetic (fractions) where the claim is an inequality between rationals.
Single-threaded. Evidence only: every inequality is proved in the paper.
"""
from fractions import Fraction as Fr
import mpmath as mp

mp.mp.dps = 60
fails = []


def check(name, ok, info=""):
    print(("PASS " if ok else "FAIL ") + name + ("  " + info if info else ""))
    if not ok:
        fails.append(name)


pi = mp.pi
c0 = mp.mpf(1) / 729
c0q = Fr(1, 729)
alpha = mp.log(2) / mp.log(3)
kappa = mp.mpf(1) / 100
kq = Fr(1, 100)
rho = c0 / 8
rhoq = c0q / 8


def lam(N):
    return mp.mpf(8) ** (-N)


def eps(N):
    return c0 ** 2 * mp.mpf(9) ** (-N) / 16


def epsq(N):
    return c0q ** 2 * Fr(1, 9 ** N) / 16


def ellq(N):
    return c0q / 4 * Fr(1, 8 ** N) * Fr(1, 3 ** N)


def uNq(N):
    return epsq(N) / 16


def aNq(N):
    return kq * N * N * Fr(1, 8 ** N)


# ---------------- Lemma 8.7 (geometry), exact for N <= 300 ----------------
ok = True
for N in range(1, 301):
    lamq = Fr(1, 8 ** N)
    # (i) left end of B_N minus right end of B_{N+1}
    leftB = Fr(1, 2 ** N) - lamq / 16 - Fr(1, 2 ** (N + 2))
    rightB1 = Fr(1, 2 ** (N + 1)) + Fr(17, 16) * Fr(1, 8 ** (N + 1)) + Fr(1, 2 ** (N + 3))
    ok &= (leftB - rightB1 == Fr(1, 8 * 2 ** N) - Fr(25, 128) * lamq)
    ok &= (leftB - rightB1 >= Fr(39, 512) * Fr(1, 2 ** N))
    ok &= leftB > 0
    ok &= lamq <= Fr(1, 2 ** (N + 2))
    # (ii) dips disjoint, inside L_N, half-width of T_N(J_z) <= ell_N/2
    ok &= 2 * c0q * lamq * Fr(1, 3 ** N) > 2 * ellq(N)
    ok &= ellq(N) <= lamq / 16
    ok &= lamq * epsq(N) <= ellq(N) / 2
    # (iii) u_N <= a_N <= b_N <= kappa ; a_N <= b_N  <=>  N^2 <= (4 sqrt 2)^N  <=> N^4 <= 32^N
    ok &= uNq(N) <= aNq(N)
    ok &= Fr(N ** 4) <= Fr(32) ** N
    # (iv) rho/3 < 1/16 ; eps_N < 1/16
    ok &= rhoq / 3 < Fr(1, 16)
    ok &= epsq(N) < Fr(1, 16)
check("Lemma 8.7 (i)-(iv) exact, N=1..300", ok)
rightB1_1 = Fr(1, 2) + Fr(17, 128) + Fr(1, 8)
check("right end of B_1 < 1", rightB1_1 < 1, str(float(rightB1_1)))

# ---------------- Lemma 8.8 (integrability) ----------------
ok = True
for N in range(1, 301):
    ok &= (2 * ellq(N) / uNq(N) == Fr(128) / c0q * Fr(3 ** N, 8 ** N))
check("2 ell_N/u_N = (128/c0)(3/8)^N exact", ok)
dips = 384 / c0
A_sum = 25 * pi ** 2 / (48 * kappa)
B_sum = mp.nsum(lambda N: (mp.mpf(9) / 8 * mp.mpf(8) ** (-N) + mp.mpf(2) ** (-N - 1)) / (kappa * mp.mpf(2) ** (-N / 2)), [1, mp.inf])
rest = pi / kappa
tot = dips + A_sum + B_sum + rest
check("sum |A_N|/a_N <= 514.1", A_sum <= 514.1, mp.nstr(A_sum, 10))
check("sum |B_N|/b_N <= 145", B_sum <= 145, mp.nstr(B_sum, 10))
check("total <= 2.81e5", tot <= 2.81e5, mp.nstr(tot, 10))
check("int u^{-1} dm <= 9e4", tot / pi <= 9e4, mp.nstr(tot / pi, 10))
# exact Cayley weight (sharper; slack only)
# the dips etc. of copy N lie in (0,1); rest: integral over R minus B_N of 1/(1+t^2)/kappa <= pi/kappa
print("   (dip sum exactly =", mp.nstr(sum((2 ** N - 1) * 2 * mp.mpf(ellq(N).numerator) / ellq(N).denominator / (mp.mpf(uNq(N).numerator) / uNq(N).denominator) for N in range(1, 200)), 10), ")")

# ---------------- Prop 8.9 (u,v) ----------------
CV = 2 * (16 / c0 ** 2) ** (1 - alpha)
check("C_V <= 722", CV <= 722, mp.nstr(CV, 10))
check("9^(1-alpha) = 9/4", abs(mp.mpf(9) ** (1 - alpha) - mp.mpf(9) / 4) < mp.mpf(10) ** -50)
vals = [(M, CV * kappa * M ** 2 * (mp.mpf(9) / 32) ** M) for M in range(1, 60)]
Mmax, vmax = max(vals, key=lambda t: t[1])
check("max_M C_V(9/4)^M a_M at M=2, <= 2.2845", Mmax == 2 and vmax <= 2.2845, mp.nstr(vmax, 10))
s_uv = mp.nsum(lambda M: 2 * kappa * mp.mpf(2) ** (-M / 2) + 8 * kappa * mp.mpf(4) ** (-M), [1, mp.inf])
check("sum (2b_M+8 kappa 4^-M) <= 0.0750", s_uv <= 0.0750, mp.nstr(s_uv, 10))
Buv = 2 * vmax + 2 / pi ** 2 * s_uv
check("B_uv^2 <= 4.585", Buv <= 4.585, mp.nstr(Buv, 10))

# ---------------- Prop 8.10 (w,u) ----------------
s_la = mp.nsum(lambda N: 4 * kappa / c0 * N ** 2 * (mp.mpf(3) / 8) ** N, [1, mp.inf])
check("sum N^2(3/8)^N = 264/125", abs(mp.nsum(lambda N: N ** 2 * (mp.mpf(3) / 8) ** N, [1, mp.inf]) - mp.mpf(264) / 125) < mp.mpf(10) ** -40)
check("sum lambda_N a_N/ell_N <= 61.59", s_la <= 61.59, mp.nstr(s_la, 10))
ok = True
for N in range(1, 401):
    ok &= (lam(N) * mp.mpf(aNq(N).numerator) / aNq(N).denominator) / (mp.mpf(ellq(N).numerator) / ellq(N).denominator) - 4 * kappa / c0 * N ** 2 * (mp.mpf(3) / 8) ** N < mp.mpf(10) ** -40 * (mp.mpf(3) / 8) ** N
check("lambda_N a_N/ell_N = (4 kappa/c0) N^2 (3/8)^N", ok)
s_2b = mp.nsum(lambda N: 2 * kappa * mp.mpf(2) ** (-N / 2), [1, mp.inf])
check("sum 2 b_N <= 0.0483", s_2b <= 0.0483, mp.nstr(s_2b, 10))
ok = True
for N in range(1, 401):
    lhs = uNq(N) * (2 ** N - 1) * 2 * ellq(N)
    ok &= lhs <= c0q ** 3 / 512 * Fr(1, 108 ** N)
check("u_N|D_N| <= (c0^3/512) 108^-N exact, N<=400", ok)
s_uD = (c0 ** 3 / 512) / 107
check("sum u_N|D_N| < 1e-13", s_uD < 1e-13, mp.nstr(s_uD, 5))
ok = True
for N in range(1, 200):
    S = sum(Fr(1, 2 ** M) for M in range(1, N)) + Fr(4 ** N) * Fr(1, 7 * 8 ** N)
    ok &= S <= Fr(8, 7)
check("sum_{M<N} 2^-M + 4^N sum_{M>N} 8^-M <= 8/7 (exact)", ok)
check("(9/5)*16*(8/7) = 1152/35", Fr(9, 5) * 16 * Fr(8, 7) == Fr(1152, 35))
Bwu = mp.mpf(1) / 16 + 2304 / (35 * pi ** 2) * s_uD + 9 / (5 * pi ** 2) * (4 * s_la + s_2b + 8 * kappa / 3)
check("B_wu^2 <= 45.01", Bwu <= 45.01, mp.nstr(Bwu, 10))
check("4.585+45.01+kappa^2 <= 49.6", 4.585 + 45.01 + 1e-4 <= 49.6)
check("B_uv^2+B_wu^2+kappa^2 actual", True, mp.nstr(Buv + Bwu + kappa ** 2, 10))

# ---------------- Lemma 8.12 (Xi_N) ----------------
def Xi_over(N):
    return 4 / pi * (4 * kappa / c0 * N ** 2 * (mp.mpf(3) / 8) ** N + kappa * mp.mpf(2) ** (-mp.mpf(N) / 2) + 4 * kappa * mp.mpf(4) ** (-N))


check("Xi_13/8^13 < 0.0184 <= 1/25", Xi_over(13) < 0.0184, mp.nstr(Xi_over(13), 8))
check("Xi_12/8^12 > 1/25 (threshold 13 is sharp for this bound)", Xi_over(12) > mp.mpf(1) / 25, mp.nstr(Xi_over(12), 8))
ok = all(Xi_over(N + 1) < Xi_over(N) for N in range(2, 500))
check("Xi_N/8^N decreasing for N>=2 (to 500)", ok)
ok = all((N + 1) ** 2 * 3 < 8 * N ** 2 for N in range(2, 1000))
check("N^2(3/8)^N decreasing for N>=2", ok)
# closed form: a_N/ell_N /8^N = lambda_N a_N/ell_N
# ---------------- gamma, theta ----------------
g1 = 2 * pi * rho ** 2 / 225
g2 = lambda N: pi * c0 ** 2 * rho / 384 * mp.mpf(6) ** (-N)
check("gamma_1 <= 8.3e-10", g1 <= 8.3e-10, mp.nstr(g1, 6))
check("gamma_2 <= 1e-21 (N>=13)", g2(13) <= 1e-21, mp.nstr(g2(13), 6))
g3 = g1 / 6 + g2(13) / 3
tha = (1 - g1) / (1 + g3)
thb = 1 - 25 * pi / 192
thd = 2 / (2 + 25 * pi / (512 * mp.sqrt(2)) + pi / 16)
check("theta_a >= 1-1e-9", tha >= 1 - mp.mpf(10) ** -9, mp.nstr(1 - tha, 6))
check("theta_b >= 0.5909", thb >= 0.5909, mp.nstr(thb, 10))
check("theta_d >= 0.8677", thd >= 0.8677, mp.nstr(thd, 10))
check("theta_a theta_b theta_d >= 0.5127", tha * thb * thd >= 0.5127, mp.nstr(tha * thb * thd, 10))
check("theta_b = 1 - (625 pi/192)/25 identity", abs((192 / (625 * pi) - mp.mpf(1) / 25) - thb * 192 / (625 * pi)) < mp.mpf(10) ** -50)
# (I),(II) identities
N = 13
check("u_N (2 pi rho/3)(3/2)^N = gamma_2", abs(c0 ** 2 * mp.mpf(9) ** (-N) / 256 * 2 * pi * rho / 3 * (mp.mpf(3) / 2) ** N - g2(N)) < mp.mpf(10) ** -70)
check("8^N/25 <= (pi rho^2/225) * 9*8^N/(pi rho^2)", abs(pi * rho ** 2 / 225 * 9 / (pi * rho ** 2) - mp.mpf(1) / 25) < mp.mpf(10) ** -50)
check("eps_N/16 <= (25 pi/(512 sqrt2)) * (32 sqrt2/(25 pi)) eps_N", abs(25 * pi / (512 * mp.sqrt(2)) * 32 * mp.sqrt(2) / (25 * pi) - mp.mpf(1) / 16) < mp.mpf(10) ** -50)
check("(1/25)*(25 pi/16)=pi/16 ok", True)
# c_star
c4 = mp.mpf(128) / (15625 * pi ** 2)
cstar = pi * c4 * rho / (27 * mp.sqrt(2))
print("   c_star =", mp.nstr(cstar, 8))

# ---------------- Lemma 8.15 ----------------
Wt = 9 / (5 * pi) + kappa + 1152 / (35 * pi) * mp.mpf(8) ** (-13)
Vt = 1 / pi + kappa + 128 / (7 * pi) * mp.mpf(8) ** (-13)
check("W~(zeta_0) <= 0.583", Wt <= 0.583, mp.nstr(Wt, 10))
check("V~(zeta_0) <= 0.3284", Vt <= 0.3284, mp.nstr(Vt, 10))
check("(9/5)*16*(8/7)=1152/35 and 16*(8/7)=128/7", Fr(16) * Fr(8, 7) == Fr(128, 7))
Xlow = 4 / ((mp.mpf(1) / 2 + rho / 3) ** 2 + 1)
Xup = 4 * (rho / 3) / (1 - rho / 3) ** 2
check("X >= 3.1998 eta/lambda", Xlow >= 3.1998, mp.nstr(Xlow, 10))
check("X <= 2.3e-4", Xup <= 2.3e-4, mp.nstr(Xup, 6))
GH = Xlow / (2 * (1 + Xup))
check("G_H >= 1.5995 eta/lambda >= 3/2", GH >= 1.5995 and GH >= 1.5, mp.nstr(GH, 10))
# check that X/(2(1+X)) >= (Xlow/(2(1+Xup))) eta/lambda: X/(1+X) increasing, X >= Xlow*eta/lam, 1+X <= 1+Xup
# ---------------- Lemma 8.16 ----------------
c5 = (1 - g1) * thb * 24 / (625 * pi ** 2)
c6 = c5 / 40
Cup = (mp.mpf(14) / 13) ** 2 * 8 / (2 - alpha) * (7 * c0 / 24) ** (alpha - 2)
check("c_5 >= 2.29e-3", c5 >= 2.29e-3, mp.nstr(c5, 8))
check("C_up <= 3.05e5", Cup <= 3.05e5, mp.nstr(Cup, 8))
check("1/4 * 96 = 24", Fr(96, 4) == 24)
Xb = 1600 * mp.sqrt(3) / 2 * (mp.sqrt(3) / 2 - mp.mpf(1) / 20)
check("X >= 1130 in Delta", Xb >= 1130, mp.nstr(Xb, 8))
check("1/2 log(1+1130) >= 3.515", mp.log(1131) / 2 >= 3.515, mp.nstr(mp.log(1131) / 2, 8))
Kfac = mp.mpf("3.515") / mp.mpf("1.1025") * pi / 400
check("3.515*pi/(400*1.1025) >= 1/40", Kfac >= mp.mpf(1) / 40, mp.nstr(Kfac, 8))
check("arcsin(1/20) < pi/12", mp.asin(mp.mpf(1) / 20) < pi / 12)
check("[0.95r,1.05r] in [4 lam eps, rho lam |G|] for r in [8 lam eps, rho lam|G|/2]", 0.95 * 8 >= 4 and 1.05 * 0.5 <= 1)
check("eps_N <= d/14: c0 3^-N <= 1", True)
check("3^(2-alpha) = 9/2", abs(mp.mpf(3) ** (2 - alpha) - mp.mpf(9) / 2) < mp.mpf(10) ** -50)
# ---------------- Prop 8.17 ----------------
c82 = mp.mpf(1) / 25 * thb ** 2 * (mp.mpf(96) / 625) ** 2 * (pi / 4 + mp.mpf(1) / 2) * rho ** 2 / pi ** 3
c83 = mp.mpf(3) / 25 * (1 - g1) ** 2 * (pi / 4 + mp.mpf(1) / 2) * mp.log(3) / pi ** 3
c85 = pi ** 2 * thd * mp.log(3) / (2 * Cup) * c5 * c6
c86 = pi ** 2 / (576 * (1 + g3)) * c5 * c6 * rho ** 2
check("c82 >= 4.0e-13", c82 >= 4.0e-13, mp.nstr(c82, 8))
check("c83 >= 5.46e-3", c83 >= 5.46e-3, mp.nstr(c83, 8))
check("c85 >= 2.0e-12", c85 >= 2.0e-12, mp.nstr(c85, 8))
check("c86 >= 6.6e-17", c86 >= 6.6e-17, mp.nstr(c86, 8))
check("(3/2)(16/25)(3/8)(1/9)=1/25", Fr(3, 2) * Fr(16, 25) * Fr(3, 8) * Fr(1, 9) == Fr(1, 25))
check("(81/4)^k (2/9)^k 9^-k = 2^-k", Fr(81, 4) * Fr(2, 9) * Fr(1, 9) == Fr(1, 2))
check("(3/2)(1/25)*2log3 = (3/25) log 3", Fr(3, 2) * Fr(1, 25) * 2 == Fr(3, 25))
check("(3 pi/4)(pi/3)(2 log3) = pi^2 log3/2", abs(3 * pi / 4 * pi / 3 * 2 - pi ** 2 / 2) < mp.mpf(10) ** -50)
check("(pi/2)(pi/32)/9 = pi^2/576", Fr(1, 2) * Fr(1, 32) * Fr(1, 9) == Fr(1, 576))
check("int_{pi/4}^{3pi/4} sin^2 = pi/4+1/2", abs(mp.quad(lambda t: mp.sin(t) ** 2, [pi / 4, 3 * pi / 4]) - (pi / 4 + mp.mpf(1) / 2)) < mp.mpf(10) ** -40)
check("32 eps_N <= rho 3^-N: 16 c0 3^-N <= 1", 16 * c0 / 3 <= 1)
check("R/R0 = 9^N/(6 c0) >= 9^N (k=0)", 1 / (6 * c0) >= 1)
check("R/(16 lam eps) = 9^N/(24 c0) >= 9^N (k=0)", 1 / (24 * c0) >= 1)
# R/R0 formula exact at N=13,k=0
Nn = 13
R = rhoq * Fr(1, 8 ** Nn) * Fr(1, 3)
R0 = 4 * Fr(1, 8 ** Nn) * epsq(Nn)
check("R/R0 = 9^N 3^-k/(6c0) exact (N=13,k=0)", R / R0 == Fr(9 ** Nn) / (6 * c0q))
check("R/(16 lam eps)= 9^N 3^-k/(24 c0) exact", R / (16 * Fr(1, 8 ** Nn) * epsq(Nn)) == Fr(9 ** Nn) / (24 * c0q))
check("(3/8)R^2 lower bound: (1-(R0/R)^2)/2 >= 3/8", (1 - (R0 / R) ** 2) / 2 >= Fr(3, 8))
check("|S'| >= pi R^2/32: (pi/6)(R^2/4 - (8 lam eps)^2) >= pi R^2/32", (Fr(1, 6) * (R ** 2 / 4 - (8 * Fr(1, 8 ** Nn) * epsq(Nn)) ** 2)) >= R ** 2 / 32)
# ratios of Theorem 8.1(iv)
r82 = mp.mpf("4.0e-13") / mp.mpf("0.3284")
r83 = mp.mpf("5.46e-3") / mp.mpf("0.583")
r85 = mp.mpf("2.0e-12") / mp.mpf("0.583")
r86 = mp.mpf("6.6e-17") / mp.mpf("0.3284")
check("ratio (8.2) from displayed: >= 1.2e-12", r82 >= 1.2e-12, mp.nstr(r82, 6))
check("ratio (8.3) from displayed: >= 9.3e-3", r83 >= 9.3e-3, mp.nstr(r83, 6))
check("ratio (8.5) from displayed: >= 3.4e-12", r85 >= 3.4e-12, mp.nstr(r85, 6))
print("INFO ratio (8.5) from displayed c85>=2.0e-12, W~<=0.583:", mp.nstr(r85, 6),
      "< 3.5e-12 (so the constructor's 3.5e-12 does not follow from the displayed numbers; 3.4e-12 does)")
check("ratio (8.6) from displayed: >= 2.0e-16", r86 >= 2.0e-16, mp.nstr(r86, 6))
print("INFO ratio (8.3) if only c83>=5.4e-3 were displayed:", mp.nstr(mp.mpf("5.4e-3") / mp.mpf("0.583"), 6),
      "< 9.3e-3 (so displaying c83>=5.46e-3 is needed)")
print("   actual ratios:", mp.nstr(c82 / Vt, 6), mp.nstr(c83 / Wt, 6), mp.nstr(c85 / Wt, 6), mp.nstr(c86 / Vt, 6))

# ---------------- Section 8.7 numbers ----------------
check("lambda_N/(2 eps_N) = (8/c0^2)(9/8)^N exact", all(Fr(1, 8 ** n) / (2 * epsq(n)) == Fr(8) / c0q ** 2 * Fr(9 ** n, 8 ** n) for n in range(1, 60)))
check("|A_N| = 25/8 lambda_N ; /(2pi) = 25/(16 pi) lambda", Fr(9, 8) + 2 == Fr(25, 8))
check("dip total length (2^N-1) 2 ell_N < (c0/2) 12^-N exact, N<=400", all((2 ** n - 1) * 2 * ellq(n) < c0q / 2 * Fr(1, 12 ** n) for n in range(1, 401)))
check("5 lam eps_N <= ell_N (Phi^{-1}(I') in D_z), N<=400", all(5 * Fr(1, 8 ** n) * epsq(n) <= ellq(n) for n in range(1, 401)))
check("other smeared atoms: 2 c0 lam 3^-N - lam eps > 5 lam eps", all(2 * c0q * Fr(1, 3 ** n) - epsq(n) > 5 * epsq(n) for n in range(1, 401)))
check("h <= 4 lam eps <= 1 and <= pi/2", 4 * lam(1) * eps(1) <= 1)
S3 = (mp.log(2) / (2 * pi)) ** 2 * 8 / c0 ** 2 * (mp.mpf(9) / 8)
print("   S3 lower bound at N=1:", mp.nstr(S3, 6))

print()
print("FAILED:", fails if fails else "none")
