# Checks for constructor_A.md.  Nothing here is part of a proof.
# (1) exact arithmetic for the quartic of Section 5;  (2) Lemma 3 and the product step for explicit bodies in R^1, R^2;
# (3) Lemma 4 for the bodies (1-tau)M_n + tau B in the limit n -> infinity;  (4) the functional Theta of Proposition 4.
import numpy as np, sympy as sp
from math import gamma, pi, e, sqrt
al, be = sp.Rational(14, 25), sp.Rational(7, 25); s, x = sp.symbols('s x')
T = sp.expand(((126*s**2-192*s)/350+3*s-2).subs(s, 1+x)); P = sp.expand(T**2-x*(7+10*x-x**2))
assert T == sp.Rational(9, 25)*x**2+sp.Rational(111, 35)*x+sp.Rational(142, 175)
assert P == sp.Rational(81, 625)*x**4+sp.Rational(2873, 875)*x**3+sp.Rational(19667, 30625)*x**2-sp.Rational(11351, 6125)*x+sp.Rational(20164, 30625)
assert sp.Poly(P, x).count_roots(0, 1) == 0 and P.subs(x, 0) > 0
assert al**2+2*al*be+2*al+2*be-2 == sp.Rational(192, 625) and be*(1-be) == sp.Rational(126, 625)
print('(1) quartic positive on [0,1]; 14 sqrt2/25 =', float(al*sp.sqrt(2)))

V = [(2/sqrt(3)*np.cos(a), 2/sqrt(3)*np.sin(a)) for a in (pi/2, pi/2+2*pi/3, pi/2+4*pi/3)]      # Reuleaux triangle of width 2
def F2(X, Y):
    D = [np.hypot(X-a, Y-b) for a, b in V]; F = np.maximum.reduce(D)
    for (a, b), d in zip(V, D):
        c = ((X-a)*a+(Y-b)*b)/np.hypot(a, b); F = np.where((c >= np.cos(pi/6)*d) & (d > 0), 2+d, F)
    return F
g = np.linspace(-9, 9, 2401); h = g[1]-g[0]; X, Y = np.meshgrid(g, g); F = F2(X, Y); vol = (F <= 2).sum()*h*h
print('(2) area', vol, 'exact', 2*(pi-sqrt(3)))
best = min(((np.exp(t*(2-F))).sum()*h*h/vol, t) for t in np.linspace(.2, 6, 59)); print('    n=2: min_t int exp(t(2-F))/Vol = %.3f at t=%.2f  (Lemma 3: <= 16)' % best)
# product step for k = 2, n = 1: K=[-1,1], P = square of side sqrt2, completions lie in {|y1|+|y2| <= 2}/sqrt2, area 4
print('    n=1,k=2: Vol W <=', 4, ' bound (8n)^k Vol(K)^k k^{-nk/2} =', 64*4/2)

ca, sa = np.cos(np.linspace(0, pi/2, 20001)), np.sin(np.linspace(0, pi/2, 20001))
HM = np.where(sa >= ca, 2-np.sqrt(2)*sa, np.sqrt(2)*ca)                    # support function of the example of the source, |w_+| = ca, |w_-| = sa
for tau in (0, .1, .2, .4, .7, 1):
    u = np.array([1, -1])/sqrt(2); p = (1-tau)*np.array([sqrt(2), 0])+tau*u; S = .56*u+.28*p
    d = (max(S[0], 0)*ca+max(-S[1], 0)*sa-(1-tau)*HM-tau).max(); assert d <= 0
    print('(3) tau=%.1f |p|^2=%.3f  max(<S,w>-h(w)) = %.4f <= 0' % (tau, p@p, d))

f = lambda t: np.log((np.exp(t*(4-F**2))).sum()*h*h); t = min(np.linspace(.2, 2, 181), key=f)
print('(4) Theta(Reuleaux triangle) = %.4f' % sqrt(np.exp(f(t))/(pi*e)))
