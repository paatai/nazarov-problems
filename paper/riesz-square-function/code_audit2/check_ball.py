# Curated by Paata Ivanisvili
"""Identity (1.4) with (2.3), and the formula of Section 10, for mu = Lebesgue measure on the unit ball of R^3.

U(X) = int |X-y|^{1-s} dy is radial and explicit:
   U(R) = 2 pi/((3-s) R) int_0^1 t [(R+t)^{3-s} - |R-t|^{3-s}] dt .
(1.4) and (2.3) say, since K*mu = grad U/(1-s),
   (s-1)^{-2} int |grad U|^2 dmu = (s-1)^{-1} int int |X-x|^{-s-1} [U(X)-U(x)-(X-x).grad U(X)] dmu(X) dmu(x).
Section 10 (s = 2, d = 3) says that the left side is also
   3/(4 pi) int int_{R^3} [(X-x).grad U(X)-U(X)+U(x)]^2 |X-x|^{-5} dX dmu(x) = 64 pi^3/45.
"""
import numpy as np
GX, GW = np.polynomial.legendre.leggauss(16)


def panels(e):
    e = np.asarray(e, float); h, m = (e[1:] - e[:-1]) / 2, (e[1:] + e[:-1]) / 2
    return (m[:, None] + h[:, None] * GX).ravel(), (h[:, None] * GW).ravel()


def U_dU(R, s):
    a = 3 - s
    # int_0^1 t (R+t)^a dt  and  int_0^1 t |R-t|^a dt
    I1 = ((R + 1) ** (a + 2) - R ** (a + 2)) / (a + 2) - R * ((R + 1) ** (a + 1) - R ** (a + 1)) / (a + 1)
    d = R - 1
    in1 = R * R ** (a + 1) / (a + 1) - R ** (a + 2) / (a + 2)            # int_0^R t (R-t)^a dt
    e = np.abs(1 - R)
    out = np.where(R <= 1, in1 + R * e ** (a + 1) / (a + 1) + e ** (a + 2) / (a + 2),
                   in1 - (R * e ** (a + 1) / (a + 1) - e ** (a + 2) / (a + 2)))
    F = I1 - out
    dI1 = ((R + 1) ** (a + 1) - R ** (a + 1)) - ((R + 1) ** (a + 1) - R ** (a + 1)) / (a + 1) - R * ((R + 1) ** a - R ** a)
    din1 = (a + 2) * R ** (a + 1) / (a + 1) - R ** (a + 1)
    sg = np.where(R <= 1, -1.0, 1.0)                                       # d|1-R|/dR
    dout = np.where(R <= 1, din1 + e ** (a + 1) / (a + 1) + R * e ** a * sg + e ** (a + 1) * sg,
                    din1 - (e ** (a + 1) / (a + 1) + R * e ** a * sg - e ** (a + 1) * sg))
    c = 2 * np.pi / a
    return c * F / R, c * ((dI1 - dout) / R - F / R ** 2)


def test(s):
    ga, wa = panels(np.concatenate([[1e-9], 1 - 2.0 ** -np.arange(1, 12), [1]]))
    lhs = np.sum(wa * 4 * np.pi * ga ** 2 * U_dU(ga, s)[1] ** 2) / (s - 1) ** 2
    rhs = sec = 0.0
    g = 2.0 ** -np.arange(1, 14)[::-1]
    gu, wu = panels(np.concatenate([[-1], -1 + g, [0], (1 - g)[::-1], [1]]))
    for a, w in zip(ga, wa):
        Ux = U_dU(np.array([a]), s)[0][0]
        rho_max = -a * gu + np.sqrt(np.maximum(1 - a * a * (1 - gu ** 2), 0))      # |x + rho w| = 1
        t, wt = panels(np.concatenate([[0], g, (1 - g)[::-1], [1]]))
        rr = rho_max[:, None] * t
        R = np.sqrt(a * a + rr ** 2 + 2 * a * rr * gu[:, None])
        V, dV = U_dU(np.maximum(R, 1e-12), s)
        dot = dV * (rr ** 2 + a * rr * gu[:, None]) / np.maximum(R, 1e-12)        # (X-x).grad U(X)
        f = (V - Ux - dot) * rr ** (1 - s)
        rhs += w * 4 * np.pi * a * a * 2 * np.pi * np.sum(wu[:, None] * wt * rho_max[:, None] * f)
        if s == 2:
            tot = np.sum(wu[:, None] * wt * rho_max[:, None] * (V - Ux - dot) ** 2 / rr ** 3)
            v, wv = panels(np.concatenate([[0], g, (1 - g)[::-1], [1]]))           # rho = rho_max / v
            rr = rho_max[:, None] / v
            R = np.sqrt(a * a + rr ** 2 + 2 * a * rr * gu[:, None])
            V, dV = 4 * np.pi / (3 * R), -4 * np.pi / (3 * R ** 2)
            dot = dV * (rr ** 2 + a * rr * gu[:, None]) / R
            tot += np.sum(wu[:, None] * wv * rho_max[:, None] / v ** 2 * (V - Ux - dot) ** 2 / rr ** 3)
            sec += w * 4 * np.pi * a * a * 2 * np.pi * tot
    return lhs, rhs / (s - 1), 3 / (4 * np.pi) * sec


for s in (1.4, 2.0, 2.6):
    l, r, q = test(s)
    print('s = %.1f: int|K*mu|^2 dmu = %.7f, right side of (1.4) = %.7f, relative difference %.1e' % (s, l, r, abs(l / r - 1)))
    if s == 2:
        print('         64 pi^3/45 = %.7f, formula of Section 10 = %.7f, relative difference %.1e' % (64 * np.pi ** 3 / 45, q, abs(q / l - 1)))
