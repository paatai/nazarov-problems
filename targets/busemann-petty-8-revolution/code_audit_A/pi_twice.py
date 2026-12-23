# Curated by Paata Ivanisvili
"""Theorem 5: two applications of Pi (evidence only).  For random bodies of revolution Q (smooth meridian curvature, or a step function smoothed over
an angle of about 0.03, see loops.py) the range of log g must shrink strictly under Pi^2, also when the extremum of g sits at the equator (where ONE
application is not strict).
Second part: bodies with flat discs / vertical edges, i.e. S_Q with atoms.  Checks the two identities used in the audit for the non-strictly convex case
    e(Pi Q) = kappa_{n-1} d(Q)^{n-1},   d(Pi Q) = 2 kappa_{n-2} R(Q)^{n-2} e(Q)      (d: radius of the disc facet, e: half length of the vertical edge)
by computing the shadows of Q directly."""
import numpy as np
from math import gamma, pi
import loops as L

ph, phm, d, N = L.ph, L.phm, L.d, L.N


def Pi(x, z, n):
    """profile of Pi Q on the full grid (up to a constant factor), through x'/sin and z'/cos, which are bounded and continuous"""
    r = np.hypot(np.diff(x), np.diff(z)) / d
    sub = np.arange(8, N - 7, 10)
    f = ph[sub]
    xm = (x[1:] + x[:-1]) / 2
    dens = xm ** (n - 2) * r
    cum = np.concatenate([[0], np.cumsum(np.cos(phm) * dens) * d])
    u = (np.arange(1200) + 0.5) / 1200
    al = np.pi / 2 - f[:, None] + f[:, None] * u ** 2
    jac = 2 * u * f[:, None] / 1200
    j = np.minimum((al / d).astype(int), N - 1)
    D = np.interp(al, ph, x) ** (n - 2) * r[j]
    cc = np.minimum(1, 1 / (np.tan(f)[:, None] * np.tan(al)))
    cn = gamma((n - 1) / 2) / (np.sqrt(np.pi) * gamma((n - 2) / 2)) * 2
    E = cn * (1 - cc ** 2) ** ((n - 2) / 2) / (n - 2)
    Pr = L.betainc(0.5, (n - 2) / 2, cc ** 2)
    X = (E * np.sin(al) * D * jac).sum(1)
    Z = cum[N - sub] + (Pr * np.cos(al) * D * jac).sum(1)
    return np.interp(ph, f, X / np.sin(f)) * np.sin(ph), np.interp(ph, f, Z / np.cos(f)) * np.cos(ph)


def smooth_step():
    r = L.body("step")
    k = np.arange(-240, 241); w = np.exp(-(k / 100.0) ** 2); w /= w.sum()
    return np.convolve(np.concatenate([r[:240][::-1], r, r[-240:][::-1]]), w, mode="valid")


def rng_g(x, z):
    g = np.log(L.ghat(x, z)[20:-20])
    return g.min(), g.max()


for n in (3, 4, 6):
    worst1 = worst2 = 0.0; ex = -9.0; c = 0
    while c < 60:
        r = smooth_step() if c % 2 else L.body("smooth")
        x, z = L.profile(r)
        lo, hi = rng_g(x, z)
        if hi - lo < 0.05:
            continue
        c += 1
        x1, z1 = Pi(x, z, n); x2, z2 = Pi(x1, z1, n)
        l1, h1 = rng_g(x1, z1); l2, h2 = rng_g(x2, z2)
        worst1 = max(worst1, (h1 - l1) / (hi - lo)); worst2 = max(worst2, (h2 - l2) / (hi - lo)); ex = max(ex, max(h2 - hi, lo - l2) / (hi - lo))
    print("n=%d, %d bodies: length of the range of log g: after Pi <= %.3f, after Pi^2 <= %.3f of the original; largest excess after Pi^2 %.4f (claim < 0)" % (n, c, worst1, worst2, ex), flush=True)

kap = lambda m: pi ** (m / 2) / gamma(m / 2 + 1)
print("identities for facets and edges (Q = body with disc facet of radius dq and vertical edge of half length eq):")


def shadow_volume(x, z, phi, n):
    """volume of Q|theta_phi^perp from its boundary points: a body of revolution in R^{n-1} about e_phi, radius rad at height y.  Normals of the
    shadow: v = s e_phi + sqrt(1-s^2) eta, with angle alpha to the axis, cos(alpha) = s sin(phi); s = 0 is the projected vertical edge"""
    al = np.linspace(np.pi / 2, np.pi / 2 - phi, 40001)
    X, Zz = np.interp(al, ph, x), np.interp(al, ph, z)
    if phi > np.pi / 2 - 1e-12:
        y, rad = Zz, X                                                  # the shadow orthogonal to the axis of symmetry is the meridian body, rotated
    else:
        s = np.clip(np.cos(al) / np.sin(phi), 0, 1)
        y = s * np.cos(phi) ** 2 * X / np.sin(al) + np.sin(phi) * Zz
        rad = X * np.sqrt(1 - s ** 2) / np.sin(al)
    y = np.concatenate([[0], y]); rad = np.concatenate([[rad[0]], rad])
    return 2 * kap(n - 2) * (np.diff(y) * (rad[1:] ** (n - 2) + rad[:-1] ** (n - 2)) / 2).sum()


for n in (3, 4, 5):
    r = 1 + 0.4 * np.cos(3 * phm)
    dq, eq = 0.35, 0.25
    x, z = L.profile(r); x = x + dq; z = z + eq
    R = x[-1]
    # h_{Pi Q}(phi) = |Q|theta_phi^perp|; one-sided derivatives: -e(Pi Q) at pi/2-, d(Pi Q) at 0+
    e1 = 0.01
    v = [shadow_volume(x, z, np.pi / 2 - k * e1, n) for k in (0, 1, 2)]
    print("  n=%d: h'(pi/2-) of Pi Q = %.4f (numerical), predicted -kappa_{n-1} d^{n-1} = %.4f" % (n, -(-3 * v[0] + 4 * v[1] - v[2]) / 2 / e1, -kap(n - 1) * dq ** (n - 1)))
    v = [kap(n - 1) * R ** (n - 1)] + [shadow_volume(x, z, k * e1, n) for k in (1, 2)]
    print("  n=%d: h'(0+) of Pi Q = %.4f (numerical), predicted 2 kappa_{n-2} R^{n-2} e = %.4f" % (n, (-3 * v[0] + 4 * v[1] - v[2]) / 2 / e1, 2 * kap(n - 2) * R ** (n - 2) * eq))
