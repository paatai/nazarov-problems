"""Hostile audit D: symbolic checks of Lemmas D.2, D.3, D.6, D.10 (independent of code_D).

Jet variables: H0..H5 = h, h', ..., h^(5) at beta = beta_+(theta,u), and K0..K5 the same at beta2 = beta_+(theta,-u).
The only inputs are the defining relations of the chord endpoints,
    u  = H0 cos(beta -theta) - H1 sin(beta -theta),   b(theta, u) = H0 sin(beta -theta) + H1 cos(beta -theta),
   -u  = K0 cos(beta2-theta) - K1 sin(beta2-theta),   b(theta,-u) = K0 sin(beta2-theta) + K1 cos(beta2-theta),
with beta, beta2 defined implicitly; total derivatives are taken by the implicit function theorem.
Identities are checked (a) by exact simplification where feasible, (b) at random admissible points in 40-digit
arithmetic (both constraints imposed exactly).
"""
import random
import sympy as sp

out = []


def say(s):
    print(s, flush=True)
    out.append(str(s))


th, u, be, be2 = sp.symbols('theta u beta beta2', real=True)
H = sp.symbols('H0:7', real=True)
K = sp.symbols('K0:7', real=True)


def d_be(e):
    return sp.diff(e, be) + sum(sp.diff(e, H[i]) * H[i + 1] for i in range(6))


def d_be2(e):
    return sp.diff(e, be2) + sum(sp.diff(e, K[i]) * K[i + 1] for i in range(6))


S, C = sp.sin(be - th), sp.cos(be - th)
S2, C2 = sp.sin(be2 - th), sp.cos(be2 - th)
G1 = H[0] * C - H[1] * S - u
G2 = K[0] * C2 - K[1] * S2 + u
bu_ = -sp.diff(G1, u) / d_be(G1)      # d beta / du
bt_ = -sp.diff(G1, th) / d_be(G1)     # d beta / d theta
b2u_ = -sp.diff(G2, u) / d_be2(G2)
b2t_ = -sp.diff(G2, th) / d_be2(G2)


def Du(e):
    return d_be(e) * bu_ + d_be2(e) * b2u_ + sp.diff(e, u)


def Dt(e):
    return d_be(e) * bt_ + d_be2(e) * b2t_ + sp.diff(e, th)


P = H[0] + H[2]
P1 = H[1] + H[3]
bp = H[0] * S + H[1] * C          # b(theta, u)
bm = K[0] * S2 + K[1] * C2        # b(theta,-u)
u_on = H[0] * C - H[1] * S


rnd = random.Random(20261209)
PTS = []
for _ in range(6):
    thv = sp.Rational(rnd.randint(0, 3000), 1000)
    bv = thv + sp.Rational(rnd.randint(700, 1400), 1000)
    b2v = thv + sp.Rational(rnd.randint(1750, 2450), 1000)
    Hv = [sp.Rational(rnd.randint(950, 1050), 1000)] + [sp.Rational(rnd.randint(-50, 50), 1000) for _ in range(6)]
    uv = Hv[0] * sp.cos(bv - thv) - Hv[1] * sp.sin(bv - thv)
    Kv = [sp.Rational(rnd.randint(950, 1050), 1000)] + [None] + [sp.Rational(rnd.randint(-50, 50), 1000) for _ in range(5)]
    Kv[1] = (Kv[0] * sp.cos(b2v - thv) + uv) / sp.sin(b2v - thv)     # imposes -u = K0 C2 - K1 S2
    sub = {th: thv, be: bv, be2: b2v, u: uv}
    sub.update({H[i]: Hv[i] for i in range(7)})
    sub.update({K[i]: Kv[i] for i in range(7)})
    PTS.append({k: sp.N(v, 60) for k, v in sub.items()})


def numeric(e):
    """max |e| at 6 random admissible points (both constraints imposed exactly), 60-digit evaluation"""
    f = sp.lambdify([th, be, be2, u] + list(H) + list(K), e, modules='mpmath')
    import mpmath
    mpmath.mp.dps = 60
    worst = mpmath.mpf(0)
    for p in PTS:
        args = [mpmath.mpf(str(p[x])) for x in [th, be, be2, u] + list(H) + list(K)]
        worst = max(worst, abs(f(*args)))
    return float(worst)


