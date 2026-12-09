"""Constructor C: explicit constants for Theorem C4 (m=4) and Theorem C5 (m=5).

Standing assumptions (SA): h = 1 + v, v even, pi-periodic, v^_0 = v^_{+-2} = 0,
d_j := ||v||_{C^j} (sum norm), d_4 <= ETA0, 0 < lam <= LAM0.

Rigorous parts use mpmath interval arithmetic (directed rounding), with the
chord angle alpha = beta_+ - theta subdivided.  The symbolic derivative rules
for Xi are checked against finite differences on a test body at the end.

Paper copy (version 3 of paper/flotation-homothety): this is
targets/flotation-homothety/code_C/constants_C.py with the changes listed in
README.md (outward alpha-range, the lambda-range line, the gamma_5 label, the
value C_5 at s = 2.742, and the name of the output file).  The paper's
notation: v = f, c9/c10/c11 = xi_1/xi_2/xi_3, C2/C3/C4 = C_E2/C_E3/C_E4,
C_A' = C_A, C_4 (normalisation) = C_4.
"""
import math
import sys
import sympy as sp
from mpmath import iv, mp

iv.dps = 30
mp.dps = 30
ETA0 = float(sys.argv[1]) if len(sys.argv) > 1 else 0.01
LAM0 = float(sys.argv[2]) if len(sys.argv) > 2 else 0.4
TAG = sys.argv[3] if len(sys.argv) > 3 else ""
NSUB = 400          # subdivisions of the chord angle

out = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    out.append(s)


def up(x):          # upper endpoint of an interval as float (rounded up)
    return float(iv.mpf(x).b) if hasattr(x, 'b') else float(x)


# ---------------------------------------------------------------- interval evaluation
def ieval(expr, env):
    if expr.is_Symbol:
        return env[expr]
    if expr.is_Integer:
        return iv.mpf(int(expr))
    if expr.is_Rational:
        return iv.mpf(int(expr.p)) / iv.mpf(int(expr.q))
    if expr.is_Add:
        s = iv.mpf(0)
        for a in expr.args:
            s = s + ieval(a, env)
        return s
    if expr.is_Mul:
        s = iv.mpf(1)
        for a in expr.args:
            s = s * ieval(a, env)
        return s
    if expr.is_Pow:
        b, e = expr.args
        if e.is_Integer:
            n = int(e)
            bb = ieval(b, env)
            return bb ** n if n >= 0 else 1 / (bb ** (-n))
    raise ValueError("unsupported: %s" % expr)


assert iv.mpf([-1, 2]) ** 2 == iv.mpf([0, 4])

# ---------------------------------------------------------------- SA numbers
h_m, h_p = 1 - ETA0, 1 + ETA0
r_m, r_p = 1 - ETA0, 1 + ETA0
Rx = math.sqrt(h_p ** 2 + ETA0 ** 2)          # max |x| >= max rho
u0 = LAM0 * h_p                                # max |u| = lam*sigma, sigma <= h
Cp = u0 + ETA0                                 # |C| <= |u| + d_1
Sm = math.sqrt(1 - Cp ** 2)
L_ac = 1 / Sm                                  # Lipschitz const of arccos on [-Cp,Cp]
kS = Cp / Sm                                   # |S - S^B(u)| <= kS d_1
F_m, F_p = h_m ** 2, h_p * Rx                  # F = h rho
q_m, q_p = r_m * h_m ** 3, r_p * h_p ** 3
Q_m, Q_p = F_m ** 3 / q_p, F_p ** 3 / q_m
say("SA: ETA0=%g LAM0=%g  u0=%.4f C+=%.4f S-=%.5f L_ac=%.5f kS=%.5f" % (ETA0, LAM0, u0, Cp, Sm, L_ac, kS))
say("    F in [%.5f, %.5f], q in [%.5f, %.5f], Q in [%.5f, %.5f]" % (F_m, F_p, q_m, q_p, Q_m, Q_p))

