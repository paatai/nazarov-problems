"""Curated by Paata Ivanisvili

Exact check of the integrals and identities in section_R14.tex (dimension 14). Rational arithmetic with sympy; run: python3 check_r14.py
"""
from sympy import symbols, integrate, apart, simplify, Rational as Q, sqrt, series, expand, factor, together, cancel, log, Poly, diff, Function, div
a, b, al, be, S, t, eta, z, T, h, tau, sig, xi = symbols("a b alpha beta S t eta z T h tau sigma xi", positive=True)
W = al*be*(a - al)*(b - be)*(a + be)*(b + al)

def I(P, j):
    """integral of W P (al+be)^(-j) over [0,a]x[0,b], P a polynomial; the logarithms have to cancel"""
    s = symbols("s", positive=True)                         # s = al + be, from al to al + b
    num = Poly(expand((W*P).subs(be, s - al)), s)
    prim = 0
    for (k,), c in num.terms():
        e = k - j
        prim += c*(log(s) if e == -1 else s**(e + 1)/(e + 1))
    inner = expand(prim.subs(s, al + b) - prim.subs(s, al)) if j == 0 else (prim.subs(s, al + b) - prim.subs(s, al))
    # collect: polynomial and rational part, and log part
    r = 0
    A = expand(inner)
    # integrate c(al) log(al+b), c(al) log(al), and rational terms separately
    La, Lb = symbols("La Lb")
    A = A.subs(log(al + b), Lb).subs(log(al), La)
    cb = expand(A.coeff(Lb, 1)); ca = expand(A.coeff(La, 1)); rat = together(A.coeff(Lb, 0).coeff(La, 0))
    def prim_poly(p): return integrate(expand(p), al)
    out = 0; logs = {}
    # c(al) log(al): by parts with the primitive that vanishes at 0
    if ca != 0:
        Pa = prim_poly(ca); logs[log(a)] = logs.get(log(a), 0) + Pa.subs(al, a)
        out -= integrate(expand(cancel(Pa/al)), (al, 0, a))
    # c(al) log(al+b): primitive that vanishes at al = -b
    if cb != 0:
        Pb = prim_poly(cb); Pb = Pb - Pb.subs(al, -b)
        logs[log(a + b)] = logs.get(log(a + b), 0) + Pb.subs(al, a); logs[log(b)] = logs.get(log(b), 0) - Pb.subs(al, 0)
        out -= integrate(expand(cancel(expand(Pb)/(al + b))), (al, 0, a))
    # rational part: polynomial + c0/(al+b)^k + c1/al^k
    num_, den_ = rat.as_numer_denom(); R = apart(cancel(num_/den_), al)
    G = integrate(R, al); gl = expand(G)
    LA, LB = symbols("LA LB")
    G2 = expand(G).replace(lambda e: e.func == log, lambda e: LB if simplify(e.args[0] - (al + b)) == 0 else (LA if e.args[0] == al else log(e.args[0])))
    cB = G2.coeff(LB, 1); cA = G2.coeff(LA, 1); assert cA == 0 or simplify(cA) == 0
    G0 = G2.coeff(LB, 0).coeff(LA, 0)
    out += G0.subs(al, a) - G0.subs(al, 0)
    logs[log(a + b)] = logs.get(log(a + b), 0) + cB; logs[log(b)] = logs.get(log(b), 0) - cB
    for v in logs.values(): assert simplify(v) == 0, ("logarithm left", factor(v))
    return factor(simplify(out))

ok = lambda name, e: print(("ok   " if simplify(e) == 0 else "FAIL ") + name)
ok("I[1]", I(1, 0) - (a*b)**3*(a + 2*b)*(2*a + b)/144)
ok("I[(al+be)^-2]", I(1, 2) - (a*b)**3/12)
ok("I[(al-be)(al+be)^-2]", I(al - be, 2) - (a*b)**3*(a - b)/36)
ok("I[al be (al+be)^-2]", I(al*be, 2) - (a*b)**4/72)
u2 = (b - a)/3; D3 = (a*b)**3
i0 = I((al + be)**2, 0)/D3; i2 = I((2*u2 + al - be)**2, 0)/D3; i4 = I(expand((2*u2 + al - be)**4), 2)/D3
ok("i0", i0 - (10*(a**4 + b**4) + 35*a*b*(a**2 + b**2) + 49*a**2*b**2)/1800)
ok("i2", i2 - (10*(a**4 + b**4) + 35*a*b*(a**2 + b**2) + 9*a**2*b**2)/16200)
ok("i4", i4 - (190*(a**4 + b**4) - 535*a*b*(a**2 + b**2) + 771*a**2*b**2)/48600)
# Theta_eps(1,tau) = 90/sqrt2 (i0/2 + 3 tau^2 i2 - (3/2) tau^4 i4)/(a+b)^3 with a+b = sqrt2 c, ab = (1-4S^2)/2, c^2 = 1-S^2
p, s1 = symbols("p s1")
def sym(e):
    """symmetric polynomial of degree 4 in a, b through s1 = (a+b)^2 = 2(1-S^2), p = ab = (1-4S^2)/2"""
    e = expand(e); P = Poly(e, a, b); c4 = P.coeff_monomial(a**4); c3 = P.coeff_monomial(a**3*b); c2 = P.coeff_monomial(a**2*b**2)
    return expand((c4*(s1**2 - 4*p*s1 + 2*p**2) + c3*p*(s1 - 2*p) + c2*p**2).subs({s1: 2*(1 - S**2), p: (1 - 4*S**2)/2}))