def exact(e):
    """numeric value (60 digits) on the constraint surface u = H0 C - H1 S"""
    return "%.1e" % numeric(e.subs(u, u_on))


say("=" * 96)
say("(0) derivative rules eq:rules:  beta_u + 1/(PS) -> %s ;  beta_theta - b/(PS) -> %s"
    % (exact(bu_ + 1 / (P * S)), exact(bt_ - bp / (P * S))))
bu = Du(bp)
buu = Du(bu)
buuu = Du(buu)
say("(1) d_u b + C/S -> %s" % exact(bu + C / S))
say("    d_u^2 b + 1/(P S^3) -> %s" % exact(buu + 1 / (P * S ** 3)))
say("    Lemma D.3(b): d_u^3 b + (P1 S + 3 P C)/(P^3 S^5) -> %s" % exact(buuu + (P1 * S + 3 * P * C) / (P ** 3 * S ** 5)))
U = bp - P * S
V = P * C - u_on
Y = Du(bp * bu)
say("    Lemma D.3(a): Y + 1 + U/(P S^3) -> %s" % exact(Y + 1 + U / (P * S ** 3)))
phi = bp ** 2 * bu
W = Du(Du(phi)) + 2 * bu + u * buu
Wcl = (-P1 / (P * S ** 2) + V / (P * S ** 3) - 2 * U * P1 / (P ** 2 * S ** 3)
       - U ** 2 * (P1 * S + 3 * P * C) / (P ** 3 * S ** 5))
say("    Lemma D.3(b): W - W_closed -> %s   (numeric: %.1e)" % (exact(W - Wcl), numeric(W - Wcl)))
say("    W at the disc (H0=1, H1=H2=H3=0): %s" % sp.simplify(Wcl.subs({H[1]: 0, H[2]: 0, H[3]: 0, H[0]: 1})))

say("(2) Lemma D.2(i): d_theta b + b d_u b + u -> %s" % exact(Dt(bp) + bp * bu + u))
ell = bp + bm
Gm = (bp ** 2 - bm ** 2) / 2
Hm = (bp ** 3 + bm ** 3) / 3
Km = (bp ** 4 - bm ** 4) / 4
say("    Lemma D.2(ii):  d_theta ell + d_u G          : max over random admissible points %.1e" % numeric(Dt(ell) + Du(Gm)))
say("    Lemma D.2(iii): d_theta G + d_u H + u ell    : %.1e" % numeric(Dt(Gm) + Du(Hm) + u * ell))
say("    Sec. 8.3(1):    d_theta H + d_u K + 2u G     : %.1e" % numeric(Dt(Hm) + Du(Km) + 2 * u * Gm))
say("    Sec. 8.3(1):    d_theta^2 G - (d_u^2 K + 2G + 3u d_u G): %.1e"
    % numeric(Dt(Dt(Gm)) - (Du(Du(Km)) + 2 * Gm + 3 * u * Du(Gm))))
# Lemma D.3(c): d_u^2 d_theta G = -(W(u) - W(-u)); W(-u) is W built at beta2 with u -> -u
bu2 = Du(bm)
buu2 = Du(bu2)            # derivative w.r.t. u of b(theta,-u) is -(d_u b)(-u): keep track of signs
# (d_u b)(theta,-u) = -Du(bm), (d_u^2 b)(theta,-u) = Du(Du(bm))
phi_m = bm ** 2 * (-bu2)                                   # phi(-u) = b(-u)^2 (d_u b)(-u)
phi2_m = Du(Du(phi_m))                                     # = phi''(-u)
W_m = phi2_m + 2 * (-bu2) + (-u) * buu2
lhs = Du(Du(Dt(Gm)))
say("    Lemma D.3(c): d_u^2 d_theta G + W(u) - W(-u) : %.1e" % numeric(lhs + W - W_m))

