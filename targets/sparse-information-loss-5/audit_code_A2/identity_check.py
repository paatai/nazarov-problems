# Curated by Paata Ivanisvili
# Symbolic check of the identities (2.1), (2.5), (2.6), (2.10) of constructor_A2.md.
# U, h are arbitrary functions of (x,t); Phi is an arbitrary function of (P,V).
# We verify that the two sides of (2.6) differ by an exact divergence (which gives E_1).
import sympy as sp

x, t, eps = sp.symbols('x t epsilon', real=True)
U = sp.Function('U')(x, t)
h = sp.Function('h')(x, t)
p1, v1 = sp.symbols('p1 v1')
Phi = sp.Function('Phi')

P = -sp.diff(U, t)
V = -sp.diff(U, x)
Q = sp.diff(U, x, 2) + sp.diff(U, t, 2)
s = t - eps

print('(2.1):', sp.simplify(sp.diff(V, t) - sp.diff(P, x)), sp.simplify(sp.diff(P, t) + sp.diff(V, x) + Q))


def at(expr):
    return expr.subs({p1: P, v1: V}, simultaneous=True).doit()


def test(phi):
    """phi: explicit expression in p1, v1"""
    PhiF = at(phi)
    lap = sp.diff(PhiF, x, 2) + sp.diff(PhiF, t, 2)
    fP, fV = at(sp.diff(phi, p1)), at(sp.diff(phi, v1))
    fPP, fVV = at(sp.diff(phi, p1, 2)), at(sp.diff(phi, v1, 2))
    fPV = at(sp.diff(phi, p1, v1))
    Px, Pt = sp.diff(P, x), sp.diff(P, t)
    grad2 = Px**2 + Pt**2
    e25 = (fPP + fVV)*grad2 + fVV*(2*Q*Pt + Q**2) - 2*fPV*Q*Px - fP*sp.diff(Q, t) - fV*sp.diff(Q, x)
    ok25 = sp.simplify(sp.expand(lap - e25)) == 0
    rhs = s*h*(fPP + fVV)*(grad2 + Q*Pt) + Q*(h*fP + s*(sp.diff(h, t)*fP + sp.diff(h, x)*fV))
    div = -sp.diff(s*h*Q*fP, t) - sp.diff(s*h*Q*fV, x)
    ok26 = sp.simplify(sp.expand(s*h*lap - rhs - div)) == 0
    return ok25, ok26


a, b, c, d, e, f, g = sp.symbols('a b c d e f g')
# generic cubic polynomial Phi: all second-order jets are independent, so this is a complete test
phi = a*p1**2 + b*p1*v1 + c*v1**2 + d*p1**3 + e*p1**2*v1 + f*p1*v1**2 + g*v1**3 + p1 + 3*v1
print('generic polynomial Phi (2.5),(2.6):', test(phi))

# (2.10): H = p log(|F|/p^m), Laplace p = 0
m = sp.symbols('m', positive=True)
pp = sp.Function('p', positive=True)(x, t)
L = sp.Function('L')(x, t)      # L = log|F|
H = pp*(L - m*sp.log(pp))
lapH = sp.diff(H, x, 2) + sp.diff(H, t, 2)
lapH = lapH.subs(sp.Derivative(pp, (t, 2)), -sp.Derivative(pp, (x, 2)))
rhs = 2*(sp.diff(pp, x)*sp.diff(L, x) + sp.diff(pp, t)*sp.diff(L, t)) + pp*(sp.diff(L, x, 2) + sp.diff(L, t, 2)) \
    - m*(sp.diff(pp, x)**2 + sp.diff(pp, t)**2)/pp
print('(2.10):', sp.simplify(sp.expand(lapH - rhs)) == 0)

# exponents in the proof of Theorem 2
mm, q = sp.symbols('m p', positive=True)
kap = 2/(2*mm*q + q - 2)
print('1/p - kappa (mp-1)/p = kappa/2:', sp.simplify(1/q - kap*(mm*q - 1)/q - kap/2) == 0)
# continuity of gamma, beta at p = 2 and the limit p -> 1
for M in (2, 3, 5):
    gam = lambda P: max(sp.Rational(1)/(M*P + P/(P - 1)), sp.Rational(1)/(2*M*P + P - 2))
    bet = lambda P: 1 + max(sp.Rational(1)/(M - 1 + P/(P - 1)), sp.Rational(1)/(2*M))
    print('m =', M, 'gamma(2) =', gam(sp.Integer(2)), '; 1/(2m+2) =', sp.Rational(1, 2*M + 2),
          '; beta(2)-1 =', bet(sp.Integer(2)) - 1, '; 1/(m+1) =', sp.Rational(1, M + 1),
          '; gamma(1.0001) ~', sp.N(gam(sp.Rational(10001, 10000)), 6), '; 1/(2m-1) =', sp.N(sp.Rational(1, 2*M - 1), 6))
