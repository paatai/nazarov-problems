"""Hostile audit C: independent check of Lemma X (constructor_C.md, Sec. 5).

1. Independent derivation of d_theta Xi, d_theta^2 Xi, d_u^2 Xi in the jet variables
   h_j = h^(j)(beta), S = sin(beta-theta), C = cos(beta-theta), using only
   G(beta,theta,u) = h(beta)C - h'(beta)S - u = 0 (implicit function theorem).
   Compared symbolically with the constructor's formulas in (P,P1,P2,S,C,B,E).
2. Independent rigorous bounds (own interval evaluator on mpmath iv, outward-enclosed
   domain): whole-expression enclosure of Xi_tt/d over the box, and the MVT
   constant for Xi_uu - Xi_uu^B, with finer subdivision than code_C.
3. Non-rigorous lower bounds (local maximisation) to see how tight the constants are.
"""
import math
import random
import sys
import sympy as sp
from mpmath import iv, mp, mpf

iv.dps = 30
mp.dps = 30
ETA0 = float(sys.argv[1]) if len(sys.argv) > 1 else 0.01
LAM0 = float(sys.argv[2]) if len(sys.argv) > 2 else 0.4
NSUB = int(sys.argv[3]) if len(sys.argv) > 3 else 2000
out = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    out.append(s)


# ---------------------------------------------------------------- 1. jet calculus
H = sp.symbols('h0:7', real=True)
S, C = sp.symbols('S C', real=True)
r = H[0] + H[2]
b = H[0] * S + H[1] * C
beta_t = b / (r * S)
beta_u = -1 / (r * S)


def D(ex, dbeta, dalpha):
    o = 0
    for j in range(6):
        o += sp.diff(ex, H[j]) * H[j + 1] * dbeta
    o += sp.diff(ex, S) * C * dalpha - sp.diff(ex, C) * S * dalpha
    return o


Dt = lambda e: D(e, beta_t, beta_t - 1)
Du = lambda e: D(e, beta_u, beta_u)
Xi = -1 / (r * S ** 3)
J_t, J_tt, J_uu = Dt(Xi), Dt(Dt(Xi)), Du(Du(Xi))

# constructor's calculus (copied from code_C/constants_C.py for comparison only)
P, P1, P2, B, E = sp.symbols('P P1 P2 B E', real=True)
bth = 1 + B / (P * S)
bu = -1 / (P * S)


def Dth_c(ex):
    return (sp.diff(ex, P) * P1 * bth + sp.diff(ex, P1) * P2 * bth + sp.diff(ex, S) * C * (bth - 1)
            + sp.diff(ex, C) * (-S * (bth - 1)) + sp.diff(ex, B) * (E - P1 * bth * S))


def Du_c(ex):
    return (sp.diff(ex, P) * P1 * bu + sp.diff(ex, P1) * P2 * bu + sp.diff(ex, S) * C * bu
            + sp.diff(ex, C) * (-S * bu))


XiC = -1 / (P * S ** 3)
K_t, K_tt, K_uu = Dth_c(XiC), Dth_c(Dth_c(XiC)), Du_c(Du_c(XiC))
sub = {P: H[0] + H[2], P1: H[1] + H[3], P2: H[2] + H[4], B: H[1] * C - H[2] * S, E: H[2] * C + H[1] * S}
for name, J, K in (('Xi_t', J_t, K_t), ('Xi_tt', J_tt, K_tt), ('Xi_uu', J_uu, K_uu)):
    diff = sp.simplify(sp.together(J - K.subs(sub)))
    say("symbolic agreement %-6s (jet calculus vs constructor's P,P1,P2,B,E calculus): %s" % (name, diff == 0))
num, den = sp.fraction(sp.together(K_tt))
say("denominator of Xi_tt (must be a monomial in P,S):", sp.factor(den))