# Lemma D constant (paper rem:defect with r -> h_m, R -> Rx, r_+ -> r_p, r_- -> r_m)
g0 = math.acos(h_m / Rx)
c1 = math.sin(2 * g0) / (2 * g0)
Lam = Rx ** 2 / (r_m * h_m)
Cstar = Rx * r_p * Lam ** 2 / (2 * c1 ** 2 * h_m ** 4)
say("Lemma D: gamma0=%.5f c1=%.5f Lambda=%.5f  C_* = %.5f" % (g0, c1, Lam, Cstar))

# ---------------------------------------------------------------- Xi derivatives (symbolic)
P, P1, P2, S, C, B, E = sp.symbols('P P1 P2 S C B E', real=True)
bth = 1 + B / (P * S)


def Dth(ex):
    return (sp.diff(ex, P) * P1 * bth + sp.diff(ex, P1) * P2 * bth + sp.diff(ex, S) * C * (bth - 1)
            + sp.diff(ex, C) * (-S * (bth - 1)) + sp.diff(ex, B) * (E - P1 * bth * S))


bu = -1 / (P * S)


def Du(ex):
    return (sp.diff(ex, P) * P1 * bu + sp.diff(ex, P1) * P2 * bu + sp.diff(ex, S) * C * bu
            + sp.diff(ex, C) * (-S * bu))


Xi = -1 / (P * S ** 3)
Xi_t = sp.together(Dth(Xi))
Xi_tt = sp.together(Dth(Dth(Xi)))
Xi_uu = sp.together(Du(Du(Xi)))

# sanity: disc values
uu = sp.symbols('u')
disc = {P: 1, P1: 0, P2: 0, S: sp.sqrt(1 - uu ** 2), C: uu, B: 0, E: 0}
f_disc = -(1 - uu ** 2) ** sp.Rational(-3, 2)
assert sp.simplify(Xi_uu.subs(disc) - sp.diff(f_disc, uu, 2)) == 0
assert sp.simplify(Xi_t.subs(disc)) == 0 and sp.simplify(Xi_tt.subs(disc)) == 0
say("symbolic: Xi_uu at disc = d^2/du^2[-(1-u^2)^(-3/2)] ok; Xi_t, Xi_tt vanish at disc ok")

alpha_lo = math.acos(Cp) - 1e-12           # widened outward (audit fix m7)
alpha_hi = math.pi - math.acos(Cp) + 1e-12
grid = [alpha_lo + (alpha_hi - alpha_lo) * i / NSUB for i in range(NSUB + 1)]
Pint = iv.mpf([r_m, r_p])
EINT = iv.mpf([-ETA0, ETA0])


def sup_abs(expr, extra=None):
    """sup over P in [r-,r+], alpha in [alpha_lo, alpha_hi] (S=sin, C=cos), and
    the symbols in `extra` (dict sym -> interval) of |expr|; rigorous."""
    best = 0.0
    for i in range(NSUB):
        A = iv.mpf([grid[i], grid[i + 1]])
        env = {P: Pint, S: iv.sin(A), C: iv.cos(A)}
        if extra:
            env.update(extra)
        val = ieval(expr, env)
        m = max(abs(float(val.a)), abs(float(val.b)))
        m = float(iv.mpf(m) * (1 + 1e-12))
        best = max(best, m)
    return best


def linear_coeff_bound(expr, vars_):
    """expr rational, vanishing when all vars_ vanish; returns sum over monomials of
    sup|coef| * ETA0^(deg-1), so that |expr| <= result * max|var| when |var| <= d <= ETA0."""
    num, den = sp.fraction(sp.together(expr))
    poly = sp.Poly(sp.expand(num), *vars_)
    total = 0.0
    for mon, coef in poly.terms():
        deg = sum(mon)
        assert deg >= 1, "constant term present"
        b = sup_abs(sp.expand(coef) / den)
        total += b * ETA0 ** (deg - 1)
    return total


Xi0 = 1 / (r_m * Sm ** 3)
c9 = linear_coeff_bound(Xi_t, [P1, B])
c10 = linear_coeff_bound(Xi_tt, [P1, P2, B, E])
say("Xi0 = %.4f   c9 = %.4f  (|d_th Xi| <= c9 d3)   c10 = %.4f  (|d_th^2 Xi| <= c10 d4)" % (Xi0, c9, c10))

