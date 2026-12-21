# Curated by Paata Ivanisvili
"""Numerical test (evidence only) of the strict monotonicity in Sections 4 and 5 of constructor_A.md for arbitrary bodies of revolution.

g(phi) = x/(z tan phi), (x,z) the boundary point with normal angle phi; g is constant exactly for ellipsoids of revolution, and
h_{T_lambda K}' <= 0 (>= 0) on [0,pi/2] iff lambda^2 >= max g (<= min g).  One turn of the loop, h -> rho -> a -> h~:
   Problem 5:  h~ = 1/a ;
   Problem 8:  f~ = a^{n+1}, x~^{n-1} = (n-1) int_0^y f~ y^{n-2} dy, p~ = x~/sin, h~ = R~ + cos int_phi^{pi/2}(R~-p~) sin/cos^2, R~ = p~(pi/2).
Expected: [min g~, max g~] lies inside the open interval (min g, max g) unless the body is an ellipsoid.
"""
import numpy as np
from scipy.special import roots_jacobi

rng = np.random.default_rng(3)
J, NT = 7, 401
m = 2 * np.arange(J + 1)
tab = np.linspace(0, np.pi / 2, NT)
y = np.sin(tab)
gl, wl = np.polynomial.legendre.leggauss(40)
gl, wl = (gl + 1) / 2, wl / 2
gt, wt = np.polynomial.legendre.leggauss(60)


def H012(c, p):
    e = p[..., None] * m
    return np.cos(e) @ c, -np.sin(e) @ (m * c), -np.cos(e) @ (m * m * c)


def loop(c, n):
    x, w = roots_jacobi(40, (n - 4) / 2, (n - 4) / 2)
    s, ws = np.abs(x), w / w.sum()
    H, H1, H2 = H012(c, tab)
    if H.min() < 0.2 or (H + H2).min() < 0.02:
        return None
    beta = tab + np.arctan(H1 / H)

    def section(phi):
        """a and da/dphi (exact differentiation under the integral)"""
        b = np.arccos(np.clip(np.sin(phi)[:, None] * s[None, :], 0, 1))
        p = np.interp(b, beta, tab)
        for _ in range(5):
            h, h1, h2 = H012(c, p)
            p = p - (p + np.arctan(h1 / h) - b) * (h * h + h1 * h1) / (h * (h + h2))
        h, h1, h2 = H012(c, p)
        rho = np.hypot(h, h1)
        drdt = -rho * h1 / h / np.sin(b)
        return (rho ** (n - 1)) @ ws, np.cos(phi) * (((n - 1) * rho ** (n - 2) * drdt * s) @ ws)

    phi = tab[1:-1]
    x0, z0 = H * np.sin(tab) + H1 * np.cos(tab), H * np.cos(tab) - H1 * np.sin(tab)
    g = np.concatenate([[(H[0] + H2[0]) / H[0]], x0[1:-1] / (z0[1:-1] * np.tan(phi)), [H[-1] / (H[-1] + H2[-1])]])
    a, da = section(phi)
    h, h1 = 1 / a, -da / a ** 2
    g5 = (h * np.sin(phi) + h1 * np.cos(phi)) / ((h * np.cos(phi) - h1 * np.sin(phi)) * np.tan(phi))
    # Problem 8: Chebyshev interpolation of f~ in tau = cos(2 phi) for accurate integrals
    q = 40
    th = (np.arange(q) + 0.5) * np.pi / q
    ph = th / 2
    cf = np.polynomial.chebyshev.chebfit(np.cos(th), section(ph)[0] ** (n + 1), q - 1)
    F = lambda yy: np.polynomial.chebyshev.chebval(1 - 2 * yy ** 2, cf)
    P = lambda pp: ((n - 1) * (F(np.sin(pp)[..., None] * gl) * gl ** (n - 2)) @ wl) ** (1 / (n - 1))
    R = P(np.array([np.pi / 2]))[0]
    # int_phi^{pi/2} (R-p) sin/cos^2 : integrand is smooth
    mid, half = (np.pi / 2 + phi) / 2, (np.pi / 2 - phi) / 2
    nodes = mid[:, None] + half[:, None] * gt[None, :]
    integ = ((R - P(nodes)) * np.sin(nodes) / np.cos(nodes) ** 2 * wt).sum(1) * half
    h8, p8 = R + np.cos(phi) * integ, P(phi)
    g8 = p8 * np.cos(phi) ** 2 / (h8 - p8 * np.sin(phi) ** 2)
    return g, g5, g8[: -12]


for n in (3, 4, 5, 6, 7, 9):
    out = {5: [0, -9.0, 0.0], 8: [0, -9.0, 0.0]}
    cnt = 0
    while cnt < 120:
        c = np.zeros(J + 1)
        c[0] = 1
        q = rng.integers(1, J + 1)
        c[1:q + 1] = rng.normal(size=q) * 10 ** rng.uniform(-2, -0.2) / (1 + np.arange(1, q + 1) ** 2)
        r = loop(c, n)
        if r is None:
            continue
        g, g5, g8 = r
        L = np.log(g.max() / g.min())
        if L < 1e-2:
            continue
        cnt += 1
        for key, gg in ((5, g5), (8, g8)):
            e = max(np.log(gg.max() / g.max()), np.log(g.min() / gg.min())) / L
            out[key][0] += e >= 0
            out[key][1] = max(out[key][1], e)
            out[key][2] = max(out[key][2], np.log(gg.max() / gg.min()) / L)
    print("n=%d, %d bodies: " % (n, cnt) + " ; ".join("Problem %d: violations %d, largest excess %.2e, worst ratio of lengths %.3f" % (k, *v) for k, v in out.items()), flush=True)
