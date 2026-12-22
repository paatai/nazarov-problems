# Curated by Paata Ivanisvili
"""Checks for AUDIT_paper_4.md (paper/sqg-gradient-growth, version 2).  Evidence only, nothing here is used in a proof.

Run:  OMP_NUM_THREADS=1 nice -n 10 python3 checks.py          (about 3 minutes of CPU time; needs numpy, sympy, mpmath)

A  constants and explicit formulas (symbolic or with 30 digits)
B  winding identity, Lemma 3.3, for random stream functions of the symmetry class (3.1)
C  crossing lemma, Lemma 3.4, for a time dependent flow of the symmetry class
D  identity (5.1) and formula (5.2)
E  two new ingredients of the optional theorem G_T = G_R
"""
import sys

import mpmath as mp
import numpy as np
import sympy as sp
from numpy.polynomial.legendre import leggauss

mp.mp.dps = 30


def ok(name, b):
    print(("  ok    " if b else "  FAIL  ") + name)


def part_a():
    print("A. constants and formulas")
    tail = 2 * mp.quadosc(lambda s: -mp.cos(s) / s**2, [100, mp.inf], omega=1) + 2 / mp.mpf(100)
    ok("int (1-cos s) s^-2 ds = pi", abs(2 * mp.quad(lambda s: (1 - mp.cos(s)) / s**2, [0, 1, 10, 100]) + tail - mp.pi) < 1e-15)
    a, d, r, R = sp.symbols("a delta r rho", positive=True)
    t, s, x1, x2, q = sp.symbols("t s x1 x2 q", real=True)
    ok("int (a^2+t^2)^(-3/2) dt = 2/a^2", sp.simplify(sp.integrate((a**2 + t**2)**sp.Rational(-3, 2), (t, -sp.oo, sp.oo)) - 2 / a**2) == 0)
    c1 = sp.integrate(r**2 * r**-3 * 2 * sp.pi * r, (r, 0, d)) / (4 * sp.pi)
    c2 = 2 * sp.integrate(r * r**-3 * 2 * sp.pi * r, (r, d, 1)) / (4 * sp.pi)
    c3 = 4 * sp.integrate(r**-3 * 2 * sp.pi * r, (r, 1, sp.oo)) / (4 * sp.pi)
    ok("(2.5): delta/2, log(1/delta), 2", sp.simplify(c1 - d / 2) == 0 and sp.simplify(c2 + sp.log(d)) == 0 and c3 == 2)
    ok("Lemma 3.2: 1-(6/pi)/20-1/10 >= 4/5, sqrt(4/5) >= 0.89", 1 - (6 / mp.pi) / 20 - 0.1 >= 0.8 and mp.sqrt(0.8) >= 0.89)
    ok("|B| = 8 pi rho-8 rho^2", sp.simplify(2 * sp.pi**2 - 2 * (sp.pi - 2 * R)**2 - (8 * sp.pi * R - 8 * R**2)) == 0)
    ok("Hoelder exponents 1/4+2/3+1/12 = 1", sp.Rational(1, 4) + sp.Rational(2, 3) + sp.Rational(1, 12) == 1)
    T = 12 * mp.pi**2
    ok("T/(4pi^2)-3/2 = T/(8pi^2) at T = 12 pi^2; mu(2/pi)T/(8pi^2) = mu T/(4pi^3)",
       abs(T / (4 * mp.pi**2) - 1.5 - T / (8 * mp.pi**2)) < 1e-20 and abs(2 / mp.pi / (8 * mp.pi**2) - 1 / (4 * mp.pi**3)) < 1e-25)
    ok("1/(T log T) <= 1/20 for T = 12 pi^2", 1 / (T * mp.log(T)) < 0.05)
    g = sp.log(4 * (sp.sin(x1 / 2)**2 * sp.cosh(x2 / 2)**2 + sp.cos(x1 / 2)**2 * sp.sinh(x2 / 2)**2)) / 2
    al = sp.atan2(sp.cos(x1 / 2) * sp.sinh(x2 / 2), sp.sin(x1 / 2) * sp.cosh(x2 / 2))
    pt = {x1: sp.Rational(7, 5), x2: sp.Rational(-3, 5)}
    ok("grad alpha = perp grad g", abs(sp.N((sp.diff(al, x1) + sp.diff(g, x2)).subs(pt), 25)) < 1e-20
       and abs(sp.N((sp.diff(al, x2) - sp.diff(g, x1)).subs(pt), 25)) < 1e-20)
    f, p = sp.sin(s) + sp.cos(2 * s) / 4, -sp.pi / 6
    h = (1 + q) * (1 - q)**3
    ok("Theorem 3(b): f'^2 = (1+q)(1-q)^3, maximum 27/16 at q = -1/2",
       sp.simplify(sp.diff(f, s)**2 - h.subs(q, sp.sin(s))) == 0 and sp.solve(sp.diff(h, q), q) == [-sp.Rational(1, 2), 1] and h.subs(q, -sp.Rational(1, 2)) == sp.Rational(27, 16))
    lam, phi = sp.sin(s) + sp.cos(2 * s) / 2, sp.sin(s) + sp.cos(2 * s) / 8
    ok("Theorem 3(b): (Lambda f)' = (4/3) f' and phi'' = 1/4 at -pi/6",
       sp.simplify(sp.diff(lam, s).subs(s, p) - sp.Rational(4, 3) * sp.diff(f, s).subs(s, p)) == 0 and sp.simplify(sp.diff(phi, s, 2).subs(s, p) - sp.Rational(1, 4)) == 0)


