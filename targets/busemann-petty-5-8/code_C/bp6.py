"""Spectral residual for (BP5) on bodies of revolution in R^n (n = 6 by default), normalised R = Z = 1.

Unknown: log rho(psi) = P(x), x = cos(2 psi) in [-1, 1] (psi = angle from the axis), P(x) = (1 - x^2) Q(x),
Q = sum_{j<m} q_j T_j(x) (Chebyshev).  Then rho(0) = rho(pi/2) = 1 (Z = R = 1), and rho is automatically even about
psi = 0 and psi = pi/2.

(BP5) for bodies of revolution (Paper 95, Lemma lem:section):  H(s) * A_n[g](s) = C, with
    g(z) = rho(arccos z)^(n-1),   A(s) := int_0^1 g(s x) (1 - x^2)^((n-4)/2) dx,   H(s) = h(arcsin s).
With R = Z = 1 the value at s = 0 forces C = beta, beta = int_0^1 (1-x^2)^((n-4)/2) dx, so the predicted support function is
    h_pred(alpha) = beta / A(sin alpha).
Residual (explicit, analytic in the coefficients): the support-point curve of h_pred,
    Y(alpha) = h_pred (sin a, cos a) + h_pred' (cos a, -sin a)        [coordinates (equatorial, polar)]
must lie on the meridian:  r(alpha) = log|Y(alpha)| - P(cos 2 psi_Y(alpha)),  cos 2 psi_Y = (Y_y^2 - Y_x^2)/|Y|^2.
r is a smooth function of t = cos(2 alpha); r(t = 1) = 0 identically.  If h_pred'' + h_pred > 0 and r = 0, then h_pred is the
support function of the meridian, i.e. (BP5) holds.  Jacobians by complex-step differentiation (everything is analytic).
"""
import numpy as np
from numpy.polynomial import chebyshev as C
from numpy.polynomial.legendre import leggauss
from scipy.special import beta as Beta


def gl01(m):
    x, w = leggauss(m)
    return 0.5 * (x + 1), 0.5 * w


