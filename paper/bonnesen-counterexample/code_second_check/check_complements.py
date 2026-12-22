# Curated by Paata Ivanisvili
"""Tests of the printed formulas of Section 9 (complements).  Evidence only, no proof depends on them.
A  symbolic: (9.1) at second order; the step from (9.12) and (9.14) to the differential equation for w; (9.9) -> (9.10)
B  numerical: (9.13) for central and maximal sections, d = 3, 5, 7, against volumes from Lemma 2.3
C  numerical: Theorem 3, d = 4 and 5, k = 2 and 3: maximum over all translations against the body in R^(k+1)"""
import itertools
import mpmath as mp
import numpy as np
import sympy as sp
from scipy.optimize import minimize, minimize_scalar

# ------------------------------------------------------------------------------------------------ A
y, d = sp.symbols('y d')
a, b = sp.Function('a')(y), sp.Function('b')(y)
nat = lambda f: f - y * sp.diff(f, y)
w = sp.diff(a, y) * sp.diff(b, y)
E = (1 - y ** 2) * w / 2 - (d - 2) / 2 * a * b                                       # (9.14)
res = sp.expand(nat(E) + (d - 2) / 2 * nat(a) * nat(b) - ((1 + (d - 1) * y ** 2) * w - y * (1 - y ** 2) * sp.diff(w, y)) / 2)
print('A1 (9.12) with (9.14) is the equation for w:', sp.simplify(res) == 0)
W = y * (1 - y ** 2) ** (-d / 2)
print('A2 solution y(1-y^2)^(-d/2):', sp.simplify(sp.together(sp.expand_log(sp.simplify(sp.diff(sp.log(y) - d / 2 * sp.log(1 - y ** 2), y)) * y * (1 - y ** 2)) - (1 + (d - 1) * y ** 2))) == 0)

# (9.9), (9.10): expand the integral before (9.9) in lambda, mu, s for special exponents, with Y as variable
lam, mu, s, Y, t, rho, q, al, be = sp.symbols('lambda mu s Y t rho0 q0 alpha beta')
eps = sp.symbols('epsilon')
for i, j in ((1, 1), (1, 2), (2, 3)):
    xi = lambda z: (2 * i + 1) * al * lam * z ** (2 * i) + (2 * j + 1) * be * mu * z ** (2 * j)
    eta = lambda z: i * al * lam * z ** (2 * i + 1) + j * be * mu * z ** (2 * j + 1)
    th = lambda z: al * lam * z ** (2 * i + 1) + be * mu * z ** (2 * j + 1)
    v = (Y + s) / q
    sub = {lam: eps * lam, mu: eps * mu}
    # t as a function of w = Z_0/q_0 = v up to order 2 in (lambda, mu), by iteration
    T = v
    for _ in range(3):
        T = v - xi(T).subs(sub, simultaneous=True) / q
        T = sp.expand(sp.series(sp.expand(T), eps, 0, 3).removeO())
    lhs = -rho * q * T ** 2 - 4 * rho * eta(T).subs(sub, simultaneous=True) + Y ** 2
    rhs = -rho / q * (s + Y) ** 2 + Y ** 2 + 2 * rho * th(v).subs(sub, simultaneous=True) - rho / q * xi(v).subs(sub, simultaneous=True) ** 2
    diff = sp.expand(lhs - rhs)
    print('A3 (9.9), i=%d j=%d:' % (i, j), all(sp.simplify(diff.coeff(eps, n)) == 0 for n in range(3)))

# ------------------------------------------------------------------------------------------------ B
mp.mp.dps = 40


class P:                                                      # polynomials in y with mp coefficients
    def __init__(self, c): self.c = [mp.mpf(z) for z in c]
    def __call__(self, z): return mp.polyval(self.c[::-1], z)
    def __add__(self, o):
        n = max(len(self.c), len(o.c)); f = lambda c, k: c[k] if k < len(c) else mp.mpf(0)
        return P([f(self.c, k) + f(o.c, k) for k in range(n)])
    def __mul__(self, o):
        if not isinstance(o, P): return P([z * mp.mpf(o) for z in self.c])
        r = [mp.mpf(0)] * (len(self.c) + len(o.c) - 1)
        for i, u in enumerate(self.c):
            for j, z in enumerate(o.c): r[i + j] += u * z
        return P(r)
    def D(self): return P([k * z for k, z in enumerate(self.c)][1:] or [0])
    def nat(self): return P([(1 - k) * z for k, z in enumerate(self.c)])