def class_y(rng, n):
    """random element of the class (3.1): dictionary k -> coefficient, k1 even"""
    d = {}
    for a, b in rng.integers(-2, 3, (n, 2)):
        k, c = (2 * int(a), int(b)), rng.normal() + 1j * rng.normal()
        ph = np.exp(1j * k[1] * np.pi)
        # f(x)+f(-x)-f(x1,pi-x2)-f(-x1,x2-pi) and complex conjugate
        for l, e in ((k, c), ((-k[0], -k[1]), c), ((k[0], -k[1]), -c * ph), ((-k[0], k[1]), -c * ph)):
            d[l] = d.get(l, 0) + e
            m = (-l[0], -l[1])
            d[m] = d.get(m, 0) + np.conj(e)
    return d


def part_b():
    print("B. winding identity: int_S u.grad(alpha) = -2 pi psi(O)")
    rng = np.random.default_rng(7)
    s, w = leggauss(60)
    s, w = (s + 1) / 2, w / 2
    P, Q = np.meshgrid(s, s, indexing="ij")
    W = np.outer(w, w)
    worst = sym = 0
    for _ in range(8):
        d = class_y(rng, 9)
        ev = lambda a, b: sum(c * np.exp(1j * (k[0] * a + k[1] * b)) for k, c in d.items())
        x = rng.uniform(-3, 3, (6, 2))
        v = ev(x[:, 0], x[:, 1])
        sym = max(sym, abs(v.imag).max(), abs(v - ev(-x[:, 0], -x[:, 1])).max(), abs(v - ev(x[:, 0] + np.pi, x[:, 1])).max(), abs(v + ev(x[:, 0], np.pi - x[:, 1])).max())
        tot = 0
        for e1 in (1, -1):
            for e2 in (1, -1):
                for A, B, J in ((P, P * Q, P), (P * Q, P, P)):        # Duffy coordinates in each quadrant of S
                    X, Y = e1 * np.pi * A, e2 * np.pi / 2 * B
                    p1 = sum(1j * k[0] * c * np.exp(1j * (k[0] * X + k[1] * Y)) for k, c in d.items()).real
                    p2 = sum(1j * k[1] * c * np.exp(1j * (k[0] * X + k[1] * Y)) for k, c in d.items()).real
                    ct = 0.5 / np.tan((X + 1j * Y) / 2)               # g_1 - i g_2
                    u1, u2, a1, a2 = -p2, p1, ct.imag, ct.real        # grad alpha = (-g_2, g_1)
                    tot += np.sum(W * J * (u1 * a1 + u2 * a2)) * np.pi**2 / 2
        worst = max(worst, abs(tot + 2 * np.pi * ev(0.0, 0.0).real))
    print("  8 random stream functions: defect of the symmetries %.0e, largest error %.0e" % (sym, worst))


