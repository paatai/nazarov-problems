# Curated by Paata Ivanisvili
"""Mode-m matrix of the linearized perimeter operator at bodies of revolution with radial function r(z), z=x_3 on S^2:
DP(L)f(u) = int_{u^perp} w f dphi,  w = rho kappa = rho^2 (rho^2+2rho'^2-rho rho'')/(rho^2+rho'^2)^{3/2} / rho ... (see weight()).
Reports sign of det (mode m, Galerkin with N functions) relative to the ball, for several shapes.  Exploration only."""
import numpy as np, sys
from ellipsoid_modes import legendre_table


def weight(r, r1, r2, tau, z):
    """rho=r(z), z=tau sin phi: rho_phi = r' tau cos phi, rho_phiphi = r''(tau^2-z^2)-r' z; w = rho kappa"""
    p1sq = r1 ** 2 * (tau ** 2 - z ** 2); p2 = r2 * (tau ** 2 - z ** 2) - r1 * z
    return r * (r ** 2 + 2 * p1sq - r * p2) / (r ** 2 + p1sq) ** 1.5


def superell(p, h):
    def f(z):
        z = np.abs(z); s = np.sqrt(np.maximum(1 - z ** 2, 1e-300))
        q = s ** p + (z / h) ** p; q1 = -p * z * s ** (p - 2) + p * z ** (p - 1) / h ** p
        q2 = -p * s ** (p - 2) + p * (p - 2) * z ** 2 * s ** (p - 4) + p * (p - 1) * z ** (p - 2) / h ** p
        r = q ** (-1 / p); r1 = -1 / p * q ** (-1 / p - 1) * q1; r2 = -1 / p * (q ** (-1 / p - 1) * q2 + (-1 / p - 1) * q ** (-1 / p - 2) * q1 ** 2)
        return r, r1, r2
    return f


def mode_matrix(body, m, N, na=None, nph=None):
    L = m + 2 * N + 1; na = na or 3 * L; nph = nph or 8 * L
    x, w = np.polynomial.legendre.leggauss(na); x = (x + 1) / 2; w = w / 2       # x = cos(alpha) in (0,1), half range by symmetry
    ph = (np.arange(nph) + .5) * 2 * np.pi / nph; tau = np.sqrt(1 - x ** 2)
    z = tau[:, None] * np.sin(ph); e = (-x[:, None] * np.sin(ph) + 1j * np.cos(ph)) / np.sqrt(1 - z ** 2)
    r, r1, r2 = body(z); sg = np.sign(z); W = weight(r, r1 , r2, tau[:, None], np.abs(z))
    F = W * (e ** m).real * 2 * np.pi / nph; st = 0 if m % 2 == 0 else 1
    Pv = legendre_table(m, L, x)[st::2][:N]; Py = legendre_table(m, L, z.ravel())[st::2][:N].reshape(N, na, nph)
    return 2 * np.einsum('ka,la,a->kl', Pv, np.einsum('laf,af->la', Py, F), w), W.min()


if __name__ == '__main__':
    ball = lambda z: (np.ones_like(z), 0 * z, 0 * z)
    for m in (0, 1, 2, 3, 4, 5, 6):
        for p in (1.2, 1.5, 2., 3., 4., 6.):
            out = []
            for h in (.1, .25, .5, 1., 2., 4., 10.):
                row = []
                for N in (12, 18, 24):
                    A, wm = mode_matrix(superell(p, h), m, N); B, _ = mode_matrix(ball, m, N)
                    row.append('+' if np.linalg.slogdet(A)[0] * np.linalg.slogdet(B)[0] > 0 else '-')
                out.append("h=%g:%s" % (h, "".join(row)))
            print("m=%d p=%.1f  " % (m, p) + "  ".join(out), flush=True)
