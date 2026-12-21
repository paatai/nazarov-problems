# Exact checks (rational arithmetic) of the finite blocks used in blind_reconstruction_A.md
from fractions import Fraction as F
import sympy as sp

# ---- P1 block: D = {-7,-1,1,7}, r = 5, h = 24, sigma = +1 on {+-7}, -1 on {+-1}
D = [-7, -1, 1, 7]
sig = {a: (1 if abs(a) == 7 else -1) for a in D}
B = {a: F((a + 5) * sig[a]) for a in D}
G = {a: F((a - 5) * sig[a]) for a in D}
Dl = {a: F(5, 3) * a - F(a * a, 2) for a in D}
kap = {(a, b): B[a] * (G[b] - G[a]) + Dl[b] - Dl[a] for a in D for b in D}
M = {(a, b): (F(0) if a == b else kap[a, b] / (a - b)) for a in D for b in D}
for a in D:
    for b in D:
        if a != b:
            assert M[a, b] == sig[a] * sig[b] * (b - 5) + F(a + b, 2) - F(5, 3)
            assert (M[a, b] - M[b, a]) / 2 == -F(1, 2) * (a - b) * sig[a] * sig[b]
print("row sums", [sum(M[a, b] for b in D) for a in D])
print("col sums", [sum(M[a, b] for a in D) for b in D])
K = sp.Matrix(4, 4, lambda i, j: sp.Rational(kap[D[i], D[j]].numerator, kap[D[i], D[j]].denominator))
print("rank kappa =", K.rank(), " diag =", [K[i, i] for i in range(4)])
MM = sp.Matrix(4, 4, lambda i, j: sp.Rational(M[D[i], D[j]].numerator, M[D[i], D[j]].denominator)) / 4
print("operator norm of block (uniform weights 1/4):", max(MM.singular_values(), key=lambda s: sp.N(s)).evalf())
# predicted limit -|sigma^(rho)|^2/rho at rho = pi/6
rho = sp.pi / 6
print("limit value:", sp.simplify(-((sp.cos(7 * rho) - sp.cos(rho)) / 2) ** 2 / rho))