# c11: |Xi_uu(z) - Xi_uu(z_B)| via mean value theorem in (P, P1, P2, alpha)
al = sp.symbols('al', real=True)
G = Xi_uu
GP = sp.together(sp.diff(G, P))
GP1 = sp.together(sp.diff(G, P1))
GP2 = sp.together(sp.diff(G, P2))
Gal = sp.together(sp.diff(G, S) * C - sp.diff(G, C) * S)       # d/dalpha with S=sin, C=cos
ext = {P1: EINT, P2: EINT}
sGP, sGP1, sGP2, sGal = (sup_abs(x, ext) for x in (GP, GP1, GP2, Gal))
c11 = sGP + sGP1 + sGP2 + sGal * L_ac
say("c11 parts: |G_P|<=%.3f |G_P1|<=%.3f |G_P2|<=%.3f |G_alpha|<=%.3f  ->  c11 = %.4f" % (sGP, sGP1, sGP2, sGal, c11))

# ---------------------------------------------------------------- (E2)-(E4)
C2 = h_p ** 2 * Xi0 / 2 + h_p ** 3 * c9 / 6
C3 = Xi0 * h_p * ETA0 + Xi0 * h_p ** 2 + 2 * c9 * h_p ** 2 * ETA0 + c10 * h_p ** 3 / 6
M4B = 6 * (1 + 4 * u0 ** 2) / (1 - u0 ** 2) ** 3.5
C4e = 2 * (c11 * h_p ** 5 / 120 + M4B * h_p ** 4 / 48)
say("(E2) ||E'|| <= C2 d3, C2 = %.4f;  (E3) ||E''|| <= C3 d4, C3 = %.4f" % (C2, C3))
say("(E4) osc(E - Psi2) <= C4 lam^2 d4, C4 = %.4f  (M4B = %.4f)" % (C4e, M4B))

# ---------------------------------------------------------------- Lemma S
z2 = math.pi ** 2 / 6
s0sq = 2 * (z2 / 2 - 5 / 16 - 3 / 8) / 16          # sum_{k even,|k|>=4} (k^2-4)^-2
s1sq = 2 * (3 / 16 + 4 * (z2 / 2 - 5 / 16 - 3 / 8) / 16)
s0, s1 = math.sqrt(s0sq), math.sqrt(s1sq)
s_tot = 4 + 5 * s0 + s1
c_nl = 6 + 4 * ETA0 + ETA0 ** 2
C_S = s_tot / (1 - s_tot * c_nl * ETA0)
# brute-force check of the closed forms
bs0 = 2 * sum((k * k - 4.0) ** -2 for k in range(4, 200001, 2))
bs1 = 2 * sum(k * k * (k * k - 4.0) ** -2 for k in range(4, 200001, 2))
say("Lemma S: sigma0^2=%.6f (brute %.6f) sigma1^2=%.6f (brute %.6f, tail ~1e-5)  s_tot=%.4f c_nl=%.4f C_S=%.4f"
    % (s0sq, bs0, s1sq, bs1, s_tot, c_nl, C_S))

# ---------------------------------------------------------------- Prop A (C^4 version)
A1 = 6 * (Cstar * C2 ** 2 * ETA0 + C4e)                       # ||Q - Q o psi|| <= A1 lam^2 d4
E1 = (2 * h_p * LAM0 ** 2 * C2 ** 2 * ETA0 + h_p * F_p * C3 + 2 * F_p * C2 * ETA0) / (F_m ** 2 * r_m)
dmax = (math.pi / 2) * C2 * LAM0 ** 2 * ETA0 / F_m
kap3 = ((1 + dmax) ** 3 / (1 - dmax) - 1) / dmax
d3max = kap3 * dmax
A2 = F_p ** 2 * (kap3 * (math.pi / 2) * C2 / F_m + (1 + d3max) * E1)
A3 = (A2 + Q_p * A1) / (Q_m + F_m)
A4 = (3 * F_p ** 2 * (math.pi / 2) * C2 + F_p ** 2 * A3) / Q_m
CA = C_S * A4
say("Prop A: A1=%.3f E1=%.3f kap3=%.4f A2=%.3f A3=%.3f A4=%.3f  ->  d2 <= C_A' lam^2 d4, C_A' = %.2f"
    % (A1, E1, kap3, A2, A3, A4, CA))
