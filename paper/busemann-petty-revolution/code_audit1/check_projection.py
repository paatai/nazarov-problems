"""Independent numerical tests for Section 5 (evidence only).

Left sides: support point of M_{Pi N} from Cauchy's formula (surface area measure of N), without sections.
Right sides: formula (5.2), with (s_N,t_N) found by direct maximization of u s + t over the section N_r
(golden section search on the concave function s -> u s + zeta(sqrt(r^2+s^2))), without using the relation v = s/(u x).
"""
import numpy as np
from scipy.special import gamma, betainc
from numpy.polynomial.legendre import leggauss as _lg
from functools import lru_cache
leggauss = lru_cache(None)(_lg)
rng = np.random.default_rng(7)


def om(m):
    return np.pi ** (m / 2) / gamma(m / 2 + 1)


def sph(m):  # surface of S^{m-1} in R^m; S^0 has measure 2
    return m * om(m)


class Smooth:
    """|x/a|^k+|z/b|^l=1"""

    def __init__(s, a, b, k, l):
        s.a, s.b, s.k, s.l, s.R, s.Z = a, b, k, l, a, b

    def zeta(s, x):
        return s.b * np.maximum(1 - (x / s.a) ** s.k, 0) ** (1 / s.l)

    def normal_v(s, x, z):  # outer normal (1,v)
        gx = s.k / s.a * (x / s.a) ** (s.k - 1)
        gz = s.l / s.b * (z / s.b) ** (s.l - 1)
        return gz / gx

    def pieces(s, m=800):
        """tau-quadrature: x, A=-dz, B=dx (including weights)"""
        t, w = leggauss(m)
        # graded substitution near the end points
        y = (t + 1) / 2
        g = y ** 3 * (10 - 15 * y + 6 * y * y)
        dg = 30 * y * y * (1 - y) ** 2
        tau, wt = np.pi / 2 * g, np.pi / 2 * dg * w / 2
        y1 = (1 - t) / 2
        S, C = np.sin(tau), np.sin(np.pi / 2 * y1 ** 3 * (10 - 15 * y1 + 6 * y1 * y1))
        x = s.a * S ** (2 / s.k)
        A = s.b * (2 / s.l) * C ** (2 / s.l - 1) * S
        B = s.a * (2 / s.k) * S ** (2 / s.k - 1) * C
        return x, A * wt, B * wt


class Poly:
    """meridian polygon with vertices in the closed first quadrant from (0,Z) to (R,0) (order: x increasing)"""

    def __init__(s, V):
        s.V = np.array(V, float)
        s.R, s.Z = s.V[-1, 0], s.V[0, 1]

    def zeta(s, x):
        X, Zz = s.V[:, 0], s.V[:, 1]
        keep = np.concatenate([[True], np.diff(X) > 1e-14])
        Xk, Zk = X[keep], Zz[keep]
        return np.interp(x, Xk, Zk)

    def pieces(s, m=60):
        t, w = leggauss(m)
        xs, As, Bs = [], [], []
        for (x1, z1), (x2, z2) in zip(s.V[:-1], s.V[1:]):
            y = (t + 1) / 2
            xs.append(x1 + (x2 - x1) * y)
            As.append((z1 - z2) * w / 2)
            Bs.append((x2 - x1) * w / 2)
        return np.concatenate(xs), np.concatenate(As), np.concatenate(Bs)


def cauchy_point(N, n, u):
    """(x^,z^) for Pi N at the outer normal (1,u) from h(xi,u)=1/2 int |<.,v>| dS_N"""
    x, A, B = N.pieces()
    k = sph(n - 1)  # |S^{n-2}|
    with np.errstate(divide="ignore", invalid="ignore"):
        c = np.where(A > 0, u * B / A, np.inf)
    c = np.minimum(c, 1.0)
    P = betainc(0.5, (n - 2) / 2, c ** 2)  # P(|w1|<c), w uniform on S^{n-2}
    # E[w1 ; w1>c]*2 with density const (1-w^2)^{(n-4)/2}
    cn = gamma((n - 1) / 2) / (np.sqrt(np.pi) * gamma((n - 2) / 2))
    E = 2 * cn * (1 - c * c) ** ((n - 2) / 2) / (n - 2)
    zh = k * np.sum(x ** (n - 2) * B * P)
    xh = k * np.sum(x ** (n - 2) * A * E)
    return xh, zh


def support_section(N, r, u):
    """argmax over s in [0, sqrt(R^2-r^2)] of u s + zeta(sqrt(r^2+s^2))"""
    lo, hi = np.zeros_like(r), np.sqrt(np.maximum(N.R ** 2 - r ** 2, 0))
    g = lambda s: u * s + N.zeta(np.minimum(np.sqrt(r * r + s * s), N.R))
    ph = (np.sqrt(5) - 1) / 2
    for _ in range(110):
        m1, m2 = hi - ph * (hi - lo), lo + ph * (hi - lo)
        left = g(m1) >= g(m2)
        lo, hi = np.where(left, lo, m1), np.where(left, m2, hi)
    s = (lo + hi) / 2
    top = np.sqrt(np.maximum(N.R ** 2 - r ** 2, 0))
    # end point (vertical edge of N_r)
    e = u * top + N.zeta(np.full_like(r, N.R))
    s = np.where(e >= g(s), top, s)
    return s, N.zeta(np.minimum(np.sqrt(r * r + s * s), N.R))


