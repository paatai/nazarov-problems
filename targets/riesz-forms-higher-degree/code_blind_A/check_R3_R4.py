# Curated by Paata Ivanisvili
# Evidence only.
# R4: J(p_s) = int_{R^d} p_s(0,e,z) V_3(0,e,z)^{-(d-s)} dz = 0 for all 1 < s < d; and J(|p_s|) for comparison.
# R3: the reduction of the pairing in R^{d_0} x R^N to one-dimensional integrals, tested with Phi = (PQR)^{-delta_0/3} (no positivity needed for this).
import numpy as np
from math import gamma, pi, log
from scipy.integrate import quad, dblquad
print('Curated by Paata Ivanisvili')
def ps(s, r, u, big=False):  # x=0, y=e, |z|=r (or 1/r if big), angle u at x; K(v)=v|v|^{-s-1}; formulas without cancellation
    c = np.cos(u); h = 2 * np.sin(u / 2) ** 2                       # h = 1-c
    L = np.log1p(np.where(r < 0.5, r * r - 2 * r * c, 0))          # used only for r < 1/2
    if big:                    # |z| = 1/r, r < 1/2
        E = np.exp(-(s + 1) / 2 * L)
        return -c * r ** s * np.expm1(-(s + 1) / 2 * L) + r ** (s + 1) * E + r ** (2 * s) * (1 - c * r) * E
    small = r < 0.5
    E = np.exp(-(s + 1) / 2 * L)
    A = -c * r ** (-s) * np.expm1(-(s + 1) / 2 * L) + r ** (1 - s) * E + (1 - r * c) * E
    D2 = (1 - r) ** 2 + 2 * r * h
    B = c * r ** (-s) + D2 ** (-(s + 1) / 2) * (-(1 - r) * np.expm1(-s * np.log(r)) + h * (r + r ** (-s)))
    return np.where(small, A, B)
def J(d, s, f):
    # dz = r^{d-1} sin^{d-2}(u) dr du * |S^{d-2}|; V_3 = r sin u;  substitutions near the singular points by a graded product Gauss rule
    x, w = np.polynomial.legendre.leggauss(60)
    def graded(a, b, side):  # points in (a,b), geometrically graded to the marked ends
        q = 0.35; K = 26; L = b - a; cuts = [q ** k for k in range(K)] + [0.0]
        P, W = [], []
        for k in range(K):
            lo, hi = cuts[k + 1], cuts[k]
            t = lo + (hi - lo) * (x + 1) / 2; ww = w * (hi - lo) / 2
            P.append(t); W.append(ww)
        t = np.concatenate(P); ww = np.concatenate(W)
        return (a + L * t if side == 'a' else b - L * t), L * ww
    tot = 0.0
    # r in (0,1/2),(1/2,1),(1,2) and the inversion of (2,inf); u in (0,pi/2),(pi/2,pi)
    for (ra, rb, rs) in [(0, .5, 'a'), (.5, 1, 'b'), (1, 2, 'a')]:
        R, WR = graded(ra, rb, rs)
        for (ua, ub, us) in [(0, pi / 2, 'a'), (pi / 2, pi, 'b')]:
            U, WU = graded(ua, ub, us); rr, uu = np.meshgrid(R, U, indexing='ij')
            tot += np.einsum('i,j,ij', WR, WU, f(s, rr, uu) * (rr * np.sin(uu)) ** (-(d - s)) * rr ** (d - 1) * np.sin(uu) ** (d - 2))
    R, WR = graded(0, .5, 'a')                            # r = 1/R
    for (ua, ub, us) in [(0, pi / 2, 'a'), (pi / 2, pi, 'b')]:
        U, WU = graded(ua, ub, us); rr, uu = np.meshgrid(R, U, indexing='ij'); r = 1 / rr
        tot += np.einsum('i,j,ij', WR, WU, f(s, rr, uu, True) * (r * np.sin(uu)) ** (-(d - s)) * r ** (d - 1) * np.sin(uu) ** (d - 2) / rr ** 2)
    return tot
K = lambda v, s: v * np.linalg.norm(v) ** (-s - 1)
def direct(s, r, u):
    x = np.zeros(2); y = np.array([1., 0]); z = r * np.array([np.cos(u), np.sin(u)])
    return K(x - y, s) @ K(x - z, s) + K(y - x, s) @ K(y - z, s) + K(z - x, s) @ K(z - y, s)
