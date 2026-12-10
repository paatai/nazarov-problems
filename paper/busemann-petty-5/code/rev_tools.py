"""Bodies of revolution in R^n (axis e_n), origin-symmetric, for the fifth/eighth Busemann-Petty problems.

Conventions (see constructor_A.md, Section 3):
  psi   = polar angle of a radial direction, measured from the axis e_n (psi in [0, pi/2] by symmetry);
  alpha = polar angle of a normal direction, measured from e_n;
  rho(psi) radial function, h(alpha) support function (both of the meridian section = of K in meridian directions);
  g(z) = rho(arccos z)^(n-1),  s = sin(alpha);
  A(s) = vol_{n-1}(K cap theta^perp) / vol_{n-2}(B^{n-1})   (normalised so that A = 1 for the unit ball),
       = int_0^1 g(s x) w_n(x) dx / int_0^1 w_n,  w_n(x) = (1-x^2)^((n-4)/2)          (real n > 2 allowed).
  (BP5)  h(alpha) * A(sin alpha) = const.

The dimension n enters only through w_n and the exponent n-1, so non-integer n in (2, oo) interpolates between
planar Radon curves (n -> 2) and n = 3, 4, ...
"""
import numpy as np
from scipy.special import roots_jacobi


class RevBody:
    """Radial function sampled on a uniform grid psi_j in [0, pi/2]; piecewise-cubic (Catmull-Rom-free) via np.interp on a
    fine grid. Use N >= 2000 for accuracy ~1e-6 in h and A for smooth bodies."""

    def __init__(self, rho_vals):
        self.rho = np.asarray(rho_vals, dtype=float)
        self.N = len(self.rho)
        self.psi = np.linspace(0.0, np.pi / 2, self.N)

    def rho_at(self, psi):
        psi = np.abs(np.asarray(psi, dtype=float))
        psi = np.where(psi > np.pi / 2, np.pi - psi, psi)
        return np.interp(psi, self.psi, self.rho)

    def boundary(self):
        r = self.rho * np.sin(self.psi)
        z = self.rho * np.cos(self.psi)
        return r, z

    def support(self, alpha):
        """h(alpha) = max over boundary points (r,z) in the first quadrant of r sin(alpha) + z cos(alpha)."""
        r, z = self.boundary()
        alpha = np.atleast_1d(alpha)
        vals = np.outer(np.sin(alpha), r) + np.outer(np.cos(alpha), z)
        j = np.argmax(vals, axis=1)
        h = vals[np.arange(len(alpha)), j]
        # parabolic refinement along the grid
        jm = np.clip(j - 1, 0, self.N - 1)
        jp = np.clip(j + 1, 0, self.N - 1)
        fm = vals[np.arange(len(alpha)), jm]
        fp = vals[np.arange(len(alpha)), jp]
        den = fm - 2 * h + fp
        ok = (j > 0) & (j < self.N - 1) & (den < 0)
        corr = np.where(ok, -0.125 * (fp - fm) ** 2 / np.where(ok, den, -1.0), 0.0)
        return h + corr


def jacobi_rule(n_dim, m=200):
    """Nodes/weights on [0,1] for int_0^1 f(x) (1-x^2)^((n-4)/2) dx / int_0^1 (1-x^2)^((n-4)/2) dx, f even."""
    a = (n_dim - 4.0) / 2.0
    x, w = roots_jacobi(2 * m, a, a)  # on [-1,1]
    keep = x > 0
    x, w = x[keep], w[keep]
    w = w / w.sum()
    return x, w


def section_function(body, n_dim, s, rule=None):
    """A(s), normalised to 1 for the unit ball."""
    if rule is None:
        rule = jacobi_rule(n_dim)
    x, w = rule
    s = np.atleast_1d(s)
    z = np.outer(s, x)  # heights on the unit sphere
    psi = np.arccos(np.clip(z, -1, 1))
    g = body.rho_at(psi) ** (n_dim - 1)
    return g @ w


def bp5_residual(body, n_dim, alphas, rule=None):
    h = body.support(alphas)
    A = section_function(body, n_dim, np.sin(alphas), rule)
    P = h * A
    return P / P.mean() - 1.0, h, A


def polar_intersection(body, n_dim, n_out=None, rule=None, n_beta=4001):
    """T(K) = (IK)^o for a body of revolution: rho_T(phi) = 1 / h_{IK}(phi), h_{IK}(phi) = max_beta A(sin beta) cos(phi-beta)."""
    if n_out is None:
        n_out = body.N
    beta = np.linspace(0, np.pi / 2, n_beta)
    A = section_function(body, n_dim, np.sin(beta), rule)  # rho_{IK}(beta), beta = polar angle from the axis
    IK = RevBody(np.interp(np.linspace(0, np.pi / 2, n_beta), beta, A))
    phi = np.linspace(0, np.pi / 2, n_out)
    return RevBody(1.0 / IK.support(phi))


def normalise(body, n_out=None):
    """Apply diag(1/a,...,1/a,1/b) with a = rho(pi/2) (equatorial radius), b = rho(0) (polar radius)."""
    if n_out is None:
        n_out = body.N
    r, z = body.boundary()
    a, b = body.rho[-1], body.rho[0]
    r2, z2 = r / a, z / b
    ang = np.arctan2(r2, z2)  # polar angle of the image points
    rad = np.hypot(r2, z2)
    psi = np.linspace(0, np.pi / 2, n_out)
    order = np.argsort(ang)
    return RevBody(np.interp(psi, ang[order], rad[order]))


def is_convex(body, tol=1e-8):
    """Convexity of the meridian up to discretisation: relative gap max (rho_hull - rho)/rho between the radial function of
    the convex hull of the (4-fold mirrored) boundary points and rho itself.  Returns (gap <= tol, gap)."""
    from scipy.spatial import ConvexHull
    r, z = body.boundary()
    P = np.concatenate([np.stack([s1 * r, s2 * z], 1) for s1 in (1, -1) for s2 in (1, -1)])
    eq = ConvexHull(P).equations
    u = np.stack([np.sin(body.psi), np.cos(body.psi)], 1)
    dots = u @ eq[:, :2].T
    with np.errstate(divide="ignore", invalid="ignore"):
        cand = np.where(dots > 1e-14, -eq[:, 2][None, :] / dots, np.inf)
    gap = float(np.max(cand.min(1) / body.rho - 1))
    return gap <= tol, gap


# ---------------- examples ----------------
def ellipse(a, b, N=4001):
    psi = np.linspace(0, np.pi / 2, N)
    return RevBody(1.0 / np.sqrt((np.sin(psi) / a) ** 2 + (np.cos(psi) / b) ** 2))


def superellipse(p, a=1.0, b=1.0, N=4001):
    """|r/a|^p + |z/b|^p <= 1."""
    psi = np.linspace(0, np.pi / 2, N)
    return RevBody((np.abs(np.sin(psi) / a) ** p + np.abs(np.cos(psi) / b) ** p) ** (-1.0 / p))


def cylinder(a=1.0, b=1.0, N=4001):
    psi = np.linspace(0, np.pi / 2, N)
    with np.errstate(divide='ignore'):
        return RevBody(np.minimum(a / np.maximum(np.sin(psi), 1e-300), b / np.maximum(np.cos(psi), 1e-300)))


def double_cone(a=1.0, b=1.0, N=4001):
    psi = np.linspace(0, np.pi / 2, N)
    return RevBody(1.0 / (np.sin(psi) / a + np.cos(psi) / b))
