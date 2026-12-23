# Curated by Paata Ivanisvili
"""Brute force computation of M and P for bodies of revolution in R^3, from the support function only (independent of formula (1.3)):
   (a) sections: boundary points of K found by the gauge F(X) = max_v (<X,v> - h(v)) = 0 along rays inside the plane, area by the trapezoidal
   rule, maximum over the position of the plane by a polynomial through 7 points;
   (b) projections: area = (1/2) int (H^2 - H'^2) with H(s)=h(sqrt(z) cos s).
   Test: ellipsoids of revolution, where M and P are known in closed form."""
import numpy as np
from numpy.polynomial import polynomial as Po


class Direct:
    """support function only: h and h' at signed t (Chebyshev interpolants of the correction), body in R^3"""
    def __init__(self, K):
        self.K = K
    def hh(self, t):
        w, dw, x, m = self.K.fun(t)                    # x=t h+(1-t^2)h', w=h-t h'  =>  h=t x+(1-t^2) w, h'=x-t w
        return t * x + (1 - t * t) * w, x - t * w


def boundary(K, A, ex, R0=1.0, it=60):
    """for points A + s*(ex) (ex array of directions (xi, y, y')), find s>0 with A+s ex on the boundary.  By revolution the point (xi, rho) lies on
    the meridian curve; F(xi,rho) = max_t (t xi + sqrt(1-t^2) rho - h(t)) = 0 is solved for s; the inner maximum by Newton in the angle."""
    D = Direct(K); s = np.full(ex.shape[0], R0); th = None
    for k in range(it):
        X = A[None, :] + s[:, None] * ex; xi, rho = X[:, 0], np.hypot(X[:, 1], X[:, 2])
        th = np.arctan2(rho, xi) if th is None else th
        for _ in range(12):                                            # stationarity: x(t)=... <=> d/dth [cos th xi + sin th rho - h(cos th)] = 0
            t = np.cos(th); h, dh = D.hh(t.copy()); w, dw, x, m = K.fun(t.copy())
            g1 = -np.sin(th) * xi + np.cos(th) * rho + np.sin(th) * dh            # first derivative
            g2 = -np.cos(th) * xi - np.sin(th) * rho + np.cos(th) * dh - (m - w)  # second: -(1-t^2)h''= -(m-w)
            dth = -g1 / g2; th = th + dth
            if np.max(np.abs(dth)) < 1e-15:
                break
        t = np.cos(th); h, dh = D.hh(t.copy()); F = t * xi + np.sin(th) * rho - h
        dF = t * ex[:, 0] + np.sin(th) * (X[:, 1] * ex[:, 1] + X[:, 2] * ex[:, 2]) / rho
        ds = -F / dF; s = s + ds
        if np.max(np.abs(ds)) < 2e-15:
            break
    return s


def area_section(K, z, p, n=1200):
    """plane orthogonal to u=(sqrt(1-z), sqrt z, 0) through (p,0,0)"""
    q, r = np.sqrt(1 - z), np.sqrt(z); f1, f2 = np.array([r, -q, 0.]), np.array([0., 0., 1.]); al = 2 * np.pi * (np.arange(n) + .37) / n
    s = boundary(K, np.array([p, 0., 0.]), np.cos(al)[:, None] * f1 + np.sin(al)[:, None] * f2)
    return np.pi * np.mean(s ** 2)


def max_section(K, z, p0):
    st = 2e-3; ps = p0 + st * np.arange(-3, 4); A = np.array([area_section(K, z, q) for q in ps]); co = np.polyfit((ps - p0) / st, A - A[3], 6)[::-1]
    f = lambda y: Po.polyval(y, co); y = 0.
    for _ in range(20):
        y -= Po.polyval(y, Po.polyder(co)) / Po.polyval(y, Po.polyder(co, 2))
    return A[3] + f(y), p0 + st * y


def area_projection(K, z, n=6000):
    al = 2 * np.pi * (np.arange(n) + .31) / n; t = np.sqrt(z) * np.cos(al); h, dh = Direct(K).hh(t.copy()); H1 = -np.sqrt(z) * np.sin(al) * dh
    return np.pi * np.mean(h * h - H1 * H1)


class Ellipsoid:
    """semi-axes A (axis) and B"""
    def __init__(self, A, B):
        self.A, self.B = A, B
    def fun(self, t):
        A, B = self.A, self.B; h = np.sqrt(A * A * t * t + B * B * (1 - t * t)); w = B * B / h; dw = -B * B * (A * A - B * B) * t / h ** 3
        return w, dw, A * A * t / h, w - (1 - t * t) * (-B * B * (A * A - B * B) / h ** 3)


if __name__ == "__main__":
    for A, B in ((1.1, .95), (.9, 1.05)):
        K = Ellipsoid(A, B)
        for z in (.05, .3, .8, .97):
            hu = np.sqrt(A * A * (1 - z) + B * B * z); M = np.pi * A * B * B / hu; P = np.pi * A * B * B * np.sqrt((1 - z) / A ** 2 + z / B ** 2)
            print("ellipsoid (%.2f,%.2f) z=%.2f: M=%.12f, brute force - exact: M %+.1e  P %+.1e" % (A, B, z, M, max_section(K, z, .003)[0] - M, area_projection(K, z) - P))