def part_c():
    T, dt, rho = 60.0, 0.01, 0.05
    print("C. crossing lemma: psi = cos x2 + 0.15 cos t cos 2x1 cos x2 + 0.1 sin(0.7t) sin 2x1 sin 2x2, T = %.0f, rho = %.2f" % (T, rho))

    def u(x, y, t):
        a, b = 0.15 * np.cos(t), 0.1 * np.sin(0.7 * t)
        p2 = -np.sin(y) - a * np.cos(2 * x) * np.sin(y) + 2 * b * np.sin(2 * x) * np.cos(2 * y)
        p1 = -2 * a * np.sin(2 * x) * np.cos(y) + 2 * b * np.cos(2 * x) * np.sin(2 * y)
        return -p2, p1

    def flow(x, y, t0, t1):
        """end points and the change of alpha"""
        n = int(round(abs(t1 - t0) / dt))
        h, t, tot = (t1 - t0) / n, t0, np.zeros_like(x)
        al = np.angle(np.sin((x + 1j * y) / 2))
        for _ in range(n):
            k1 = u(x, y, t)
            k2 = u(x + h / 2 * k1[0], y + h / 2 * k1[1], t + h / 2)
            k3 = u(x + h / 2 * k2[0], y + h / 2 * k2[1], t + h / 2)
            k4 = u(x + h * k3[0], y + h * k3[1], t + h)
            x, y, t = x + h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]), y + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]), t + h
            an = np.angle(np.sin((x + 1j * y) / 2))
            tot, al = tot + (an - al + np.pi / 2) % np.pi - np.pi / 2, an
        return x, y, tot

    m = 120
    g1, g2 = np.meshgrid(np.linspace(rho, np.pi - rho, m), np.linspace(-np.pi / 2 + rho, np.pi / 2 - rho, m), indexing="ij")
    w = [flow(g1.ravel() + c, g2.ravel(), 0, T)[2].min() for c in (0, np.pi)]
    j = int(np.argmin(w))
    J = int(T / (2 * np.pi**2))
    print("  largest clockwise winding in N1, N2: %.2f, %.2f; needed for J = %d: T/(2 pi) = %.2f" % (-w[0], -w[1], J, T / (2 * np.pi)))
    eps = 1e-4
    y = np.concatenate([-np.linspace(np.pi / 2, eps, 20000), np.linspace(eps, np.pi / 2, 20000)])
    X, Y, back = flow(np.zeros_like(y), y, T, 0)
    b = np.pi / 2 + back                       # a-coordinate of the preimage of (y, pi/2) in the covering space
    inN = (abs(X % (2 * np.pi) - (np.pi / 2 + j * np.pi)) <= np.pi / 2 - rho) & (abs(Y) <= np.pi / 2 - rho)
    lab = np.round(b / np.pi).astype(int)
    print("  labels m >= 1 of points of L in Phi_T(N): %s" % " ".join(str(int(v)) for v in np.unique(lab[inN & (lab >= 1)])))
    bad = 0
    for half in (y < 0, y > 0):
        idx = np.where(half & inN)[0]
        for p, q in zip(idx[:-1], idx[1:]):
            if lab[p] != lab[q]:               # b must cross an odd multiple of pi/2, i.e. the preimage crosses L
                lev = np.pi * min(lab[p], lab[q]) + np.pi / 2
                bad += not ((b[p:q + 1] - lev).min() < 0 < (b[p:q + 1] - lev).max())
    print("  neighbouring points with different labels that are not separated by Phi_T(L): %d" % bad)


def part_d():
    print("D. (5.1) and (5.2)")
    rng = np.random.default_rng(3)
    K = np.array([(1, 0), (0, 1), (1, 1), (2, -1), (1, 2)], float)
    c, x0 = 0.3 * (rng.normal(size=5) + 1j * rng.normal(size=5)), np.array([0.7, -1.1])
    ph, nr = c * np.exp(1j * (K @ x0)), np.hypot(K[:, 0], K[:, 1])
    val = lambda m: 2 * np.real(np.sum(ph * m))
    g, lg = np.array([val(1j * K[:, i]) for i in (0, 1)]), np.array([val(1j * K[:, i] * nr) for i in (0, 1)])
    full = [(tuple(k), e) for k, e in zip(K, c)] + [(tuple(-k), np.conj(e)) for k, e in zip(K, c)]
    lg2, mean = 0, 0
    for k, e in full:
        for l, f in full:
            z = np.array(k) + np.array(l)
            v = -(k[0] * l[0] + k[1] * l[1]) * e * f
            lg2 += (np.hypot(*z) * v * np.exp(1j * (z @ x0))).real
            mean += v.real if not z.any() else 0
    th, tot = (np.arange(400) + .5) * 2 * np.pi / 400, 0
    edges = [0, .5, 1, 2, 4] + list(range(8, 401, 4))
    s, w = leggauss(24)
    for a, b in zip(edges[:-1], edges[1:]):
        r = (b - a) / 2 * s + (a + b) / 2
        A, B = np.meshgrid(r, th, indexing="ij")
        d = [sum(2 * np.real(1j * k[i] * p * np.exp(1j * A * (k[0] * np.cos(B) + k[1] * np.sin(B)))) for k, p in zip(K, ph)) - g[i] for i in (0, 1)]
        tot += np.sum((b - a) / 2 * w[:, None] * (d[0]**2 + d[1]**2) / A**2) * 2 * np.pi / 400
    tot += (g @ g + mean) * 2 * np.pi / 400
    print("  D from (5.1): %.5f, from its definition: %.5f" % (2 * (g @ lg) - lg2, tot / (2 * np.pi)))

    def cut(r):
        t = np.clip(r - 1, 1e-12, 1 - 1e-12)
        return np.where(r <= 1, 1.0, np.where(r >= 2, 0.0, np.exp(-1 / (1 - t)) / (np.exp(-1 / (1 - t)) + np.exp(-1 / t))))

    def tau(xi, R, i, j):
        th = (np.arange(600) + .5) * 2 * np.pi / 600
        e, pe, out = (np.cos(th), np.sin(th)), (-np.sin(th), np.cos(th)), 0
        s, w = leggauss(40)
        for a, b in ((0, R / 2), (R / 2, R), (R, 1.5 * R), (1.5 * R, 2 * R)):
            for r, v in zip((b - a) / 2 * s + (a + b) / 2, (b - a) / 2 * w):
                out += v / r * np.mean(pe[i] * (np.exp(1j * r * (xi[0] * e[0] + xi[1] * e[1])) - 1)) * cut(r / R) * 1j * xi[j]
        dp, h = [[0, -1], [1, 0]][i][j], 1e-6
        ed = [R, 1.25 * R, 1.5 * R, 1.75 * R, 2 * R] + list(np.arange(2 * R + 1, 60))
        for a, b in zip(ed[:-1], ed[1:]):
            for r, v in zip((b - a) / 2 * s + (a + b) / 2, (b - a) / 2 * w):
                ker = (1 - cut(r / R)) * (dp - 3 * pe[i] * e[j]) / r**3 - (cut(r / R + h) - cut(r / R - h)) / (2 * h * R) * e[j] * pe[i] / r**2
                out -= v * r * np.mean(ker * np.exp(1j * r * (xi[0] * e[0] + xi[1] * e[1])))
        return out
    worst = max(abs(tau(xi, R, i, j) + xi[j] * (-xi[1], xi[0])[i] / np.hypot(*xi)) for xi in ((1.0, 0.0), (0.6, -0.8), (1.3, 0.7)) for R in (0.5, 1.7) for i in (0, 1) for j in (0, 1))
    print("  (5.2) on exponentials: largest deviation from the symbol -xi_j xi_i^perp/|xi|: %.0e (integrals cut at |z| = 60)" % worst)


