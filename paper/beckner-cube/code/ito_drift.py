"""Symbolic check of the drift identity (2.3) in the proof of Theorem 1.3.

g(b', t) = M(x + b', Y),  Y = sqrt((y + beta b')^2 + s0 + t).
Claim:  d_t g + (1/2) d_{b'}^2 g
      = (1/2) <A(X,Y) xi, xi> + beta^2 (s0 + t) M_y(X,Y) / (2 Y^3),
with X = x + b', xi = (1, beta (y + beta b')/Y) and
A = [[M_xx + M_y/Y, M_xy], [M_xy, M_yy]].
The identity involves derivatives of M of order <= 2 at (X,Y) only, so it suffices
to verify it for the general quadratic polynomial centred at (X,Y).
"""
import sympy as sp

x, y, beta, s0, B, T = sp.symbols('x y beta s0 B T', real=True)
bb, tt, XX, YY = sp.symbols('bb tt XX YY', real=True)
m00, m10, m01, m20, m11, m02 = sp.symbols('m00 m10 m01 m20 m11 m02', real=True)

X0 = x + B
u0 = y + beta * B
Y0 = sp.sqrt(u0 ** 2 + s0 + T)


def Mq(X, Y):
    dx, dy = X - X0, Y - Y0
    return m00 + m10 * dx + m01 * dy + m20 * dx ** 2 / 2 + m11 * dx * dy + m02 * dy ** 2 / 2


g = Mq(x + bb, sp.sqrt((y + beta * bb) ** 2 + s0 + tt))
drift = sp.diff(g, tt) + sp.diff(g, bb, 2) / 2
drift = drift.subs({bb: B, tt: T})

xi2 = beta * u0 / Y0
A11, A12, A22 = m20 + m01 / Y0, m11, m02
claim = (A11 + 2 * A12 * xi2 + A22 * xi2 ** 2) / 2 + beta ** 2 * (s0 + T) * m01 / (2 * Y0 ** 3)
diff = sp.simplify(drift - claim)
print("drift - claim simplifies to:", diff)
print("identity verified:", diff == 0)

# the first-order part: d_{b'} g = M_x + beta (y + beta b') M_y / Y
first = sp.diff(g, bb).subs({bb: B, tt: T})
print("d_b g - (M_x + beta u M_y / Y) =", sp.simplify(first - (m10 + beta * u0 * m01 / Y0)))