assert E1 * LAM0 ** 2 * ETA0 < 0.5

# ---------------------------------------------------------------- Prop C' (derivative-free low modes)
mu_star = math.sqrt(3) / 2 - 1 / 3
sa = math.sqrt(2 * (2 * z2 - 3) / 256)
sb = math.sqrt(2 * (1 / 16 + 4 * (2 * z2 - 3) / 256))
bsa = math.sqrt(2 * sum((k * k - 4.0) ** -2 for k in range(6, 400001, 4)))
bsb = math.sqrt(2 * sum(k * k * (k * k - 4.0) ** -2 for k in range(6, 400001, 4)))
br = math.asin(LAM0) / LAM0                       # beta0/lam <= br
C_l = 2 * (1 + kS) + LAM0 ** 2 * (2 + ETA0) / Sm  # |ell_t - 2cos beta0| <= C_l d1
C_al = (1 + LAM0) / Sm                            # |alpha|,|omega|,|a_t-a_0| <= C_al d1
C_w = 2 * h_p * (1 + kS) / (r_m * Sm ** 2) + 2 / Sm


def propC_prime(c0p):
    db = (1 + LAM0) * c0p * LAM0 ** 2 / (r_m * Sm)       # |a_t' - 1|, |b_t' - 1| bound
    C_aw = (C_w + 2 * br * (1 + LAM0) / (r_m * Sm)) / (1 - db)
    # ||N1+N2|| <= n12 * d2 * ||v||  (d1 <= d2; Schur test for N2 gives the 1/sqrt(1-db))
    n12 = C_l / 2 + (br + C_al * c0p * LAM0) / math.sqrt(1 - db)
    K_l = (math.pi ** 2 / 16) * n12 + 2 * math.pi ** 2 * sb * C_al \
        + C_al * C_aw * math.pi ** 2 * sb * c0p * LAM0 ** 2 + C_aw * math.pi ** 2 * sa
    hi = (n12 * LAM0 ** 2 + C_al * LAM0) / mu_star        # ||P_h v|| <= hi * c0p * ||v||
    theta = c0p * (K_l + hi)
    return theta, K_l, hi, C_aw, db


c0p = 1.0
while propC_prime(c0p)[0] > 0.5:
    c0p *= 0.99
th, K_l, hi, C_aw, db = propC_prime(c0p)
say("Prop C': sigma_a=%.5f (brute %.5f) sigma_b=%.5f (brute %.5f) br=%.4f C_l=%.4f C_al=%.4f C_w=%.4f C_aw=%.4f"
    % (sa, bsa, sb, bsb, br, C_l, C_al, C_w, C_aw))
say("         K_l=%.3f hi=%.3f  ->  c0' = %.5f gives contraction factor %.3f" % (K_l, hi, c0p, th))

# ---------------------------------------------------------------- Theorem C4 (normalised)
Gam4 = min(ETA0, c0p / CA)
say("Theorem C4(a): Gamma4 = min(ETA0, c0'/C_A') = %.3e ; lam <= %.2f" % (Gam4, LAM0))
eps = math.floor(1000 * LAM0 / (math.pi * ((1 + ETA0) / (1 - ETA0)) ** 2)) / 1000
if abs(LAM0 - 0.4) < 1e-12:
    eps = 1 / 9
lam_eps = math.pi * ((1 + ETA0) / (1 - ETA0)) ** 2 * eps
say("   D > 1/2 - eps, eps = %.4f  =>  lam <= pi((1+eta)/(1-eta))^2 eps = %.4f <= LAM0" % (eps, lam_eps))
assert lam_eps <= LAM0
lam_eps_G = math.pi * ((1 + Gam4) / (1 - Gam4)) ** 2 * eps
say("   (as in the proof of Theorem 1.5(b)) lam <= pi((1+Gamma4)/(1-Gamma4))^2 eps = %.4f <= LAM0" % lam_eps_G)
assert lam_eps_G <= LAM0