# ---------------------------------------------------------------- (4) Lemma D.6 partial derivatives
Pp, Q1, a = sp.symbols('P P1 alpha', positive=True)
g = -(Q1 * sp.sin(a) + 3 * Pp * sp.cos(a)) / (Pp ** 3 * sp.sin(a) ** 5)
say("(4) Lemma D.6: d_P g - (3P1 S + 6PC)/(P^4 S^5) -> %s"
    % sp.simplify(sp.diff(g, Pp) - (3 * Q1 * sp.sin(a) + 6 * Pp * sp.cos(a)) / (Pp ** 4 * sp.sin(a) ** 5)))
say("    d_P1 g + 1/(P^3 S^4) -> %s" % sp.simplify(sp.diff(g, Q1) + 1 / (Pp ** 3 * sp.sin(a) ** 4)))
say("    d_alpha g - (4P1 S C + 3P S^2 + 15 P C^2)/(P^3 S^6) -> %s"
    % sp.simplify(sp.diff(g, a) - (4 * Q1 * sp.sin(a) * sp.cos(a) + 3 * Pp * sp.sin(a) ** 2 + 15 * Pp * sp.cos(a) ** 2)
                  / (Pp ** 3 * sp.sin(a) ** 6)))
# g at the disc equals (Xi^B)'(s) = -3 s (1-s^2)^(-5/2) with alpha = arccos s
s_ = sp.symbols('s', positive=True)
say("    g(1,0,arccos s) + 3s(1-s^2)^(-5/2) -> %s" % sp.simplify(g.subs({Pp: 1, Q1: 0, a: sp.acos(s_)}) + 3 * s_ * (1 - s_ ** 2) ** sp.Rational(-5, 2)))

# ---------------------------------------------------------------- (5) Lemma D.10
b0 = sp.symbols('beta0', positive=True)


def bsym(j, l):
    k = j + l
    c, lamv = sp.cos(b0), sp.sin(b0)
    sec = sp.I ** k * (j * l + 1) * (b0 if k == 0 else sp.sin(k * b0) / k) / lamv
    return (sp.I ** j * sp.cos(j * b0) + sp.I ** l * sp.cos(l * b0) - sp.I ** k * sp.cos(k * b0) - lamv ** 2) / c + sec


m4 = sp.cos(b0) + sp.sin(4 * b0) / (4 * sp.sin(b0))
say("(5) Lemma D.10: b(2,2) - m_4 -> %s" % sp.simplify(sp.expand_trig(bsym(2, 2) - m4)))
for (j, l) in ((4, 6), (2, 10), (6, -2), (8, 8), (10, -10)):
    lim = sp.limit(bsym(j, l), b0, 0)
    say("    lim_{lambda->0} b(%d,%d) = %s ;  i^j + i^l + i^k jl = %s" % (j, l, sp.nsimplify(lim),
                                                                      sp.I ** j + sp.I ** l + sp.I ** (j + l) * j * l))
# Prop D.11(ii): b(K,6-K) for even K equals (K^2-6K-1) sin(6b0)/(6 lam) + [i^K(cos K b0 - cos(K-6) b0) + cos 6 b0 - lam^2]/cos b0
for Kv in (10, 12, 34):
    lhs = bsym(Kv, 6 - Kv)
    rhs = ((Kv ** 2 - 6 * Kv - 1) * sp.sin(6 * b0) / (6 * sp.sin(b0))
           + (sp.I ** Kv * (sp.cos(Kv * b0) - sp.cos((Kv - 6) * b0)) + sp.cos(6 * b0) - sp.sin(b0) ** 2) / sp.cos(b0))
    say("    Prop D.11(ii) formula for b(K,6-K), K = %d: max |lhs-rhs| at beta0 in {0.1,0.3} = %.1e"
        % (Kv, max(abs(complex(sp.N((lhs - rhs).subs(b0, x), 30))) for x in (0.1, 0.3))))
open(__file__.replace('.py', '_output.txt'), 'w').write("\n".join(out) + "\n")
