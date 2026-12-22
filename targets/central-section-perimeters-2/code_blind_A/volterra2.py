# Curated by Paata Ivanisvili
"""Null solution of mode m from the equator, body {(y',h y_3) rho(y)}, f=G(y_3) Re(y_1+i y_2)^m on the y-sphere (exploration).
Kernel: w = rho (rho^2+2rho'^2-rho rho'')/|S(rho y)'|^3, S=diag(1,1,h).  Graded grid (scale 1/h at equator and pole).
Bodies: norm^6 = s^6+3 b1 s^4 z^2+3 b2 s^2 z^4+z^6  (b1: curvature at the equator, b2: curvature at the pole)."""
import numpy as np, sys


def sextic(b1, b2):
    def f(z):
        s2 = 1 - z ** 2; q = s2 ** 3 + 3 * b1 * s2 ** 2 * z ** 2 + 3 * b2 * s2 * z ** 4 + z ** 6
        q1 = -6 * z * s2 ** 2 + 3 * b1 * (2 * z * s2 ** 2 - 4 * z ** 3 * s2) + 3 * b2 * (4 * z ** 3 * s2 - 2 * z ** 5) + 6 * z ** 5
        q2 = -6 * s2 ** 2 + 24 * z ** 2 * s2 + 3 * b1 * (2 * s2 ** 2 - 8 * z ** 2 * s2 - 12 * z ** 2 * s2 + 8 * z ** 4) + 3 * b2 * (12 * z ** 2 * s2 - 8 * z ** 4 - 10 * z ** 4) + 30 * z ** 4
        a = -1 / 6.; r = q ** a; return r, a * q ** (a - 1) * q1, a * q ** (a - 1) * q2 + a * (a - 1) * q ** (a - 2) * q1 ** 2
    return f


def grid(n, h):
    x = np.linspace(0, 1, 20001); t = x * np.pi / 2; e = .6 / h
    d = 1 / np.sqrt(t ** 2 + e * e) + 1 / np.sqrt((np.pi / 2 - t) ** 2 + e * e) + .5; c = np.concatenate([[0], np.cumsum((d[1:] + d[:-1]) / 2)]); c /= c[-1]
    return np.interp(np.linspace(0, 1, n + 1), c, t)[:-1]


def solve(body, h, m, n=300, ng=8):
    th = grid(n, h); Z = np.sin(th); xg, wg = np.polynomial.legendre.leggauss(ng); G = np.zeros(n); G[0] = 1.; wmin = 9.
    for i in range(1, n):
        tau = Z[i]; ca = np.cos(th[i]); psi = np.arccos(np.minimum(Z[:i + 1] / tau, 1)); H = h * tau          # phi = pi/2-psi; refine psi at scale 1/H
        u = np.arcsinh(H * psi); a, b = u[1:], u[:-1]; p = (a + b)[:, None] / 2 + (b - a)[:, None] / 2 * xg; w = (b - a)[:, None] / 2 * wg * np.cosh(p) / H; p = np.sinh(p) / H
        sp, cp = np.cos(p), np.sin(p); z = tau * sp; r, rz, rzz = body(z); r1 = rz * tau * cp; r2 = rzz * (tau * cp) ** 2 - rz * z
        X1 = -ca * (r1 * sp + r * cp); X2 = r1 * cp - r * sp; X3 = h * tau * (r1 * sp + r * cp); num = r * r + 2 * r1 ** 2 - r * r2; wmin = min(wmin, num.min())
        W = r * num / (X1 ** 2 + X2 ** 2 + X3 ** 2) ** 1.5 * ((ca * sp + 1j * cp) ** m).real * w
        t = np.arcsin(np.minimum(z, 1)); lam = (t - th[:i, None]) / (th[1:i + 1] - th[:i])[:, None]
        c = np.zeros(i + 1); c[:-1] += (W * (1 - lam)).sum(1); c[1:] += (W * lam).sum(1); G[i] = -(c[:-1] @ G[:i]) / c[-1]
    return th, Z, G, wmin


if __name__ == '__main__':
    m = 2
    for b1, b2 in ((1, 1), (.3, 1), (.1, 1), (.03, 1), (0., 1), (0., .5), (0., 2), (0, .2)):
        for h in (1, 2, 3, 5, 8):
            out = []
            for n in (150, 300):
                th, Z, G, wm = solve(sextic(b1, b2), h, m, n); s2 = 1 - Z ** 2; D = s2 ** 2 * G; out.append(" ".join("%+.2e" % D[int(f * n)] for f in (.5, .7, .9, .97)))
            print("b1=%.2f b2=%.1f h=%g convex:%s  (1-z^2)^2 G: " % (b1, b2, h, wm > -1e-12) + "  |  ".join(out), flush=True)
