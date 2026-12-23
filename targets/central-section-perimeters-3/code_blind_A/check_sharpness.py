# Curated by Paata Ivanisvili
"""Floating point illustration of Section 10 (evidence only): the estimate of Theorem 2 fails if K_1 is only Hausdorff close to B.
K_1 = B cut by |x_3| <= 1-e,  K_2 = conv(K_1 u {+-(1-e+h) e_3}).   |rho_2-rho_1|_2 ~ h,  |E|_{H^{1/2}} ~ h^2.
Both bodies are rotation invariant, so E is a function of u_3 and is expanded in Legendre polynomials of even degree."""
import numpy as np

e = 0.02
z0 = 1 - e
Lr = np.sqrt(1 - z0 ** 2)
nt = 1200
t, w = np.polynomial.legendre.leggauss(nt)          # t = u_3
Ns = 200000


def rho(c, h):
    """radial function and its derivative with respect to c = |x_3| = cos(phi); h = height of the cone"""
    s = np.sqrt(np.maximum(1 - c * c, 1e-300))
    den = c + (h / Lr) * s
    r = np.where(c > z0, (z0 + h) / den, 1.0)
    dr = np.where(c > z0, -(z0 + h) / den ** 2 * (1 - (h / Lr) * c / s), 0.0)
    return r, dr


def E(h):
    out = np.zeros(nt)
    for i, u3 in enumerate(t):
        m = np.sqrt(1 - u3 * u3)                    # x_3 = m cos(psi) on the circle
        if m <= z0 or u3 < 0:
            continue
        p0 = np.arccos(z0 / m)
        psi = (np.arange(Ns // 20) + 0.5) * p0 / (Ns // 20)
        c = m * np.cos(psi); dc = -m * np.sin(psi)
        r2, d2 = rho(c, h); r1, d1 = rho(c, 0.0)
        q2, q1 = d2 * dc, d1 * dc
        num = (r2 - r1) * (r2 + r1) + (q2 - q1) * (q2 + q1)     # stable difference of the two length elements
        out[i] = 4 * (num / (np.hypot(r2, q2) + np.hypot(r1, q1))).sum() * p0 / (Ns // 20)
    out = np.where(t < 0, out[::-1], out)
    return out


for h in (4e-3, 2e-3, 1e-3, 5e-4, 2.5e-4, 1.25e-4):
    val = E(h)
    c = z0 + (np.arange(20000) + 0.5) * (1 - z0) / 20000
    f = rho(c, h)[0] - rho(c, 0.0)[0]
    l2 = np.sqrt(4 * np.pi * (f * f).sum() * (1 - z0) / 20000)
    P0, P1 = np.ones(nt), t.copy()
    H = (w * val).sum() ** 2 * np.pi
    for l in range(1, 600):
        if l % 2 == 0:
            H += (1 + l) * (w * val * P1).sum() ** 2 * (2 * l + 1) * np.pi
        P0, P1 = P1, ((2 * l + 1) * t * P1 - l * P0) / (l + 1)
    print("h = %.2e: |f|_2 = %.3e, |f|_2/h = %.4f, |E|_{H1/2} = %.3e, |E|/h^2 = %.3f, ratio |f|/|E| = %.3f" % (h, l2, l2 / h, np.sqrt(H), np.sqrt(H) / h ** 2, l2 / np.sqrt(H)))
