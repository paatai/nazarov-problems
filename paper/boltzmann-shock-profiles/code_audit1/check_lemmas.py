# Curated by Paata Ivanisvili
"""Independent numerical checks of single steps of the paper (evidence only; no proof uses them).
(1) Lemma 2.1 (ii)-(v) by quadrature over sigma;  (2) Lemma 2.2: ratio left/right for many s, S, tau;
(3) Lemma 9.2: ratio left/right;  (4) (10.7) for gamma in {0, 1/2, 1}: ratio with C = 1 stays bounded as alpha -> 0, tau -> 0 and oo;
(5) Step 1 of Proposition 9.5: the second display for random z, z_*, b, q;  (6) (10.11): 0.85, convexity;
(7) jump conditions, H_oo > 0, T_+/T_-, threshold 1.938;  (8) Lemma 3.1: for fixed Z the integrals of phi(w)psi(w') and psi(w)phi(w') with respect to W_Z agree (Monte Carlo, 5 values of Z).
"""
import numpy as np
from math import factorial
rng = np.random.default_rng(5)
nm = 200; mu, wm = np.polynomial.legendre.leggauss(nm); wm = wm / 2
ph = (np.arange(160) + .5) * 2 * np.pi / 160


def sig():
    M, P = np.meshgrid(mu, ph, indexing='ij'); s = np.sqrt(1 - M ** 2)
    return np.stack([M, s * np.cos(P), s * np.sin(P)], -1), np.repeat(wm[:, None], len(ph), 1) / len(ph)


S2, W2 = sig()
bad = 0
for _ in range(400):
    v, vs = rng.normal(size=(2, 3)) * 10 ** rng.uniform(-1, 1, (2, 1))
    g = np.linalg.norm(v - vs); r = g / 2; V = (v + vs) / 2; S = v @ v + vs @ vs
    a = V + r * S2; b = V - r * S2; na = np.linalg.norm(a, axis=-1); nb = np.linalg.norm(b, axis=-1)
    E = lambda f: (W2 * f).sum()
    bad += E(abs(a[..., 0]) + abs(b[..., 0])) < r * (1 - 1e-3)
    d = r * rng.uniform(.05, 1)
    bad += E(abs(a[..., 0]) < d) > d / r + .02; bad += E(np.hypot(a[..., 1], a[..., 2]) < d) > d / r + .02; bad += E(na < d) > 4 * d * d / r ** 2 + .02
    for s in (2, 3, 4.5, 8):
        bad += E(na ** s + nb ** s) > 4 / (s + 2) * S ** (s / 2) * (1 + 1e-6)
print('(1) violations of Lemma 2.1 (ii)-(v) in 400 random pairs:', bad)


def K(t): return (1 + np.maximum(np.log(1 / t), 0)) * np.exp(-t / 4)
worst = 0
for s in (2, 2.5, 4, 10, 40):
    for tau in np.logspace(-6, 2.2, 60):
        t = np.logspace(-12, 0, 6000); w0 = np.clip(2 * s * t / tau, t, 1)     # maximum of w^s e^{-tau w/(2t)} on [t, 1]
        f = np.exp(s * np.log(w0) - tau * w0 / (2 * t))
        worst = max(worst, 2 * np.trapezoid(f, np.log(t)) / K(tau))
print('(2) Lemma 2.2, sup of left/(S^{s/2} K(tau)) for s in [2,40], tau in [1e-6,160]: %.3f' % worst)

worst = 0
for m_over_r in (0, .3, .9, 1, 1.1, 2, 5, 50):
    for tau in np.logspace(-5, 2, 40):
        for Vp in (0, .5, 1, 3):
            th = np.linspace(1e-6, np.pi - 1e-6, 20001); t = m_over_r + np.cos(th); rt = np.sin(th)
            vp = np.sqrt(np.maximum(Vp ** 2 + rt[:, None] ** 2 + 2 * Vp * rt[:, None] * np.cos(ph[None, ::4]), 0))
            at = np.maximum(abs(t), 1e-12)
            f = (np.exp(-tau * np.sqrt(t[:, None] ** 2 + vp ** 2) / (2 * at[:, None])).mean(1)) / at
            worst = max(worst, np.trapezoid(f * np.sin(th), th) / ((1 + tau ** -.5) * np.exp(-tau / 4)))
print('(3) Lemma 9.2, sup of left/K_0(tau) over a grid: %.3f' % worst)

