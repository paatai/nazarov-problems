#!/usr/bin/env python3
"""Paper audit 1, version 3 (N029): independent checks of the constants and of Section 6.

Written from the statements of main.tex only. Run: python3 audit1_v3_checks.py
  1. kappa_n: recursion, closed forms for n=1,2,3, the bounds (1.3), and n(2 kappa_n - 1) -> 1/2.
  2. gamma_n(lambda): the two formulas of (1.2)/Theorem 6.4, lambda/(1+lambda) < gamma < 1, gamma_n(1) = kappa_n,
     gamma_n(lambda) <= lambda n/(n-1), monotonicity in lambda and n; the endpoint p = 1+lambda.
  3. p = 2: sqrt(2 kappa_n) - 1 >= 1/(5(n+1)); Remark 6.8 thresholds; Remark 2.3 indicator formula; Remark 6.12.
  4. Lemma 6.3 (ray lemma): random 1-Lipschitz profiles and a local minimisation; minimum ratio to gamma_n(lambda).
  5. Proposition 6.9 by brute force in Cartesian coordinates (delta computed from the geometry, not from a formula):
     the admissible centres form exactly the cube |c-y|_inf <= d/2 (fix F1a), and rho(y) = kappa_n.
  6. Equality case of Theorem 6.4 for lambda < 1: U = y + r int K, cube and Euclidean disc, n = 2.
"""
import numpy as np
from mpmath import mp, mpf, log, sqrt, quad
from scipy.optimize import minimize

mp.dps = 40


def kappa(n):
    I = log(2)                      # I_m = int_0^1 u^m/(1+u) du, I_m = 1/m - I_{m-1}; kappa_n = n I_{n-1}
    for m in range(1, n):
        I = mpf(1) / m - I
    return n * I


def gamma1(n, lam):
    lam = mpf(lam)
    return quad(lambda u: lam * n * u**(n - 1) / (lam + u), [0, 0.5, 0.9, 0.99, 1])


def gamma2(n, lam):
    lam = mpf(lam)
    return n * lam**n * quad(lambda t: t**(n - 1) * (1 + lam - t)**(-n), [0, 0.5, 0.9, 0.99, 1])


print("== 1. kappa_n ==")
K = {n: kappa(n) for n in range(1, 5001)}
print("closed forms: kappa_1 - log2 = %.1e, kappa_2 - (2-2log2) = %.1e, kappa_3 - (3log2-3/2) = %.1e"
      % (K[1] - log(2), K[2] - (2 - 2 * log(2)), K[3] - (3 * log(2) - mpf(3) / 2)))
for n in (1, 2, 5, 40):
    q = quad(lambda u: n * u**(n - 1) / (1 + u), [0, 0.5, 0.9, 1])
    q2 = mpf(1) / 2 + quad(lambda u: u**n / (1 + u)**2, [0, 0.5, 0.9, 1])
    print("  n=%d  recursion %.15f  integral %.15f  1/2+int u^n/(1+u)^2 %.15f" % (n, K[n], q, q2))
lo_bad = [n for n in K if not (mpf(1) / 2 + mpf(1) / (4 * (n + 1)) <= K[n])]
up_bad = [n for n in K if not (K[n] <= mpf(1) / 2 + mpf(1) / (2 * (n + 1)))]
print("(1.3) for 1<=n<=5000: lower-bound violations %d, upper-bound violations %d" % (len(lo_bad), len(up_bad)))
print("1/kappa_2 = %.10f, 1/kappa_3 = %.10f, n(2kappa_n-1) at n=5000: %.8f"
      % (1 / K[2], 1 / K[3], 5000 * (2 * K[5000] - 1)))

print("\n== 2. gamma_n(lambda) ==")
worst = 0
rows = []
for n in (1, 2, 3, 5, 10, 50, 200):
    for lam in (0.01, 0.1, 0.25, 0.5, 0.9, 1.0):
        g1, g2 = gamma1(n, lam), gamma2(n, lam)
        worst = max(worst, abs(g1 - g2))
        ok = (mpf(lam) / (1 + lam) < g1 < 1) and (n == 1 or g1 <= mpf(lam) * n / (n - 1))
        rows.append((n, lam, g1, ok))
print("max |formula 1 - formula 2| = %.1e;  lambda/(1+lambda) < gamma < 1 and gamma <= lambda n/(n-1): %s"
      % (worst, all(r[3] for r in rows)))
