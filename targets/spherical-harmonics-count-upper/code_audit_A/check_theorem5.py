"""Audit of Theorem 5 (evidence only).
(1) E |f(w)|^2 = P_n(cosh 2t) mean f^2 for w = cosh t q + i sinh t e, by quadrature over SO(3) (exact for polynomials);
(2) m(t) - m(0) against the real zeros on random great circles; (5.2);
(3) inequality (5.1) with the length measured on a mesh, for random, zonal, separable, sectoral harmonics;
(4) kappa for zonal harmonics (limit 1/2 log(pi/4) + 1/2 + 1/2 log 2 ... computed), Theta(K)/j1 for K = 1/2, log 2, and its size."""
import numpy as np
from scipy.special import eval_legendre, jn_zeros, ive
from scipy.optimize import minimize_scalar
import check_components as cc
rng = np.random.default_rng(4)
j1 = jn_zeros(0, 1)[0]


def harmonic(c, d):
    """f as a polynomial on C^3: sum_m Q_m(z, r2) (c_m Re + d_m Im)((x+iy)^m), with r2 = x.x; value at complex vectors"""
    n = len(c) - 1
    def f(X):
        x, y, z = X[..., 0], X[..., 1], X[..., 2]
        r2 = x * x + y * y + z * z
        out = 0
        zp, zm = x + 1j * y, x - 1j * y
        for m in range(n + 1):
            # homogeneous P_n^m / rho^m : stable recursion as in check_components
            pmm = np.sqrt(1 / (4 * np.pi)) * np.prod([np.sqrt((2 * k + 1) / (2 * k)) for k in range(1, m + 1)])
            a, b = 0 * z, pmm + 0 * z
            for l in range(m + 1, n + 1):
                A = np.sqrt((4 * l * l - 1) / (l * l - m * m)); B = np.sqrt(((l - 1) ** 2 - m * m) / (4 * (l - 1) ** 2 - 1))
                a, b = b, A * (z * b - B * r2 * a)
            re, im = (zp ** m + zm ** m) / 2, (zp ** m - zm ** m) / 2j
            out = out + b * (c[m] * re + (d[m] * im if m else 0))
        return out
    return f


def frames(k):
    g = rng.normal(size=(k, 3, 3)); q = g[:, 0] / np.linalg.norm(g[:, 0], axis=1)[:, None]
    e = g[:, 1] - np.sum(g[:, 1] * q, 1)[:, None] * q; e /= np.linalg.norm(e, axis=1)[:, None]
    return q, e


for n in (3, 7, 12):
    c, d = rng.normal(size=n + 1), rng.normal(size=n + 1); f = harmonic(c, d)
    # exact quadrature on SO(3): Euler angles, uniform in alpha, gamma, Gauss in cos beta (degree 2n)
    al = np.arange(2 * n + 2) * 2 * np.pi / (2 * n + 2); x, wx = np.polynomial.legendre.leggauss(n + 1)
    Aa, Bb, Gg = np.meshgrid(al, np.arccos(x), al, indexing='ij'); W = np.broadcast_to(wx[None, :, None] / 2 / len(al) ** 2, Aa.shape)
    q = np.stack([np.cos(Aa) * np.sin(Bb), np.sin(Aa) * np.sin(Bb), np.cos(Bb)], -1)
    e1 = np.stack([np.cos(Aa) * np.cos(Bb), np.sin(Aa) * np.cos(Bb), -np.sin(Bb)], -1); e2 = np.stack([-np.sin(Aa), np.cos(Aa), 0 * Aa], -1)
    e = np.cos(Gg)[..., None] * e1 + np.sin(Gg)[..., None] * e2
    ms = np.sum(W * np.abs(f(q + 0j)) ** 2)
    for t in (0.1, 0.4):
        lhs = np.sum(W * np.abs(f(np.cosh(t) * q + 1j * np.sinh(t) * e)) ** 2)
        print(f'(1) n={n} t={t}: E|f(w)|^2 / (P_n(cosh 2t) mean f^2) = {lhs / (eval_legendre(n, np.cosh(2 * t)) * ms):.12f}')

