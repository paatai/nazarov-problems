# Curated by Paata Ivanisvili
"""Mode 4, bodies L_t: R(zeta)^2 = 1-eps(zeta^2+t g(zeta)), eps=h^-2, g even with compact support (t=0: ellipsoid E with semi-axes 1,1,h).
Plane x_1=sqrt(s) x_3, C=1/(s+eps); normalized kernel K_L(zeta,s)=a_L (R-zeta R')/((1+s)C), F = relative radial perturbation.
Null solutions F_0,F_1 from the equator (free data at the first two nodes), psi_i = null solutions of E (same function of zeta* = h v_3, C=h^2-zeta*^2).
W_ij = int_0^{h/sqrt2} int_0^{h/sqrt2} psi_i(zeta*) K_L(zeta,zeta*) F_j(zeta).  Prediction: det W changes sign near t=0 for large h.  Evidence only."""
import numpy as np, sys


def bump(a, b):
    """even C^infty bump supported in a<|zeta|<b (a<0: |zeta|<b), returns g,g',g''"""
    def g(z):
        sg = np.sign(z) if a >= 0 else 1.; y = np.abs(z) if a >= 0 else z
        u = (2 * y - a - b) / (b - a); ins = np.abs(u) < 1 - 1e-6; d = np.where(ins, 1 - u * u, 1.); e = np.where(ins, np.exp(1 - 1 / d), 0.)
        du = 2 / (b - a); e1 = e * (-2 * u / d ** 2); e2 = e * ((2 * u / d ** 2) ** 2 - 2 / d ** 2 - 8 * u * u / d ** 3)
        return e, e1 * du * sg, e2 * du * du
    return g


def kernel(z, s, eps, t, g):
    """K_L(zeta,s), the factor Y^{-1/2} is included"""
    g0, g1, g2 = g(z) if t else (0 * z, 0 * z, 0 * z)
    R2 = 1 - eps * (z * z + t * g0); R2p = -eps * (2 * z + t * g1); R2pp = -eps * (2 + t * g2)
    Y = R2 - s * z * z; Yp = R2p - 2 * s * z; Ypp = R2pp - 2 * s; x = s * z * z / R2
    a = 2 * (1 + s) * (Yp ** 2 - 2 * Y * Ypp) * Y ** -.5 * (4 * (1 + s) * Y + Yp ** 2) ** -1.5 * np.sqrt(R2) * (1 - 8 * x * (1 - x))
    return a * (np.sqrt(R2) - z * R2p / (2 * np.sqrt(R2))) * (s + eps) / (1 + s)


def nodes(n, zmax):
    u = np.linspace(0, np.arcsinh(2 * zmax), n + 1); return np.sinh(u) / 2


XG, WG = np.polynomial.legendre.leggauss(10)


def null_solutions(eps, t, g, z):
    n = len(z) - 1; F = np.zeros((n + 1, 2)); F[0, 0] = 1.; F[1] = [1., z[1] ** 2]
    for i in range(2, n + 1):
        zi = z[i]; s = (1 - eps * (zi * zi + (t * g(np.array([zi]))[0][0] if t else 0))) / zi ** 2
        ps = np.arccos(np.minimum(z[:i + 1] / zi, 1)); u = np.arcsinh(zi * ps); a, b = u[1:], u[:-1]          # zeta = zi cos(psi), psi = sinh(u)/zi
        p = (a + b)[:, None] / 2 + (b - a)[:, None] / 2 * XG; w = (b - a)[:, None] / 2 * WG * np.cosh(p) / zi; p = np.sinh(p) / zi; ze = zi * np.cos(p)
        K = kernel(ze, s, eps, t, g) * w * zi * np.sin(p); v = np.arcsinh(2 * ze); vn = np.arcsinh(2 * z[:i + 1]); lam = (v - vn[:-1, None]) / (vn[1:] - vn[:-1])[:, None]
        c = np.zeros(i + 1); c[:-1] += (K * (1 - lam)).sum(1); c[1:] += (K * lam).sum(1); F[i] = -(c[:-1] @ F[:i]) / c[-1]
    return F


def W(h, t, g, n, psi=None):
    eps = h ** -2.; z = nodes(n, h / np.sqrt(2)); F = null_solutions(eps, t, g, z); P = null_solutions(eps, 0, g, z) if psi is None else psi
    x, w = np.polynomial.legendre.leggauss(8); ue = np.arcsinh(2 * z); a, b = ue[:-1], ue[1:]; uu = ((a + b)[:, None] / 2 + (b - a)[:, None] / 2 * x).ravel(); ww = ((b - a)[:, None] / 2 * w).ravel() * np.cosh(uu) / 2; zz = np.sinh(uu) / 2
    ip = lambda F: np.array([np.interp(uu, ue, F[:, j]) for j in (0, 1)]) * ww
    C = h * h - zz ** 2; K = kernel(zz[None, :], (1 / C - eps)[:, None], eps, t, g); M = ip(P) @ K @ ip(F).T
    o = [np.linalg.det(np.array([Q[12], Q[24]])) / (z[24] ** 2 - z[12] ** 2) for Q in (F, P)]
    return np.linalg.det(M) / o[0] / o[1], P


if __name__ == '__main__':
    g = bump(float(sys.argv[1]), float(sys.argv[2])); n = int(sys.argv[3])
    for h in (5, 10, 20, 40, 80):
        out = []; P = None
        for t in (0, -.4, -.2, -.05, .05, .2, .4):
            d, P = W(h, t, g, n, P); out.append("t=%+.2f: %+.3e" % (t, d * h ** 12))
        print("h=%g  h^12 det W:  " % h + "  ".join(out), flush=True)
