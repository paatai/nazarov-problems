# Curated by Paata Ivanisvili
"""Direct tests of the formulas and of Theorem 1 on one non-ellipsoidal body (evidence only; independent of code_A/)."""
import numpy as np
from scipy.special import gamma

rng = np.random.default_rng(7)
EPS = 0.05


def H(p, e=EPS):
    """meridian support function h = 1 + e cos 4phi and two derivatives; h+h'' = 1-15 e cos 4phi > 0"""
    return 1 + e * np.cos(4 * p), -4 * e * np.sin(4 * p), -16 * e * np.cos(4 * p)


def rho_of(beta, e=EPS):
    """radial function in the direction with angle beta from the axis (Newton for the normal angle)"""
    b = np.asarray(beta, float)
    p = b.copy()
    for _ in range(60):
        h, h1, h2 = H(p, e)
        p = p - (p + np.arctan(h1 / h) - b) * (h * h + h1 * h1) / (h * (h + h2))
    h, h1, _ = H(p, e)
    return np.hypot(h, h1)


kap = lambda m: np.pi ** (m / 2) / gamma(m / 2 + 1)
gl, wl = np.polynomial.legendre.leggauss(400)
u = (gl + 1) * np.pi / 4
wu = wl * np.pi / 4


def a_quad(phi, n):
    w = wu * np.cos(u) ** (n - 3)
    w = w / w.sum()
    return (rho_of(np.arccos(np.sin(np.atleast_1d(phi))[:, None] * np.sin(u))) ** (n - 1)) @ w


def dens(phi, n):
    h, h1, h2 = H(phi)
    return (h + h2) * (h + h1 / np.tan(phi)) ** (n - 2)


print("--- 1. Theorem 1 on the body h = 1+%.2f cos 4phi: f_K/A_K^{n+1} is not constant" % EPS)
phi = np.linspace(1e-3, np.pi / 2 - 1e-3, 400)
for n in (3, 4, 5, 8):
    q = dens(phi, n) / a_quad(phi, n) ** (n + 1)
    h, h1, h2 = H(phi)
    x, z = h * np.sin(phi) + h1 * np.cos(phi), h * np.cos(phi) - h1 * np.sin(phi)
    g = x / (z * np.tan(phi))
    print("n=%d: max/min of f_K/A_K^{n+1} = %.3f; g ranges over [%.3f, %.3f]" % (n, q.max() / q.min(), g.min(), g.max()))
print("    Monte Carlo check of (2.1) at phi=1.0:")
for n in (3, 5):
    p0 = 1.0
    th = np.zeros(n); th[0], th[-1] = np.sin(p0), np.cos(p0)
    X = rng.normal(size=(2_000_000, n)); X -= np.outer(X @ th, th); X /= np.linalg.norm(X, axis=1)[:, None]
    r = np.interp(np.abs(X[:, -1]), np.linspace(0, 1, 20001), rho_of(np.arccos(np.linspace(0, 1, 20001)))) ** (n - 1)
    print("    n=%d: quadrature %.6f, Monte Carlo %.6f +- %.6f" % (n, a_quad(p0, n)[0], r.mean(), r.std() / np.sqrt(len(r))))

print("--- 2. (3.1) and (4.2) for the same body with f := f_K")
for n in (3, 5):
    for p0 in (0.4, 1.1):
        s = (gl + 1) / 2 * p0
        lhs = (H(p0)[0] * np.sin(p0) + H(p0)[1] * np.cos(p0)) ** (n - 1)
        rhs = (n - 1) * (dens(s, n) * np.sin(s) ** (n - 2) * np.cos(s) * wl).sum() / 2 * p0
        R = H(np.pi / 2)[0]
        s = p0 + (gl + 1) / 2 * (np.pi / 2 - p0)
        hh, h1, _ = H(s)
        p = hh + h1 / np.tan(s)
        r2 = ((R - p) * np.sin(s) / np.cos(s) ** 2 * wl).sum() / 2 * (np.pi / 2 - p0)
        print("n=%d phi=%.1f: x^{n-1} %.10f vs %.10f;  (h-R)/cos %.10f vs %.10f" % (n, p0, lhs, rhs, (H(p0)[0] - R) / np.cos(p0), r2))

