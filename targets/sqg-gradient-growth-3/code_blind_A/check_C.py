# Curated by Paata Ivanisvili
"""Statement C: numerical check of the exact identity behind it.

B(y) = arctan(y/s) solves B_t - lam*y*B_y + kap*|d_y|B = 0 when s' = -lam*s + kap.
theta(z) = B(y + g(z)) with a compactly supported g, so p is compactly supported.
P(q,y) = int_{B(y)}^{q} (Yinv(b) - y) db  >= 0,  p(z) = P(theta(z), y),  Y = Yinv(theta(z)).

(1) integrand identity
    (Y-y)(theta-theta') - int_y^Y [B(e)-B(e+j2)] de - (p-p') = P(theta', Y+j2)
(2) the integrated version
    (Y-y) Lam theta - int_y^Y Lam B de - Lam p = (1/2pi) int P(theta(z+j), Y+j2) |j|^-3 dj
(3) the equation for p, with d/dt p from a finite difference in time.
Usage: python3 check_C.py
"""
import numpy as np

rng = np.random.default_rng(3)


def B(y, s):
    return np.arctan(y / s)


def Binv(q, s):
    return s * np.tan(q)


def Bint(y, s):
    # primitive of B
    return y * np.arctan(y / s) - 0.5 * s * np.log(s * s + y * y)


def P(q, y, s):
    # int_y^Y (e-y) B'(e) de with Y = Binv(q)
    Y = Binv(q, s)
    return (Y - y) * q - (Bint(Y, s) - Bint(y, s))


def bump(r2):
    out = np.zeros_like(r2)
    m = r2 < 1
    out[m] = np.exp(1 - 1 / (1 - r2[m]))
    return out


def g(x, y):
    return 0.8 * bump(((x - 0.1) ** 2 + (y - 0.2) ** 2) / 1.7) - 0.5 * bump(((x + 0.6) ** 2 + 2 * (y + 0.1) ** 2) / 0.9)


def theta(x, y, s):
    return B(y + g(x, y), s)


# (1)
s = 0.37
worst = 0.0
minP = np.inf
for _ in range(20000):
    x, y, j1, j2 = rng.normal(size=4) * np.array([1, 1, 1.5, 1.5])
    th, thp = theta(np.array(x), np.array(y), s), theta(np.array(x + j1), np.array(y + j2), s)
    Y = Binv(th, s)
    lhs = (Y - y) * (th - thp) - (Bint(Y, s) - Bint(y, s) - Bint(Y + j2, s) + Bint(y + j2, s)) - (P(th, y, s) - P(thp, y + j2, s))
    rhs = P(thp, Y + j2, s)
    worst = max(worst, abs(lhs - rhs))
    minP = min(minP, float(rhs))
print("(1) integrand identity: max |lhs-rhs| = %.2e, min P = %.2e" % (worst, minP))

# polar quadrature for (1/2pi) pv int (f(z)-f(z+j)) |j|^-3 dj
nphi = 256
phi = (np.arange(nphi) + 0.5) * 2 * np.pi / nphi
xg, wg = np.polynomial.legendre.leggauss(40)


def radial_nodes(R):
    edges = np.concatenate([[0.0], np.geomspace(1e-3, R, 40)])
    r = np.concatenate([(b - a) / 2 * xg + (a + b) / 2 for a, b in zip(edges[:-1], edges[1:])])
    w = np.concatenate([(b - a) / 2 * wg for a, b in zip(edges[:-1], edges[1:])])
    return r, w


def Lam_compact(f, x, y, R=12.0):
    """f compactly supported in |z| < R/2; f(z) counts on |j| > R through 1/R."""
    r, w = radial_nodes(R)
    rr, pp = np.meshgrid(r, phi, indexing="ij")
    vals = f(np.array(x), np.array(y)) - f(x + rr * np.cos(pp), y + rr * np.sin(pp))
    mean = vals.mean(axis=1)
    return float(np.sum(w * mean / r ** 2) + f(np.array(x), np.array(y)) / R)


def LamB(y, s):
    return y / (s * s + y * y)


def int_LamB(y, Y, s):
    return 0.5 * np.log((s * s + Y * Y) / (s * s + y * y))


def Lam_theta(x, y, s):
    return LamB(y, s) + Lam_compact(lambda a, b: theta(a, b, s) - B(b, s), x, y)


def Lam_p(x, y, s):
    return Lam_compact(lambda a, b: P(theta(a, b, s), b, s), x, y)


def deficit(x, y, s):
    Y = float(Binv(theta(np.array(x), np.array(y), s), s))
    r, w = radial_nodes(4000.0)
    rr, pp = np.meshgrid(r, phi, indexing="ij")
    j1, j2 = rr * np.cos(pp), rr * np.sin(pp)
    vals = P(theta(x + j1, y + j2, s), Y + j2, s)
    return float(np.sum(w * vals.mean(axis=1) / r ** 2))


print("(2),(3): lam = 1.3, kap = 0.21, u = (x*y+1, -1.3*y+0.4*sin(x)*cos(y))")
lam, kap = 1.3, 0.21
for (x, y) in [(0.1, 0.3), (-0.5, 0.0), (0.7, -0.4), (0.3, 1.0), (3.0, 0.5)]:
    th = float(theta(np.array(x), np.array(y), s))
    Y = float(Binv(th, s))
    p0 = float(P(th, y, s))
    Lt, Lp, D = Lam_theta(x, y, s), Lam_p(x, y, s), deficit(x, y, s)
    lhs2 = (Y - y) * Lt - int_LamB(y, Y, s) - Lp
    h = 1e-5
    u1, u2 = x * y + 1, -1.3 * y + 0.4 * np.sin(x) * np.cos(y)
    tx = float(theta(np.array(x + h), np.array(y), s) - theta(np.array(x - h), np.array(y), s)) / (2 * h)
    ty = float(theta(np.array(x), np.array(y + h), s) - theta(np.array(x), np.array(y - h), s)) / (2 * h)
    tht = -(u1 * tx + u2 * ty) - kap * Lt
    sdot = -lam * s + kap
    pt = float(P(th + h * tht, y, s + h * sdot) - P(th - h * tht, y, s - h * sdot)) / (2 * h)
    pf = lambda a, b: float(P(theta(np.array(a), np.array(b), s), b, s))
    px, py = (pf(x + h, y) - pf(x - h, y)) / (2 * h), (pf(x, y + h) - pf(x, y - h)) / (2 * h)
    L = pt + u1 * px + u2 * py + kap * Lp
    Rr = -lam * p0 - (th - float(B(y, s))) * (u2 + lam * y)
    print("z=(%5.2f,%5.2f) p=%.4f  (2) lhs %.6f deficit %.6f   (3) left %.6f right %.6f right-left %.6f kap*deficit %.6f"
          % (x, y, p0, lhs2, D, L, Rr, Rr - L, kap * D))
