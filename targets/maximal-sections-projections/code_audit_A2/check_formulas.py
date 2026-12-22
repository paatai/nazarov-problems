"""Curated by Paata Ivanisvili

Audit A2: symbolic checks of single formulas of constructor_A2.md (each printed value should be 0).
"""
from sympy import symbols, Function, Rational, diff, simplify, expand, integrate, log, pi, cos, sin, gamma, sqrt

t, y, x, ta, r, m, e, S, a = symbols("t y x tau r m epsilon S a", positive=True)
k = (1 - t ** 2) ** Rational(-1, 2) - 1; k1 = diff(k, t)
print("k'(t) = t (1-t^2)^(-3/2):", simplify(k1 - t * (1 - t ** 2) ** Rational(-3, 2)))
print("(t k')'/2 - k' = (3/2) t^3 (1-t^2)^(-5/2)  [formula (7.2), d = 5]:", simplify(diff(t * k1, t) / 2 - k1 - Rational(3, 2) * t ** 3 * (1 - t ** 2) ** Rational(-5, 2)))
print("int_0^1 k dt/t = log 2:", simplify(integrate((1 / cos(a) - 1) / sin(a) * cos(a), (a, 0, pi / 2)) - log(2)))

H, G = Function("H")(y), Function("G")(y)
p = lambda F: F - y * diff(F, y); q = lambda F: p(F) + (1 - y ** 2) * diff(F, y, 2); X = lambda F: y * F + (1 - y ** 2) * diff(F, y)
N = lambda F: x * (1 - y ** 2) * p(F) ** 2 - (1 - x) * (ta - X(F)) ** 2
dN = diff(N(H + r * G), r).subs(r, 0).doit(); dq = diff(q(H + r * G), r).subs(r, 0).doit()
lhs = m * dN * q(H) + N(H) * dq; rhs = 2 * m * x * p(H) * q(H) * G + m * diff(N(H), y) * X(G) + N(H) * diff(X(G), y)
print("(F4), all m: d/dr[N^m q] = 2 m x N^(m-1) p q G + d/dy[N^m X_G], divided by N^(m-1):", simplify(expand(lhs - rhs)))
print("X_H' = q_H:", simplify(diff(X(H), y) - q(H)), "  p_H = -y^2 (H/y)':", simplify(p(H) + y ** 2 * diff(H / y, y)), "  p_H' = -y H'':", simplify(diff(p(H), y) + y * diff(H, y, 2)))

# Lemma 2, second formula: H = 1 + e F, F - y F' = w/(d-1); tau = e * mg, mg = mean of g; N_H at y = S = sqrt(x) to first order in e, with F' = g
F = Function("F")(y); mg = symbols("m_g")
NN = N(1 + e * F).subs(ta, e * mg).subs(x, y ** 2)
first = diff(NN, e).subs(e, 0).doit()
print("Lemma 2: N_H(S) = -2 e S (1-S^2) (F'(S) - mean) + O(e^2):", simplify(expand(first + 2 * y * (1 - y ** 2) * (diff(F, y) - mg))), "  N_1 at y = S:", simplify(NN.subs(e, 0)))
z = symbols("z"); print("N_1 = x - (y-(1-x) tau)^2 - x (1-x) tau^2:", simplify(expand(x * (1 - y ** 2) - (1 - x) * (ta - y) ** 2 - (x - (y - (1 - x) * ta) ** 2 - x * (1 - x) * ta ** 2))))
# (7.1): S d/dS of c_d S^(3-d) (S^2-z^2)^((d-4)/2) and the constants
d = symbols("d", positive=True); K = S ** (3 - d) * (S ** 2 - z ** 2) ** ((d - 4) / 2)
c = lambda n: 2 * gamma((n - 1) / 2) / (sqrt(pi) * gamma((n - 2) / 2))
val = c(d) * (K + S * diff(K, S) / (d - 3)) / (c(d - 2) * S ** (5 - d) * (S ** 2 - z ** 2) ** ((d - 6) / 2))
print("(7.1) kernels, d = 6, 7, 8:", [simplify(val.subs(d, n) - 1) for n in (6, 7, 8)], "; for d = 5 numerically at S = 0.7, z = 0.3:", float(val.subs({d: 5, S: 0.7, z: 0.3}) - 1))