s = np.arange(4096) * 2 * np.pi / 4096
for n in (6, 13):
    c, d = rng.normal(size=n + 1), rng.normal(size=n + 1); f = harmonic(c, d); q, e = frames(300)
    T = lambda z: f(np.cos(z)[None, :, None] * q[:, None] + np.sin(z)[None, :, None] * e[:, None])
    T0 = T(s + 0j).real; nz = np.sum(T0 * np.roll(T0, -1, 1) < 0, axis=1)
    m0 = np.mean(np.log(np.abs(T0)), 1)
    for t in (0.05, 0.2, 0.6):
        mt = np.mean(np.log(np.abs(T(s + 1j * t))), 1)
        print(f'(2) n={n} t={t}: min over circles of m(t)-m(0)-(t/2)#zeros = {np.min(mt - m0 - t / 2 * nz):.4f} (>= 0 up to quadrature)')

A = np.ones(len(cc.V)); tri = cc.F
v0, v1, v2 = cc.V[tri[:, 0]], cc.V[tri[:, 1]], cc.V[tri[:, 2]]
ar = np.linalg.norm(np.cross(v1 - v0, v2 - v0), axis=1) / 2; w = np.zeros(len(cc.V))
for k in range(3): np.add.at(w, tri[:, k], ar / 3)
w /= w.sum()
print('(3) n, kind: kappa, length/(2 pi n), min over t of (5.1)/(2 pi n), N / n^2')
for n in (8, 16, 24):
    P = cc.basis(n)
    fs = {'random': sum(P[m] * (rng.normal() * np.cos(m * cc.ph) + (rng.normal() * np.sin(m * cc.ph) if m else 0)) for m in range(n + 1)), 'zonal': P[0], 'separable m=n/2': P[n // 2] * np.cos(n // 2 * cc.ph), 'sectoral': P[n] * np.cos(n * cc.ph)}
    for k, f in fs.items():
        kap = 0.5 * np.log(np.sum(w * f ** 2)) - np.sum(w * np.log(np.abs(f) + 1e-300)); N, L = cc.nodal(f)
        g = lambda t: (0.5 * np.log(eval_legendre(n, np.cosh(2 * t))) + kap) / t / n
        b = minimize_scalar(lambda u: g(np.exp(u)), bounds=(-6, 2.5), method='bounded').fun
        print(f'    {n:3d} {k:16s} {kap:7.3f}  {L.sum() / (2 * np.pi * n):.4f}  {b:.4f}  {N / n ** 2:.3f}   {"ok" if L.sum() / (2 * np.pi * n) <= b + 1e-3 else "VIOLATION"}')
x = np.cos((np.arange(400000) + 0.5) * np.pi / 400000)
for n in (50, 200):
    z = np.linspace(-1, 1, 400001)[:-1] + 1 / 400000; p = eval_legendre(n, z)
    print(f'(4) zonal n={n}: kappa = {0.5 * np.log(np.mean(p ** 2)) - np.mean(np.log(np.abs(p) + 1e-300)):.4f}; predicted limit {0.5 * np.log(np.pi / 4) + 0.5 + 0.5 * np.log(2):.4f} - log(2)/2 + ... = {0.5 * np.log(np.pi / 4) + np.log(2) - 0.5 * (1 - np.log(2)):.4f}')
Th = lambda K: minimize_scalar(lambda u: (np.log(ive(0, u)) + u + 2 * K) / u, bounds=(0.05, 400), method='bounded')
for K in (0.5, np.log(2), 0.6352, 1, 2):
    r = Th(K); print(f'(4) K={K:.4f}: Theta(K) = {r.fun:.5f}, Theta(K)/j1 = {r.fun / j1:.5f}, minimiser 2 tau = {r.x:.2f}')