from scipy.special import exp1
worst = 0
for gam in (0, .5, 1):
    for _ in range(3000):
        al = 10 ** rng.uniform(-4, -1.21); m = rng.integers(0, 6); tau = 10 ** rng.uniform(-4, 1.3); h = 4 * al       # l = 0
        S = 4.0 ** (2 * m) * rng.uniform(1, 16); e1 = S * rng.uniform(0, 1); e2 = S - e1
        x1 = np.sqrt(e1) * rng.uniform(-1, 1); x2 = np.sqrt(e2) * rng.uniform(-1, 1); p1 = np.sqrt(e1 - x1 ** 2); p2 = np.sqrt(e2 - x2 ** 2)
        f = np.pi * np.logspace(-9, 0, 1500)
        g = np.sqrt((x1 - x2) ** 2 + p1 ** 2 + p2 ** 2 - 2 * p1 * p2 * np.cos(f)); mid = (x1 + x2) / 2
        A = tau * 4 * h                                                          # A t = 4 h tau
        lo = np.maximum(mid - g / 2, -2 * h); hi = np.minimum(mid + g / 2, 2 * h)
        F = lambda z: np.where(z > 0, exp1(np.maximum(A / (2 * np.maximum(abs(z), 1e-300)), 1e-300)), 0) # int_0^z e^{-A/2t}/t dt
        I = np.where(hi > lo, np.where(lo >= 0, F(hi) - F(np.maximum(lo, 0)), np.where(hi <= 0, F(-lo) - F(-hi), F(hi) + F(-lo))), 0)
        k = g ** gam * I / g
        mean = np.trapezoid(k, f) / np.pi
        rhs = 4.0 ** (-m * (1 - gam)) * exp1(tau) * (1 + abs(np.log(tau)) + np.log(4.0 ** m / al))
        worst = max(worst, mean / rhs)
print('(4) (10.7) for uniform sigma, sup of mean/(right side with C = 1), 9000 samples: %.3f' % worst)

bad = 0
for _ in range(20000):
    q = int(rng.integers(2, 25)); b = 10 ** rng.uniform(-3, .5); z, zs = rng.exponential(size=2) * 10 ** rng.uniform(-1, 1, 2)
    p = np.arange(1, q + 1); fac = np.array([float(factorial(i)) for i in p])
    e = lambda t: ((b * t) ** p / fac).sum(); eh = lambda t: ((b * t) ** p / fac)[1:].sum()
    left = (2 / (p[1:] + 1) * (b * (z + zs)) ** p[1:] / fac[1:]).sum() - eh(z) - eh(zs)
    bad += left > (-(eh(z) + eh(zs)) / 3 + 2 / 3 * e(z) * e(zs)) * 1 + 1e-9 * (1 + e(z) * e(zs))
print('(5) Proposition 9.5, Step 1: violations in 20000 samples:', bad)
x = np.linspace(0, 1, 100001); fn = ((1 + x) / 2) ** 1.25 + ((1 - x) / 2) ** 1.25
print('(6) (10.11): value at 0 = %.4f < 0.85; max of f - (1 - 0.15(1-x)) = %.1e' % (fn[0], (fn - 1 + .15 * (1 - x)).max()))
ok = True
for M in np.linspace(1.001, 60, 4000):
    T = 1.0; u = M * np.sqrt(5 / 3); a = u + T / u; up = 1.25 * a - u; Tp = up * (a - up)
    G = lambda y: -np.log(y) - 1.5 * np.log(y * (a - y))
    ok &= up > 0 and Tp > 0 and G(u) - G(up) > 0 and abs(Tp / T - (5 * M * M - 1) * (M * M + 3) / (16 * M * M)) < 1e-9 * Tp and a * a <= 64 / 25 * u * u + 1e-12 and up ** 2 + 3 * Tp <= 3 * a * a and u * u + 3 <= 3 * a * a
print('(7) jump conditions, H_oo > 0, T_+/T_-, bounds by a: %s; threshold %.5f' % (ok, np.sqrt((9 + 4 * np.sqrt(6)) / 5)))

dev = []
for _ in range(5):
    Z = np.array([rng.normal() * 1.5, rng.uniform(3, 9)]); N = 3000000
    w = np.stack([rng.uniform(-2, 2, N) * np.sqrt(Z[1]), rng.uniform(-1, 1, N) * Z[1]], -1)
    a, b = (Z + w) / 2, (Z - w) / 2; pa, pb = a[:, 1] - a[:, 0] ** 2, b[:, 1] - b[:, 0] ** 2
    k = (pa >= 0) & (pb >= 0); a, b, pa, pb, w = a[k], b[k], np.sqrt(pa[k]), np.sqrt(pb[k]), w[k]; m = len(w)
    f = rng.uniform(0, 2 * np.pi, m); v = np.stack([a[:, 0], pa, 0 * pa], -1); vs = np.stack([b[:, 0], pb * np.cos(f), pb * np.sin(f)], -1)
    s = rng.normal(size=(m, 3)); s /= np.linalg.norm(s, axis=1)[:, None]; g = np.linalg.norm(v - vs, axis=1); V = (v + vs) / 2
    x, y = V + g[:, None] / 2 * s, V - g[:, None] / 2 * s
    w1 = np.stack([x[:, 0] - y[:, 0], (x ** 2).sum(1) - (y ** 2).sum(1)], -1)
    phi = lambda u: np.exp(-u[:, 0] ** 2 - .1 * (u[:, 1] - 1) ** 2); psi = lambda u: np.cos(u[:, 0] - .3 * u[:, 1]) + .5 * u[:, 1]
    d = g * (phi(w) * psi(w1) - psi(w) * phi(w1)); dev.append(abs(d.mean()) / (d.std() / np.sqrt(m)))
print('(8) Lemma 3.1, difference of the two integrals in standard deviations for 5 values of Z:', ' '.join('%.1f' % t for t in dev))
