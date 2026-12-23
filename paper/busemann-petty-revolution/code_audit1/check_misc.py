"""(4.4) and the identity behind Lemma 4.2; flux identities (3.1)-(3.3); bounds (5.10),(5.11) of Lemma 5.4. Evidence only."""
import numpy as np
from check_gap import Law, ball_cap_ellipsoid
from check_projection import Smooth, cauchy_point, om
from numpy.polynomial.legendre import leggauss
rng = np.random.default_rng(3)

# --- (4.4): a'(phi) = 2 sin cos I(sin^2 phi), I(y) = E[S^2 G'(S^2 y + (1-S^2)B)], G smooth test function (superellipse meridian)
print("(4.4) and 1/kappa-1 = 2 (h/a) sin(phi) I / x for h = 1/a")
for p, q in [(2, 1), (3, 1), (2, 2), (3, 2), (2, 3), (4, 3)]:
    law = Law(p, q, 400, 80)
    n = p + q
    A, B0 = 0.7, 1.4                      # G(tau) = (tau/B0^2+(1-tau)/A^2 + .3 tau^2)^(-(n-1)/2)-type smooth function
    D = lambda t: (1 - t) / A ** 2 + t / B0 ** 2 + 0.2 * np.sin(2 * t)
    dD = lambda t: -1 / A ** 2 + 1 / B0 ** 2 + 0.4 * np.cos(2 * t)
    G = lambda t: D(t) ** (-(n - 1) / 2)
    dG = lambda t: -(n - 1) / 2 * D(t) ** (-(n + 1) / 2) * dD(t)
    err = 0
    for ph in (0.2, 0.7, 1.3):
        tau = lambda f: law.S2 * np.sin(f) ** 2 + (1 - law.S2) * law.B
        a = lambda f: G(tau(f)) @ law.w
        I = (law.S2 * dG(tau(ph))) @ law.w
        e = 1e-4
        da = (8 * (a(ph + e) - a(ph - e)) - (a(ph + 2 * e) - a(ph - 2 * e))) / (12 * e)
        err = max(err, abs(da / (2 * np.sin(ph) * np.cos(ph) * I) - 1))
        h, dh = 1 / a(ph), -da / a(ph) ** 2
        x, z = h * np.sin(ph) + dh * np.cos(ph), h * np.cos(ph) - dh * np.sin(ph)
        kap = x * np.cos(ph) / (z * np.sin(ph))
        err = max(err, abs((1 / kap - 1) / (2 * h / a(ph) * np.sin(ph) * I / x) - 1))
    print(f"  ({p},{q}): max relative error {err:.1e}")

# --- (3.1),(3.2),(3.3): curvature function f = (h+h'')(x/sin)^(p-1)(z/cos)^(q-1) of a smooth body given by h
print("(3.1)-(3.3)")
hfun = lambda f: np.sqrt(1.3 * np.sin(f) ** 2 + 0.8 * np.cos(f) ** 2) + 0.05 * np.cos(2 * f) ** 2
def d(f, k, e=2e-3):
    return (-hfun(f + 2 * e) + 8 * hfun(f + e) - 8 * hfun(f - e) + hfun(f - 2 * e)) / (12 * e) if k == 1 else \
        (-hfun(f + 2 * e) + 16 * hfun(f + e) - 30 * hfun(f) + 16 * hfun(f - e) - hfun(f - 2 * e)) / (12 * e * e)
X = lambda f: hfun(f) * np.sin(f) + d(f, 1) * np.cos(f)
Zz = lambda f: hfun(f) * np.cos(f) - d(f, 1) * np.sin(f)
t, w = leggauss(400)
def integ(g, a, b):
    s = (a + b) / 2 + (b - a) / 2 * t
    return (b - a) / 2 * np.sum(w * g(s))
fg = np.linspace(0, np.pi / 2, 20001)
Xg, Zg = X(fg), Zz(fg)
for p, q in [(1, 1), (2, 1), (1, 2), (3, 2), (2, 4)]:
    n = p + q
    f = lambda s: (hfun(s) + d(s, 2)) * (X(s) / np.sin(s)) ** (p - 1) * (Zz(s) / np.cos(s)) ** (q - 1)
    er = 0
    for ph in (0.4, 1.0, 1.45):
        L1 = integ(lambda x: x ** (p - 1) * np.interp(x, Xg, Zg) ** (q - 1), 0, float(X(ph)))
        R1 = integ(lambda s: f(s) * np.sin(s) ** (p - 1) * np.cos(s) ** q, 0, ph)
        L2 = integ(lambda z: z ** (q - 1) * np.interp(z, Zg[::-1], Xg[::-1]) ** (p - 1), 0, float(Zz(ph)))
        R2 = integ(lambda s: f(s) * np.sin(s) ** p * np.cos(s) ** (q - 1), ph, np.pi / 2)
        er = max(er, abs(L1 / R1 - 1), abs(L2 / R2 - 1))
    k = lambda s: X(s) * np.cos(s) / (Zz(s) * np.sin(s))
    e0 = abs(k(1e-3) / (f(1e-3) / Zg[0] ** (n - 1)) ** (1 / p) - 1)
    e1 = abs(k(np.pi / 2 - 1e-3) / (Xg[-1] ** (n - 1) / f(np.pi / 2 - 1e-3)) ** (1 / q) - 1)
    print(f"  ({p},{q}): fluxes {er:.1e}; end values {e0:.1e} {e1:.1e}")

# --- (5.10): x_{Pi N}(u) <= 2 om_{n-2} R^{n-2} z_N(1/u);  (5.11): z_{Pi N}(eps) <= 2 om_{n-2} eps (r0^{n-2} Theta(eps) + v0 R^{n-1})
bad = 0
cnt = 0
for it in range(200):
    K = Smooth(rng.uniform(.5, 2), rng.uniform(.5, 2), rng.uniform(1.2, 5), rng.uniform(1.2, 5))
    n = int(rng.integers(3, 8))
    tau = np.linspace(1e-6, np.pi / 2 - 1e-6, 40001)
    xx, zz = K.a * np.sin(tau) ** (2 / K.k), K.b * np.cos(tau) ** (2 / K.l)
    vv = K.normal_v(xx, zz)                      # decreasing in x
    o = np.argsort(vv)
    xN, zN = lambda v: np.interp(v, vv[o], xx[o]), lambda v: np.interp(v, vv[o], zz[o])
    for u in np.exp(rng.uniform(0, 4, 3)):
        cnt += 2
        bad += cauchy_point(K, n, u)[0] > 2 * om(n - 2) * K.R ** (n - 2) * zN(1 / u) * (1 + 1e-6)
        eps = 1 / u
        r0 = rng.uniform(.1, .9) * K.R
        v0 = vv[xx >= r0].max()
        m = vv <= 1 / eps
        Th = (vv[m] * xx[m]).max()
        bad += cauchy_point(K, n, eps)[1] > 2 * om(n - 2) * eps * (r0 ** (n - 2) * Th + v0 * K.R ** (n - 1)) * (1 + 1e-6)
print("(5.10),(5.11): violations", bad, "of", cnt)

# --- convergence of the n=3 comparison (Cauchy against (5.2)) under refinement
from check_projection import section_point
N = Smooth(1.0, 1.6, 2.5, 1.5)
for m in (400, 1600):
    N.pieces = (lambda m=m, N=N: Smooth.pieces(N, m))
    a, b = cauchy_point(N, 3, 0.05), section_point(N, 3, 0.05, m)[:2]
    print("  n=3, nodes", m, "relative differences", abs(a[0] / b[0] - 1), abs(a[1] / b[1] - 1))