def part_e():
    print("E. optional theorem G_T = G_R")
    zeta = lambda s: np.where(s <= 1, 1.0, np.where(s >= 2, 0.0, 1 / (1 + np.exp(np.clip(1 / np.clip(2 - s, 1e-9, 1) - 1 / np.clip(s - 1, 1e-9, 1), -700, 700)))))
    s, w = leggauss(400)
    ph = (np.arange(4000) + .5) * 2 * np.pi / 4000
    for S in (10., 1e2, 1e3, 1e4):
        l, h = np.log(S), 1e-5
        rho = np.exp(l * (s + 3) / 2)
        dchi = (zeta(np.log(rho * (1 + h)) / l) - zeta(np.log(rho * (1 - h)) / l)) / (2 * h * rho)
        vel = lambda x: abs(np.sum(w * l / 2 * rho**2 * dchi * np.array([np.mean(np.cos(ph) / np.sqrt(x * x + q * q - 2 * x * q * np.cos(ph))) for q in rho])))
        print("  S = %6.0f: sup |u[chi_S](x)| S log S/|x| over |x| <= S/2: %.3f" % (S, max(vel(r) * S * l / r for r in (.01 * S, .1 * S, .3 * S, .5 * S))))

    def fields(L, h=0.1):
        N = int(round(L / h))
        x = (np.arange(N) - N // 2) * h
        X, Y = np.meshgrid(x, x, indexing="ij")
        r2 = ((X - .3)**2 + (Y + .2)**2) / 9
        f = np.where(r2 < 1, np.exp(1 - 1 / np.maximum(1 - r2, 1e-12)), 0.0) * (1 + 0.5 * X)
        k = 2 * np.pi * np.fft.fftfreq(N, h)
        K1, K2 = np.meshgrid(k, k, indexing="ij")
        A = np.hypot(K1, K2)
        inv, F = np.where(A > 0, 1 / np.where(A > 0, A, 1), 0), np.fft.fft2(np.fft.ifftshift(f))
        g = lambda q: np.fft.fftshift(np.fft.ifft2(q).real)
        return X, Y, g(A * F), g(-1j * K2 * inv * F), g(1j * K1 * inv * F)
    big = fields(204.8)
    n0 = big[0].shape[0]
    for L in (12.8, 25.6, 51.2):
        X, Y, a, b, c = fields(L)
        q = slice(n0 // 2 - len(X) // 2, n0 // 2 + len(X) // 2)
        d = np.hypot(b - big[3][q, q], c - big[4][q, q])[np.hypot(X, Y) < 4].max()
        e = np.sqrt(((a - big[2][q, q])**2).sum()) * 0.1
        print("  period L = %5.1f: |Lambda f_L-Lambda f| in L^2(Q_L) = %.1e (times L^2: %.1f), sup |u[f_L]-u[f]| near the support = %.1e" % (L, e, e * L * L, d))


if __name__ == "__main__":
    for part in (part_a, part_b, part_c, part_d, part_e):
        part()
        sys.stdout.flush()