Th = Q(90, 2)*sqrt(2)*(sym(i0)/2 + 3*tau**2*sym(i2) - Q(3, 2)*tau**4*sym(i4))/(2*sqrt(2))      # times c^(-3)
c3 = series((1 - S**2)**Q(-3, 2), S, 0, 6).removeO()
def co(e, k): return expand(expand(e)*c3).coeff(S, k)
def L(e): return co(e, 0) - Q(260, 729)*co(e, 2) + Q(8, 243)*co(e, 4)
ok("f0", co(Th, 0) - (139 + 66*tau**2 - 9*tau**4)/640)
ok("f2", co(Th, 2) - (-7 + 342*tau**2 - 483*tau**4)/1280)
ok("f4", co(Th, 4) - (53 - 1218*tau**2 - 18743*tau**4)/5120)
ok("L(Theta) = 160/729", L(Th) - Q(160, 729))
A = Q(5, 48)*(3 - 4*S**2)*z**2 + (1 - 4*S**2)*eta**2*z + 80*S**4*eta**4
ok("L(A) = 640/2187 (z+3eta^2)^2", L(A) - Q(640, 2187)*(z + 3*eta**2)**2); ok("L(A) = L(P)", Q(3, 32)*Q(640, 2187) - Q(1, 8)*Q(160, 729))
# F(u_eps) = -sin 3 eps = -(3S - 4S^3); L is l_4: 1, -4, 8/3 on 1, F^2, F^4
F2 = expand((3*S - 4*S**3)**2)
def L0(e): e = expand(e); return e.coeff(S, 0) - Q(260, 729)*e.coeff(S, 2) + Q(8, 243)*e.coeff(S, 4)
ok("L = l_4", (L0(F2) + 4)**2 + (L0(expand(F2**2)) - Q(8, 3))**2)
A0, J = symbols("A0 J")
ok("L(N)", L(2*h**2*A0*S**2 + 5*J*S**4) - Q(8, 729)*(-56*h**2*A0 + 15*J))
ok("fourth powers", 16*eta**4 - (2*eta - h)**4 - (32*h*eta**3 - h**2*((h - 4*eta)**2 + 8*eta**2)))
ok("Taylor remainder of f", (lambda f: f(tau) - f(sig) - (tau - sig)*diff(f(sig), sig) - (tau - sig)**2*(66 - 9*(tau**2 + 2*tau*sig + 3*sig**2))/640)(lambda x: (139 + 66*x**2 - 9*x**4)/640))
# (z^5 eta)', (z^5 eta^3 xi^-2)' with z = xi^2 - 3 eta^2, xi' = x1
x1 = symbols("x1"); Z = xi**2 - 3*eta**2; d = lambda e: diff(e, eta) + diff(e, xi)*x1
ok("33 S2", d(Z**5*eta) - Z**4*xi**2*(1 + 10*x1*(eta/xi) - 33*(eta/xi)**2))
ok("39 S4", d(Z**5*eta**3/xi**2) - Z**4*xi**2*(3*(eta/xi)**2 - 39*(eta/xi)**4 + x1*(8*(eta/xi)**3 + 6*(eta/xi)**5)))
ok("om", d(Z)/2 + 4*eta - (xi*x1 + eta))
print("33*2/25 =", 33*Q(2, 25), "> 1 + 2 sqrt(2/3):", Q(33*2, 25) > 1 + 2*sqrt(Q(2, 3)), "; 37/7 > 3 + 8/sqrt21:", Q(37, 7) > 3 + 8/sqrt(21), "; 2/133 < 1/64:", Q(2, 133) < Q(1, 64))
print("35/3888 < 3/320:", Q(35, 3888) < Q(3, 320), float(Q(35, 3888)/Q(3, 320)))

print("--- tests of the formulas (not used in the proof)")
from sympy import pi, factorial, cos as Cos, Symbol
B12 = {a: 3, b: 5}                                                    # b1 = 3, b2 = 5
def mom(k, num=True):
    """E (law of Lemma 9.1)^k for general xi, eta; b1 = a, b2 = b"""
    from sympy import binomial
    E = {0: 1, 2: Q(1, 5), 4: Q(3, 35)}; X, el = symbols("X el")      # X = xi/sqrt2, el = l
    r = 0
    for j in range(0, k + 1, 2):
        r += binomial(k, j)*E[j]*X**j*(-el)**(k - j)*I(expand((al + be)**(j + 1)*(2*u2 + al - be)**(k - j)), 0)
    return expand(120*r/(a*b*(a + b))**3).subs({X: xi/sqrt(2), el: sqrt(Q(3, 2))*eta})
