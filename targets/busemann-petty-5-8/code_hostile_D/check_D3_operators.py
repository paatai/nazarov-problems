"""Checks of the operator facts used in constructor D, Theorem D3 (S1).

(a) The integrated form (0.2), V = x^{-(k-1/2)} J^k[y^{-1/2} F](x), equals the product of resolvents
    prod_j (x d/dx + c_j)^{-1} F, c_j = j + 1/2, (x d/dx + c)^{-1}F(x) = x^{-c} int_0^x y^{c-1} F(y) dy,
    tested by cumulative quadrature (log grid) on a continuous, non-smooth F (no derivative of F is used).
(b) The resolvent identity (x d/dx+c)^{-1}(x d/dx+d)^{-1} = [(x d/dx+c)^{-1} - (x d/dx+d)^{-1}]/(d-c), which justifies the
    partial-fraction formula for (x d/dx)^i P_k(x d/dx)^{-1} on merely continuous F; and the formula
    (x d/dx) P_k^{-1} F computed two ways (difference quotient of the product vs. the partial-fraction combination).
(c) Partial fractions of z^i/P_k(z), i <= 2, k = 2..6 (exact, sympy), and the constant c_1 in b <= c_1 a:
    |(x d/dx)^i W_p| <= P_k(0) ( [i=k] + sum_j |A_ij|/(c_j+k) ) a x^k.
Run: nice -n 10 python3 check_D3_operators.py  (writes check_D3_operators.txt)
"""
import os
import numpy as np
import sympy as sp
from math import comb, factorial

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "check_D3_operators.txt")
lines = []

t = np.linspace(-60.0, 0.0, 1_200_001)          # y = e^t
y = np.exp(t)


def Fy(yy):
    return np.sqrt(yy) * (np.abs(np.cos(7 * np.log(yy))) + np.abs(yy - 0.37) ** 0.5) + np.abs(np.sin(31 * yy))


def cumint_log(g_of_y_times_y):
    """cumulative int_{y_min}^{y} g(y') dy' where the argument is g(y)*y sampled on the log grid (dy = y dt)."""
    f = g_of_y_times_y
    dt = t[1] - t[0]
    out = np.concatenate([[0.0], np.cumsum(0.5 * (f[1:] + f[:-1]) * dt)])
    return out


def resolvent(G, c):
    # x^{-c} int_0^x y^{c-1} G(y) dy  ;  integrand in t: y^{c} G
    return y ** (-c) * cumint_log(y ** c * G)


F = Fy(y)
xs_idx = [np.searchsorted(y, v) for v in (0.05, 0.3, 0.6, 0.9, 1.0 - 1e-12)]
for k in (2, 3, 4):
    cs = [j + 0.5 for j in range(k)]
    G = F.copy()
    for c in reversed(cs):
        G = resolvent(G, c)
    # RL form via binomial expansion: x^{-(k-1/2)}/(k-1)! sum_l C(k-1,l) x^{k-1-l} (-1)^l int_0^x y^{l-1/2} F dy
    RL = np.zeros_like(y)
    for l in range(k):
        RL += comb(k - 1, l) * (-1) ** l * y ** (k - 1 - l) * cumint_log(y ** (l + 0.5) * F)
    RL = RL * y ** (-(k - 0.5)) / factorial(k - 1)
    rel = max(abs(RL[i] - G[i]) / abs(RL[i]) for i in xs_idx)
    lines.append(f"(a) k={k}: max rel. difference between (0.2) and the resolvent product at x in {{0.05,0.3,0.6,0.9,1}}: {rel:.2e}")
    print(lines[-1], flush=True)

c, d = 0.5, 1.5
lhs = resolvent(resolvent(F, d), c)
rhs = (resolvent(F, c) - resolvent(F, d)) / (d - c)
rel = max(abs(lhs[i] - rhs[i]) / abs(lhs[i]) for i in xs_idx)
lines.append(f"(b) resolvent identity R_(1/2) R_(3/2) F = (R_(1/2) - R_(3/2)) F on the rough F: max rel. diff {rel:.2e}")
print(lines[-1], flush=True)
# (x d/dx) P_2^{-1} F: numerical derivative of the product vs F-free partial-fraction combination z/P_2 = -1/2/(z+1/2) + 3/2/(z+3/2)
V = resolvent(resolvent(F, 1.5), 0.5)
dV = np.gradient(V, t)            # x d/dx = d/dt
comb_pf = -0.5 * resolvent(F, 0.5) + 1.5 * resolvent(F, 1.5)
rel = max(abs(dV[i] - comb_pf[i]) / abs(comb_pf[i]) for i in xs_idx[:-1])
lines.append(f"(b') (x d/dx) P_2(x d/dx)^(-1) F, difference quotient vs. partial fractions: max rel. diff {rel:.2e}")
print(lines[-1], flush=True)

z = sp.symbols('z')
for k in range(2, 7):
    Pk = sp.prod([z + sp.Rational(2 * j + 1, 2) for j in range(k)])
    P0 = Pk.subs(z, 0)
    res = []
    for i in range(3):
        poly_part = sp.Integer(1) if i == k else sp.Integer(0)
        Aij = [sp.limit((z + sp.Rational(2 * j + 1, 2)) * z ** i / Pk, z, -sp.Rational(2 * j + 1, 2)) for j in range(k)]
        recon = poly_part + sum(Aij[j] / (z + sp.Rational(2 * j + 1, 2)) for j in range(k))
        ok = sp.simplify(recon - z ** i / Pk) == 0
        bound = P0 * (poly_part + sum(abs(Aij[j]) / (sp.Rational(2 * j + 1, 2) + k) for j in range(k)))
        res.append((ok, float(bound)))
    lines.append(f"(c) k={k}: partial fractions verified for i=0,1,2: {[r[0] for r in res]}; constants for i=0,1,2: "
                 f"{[round(r[1], 4) for r in res]}  (i=0 equals P_k(0)/P_k(k) = {float(P0 / Pk.subs(z, k)):.4f})")
    print(lines[-1], flush=True)
open(OUT, "w").write("\n".join(lines) + "\n")
