"""Independent quadrature for the hostile audit of constructor_A (target riesz-sphere).

Conventions of constructor_A.md: K(z) = z|z|^{-s-1}, R^s mu(x) = int K(y-x) dmu(y), U(x) = int |x-y|^{1-s} dmu(y),
S = unit sphere of R^3, N = e_3, Psi(x) = x'/(1-x_3), Phi = Psi^{-1}, nu = Psi_*(|y-N|^{1-s} mu).

Differences from code_A (which pulls every planar integral back to the sphere):
  * sphere integrals at x in S subtract f(x) and add f(x) times the exact field/potential of sigma
    (R^s sigma(x) = -B_s x, U_sigma = 2 pi 2^{3-s}/(3-s));
  * planar integrals are computed directly in R^2 from the explicit density of Lemma 5(a),
    g(eta) = 2^{3-s} f(Phi(eta)) (1+|eta|^2)^{(s-1)/2-2}, in polar coordinates about the evaluation point, with
    geometric panels in the radius and a mapped tail; nothing is pulled back.
Radial/polar-angle rules: composite Gauss-Legendre on geometric panels; azimuth: trapezoidal (periodic).
Numerics are evidence only.
"""
import numpy as np

NPOLE = np.array([0.0, 0.0, 1.0])


def frame(c):
    c = np.asarray(c, float)
    a = np.array([1.0, 0.0, 0.0]) if abs(c[0]) < 0.9 else np.array([0.0, 1.0, 0.0])
    e1 = a - (a @ c) * c
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(c, e1)
    return e1, e2


def geometric_rule(a0, b, npan_per_oct=1, ngl=16, ngrade=24, q=3.0):
    """Nodes/weights on (0, b]: graded rule on (0, a0] (t = a0 u^q), then GL panels doubling from a0 to b."""
    u, wu = np.polynomial.legendre.leggauss(ngrade)
    u = 0.5 * (u + 1.0)
    wu = 0.5 * wu
    t = [a0 * u ** q]
    w = [a0 * q * u ** (q - 1.0) * wu]
    x, wx = np.polynomial.legendre.leggauss(ngl)
    lo = a0
    while lo < b * (1 - 1e-14):
        hi = min(2.0 * lo, b)
        edges = np.linspace(lo, hi, npan_per_oct + 1)
        for p in range(npan_per_oct):
            l, h = edges[p], edges[p + 1]
            t.append(0.5 * (h - l) * x + 0.5 * (h + l))
            w.append(0.5 * (h - l) * wx)
        lo = hi
    return np.concatenate(t), np.concatenate(w)


def tail_rule(b, ngl=48):
    """Nodes/weights on [b, inf) via rho = b/v, v in (0,1]; dv-weights include b/v^2."""
    x, wx = np.polynomial.legendre.leggauss(ngl)
    v = 0.5 * (x + 1.0)
    wv = 0.5 * wx
    return b / v, wv * b / v ** 2


# ---------------------------------------------------------------- sphere side

def B_s(s):
    """|R^s sigma| on the unit sphere S^2: R^s sigma(x) = -B_s x."""
    return np.pi * 2.0 ** (3.0 - s) / (3.0 - s)


def U_sigma(s):
    return 2.0 * B_s(s)


def sphere_nodes(c, a0=1e-4, ngl=16, ngrade=24, nphi=256, npan=4):
    """Geodesic polar nodes about c in S^2: y, y - c (cancellation free), weights of dsigma."""
    th, wth = geometric_rule(a0, np.pi, npan_per_oct=npan, ngl=ngl, ngrade=ngrade)
    phi = 2.0 * np.pi * np.arange(nphi) / nphi
    wphi = 2.0 * np.pi / nphi
    e1, e2 = frame(c)
    ephi = np.cos(phi)[:, None] * e1[None, :] + np.sin(phi)[:, None] * e2[None, :]
    cm1 = -2.0 * np.sin(th / 2.0) ** 2
    disp = cm1[:, None, None] * c[None, None, :] + np.sin(th)[:, None, None] * ephi[None, :, :]
    y = c[None, None, :] + disp
    w = (np.sin(th) * wth)[:, None] * wphi * np.ones((1, nphi))
    return y.reshape(-1, 3), disp.reshape(-1, 3), w.reshape(-1)


