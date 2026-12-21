"""Fields of measures f dsigma on the unit sphere S^2 in R^3, and of their stereographic images.

Conventions (as in constructor_A.md):
  K(z) = z |z|^{-s-1},  R^s mu(x) = int K(y - x) dmu(y),  U(x) = int |x - y|^{1-s} dmu(y),
  N = (0,0,1),  Psi(x) = (x1, x2) / (1 - x3),  Phi = Psi^{-1},
  nu = Psi_*( |y - N|^{1-s} mu ),  V(xi) = int |xi - eta|^{1-s} dnu(eta),  R^s_2 nu(xi) = int K(eta - xi) dnu(eta).

All integrals over S^2 are computed in geodesic polar coordinates (theta, phi) about a centre point c on S^2,
with theta = pi * u^q (graded towards the centre, which removes the integrable singularity at y = c),
Gauss-Legendre nodes in u and trapezoidal nodes in phi.  The displacement y - c is computed from the
parametrization, (cos(theta) - 1) c + sin(theta) e(phi) with cos(theta) - 1 = -2 sin^2(theta/2), to avoid
cancellation at the innermost rings.  Numerics are evidence only.
"""
import numpy as np

NPOLE = np.array([0.0, 0.0, 1.0])


def frame(c):
    """Orthonormal e1, e2 spanning the tangent plane of S^2 at the unit vector c."""
    c = np.asarray(c, float)
    a = np.array([1.0, 0.0, 0.0]) if abs(c[0]) < 0.9 else np.array([0.0, 1.0, 0.0])
    e1 = a - (a @ c) * c
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(c, e1)
    return e1, e2


def polar_nodes(c, nu=160, nphi=192, q=None, s=1.5):
    """Nodes y (n,3), displacements y - c (n,3), weights w (n,) for int_{S^2} g dsigma, graded at c."""
    if q is None:
        q = 1.0 / (2.0 - s) + 1.0
    c = np.asarray(c, float)
    u, wu = np.polynomial.legendre.leggauss(nu)
    u = 0.5 * (u + 1.0)
    wu = 0.5 * wu
    theta = np.pi * u ** q
    dtheta = np.pi * q * u ** (q - 1.0) * wu
    phi = 2.0 * np.pi * np.arange(nphi) / nphi
    wphi = 2.0 * np.pi / nphi
    e1, e2 = frame(c)
    st = np.sin(theta)
    cm1 = -2.0 * np.sin(theta / 2.0) ** 2
    ephi = np.cos(phi)[:, None] * e1[None, :] + np.sin(phi)[:, None] * e2[None, :]
    disp = cm1[:, None, None] * c[None, None, :] + st[:, None, None] * ephi[None, :, :]
    y = c[None, None, :] + disp
    w = (st * dtheta)[:, None] * wphi * np.ones((1, nphi))
    return y.reshape(-1, 3), disp.reshape(-1, 3), w.reshape(-1)


def nearest_on_sphere(x):
    x = np.asarray(x, float)
    r = np.linalg.norm(x)
    return x / r if r > 0 else NPOLE.copy()


def field_mu(x, f, s, **kw):
    """R^s mu(x) for mu = f dsigma, any x in R^3 (x != 0)."""
    x = np.asarray(x, float)
    c = nearest_on_sphere(x)
    y, disp, w = polar_nodes(c, s=s, **kw)
    d = disp + (c - x)[None, :]
    r = np.linalg.norm(d, axis=1)
    ok = r > 0
    return (w[ok] * f(y[ok]) * r[ok] ** (-s - 1.0)) @ d[ok]


def potential_mu(x, f, s, **kw):
    """U(x) = int |x - y|^{1-s} f(y) dsigma(y)."""
    x = np.asarray(x, float)
    c = nearest_on_sphere(x)
    y, disp, w = polar_nodes(c, s=s, **kw)
    r = np.linalg.norm(disp + (c - x)[None, :], axis=1)
    ok = r > 0
    return np.sum(w[ok] * f(y[ok]) * r[ok] ** (1.0 - s))


def Psi(x):
    x = np.atleast_2d(x)
    return x[:, :2] / (1.0 - x[:, 2:3])


def Phi(xi):
    xi = np.atleast_2d(xi)
    n2 = np.sum(xi ** 2, axis=1, keepdims=True)
    return np.hstack([2.0 * xi, n2 - 1.0]) / (1.0 + n2)


def dPhi(xi):
    """3x2 Jacobian of Phi at xi in R^2 (central differences of the closed form)."""
    xi = np.asarray(xi, float)
    J = np.zeros((3, 2))
    h = 1e-6
    for j in range(2):
        e = np.zeros(2)
        e[j] = h
        J[:, j] = (Phi(xi + e)[0] - Phi(xi - e)[0]) / (2 * h)
    return J


def _psi_diff(x, y, disp):
    """Psi(y) - Psi(x) computed without cancellation: [(y'-x')(1-x3) + x'(y3-x3)] / ((1-y3)(1-x3))."""
    num = disp[:, :2] * (1.0 - x[2]) + x[None, :2] * disp[:, 2:3]
    return num / ((1.0 - y[:, 2:3]) * (1.0 - x[2]))


def field_nu(xi, f, s, **kw):
    """R^s_2 nu(xi), computed by pulling the planar integral back to S^2 (polar nodes about Phi(xi))."""
    xi = np.asarray(xi, float)
    x = Phi(xi)[0]
    y, disp, w = polar_nodes(x, s=s, **kw)
    ok = (1.0 - y[:, 2]) > 1e-12
    y, disp, w = y[ok], disp[ok], w[ok]
    d = _psi_diff(x, y, disp)
    r = np.linalg.norm(d, axis=1)
    ok = r > 0
    wt = w[ok] * f(y[ok]) * np.linalg.norm(y[ok] - NPOLE[None, :], axis=1) ** (1.0 - s)
    return (wt * r[ok] ** (-s - 1.0)) @ d[ok]


def potential_nu(xi, f, s, **kw):
    """V(xi) = int |xi - eta|^{1-s} dnu(eta), pulled back to S^2."""
    xi = np.asarray(xi, float)
    x = Phi(xi)[0]
    y, disp, w = polar_nodes(x, s=s, **kw)
    ok = (1.0 - y[:, 2]) > 1e-12
    y, disp, w = y[ok], disp[ok], w[ok]
    r = np.linalg.norm(_psi_diff(x, y, disp), axis=1)
    ok = r > 0
    wt = w[ok] * f(y[ok]) * np.linalg.norm(y[ok] - NPOLE[None, :], axis=1) ** (1.0 - s)
    return np.sum(wt * r[ok] ** (1.0 - s))