print("--- 3. Volume products: |L||L*| <= |K||K*| when S_K = rho_L^{n+1} sigma (Lutwak's inequality behind Theorem 3); 200 random bodies of revolution")
N = 4000
ph = (np.arange(N) + .5) * np.pi / 2 / N
d = np.pi / 2 / N
for n in (3, 5):
    worst = 9
    for _ in range(200):
        J = rng.integers(1, 6); k = 2 * np.arange(1, J + 1)
        while True:
            c = rng.normal(size=J) * 10 ** rng.uniform(-1.5, 0) / (1 + np.arange(1, J + 1) ** 2)
            h = 1 + np.cos(np.outer(ph, k)) @ c; h1 = -np.sin(np.outer(ph, k)) @ (k * c); h2 = -np.cos(np.outer(ph, k)) @ (k * k * c)
            if (h + h2).min() > .01 and h.min() > .1: break
        be = ph + np.arctan(h1 / h); ro = np.hypot(h, h1)
        rL = np.interp(ph, be, ro)
        W = np.sin(ph) ** (n - 2) * d
        prodL = (rL ** n * W).sum() * (h ** -n * W).sum()
        f = rL ** (n + 1)
        X = ((n - 1) * np.cumsum(f * np.sin(ph) ** (n - 2) * np.cos(ph)) * d) ** (1 / (n - 1))
        Xm = (((n - 1) * (np.cumsum(f * np.sin(ph) ** (n - 2) * np.cos(ph)) - .5 * f * np.sin(ph) ** (n - 2) * np.cos(ph)) * d)) ** (1 / (n - 1))
        rad = f * (np.sin(ph) / Xm) ** (n - 2)
        Z = (np.cumsum((rad * np.sin(ph))[::-1]) * d)[::-1] - .5 * rad * np.sin(ph) * d
        hK = Xm * np.sin(ph) + Z * np.cos(ph)
        volK = (hK * f * W).sum()                      # n|K| up to the same constant as n|L| = int rho^n
        prodK = volK * (hK ** -n * W).sum()
        worst = min(worst, prodK / prodL)
    print("n=%d: min over bodies of |K||K*|/(|L||L*|) = %.8f (claim >= 1)" % (n, worst))