def sphere_field_on(x, f, s, **kw):
    """(R^s mu(x), U(x)) for x on S^2, mu = f dsigma, with subtraction of f(x)."""
    x = np.asarray(x, float)
    x = x / np.linalg.norm(x)
    y, d, w = sphere_nodes(x, **kw)
    r = np.linalg.norm(d, axis=1)
    fx = f(x[None, :])[0]
    df = f(y) - fx
    R = (w * df * r ** (-s - 1.0)) @ d - fx * B_s(s) * x
    U = np.sum(w * df * r ** (1.0 - s)) + fx * U_sigma(s)
    return R, U


def sphere_field_off(x, f, s, **kw):
    """(R^s mu(x), U(x)) for x not on S^2 (graded about x/|x|); no subtraction."""
    x = np.asarray(x, float)
    c = x / np.linalg.norm(x)
    y, d, w = sphere_nodes(c, **kw)
    d = d + (c - x)[None, :]
    r = np.linalg.norm(d, axis=1)
    fy = f(y)
    return (w * fy * r ** (-s - 1.0)) @ d, np.sum(w * fy * r ** (1.0 - s))


def sphere_mass(f, **kw):
    y, d, w = sphere_nodes(NPOLE, **kw)
    return np.sum(w * f(y))


def sphere_mass_ball(x, rad, f, **kw):
    """mu(B(x, rad)) for x in R^3 (graded about x/|x|)."""
    x = np.asarray(x, float)
    c = x / np.linalg.norm(x)
    y, d, w = sphere_nodes(c, **kw)
    inside = np.linalg.norm(y - x[None, :], axis=1) < rad
    return np.sum(w[inside] * f(y[inside]))


# ------------------------------------------------------- stereographic projection

def Psi(x):
    x = np.atleast_2d(x)
    return x[:, :2] / (1.0 - x[:, 2:3])


def Phi(xi):
    xi = np.atleast_2d(xi)
    n2 = np.sum(xi ** 2, axis=1, keepdims=True)
    return np.hstack([2.0 * xi, n2 - 1.0]) / (1.0 + n2)


def Phi_minus_N(xi):
    """Phi(xi) - N without cancellation: (2 xi, -2)/(1+|xi|^2)."""
    xi = np.atleast_2d(xi)
    n2 = np.sum(xi ** 2, axis=1, keepdims=True)
    return np.hstack([2.0 * xi, -2.0 * np.ones_like(n2)]) / (1.0 + n2)


def dPhi(xi):
    """Analytic 3x2 Jacobian of Phi at xi."""
    xi = np.asarray(xi, float)
    n2 = xi @ xi
    D = 1.0 + n2
    J = np.zeros((3, 2))
    J[:2, :] = 2.0 * np.eye(2) / D - 4.0 * np.outer(xi, xi) / D ** 2
    J[2, :] = 4.0 * xi / D ** 2
    return J


def g_density(eta, f, s):
    """Density of nu = Psi_*(|y-N|^{1-s} f dsigma) claimed in Lemma 5(a) (m = 2)."""
    eta = np.atleast_2d(eta)
    n2 = np.sum(eta ** 2, axis=1)
    return 2.0 ** (3.0 - s) * f(Phi(eta)) * (1.0 + n2) ** ((s - 1.0) / 2.0 - 2.0)


# ----------------------------------------------------------------- planar side

def planar_nodes(xi, scale, a0_rel=1e-5, b_rel=1e4, ngl=16, ngrade=24, nphi=256, ntail=48, npan=4):
    """Polar nodes about xi in R^2: eta, eta - xi, weights of d eta."""
    rho1, w1 = geometric_rule(a0_rel * scale, b_rel * scale, npan_per_oct=npan, ngl=ngl, ngrade=ngrade)
    rho2, w2 = tail_rule(b_rel * scale, ngl=ntail)
    rho = np.concatenate([rho1, rho2])
    wr = np.concatenate([w1, w2])
    phi = 2.0 * np.pi * np.arange(nphi) / nphi
    e = np.stack([np.cos(phi), np.sin(phi)], axis=1)
    d = rho[:, None, None] * e[None, :, :]
    w = (rho * wr)[:, None] * (2.0 * np.pi / nphi) * np.ones((1, nphi))
    eta = np.asarray(xi, float)[None, None, :] + d
    return eta.reshape(-1, 2), d.reshape(-1, 2), w.reshape(-1)


def smooth_step(t):
    """1 for t <= 1/2, 0 for t >= 1, C^infty in between."""
    t = np.asarray(t, float)
    u = np.clip(2.0 * (1.0 - t), 0.0, 1.0)
    with np.errstate(divide="ignore", over="ignore", invalid="ignore"):
        a = np.where(u > 0, np.exp(-1.0 / np.where(u > 0, u, 1.0)), 0.0)
        b = np.where(u < 1, np.exp(-1.0 / np.where(u < 1, 1.0 - u, 1.0)), 0.0)
    return a / (a + b)