Yp, one = P([0, 1]), P([1])


def S(H, x, tau, d):                                          # Lemma 2.3
    m = mp.mpf(d - 2) / 2; kap = mp.pi ** m / mp.gamma(m + 1)
    p = H.nat(); X = Yp * H + (one + Yp * Yp * (-1)) * H.D(); q = X.D()
    N = lambda z: x * (1 - z * z) * p(z) ** 2 - (1 - x) * (tau - X(z)) ** 2
    dN = lambda z: (N(z + mp.mpf(10) ** -14) - N(z - mp.mpf(10) ** -14)) / (2 * mp.mpf(10) ** -14)
    r = []
    for z in (-mp.sqrt(x), mp.sqrt(x)):
        for _ in range(40):
            st = N(z) / dN(z); z -= st
            if abs(st) < mp.mpf(10) ** -34: break
        r.append(z)
    c, h = (r[1] + r[0]) / 2, (r[1] - r[0]) / 2
    f = lambda th: (N(c + h * mp.sin(th)) / mp.cos(th) ** 2) ** m * q(c + h * mp.sin(th)) * h * mp.cos(th) ** (2 * m + 1)
    return kap * x ** (mp.mpf(1 - d) / 2) * mp.quad(f, [-mp.pi / 2, 0, mp.pi / 2])


def Smax(H, x, d):
    s0, h = mp.mpf(0), mp.mpf(10) ** -7
    for _ in range(4):
        u, v, z = S(H, x, s0 - h, d), S(H, x, s0, d), S(H, x, s0 + h, d)
        s0 -= h * (z - u) / (2 * (z - 2 * v + u))
    return S(H, x, s0, d)


A_, B_ = P([0, '0.31', 0, '-1.2', 0, '0.5']), P([0, '-0.2', 0, '0.9', 0, 0, 0, '0.4'])   # no factor in (9.16) vanishes at the points tested
for d_ in (3, 5, 7):
    m = mp.mpf(d_ - 2) / 2; kap = mp.pi ** m / mp.gamma(m + 1)
    F = A_.nat() * B_.nat() * (-mp.mpf(d_ - 2) / 2)
    Es = P([z / (1 - k) if k != 1 else 0 for k, z in enumerate(F.c)])                 # Lemma 9.1(i)
    for x in (mp.mpf('0.35'), mp.mpf('0.8')):
        vals = []
        for e in (mp.mpf('0.004'), mp.mpf('0.002')):
            H1 = one + Es * e ** 2 + (A_ + B_) * (e / 2); H2 = one + (B_ + A_ * (-1)) * (e / 2)
            vals.append(((S(H1, x, 0, d_) - S(H2, x, 0, d_)) / e ** 2, (Smax(H1, x, d_) - Smax(H2, x, d_)) / e ** 2))
        num = [(4 * vals[1][k] - vals[0][k]) / 3 for k in (0, 1)]
        mu0 = 2 * mp.pi ** m / mp.gamma(m)                                            # |S^(d-3)|
        g = lambda z: Es(z) + m * A_(z) * B_(z) - (1 - z * z) * A_.D()(z) * B_.D()(z) / 2
        IA = mu0 * mp.quad(lambda th: g(mp.sqrt(x) * mp.sin(th)) * mp.cos(th) ** (2 * m - 1), [-mp.pi / 2, 0, mp.pi / 2])
        L = lambda f: 2 * m * kap * x ** (mp.mpf(3 - d_) / 2) * (1 - x) * mp.quad(
            lambda th: f.D()(mp.sqrt(x) * mp.sin(th)) * (mp.sqrt(x) * mp.cos(th)) ** (2 * m - 1), [-mp.pi / 2, 0, mp.pi / 2])
        S2 = -kap * x ** (mp.mpf(1 - d_) / 2) * mp.beta(mp.mpf(1) / 2, m + 1) * (m + mp.mpf(1) / 2) * x ** (m - mp.mpf(1) / 2) * 2 * x * (1 - x)
        IB = IA - L(A_) * L(B_) / (2 * S2)
        assert abs(L(A_)) > 1e-3 and abs(L(B_)) > 1e-3
        print('B  d=%d x=%s: central %s / %s, maximal %s / %s (volumes / formula)' %
              (d_, mp.nstr(x, 3), *[mp.nstr(mp.re(z), 11) for z in (num[0], IA, num[1], IB)]))

