# Curated by Paata Ivanisvili
# Independent checks for the hostile audit of Part A (N047, s = 1).
# (a) formula for p_i and its relation to the Menger curvature (circumradius computed from side lengths);
# (b) identity (3) for smooth densities in R^2 and R^3 (sums of Gaussians), by Monte Carlo with error bars;
# (c) the exact decomposition (4), identity (3) and the algebra before (7), for a sum of Gaussians in R^2
#     with a far charge (so that V is not small), including the sign of the V-terms.
import numpy as np
from scipy.special import dawsn

rng = np.random.default_rng(20261229)


def K(x):
    return x / np.sum(x * x, axis=-1, keepdims=True)


def menger_sq(x, y, z):
    """square of 1/circumradius, from Heron's formula"""
    a = np.linalg.norm(y - z, axis=-1)
    b = np.linalg.norm(x - z, axis=-1)
    c = np.linalg.norm(x - y, axis=-1)
    s = (a + b + c) / 2
    area_sq = np.maximum(s * (s - a) * (s - b) * (s - c), 0)
    return 16 * area_sq / (a * b * c) ** 2


def test_a():
    worst = 0.0
    worst_ratio = 0.0
    for d in (2, 3, 4, 7):
        x, y, z = (rng.normal(size=(20000, d)) for _ in range(3))
        p = K(x - y) * K(x - z) + K(y - x) * K(y - z) + K(z - x) * K(z - y)
        a, b = y - x, z - y
        D = np.sum(a * a, 1) * np.sum(b * b, 1) * np.sum((a + b) ** 2, 1)
        W = a[:, :, None] * b[:, None, :] - b[:, :, None] * a[:, None, :]
        q = np.sum(W ** 2, axis=2) / D[:, None]
        c2 = menger_sq(x, y, z)
        scale = 1 + np.abs(p).max(axis=1)
        worst = max(worst, np.max(np.abs(p - q).max(axis=1) / scale),
                    np.max(np.abs(p.sum(axis=1) - c2 / 2) / scale))
        worst_ratio = max(worst_ratio, np.max(p.max(axis=1) / (c2 / 4)))
        # wedge form of the curvature
        w2 = 0.5 * np.sum(W ** 2, axis=(1, 2))
        worst = max(worst, np.max(np.abs(4 * w2 / D - c2) / scale))
    print(f"(a) max relative error {worst:.2e};  max p_i/(c^2/4) = {worst_ratio:.12f} (must be <= 1)")


def field_gauss(x, centres, sig, m):
    """K * (sum m_k N(c_k, sig_k^2)), exact, d = 2 or 3"""
    d = x.shape[-1]
    out = np.zeros_like(x)
    for c, s, mk in zip(centres, sig, m):
        v = x - c
        r2 = np.sum(v * v, axis=-1, keepdims=True)
        r2 = np.maximum(r2, 1e-300)
        if d == 2:
            fac = -np.expm1(-r2 / (2 * s * s)) / r2
        else:
            # d = 3: radial part of K*Gaussian; with u = r/(s sqrt2):
            # E[(r - G_r)/|x-G|^2] = (1/r)*(1 - D(u)/u), D = Dawson's function
            r = np.sqrt(r2)
            u = r / (s * np.sqrt(2))
            fac = np.where(u < 1e-3, 2 * u * u / 3, 1 - dawsn(u) / u) / r2
        out += mk * fac * v
    return out


def sample(n, centres, sig, m):
    d = centres.shape[1]
    k = rng.choice(len(m), size=n, p=m / m.sum())
    return centres[k] + sig[k][:, None] * rng.normal(size=(n, d))


def test_field3():
    c = np.array([[0.3, -0.1, 0.2]])
    x = np.array([[1.0, 0.5, -0.4]])
    g = c + 0.6 * rng.normal(size=(4000000, 3))
    mc = K(x - g)
    ex = field_gauss(x, c, np.array([0.6]), np.array([1.0]))[0]
    print("    field of a Gaussian in R^3: exact", ex, " Monte Carlo", mc.mean(0), "+-", (mc.std(0) / 2000))