# ---------------------------------------------------------------- domain (outward)
mpf_eta = mpf(ETA0)
u0 = mpf(LAM0) * (1 + mpf_eta)
Cp = u0 + mpf_eta
Cp_out = Cp + mpf('1e-15')                   # outward safety margin on |C|
Sm = mp.sqrt(1 - Cp_out ** 2)
alo = mp.acos(Cp_out)
ahi = mp.pi - alo
say("domain: C+ = %s (enclosed with +1e-15), S- = %s, alpha in [%s, %s]" % (mp.nstr(Cp, 8), mp.nstr(Sm, 10),
                                                                          mp.nstr(alo, 10), mp.nstr(ahi, 10)))


def ev(ex, env):
    if ex.is_Symbol:
        return env[ex]
    if ex.is_Integer:
        return iv.mpf(int(ex))
    if ex.is_Rational:
        return iv.mpf(int(ex.p)) / int(ex.q)
    if ex.is_Add:
        acc = iv.mpf(0)
        for a in ex.args:
            acc += ev(a, env)
        return acc
    if ex.is_Mul:
        acc = iv.mpf(1)
        for a in ex.args:
            acc *= ev(a, env)
        return acc
    if ex.is_Pow and ex.args[1].is_Integer:
        n = int(ex.args[1])
        x = ev(ex.args[0], env)
        return x ** n if n >= 0 else 1 / x ** (-n)
    raise ValueError(ex)


def isup(ex, extra, nsub=NSUB):
    """rigorous sup |ex| over P in [1-eta,1+eta], alpha in [alo,ahi] (outward), extra boxes."""
    best = mpf(0)
    Pint = iv.mpf([mpf(1) - mpf_eta, mpf(1) + mpf_eta])
    edges = [alo + (ahi - alo) * i / nsub for i in range(nsub + 1)]
    for i in range(nsub):
        A = iv.mpf([edges[i] - mpf('1e-25'), edges[i + 1] + mpf('1e-25')])
        env = {P: Pint, S: iv.sin(A), C: iv.cos(A)}
        env.update(extra)
        val = ev(ex, env)
        best = max(best, abs(mpf(val.a)), abs(mpf(val.b)))
    return best


# ---- c9, c10: whole-expression enclosure of Xi_t/d, Xi_tt/d on the scaled box
x1, x2, x3, x4, dd = sp.symbols('x1 x2 x3 x4 dd', real=True)
unit = iv.mpf([-1, 1])
dbox = iv.mpf([0, mpf_eta])


def scaled_quotient(ex, scal):
    q = sp.expand(sp.together(ex.subs(scal)))
    n_, d_ = sp.fraction(sp.together(q))
    n_ = sp.expand(n_)
    qq = sp.Poly(n_, dd)
    assert qq.coeff_monomial(1) == 0, "constant term in d"
    return sp.expand(sp.cancel(n_ / dd)) / d_


# P1 = d*x1 (|P1|<=d3), B = d*x3 (|B|<=d2<=d3): Xi_t / d3
qt = scaled_quotient(K_t, {P1: dd * x1, B: dd * x3})
c9_iv = isup(qt, {x1: unit, x3: unit, dd: dbox}, nsub=NSUB)
# all four variables bounded by d = d4
qtt = scaled_quotient(K_tt, {P1: dd * x1, P2: dd * x2, B: dd * x3, E: dd * x4})
c10_iv = isup(qtt, {x1: unit, x2: unit, x3: unit, x4: unit, dd: dbox}, nsub=NSUB)
Xi0 = 1 / ((1 - mpf_eta) * Sm ** 3)
SHIPPED = {0.4: ('1.3392', '3.3953', '5.5006', '100.8607'), 0.5: ('1.6037', '5.0452', '8.3879', '214.6487')}.get(LAM0, ('?',) * 4)
say("whole-expression enclosure (cruder: dependency effect): Xi0 = %s   c9 <= %s   c10 <= %s   (code_C: %s, %s, %s)"
    % ((mp.nstr(Xi0, 8), mp.nstr(c9_iv, 8), mp.nstr(c10_iv, 8)) + SHIPPED[:3]))