def section_point(N, n, u, m=800):
    t, w = leggauss(m)
    y = (t + 1) / 2
    g = y ** 3 * (10 - 15 * y + 6 * y * y)
    dg = 30 * y * y * (1 - y) ** 2
    r, wr = N.R * g, N.R * dg * w / 2
    s, tt = support_section(N, r, u)
    c = 2 * sph(n - 2)  # |S^{n-3}|, with |S^0|=2
    return c * np.sum(wr * r ** (n - 3) * tt), c * np.sum(wr * r ** (n - 3) * s), r, s, tt


def random_poly():
    k = rng.integers(2, 6)
    ang = np.sort(rng.uniform(0.05, np.pi / 2 - 0.05, k))
    L = rng.uniform(0.2, 1, k)
    d = rng.uniform(0, 0.8) * (rng.random() < 0.6)
    e = rng.uniform(0, 0.8) * (rng.random() < 0.6)
    Vs = [(0.0, 0.0)]
    if d > 0:
        Vs.append((d, 0.0))
    for a, l in zip(ang, L):
        Vs.append((Vs[-1][0] + l * np.cos(a), Vs[-1][1] - l * np.sin(a)))
    if e > 0:
        Vs.append((Vs[-1][0], Vs[-1][1] - e))
    V = np.array(Vs)
    V[:, 1] -= V[-1, 1]
    return Poly(V), d, e


if __name__ == "__main__":
    import functools
    print = functools.partial(print, flush=True)
    worst = 0
    print("Lemma 5.2(b): Cauchy (x^,z^) against (5.2)")
    for n in (3, 4, 5, 6, 9):
        for N in (Smooth(1, 1.6, 2.5, 1.5), Smooth(1.4, .7, 1.4, 3), Smooth(1, 1, 2, 2)):
            for u in (0.05, 0.6, 1.7, 12.0):
                a = cauchy_point(N, n, u)
                b = section_point(N, n, u)
                err = max(abs(a[0] - b[0]) / a[0], abs(a[1] - b[1]) / a[1])
                worst = max(worst, err)
                # relation v = s/(u x): compare with the normal of the meridian at (x,t)
                r, s, t = b[2:]
                x = np.sqrt(r * r + s * s)
                ok = (r > 1e-3 * N.R) & (r < 0.999 * N.R) & (t > 1e-6)
                dv = np.max(np.abs(N.normal_v(x[ok], t[ok]) * u * x[ok] / s[ok] - 1))
                if u == 0.6:
                    print(f" n={n} ({N.a},{N.b};{N.k},{N.l}) u={u}: Cauchy {a[0]:.8f} {a[1]:.8f} | (5.2) {b[0]:.8f} {b[1]:.8f} | rel.err {err:.1e} | v-relation {dv:.1e}")
    print(" worst relative error, smooth bodies:", worst)
    worst = 0
    wc = 0
    for it in range(60):
        N, d, e = random_poly()
        n = int(rng.integers(3, 8))
        for u in (0.3, 1.1, 4.0):
            a = cauchy_point(N, n, u)
            b = section_point(N, n, u, 1000)
            worst = max(worst, abs(a[0] - b[0]) / (a[0] + a[1]), abs(a[1] - b[1]) / (a[0] + a[1]))
        # Lemma 5.2(c): limits
        xinf = cauchy_point(N, n, 1e7)[0]
        z0 = cauchy_point(N, n, 1e-7)[1]
        dP, eP = 2 * om(n - 2) * N.R ** (n - 2) * e, om(n - 1) * d ** (n - 1)
        wc = max(wc, abs(xinf - dP), abs(z0 - eP))
        # Lemma 5.2(d)
        Zp = cauchy_point(N, n, 1e9)[1]
        wc = max(wc, abs(Zp - om(n - 1) * N.R ** (n - 1)) / Zp)
        y = np.linspace(0, N.R, 200001)
        f = 2 * sph(n - 2) * y ** (n - 3) * N.zeta(y)
        Rp = np.sum((f[1:] + f[:-1]) / 2) * (y[1] - y[0])
        wc = max(wc, abs(cauchy_point(N, n, 1e-9)[0] - Rp) / Rp)
    print(" worst error, 60 random polygon meridians with corners, facets, edges:", worst)
    print(" worst error in Lemma 5.2(c),(d):", wc)

    # mean value identities (5.8)/(5.9) with L = Pi K for arbitrary strictly convex K; kappa_L from Cauchy
    w1 = 0
    viol = 0
    for it in range(40):
        K = Smooth(rng.uniform(.5, 2), rng.uniform(.5, 2), rng.uniform(1.2, 5), rng.uniform(1.2, 5))
        n = int(rng.integers(3, 8))
        for u in np.exp(rng.uniform(-3, 3, 4)):
            xL, zL = cauchy_point(K, n, u)
            _, _, r, s, t = section_point(K, n, u, 800)
            x = np.sqrt(r * r + s * s)
            ok = (t > 1e-9) & (s > 1e-12) & (r > 1e-5)
            v = K.normal_v(x[ok], t[ok])
            kap = v * x[ok] / t[ok]
            w1 = max(w1, np.max(np.abs(kap * u * t[ok] / s[ok] - 1)[(t[ok] > 1e-4) & (s[ok] > 1e-4)]))
            lhs = zL / (u * xL)
            if not (kap.min() * (1 - 1e-6) <= lhs <= kap.max() * (1 + 1e-6)):
                viol += 1
    print(" (5.7) kappa_N(v)=s/(ut), worst relative error:", w1, "; 1/kappa_L(u) outside the range of kappa_K(v):", viol, "of 160")
