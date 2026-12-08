"""Symbolic test of the order-delta^5 solvability condition for the R_{pi/2} ansatz at beta = pi/4.

Exact equation (constructor_A.md, Prop 4):  Q(v,w) := P(v+w) - P(v-w) = 0, where
P(u) = sum_{n>=1} (1/n!) d^{n-1}/dtheta^{n-1} [B_n(u)],  B_n(s) = int_0^s A(t)^n dt,  A(t) = 2 arctan(1+t) - pi/2.
Ansatz v = d^2 v2 + d^4 v4, w = d w1 + d^3 w3.  Order d^3 gives v2 = -(a2/(3k)) w1^2 - (k/2) w1 w1'.
Order d^5:  2 k w1 v4 + [terms] = 0; it is solvable with smooth v4 iff [terms] vanishes where w1 = 0.
We compute [terms] as a differential polynomial in the jet (w1, w1', w1'', ...) and (w3, w3', ...), and set w1 = 0.
"""
import sympy as sp

th, d, t = sp.symbols('theta delta t')
w1 = sp.Function('w1')(th)
w3 = sp.Function('w3')(th)
v4 = sp.Function('v4')(th)

A = sp.series(2 * sp.atan(1 + t) - sp.pi / 2, t, 0, 6).removeO()
kap = A.coeff(t, 1)
a2 = A.coeff(t, 2)
print("kappa =", kap, " a2 =", a2)

NMAX = 5
B = {}
for n in range(1, NMAX + 1):
    B[n] = sp.integrate(sp.expand(sp.series(A ** n, t, 0, 6).removeO()), (t, 0, t))
    B[n] = sp.expand(sum(B[n].coeff(t, j) * t ** j for j in range(0, 6)))

v2 = -(a2 / (3 * kap)) * w1 ** 2 - (kap / 2) * w1 * sp.diff(w1, th)
v = d ** 2 * v2 + d ** 4 * v4
w = d * w1 + d ** 3 * w3


def P(u):
    tot = 0
    for n in range(1, NMAX + 1):
        Bn = B[n].subs(t, u)
        Bn = sp.series(sp.expand(Bn), d, 0, 6).removeO()
        tot += sp.diff(Bn, th, n - 1) / sp.factorial(n)
    return sp.expand(tot)


Q = sp.expand(P(v + w) - P(v - w))
Q = sp.series(Q, d, 0, 6).removeO()
Q3 = sp.simplify(Q.coeff(d, 3))
print("order 3 (should be 0):", Q3)
Q5 = sp.expand(Q.coeff(d, 5))

# jet substitution: w1 -> 0, derivatives -> symbols
J = sp.symbols('W0:8')
K3 = sp.symbols('Z0:8')
rep = {}
for k in range(7, 0, -1):
    rep[sp.Derivative(w1, (th, k))] = J[k]
    rep[sp.Derivative(w3, (th, k))] = K3[k]
Q5j = Q5.subs(rep).subs({w1: J[0], w3: K3[0]})
Q5j = sp.expand(Q5j)
coef_v4 = sp.simplify(sp.diff(Q5j, sp.Symbol('dummy')))
obstr = sp.expand(Q5j.subs(J[0], 0))
obstr = obstr.subs(v4.subs({}), 0)
obstr = sp.expand(obstr)
print("order-5 bracket at a zero of w1 (as a polynomial in the jet):")
print(sp.factor(obstr))
