# Curated by Paata Ivanisvili
"""Exact checks for constructor_A3.md, Section 3 (rational arithmetic, all d = 7,...,16).
g(z) = sum of monomials z^{2j} (random rational coefficients); then x_i = A_{d-2i} g is a polynomial, A_d S^{2n} = mu_{2n} S^{2n}, B_d S^{2n} = S^{2n}/mu_{2n}.
(1) theta x_i = r_i (x_{i+1}-x_i);  (2) prod(1+theta/r_i)(x_0-c)^2 = P(x-c) with P built by the recursion of the text, and P(y)=2 y_0 y_beta + P_1(y_0..y_{beta-1});
(3) B_d V_d(g) = W^2 - Gamma[g], Gamma from its definition: even d by (1+theta), odd d by the integral with k'(tau) (integrated term by term, exactly);
(4) the second form of Gamma for odd d in part (c);  (5) prod(1+theta/r_i) q = q^{beta+1} for odd d."""
import random
from fractions import Fraction as Q
import sympy as sp
random.seed(5)
S, c = sp.symbols('S c')
R = lambda f: sp.Rational(f.numerator, f.denominator)
def mu(d, n):                                          # E t^{2n} for the density c_d(1-t^2)^{(d-4)/2}: (1/2)_n/((d-1)/2)_n
    r = Q(1)
    for i in range(n): r *= Q(2*i+1, d-1+2*i)
    return r
A = lambda d, p: sum(co*R(mu(d, e//2))*S**e for (e,), co in sp.Poly(p, S).terms())
Bd = lambda d, p: sum(co/R(mu(d, e//2))*S**e for (e,), co in sp.Poly(p, S).terms())
th = lambda p: S*sp.diff(p, S)
for d in range(7, 17):
    j0 = 4 if d % 2 == 0 else 3; beta = (d-j0)//2; r = [d-3-2*i for i in range(beta)]
    g = sum(R(Q(random.randint(-9, 9), random.randint(1, 5)))*S**(2*j) for j in range(4))
    x = [sp.expand(A(d-2*i, g)) for i in range(beta+1)]
    assert all(sp.expand(th(x[i])-r[i]*(x[i+1]-x[i])) == 0 for i in range(beta))
    y = sp.symbols('y0:%d' % (beta+1)); P = y[0]**2
    for k in range(beta):                              # (1+theta/r_k) acts on polynomials in y by theta y_i = r_i(y_{i+1}-y_i)
        P = sp.expand(P+sum(sp.diff(P, y[i])*r[i]*(y[i+1]-y[i]) for i in range(k+1))/r[k])
    P1 = sp.expand(P-2*y[0]*y[beta]); assert not P1.has(y[beta])
    lhs = (x[0]-c)**2
    for k in range(beta): lhs = sp.expand(lhs+th(lhs)/r[k])
    Pc = sp.expand(P.subs({y[i]: x[i]-c for i in range(beta+1)}, simultaneous=True)); assert sp.expand(lhs-Pc) == 0
    W2 = sp.expand((g-x[0])**2); V = sp.expand(A(d, sp.expand(g**2))-x[0]**2)
    if d % 2 == 0:
        G = sp.expand((Pc+th(Pc)).subs(c, x[0]))
        D = sp.symbols('D1:%d' % (beta+1))             # quadratic form in x_i-x_0: homogeneous of degree 2 and without g
        T = sp.expand(P+sum(sp.diff(P, y[i])*r[i]*(y[i+1]-y[i]) for i in range(beta)))
        G2 = T.subs({y[0]: 0, **{y[i]: x[i]-x[0] for i in range(1, beta+1)}}, simultaneous=True); assert sp.expand(G-G2) == 0
    else:                                              # int_0^1 (1-tau^{2n}) k'(tau) dtau = 1/mu_{2n}(3)-1, because B S^{2n} = S^{2n}/mu_{2n}(3)
        G = sp.expand(sum(co*(1/R(mu(3, e//2)))*S**e for (e,), co in sp.Poly(Pc, S).terms()).subs(c, x[0]))
        B3 = lambda p: Bd(3, sp.expand(p)); sub = {y[i]: x[i] for i in range(beta+1)}
        last = 2*(B3(x[0]*x[beta])-x[0]*B3(x[beta]))   # = 2 int (x_0(S)-x_0(S tau)) x_beta(S tau) k' dtau
        assert sp.expand(G-(x[0]**2+B3(P1.subs(sub, simultaneous=True))+last)) == 0
        q = 1/(1-S**2); t = q
        for k in range(beta): t = sp.simplify(t+th(t)/r[k])
        assert sp.simplify(t-q**(beta+1)) == 0
    assert sp.expand(Bd(d, V)-(W2-G)) == 0
    print("d=%2d: j0=%d beta=%d r=%s  P=%s" % (d, j0, beta, r, P if d < 10 else "..."))
# the numbers 1/mu_{2n}(3): int_0^1 (1-tau^{2n}) tau (1-tau^2)^{-3/2} dtau, compared numerically
import mpmath as mp
print(max(abs(mp.quad(lambda t: (1-t**(2*n))*t*(1-t*t)**(-1.5), [0, .5, .9, .99, 1])-(1/mp.mpf(mu(3, n).numerator)*mu(3, n).denominator-1)) for n in range(1, 8)))
print("all identities exact")
