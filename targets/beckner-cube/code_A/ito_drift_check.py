"""Symbolic check of the Ito drift used in Lemma 2 (stochastic two-point lemma).
X_t = x + B_t, u_t = y + beta B_t, Y_t = sqrt(u_t^2 + t), G_t = M(X_t, Y_t).
Claim: drift(G) = 1/2 <A(1,rho),(1,rho)> + (beta^2 t / (2 Y^3)) M_y,  rho = beta u / Y,
       A = [[M_xx + M_y/Y, M_xy], [M_xy, M_yy]].
We check it for a generic polynomial test function M (coefficients symbolic) using the generator of (B_t, t):
drift = d/dt + 1/2 d^2/dB^2 applied to g(B, t) = M(x + B, sqrt((y + beta B)^2 + t)).
"""
import sympy as sp

B, t, x, y, beta = sp.symbols('B t x y beta', real=True)
X, Yv = sp.symbols('X Y', positive=True)
coeffs = sp.symbols('c0:10')
# generic smooth test function of (X, Y): polynomial in X and Y plus a non-polynomial term
Mexpr = (coeffs[0] * X ** 3 + coeffs[1] * X ** 2 * Yv + coeffs[2] * X * Yv ** 2 + coeffs[3] * Yv ** 3
         + coeffs[4] * X ** 2 + coeffs[5] * X * Yv + coeffs[6] * Yv ** 2 + coeffs[7] * sp.exp(X) * Yv ** 4
         + coeffs[8] * sp.log(Yv) * X)

u = y + beta * B
Ysub = sp.sqrt(u ** 2 + t)
g = Mexpr.subs({X: x + B, Yv: Ysub})
drift = sp.diff(g, t) + sp.Rational(1, 2) * sp.diff(g, B, 2)

Mx = sp.diff(Mexpr, X); My = sp.diff(Mexpr, Yv)
Mxx = sp.diff(Mexpr, X, 2); Mxy = sp.diff(Mexpr, X, Yv); Myy = sp.diff(Mexpr, Yv, 2)
rho = beta * u / Ysub
claim = (sp.Rational(1, 2) * ((Mxx + My / Yv) + 2 * Mxy * rho + Myy * rho ** 2) + beta ** 2 * t / (2 * Yv ** 3) * My)
claim = claim.subs({X: x + B, Yv: Ysub})
diff = sp.simplify(drift - claim)
print('drift - claim simplifies to:', diff)
# numeric spot check as well
import random
vals = {s: random.uniform(-1, 1) for s in coeffs}
vals.update({B: 0.3, t: 0.7, x: 1.9, y: 0.8, beta: -1.3})
print('numeric:', sp.N((drift - claim).subs(vals)))