# ------------------------------------------------------------------------------------------------ C
rng = np.random.default_rng(5)
R2 = lambda T: (1 - T * T) * (1 + 0.35 * T)                   # squared radius of the parallels; the meridian is concave
Rr = lambda T: np.sqrt(np.maximum(R2(T), 0))
grid = np.linspace(-1, 1, 4001)[1:-1]
assert np.all(np.diff(Rr(grid), 2) < 0)


def section(Q, e, xi, nodes):
    """volume of K cap (V + xi); Q: orthonormal basis of V (columns); polar coordinates about a point of the section"""
    k = Q.shape[1]
    dirs, wt = nodes
    U = Q @ dirs                                              # directions in V
    ue, xe = e @ U, e @ xi
    f = lambda r: (np.abs(xe + r * ue) <= 1) & (np.sum(xi * xi) + 2 * r * (xi @ U) + r * r - (xe + r * ue) ** 2 <= R2(xe + r * ue))
    lo, hi = np.zeros(U.shape[1]), np.full(U.shape[1], 3.0)
    if not f(lo).all(): return 0.0
    for _ in range(46):
        mid = (lo + hi) / 2; g = f(mid); lo = np.where(g, mid, lo); hi = np.where(g, hi, mid)
    return float(np.sum(wt * lo ** k) / k)


ph = np.arange(400) * 2 * np.pi / 400
circle = (np.array([np.cos(ph), np.sin(ph)]), np.full(400, 2 * np.pi / 400))
gx, gw = np.polynomial.legendre.leggauss(40)
ph3 = np.arange(80) * 2 * np.pi / 80
sph = (np.array([[np.sqrt(1 - z * z) * np.cos(p), np.sqrt(1 - z * z) * np.sin(p), z] for z in gx for p in ph3]).T,
       np.array([wz * 2 * np.pi / 80 for wz in gw for _ in ph3]))
worst = 0
for dd, k in ((4, 2), (5, 2), (5, 3)):
    nodes = circle if k == 2 else sph
    for trial in range(4):
        e = np.zeros(dd); e[0] = 1
        G = rng.normal(size=(dd, dd))
        if trial == 1: G[:, 0] = e                            # e in V
        if trial == 2: G[0, :k] = 0                           # e orthogonal to V
        Qf = np.linalg.qr(G)[0]; V, Vp = Qf[:, :k], Qf[:, k:]
        best = 0
        for start in range(3):
            z0 = 0.15 * rng.normal(size=dd - k)
            r = minimize(lambda z: -section(V, e, Vp @ z, nodes), z0, method='Nelder-Mead', options=dict(xatol=1e-7, fatol=1e-11, maxiter=900))
            best = max(best, -r.fun)
        # the body K' in R^(k+1): u = unit normal of V in W = V + R e
        c = np.linalg.norm(e @ V)                             # length of the projection of e to V; <u, e'> = sqrt(1-c^2)
        n = k + 1; e1 = np.zeros(n); e1[0] = 1
        u = np.zeros(n); u[0] = np.sqrt(max(0, 1 - c * c)); u[1] = c
        B = np.linalg.svd(u.reshape(1, -1))[2][1:].T
        one_d = minimize_scalar(lambda h: -section(B, e1, u * h, nodes), bounds=(-0.6, 0.6), method='bounded', options=dict(xatol=1e-9))
        worst = max(worst, abs(best + one_d.fun) / best)
    print('C  d=%d k=%d: largest relative difference so far %.1e' % (dd, k, worst))