# ---------------------------------------------------------------- m = 5: the blind route
# Prop A before collapsing d3^2:  d2 <= C_A lam^2 (d4 + d3^2)
A1b = 6 * max(Cstar * C2 ** 2, C4e)
CAb = C_S * ((3 * F_p ** 2 * (math.pi / 2) * C2
              + F_p ** 2 * ((F_p ** 2 * (kap3 * (math.pi / 2) * C2 / F_m + (1 + d3max) * E1) + Q_p * A1b)
                            / (Q_m + F_m))) / Q_m)
# Prop C (paper normalisation, all modes):  ||v|| <= (pi^2/(16 lam^2)) ||N||,
#   ||N|| <= [C_l/2 d1 + (br + C_al d1/lam) d2 + C_al d1/lam] ||v||
def propC(c0):
    db = (1 + LAM0) * c0 * LAM0 ** 2 / (r_m * Sm)
    return (math.pi ** 2 / 16) * c0 * (C_l / 2 * LAM0 + (br + C_al * c0 * LAM0 ** 2) / math.sqrt(1 - db) + C_al)


c0 = 1.0
while propC(c0) > 0.5:
    c0 *= 0.99
K1 = K2 = 4.0          # Landau-type interpolation constants proved in the md file
kint = 9 + 25 * ETA0   # d4 + d3^2 <= kint d2^(1/3) d5^(2/3)
Gam5 = min(ETA0, c0 / (CAb * kint) ** 1.5)
say("Theorem C5 (blind route): C_A=%.2f  c0 (Prop C, d2<=c0 lam^2, d1<=c0 lam^3) = %.5f  kint=%.3f"
    % (CAb, c0, kint))
say("   Gamma5 = min(ETA0, c0 (C_A kint)^(-3/2)) = %.3e   (Theorem C4 gives Gamma4 = %.3e for d4 <= d5)"
    % (Gam5, Gam4))

# ---------------------------------------------------------------- normalisation constant C_M


def bellB(n, k, xs):
    if n == 0 and k == 0:
        return 1.0
    if n == 0 or k == 0:
        return 0.0
    syms = sp.symbols('x1:%d' % (n - k + 2))
    poly = sp.bell(n, k, syms)
    return float(poly.subs({syms[i]: xs[i] for i in range(n - k + 1)}))


def C_norm(M, eta, s):
    nu = 3 * eta
    W0 = (math.cosh(2 * nu) - 1) + math.sinh(2 * nu)
    W = (math.cosh(2 * nu) - 1) + math.sinh(2 * nu) * math.cosh(s)
    assert W < 1
    rho = s / 2
    Ma0, Ma = W0 / (1 + math.sqrt(1 - W0)), W / (1 + math.sqrt(1 - W))
    Mt0, Mt = W0 / (1 - W0), W / (1 - W)
    al_ = [1 + Ma0] + [math.factorial(j) * Ma / rho ** j for j in range(1, M + 1)]      # |a^(j)|
    am1 = [Ma0] + al_[1:]                                                               # |(a-1)^(j)|
    T = [None, 1 + Mt0] + [math.factorial(j - 1) * Mt / rho ** (j - 1) for j in range(2, M + 1)]
    beta = max(sum(bellB(n, k, T[1:]) for n in range(k, M + 1)) for k in range(0, M + 1))
    Lm = max(sum(math.comb(n, k) * al_[n - k] for n in range(k, M + 1)) for k in range(0, M + 1))
    A1n = sum(am1)
    m0 = Ma0 + (1 + Ma0) * eta
    tot = (A1n + Lm * beta * eta) / (1 - m0) + m0 / (1 - m0)
    return tot / eta, dict(beta=beta, L=Lm, A1=A1n / eta, m0=m0)