rg = np.random.default_rng(0); err = 0
for _ in range(300):
    s, r, u = rg.uniform(1.1, 6), rg.uniform(.05, 2), rg.uniform(.05, 3.1); v = direct(s, r, u)
    err = max(err, abs(ps(s, r, u) - v) / (1 + abs(v)))
    if r < .5: v = direct(s, 1 / r, u); err = max(err, abs(ps(s, r, u, True) - v) / (1 + abs(v)))
print('largest error of the formula for p_s at random points: %.1e' % err)
print('R4:  d    s      J(p_s)        J(|p_s|)')
for d, s in [(2, 1.5), (3, 1.4), (3, 2.0), (3, 2.7), (5, 1.8), (5, 3.5), (8, 6.3)]:
    print('    %2d  %.1f   %11.3e   %9.4f' % (d, s, J(d, s, ps), J(d, s, lambda s, r, u, big=False: abs(ps(s, r, u, big)))))
# R3
rng = np.random.default_rng(1)
def pairing_mc(d0, s0, N, p, eps, R, n):
    # E = int int (y.z)|Y|^{-s-1}|Z|^{-s-1} 1{eps<|Y|,|Z|<R} Phi(0,y,z) V_3(0,v,w)^{-(N-p)} dY dZ, sampling Y,Z in the shell, log-uniform in |Y|
    s = s0 + p; d = d0 + N; de0 = d0 - s0
    def shell(n):
        g = rng.normal(size=(n, d)); g /= np.linalg.norm(g, axis=1)[:, None]; rad = eps * (R / eps) ** rng.random(n)
        return g * rad[:, None], rad
    Y, ry = shell(n); Z, rz = shell(n)
    y, v, z, w = Y[:, :d0], Y[:, d0:], Z[:, :d0], Z[:, d0:]
    P = (y ** 2).sum(1); Q = (z ** 2).sum(1); S = ((y - z) ** 2).sum(1)
    V2 = (v ** 2).sum(1) * (w ** 2).sum(1) - (v * w).sum(1) ** 2
    area = 2 * pi ** (d / 2) / gamma(d / 2)
    f = (y * z).sum(1) * ry ** (-s - 1) * rz ** (-s - 1) * (P * Q * S) ** (-de0 / 3) * V2 ** (-(N - p) / 2) * (area * log(R / eps)) ** 2 * ry ** d * rz ** d
    m = f.reshape(20, -1).mean(1); return m.mean(), m.std() / 20 ** .5
def pairing_formula(d0, s0, N, p, eps, R):
    s = s0 + p; de0 = d0 - s0
    A = lambda k: 2 * pi ** (k / 2) / gamma(k / 2)
    CNp = A(N) * A(N - 1) * quad(lambda u: np.sin(u) ** (p - 2), 0, pi)[0]     # |S^{N-1}| int (1-c^2)^{-(N-p)/2} over S^{N-1}
    tg = np.concatenate([-np.geomspace(1e-7, 30, 400)[::-1], np.geomspace(1e-7, 30, 400)])
    k1 = lambda t: A(d0 - 1) * quad(lambda u: np.cos(u) * np.sin(u) ** (d0 - 2) * (2 * np.cosh(t) - 2 * np.cos(u)) ** (-de0 / 3), 0, pi, limit=400, points=[min(abs(t), 3)])[0]
    kv = np.array([k1(t) for t in tg])
    M = lambda lam: quad(lambda x: (1 + x * x) ** (-(s + 1) / 2) * x ** (p - 1), 0, np.sqrt(lam * lam - 1))[0] if lam > 1 else 0.0
    a = np.linspace(log(eps) - 6, log(R), 1601); h = a[1] - a[0]
    g = np.array([M(R * np.exp(-x)) - M(eps * np.exp(-x)) for x in a])
    corr = np.array([np.trapezoid(g * np.interp(a - t, a, g, left=0, right=0), a) for t in tg])
    return CNp * A(d0) * np.trapezoid(kv * corr, tg)
print('R3: pairing in R^{d0+N}, Monte Carlo (standard error) against C_{N,p}|S| int int g(a) g(b) k_1(a-b)')
for d0, s0, N, p in [(3, 1.5, 3, 2.0), (3, 1.5, 3, 2.4), (4, 2.5, 2, 2.0)]:
    m, e = pairing_mc(d0, s0, N, p, 0.5, 2.0, 4000000)
    print('    d0=%d s0=%.1f N=%d p=%.1f   %.3f (%.3f)   %.3f' % (d0, s0, N, p, m, e, pairing_formula(d0, s0, N, p, 0.5, 2.0)))