def test_b():
    for d in (2, 3):
        centres = rng.normal(size=(4, d))
        sig = np.array([0.3, 0.5, 0.2, 0.8])
        m = np.array([1.0, 0.7, 0.4, 1.3])
        M = m.sum()
        x = np.array([[0.2] * d])
        n = 4000000
        y = sample(n, centres, sig, m)
        z = sample(n, centres, sig, m)
        lhs1 = np.sum(field_gauss(x, centres, sig, m) ** 2)
        t = np.sum(K(y - x) * field_gauss(y, centres, sig, m), axis=1) * M
        lhs = lhs1 + 2 * t.mean()
        e1 = 2 * t.std() / np.sqrt(n)
        c2 = menger_sq(np.broadcast_to(x, y.shape), y, z) * M * M / 2
        print(f"(b) d={d}: left side of (3) = {lhs:.5f} +- {e1:.5f};  half the curvature integral = {c2.mean():.5f} +- {c2.std()/np.sqrt(n):.5f}")


def phi(x, a, R):
    r = np.linalg.norm(x - a, axis=-1)
    return np.clip((1.5 * R - r) / (0.5 * R), 0, 1)


def chi(x, a, R):
    r = np.linalg.norm(x - a, axis=-1)
    t = np.clip((8 * R - r) / (4 * R), 0, 1)
    return t * t * (3 - 2 * t)