ETA_N = 0.01
for M in (4, 5, 9):
    best = min((C_norm(M, ETA_N, s)[0], s) for s in [0.2 + 0.05 * i for i in range(60)])
    say("normalisation (paper lem:normalise, eta <= %.2g): C_%d <= %.3f  (strip parameter s=%.2f)"
        % (ETA_N, M, best[0], best[1]))
    if M == 4:
        C4n = best[0]
    if M == 5:
        C5n = best[0]
        C5f = C_norm(5, ETA_N, 2.742)[0]
        say("normalisation (paper lem:normalise, eta <= %.2g): C_5 <= %.3f  (strip parameter s=2.742)" % (ETA_N, C5f))
    if M == 9:
        C9n = best[0]

gam4 = min(0.06, Gam4 / C4n)
gam5 = min(0.06, min(Gam4, Gam5) / C5n)
say("FINAL (m=4): gamma_4 = min(0.06, Gamma4/C_4) = %.3e for D in (1/2 - %.4f, 1/2)" % (gam4, eps))
say("FINAL (m=5): gamma_5 = gamma_4 by monotonicity of the norms; weaker routes: Gamma4/C_5 = %.3e ; blind route alone: %.3e"
    % (Gam4 / C5n, Gam5 / C5n))
say("paper m=9 gamma with explicit C_9: min(0.06, 2e-6/C_9) = %.3e" % (2e-6 / C9n))

# ---------------------------------------------------------------- finite-difference check of Xi rules
import numpy as np
from scipy.optimize import brentq

cs = {4: 0.004, 6: -0.003, 8: 0.002}


def hf(t, d=0):
    v = 0.0
    for k, a in cs.items():
        v += a * k ** d * math.cos(k * t + d * math.pi / 2)
    return (1.0 if d == 0 else 0.0) + v


def rr(t, d=0):
    return hf(t, d) + hf(t, d + 2)


def beta_plus(th, u):
    g = lambda b: hf(b) * math.cos(b - th) - hf(b, 1) * math.sin(b - th) - u
    return brentq(g, th + 1e-9, th + math.pi - 1e-9, xtol=1e-15)


def Xi_num(th, u):
    b = beta_plus(th, u)
    return -1 / (rr(b) * math.sin(b - th) ** 3)


fXi_t = sp.lambdify((P, P1, S, C, B), Xi_t)
fXi_tt = sp.lambdify((P, P1, P2, S, C, B, E), Xi_tt)
fXi_uu = sp.lambdify((P, P1, P2, S, C), Xi_uu)
maxerr = 0
for th in (0.3, 1.1, 2.0):
    for u in (-0.3, 0.1, 0.35):
        b = beta_plus(th, u)
        Sv, Cv = math.sin(b - th), math.cos(b - th)
        Pv, P1v, P2v = rr(b), rr(b, 1), rr(b, 2)
        Bv = hf(b, 1) * Cv - hf(b, 2) * Sv
        Ev = hf(b, 2) * Cv + hf(b, 1) * Sv
        hh = 1e-3
        fd_t = (Xi_num(th + hh, u) - Xi_num(th - hh, u)) / (2 * hh)
        fd_tt = (Xi_num(th + hh, u) - 2 * Xi_num(th, u) + Xi_num(th - hh, u)) / hh ** 2
        fd_uu = (Xi_num(th, u + hh) - 2 * Xi_num(th, u) + Xi_num(th, u - hh)) / hh ** 2
        e1_ = abs(fd_t - fXi_t(Pv, P1v, Sv, Cv, Bv))
        e2_ = abs(fd_tt - fXi_tt(Pv, P1v, P2v, Sv, Cv, Bv, Ev))
        e3_ = abs(fd_uu - fXi_uu(Pv, P1v, P2v, Sv, Cv))
        maxerr = max(maxerr, e1_, e2_, e3_)
say("finite-difference check of Xi_t, Xi_tt, Xi_uu formulas on a test body: max error %.2e (FD step 1e-3)" % maxerr)

open(__file__.replace('.py', TAG + '_output.txt'), 'w').write("\n".join(out) + "\n")