print("--- 4. O(p)xO(q): (7.1), (7.2) and the operator N on the body h = 1+%.2f cos 4phi" % EPS)
for pq in ((2, 2), (2, 3), (3, 2), (3, 3), (1, 3), (4, 1)):
    p_, q_ = pq; n = p_ + q_
    hK = lambda v: (lambda a, b: np.hypot(a, b) * H(np.arctan2(a, b))[0])(np.linalg.norm(v[:p_]), np.linalg.norm(v[p_:]))
    p0 = 0.7
    th = np.zeros(n); th[0], th[p_] = np.sin(p0), np.cos(p0)
    # Hessian of h_K at theta by central differences, determinant on theta^perp
    e = 1e-3; I = np.eye(n)
    D2 = np.array([[(hK(th + e * I[i] + e * I[j]) - hK(th + e * I[i] - e * I[j]) - hK(th - e * I[i] + e * I[j]) + hK(th - e * I[i] - e * I[j])) / 4 / e ** 2 for j in range(n)] for i in range(n)])
    fnum = np.linalg.det(D2 + np.outer(th, th))
    h, h1, h2 = H(p0)
    f72 = (h + h2) * (h + h1 / np.tan(p0)) ** (p_ - 1) * (h - h1 * np.tan(p0)) ** (q_ - 1)
    # N[H] at |u| = tan(phi)
    u0 = np.zeros(p_); u0[0] = np.tan(p0); eta = np.zeros(q_); eta[0] = 1
    HH = lambda w: hK(np.concatenate([w, eta]))
    Ip = np.eye(p_)
    D2H = np.array([[(HH(u0 + e * Ip[i] + e * Ip[j]) - HH(u0 + e * Ip[i] - e * Ip[j]) - HH(u0 - e * Ip[i] + e * Ip[j]) + HH(u0 - e * Ip[i] - e * Ip[j])) / 4 / e ** 2 for j in range(p_)] for i in range(p_)])
    gr = np.array([(HH(u0 + e * Ip[i]) - HH(u0 - e * Ip[i])) / 2 / e for i in range(p_)])
    NH = np.linalg.det(D2H) * (HH(u0) - u0 @ gr) ** (q_ - 1)
    # section: Monte Carlo directly in theta^perp, and (7.1) with the joint law of (s, omega)
    X = rng.normal(size=(1_000_000, n)); X -= np.outer(X @ th, th); X /= np.linalg.norm(X, axis=1)[:, None]
    tab = np.linspace(0, 1, 20001); Pt = rho_of(np.arccos(tab)) ** (n - 1)
    mc = np.interp(np.linalg.norm(X[:, p_:], axis=1), tab, Pt)
    Y = rng.normal(size=(1_000_000, n - 1)); Y /= np.linalg.norm(Y, axis=1)[:, None]
    s = Y[:, 0]; r1 = np.linalg.norm(Y[:, 1:p_], axis=1); r2 = np.linalg.norm(Y[:, p_:], axis=1)      # omega = (omega_1,omega_2) in R^{p-1}xR^{q-1}
    t = np.sqrt(s ** 2 * np.sin(p0) ** 2 + r2 ** 2)
    m2 = np.interp(t, tab, Pt)
    print("(p,q)=%s: f numerically %.6f, (7.2) %.6f; N[H] %.6f, f cos^{n+1} %.6f; section MC %.5f, (7.1) %.5f (+-%.5f)" % (pq, fnum, f72, NH, f72 * np.cos(p0) ** (n + 1), mc.mean(), m2.mean(), mc.std() / 1e3))

print("--- 5. (8.5) and (8.3) for the projection body of the body h = 1+%.2f cos 4phi" % EPS)
M = 40000
psi = (np.arange(M) + .5) * np.pi / M                     # v = cos(psi) e_phi + sin(psi) eta


def shadow(p0, n):
    """volume of Q|theta^perp (times 1/|S^{n-3}|), via support function H_phi(psi) = h(alpha), cos alpha = |cos psi| sin phi"""
    def G(ps):
        return H(np.arccos(np.clip(np.abs(np.cos(ps)) * np.sin(p0), 0, 1)))[0]
    e = 1e-3
    h0, hp, hm = G(psi), G(psi + e), G(psi - e)
    d1, d2 = (hp - hm) / 2 / e, (hp - 2 * h0 + hm) / e ** 2
    ds = (h0 + d2) * (h0 * np.sin(psi) + d1 * np.cos(psi)) ** (n - 3) * np.pi / M        # surface area measure of the shadow
    return h0, ds


for n in (3, 4, 6):
    for p0 in (0.5, 1.2):
        V = lambda f: (lambda t: (t[0] * t[1]).sum() / (n - 1))(shadow(f, n))
        e = 1e-3
        lhs = (V(p0 + e) - V(p0 - e)) / 2 / e / np.sin(p0) / np.cos(p0)
        h0, ds = shadow(p0, n)
        al = np.arccos(np.clip(np.abs(np.cos(psi)) * np.sin(p0), 0, 1))
        zt = H(al)[1] / (np.sin(al) * np.cos(al))
        rhs = -(np.cos(psi) ** 2 * zt * ds).sum()
        print("n=%d phi=%.1f: zeta of Pi Q by differentiation %.7f, by (8.5) %.7f" % (n, p0, lhs, rhs))