class BP:
    def __init__(self, m, n=6, ncol=None, nquad=None):
        self.m = m                      # number of free Chebyshev coefficients of Q
        self.n = n
        self.p = (n - 4) / 2.0
        self.beta = 0.5 * Beta(0.5, self.p + 1)
        ncol = ncol or 2 * m + 8
        nquad = nquad or max(120, 6 * m)
        # collocation in t = cos 2 alpha: Chebyshev points of the second kind, t = 1 removed (residual vanishes there)
        k = np.arange(ncol + 1)
        t = np.cos(np.pi * k / ncol)[1:]
        self.t = t
        self.alpha = 0.5 * np.arccos(t)
        self.s = np.sin(self.alpha)
        self.xq, self.wq = gl01(nquad)
        if self.p == int(self.p):
            self.wk = self.wq * (1 - self.xq ** 2) ** self.p
        else:
            raise NotImplementedError("non-integer (n-4)/2: use Gauss-Jacobi")
        self.wk1 = self.wk * self.xq

    # --- the radial function -------------------------------------------------------------------
    def Pcoef(self, q):
        """Chebyshev coefficients of P = (1 - x^2) Q."""
        one_m_x2 = np.array([0.5, 0.0, -0.5])  # 1 - x^2 = 1/2 - T_2/2
        return C.chebmul(one_m_x2, q)

    def logrho_x(self, q, x):
        return C.chebval(x, self.Pcoef(q))

    def g_and_dg(self, q, z):
        """g(z) = rho^(n-1) with x = 2 z^2 - 1, and dg/dz."""
        Pc = self.Pcoef(q)
        x = 2 * z * z - 1
        P = C.chebval(x, Pc)
        dP = C.chebval(x, C.chebder(Pc))
        g = np.exp((self.n - 1) * P)
        return g, g * (self.n - 1) * dP * 4 * z

    # --- section function and predicted support function --------------------------------------
    def A_and_dA(self, q, s):
        z = np.outer(s, self.xq)
        g, dg = self.g_and_dg(q, z)
        return g @ self.wk, dg @ self.wk1

    def hpred(self, q, alpha):
        s = np.sin(alpha)
        A, dA = self.A_and_dA(q, s)
        H = self.beta / A
        dH = -self.beta * dA / A ** 2
        return H, dH * np.cos(alpha)

    def residual(self, q, alpha=None):
        alpha = self.alpha if alpha is None else alpha
        h, hp = self.hpred(q, alpha)
        sa, ca = np.sin(alpha), np.cos(alpha)
        Yx = h * sa + hp * ca
        Yy = h * ca - hp * sa
        r2 = Yx * Yx + Yy * Yy
        xY = (Yy * Yy - Yx * Yx) / r2
        return 0.5 * np.log(r2) - self.logrho_x(q, xY)

    def jac(self, q, fun=None):
        fun = fun or self.residual
        eps = 1e-30
        J = np.empty((len(fun(q)), len(q)))
        for j in range(len(q)):
            qc = q.astype(complex)
            qc[j] += 1j * eps
            J[:, j] = fun(qc).imag / eps
        return J

    # --- diagnostics ---------------------------------------------------------------------------
    def moments(self, q, nq=400):
        z, w = gl01(nq)
        g, _ = self.g_and_dg(q, z)
        mu1 = float(np.sum(w * g))                      # int_0^1 g
        mu2 = float(np.sum(w * g * (1 - z ** 2)))       # int_0^1 g (1 - z^2)
        return mu1, mu2

    def r_e(self, q):
        """equatorial curvature radius (n >= 5): r_e = (n-4) R (mu'/mu - 1) (constructor B, Prop. 2.1); for n = 6 mu' = mu1."""
        mu1, mu2 = self.moments(q)
        return (self.n - 4) * (mu1 / mu2 - 1)

    def curvature(self, q, psi):
        """curvature of the meridian r = rho(psi): (rho^2 + 2 rho'^2 - rho rho'')/(rho^2 + rho'^2)^(3/2)."""
        Pc = self.Pcoef(q)
        x = np.cos(2 * psi)
        P = C.chebval(x, Pc)
        dP = C.chebval(x, C.chebder(Pc))
        d2P = C.chebval(x, C.chebder(Pc, 2))
        xp = -2 * np.sin(2 * psi)
        xpp = -4 * np.cos(2 * psi)
        L1 = dP * xp                       # (log rho)'
        L2 = d2P * xp ** 2 + dP * xpp      # (log rho)''
        rho = np.exp(P)
        r1 = rho * L1
        r2 = rho * (L2 + L1 ** 2)
        return (rho ** 2 + 2 * r1 ** 2 - rho * r2) / (rho ** 2 + r1 ** 2) ** 1.5

    def hpp_plus_h(self, q, alpha):
        """h_pred + h_pred'' (curvature radius of the predicted support function), by complex-step-free finite form."""
        # h(alpha) = F(sin^2 alpha) is smooth; use spectral differentiation in t = cos 2 alpha on a fine grid
        h, hp = self.hpred(q, alpha)
        dl = 1e-4
        hp_p = self.hpred(q, alpha + dl)[1]
        hp_m = self.hpred(q, alpha - dl)[1]
        return h + (hp_p - hp_m) / (2 * dl)


def rho_ellipse(R, Z, psi):
    return 1.0 / np.sqrt(np.sin(psi) ** 2 / R ** 2 + np.cos(psi) ** 2 / Z ** 2)


def fit_q(bp, logrho_fun, nfit=400):
    """least-squares Chebyshev fit of log rho(psi) (with log rho(0) = log rho(pi/2) = 0) in the basis (1 - x^2) T_j."""
    x = np.cos(np.pi * (np.arange(nfit) + 0.5) / nfit)
    psi = 0.5 * np.arccos(x)
    y = logrho_fun(psi)
    V = np.stack([(1 - x ** 2) * C.chebval(x, np.eye(bp.m)[j]) for j in range(bp.m)], 1)
    q, *_ = np.linalg.lstsq(V, y, rcond=None)
    return q