def test_c():
    """Quadrature on a polar grid around the evaluation point; nu = sum of Gaussians in R^2 plus a big far charge."""
    a = np.array([0.0, 0.0])
    R = 1.0
    centres = np.array([[0.4, 0.1], [-0.6, 0.3], [0.1, -0.9], [2.5, 1.0], [-3.5, -5.0], [40.0, 25.0]])
    sig = np.array([0.25, 0.35, 0.3, 0.6, 1.0, 1.5])
    m = np.array([0.5, 0.4, 0.3, 0.8, 2.0, 60.0])

    def dens(p):
        out = np.zeros(p.shape[:-1])
        for c, s, mk in zip(centres, sig, m):
            out += mk * np.exp(-np.sum((p - c) ** 2, -1) / (2 * s * s)) / (2 * np.pi * s * s)
        return out

    # polar grid (Gauss-Legendre in r on panels, trapezoid in the angle)
    gl, wl = np.polynomial.legendre.leggauss(12)
    def polar(x0, rmax, panels=60, nth=240):
        ed = np.linspace(0, rmax, panels + 1)
        r = np.concatenate([(ed[i] + ed[i + 1]) / 2 + (ed[i + 1] - ed[i]) / 2 * gl for i in range(panels)])
        w = np.concatenate([(ed[i + 1] - ed[i]) / 2 * wl for i in range(panels)])
        th = (np.arange(nth) + 0.5) * 2 * np.pi / nth
        rr, tt = np.meshgrid(r, th, indexing='ij')
        pts = x0 + np.stack([rr * np.cos(tt), rr * np.sin(tt)], -1)
        wt = (w[:, None] * rr) * (2 * np.pi / nth)
        return pts.reshape(-1, 2), wt.reshape(-1)

    def Rphi(y, power):
        """K*(phi^power nu)(y) for one point y, by quadrature"""
        pts, wt = polar(y, 3.6, 20, 80)
        f = phi(pts, a, R) ** power
        ok = f > 0
        pts, wt, f = pts[ok], wt[ok], f[ok]
        f = f * dens(pts) * wt
        return np.sum(K(y - pts) * f[:, None], axis=0)

    def parts(y):
        pts, wt = polar(y, 10.5, 120, 360)
        D = dens(pts) * wt
        g1 = np.sum(K(y - pts) * ((phi(pts, a, R) - phi(y[None], a, R)) * chi(pts, a, R) * D)[:, None], axis=0)
        g2 = np.sum(K(y - pts) * ((phi(pts, a, R) ** 2 - phi(y[None], a, R) ** 2) * chi(pts, a, R) * D)[:, None], axis=0)
        near = np.sum(K(y - pts) * (chi(pts, a, R) * D)[:, None], axis=0)
        far = field_gauss(y[None], centres, sig, m)[0] - near      # = V + h(y)
        return g1, g2, far

    ptsa, wta = polar(a, 10.5, 120, 360)
    V = field_gauss(a[None], centres, sig, m)[0] - np.sum(K(a - ptsa) * (chi(ptsa, a, R) * dens(ptsa) * wta)[:, None], axis=0)
    x = np.array([0.31, -0.22])
    # decomposition (4) at three points
    for y in (x, np.array([1.1, 0.4]), np.array([-0.9, 0.8])):
        g1, g2, far = parts(y)
        Rn = field_gauss(y[None], centres, sig, m)[0]
        f = phi(y[None], a, R)[0]
        e1 = np.abs(Rphi(y, 1) - (f * Rn + g1 - f * far)).max()
        e2 = np.abs(Rphi(y, 2) - (f * f * Rn + g2 - f * f * far)).max()
        print(f"(c) y={y}: error of (4) for phi {e1:.1e}, for phi^2 {e2:.1e};  |V| = {np.linalg.norm(V):.4f}")
    # identity (3) for sigma = phi nu at x, and the rearrangement with V
    pts, wt = polar(x, 3.0, 12, 48)
    keep = phi(pts, a, R) > 0
    pts, wt = pts[keep], wt[keep]
    dn = dens(pts) * wt
    F = phi(pts, a, R)
    Rs = np.array([Rphi(p, 1) for p in pts])                      # R sigma on the grid
    Rnu = field_gauss(pts, centres, sig, m)
    gx1, gx2, farx = parts(x)
    hx = farx - V
    Rnx = field_gauss(x[None], centres, sig, m)[0]
    u = Rnx + gx1 - hx
    up = Rnx + gx2 - hx
    g_2x = gx1 - hx
    # g_2(y) = R sigma - phi R nu + phi V
    g_2 = Rs - F[:, None] * Rnu + F[:, None] * V
    Kyx = K(pts - x)
    lhs = np.sum(Rphi(x, 1) ** 2) + 2 * np.sum(np.sum(Kyx * Rs, 1) * F * dn)
    T = np.sum(np.sum(Kyx * Rnu, 1) * F ** 2 * dn)
    S = np.sum(np.sum(Kyx * (g_2 - g_2x), 1) * F * dn)
    rhs = np.dot(u, u) - np.dot(V, V) + 2 * np.dot(V, up - u + g_2x) - 2 * np.dot(g_2x, u) + 2 * T + 2 * S
    # curvature integral by Monte Carlo
    n = 3000000
    k = rng.choice(len(pts), size=(n, 2), p=(F * dn) / np.sum(F * dn))
    Mtot = np.sum(F * dn)
    c2 = 0.5 * Mtot ** 2 * menger_sq(np.broadcast_to(x, (n, 2)), pts[k[:, 0]] + 1e-9 * rng.normal(size=(n, 2)), pts[k[:, 1]] + 1e-9 * rng.normal(size=(n, 2)))
    print(f"(c) left side of (3) for sigma = phi nu: {lhs:.5f};  rearranged with V: {rhs:.5f};  half curvature integral: {c2.mean():.4f} +- {c2.std()/np.sqrt(n):.4f}")
    print(f"    -|V|^2 = {-np.dot(V, V):.4f},  bound after dropping V: |u|^2+|u'-u+g2|^2-2 g2.u+2T+2S = {np.dot(u,u)+np.dot(up-u+g_2x,up-u+g_2x)-2*np.dot(g_2x,u)+2*T+2*S:.4f} (must be >= the curvature integral)")


if __name__ == "__main__":
    test_a()
    test_field3()
    test_b()
    test_c()