# ---- c11: MVT constant with own derivatives of G = Xi_uu in (P,P1,P2,alpha)
al = sp.symbols('al', real=True)
G = K_uu
grads = [sp.together(sp.diff(G, P)), sp.together(sp.diff(G, P1)), sp.together(sp.diff(G, P2)),
         sp.together(sp.diff(G, S) * C - sp.diff(G, C) * S)]
ebox = iv.mpf([-mpf_eta, mpf_eta])
gs = [isup(g, {P1: ebox, P2: ebox}, nsub=NSUB) for g in grads]
c11_iv = mpf((iv.mpf(gs[0]) + gs[1] + gs[2] + iv.mpf(gs[3]) / iv.mpf(Sm)).b)
say("independent rigorous MVT: |G_P|<=%s |G_P1|<=%s |G_P2|<=%s |G_al|<=%s  ->  c11 <= %s   (code_C %s)"
    % (tuple(mp.nstr(x, 7) for x in gs + [c11_iv]) + (SHIPPED[3],)))

# ---------------------------------------------------------------- 3. lower bounds (non-rigorous)
ft = sp.lambdify((P, P1, P2, S, C, B, E), K_t)
ftt = sp.lambdify((P, P1, P2, S, C, B, E), K_tt)
fuu = sp.lambdify((P, P1, P2, S, C), K_uu)
Cpf = float(Cp)
random.seed(7)
m9 = m10 = m11 = 0.0
for _ in range(200000):
    d = ETA0
    # extreme-corner sampling: variables at +-d, angle near the ends
    a = random.choice([math.acos(Cpf), math.pi - math.acos(Cpf), random.uniform(math.acos(Cpf), math.pi - math.acos(Cpf))])
    s_, c_ = math.sin(a), math.cos(a)
    p = 1 + random.choice([-1, 1]) * d
    p1, p2, bb, ee = (random.choice([-1, 1]) * d for _ in range(4))
    m9 = max(m9, abs(ft(p, p1, 0, s_, c_, bb, 0)) / d)
    m10 = max(m10, abs(ftt(p, p1, p2, s_, c_, bb, ee)) / d)
    # c11: actual point vs disc point, |alpha - arccos u| <= d/S-
    u = random.uniform(-float(u0), float(u0))
    aB = math.acos(u)
    a2 = min(max(aB + random.choice([-1, 1]) * d / float(Sm), math.acos(Cpf)), math.pi - math.acos(Cpf))
    m11 = max(m11, abs(fuu(p, p1, p2, math.sin(a2), math.cos(a2)) - fuu(1, 0, 0, math.sin(aB), math.cos(aB))) / d)
say("corner-sampled lower bounds (d = eta0): |Xi_t|/d3 >= %.7f, |Xi_tt|/d4 >= %.7f, |Xi_uu-Xi_uu^B|/d4 >= %.4f"
    % (m9, m10, m11))


# ---- per-monomial bound (the constructor's method) with own evaluator and outward domain
def per_monomial(ex, vars_, nsub):
    n_, d_ = sp.fraction(sp.together(ex))
    poly = sp.Poly(sp.expand(n_), *vars_)
    tot = iv.mpf(0)
    for mon, coef in poly.terms():
        deg = sum(mon)
        assert deg >= 1
        tot += iv.mpf(isup(sp.expand(coef) / d_, {}, nsub=nsub)) * iv.mpf(mpf_eta) ** (deg - 1)
    return mpf(tot.b)


for ns in (400, 2000):
    say("per-monomial (own evaluator, outward domain, %d cells): c9 <= %s, c10 <= %s"
        % (ns, mp.nstr(per_monomial(K_t, [P1, B], ns), 10), mp.nstr(per_monomial(K_tt, [P1, P2, B, E], ns), 10)))

open(__file__.replace('.py', '_%g_%g.txt' % (ETA0, LAM0)), 'w').write("\n".join(out) + "\n")
