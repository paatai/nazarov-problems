# Curated by Paata Ivanisvili
"""Cylinder limit of mode 4: int_0^{sqrt C} k(C-z^2)(1-8 z^2(C-z^2)/C^2) f(z) dz = 0 for all C>0, k(t)=t^{-1/2}(1+t)^{-3/2}.
Null solutions f^(0)=1+O(z^4), f^(1)=z^2+O(z^4); fhat_1=f^(1)+c f^(0) with int fhat_1=0.  Prints moments and the predicted slope
c_g = -(1/2) m_0^2 M_2 int_0^oo g'' fhat_1 of N^10 det W(t), g=bump(a,b).  Evidence only."""
import numpy as np, sys
from wmatrix import bump, nodes, XG, WG


def null_cyl(z):
    n = len(z) - 1; F = np.zeros((n + 1, 2)); F[0, 0] = 1.; F[1] = [1., z[1] ** 2]
    for i in range(2, n + 1):
        zi = z[i]; C = zi * zi; ps = np.arccos(np.minimum(z[:i + 1] / zi, 1)); u = np.arcsinh(zi * ps); a, b = u[1:], u[:-1]
        p = (a + b)[:, None] / 2 + (b - a)[:, None] / 2 * XG; w = (b - a)[:, None] / 2 * WG * np.cosh(p) / zi; p = np.sinh(p) / zi; ze = zi * np.cos(p); D = (zi * np.sin(p)) ** 2
        K = (1 + D) ** -1.5 * (1 - 8 * ze ** 2 * D / C ** 2) * w                       # dz/sqrt(C-z^2) = dpsi
        v = np.arcsinh(2 * ze); vn = np.arcsinh(2 * z[:i + 1]); lam = (v - vn[:-1, None]) / (vn[1:] - vn[:-1])[:, None]
        c = np.zeros(i + 1); c[:-1] += (K * (1 - lam)).sum(1); c[1:] += (K * lam).sum(1); F[i] = -(c[:-1] @ F[:i]) / c[-1]
    return F


if __name__ == '__main__':
    a, b = float(sys.argv[1]), float(sys.argv[2]); g = bump(a, b)
    for n, zmax in ((200, 60.), (400, 60.), (400, 200.)):
        z = nodes(n, zmax); F = null_cyl(z); T = np.array([[1, z[12] ** 2], [1, z[24] ** 2]]); al = np.linalg.solve(T, F[[12, 24]]); F = F @ np.linalg.inv(al)
        x, w = np.polynomial.legendre.leggauss(8); ue = np.arcsinh(2 * z); A, B = ue[:-1], ue[1:]; uu = ((A + B)[:, None] / 2 + (B - A)[:, None] / 2 * x).ravel(); ww = ((B - A)[:, None] / 2 * w).ravel() * np.cosh(uu) / 2; zz = np.sinh(uu) / 2
        f = np.array([np.interp(uu, ue, F[:, j]) for j in (0, 1)]); m = f @ ww; f1 = f[1] - m[1] / m[0] * f[0]; M2 = (zz ** 2 * f1) @ ww; I = (g(zz)[2] * f1) @ ww
        print("n=%d zmax=%g  m_0=%.4f  c=%.4f  M_2=%.4f  int g'' f1=%.4f  predicted slope %.4f" % (n, zmax, m[0], -m[1] / m[0], M2, I, -.5 * m[0] ** 2 * M2 * I))
        for q in (0.01, .5, 1, 1.5, 2, 3, 5, 10, 20): print("   z=%5.2f f0=%+.3e fhat_1=%+.3e  z^3 f0=%+.3f z^5 fhat_1=%+.3f" % (q, np.interp(q, zz, f[0]), np.interp(q, zz, f1), q ** 3 * np.interp(q, zz, f[0]), q ** 5 * np.interp(q, zz, f1)) if n == 400 and zmax < 100 else "", end="\n" if n == 400 and zmax < 100 else "")
