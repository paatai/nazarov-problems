"""Independent solver for the scalar equation (E)  psi(1-s) = U(s) W(s)  on [0,1].

Discretization chosen to differ from the three implementations in code/:
  * unknowns: values of psi at the N Chebyshev points of the FIRST kind t_j = (1 - cos((2j+1)pi/(2N)))/2
    (symmetric: t_{N-1-j} = 1 - t_j, so psi(1 - t_i) is a permutation of the unknowns);
  * W(s) = (4/pi) int_0^{pi/2} cos^2(th) psi(s sin^2 th) dth,  U(s) = (4/pi) int_0^{pi/2} sin^2(th) psi(s sin^2 th) dth
    (x = sin^2 th in W = (2/pi) int sqrt((1-x)/x) psi(sx) dx), by Gauss-Legendre in th with M nodes
    (no Gauss-Jacobi rule, no trapezoidal rule);
  * psi between nodes: first-kind barycentric interpolation; Chebyshev coefficients by the DCT-II formula.
Plain Newton, no deflation.
"""
import numpy as np
from numpy.polynomial import chebyshev as C
from numpy.polynomial.legendre import leggauss


def nodes(N):
    j = np.arange(N)
    th = (2 * j + 1) * np.pi / (2 * N)
    t = (1 - np.cos(th)) / 2
    lam = (-1.0) ** j * np.sin(th)          # barycentric weights for first-kind points (sign absorbs the reversal)
    return t, lam


def bary(t, lam, x):
    """matrix B with (B p)(x_k) = interpolant of the nodal values p at x_k"""
    x = np.asarray(x, float)
    d = x[:, None] - t[None, :]
    exact = np.isclose(d, 0.0, atol=1e-15)
    d[exact] = 1.0
    Wt = lam[None, :] / d
    B = Wt / Wt.sum(axis=1, keepdims=True)
    rows = np.where(exact.any(axis=1))[0]
    for r in rows:
        B[r] = 0.0
        B[r, np.argmax(exact[r])] = 1.0
    return B


def cheb_coeffs(p):
    """Chebyshev coefficients (in x = 2t - 1) of the interpolant at first-kind points (values p at t_j, j=0..N-1)"""
    N = len(p)
    j = np.arange(N)
    th = (2 * j + 1) * np.pi / (2 * N)
    # t_j = (1 - cos th_j)/2  <=>  x_j = -cos th_j = cos(pi - th_j)
    n = np.arange(N)
    c = (2.0 / N) * (np.cos(np.outer(n, np.pi - th)) @ p)
    c[0] /= 2
    return c


class Ops:
    def __init__(self, N, M=None):
        self.N = N
        self.M = M or (N + 60)
        self.t, self.lam = nodes(N)
        g, wg = leggauss(self.M)
        th = (g + 1) * np.pi / 4
        wth = wg * np.pi / 4
        s2, c2 = np.sin(th) ** 2, np.cos(th) ** 2
        self.Wm = np.empty((N, N))
        self.Um = np.empty((N, N))
        for i, ti in enumerate(self.t):
            B = bary(self.t, self.lam, ti * s2)
            self.Wm[i] = (4 / np.pi) * (wth * c2) @ B
            self.Um[i] = (4 / np.pi) * (wth * s2) @ B
        self.th, self.wth, self.s2, self.c2 = th, wth, s2, c2

    def F(self, p):
        return p[::-1] - (self.Um @ p) * (self.Wm @ p)

    def J(self, p):
        W, U = self.Wm @ p, self.Um @ p
        return np.eye(self.N)[::-1] - (W[:, None] * self.Um + U[:, None] * self.Wm)

    def newton(self, p, tol=1e-13, maxit=60, damp=True):
        hist = []
        for it in range(maxit):
            f = self.F(p)
            r = np.max(np.abs(f))
            hist.append(r)
            if r < tol * max(1.0, np.max(np.abs(p)) ** 2):
                return p, True, it, hist
            d = np.linalg.solve(self.J(p), -f)
            lam = 1.0
            if damp:
                while lam > 1e-4 and np.max(np.abs(self.F(p + lam * d))) > (1 - 0.3 * lam) * r:
                    lam /= 2
            p = p + lam * d
        return p, False, maxit, hist

    # evaluation of psi, W, U anywhere (from the Chebyshev series; W, U with a finer Gauss-Legendre rule)
    def series(self, p):
        return cheb_coeffs(p)


def psi_eval(c, t):
    return C.chebval(2 * np.asarray(t, float) - 1, c)


def WU_eval(c, s, M=600):
    g, wg = leggauss(M)
    th = (g + 1) * np.pi / 4
    wth = wg * np.pi / 4
    s = np.atleast_1d(np.asarray(s, float))
    vals = psi_eval(c, np.outer(s, np.sin(th) ** 2))
    W = (4 / np.pi) * vals @ (wth * np.cos(th) ** 2)
    U = (4 / np.pi) * vals @ (wth * np.sin(th) ** 2)
    return W, U


def integral01(c):
    n = np.arange(len(c))
    w = np.where(n % 2 == 0, 1.0 / (1.0 - n.astype(float) ** 2), 0.0)   # int_0^1 T_n(2t-1) dt = (1/2) int_{-1}^1 T_n
    return float(c @ w)


def zeros01(c):
    r = C.chebroots(c)
    r = r[np.abs(r.imag) < 1e-9].real
    r = r[(r > -1 - 1e-12) & (r < 1 + 1e-12)]
    return np.sort((r + 1) / 2)


def interp_to(p_src, N_new):
    """values at the first-kind points of size N_new of the interpolant of p_src (first-kind points of size len(p_src))"""
    t_old, lam_old = nodes(len(p_src))
    t_new, _ = nodes(N_new)
    return bary(t_old, lam_old, t_new) @ p_src
