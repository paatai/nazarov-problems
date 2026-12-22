# Curated by Paata Ivanisvili
# direct numerical check of the multiplier formula for polynomial functionals Q (derivative atoms at lambda=0,1)
import numpy as np, math
from scipy.integrate import quad
from scipy.special import gamma
from mult import mult, P_l


def kern(p, q, c, s, k, q0, q1, q2):
    """|y|^{-s-k}[ q0(u(y)-u(0)) + q1((w.D)u(y)+(w.D)u(0)) + q2/2((w.D)^2u(y)-(w.D)^2u(0)) ], u(.)=|z-.|^{-g}, w=y; |y|=p,|z|=q"""
    g = s - k
    def f(la):  # u(la*y) and first two derivatives in la
        N = q * q + la * la * p * p - 2 * la * p * q * c
        N1 = 2 * la * p * p - 2 * p * q * c
        N2 = 2 * p * p
        a = -g / 2
        return N ** a, a * N ** (a - 1) * N1, a * (a - 1) * N ** (a - 2) * N1 ** 2 + a * N ** (a - 1) * N2
    u1, d1, dd1 = f(1.0)
    u0, d0, dd0 = f(0.0)
    return p ** (-s - k) * (q0 * (u1 - u0) + q1 * (d1 + d0) + q2 / 2 * (dd1 - dd0))


def direct(l, tau, k, qs, s, d, T=14):
    Sd2 = 2 * math.pi ** ((d - 1) / 2) / gamma((d - 1) / 2)
    def beta_l(t):
        p, q = math.exp(t / 2), math.exp(-t / 2)
        F = lambda ph: (kern(p, q, math.cos(ph), s, k, *qs) + kern(q, p, math.cos(ph), s, k, *qs)) * P_l(l, math.cos(ph), d) * math.sin(ph) ** (d - 2)
        a = min(abs(t), 1.0)
        return Sd2 * (quad(F, 0, a, limit=200)[0] + quad(F, a, math.pi, limit=200)[0])
    v = 0
    for (a, b) in [(1e-6, 0.05), (0.05, 0.5), (0.5, 2), (2, 6), (6, T)]:
        v += quad(lambda t: beta_l(t) * math.cos(tau * t), a, b, limit=100, epsabs=1e-7, epsrel=1e-6)[0]
    return 2 * v


if __name__ == "__main__":
    for (d, s, k) in [(6, 3.5, 2.5), (7, 4.0, 2.5), (6, 3.5, 2.8)]:
        q2 = -1.0
        q0 = q2 * k * (k - 1) / (k - 2)
        qs = (q0, -q0 / 2, q2)
        Q = lambda w: q0 * (1 - w / 2) + q2 * w * (w - 1) / 2
        for l in (0, 1, 2, 3, 4):
            for tau in (0.5, 2.0):
                a = direct(l, tau, k, qs, s, d)
                e = float(mult(l, tau, k, Q, s, d))
                print(d, s, k, l, tau, round(a, 6), round(e, 6), round(a / e, 6), flush=True)
