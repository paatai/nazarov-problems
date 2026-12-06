"""Remark 6.4 (p > 2): the cube analogue fails for p in (2, 9/4).

(1) Symbolic (sympy): from H_nu(z) = z^nu (1 - nu(nu-1)/(2z^2)
    + nu(nu-1)(nu-2)(nu-3)/(8z^4) + O(z^-6)) derive, as z -> infinity,
       t = k H_{k-1}/H_k = (k/z)(1 + (k-1)/z^2 + O(z^-4)),
       F_k = H_{k+1}/H_k^{1+1/k} = 1 - (k+1)/(2z^2) - 7(k^2-1)/(8z^4) + O(z^-6),
    and then, for t -> 0,
       F_k(t) = 1 - p(p-1) t^2/2 + p(p-1)^2(2-p) t^4/8 + O(t^6),   p = 1 + 1/k,
    and for f = (1+a, 1-a) on {-1,1} (|grad f| = |a|):
       G(a) := (M_p(1+a,a) + M_p(1-a,a))/2 - 1 = p(p-1)(2-p)(8p-18) a^4/24 + O(a^6).
(2) Numerics (mpmath): G(a)/a^4 for small a, and the sign of G for p in (2, 9/4).
(3) For p in (2, 9/4): tau -> M_p(1, sqrt(tau)) is concave (hypothesis (iii) fails).
"""
import sympy as sp
import mpmath as mp
from bc_lib import Mp

# ---------------------------------------------------------------- (1) symbolic
k, u, t, a, p = sp.symbols('k u t a p', positive=True)


def E(nu):   # H_nu(z)/z^nu as a series in u = 1/z
    return 1 - nu * (nu - 1) / 2 * u ** 2 + nu * (nu - 1) * (nu - 2) * (nu - 3) / 8 * u ** 4


order = 6
t_of_u = sp.series(k * u * E(k - 1) / E(k), u, 0, order).removeO()
F_of_u = sp.series(E(k + 1) * sp.exp(-(1 + 1 / k) * sp.log(E(k))), u, 0, order).removeO()
e1 = sp.factor(sp.simplify(t_of_u.coeff(u, 3) / k))
f1 = sp.factor(sp.simplify(F_of_u.coeff(u, 2)))
f2 = sp.factor(sp.simplify(F_of_u.coeff(u, 4)))
print("(1) with u = 1/z: t = k u (1 + e1 u^2 + O(u^4)),  F_k = 1 + f1 u^2 + f2 u^4 + O(u^6)")
print("    e1 =", e1, "  [claim: k-1]  ok:", sp.simplify(e1 - (k - 1)) == 0)
print("    f1 =", f1, "  [claim: -(k+1)/2]  ok:", sp.simplify(f1 + (k + 1) / 2) == 0)
print("    f2 =", f2, "  [claim: -7(k^2-1)/8]  ok:", sp.simplify(f2 + 7 * (k ** 2 - 1) / 8) == 0)
# invert t = k u (1 + alpha u^2 + beta u^4): u = t/k + c3 t^3 + c5 t^5
c3, c5 = sp.symbols('c3 c5')
u_try = t / k + c3 * t ** 3 + c5 * t ** 5
eq = sp.expand(sp.series(t_of_u.subs(u, u_try), t, 0, order).removeO() - t)
sol = sp.solve([eq.coeff(t, 3), eq.coeff(t, 5)], [c3, c5], dict=True)[0]
u_of_t = u_try.subs(sol)
F_of_t = sp.expand(sp.series(F_of_u.subs(u, u_of_t), t, 0, order).removeO())
coef2 = sp.simplify(F_of_t.coeff(t, 2).subs(k, 1 / (p - 1)))
coef4 = sp.simplify(F_of_t.coeff(t, 4).subs(k, 1 / (p - 1)))
print("    F_k(t) = 1 + C2 t^2 + C4 t^4 + O(t^6) with")
print("    C2 =", sp.factor(coef2), "  [claim: -p(p-1)/2]  ok:",
      sp.simplify(coef2 + p * (p - 1) / 2) == 0)
print("    C4 =", sp.factor(coef4), "  [claim: p(p-1)^2(2-p)/8]  ok:",
      sp.simplify(coef4 - p * (p - 1) ** 2 * (2 - p) / 8) == 0)
print("    (C0 = 1 and no odd powers:", sp.simplify(F_of_t.coeff(t, 0) - 1) == 0,
      all(sp.simplify(F_of_t.coeff(t, j)) == 0 for j in (1, 3, 5)), ")")

Fser = 1 + coef2 * t ** 2 + coef4 * t ** 4
G = ((1 + a) ** p * Fser.subs(t, a / (1 + a)) + (1 - a) ** p * Fser.subs(t, a / (1 - a))) / 2 - 1
Gser = sp.expand(sp.series(G, a, 0, 6).removeO())
g2 = sp.simplify(Gser.coeff(a, 2))
g4 = sp.factor(sp.simplify(Gser.coeff(a, 4)))
print("    G(a) = g2 a^2 + g4 a^4 + O(a^6) with g2 =", g2, " and g4 =", g4)
print("    claim g4 = p(p-1)(2-p)(8p-18)/24  ok:",
      sp.simplify(g4 - p * (p - 1) * (2 - p) * (8 * p - 18) / 24) == 0)
print("    (the O(t^6) term of F_k only contributes O(a^6) to G)")

# ---------------------------------------------------------------- (2) numerics
mp.mp.dps = 40
print("\n(2) G(a)/a^4 = [(M_p(1+a,a) + M_p(1-a,a))/2 - 1]/a^4  versus  g4(p)")
print("%6s %9s %14s %14s %14s %14s" % ('p', 'k', 'a=0.05', 'a=0.01', 'a=0.002', 'g4(p)'))
for ps in ['1.5', '1.9', '2.05', '2.1', '2.2', '2.24', '2.26', '2.3', '2.5']:
    pp = mp.mpf(ps)
    m = Mp(pp)
    row = []
    for aa in ['0.05', '0.01', '0.002']:
        aa = mp.mpf(aa)
        Gv = (m.M(1 + aa, aa) + m.M(1 - aa, aa)) / 2 - 1
        row.append(Gv / aa ** 4)
    g4v = pp * (pp - 1) * (2 - pp) * (8 * pp - 18) / 24
    print("%6s %9s %14s %14s %14s %14s" % (ps, mp.nstr(m.k, 5), *[mp.nstr(v, 7) for v in row],
                                          mp.nstr(g4v, 7)))
print("    (G > 0 means E M_p(f,|grad f|) > (E f)^p: the cube inequality fails for this f)")

# ---------------------------------------------------------------- (3) concavity
print("\n(3) second differences of g(tau) = M_p(1, sqrt(tau)) on tau in [1e-4, 1e2] (max must be < 0)")
for ps in ['2.05', '2.1', '2.2', '2.24']:
    m = Mp(mp.mpf(ps))
    worst = -mp.inf
    e = mp.mpf(10) ** -5
    for j in range(61):
        tau = mp.mpf(10) ** (-4 + mp.mpf(j) / 10)
        g = lambda v: m.M(1, mp.sqrt(v))
        d2 = (g(tau * (1 + e)) - 2 * g(tau) + g(tau * (1 - e))) / (e * tau) ** 2
        worst = max(worst, d2)
    print("   p=%5s: max second difference quotient %s" % (ps, mp.nstr(worst, 4)))
