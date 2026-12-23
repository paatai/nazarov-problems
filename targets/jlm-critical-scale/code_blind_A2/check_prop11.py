# Curated by Paata Ivanisvili
"""Deterministic checks for blind_reconstruction_A2.md.

(1) Proposition 11: lambda(delta), J_G(delta), both asymptotics, and the comparison of J_G
    with the explicit tilt of Section 7.1 of blind_reconstruction_A.md (J_G must be smaller).
    With lambda = Lam * exp(delta^2/2) everything is written with bounded quantities.
(2) Shift covariance: K(z+j,w+j) = K(z,w) exp(i j (Im z - Im w)).
(3) Smallest eigenvalue tau_J of the Gram matrix of e_0..e_{J-1} on the strip 0 < Re w < 1/2
    (Lemma 1): it must be bounded below by exp(-C J log(J+1)).
"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import zeta, gammaln

pi = np.pi


def pieces(d):
    kst = (d + np.sqrt(d * d + 4)) / 2                 # maximum of (k-d) exp(-k^2/2)
    g = lambda k: (k - d) * np.exp((d * d - k * k) / 2)
    return kst, g(kst), g


def left_arg(k, d, Lam):                               # log of Lam (d-k) exp((d^2-k^2)/2), k<d
    return np.log(Lam) + np.log(d - k) + (d * d - k * k) / 2


GX, GW = np.polynomial.legendre.leggauss(40)


def right(fun, d, Lam):
    """integral over k > d; the mesh is graded towards the near pole at kst"""
    kst, gmax, g = pieces(d)
    curv = Lam * abs((g(kst + 1e-4) - 2 * gmax + g(kst - 1e-4)) / 1e-8)
    eps = max(1e-13, np.sqrt(max(1 - Lam * gmax, 1e-26) * 2 / curv))
    e = np.concatenate(([0], np.geomspace(eps / 4, 14, 90)))
    tot = 0.0
    for a, b in zip(e[:-1], e[1:]):
        for lo, hi in ((kst + a, kst + b), (max(d, kst - b), max(d, kst - a))):
            if hi > lo:
                tot += (hi - lo) / 2 * np.dot(GW, fun((lo + hi) / 2 + (hi - lo) / 2 * GX))
    return tot


def constraint(Lam, d):
    kst, gmax, g = pieces(d)
    f = lambda k: 1 / (1 + np.exp(-min(700, max(-700, left_arg(k, d, Lam)))))
    w = max(12.0, 3 * d)
    L = quad(f, -d - w, -d, limit=400)[0] + quad(f, -d, d, limit=400, points=None)[0]
    h = lambda k: g(k) / (1 - Lam * g(k))
    R = right(h, d, Lam)
    return R - L / Lam


def solve(d):
    gmax = pieces(d)[1]
    return brentq(lambda t: constraint(np.exp(t), d), np.log(1e-9 / gmax), np.log((1 - 1e-9) / gmax), xtol=1e-13)


def J_G(d, Lam):
    kst, gmax, g = pieces(d)

    def fl(k):                                         # k<d: s = 1/(1+u), u>0
        a = left_arg(k, d, Lam)
        lu = np.logaddexp(0, a)
        return -1 / (1 + np.exp(-min(700, max(-700, a)))) + lu
    fr = lambda k: (lambda u: u / (1 - u) + np.log1p(-u))(Lam * g(k))
    w = max(12.0, 3 * d)
    return quad(fl, -d - w, -d, limit=400)[0] + quad(fl, -d, d, limit=400)[0] + right(fr, d, Lam)


print("(1) delta, lambda e^{-delta^2/2}, J_G, J_G/(2 sqrt(pi) delta^2), J_G/(2 delta^3/3), (J_G-2delta^3/3)/(delta log delta)")
for d in (0.001, 0.01, 0.1, 0.5, 1, 2, 4, 8, 16, 32, 64):
    t = solve(d); J = J_G(d, np.exp(t))
    tail = "%.4f" % ((J - 2 * d ** 3 / 3) / (d * np.log(d))) if d > 1 else "-"
    print("   %7.3f  %.6f  %.8g  %.5f  %.5f  %s" % (d, np.exp(t), J, J / (2 * np.sqrt(pi) * d * d), J / (2 * d ** 3 / 3), tail))
print("   ratio of the quadratic coefficients of J_G and J: zeta(3/2) = %.6f" % zeta(1.5))

print("(2) shift covariance of K")
rng = np.random.default_rng(3)
K = lambda z, w: np.exp(z * np.conj(w) - abs(z) ** 2 / 2 - abs(w) ** 2 / 2)
err = 0
for _ in range(1000):
    z, w = rng.normal(size=2) + 1j * rng.normal(size=2); j = rng.integers(-4, 5)
    err = max(err, abs(K(z + j, w + j) - K(z, w) * np.exp(1j * j * (z.imag - w.imag))))
print("   largest error %.1e" % err)

print("(3) J, tau_J, -log(tau_J)/(J log(J+1))")
xs, wx = np.polynomial.legendre.leggauss(60); xs = 0.25 + 0.25 * xs; wx = 0.25 * wx
ys, wy = np.polynomial.legendre.leggauss(400); ys = 12 * ys; wy = 12 * wy
X, Y = np.meshgrid(xs, ys, indexing="ij"); w = (X + 1j * Y).ravel(); ww = np.outer(wx, wy).ravel()
for Jn in (1, 2, 3, 5, 8, 12):
    E = np.array([np.exp(-abs(w) ** 2 / 2 - 0.5 * (gammaln(k + 1) + np.log(pi))) * np.conj(w) ** k for k in range(Jn)])
    M = (E * ww) @ E.conj().T
    tau = np.linalg.eigvalsh(M)[0]
    print("   %2d  %.3e  %.3f" % (Jn, tau, -np.log(tau) / (Jn * np.log(Jn + 1))))
