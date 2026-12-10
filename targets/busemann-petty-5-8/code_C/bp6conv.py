"""Convex-by-construction residual for (BP5) on bodies of revolution in R^n (n even, default 6).

Unknown: log of the curvature radius of the meridian as a function of the normal angle alpha (angle from the axis),
    log varrho(alpha) = sum_{j=0}^{N} c_j T_j(t),  t = cos 2 alpha,
so varrho > 0 (strict convexity, positive curvature).  The support function solves h'' + h = varrho, even about 0 and pi/2:
if varrho = sum a_j cos(2 j alpha) then h = sum a_j cos(2 j alpha) / (1 - 4 j^2)  (the a_j are the Chebyshev coefficients
of varrho in t, computed by a DCT on Chebyshev points of the first kind).
Support curve Y(alpha) = h (sin a, cos a) + h' (cos a, -sin a); sine of its elevation z(alpha) = Y_y/|Y| (decreasing 1 -> 0);
g(z(alpha)) = |Y(alpha)|^(n-1).  g(s x_k) at Gauss nodes by vectorised Newton inversion of z (complex arithmetic OK).
Residual: r(alpha_i) = log( h(alpha_i) A(sin alpha_i) / (beta Z R^(n-1)) ), A(s) = int_0^1 g(s x)(1-x^2)^((n-4)/2) dx,
plus penalties  W (R - 1), W (Z - 1)  (GL normalisation).  (BP5) <=> r = 0 on (0, pi/2].
"""
import numpy as np
from numpy.polynomial import chebyshev as C
from numpy.polynomial.legendre import leggauss
from scipy.special import beta as Beta


def gl01(m):
    x, w = leggauss(m)
    return 0.5 * (x + 1), 0.5 * w


class BPC:
    def __init__(self, N, n=6, ncol=None, nquad=None, ndct=None, Wn=1e2):
        self.N = N
        self.n = n
        self.p = (n - 4) // 2
        self.beta = 0.5 * Beta(0.5, self.p + 1)
        ncol = ncol or 2 * N + 10
        k = np.arange(ncol + 1)
        t = np.cos(np.pi * k / ncol)[1:]
        self.alpha = 0.5 * np.arccos(t)
        self.xq, self.wq = gl01(nquad or max(100, 5 * N))
        self.wk = self.wq * (1 - self.xq ** 2) ** self.p
        self.ndct = ndct or max(256, 8 * N)
        j = np.arange(self.ndct)
        self.tdct = np.cos(np.pi * (j + 0.5) / self.ndct)
        self.Tmat = np.cos(np.outer(np.arange(self.ndct), np.pi * (j + 0.5) / self.ndct))  # T_k(t_j)
        self.Wn = Wn

    def hcoef(self, c):
        """Chebyshev (= Fourier cos 2j alpha) coefficients of h."""
        vr = np.exp(C.chebval(self.tdct, c))
        a = (2.0 / self.ndct) * (self.Tmat @ vr)
        a[0] *= 0.5
        kk = np.arange(self.ndct)
        return a / (1 - 4.0 * kk ** 2)

    def h_hp(self, hc, alpha):
        t = np.cos(2 * alpha)
        h = C.chebval(t, hc)
        dh_dt = C.chebval(t, C.chebder(hc))
        return h, dh_dt * (-2 * np.sin(2 * alpha))

    def curve(self, hc, c, alpha):
        h, hp = self.h_hp(hc, alpha)
        sa, ca = np.sin(alpha), np.cos(alpha)
        Yx = h * sa + hp * ca
        Yy = h * ca - hp * sa
        return h, hp, Yx, Yy

    def invert_z(self, hc, c, target, iters=8):
        """alpha with z(alpha) = target (z = sin of elevation of the support point), vectorised Newton."""
        dtype = complex if np.iscomplexobj(c) else float
        target = np.real(target)
        # monotone table (real parts) for the initial guess
        ag = np.linspace(0, np.pi / 2, 4001)
        _, _, Yx, Yy = self.curve(np.real(hc), np.real(c), ag)
        zg = Yy / np.sqrt(Yx ** 2 + Yy ** 2)
        al = np.interp(target, zg[::-1], ag[::-1]).astype(dtype)
        use_w = target > 0.7
        wt = np.sqrt(1 - target ** 2)
        for _ in range(iters):
            h, hp, Yx, Yy = self.curve(hc, c, al)
            vr = np.exp(C.chebval(np.cos(2 * al), c))
            Ypx, Ppy = vr * np.cos(al), -vr * np.sin(al)
            r2 = Yx * Yx + Yy * Yy
            r = np.sqrt(r2)
            dot = Yx * Ypx + Yy * Ppy
            F = np.where(use_w, Yx / r - wt, Yy / r - target)
            dF = np.where(use_w, (Ypx * r2 - Yx * dot) / (r2 * r), (Ppy * r2 - Yy * dot) / (r2 * r))
            al = al - F / dF
            ar = np.clip(np.real(al), 0, np.pi / 2)
            al = ar + 1j * np.imag(al) if dtype is complex else ar
        return al

    def g_at(self, hc, c, z):
        al = self.invert_z(hc, c, z)
        h, hp, Yx, Yy = self.curve(hc, c, al)
        return (Yx * Yx + Yy * Yy) ** ((self.n - 1) / 2)

    def A(self, hc, c, s):
        z = np.outer(s, self.xq)
        shp = z.shape
        g = self.g_at(hc, c, z.ravel()).reshape(shp)
        return g @ self.wk

    def RZ(self, hc):
        Z = C.chebval(1.0, hc)
        R = C.chebval(-1.0, hc)
        return R, Z

    def residual_core(self, c, alpha=None):
        alpha = self.alpha if alpha is None else alpha
        hc = self.hcoef(c)
        R, Z = self.RZ(hc)
        h, _ = self.h_hp(hc, alpha)
        A = self.A(hc, c, np.sin(alpha))
        return np.log(h * A / (self.beta * Z * R ** (self.n - 1))), R, Z

    def residual(self, c):
        r, R, Z = self.residual_core(c)
        return np.concatenate([r, [self.Wn * (R - 1), self.Wn * (Z - 1)]])

    def jac(self, c, fun=None):
        fun = fun or self.residual
        eps = 1e-30
        f0 = fun(c)
        J = np.empty((len(f0), len(c)))
        for j in range(len(c)):
            cc = c.astype(complex)
            cc[j] += 1j * eps
            J[:, j] = fun(cc).imag / eps
        return J

    def moments(self, c, nq=300):
        hc = self.hcoef(c)
        z, w = gl01(nq)
        g = self.g_at(hc, c, z)
        return float(np.sum(w * g)), float(np.sum(w * g * (1 - z ** 2)))

    def rho_of_psi(self, c, psi):
        """radial function at angle psi from the axis (z = cos psi)."""
        hc = self.hcoef(c)
        return self.g_at(hc, c, np.cos(psi)) ** (1.0 / (self.n - 1))


def c_ellipse(N, R, Z, nfit=400):
    """Chebyshev coefficients of log varrho for the ellipse with semi-axes R (equatorial), Z (polar): varrho = R^2 Z^2 / h^3."""
    j = np.arange(nfit)
    t = np.cos(np.pi * (j + 0.5) / nfit)
    al = 0.5 * np.arccos(t)
    h = np.sqrt(R ** 2 * np.sin(al) ** 2 + Z ** 2 * np.cos(al) ** 2)
    y = np.log(R ** 2 * Z ** 2 / h ** 3)
    return C.chebfit(t, y, N)
