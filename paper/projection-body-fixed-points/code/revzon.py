"""Helpers for zonoids of revolution K = Z(psi(v_3^2) sigma) in R^3.

W(s) = (2/pi) int_0^1 sqrt((1-x)/x) psi(s x) dx,  U(s) = (2/pi) int_0^1 sqrt(x/(1-x)) psi(s x) dx.
Both are computed with Gauss-Jacobi rules on [0,1], normalised to total mass 1.
"""
import numpy as np
from scipy.special import roots_jacobi, roots_legendre


def gj01(n, a, b):
    """Nodes/weights on [0,1] for the weight x^a (1-x)^b, normalised to sum 1."""
    y, w = roots_jacobi(n, b, a)  # weight (1-y)^b (1+y)^a on [-1,1]
    x = (1.0 + y) / 2.0
    w = w / w.sum()
    return x, w


def rules(n=200):
    xW, wW = gj01(n, -0.5, 0.5)  # x^{-1/2}(1-x)^{1/2}
    xU, wU = gj01(n, 0.5, -0.5)  # x^{1/2}(1-x)^{-1/2}
    xV, wV = gj01(n, -0.5, -0.5)  # arcsine
    return (xW, wW), (xU, wU), (xV, wV)


_R = rules(200)


def W_of(psi, s, R=None):
    (xW, wW), _, _ = R or _R
    s = np.atleast_1d(np.asarray(s, float))
    return (psi(np.outer(s, xW)) * wW).sum(axis=1)


def U_of(psi, s, R=None):
    _, (xU, wU), _ = R or _R
    s = np.atleast_1d(np.asarray(s, float))
    return (psi(np.outer(s, xU)) * wU).sum(axis=1)


def V_of(psi, s, R=None):
    _, _, (xV, wV) = R or _R
    s = np.atleast_1d(np.asarray(s, float))
    return (psi(np.outer(s, xV)) * wV).sum(axis=1)


def support(psi, theta_u, nb=200, nphi=400):
    """h_K(u) for u=(sin th,0,cos th), K = Z(psi(v_3^2) sigma); aligned spectral quadrature.

    h(u) = int |<u,v>| psi(v_3^2) dsigma = 2 int_0^{pi/2} cos b sin b int_0^{2pi} psi(v_3^2) dphi db,
    v = cos b * u + sin b * (cos phi e' + sin phi e_2), e' = (cos th, 0, -sin th).
    """
    beta, wb = roots_legendre(nb)
    beta = (beta + 1) * np.pi / 4
    wb = wb * np.pi / 4
    phi = np.arange(nphi) * 2 * np.pi / nphi
    out = []
    for th in np.atleast_1d(theta_u):
        v3 = np.outer(np.cos(beta), np.ones(nphi)) * np.cos(th) - np.outer(np.sin(beta), np.cos(phi)) * np.sin(th)
        inner = psi(v3 ** 2).sum(axis=1) * (2 * np.pi / nphi)
        out.append(2 * np.sum(wb * np.cos(beta) * np.sin(beta) * inner))
    return np.array(out)


def psi_ellipsoid(a, b):
    """Generating density (in t=v_3^2) of the ellipsoid diag(a,a,b)B."""
    return lambda t: 1.0 / (2 * np.pi * a * a * b * ((1 - t) / a ** 2 + t / b ** 2) ** 2)
