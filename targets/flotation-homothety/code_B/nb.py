"""Numerics for constructor B (evidence only).

Origin-symmetric body with support function h(t) = 1 + sum_k (a_k cos k t + b_k sin k t), k even.
Chord endpoint normal angle beta_+(theta,u): root of G(beta) = h(beta)cos(beta-theta) - h'(beta)sin(beta-theta) - u
in (theta, theta+pi).  b(theta,u) = <x(beta_+), e'(theta)>,  Xi = d^2 b/du^2 = -1/(r(beta_+) sin^3(beta_+-theta)).
Phi_lam(theta) = 1/2 int_0^{h(theta)} ell(theta, lam v) dv,  ell(theta,u) = b(theta,u) + b(theta,-u).
E_lam(theta)   = 1/4 int_0^{h(theta)} (h(theta)-s)^2 Lambda(theta, lam s) ds,  Lambda = Xi(theta,u) + Xi(theta,-u).
psi(theta) = beta_+(theta, 0);  G_lam = E_lam o psi - E_lam.
"""
import numpy as np

GL_X, GL_W = np.polynomial.legendre.leggauss(40)


class Body:
    def __init__(self, coef):
        """coef: dict k -> (a_k, b_k) for even k >= 2 (the constant term is 1)."""
        self.k = np.array(sorted(coef), dtype=float)
        self.a = np.array([coef[int(k)][0] for k in self.k], dtype=float)
        self.b = np.array([coef[int(k)][1] for k in self.k], dtype=float)

    def h(self, t, d=0):
        t = np.asarray(t, float)
        kt = np.multiply.outer(t, self.k)
        C, S = np.cos(kt), np.sin(kt)
        if d % 4 == 0:
            v = C * self.a + S * self.b
        elif d % 4 == 1:
            v = -S * self.a + C * self.b
        elif d % 4 == 2:
            v = -(C * self.a + S * self.b)
        else:
            v = S * self.a - C * self.b
        out = (v * self.k ** d).sum(axis=-1)
        return out + (1.0 if d == 0 else 0.0)

    def r(self, t, d=0):
        return self.h(t, d) + self.h(t, d + 2)

    def beta_plus(self, theta, u, tol=1e-15):
        theta = np.asarray(theta, float)
        u = np.asarray(u, float)
        beta = theta + np.arccos(np.clip(u, -1, 1))
        for _ in range(80):
            tau = beta - theta
            G = self.h(beta) * np.cos(tau) - self.h(beta, 1) * np.sin(tau) - u
            dG = -self.r(beta) * np.sin(tau)
            step = G / dG
            beta = beta - step
            if np.max(np.abs(step)) < tol:
                break
        return beta

    def bfun(self, theta, u):
        beta = self.beta_plus(theta, u)
        tau = beta - theta
        return self.h(beta) * np.sin(tau) + self.h(beta, 1) * np.cos(tau)

    def Xi(self, theta, u):
        beta = self.beta_plus(theta, u)
        return -1.0 / (self.r(beta) * np.sin(beta - theta) ** 3)

    def ell(self, theta, u):
        return self.bfun(theta, u) + self.bfun(theta, -u)

    def Phi(self, lam, theta):
        theta = np.atleast_1d(np.asarray(theta, float))
        H = self.h(theta)
        v = 0.5 * (GL_X[None, :] + 1) * H[:, None]
        w = 0.5 * GL_W[None, :] * H[:, None]
        th = np.repeat(theta[:, None], len(GL_X), axis=1)
        return 0.5 * (self.ell(th, lam * v) * w).sum(axis=1)

    def Phi0(self, theta):
        theta = np.atleast_1d(np.asarray(theta, float))
        return self.h(theta) * self.bfun(theta, 0 * theta)

    def E(self, lam, theta):
        theta = np.atleast_1d(np.asarray(theta, float))
        H = self.h(theta)
        s = 0.5 * (GL_X[None, :] + 1) * H[:, None]
        w = 0.5 * GL_W[None, :] * H[:, None]
        th = np.repeat(theta[:, None], len(GL_X), axis=1)
        Lam = self.Xi(th, lam * s) + self.Xi(th, -lam * s)
        return 0.25 * (((H[:, None] - s) ** 2) * Lam * w).sum(axis=1)

    def psi(self, theta):
        theta = np.asarray(theta, float)
        return self.beta_plus(theta, 0 * theta)

    def G(self, lam, theta):
        return self.E(lam, self.psi(theta)) - self.E(lam, theta)


def m_k(lam, k):
    """multiplier of D Phi_lam(1) on frequency k (even, k != 0)."""
    al = np.arccos(lam)
    return np.sin(al) - np.sin(k * al) / (k * np.cos(al))


def ip(k):
    return np.cos(k * np.pi / 2)  # i^k for even k (real)
