"""Shared helpers: Legendre data in the rescaled units of S^2(nu), nu = sqrt(n(n+1)).

k(rho)   = P_n(cos(rho/nu))                     covariance of f along a geodesic
k'(rho), k''(rho)                               rho-derivatives
qt(rho)  = P_n'(cos(rho/nu)) / nu^2             Cov(d_2 f(p), d_2 f(q)), e_2 normal to the great circle
A = diag(1, 1/2, 1/2) = Cov(f, d_1 f, d_2 f) at one point
B = Cov(U(p), U(q)) = [[k, k', 0], [-k', -k'', 0], [0, 0, qt]]
S = A - B^T A^{-1} B = Cov(U(q) | U(p)),  s(rho) = det S.
"""
import numpy as np
import mpmath as mp


def legendre_P_dP_ddP(n, x):
    """P_n, P_n', P_n'' at x (numpy array, |x|<=1) by the stable forward recurrences."""
    x = np.asarray(x, dtype=float)
    P0, P1 = np.ones_like(x), x.copy()
    dP0, dP1 = np.zeros_like(x), np.ones_like(x)
    ddP0, ddP1 = np.zeros_like(x), np.zeros_like(x)
    if n == 0:
        return P0, dP0, ddP0
    for k in range(1, n):
        P2 = ((2 * k + 1) * x * P1 - k * P0) / (k + 1)
        dP2 = dP0 + (2 * k + 1) * P1
        ddP2 = ddP0 + (2 * k + 1) * dP1
        P0, P1, dP0, dP1, ddP0, ddP1 = P1, P2, dP1, dP2, ddP1, ddP2
    return P1, dP1, ddP1


def legendre_P_dP_ddP_mp(n, x):
    """Same in mpmath (scalar)."""
    x = mp.mpf(x)
    P0, P1 = mp.mpf(1), x
    dP0, dP1 = mp.mpf(0), mp.mpf(1)
    ddP0, ddP1 = mp.mpf(0), mp.mpf(0)
    if n == 0:
        return P0, dP0, ddP0
    for k in range(1, n):
        P2 = ((2 * k + 1) * x * P1 - k * P0) / (k + 1)
        dP2 = dP0 + (2 * k + 1) * P1
        ddP2 = ddP0 + (2 * k + 1) * dP1
        P0, P1, dP0, dP1, ddP0, ddP1 = P1, P2, dP1, dP2, ddP1, ddP2
    return P1, dP1, ddP1


def kernel_data(n, rho):
    """k, k', k'', qt at rho (numpy)."""
    nu = np.sqrt(n * (n + 1.0))
    th = np.asarray(rho, dtype=float) / nu
    c, s = np.cos(th), np.sin(th)
    P, dP, ddP = legendre_P_dP_ddP(n, c)
    k = P
    k1 = -s * dP / nu
    k2 = (s * s * ddP - c * dP) / nu ** 2
    qt = dP / nu ** 2
    return k, k1, k2, qt


def kernel_data_mp(n, rho):
    nu = mp.sqrt(mp.mpf(n) * (n + 1))
    th = mp.mpf(rho) / nu
    c, s = mp.cos(th), mp.sin(th)
    P, dP, ddP = legendre_P_dP_ddP_mp(n, c)
    return P, -s * dP / nu, (s * s * ddP - c * dP) / nu ** 2, dP / nu ** 2


def detS_from_entries(k, k1, k2, qt):
    """det S, S = A - B^T A^{-1} B, using the block structure.

    Even block (f, d_1 f): S_e = A_e - B_e^T A_e^{-1} B_e, A_e = diag(1, 1/2), B_e = [[k, k1], [-k1, -k2]].
    Odd block (d_2 f): S_o = 1/2 - 2 qt^2.
    """
    # B_e^T A_e^{-1} B_e with A_e^{-1} = diag(1, 2)
    m11 = k * k + 2 * k1 * k1
    m12 = k * k1 + 2 * k1 * k2
    m22 = k1 * k1 + 2 * k2 * k2
    s11 = 1 - m11
    s12 = -m12
    s22 = 0.5 - m22
    det_e = s11 * s22 - s12 * s12
    det_o = 0.5 - 2 * qt * qt
    return det_e * det_o, det_e, det_o


def detS(n, rho):
    return detS_from_entries(*kernel_data(n, rho))[0]


def detS_mp(n, rho):
    return detS_from_entries(*kernel_data_mp(n, rho))[0]


def D4(n):
    lam = n * (n + 1.0)
    return (lam - 2) ** 2 * (lam - 6) / (512 * lam ** 3)
