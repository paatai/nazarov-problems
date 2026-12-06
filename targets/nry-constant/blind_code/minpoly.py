"""Exact algebraic characterization of the maximum of the pentagon family.

F(k,tau) = k(1-tau) Q / (12 (1+k tau)(2-k(1-tau)^2)),
Q = k tau^3 + k tau^2 + k tau - 3k + 4 tau^2 + 4 tau + 4  (sign-flipped below).
At an interior max with value kappa: G = N - kappa*D has a double root in k
(discriminant in k vanishes) and the discriminant is stationary in tau.
"""
import sympy as sp

k, t, K = sp.symbols('k tau kappa')
N = k * (1 - t) * (3 * k - k * t - k * t**2 - k * t**3 - 4 - 4 * t - 4 * t**2)
N = -N  # F = N/D with N = k(1-t)(k t^3+k t^2+k t-3k+4t^2+4t+4) * (-1)*(-1)
N = k * (t - 1) * (k * t**3 + k * t**2 + k * t - 3 * k + 4 * t**2 + 4 * t + 4)
D = 12 * (k * t + 1) * (k * t**2 - 2 * k * t + k - 2)
G = sp.expand(N - K * D)
Gp = sp.Poly(G, k)
assert Gp.degree() == 2
al, be, ga = Gp.all_coeffs()
Disc = sp.factor(sp.expand(be**2 - 4 * al * ga))
print("Disc factors:", Disc)
Dp = sp.Poly(sp.expand(be**2 - 4 * al * ga), t)
R = sp.factor(sp.resultant(Dp.as_expr(), sp.diff(Dp.as_expr(), t), t))
print("resultant factors:", R)
target = 360 * K**6 + 1992 * K**5 + 3876 * K**4 - 1890 * K**3 + 129 * K**2 + 34 * K - 3
print("claimed sextic:", sp.factor(target))
for fac, mult in sp.factor_list(R)[1]:
    roots = [r for r in sp.Poly(fac, K).nroots(n=30) if r.is_real]
    print(sp.Poly(fac, K).degree(), mult, roots[:8], "divides-target:" ,
          sp.rem(target, fac, K) == 0)
