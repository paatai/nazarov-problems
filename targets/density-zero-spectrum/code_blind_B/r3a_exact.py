"""Exact checks for R3(a): theta = (5+sqrt29)/2, theta' = (5-sqrt29)/2 = -1/theta.

(i)  theta^m + theta'^m is an integer (L_0 = 2, L_1 = 5, L_{m+1} = 5 L_m + L_{m-1}).
(ii) mu = |theta'| = 1/theta, s = mu/(1-mu), and s + mu = mu(2-mu)/(1-mu) < 1/2 exactly.
(iii) theta > 5 = 4A+1 for A = 1, so (S1) holds by the R2 computation.
"""
import sympy as sp

r = sp.sqrt(29)
th, thp = (5 + r) / 2, (5 - r) / 2
assert sp.simplify(th * thp + 1) == 0 and sp.simplify(th + thp - 5) == 0
for m in range(0, 25):
    val = sp.expand((th ** m + thp ** m))
    assert val.is_integer, m
mu = 1 / th
bound = sp.nsimplify(mu * (2 - mu) / (1 - mu))
print("theta =", sp.N(th, 15), " mu = 1/theta =", sp.N(mu, 15))
print("s + mu = mu(2-mu)/(1-mu) =", sp.N(bound, 15), " < 1/2:", bool(sp.simplify(bound - sp.Rational(1, 2)) < 0))
print("theta > 5:", bool(th > 5))
print("uncovered fraction of each period c = W theta is at least 1 - 2(s+mu) =", sp.N(1 - 2 * bound, 10))