def planar_split_nodes(xi, nphi_far=1024, **kw):
    """Nodes eta, eta - xi and weights for int_{R^2} h(eta) d eta.  For |xi| > 1.5 a smooth partition of unity
    chi(|eta-xi|/a), a = |xi|/2: chi-part in polar coordinates about xi (radius < a), (1-chi)-part in polar
    coordinates about 0, so that mass near the origin is resolved when xi is far away."""
    xi = np.asarray(xi, float)
    nx = np.linalg.norm(xi)
    if nx <= 1.5:
        return planar_nodes(xi, 0.5 * (1.0 + nx ** 2), **kw)
    a = nx / 2.0
    kw_near = dict(kw)
    kw_near.pop("b_rel", None)
    kw_near.pop("ntail", None)
    rho, wr = geometric_rule(1e-6 * a, a, npan_per_oct=kw.get("npan", 4), ngl=kw.get("ngl", 16),
                             ngrade=kw.get("ngrade", 24))
    nphi = kw.get("nphi", 256)
    phi = 2.0 * np.pi * np.arange(nphi) / nphi
    e = np.stack([np.cos(phi), np.sin(phi)], axis=1)
    d1 = (rho[:, None, None] * e[None, :, :]).reshape(-1, 2)
    w1 = ((rho * wr * smooth_step(rho / a))[:, None] * (2.0 * np.pi / nphi) * np.ones((1, nphi))).reshape(-1)
    eta2, _, w2 = planar_nodes(np.zeros(2), 0.5, nphi=nphi_far, **{k: v for k, v in kw.items() if k != "nphi"})
    d2 = eta2 - xi[None, :]
    w2 = w2 * (1.0 - smooth_step(np.linalg.norm(d2, axis=1) / a))
    keep1, keep2 = w1 != 0, w2 != 0
    return (np.vstack([xi[None, :] + d1[keep1], eta2[keep2]]), np.vstack([d1[keep1], d2[keep2]]),
            np.concatenate([w1[keep1], w2[keep2]]))


def planar_field(xi, f, s, **kw):
    """(R^s_2 nu(xi), V(xi)) computed directly in R^2 from g_density."""
    eta, d, w = planar_split_nodes(xi, **kw)
    r = np.linalg.norm(d, axis=1)
    g = g_density(eta, f, s)
    return (w * g * r ** (-s - 1.0)) @ d, np.sum(w * g * r ** (1.0 - s))


def planar_quantities(xi, f, s, t_list=(), r_list=(), **kw):
    """Field, potential, D(xi,t) = int [|z-xi|^{1-s} - (|z-xi|^2+t^2)^{(1-s)/2}] dnu, and nu(closed B(xi,r))."""
    eta, d, w = planar_split_nodes(xi, **kw)
    r = np.linalg.norm(d, axis=1)
    wg = w * g_density(eta, f, s)
    F = (wg * r ** (-s - 1.0)) @ d
    V = np.sum(wg * r ** (1.0 - s))
    D = [np.sum(wg * (r ** (1.0 - s) - (r ** 2 + t ** 2) ** ((1.0 - s) / 2.0))) for t in t_list]
    M = [np.sum(wg[r <= rr]) for rr in r_list]
    return F, V, np.array(D), np.array(M)


def planar_mass(f, s, **kw):
    eta, d, w = planar_nodes(np.zeros(2), 0.5, **kw)
    return np.sum(w * g_density(eta, f, s))


# ------------------------------------------------------------------- densities

def unit(v):
    v = np.asarray(v, float)
    return v / np.linalg.norm(v)


def rot_toward_e1(angle):
    return np.array([np.sin(angle), 0.0, np.cos(angle)])


def make_vmf(kappa, centre):
    c = unit(centre)
    return lambda y: np.exp(kappa * (np.atleast_2d(y) @ c - 1.0))


def make_bump(centre, r0, power=4):
    """(1 - |y-c|^2/r0^2)_+^power, chordal radius r0."""
    c = unit(centre)
    def f(y):
        y = np.atleast_2d(y)
        q = 1.0 - np.sum((y - c[None, :]) ** 2, axis=1) / r0 ** 2
        return np.where(q > 0, q, 0.0) ** power
    return f


def make_sum(*fs, weights=None):
    if weights is None:
        weights = [1.0] * len(fs)
    return lambda y: sum(wt * fi(y) for wt, fi in zip(weights, fs))