print("gamma_n(1) - kappa_n at n=1,2,7: %.1e %.1e %.1e" % tuple(gamma1(n, 1) - K[n] for n in (1, 2, 7)))
print("gamma_2(1/2) = %.12f, 1 - (log 3)/2 = %.12f" % (gamma1(2, 0.5), 1 - log(3) / 2))
mono_l = all(gamma1(3, a) < gamma1(3, b) for a, b in [(0.1, 0.2), (0.2, 0.5), (0.5, 0.8), (0.8, 1.0)])
mono_n = all(gamma1(a, 0.5) > gamma1(b, 0.5) for a, b in [(1, 2), (2, 3), (3, 10), (10, 100)])
print("increasing in lambda (n=3): %s; decreasing in n (lambda=1/2): %s" % (mono_l, mono_n))
print("endpoint p = 1+lambda: the bound gamma_n(lambda) p/(p-1) = gamma_n(lambda)(1+lambda)/lambda tends to 1:")
for lam in (1.0, 0.5):
    print("  lambda=%.1f: " % lam + ", ".join("n=%d: %.6f" % (n, gamma1(n, lam) * (1 + lam) / lam)
                                             for n in (1, 10, 100, 1000, 10000)))

print("\n== 3. p = 2, Remark 6.8, Remark 2.3, Remark 6.12 ==")
bad = [n for n in K if not (sqrt(2 * K[n]) - 1 >= mpf(1) / (5 * (n + 1)))]
print("sqrt(2kappa_n)-1 >= 1/(5(n+1)) for n<=5000: violations %d; (n+1)(sqrt(2kappa_n)-1) at n=5000: %.6f"
      % (len(bad), 5001 * (sqrt(2 * K[5000]) - 1)))
print("2kappa_3 - 1 = %.6f (> 1/8);  2kappa_n-1 >= 1/(2(n+1)) > 2^-n for 4<=n<=300: %s"
      % (2 * K[3] - 1, all(2 * K[n] - 1 >= mpf(1) / (2 * (n + 1)) > mpf(2)**(-n) for n in range(4, 301))))
for n in (2, 3, 10):
    print("  threshold (1-2^-n)/(1-kappa_n), n=%d: %.4f" % (n, (1 - mpf(2)**(-n)) / (1 - K[n])))
errs = []
for p in (1.2, 1.5, 2.0, 3.0, 7.0):
    for g in (0.05, 0.3, mpf(1) / 2, 0.9):
        g = mpf(g)
        lhs = quad(lambda t: p * t**(p - 1) * max(1, g / t), [0, g, 1])
        errs.append(abs(lhs - (1 + g**p / (p - 1))))
print("Remark 2.3: max |int_0^1 p t^(p-1) max(1, gamma/t) dt - (1 + gamma^p/(p-1))| = %.1e" % max(errs))
print("Remark 6.12: 2^n * int_0^(1/2) n m^(n-1)/(1-m)^n dm - kappa_n for n=1..6: "
      + " ".join("%.0e" % (quad(lambda m: n * m**(n - 1) / (1 - m)**n, [0, 0.5]) - K[n]) for n in range(1, 7)))
h = 1 / 2000.0
x = (np.arange(1000) + 0.5) * h            # [0, a/2] with a = 1, n = 2
X, Y = np.meshgrid(x, x)
print("Remark 6.12, n=2, a=1, Cartesian grid: corner coverage %.6f vs kappa_2/4 = %.6f"
      % ((h * h / (2 * (1 - np.maximum(X, Y)))**2).sum(), K[2] / 4))

print("\n== 4. Lemma 6.3: inf over 1-Lipschitz g of int_A n lam^n s^(n-1) g^-n ds  (A = {lam s <= g}) ==")
xg, wg = np.polynomial.legendre.leggauss(48)


def ray_integral(g0, slopes, hstep, n, lam):
    S, G = [0.0], [g0]
    for b in list(slopes) + [-1.0] * 10**6:
        s, v = S[-1], G[-1]
        if v <= 0 and b <= 0:
            break
        v1 = v + b * hstep
        if v1 < 0:
            S += [s + v / (-b), s + hstep]
            G += [0.0, 0.0]
            if b == -1.0:
                break
        else:
            S.append(s + hstep)
            G.append(v1)
    tot = 0.0
    for a, bnd, ga, gb in zip(S[:-1], S[1:], G[:-1], G[1:]):
        if bnd <= a:
            continue
        sl = (gb - ga) / (bnd - a)
        lo, hi = a, bnd                     # A on this piece: (lam - sl) s <= ga - sl a
        c0, c1 = lam - sl, ga - sl * a
        if abs(c0) < 1e-15:
            if c1 < 0:
                continue
        elif c0 > 0:
            hi = min(hi, c1 / c0)
        else:
            lo = max(lo, c1 / c0)
        lo = max(lo, 0.0)
        if hi <= lo:
            continue
        s = 0.5 * (hi - lo) * xg + 0.5 * (hi + lo)
        gs = ga + sl * (s - a)
        tot += 0.5 * (hi - lo) * np.sum(wg * n * lam**n * s**(n - 1) / gs**n)
    return tot


