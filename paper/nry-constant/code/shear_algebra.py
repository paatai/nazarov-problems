"""Symbolic verification of the algebraic identities of the alternative argument (Remark 8.3 of the paper).

Generators of the cone C of nonnegative concave nondecreasing functions on
[-1,0]:  1  and  h_s(t) = 1 + min(t,s), s in (-1,0].
G_l(p) = -p l(p) + int_{-1}^p l - int_p^0 l.
Certificate: R_p(g) = M(g) - (p/2 - kappa) A(g) + eta G_g(p) >= 0.
"""
import sympy as sp

t, s, p, q, eta, K, x = sp.symbols('t s p q eta kappa x', real=True)


def A_(f, lo=-1, hi=0):
    return sp.integrate(f, (t, lo, hi))


# h_s for s <= p and s >= p, piecewise integration
A_h = sp.simplify(A_(1 + t, -1, s) + A_(1 + s, s, 0))
M_h = sp.simplify(A_(t * (1 + t), -1, s) + A_(t * (1 + s), s, 0))
print("A(h_s) =", sp.factor(A_h), "  M(h_s) =", sp.factor(M_h))
assert sp.simplify(A_h - (1 - s**2) / 2) == 0
assert sp.simplify(M_h + (1 + s**3) / 6) == 0

# G_{h_s}(p): case s <= p
G_le = -p * (1 + s) + (A_(1 + t, -1, s) + A_(1 + s, s, p)) - A_(1 + s, p, 0)
# case s >= p
G_ge = -p * (1 + p) + A_(1 + t, -1, p) - (A_(1 + t, p, s) + A_(1 + s, s, 0))
print("G_{h_s}(p), s<=p:", sp.factor(G_le))
print("G_{h_s}(p), s>=p:", sp.factor(G_ge))
assert sp.simplify(G_le - (1 + s) * (p + sp.Rational(1, 2) - s / 2)) == 0
assert sp.simplify(G_ge - (p + sp.Rational(1, 2) + s**2 / 2)) == 0
G_one = -p * 1 + A_(1, -1, p) - A_(1, p, 0)
assert sp.simplify(G_one - (1 + p)) == 0

# G_l(-1/2) >= 0 on generators (=> p*(l) <= -1/2)
print("G_{h_s}(-1/2), s>=-1/2:", sp.simplify(G_ge.subs(p, -sp.Rational(1, 2))))
print("G_{h_s}(-1/2), s<=-1/2:", sp.factor(G_le.subs(p, -sp.Rational(1, 2))))

# certificate pieces with q = p/2 - kappa
R_one = -sp.Rational(1, 2) - q + eta * (1 + p)
R_le = -(1 + s**3) / 6 - q * (1 - s**2) / 2 + eta * (1 + s) * (p + sp.Rational(1, 2) - s / 2)
R_ge = -(1 + s**3) / 6 - q * (1 - s**2) / 2 + eta * (p + sp.Rational(1, 2) + s**2 / 2)
r1 = sp.cancel(R_le / (1 + s))
print("r1(s) =", sp.expand(r1), "  (coefficient of s^2:", sp.Poly(sp.expand(r1), s).coeff_monomial(s**2), ")")
assert sp.simplify(r1.subs(s, -1) - R_one) == 0
# R_ge as cubic: -s^3/6 + (q+eta)/2 s^2 + c0
c0 = -sp.Rational(1, 6) - q / 2 + eta * (p + sp.Rational(1, 2))
assert sp.simplify(R_ge - (-s**3 / 6 + (q + eta) / 2 * s**2 + c0)) == 0
w = sp.symbols('w')
cub = -s**3 / 6 + w / 2 * s**2 + c0
assert sp.simplify(cub.subs(s, 2 * w) - (c0 + sp.Rational(2, 3) * w**3)) == 0

# eta = 0 regime: q <= -1/2 lower bound
lowb = -(1 + s**3) / 6 + (1 - s**2) / 4
assert sp.simplify(lowb - (1 + s)**2 * (1 - 2 * s) / 12) == 0

# eta = eta0 regime in variable x = 1+p
sub = {p: x - 1, q: (x - 1) / 2 - K, eta: sp.Rational(1, 2) - K / x}
assert sp.simplify(R_one.subs(sub)) == 0
c0x = sp.simplify(c0.subs(sub))
wx = sp.simplify((q + eta).subs(sub))
print("c0(x) =", c0x, "   w(x) = q+eta =", wx)
assert sp.simplify(c0x - (-sp.Rational(1, 6) + x / 4 - K / 2 + K / (2 * x))) == 0
assert sp.simplify(wx - (x / 2 - K - K / x)) == 0
R2p = sp.simplify(R_ge.subs(s, p).subs(sub))
print("R2(p) =", sp.factor(R2p))
assert sp.simplify(R2p - x * (x**2 / 12 + K * (1 - x) / 2)) == 0
Psi = c0x + sp.Rational(2, 3) * wx**3
Ppoly = (x**2 - 2 * K * x - 2 * K)**3 + 3 * x**4 - (2 + 6 * K) * x**3 + 6 * K * x**2
assert sp.simplify(12 * x**3 * Psi - Ppoly) == 0
print("12 x^3 Psi(x) == P(x): OK")
# boundary of regimes: 2w = p  <=>  x = 2k/(1-2k)
print("2w - (x-1) =", sp.simplify(2 * wx - (x - 1)))

# Sturm count of positive roots of the sextic
k = sp.symbols('k')
S = sp.Poly(360*k**6 + 1992*k**5 + 3876*k**4 - 1890*k**3 + 129*k**2 + 34*k - 3, k)
print("number of real roots in (0, oo):", S.count_roots(0, None),
      "  in (0, 1/2):", S.count_roots(0, sp.Rational(1, 2)))
print("real roots:", [sp.N(r, 30) for r in S.real_roots()])
print("S(1/12) =", S.eval(sp.Rational(1, 12)), " S(1/11) =", S.eval(sp.Rational(1, 11)))
