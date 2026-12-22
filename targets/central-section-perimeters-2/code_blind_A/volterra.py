# Curated by Paata Ivanisvili
"""Mode m of the linearized perimeter operator at a body of revolution as a Volterra equation in the latitude.
f(x) = G(x_3) Re (x_1+i x_2)^m on S^2; plane with top latitude tau=sin(alpha); point y(phi)=(-cos(alpha) sin phi, cos phi, tau sin phi).
(1)  int_0^{pi/2} w(phi,tau) G(tau sin phi) Q_m(phi,tau) dphi = 0,  Q_m = (-1)^m Re[(cos(alpha) sin phi + i cos phi)^m]  (sign irrelevant).
Null solutions start at the equator as z^k, k=m-2,m-4,..>=0.  c(L) = lim (1-z^2)^m G(z) at the pole (m=2,3: kernel of DP_m(L) iff c(L)=0).
Exploration only (product integration, piecewise linear G in the variable arcsin z)."""
import numpy as np, sys
from scan_bodies import weight, superell


def solve(body, m, n=400, ng=6, k0=None):
    k0 = m - 2 if k0 is None else k0
    th = np.linspace(0, np.pi / 2, n + 1)[:-1] ; Z = np.sin(th)          # latitudes z_i
    xg, wg = np.polynomial.legendre.leggauss(ng); G = np.zeros(n)
    G[0] = 1. if k0 == 0 else 0.; res = []
    for i in range(1, n):
        tau = Z[i]; ca = np.cos(th[i]); ph = np.arcsin(np.minimum(Z[:i + 1] / tau, 1))
        # last cell: substitute to keep accuracy (phi is smooth variable there)
        a, b = ph[:-1], ph[1:]; p = (a + b)[:, None] / 2 + (b - a)[:, None] / 2 * xg; w = (b - a)[:, None] / 2 * wg
        z = tau * np.sin(p); r, r1, r2 = body(z); W = weight(r, r1, r2, tau, z) * ((ca * np.sin(p) + 1j * np.cos(p)) ** m).real * w
        t = np.arcsin(np.minimum(z, 1)); lam = (t - th[:i, None]) / (th[1:i + 1] - th[:i])[:, None]
        c = np.zeros(i + 1); c[:-1] += (W * (1 - lam)).sum(1); c[1:] += (W * lam).sum(1)
        if i == 1 and k0 > 0: G[1] = Z[1] ** k0; continue
        G[i] = -(c[:-1] @ G[:i]) / c[-1]
    return Z, G


if __name__ == '__main__':
    ball = lambda z: (np.ones_like(z), 0 * z, 0 * z)
    m = 2
    for name, body in [('ball', ball)] + [("p=%g h=%g" % (p, h), superell(p, h)) for p in (1.2, 2, 4) for h in (.25, 1, 4, 10, 40)]:
        Z, G = solve(body, m, 300); idx = [0, 40, 80, 120, 160, 200, 240, 260, 280, 290, 296]
        print("%-12s (1-z^2)^2 G: " % name + " ".join("%+.4f" % (((1 - Z ** 2) ** 2 * G)[j]) for j in idx), flush=True)
