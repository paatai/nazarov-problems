"""Auditor 2: floating-point cross-checks (not a proof).
 (1) Phi_alpha(x) = (1-x)^alpha * int_D |2(1-z sqrt(x))^(-2-alpha) - 1| dsigma(z)
     by nested adaptive quadrature in polar coordinates centred at z = 0
     (the paper's check is centred at z = 1); compare with B_{alpha,beta}(x) and 2G(1).
 (2) the four integrals behind (2.3), and Lemma 2.3, at sample x.
"""
import numpy as np
from scipy.integrate import quad
import mpmath as mp

al, be = 1.14, 3.1


def col_int(fun, x, eps=1e-10):
    r = np.sqrt(x)

    def inner(rho):
        f = lambda th: fun(rho * r * np.exp(1j * th))
        v1 = quad(f, 0, np.pi, points=[0.0], limit=400, epsabs=0, epsrel=eps)[0]
        return 2 * v1 * rho / np.pi  # symmetric in theta -> 2 * [0,pi]

    pts = [1 - 10.0 ** (-k) for k in range(1, 6)]
    return quad(inner, 0, 1, points=pts, limit=400, epsabs=0, epsrel=eps)[0]


def phi(x, a=al):
    f = lambda z: abs(2 * (1 - z) ** (-2 - a) - 1)
    return (1 - x) ** a * col_int(f, x)


def B(x, a=al, b=be):
    c = 2 + a - b / 2
    h = b / 2
    F = lambda p, q: float(mp.hyp2f1(p, q, 2, x))
    return (1 - x) ** a * np.sqrt(F(h, h) * (4 * F(c, c) - 4 * F(c, -h) + F(-h, -h)))


G1 = float(mp.gamma(al) / mp.gamma(1 + al / 2) ** 2)
print("2G(1) =", 2 * G1)
print("x        Phi(quadrature)   B_{1.14,3.1}(x)   2G(x)   ")
for x in [0.1, 0.5, 0.9, 0.95, 0.99]:
    p = phi(x)
    G = float(mp.hyp2f1(1 - al / 2, 1 - al / 2, 2, x))
    print(f"{x:<8} {p:.7f}         {B(x):.7f}         {2 * G:.7f}   Phi<=B: {p <= B(x)}  Phi<2G(1): {p < 2 * G1}")

print("\n(2) the four integrals in (2.3) and Lemma 2.3 at x = 0.5 and 0.9")
for x in [0.5, 0.9]:
    c = 2 + al - be / 2
    h = be / 2
    F = lambda p, q: float(mp.hyp2f1(p, q, 2, x))
    I1 = col_int(lambda z: abs(1 - z) ** (-4 - 2 * al + be), x)
    I2 = col_int(lambda z: ((1 - z) ** (-2 - al) * abs(1 - z) ** be).real, x)
    I3 = col_int(lambda z: abs(1 - z) ** be, x)
    I4 = col_int(lambda z: abs(1 - z) ** (-be), x)
    IK = col_int(lambda z: abs((1 - z) ** (-2 - al)), x) * (1 - x) ** al
    print(f"x={x}: F(c,c) {F(c, c):.9f} vs {I1:.9f};  F(c,-b/2) {F(c, -h):.9f} vs {I2:.9f};  "
          f"F(-b/2,-b/2) {F(-h, -h):.9f} vs {I3:.9f};  F(b/2,b/2) {F(h, h):.9f} vs {I4:.9f};  "
          f"G(x) {float(mp.hyp2f1(1 - al / 2, 1 - al / 2, 2, x)):.9f} vs {IK:.9f}")