nu = (2*a**2 + 2*a*b + 2*b**2)/3                                      # |u|^2
u1, u3 = u2 + a, u2 - b; lam = [xi/sqrt(2) - eta/sqrt(6), 2*eta/sqrt(6), -xi/sqrt(2) - eta/sqrt(6)]
ok("|u|^2", u1**2 + u2**2 + u3**2 - nu)
ok("mass 1", mom(0) - 1); ok("mean 0", mom(1)); ok("second moment |u|^2|x|^2/14", mom(2) - nu*(xi**2 + eta**2)/14)
t3 = expand((u1**3 + u2**3 + u3**3)*sum(l**3 for l in lam)); r3 = simplify(mom(3)/t3); print("   third moment / (tr u^3 tr x^3) =", r3)
ok("fourth moment 3|u|^4|x|^4/(14 16)", mom(4) - Q(3, 224)*nu**2*(xi**2 + eta**2)**2)
# unit ball: z = 1 - 4 eta^2, eta in [-1/2, 1/2]; k from vol B^14 = pi^7/5040 = k pi/448
k14 = Q(448, 5040)*pi**6; tt = symbols("tt"); zz = 1 - 4*eta**2
G = expand(Q(5, 48)*(3 - 4*S**2)*zz**6 - (2*tt**2 + 4*eta*tt*S - (1 - 4*S**2)*eta**2)*zz**5 + 5*(tt + 2*eta*S)**4*zz**4)
lhs = expand(3*k14/32*integrate(G, (eta, -Q(1, 2), Q(1, 2)))*c3); k13 = Q(2**7, 135135)*pi**6
rhs = k13*(1 - Q(13, 2)*tt**2 + Q(143, 8)*tt**4)
D = expand(lhs - rhs); bad = [c for (i, j), c in Poly(D, S, tt).terms() if i + j <= 4 and simplify(c) != 0]
print("ok   (9.7) for the unit ball" if not bad else "FAIL (9.7) for the unit ball", bad)
X2 = 1 - eta**2; ok("P_K(q) for the unit ball", k14/8*integrate(expand(zz**4*(139*X2**2 + 66*eta**2*X2 - 9*eta**4)/640), (eta, -Q(1, 2), Q(1, 2))) - k13)
# the inequalities of the last proof for random polygons xi(eta) = min(a_i + s_i eta), |s_i| <= 1/sqrt3 (numerical, a test), k = 1
import numpy as np
f0 = np.polynomial.Polynomial([139/640, 0, 66/640, 0, -9/640]); d0 = f0.deriv(); gx, gw = np.polynomial.legendre.leggauss(30); rng = np.random.default_rng(1); r3 = 1/np.sqrt(3); W1 = W2 = W3 = W4 = 0; err = 0
for trial in range(3000):
    m = rng.integers(1, 6); sl = rng.uniform(-r3, r3, m)*.9999; ai = rng.uniform(1, 1 + rng.choice([.05, .3, 1.5]), m)
    ends = [max(-A/(s + np.sqrt(3)) for A, s in zip(ai, sl)), min(A/(np.sqrt(3) - s) for A, s in zip(ai, sl))]
    br = [*ends] + [(ai[j] - ai[i])/(sl[i] - sl[j]) for i in range(m) for j in range(i)]; br = np.array(sorted(c for c in br if ends[0] <= c <= ends[1]))
    e = np.concatenate([(p0 + p1)/2 + (p1 - p0)/2*gx for p0, p1 in zip(br, br[1:])]); w = np.concatenate([(p1 - p0)/2*gw for p0, p1 in zip(br, br[1:])])
    T0 = ai[:, None] + sl[:, None]*e; x = T0.min(axis=0); dx = sl[T0.argmin(axis=0)]; zz = x*x - 3*e*e; om = x*dx + e; J1 = lambda g: float(np.sum(w*g))
    Z = J1(zz**5); hh = J1(e*zz**5)/Z; JJ = J1(zz**4*((2*e - hh)**4 - 16*e**4)); B = 56*hh**2*Z - 15*JJ; D0 = J1(x**2*zz**4*om**2); sg, ta = e/x, -dx
    PA = J1(x**4*zz**4*(f0(ta) - f0(sg) - (ta - sg)*d0(sg)))/8
    B2 = 80*hh**2*Z + 120*hh*J1(zz**4*om*e**2) - 15*hh**2*J1(zz**4*((hh - 4*e)**2 + 8*e**2)); err = max(err, abs(B - B2)/(abs(B) + 1e-9*Z))
    W1 = max(W1, B/972/PA); W2 = max(W2, 3/320*D0/PA); W3 = max(W3, B/(35/4*D0)); W4 = max(W4, 64*J1(zz**4*e**4/x**2)/Z)
print(f"3000 random polygons: (9.13) error {err:.0e}; maxima of B/(972 (P-A)(q)) = {W1:.3f}, (3/320) D/(P-A)(q) = {W2:.3f}, B/(35/4 D) = {W3:.3f}, 64 int z^4 eta^4/xi^2 / Z = {W4:.3f} (all have to be <= 1)")
assert max(W1, W2, W3, W4) <= 1
