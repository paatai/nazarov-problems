"""Hostile audit B: independent recomputation of the constants of constructor_B.md.

Written independently of code_B/check_B.py (different formulas where possible: exact interval
measures with the 1/(1+t^2) weight, closed forms vs. direct sums).  Single-threaded.
"""
from fractions import Fraction as Fr
import mpmath as mp

mp.mp.dps = 50
pi = mp.pi
alpha = mp.log(2) / mp.log(3)


def f(x):
    return mp.mpf(x.numerator) / x.denominator if isinstance(x, Fr) else mp.mpf(x)


c0 = Fr(1, 729)
rho = c0 / 8
kap = Fr(1, 100)


def lam(N): return Fr(1, 8 ** N)
def eps(N): return c0 ** 2 / (16 * 9 ** N)
def ell(N): return c0 / (4 * 24 ** N)
def uN(N): return eps(N) / 16
def aN(N): return kap * N * N / 8 ** N
def bN(N): return f(kap) * mp.power(2, -mp.mpf(N) / 2)
def L_ends(N): return (Fr(1, 2 ** N) - lam(N) / 16, Fr(1, 2 ** N) + 17 * lam(N) / 16)


out = []
def P(*a):
    s = " ".join(str(x) for x in a)
    out.append(s)
    print(s)


P("== Lemma 2.1, exact rationals, N = 1..200 ==")
bad = []
for N in range(1, 201):
    l, r = L_ends(N)
    Bl, Br = l - Fr(1, 2 ** (N + 2)), r + Fr(1, 2 ** (N + 2))
    Al, Ar = l - lam(N), r + lam(N)
    l1, r1 = L_ends(N + 1)
    Br1 = r1 + Fr(1, 2 ** (N + 3))
    conds = {
        "B_N disjoint from B_{N+1}": Bl > Br1,
        "B_N in (0,1)": Bl > 0 and Br < 1,
        "A_N in B_N": Al >= Bl and Ar <= Br,
        "dip inside L_N": ell(N) <= lam(N) / 16,
        "dips disjoint": 2 * ell(N) < 2 * c0 * lam(N) / 3 ** N,
        "T_N(J_z) half-width <= ell/2": lam(N) * eps(N) <= ell(N) / 2,
        "u_N <= a_N": uN(N) <= aN(N),
        "a_N <= b_N": f(aN(N)) <= bN(N),
        "cone radius rho*lam/3 < lam/16": rho / 3 < Fr(1, 16),
        "8 eps_N <= rho 3^-N": 8 * eps(N) <= rho / 3 ** N,
        "32 eps_N <= rho 3^-N / 4": 32 * eps(N) <= rho / (4 * 3 ** N),
        "5 lam eps_N <= ell_N": 5 * lam(N) * eps(N) <= ell(N),
    }
    for k, v in conds.items():
        if not v:
            bad.append((N, k))
P("violations:", bad if bad else "none")

P("\n== Lemma 3.1: int_T u^{-1} dm with the exact weight dt/(pi(1+t^2)) ==")
def wint(a, b):  # int_a^b dt/(1+t^2)
    return mp.atan(f(b)) - mp.atan(f(a))
tot = mp.mpf(0)
NMAX = 400
for N in range(1, NMAX + 1):
    l, r = L_ends(N)
    Al, Ar = l - lam(N), r + lam(N)
    Bl, Br = l - Fr(1, 2 ** (N + 2)), r + Fr(1, 2 ** (N + 2))
    # dips: (2^N - 1) intervals of length 2 ell_N inside (0,1); weight 1/(1+t^2) <= 1 (upper bound)
    dips = (2 ** N - 1) * 2 * f(ell(N))
    tot += dips / f(uN(N))
    tot += (wint(Al, Ar) - 0) / f(aN(N))          # upper bound: whole A_N at level a_N (dips counted twice: harmless)
    tot += (wint(Bl, Al) + wint(Ar, Br)) / bN(N)
# complement of the union of B_N: level kappa; bounded by the whole line
tot += pi / f(kap)
# tail N > NMAX: dips sum (3/4)^N*128/c0, A_N terms 25/(8 kappa N^2), B_N terms; bound crudely
tail = f(Fr(128) / c0) * mp.power(mp.mpf(3) / 4, NMAX + 1) * 4 + mp.mpf(25) / (8 * f(kap) * NMAX) + 2 * mp.power(2, -mp.mpf(NMAX) / 2) / f(kap) * 4
tot += tail
P("int_R U^{-1} dt/(1+t^2) <=", mp.nstr(tot, 10), "  => int_T u^{-1} dm <=", mp.nstr(tot / pi, 10), "(claim <= 9e4)")

