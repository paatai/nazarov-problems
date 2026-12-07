"""(1) Symbolic check of the Hessian identity in Proposition D (constructor_A.md section 7):
       B = u F(uv, L, A),  w = (du,dv,dL,dA),  alpha = du/u,  hat w = (u dv + v du, dL, dA),  g = (2F_s, F_L, F_A):
       d^2B[w] = u ( d^2F[hat w] + 2 alpha g.hat w - 2 s alpha^2 F_s ).
   (2) Sanity check that the Theorem A chain does not 'refute' the paper's B_2 (section 7 of arXiv:1306.2653), which
       exists for the higher threshold L >= phi(uv): for eps(t) = t^(-gam) one has phi^{-1}(y) = y^p, p = 1/(1-gam), and
       B_2 = C u - L^(p+1) / ((p-1)(A+1)^(p-1) v).  On the chain, B_2(D_j) - B_2(Dbar_j) < 0 (no gain at L = uv), and the
       local ratio (delta_1)_eff/c_eff on L = uv is > 2 near A = 1, consistent with Theorem A's threshold 2c.
"""
import sympy as sp

u, v, L, A, du, dv, dL, dA, t = sp.symbols('u v L A du dv dL dA t', real=True)
S, LL, AA = sp.symbols('S LL AA', real=True)
# the identity involves only the 2-jet of F at (uv, L, A); a general quadratic polynomial with symbolic coefficients,
# expanded around the base point (S0, L, A) with S0 = uv, therefore proves it for every C^2 function F
cs = sp.symbols('k0:10', real=True)
S0, L0, A0 = u * v, L, A
X1, X2, X3 = S - S0, LL - L0, AA - A0
Fpoly = (cs[0] + cs[1] * X1 + cs[2] * X2 + cs[3] * X3 + cs[4] * X1 ** 2 + cs[5] * X2 ** 2 + cs[6] * X3 ** 2
         + cs[7] * X1 * X2 + cs[8] * X1 * X3 + cs[9] * X2 * X3)
Bline = (u + t * du) * Fpoly.subs({S: (u + t * du) * (v + t * dv), LL: L + t * dL, AA: A + t * dA}, simultaneous=True)
lhs = sp.expand(sp.diff(Bline, t, 2).subs(t, 0))
Fs_, FL_, FA_ = cs[1], cs[2], cs[3]
hess = sp.Matrix([[2 * cs[4], cs[7], cs[8]], [cs[7], 2 * cs[5], cs[9]], [cs[8], cs[9], 2 * cs[6]]])
what = sp.Matrix([u * dv + v * du, dL, dA])
alpha = du / u
gvec = sp.Matrix([2 * Fs_, FL_, FA_])
rhs = u * ((what.T * hess * what)[0, 0] + 2 * alpha * (gvec.T * what)[0, 0] - 2 * (u * v) * alpha ** 2 * Fs_)
print('Prop D Hessian identity (general 2-jet): lhs - rhs =', sp.simplify(sp.expand(lhs - rhs)))

# (2) B_2 sanity check
from fractions import Fraction as Fr
import math

def B2(x, p, C=1.0):
    uu, vv, LLv, AAv = x
    return C * uu - LLv ** (p + 1) / ((p - 1) * (AAv + 1) ** (p - 1) * vv)

for gam in (0.25, 0.5):
    p = 1 / (1 - gam)
    s_ = 1e-3
    m = 5
    worst = -1e9
    for j in range(0, 20, m):
        Dj = (2.0 ** j, s_ * 2.0 ** -j, s_, 1.0)
        Dbar = (2.0 ** j, s_ * 2.0 ** -j, 2.0 ** -m * s_, 2.0 ** -m)
        worst = max(worst, B2(Dj, p) - B2(Dbar, p))
    # local constants on L = uv: c_eff = B'_A/(uL), d1_eff = -uv B'_L/(uL)
    Aval = 1.0
    c_eff = s_ ** (p - 1) / (Aval + 1) ** p
    d1_eff = (s_ / (Aval + 1)) ** (p - 1) * (p + 1) / (p - 1)
    print(f'gam={gam}: max over charged steps of B_2(D_j)-B_2(Dbar_j) = {worst:.3e} (<0: no gain on L=uv); '
          f'at L=uv, A=1: d1_eff/c_eff = {d1_eff / c_eff:.3f} (>2)')