rng = np.random.default_rng(20261210)
for (n, lam) in [(1, 1.0), (2, 1.0), (3, 1.0), (10, 1.0), (2, 0.5), (3, 0.25), (5, 0.1)]:
    gam = float(gamma1(n, lam))
    rnd = []
    for _ in range(300):
        k = rng.integers(1, 15)
        sl = rng.uniform(-1, 1, k)
        if rng.random() < 0.3:
            sl = np.sign(sl)
        rnd.append(ray_integral(1.0, sl, rng.uniform(0.02, 0.4), n, lam) / gam)
    best = np.inf
    for _ in range(4):
        z0 = rng.normal(0, 1, 12)
        f = lambda z: ray_integral(1.0, np.tanh(z), 1.0 / 12, n, lam) / gam
        r = minimize(f, z0, method="Powell", options={"maxfev": 4000, "xtol": 1e-6, "ftol": 1e-12})
        best = min(best, r.fun)
    ext = ray_integral(1.0, [-1.0] * 40, 1.0 / 40, n, lam) / gam
    print("  n=%2d lam=%.2f  300 random profiles: min ratio - 1 = %.1e;  Powell (4 starts, local): min ratio %.6f;"
          "  g=g(0)-s: ratio - 1 = %.1e" % (n, lam, min(rnd) - 1, best, ext - 1))

print("\n== 5. Proposition 6.9 by brute force (delta from the geometry) ==")


def config(n, r, m):
    L = 2 * m + 1
    holes = []
    for i in range(n):
        for sgn in (1, -1):
            lo = np.full(n, float(m))
            lo[i] = m + sgn * r
            holes.append((lo, lo + 1))
    return L, holes, np.full(n, m + 0.5), r - 0.5


def delta(P, L, holes):
    d = np.minimum(P, L - P).min(axis=1)
    for lo, hi in holes:
        dh = np.maximum(np.maximum(lo - P, P - hi), 0).max(axis=1)
        d = np.minimum(d, dh)
    return d


def grid(lo, hi, N, n):
    ax = [lo[i] + (np.arange(N) + 0.5) * (hi[i] - lo[i]) / N for i in range(n)]
    return np.stack([a.ravel() for a in np.meshgrid(*ax, indexing="ij")], axis=1), np.prod(hi - lo) / N**n


for (n, r, m, Nc, Nw) in [(2, 1, 1, 601, 2000), (2, 2, 2, 1001, 2000), (2, 3, 5, 1101, 2000),
                          (3, 1, 1, 121, 160), (3, 2, 3, 141, 160)]:
    L, holes, y, d = config(n, r, m)
    P, _ = grid(np.zeros(n), np.full(n, float(L)), Nc, n)
    dl = delta(P, L, holes)
    dist = np.abs(P - y).max(axis=1)
    adm = (dist <= dl) & (dl > 0)
    inside = dist <= d / 2
    mism = int(np.sum(adm != inside))
    Pw, cell = grid(y - d / 2, y + d / 2, Nw, n)
    dw = delta(Pw, L, holes)
    ok_w = bool(np.all(np.abs(Pw - y).max(axis=1) <= dw))
    dev = np.abs(dw - (d - np.abs(Pw - y).max(axis=1))).max()
    rho = cell * np.sum((2 * dw)**(-n))
    print("  n=%d (r,m)=(%d,%d): admissible set vs cube of radius d/2 on a %d^%d grid of [0,L]^n: mismatches %d;"
          " in the cube all admissible: %s, max|delta(c)-(d-|c-y|)| = %.0e; midpoint rho(y) = %.8f, kappa_n = %.8f"
          % (n, r, m, Nc, n, mism, ok_w, dev, rho, K[n]))

print("  Theorem 6.4 inequality at other points, n=2, (r,m)=(2,2), grid 2000^2 of [0,5]^2:")
L, holes, y0, d = config(2, 2, 2)
P, cell = grid(np.zeros(2), np.full(2, float(L)), 2000, 2)
dl = delta(P, L, holes)
for yy in ([2.5, 2.5], [1.3, 3.7], [3.02, 1.98], [0.4, 0.4], [2.5, 1.1], [1.05, 2.5]):
    yy = np.array(yy)
    dist = np.abs(P - yy).max(axis=1)
    adm = (dist <= dl) & (dl > 0)
    rho = cell * np.sum((2 * dl[adm])**(-2.0))
    print("    y=(%.2f,%.2f): rho/kappa_2 = %.5f" % (yy[0], yy[1], rho / K[2]))

print("\n== 6. Equality case U = y + r int K for lambda < 1 (n = 2) ==")
N = 3000
x = -1 + (np.arange(N) + 0.5) * (2.0 / N)
X, Y = np.meshgrid(x, x)
for lam in (0.5, 0.25):
    dl = 1 - np.maximum(np.abs(X), np.abs(Y))
    R = dl / lam
    adm = np.maximum(np.abs(X), np.abs(Y)) <= R
    rc = np.sum((2 * R[adm])**(-2.0)) * (2.0 / N)**2
    rad = np.hypot(X, Y)
    inD = rad < 1
    dE = 1 - rad
    RE = dE / lam
    admE = inD & (rad <= RE)
    re = np.sum(1 / (np.pi * RE[admE]**2)) * (2.0 / N)**2
    print("  lambda=%.2f: gamma_2 = %.8f; square, centre: %.8f; Euclidean disc, centre: %.8f"
          % (lam, gamma1(2, lam), rc, re))