P("\n== Prop 4.2: (u,v) ==")
CV = 2 * (16 / f(c0) ** 2) ** (1 - alpha)
P("C_V =", mp.nstr(CV, 10), "; 9^(1-alpha) =", mp.nstr(mp.mpf(9) ** (1 - alpha), 15))
loc = [(CV * f(aN(M)) * (mp.mpf(9) / 4) ** M, M) for M in range(1, 60)]
mx = max(loc)
far = 2 * f(kap) * (1 / (mp.sqrt(2) - 1)) + 8 * f(kap) / 3   # closed forms
P("max_M C_V (9/4)^M a_M =", mp.nstr(mx[0], 10), "at M =", mx[1], "; far sum closed form =", mp.nstr(far, 10))
Buv2 = 2 * mx[0] + 2 / pi ** 2 * far
P("B_uv^2 =", mp.nstr(Buv2, 10))

P("\n== Prop 4.3: (w,u) ==")
x = mp.mpf(3) / 8
s1 = x * (1 + x) / (1 - x) ** 3
P("sum N^2 (3/8)^N closed form =", mp.nstr(s1, 12), " (264/125 =", mp.nstr(mp.mpf(264) / 125, 12), ")")
S1 = 4 * f(kap) / f(c0) * s1
S_dip = sum(f(uN(N)) * (2 ** N - 1) * 2 * f(ell(N)) for N in range(1, 200))
Bwu2 = mp.mpf(1) / 16 + mp.mpf(2304) / (35 * pi ** 2) * S_dip + mp.mpf(9) / (5 * pi ** 2) * (4 * S1 + far)
P("sum 8^-N a_N/l_N =", mp.nstr(S1, 10), "; sum u_N|D_N| =", mp.nstr(S_dip, 5), "; B_wu^2 =", mp.nstr(Bwu2, 10))
P("B_uv^2 + B_wu^2 + kappa^2 =", mp.nstr(Buv2 + Bwu2 + f(kap) ** 2, 10), "(claim <= 49.6)")

P("\n== Lemma 5.1: Xi_N / 8^N ==")
def Xi(N):
    return 4 / pi * (f(aN(N) / ell(N)) + bN(N) * mp.mpf(8) ** N + 4 * f(kap) * mp.mpf(2) ** N)
vals = {N: Xi(N) / mp.mpf(8) ** N for N in range(1, 500)}
for N in (10, 11, 12, 13, 14, 20):
    P(f"N={N}: Xi/8^N = {mp.nstr(vals[N], 8)}")
P("monotone decreasing for 2<=N<500:", all(vals[N + 1] < vals[N] for N in range(2, 499)))
P("first N with Xi_N <= 8^N/25:", min(N for N in vals if vals[N] <= mp.mpf(1) / 25))
P("first N with Xi_N < (192/(625 pi)) 8^N:", min(N for N in vals if vals[N] < mp.mpf(192) / (625 * pi)))

P("\n== Lemma 5.2 / Prop 5.3 constants ==")
d1 = 2 * pi * f(rho) ** 2 / 225
d2 = pi * f(c0) ** 2 * f(rho) / 384 * mp.mpf(6) ** (-13)
d3 = d1 / 6 + d2 / 3
tha = (1 - d1) / (1 + d3)
thb = 1 - 25 * pi / 192
thd = 2 / (2 + 25 * pi / (512 * mp.sqrt(2)) + pi / 16)
P("delta1 =", mp.nstr(d1, 6), " delta2(13) =", mp.nstr(d2, 6), " theta_a =", mp.nstr(tha, 15),
  " theta_b =", mp.nstr(thb, 10), " theta_d =", mp.nstr(thd, 10), " theta =", mp.nstr(tha * thb * thd, 10))
# the four factors of the paper's integrand, product of constants:
prod = mp.mpf(2) / 9 * mp.mpf(16) / 25 * mp.mpf(1) / 2 * mp.mpf(1) / 12 * mp.mpf(96) / (625 * pi) / pi
c4 = mp.mpf(128) / (15625 * pi ** 2)
P("2/9*16/25*1/2*1/12*96/(625 pi)/pi =", mp.nstr(prod, 12), " vs c4/9 =", mp.nstr(c4 / 9, 12))
cstar = pi * c4 * f(rho) / (27 * mp.sqrt(2))
P("c_star =", mp.nstr(cstar, 8), " theta*c_star =", mp.nstr(tha * thb * thd * cstar, 8))
# margins (uniform bound Xi <= 8^N/25 vs actual at N=13)
P("(b~) perturbation/main: uniform 25 pi/192 =", mp.nstr(25 * pi / 192, 6),
  "; actual at N=13: Xi/8^N / (192/(625 pi)) =", mp.nstr(vals[13] / (mp.mpf(192) / (625 * pi)), 6))
