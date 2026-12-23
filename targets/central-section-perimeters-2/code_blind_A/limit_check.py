# Curated by Paata Ivanisvili
"""Proposition 12 of blind_reconstruction_A.md (floating point, evidence only):
N^10 det W(t) for the family rho_t = rho_E (1-t g/N^2)^{1/2}, against the prediction -(1/2) m_0^2 m_1 I(g) t from the cylinder.
Null solutions by product integration (piecewise linear in arcsinh(2z)); finite N and cylinder use the same grid and the same normalization
(Taylor data at the equator read off at two small nodes).  g = bump(a,b)/max|g''|."""
import numpy as np, sys
from common import bump, nodes, XG, WG, r_t


def scaled(a, b):
    g = bump(a, b); m = np.abs(g(np.linspace(0, b, 20001))[2]).max(); return lambda z: tuple(q / m for q in g(z))


def T4(z, T, C, de): return 1 - 8 * z * z * T * (1 - de * C) / (C * (1 - de * z * z)) ** 2


def null(z, de, t, g):
    n = len(z) - 1; F = np.zeros((n + 1, 2)); F[0, 0] = 1.; F[1] = [1., z[1] ** 2]; vn = np.arcsinh(2 * z)
    for i in range(2, n + 1):
        zi = z[i]; C = zi * zi; ps = np.arccos(np.minimum(z[:i + 1] / zi, 1)); u = np.arcsinh(zi * ps); a, b = u[1:], u[:-1]
        p = (a + b)[:, None] / 2 + (b - a)[:, None] / 2 * XG; w = (b - a)[:, None] / 2 * WG * np.cosh(p) / zi; p = np.sinh(p) / zi; ze = zi * np.cos(p); T = (zi * np.sin(p)) ** 2
        K = (1 + T) ** -1.5 * T4(ze, T, C, de) * w
        if t: K = K * r_t(ze, T, t, de, g)[0]
        lam = (np.arcsinh(2 * ze) - vn[:i, None]) / (vn[1:i + 1] - vn[:i])[:, None]; c = np.zeros(i + 1); c[:-1] += (K * (1 - lam)).sum(1); c[1:] += (K * lam).sum(1); F[i] = -(c[:-1] @ F[:i]) / c[-1]
    al = np.linalg.solve(np.array([[1, z[10] ** 2], [1, z[20] ** 2]]), F[[10, 20]]); return F @ np.linalg.inv(al)


def quad(z):
    x, w = np.polynomial.legendre.leggauss(10); v = np.arcsinh(2 * z); a, b = v[:-1], v[1:]; u = ((a + b)[:, None] / 2 + (b - a)[:, None] / 2 * x).ravel()
    return v, u, np.sinh(u) / 2, ((b - a)[:, None] / 2 * w).ravel() * np.cosh(u) / 2


if __name__ == '__main__':
    a, b = float(sys.argv[1]), float(sys.argv[2]); g = scaled(a, b)
    for N in (6., 12., 24., 48., 96.):
        for n in (160, 320):
            z = nodes(n, N / np.sqrt(2)); v, u, zz, ww = quad(z); ip = lambda F: np.array([np.interp(u, v, F[:, j]) for j in (0, 1)]) * ww
            fc = ip(null(z, 0., 0., g)); m = fc.sum(1); f1 = fc[1] - m[1] / m[0] * fc[0]; pred = -.5 * m[0] ** 2 * (zz ** 2 * f1).sum() * (g(zz)[2] * f1).sum()
            de = N ** -2.; P = ip(null(z, de, 0., g)); C = (N * N - zz ** 2)[:, None]; T = C - zz[None] ** 2; ok = T > 0; T = np.where(ok, T, 1.)
            K0 = np.where(ok, T ** -.5 * (1 + T) ** -1.5 * T4(zz[None], T, C, de), 0.); out = []
            for t in (-1., -.5, 0., .5, 1.):
                F = ip(null(z, de, t, g)); out.append(np.linalg.det(P @ (K0 * r_t(zz[None] + 0 * T, T, t, de, g)[0]) @ F.T) * N ** 10)
            print("N=%3g n=%d  N^10 det W at t=-1,-.5,0,.5,1: %s   slope %+.5f  predicted %+.5f" % (N, n, " ".join("%+.5f" % q for q in out), (out[-1] - out[0]) / 2, pred), flush=True)
