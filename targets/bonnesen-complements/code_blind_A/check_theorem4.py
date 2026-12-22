# Curated by Paata Ivanisvili
"""Checks for Theorems 1 and 4.

(1) Symbolic: with E = -(d-2)/2 ab + (1-y^2)/2 a'b' (condition A) one has
    E - yE' + (d-2)/2 (a-ya')(b-yb') = ((1+(d-1)y^2) w - y(1-y^2) w')/2,  w = a'b'.
(2) Numerical second derivatives of A_K(u) and M_K(u) at the ball, H = 1 + l E + s a + t b:
    d_l A = d_l M = int E,   d_s d_t A = int ((d-2) ab - (1-y^2) a'b'),
    d_s d_t (M-A) = La Lb / ((d-1) kappa_{d-1}),   Lg(u) = <u,e> int g'(<theta,e>) dtheta
    (integrals over the unit sphere of u^perp).
(3) The even part of (H-yH')^{d-1}: second order coefficient (d-1)(d-2)/2 * (a-ya')(b-yb').
(4) Theorem 1: a body of revolution in R^4, k = 2: M_2 and P_2 of random planes against the
    3-dimensional body with the same H.
"""
import numpy as np
import sympy as sp
from scipy.optimize import minimize
from scipy.special import gamma

y, D = sp.symbols("y d")
a, b = sp.Function("a")(y), sp.Function("b")(y)
da, db = a.diff(y), b.diff(y); w = da * db
E = -(D - 2) / 2 * a * b + (1 - y ** 2) / 2 * w
lhs = E - y * E.diff(y) + (D - 2) / 2 * (a - y * da) * (b - y * db)
rhs = ((1 + (D - 1) * y ** 2) * w - y * (1 - y ** 2) * w.diff(y)) / 2
print("(1) identity:", sp.simplify(lhs - rhs) == 0)
C = sp.symbols("C")
sol = C * y * (1 - y ** 2) ** (-D / 2)
print("    solution C y (1-y^2)^(-d/2):", sp.simplify(y * (1 - y ** 2) * sp.simplify(sol.diff(y) / sol) - (1 + (D - 1) * y ** 2)) == 0)

X, WX = np.polynomial.legendre.leggauss(40)
sphere = lambda n: 2 * np.pi ** (n / 2) / gamma(n / 2)       # area of S^{n-1}
kappa = lambda n: np.pi ** (n / 2) / gamma(n / 2 + 1)


class Body:
    def __init__(self, c):                                   # H = polynomial with coefficients c
        self.p = np.poly1d(c[::-1]); self.q = self.p.deriv()

    def rho(self, sinpsi):                                   # radial function, argument <v,e>
        psi = np.arcsin(np.clip(sinpsi, -1, 1)); phi = psi.copy()
        for _ in range(80):
            H, Hp = self.p(np.sin(phi)), self.q(np.sin(phi)) * np.cos(phi)
            new = psi - np.arctan2(Hp, H); change = np.abs(new - phi).max(); phi = new
            if change < 1e-15:
                break
        H, Hp = self.p(np.sin(phi)), self.q(np.sin(phi)) * np.cos(phi)
        return np.sqrt(H * H + Hp * Hp)

    def section(self, d, x, t):                              # vol_{d-1}(K cap {<.,u> = t}), <u,e> = x
        chi = np.pi / 2 * (X + 1); wt = np.pi / 2 * WX; r = np.sqrt(1 - x * x)
        R = np.ones_like(chi)
        for _ in range(80):
            n = np.sqrt(t * t + R * R)
            new = np.sqrt(self.rho((t * x + R * r * np.cos(chi)) / n) ** 2 - t * t)
            change = np.abs(new - R).max(); R = new
            if change < 1e-15:
                break
        return sphere(d - 2) * np.dot(wt, R ** (d - 1) * np.sin(chi) ** (d - 3)) / (d - 1)

    def A(self, d, x):
        return self.section(d, x, 0.0)

    def M(self, d, x):
        t = 0.0; h = 1e-3
        for _ in range(4):
            f0, f1, f2 = self.section(d, x, t - h), self.section(d, x, t), self.section(d, x, t + h)
            t -= h * (f2 - f0) / 2 / (f2 - 2 * f1 + f0)
        return self.section(d, x, t)


