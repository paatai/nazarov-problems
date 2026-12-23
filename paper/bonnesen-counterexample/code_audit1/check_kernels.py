# Curated by Paata Ivanisvili
"""Lemmas 4.1, 4.2, 4.3 (formulas (4.4), (4.5), (4.6), kappa[k]) coded from the printed text and tested at a body without symmetry, d = 3, 5, 6, 7.
H = 1 + 0.04 (y^3 - y^5) + 0.03 y^2, eta(t) = (t-y0)^6, y0 = 0.6; double precision."""
import numpy as np, math
from numpy.polynomial import chebyshev as Ch, polynomial as Po
G = math.gamma; gx, gw = np.polynomial.legendre.leggauss(40); gx = (gx + 1) / 2; gw = gw / 2          # [0,1]
H = lambda y: 1 + .04 * (y ** 3 - y ** 5) + .03 * y * y; H1 = lambda y: .04 * (3 * y * y - 5 * y ** 4) + .06 * y; H2 = lambda y: .04 * (6 * y - 20 * y ** 3) + .06
p = lambda y: H(y) - y * H1(y); q = lambda y: p(y) + (1 - y * y) * H2(y); X = lambda y: y * H(y) + (1 - y * y) * H1(y)
def run(d, x, y0=0.6):
    m = (d - 2) / 2; rho = m + 1; n = math.ceil(rho); N = lambda tau, y: x * (1 - y * y) * p(y) ** 2 - (1 - x) * (tau - X(y)) ** 2; dN = lambda tau, y: -2 * x * y * p(y) * q(y) + 2 * (1 - x) * (tau - X(y)) * q(y)
    def yend(tau, s):
        y = math.sqrt(x)
        for _ in range(20): y = min(1.0, y - N(tau, s * y) / (s * dN(tau, s * y)))
        return y
    Q = lambda tau, s, ye, y: -s * (dN(tau, s * (y[..., None] + gx * (ye - y[..., None]))) * gw).sum(-1)
    def half(tau, s, f, lo=0.0): ye = yend(tau, s); T = math.sqrt(ye - lo); t = T * gx; y = ye - t * t; return T * (gw * 2 * t ** (2 * m - 1) * Q(tau, s, ye, y) ** (m - 1) * f(s * y)).sum()
    D = lambda tau: sum(half(tau, s, lambda y: (tau - X(y)) * q(y)) for s in (1, -1)); a, b = 0.0, 0.01
    for _ in range(12): fa, fb = D(a), D(b); a, b = (b, b - fb * (b - a) / (fb - fa)) if fb != fa else (b, b)
    tau = b if x < 1 else 0.0; ys = {s: yend(tau, s) for s in (1, -1)}
    def k(s, t): v = gx; y = t[..., None] + (1 - v * v) * (ys[s] - t[..., None]); g = Q(tau, s, ys[s], y) ** (m - 1) * p(s * y) * q(s * y) * y; return G(m + 1) / ((d - 1) * p(s * t) ** (d - 2) * t * t) * (gw * 2 * v ** (2 * m - 1) * g).sum(-1)
    J = (0.4, 1.0); poly = {s: Ch.Chebyshev.interpolate(lambda t: k(s, t), 22, domain=J) for s in (1, -1)}
    def kap(s, Y, t):           # Lemma 4.1 in terms of the values of k: hat kappa(w) = Gamma(rho)^{-1} (d/dw)^n [w^n k#(w)], w = Y-t
        w = Y - t; W = Ch.Chebyshev.basis(1, domain=(0, Y - J[0])); dk = poly[s].deriv()
        kt = lambda w: -(dk(Y - np.multiply.outer(w, gx)) * gw).sum(-1)                          # ktilde
        al, be = n - rho, rho + 1                                                                 # weight (1-th)^{al-1} th^{rho}
        ks = (lambda w: (kt(np.multiply.outer(w, 1 - gx ** 2)) * gw * 2 * gx ** (2 * al - 1) * (1 - gx ** 2) ** rho).sum(-1) / G(al)) if al > 0 else kt
        P = Ch.Chebyshev.interpolate(lambda w: w ** n * ks(w), 24, domain=(0, Y - J[0])); return P.deriv(n)(w) / G(rho)
    E = lambda y: G(7) / G(7 + rho) * np.maximum(y - y0, 0) ** (6 + rho)
    def w0(s, y): u = y0 + np.multiply.outer(y - y0, gx); return (y - y0) * (gw * (u - y0) ** 6 / ((d - 1) * p(s * u) ** (d - 2) * u * u)).sum(-1)
    lhs = sum(half(tau, s, lambda Y: p(Y) * q(Y) * (-s) * np.abs(Y) * w0(s, np.abs(Y)), y0) for s in (1, -1)); rhs = 0.0
    for s in (1, -1): Y = ys[s]; t = y0 + (Y - y0) * gx; rhs += -s * (poly[s](Y) * E(Y) + (Y - y0) * (gw * kap(s, Y, t) * E(t)).sum())
    dg = max(abs(k(s, np.array([ys[s]]))[0] - G(m) / (d - 1) * abs(dN(tau, s * ys[s])) ** (m - 1) * q(s * ys[s]) / (ys[s] * p(s * ys[s]) ** (d - 3))) for s in (1, -1))
    di = max(abs(kap(s, ys[s], np.array([ys[s]]))[0] + rho * poly[s].deriv()(ys[s])) for s in (1, -1))
    print(f'd={d} x={x}: tau={tau:.6f} y+={ys[1]:.6f} y-={ys[-1]:.6f}  (4.6): left {lhs:.12e} right {rhs:.12e}  (4.5) error {dg:.1e}  kappa(Y,Y)+rho k\'(Y): {di:.1e}', end='')
    if x == 1: t = np.array([.55, .7, .9]); print('  Lemma 4.3: k_- - k_+ =', '%.1e' % (poly[-1](1.0) - poly[1](1.0)), ' kappa_- - kappa_+ =', kap(-1, 1.0, t) - kap(1, 1.0, t), ' kappa_+ =', kap(1, 1.0, t), end='')
    print(flush=True)
for d in (3, 5, 6, 7):
    for x in (0.7, 1.0): run(d, x)
