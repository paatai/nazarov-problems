# Curated by Paata Ivanisvili
# Sanity test of the identities (A), (B) of the blind report n045_EK, Section 3.1, with a non-zero term G:
#   D = (r/a)(D' - 2J)   (A),      D = I + c0 G   (B),   G = int_{B_r(x)} (V - V(x)) dlambda,
# toy case k = 1, 0 < s < 1, lambda = sum m_j delta_j with period-2 masses m_even = 1, m_odd = 3
# (force free by symmetry, V takes two different values on the support), centre x = 0.
# V(X) = sum m_j (|X-j|^(1-s) - |j|^(1-s) 1_{j != 0}), c0 = (s-1) int (1+u^2)^(-(s+1)/2) du (negative for s<1).
import numpy as np
from math import gamma, pi, sqrt
from scipy.integrate import quad

N = 4000
J = np.arange(-N, N + 1, dtype=float)
MASS = np.where(np.arange(-N, N + 1) % 2 == 0, 1.0, 3.0)
MEAN = 2.0


def V(x, y, s):
    d2 = (x - J) ** 2 + y * y
    base = np.where(J == 0, 0.0, np.abs(np.where(J == 0, 1.0, J)) ** (1 - s))
    v = np.sum(MASS * (np.where(d2 > 0, d2, 0.0) ** ((1 - s) / 2) - base))
    # tail: second order Taylor term ((s-1)/2)[(s+1)x^2-(x^2+y^2)]|j|^(-s-1), mean mass, both sides
    t = 2 * MEAN * ((N + 0.5) ** (-s) / s)
    return v + (s - 1) / 2 * ((s + 1) * x * x - (x * x + y * y)) * t


def grad(x, y, s):
    d2 = (x - J) ** 2 + y * y
    w = MASS * d2 ** (-(s + 1) / 2)
    gx, gy = (1 - s) * np.sum((x - J) * w), (1 - s) * y * np.sum(w)
    t = 2 * MEAN * ((N + 0.5) ** (-s) / s)
    return gx + (s - 1) * s * x * t, gy + (s - 1) * (-1) * y * t


def test(s, r):
    al = 2 - s
    a = s - 1
    v0 = V(0.0, 0.0, s)

    def integ(fun):
        g = lambda u: fun(u ** (1 / s)) * (np.sin(u ** (1 / s)) / u ** (1 / s)) ** (s - 1) / s
        return 2 * r ** (2 - al) * quad(g, 0, (pi / 2) ** s, limit=200, epsabs=1e-10, epsrel=1e-9)[0]  # even in x

    def parts(t):
        x, y = r * np.cos(t), r * np.sin(t)
        gx, gy = grad(x, y, s)
        return gx * np.cos(t) + gy * np.sin(t), gx * gx + gy * gy, V(x, y, s) - v0

    Dp = integ(lambda t: parts(t)[1])
    JJ = integ(lambda t: parts(t)[0] ** 2)
    I = integ(lambda t: parts(t)[0] * parts(t)[2])
    H = integ(lambda t: parts(t)[2] ** 2)
    c0 = (s - 1) * sqrt(pi) * gamma(s / 2) / gamma((s + 1) / 2)
    G = sum(2 * (1.0 if j % 2 == 0 else 3.0) * (V(float(j), 0.0, s) - v0) for j in range(1, int(np.ceil(r))))
    D = (r / a) * (Dp - 2 * JJ)
    print(f"s={s} r={r}: D from (A) = {D:.6f}   I + c0 G = {I + c0 * G:.6f}   I = {I:.6f}  c0 G = {c0*G:.6f}  N = rD/H = {r*D/H:.4f}")


if __name__ == "__main__":
    for s in (0.4, 0.6):
        for r in (0.5, 1.5, 2.5, 3.5):
            test(s, r)