pa = np.array([0, .7, 0, -1.1, 0, .6]); pb = np.array([0, -.3, 0, .8, 0, .5]); pE = np.array([.2, 0, -.5, 0, .4, 0])
one = np.array([1., 0, 0, 0, 0, 0])
A_, B_, E_ = (np.poly1d(p[::-1]) for p in (pa, pb, pE))
print("(2) largest absolute errors of the formulas (central differences, step 2e-3)")
for d in (3, 4, 5, 6):
    err = np.zeros(4)
    for x in (0.0, 0.2, 0.5, 0.8, 0.95):
        chi = np.pi / 2 * (X + 1); wt = np.pi / 2 * WX * np.sin(chi) ** (d - 3) * sphere(d - 2)
        yy = np.sqrt(1 - x * x) * np.cos(chi); I = lambda f: np.dot(wt, f(yy))
        L = lambda f: x * I(f.deriv())
        h = 2e-3; S = lambda F, s, t, l: F(Body(one + s * pa + t * pb + l * pE))
        mixed = lambda F: (S(F, h, h, 0) - S(F, h, -h, 0) - S(F, -h, h, 0) + S(F, -h, -h, 0)) / (4 * h * h)
        dl = lambda F: (S(F, 0, 0, h) - S(F, 0, 0, -h)) / (2 * h)
        FA, FM = (lambda K: K.A(d, x)), (lambda K: K.M(d, x))
        e0 = I(E_); q = I(lambda v: (d - 2) * A_(v) * B_(v) - (1 - v * v) * A_.deriv()(v) * B_.deriv()(v))
        g = L(A_) * L(B_) / ((d - 1) * kappa(d - 1))
        err = np.maximum(err, np.abs([dl(FA) - e0, dl(FM) - e0, mixed(FA) - q, mixed(FM) - q - g]))
    print("    d=%d  d_l A: %.1e  d_l M: %.1e  d_s d_t A: %.1e  d_s d_t M: %.1e" % ((d,) + tuple(err)))
yy = np.linspace(-1, 1, 41); h = 1e-3
for d in (3, 5):
    def ev(s, t):
        p = np.poly1d((one + s * pa + t * pb)[::-1]); g = lambda v: (p(v) - v * p.deriv()(v)) ** (d - 1)
        return (g(yy) + g(-yy)) / 2
    m = (ev(h, h) - ev(h, -h) - ev(-h, h) + ev(-h, -h)) / (4 * h * h)
    c = (d - 1) * (d - 2) * (A_(yy) - yy * A_.deriv()(yy)) * (B_(yy) - yy * B_.deriv()(yy))
    print("(3) d=%d  error %.1e" % (d, np.abs(m - c).max()))

print("(4) k = 2 in R^4 against the body in R^3")
K = Body(np.array([1, 0, .1, .12, -.03, .02])); rng = np.random.default_rng(7); e = np.array([0, 0, 0, 1.])
worst = 0
for trial in range(6):
    Q = np.linalg.qr(rng.normal(size=(4, 4)))[0]
    if trial == 0:                                           # special positions: e in E, e orthogonal to E
        Q = np.eye(4)[:, [3, 0, 1, 2]]
    if trial == 1:
        Q = np.eye(4)[:, [0, 1, 2, 3]]
    B, N = Q[:, :2], Q[:, 2:]
    ang = 2 * np.pi * np.arange(128) / 128; dirs = B @ np.array([np.cos(ang), np.sin(ang)])

    def area(z):
        c = N @ z; R = np.ones(128)
        for _ in range(80):
            v = c[:, None] + R * dirs; n = np.linalg.norm(v, axis=0); rr = K.rho(v[3] / n)
            new = np.maximum(-(c @ dirs) + np.sqrt(np.maximum((c @ dirs) ** 2 - c @ c + rr ** 2, 0)), 1e-9)
            change = np.abs(new - R).max(); R = new
            if change < 1e-13:
                break
        return np.mean(R ** 2) * np.pi
    best = -minimize(lambda z: -area(z), np.array([.05, -.04]), method="Nelder-Mead", options=dict(xatol=1e-8, fatol=1e-13)).fun
    cosE = np.linalg.norm(B.T @ e); x = np.sqrt(max(0, 1 - cosE ** 2))     # <u,e> = sin of the angle between e and E
    M3 = K.M(3, min(x, 1.0))
    supp = K.p(cosE * np.cos(ang)); ds = K.p.deriv()(cosE * np.cos(ang)) * (-cosE * np.sin(ang))
    P2 = np.mean(supp ** 2 - ds ** 2) * np.pi                 # area of the projection from its support function
    xi = np.array([x, 0, np.sqrt(1 - x * x)])                # projection of the 3-dim. body along xi=(..): same formula
    t1 = np.array([0, 1., 0]); t2 = np.cross(xi, t1); V = np.outer(np.cos(ang), t2) + np.outer(np.sin(ang), t1)
    zc = V[:, 0]; s3 = K.p(zc); d3 = K.p.deriv()(zc) * (-np.sin(ang) * t2[0])
    P3 = np.mean(s3 ** 2 - d3 ** 2) * np.pi
    worst = max(worst, abs(best - M3), abs(P2 - P3))
    print("    <u,e>=%.4f  M_2=%.8f  M(3-dim)=%.8f   P_2=%.8f  P(3-dim)=%.8f" % (x, best, M3, P2, P3))
print("    largest difference %.1e" % worst)