P("(d~) u_N/P <= 25 pi/(512 sqrt 2) =", mp.nstr(25 * pi / (512 * mp.sqrt(2)), 6),
  "; Xi eta/P <= pi/16 (uniform) =", mp.nstr(pi / 16, 6), " actual N=13:", mp.nstr(vals[13] * 25 * pi / 16, 6))

P("\n== Section 6 constants ==")
Wz0 = 9 / (5 * pi) + f(kap) + mp.mpf(1152) / (35 * pi) * mp.mpf(8) ** (-13)
Vz0 = 1 / pi + f(kap) + mp.mpf(128) / (7 * pi) * mp.mpf(8) ** (-13)
coef = 4 / ((mp.mpf(1) / 2 + f(rho) / 3) ** 2 + 1)
Xhi = 4 * (f(rho) / 3) / (1 - f(rho) / 3) ** 2
gcoef = coef / 2 / (1 + Xhi)
cd = (1 - d1) * thb * 24 / (625 * pi ** 2)
Xmin = 1600 * (mp.sqrt(3) / 2) * (mp.sqrt(3) / 2 - mp.mpf(1) / 20)
cK = mp.log(1 + Xmin) / 2 * cd / (mp.mpf('1.05') ** 2) * pi / 400
Cup = (mp.mpf(14) / 13) ** 2 * 8 / (2 - alpha) * (7 * f(c0) / 24) ** (alpha - 2)
sec = pi / 4 + mp.mpf(1) / 2
c82 = mp.mpf(1) / 25 * thb ** 2 * (mp.mpf(96) / 625) ** 2 * sec * f(rho) ** 2 / pi ** 3
c83 = mp.mpf(3) / 25 * (1 - d1) ** 2 * sec * mp.log(3) / pi ** 3
c85 = pi ** 2 * thd * mp.log(3) / (2 * Cup) * cK * cd
c86 = pi ** 2 / (576 * (1 + d3)) * cK * cd * f(rho) ** 2
P("W~(z0) <=", mp.nstr(Wz0, 8), " V~(z0) <=", mp.nstr(Vz0, 8), " G_H coef >=", mp.nstr(gcoef, 8))
P("c_d =", mp.nstr(cd, 8), " X_min =", mp.nstr(Xmin, 8), " c_K =", mp.nstr(cK, 8), " C_up =", mp.nstr(Cup, 10))
P("c82 =", mp.nstr(c82, 6), " c83 =", mp.nstr(c83, 6), " c85 =", mp.nstr(c85, 6), " c86 =", mp.nstr(c86, 6))
P("ratios: (8.2)", mp.nstr(c82 / Vz0, 5), " (8.3)", mp.nstr(c83 / Wz0, 5), " (8.5)", mp.nstr(c85 / Wz0, 5), " (8.6)", mp.nstr(c86 / Vz0, 5))
# polar-coordinate integrals used in Prop 6.3
P("int_{pi/4}^{3pi/4} sin^2 =", mp.nstr(mp.quad(lambda t: mp.sin(t) ** 2, [pi / 4, 3 * pi / 4]), 12), " pi/4+1/2 =", mp.nstr(sec, 12))
P("R/R0 at k=0 over 9^N:", mp.nstr(1 / (6 * f(c0)), 8), "; R/(16 lam eps) at k=0 over 9^N:", mp.nstr(1 / (24 * f(c0)), 8))

P("\n== Lemma 7.1 / Cor 7.2 ==")
P("cot(1) =", mp.nstr(mp.cot(1), 8), "> 1/2;  x cot x decreasing on (0,1]:",
  all(mp.mpf(i) / 1000 * mp.cot(mp.mpf(i) / 1000) >= mp.mpf(i + 1) / 1000 * mp.cot(mp.mpf(i + 1) / 1000) for i in range(1, 1000)))
for N in (1, 13, 40):
    P(f"N={N}: S3 lower bound for ||H||^2 = (log2/2pi)^2 * N^2 8^-N/(2 eps_N) =",
      mp.nstr((mp.log(2) / (2 * pi)) ** 2 * f(Fr(N * N, 8 ** N) / (2 * eps(N))), 6))

with open(__file__.replace(".py", "_output.txt"), "w") as fh:
    fh.write("\n".join(out) + "\n")
