"""Symbolic check of the vertex-sum identity on the unit circle (conj u = 1/u):
 sum_cyc Re[K(u1-u2) conj K(u1-u3)] = (|u1+u2+u3|^2 - 2)/2   and   sum_cyc Re[C(u1-u2) conj C(u1-u3)] = 1/2."""
import sympy as sp
u1, u2, u3 = sp.symbols('u1 u2 u3', nonzero=True)
cj = {u1: 1/u1, u2: 1/u2, u3: 1/u3}
def conj(e): return e.subs(cj, simultaneous=True)
K = lambda a, b: conj(a - b) / (a - b)**2
C = lambda a, b: 1 / (a - b)
def vsum(k):
    t = k(u1, u2) * conj(k(u1, u3)) + k(u2, u3) * conj(k(u2, u1)) + k(u3, u1) * conj(k(u3, u2))
    return (t + conj(t)) / 2
S = u1 + u2 + u3
rhsK = (S * conj(S) - 2) / 2
print("K identity residual:", sp.simplify(sp.together(vsum(K) - rhsK)))
print("Cauchy identity residual:", sp.simplify(sp.together(vsum(C) - sp.Rational(1, 2))))
