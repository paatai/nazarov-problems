#!/usr/bin/env python3
"""Paper audit 1: independent numerical checks of Sections 6-8 of main.tex.

Methods differ from ../code on purpose:
  * ball densities are slice integrals in x_1 (scipy quad), not incomplete beta functions;
  * R_t is found by bisection on the outer reach s = a + r with an inner maximisation over r,
    not by bisection on the centre for each radius;
  * slab ratios use the exact law of the first coordinate V and the same reach bisection.
Output: audit1_checks.txt (this directory).  Run: nice -n 10 python3 audit1_checks.py
"""
import json
import math
import os
import time

import mpmath as mp
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
from scipy.special import betainc

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    OUT.append(s)


# ---------------------------------------------------------------- balls: densities and R_t
def ball_density(a, r, n):
    """|B(a e_1, r) cap B(0,1)| / |B(0,r)| by slices in y = x_1."""
    a = abs(a)
    if a < 1e-13:
        a = 0.0
    if n == 1:
        return max(0.0, min(1.0, a + r) - max(-1.0, a - r)) / (2 * r)
    lo, hi = max(-1.0, a - r), min(1.0, a + r)
    if lo >= hi:
        return 0.0
    if a == 0.0:
        return 1.0 if r <= 1 else r ** (-n)
    e = (n - 1) / 2.0
    h0 = (a * a + 1 - r * r) / (2 * a)  # below h0 the slice of B(a e_1, r) is the smaller one
    f1 = lambda y: max(0.0, 1 - ((y - a) / r) ** 2) ** e
    f2 = lambda y: (max(0.0, 1 - y * y) / (r * r)) ** e
    tot = 0.0
    m = min(max(h0, lo), hi)
    if m > lo:
        pts = [a] if lo < a < m else None
        tot += quad(f1, lo, m, points=pts, limit=200, epsabs=0, epsrel=1e-11)[0]
    if hi > m:
        pts = [0.0] if m < 0.0 < hi else None
        tot += quad(f2, m, hi, points=pts, limit=200, epsabs=0, epsrel=1e-11)[0]
    c = math.exp(math.lgamma(n / 2 + 1) - math.lgamma((n + 1) / 2) - 0.5 * math.log(math.pi))
    return c * tot / r


def best_density_at_reach(s, n, K=120):
    """max over r in (0, s] of the density of B((s - r) e_1, r)."""
    rs = s * np.arange(1, K + 1) / K
    vals = [ball_density(s - r, r, n) for r in rs]
    k = int(np.argmax(vals))
    lo, hi = rs[max(k - 1, 0)] if k > 0 else 1e-9 * s, rs[min(k + 1, K - 1)]
    res = minimize_scalar(lambda r: -ball_density(s - r, r, n), bounds=(lo, hi), method="bounded",
                          options={"xatol": 1e-12 * s})
    return max(vals[k], -res.fun)


def ball_R(t, n, tol=1e-9):
    if n == 1:
        return 2 / t - 1
    lo, hi = 1.0, 1 + 2 * t ** (-1.0 / n)
    while hi - lo > tol:
        mid = 0.5 * (lo + hi)
        if best_density_at_reach(mid, n) > t:
            lo = mid
        else:
            hi = mid
    return lo


# ---------------------------------------------------------------- slabs
def V_cdf(v, n):
    v = np.clip(v, -1.0, 1.0)
    return 0.5 + 0.5 * np.sign(v) * betainc(0.5, (n + 1) / 2.0, v * v)


def slab_density(c, r, n):
    return V_cdf((0.5 - c) / r, n) - V_cdf((-0.5 - c) / r, n)


def slab_best_at_reach(s, n, K=400):
    rs = s * np.arange(1, K + 1) / K
    vals = slab_density(s - rs, rs, n)
    k = int(np.argmax(vals))
    lo = rs[k - 1] if k > 0 else 1e-9 * s
    hi = rs[min(k + 1, K - 1)]
    res = minimize_scalar(lambda r: -slab_density(s - r, r, n), bounds=(lo, hi), method="bounded",
                          options={"xatol": 1e-13 * s})
    return max(vals[k], -res.fun)


def slab_R(t, n, tol=1e-10):
    # a ball of radius r has slab density <= (omega_{n-1}/omega_n)/r, and its centre is within 1/2 + r of the slab
    cn = math.exp(math.lgamma(n / 2 + 1) - math.lgamma((n + 1) / 2) - 0.5 * math.log(math.pi))
    lo, hi = 0.5, 0.5 + 2.0 * cn / t + 2.0
    while hi - lo > tol * max(1.0, lo):
        mid = 0.5 * (lo + hi)
        if slab_best_at_reach(mid, n) > t:
            lo = mid
        else:
            hi = mid
    return lo


def slab_ratio(p, n, Lmax=60.0):
    """2 int_0^1 p t^{p-1} R_t dt, in L = -log t by composite Gauss-Legendre, with the tail
    int_{Lmax}^inf p e^{-pL} (A e^{L}) dL, A = t R_t at t = e^{-Lmax}."""
    xg, wg = np.polynomial.legendre.leggauss(24)
    edges = [0, 0.5, 2, 5, 10, 20, 35, Lmax]
    tot = 0.0
    for a, b in zip(edges[:-1], edges[1:]):
        for x, w in zip(xg, wg):
            L = 0.5 * (b - a) * x + 0.5 * (a + b)
            t = math.exp(-L)
            tot += 0.5 * (b - a) * w * p * math.exp(-p * L) * slab_R(t, n)
    A = math.exp(-Lmax) * slab_R(math.exp(-Lmax), n)
    tot += p * A * math.exp(-(p - 1) * Lmax) / (p - 1)
    return 2 * tot


def main():
    t0 = time.time()
    say("Paper audit 1, independent checks (audit1_checks.py)")
    say("=" * 78)

    # ---- Table 2: R_{1/2}, R_{1/10}
    say("\n[1] Table 2, radii R_t of {M 1_B > t} (slice integrals, bisection on the reach a+r)")
    table = {1: (3.000, 19.000), 5: (1.5724, 2.4954), 20: (1.4504, 1.7274), 80: (1.4231, 1.5387),
             320: (1.4164, 1.4702)}
    for n, (p_half, p_tenth) in table.items():
        r1, r2 = ball_R(0.5, n), ball_R(0.1, n)
        ok = abs(round(r1, 4) - p_half) < 1.5e-4 and abs(round(r2, 4) - p_tenth) < 1.5e-4
        say(f"  n={n:4d}: R_1/2 = {r1:.6f} (paper {p_half}), R_1/10 = {r2:.6f} (paper {p_tenth})  "
            f"{'agree to 4 decimals' if ok else 'DISAGREE'}")
    # density at the optimum, as a sanity check of the slice integral against mpmath
    n, a, r = 20, 0.6, 0.9
    e = mp.mpf(n - 1) / 2
    A_, R_ = mp.mpf(a), mp.mpf(r)
    h0 = (A_ ** 2 + 1 - R_ ** 2) / (2 * A_)
    I = mp.quad(lambda y: (R_ ** 2 - (y - A_) ** 2) ** e, [A_ - R_, h0]) + \
        mp.quad(lambda y: (1 - y ** 2) ** e, [h0, 0, 1])
    dens_mp = mp.gamma(mp.mpf(n) / 2 + 1) / (mp.sqrt(mp.pi) * mp.gamma(mp.mpf(n + 1) / 2)) * I / R_ ** n
    say(f"  slice integral vs mpmath at n=20, a=0.6, r=0.9: {ball_density(a, r, n):.12f} vs {mp.nstr(dens_mp, 12)}")

    # ---- growth rate of R_p(1_B)
    say("\n[2] Growth rate of R_p(1_B) (Section 7.1 says 'grows like 2^{n/2} up to lower-order factors')")
    js = json.load(open(os.path.join(HERE, "..", "code", "ball_indicator.json")))
    vals = {int(row["n"]): row for row in js}
    say("  stored values (../code/ball_indicator.json), effective rates R_p(1_B)^(1/n) and successive ratios:")

    def get(nn, p):
        return float(vals[nn]["ratio_p"][str(float(p))])

    for p in (1.5, 2, 4):
        try:
            seq = {nn: get(nn, p) for nn in sorted(vals)}
        except KeyError as exc:
            say("  could not read stored ratios:", exc)
            break
        ns = sorted(seq)
        s1 = ", ".join(f"n={nn}: {seq[nn] ** (1.0 / nn):.4f}" for nn in ns if nn >= 20)
        s2 = ", ".join(f"{a}->{b}: {(seq[b] / seq[a]) ** (1.0 / (b - a)):.4f}" for a, b in zip(ns, ns[1:]) if a >= 20)
        say(f"  p={p}: R_p^(1/n): {s1}")
        say(f"         (R_p(n2)/R_p(n1))^(1/(n2-n1)): {s2}    [sqrt 2 = {math.sqrt(2):.4f}]")

    say("  large-deviation heuristic: a ball B(a e_1, r) has density about e^{-alpha n} in B iff")
    say("  max_y min(1-y^2, r^2-(y-a)^2) >= q r^2, q = e^{-2 alpha}; maximising a+r gives")
    say("  R(alpha) = sqrt(1 + (1+sqrt(1-q))^2/q), and (1/n) log R_p(1_B) -> sup_alpha [log R(alpha) - p alpha].")
    for p in (1.5, 2, 4):
        F = lambda q: -(0.5 * math.log(1 + (1 + math.sqrt(1 - q)) ** 2 / q) + 0.5 * p * math.log(q))
        res = minimize_scalar(F, bounds=(1e-6, 1.0), method="bounded", options={"xatol": 1e-12})
        say(f"  p={p}: limiting rate exp(L(p)) = {math.exp(-res.fun):.4f} at q = {res.x:.4f} "
            f"(alpha = {-0.5 * math.log(res.x):.4f}); sqrt 2 = {math.sqrt(2):.4f}")
    for nn in (320, 1280):
        for alpha in (0.05,):
            t = math.exp(-alpha * nn)
            q = math.exp(-2 * alpha)
            Rf = math.sqrt(1 + (1 + math.sqrt(1 - q)) ** 2 / q)
            say(f"  check of R(alpha): n={nn}, alpha={alpha}: numerical R_t = {ball_R(t, nn, tol=1e-6):.4f}, "
                f"large-deviation limit {Rf:.4f}")

    # ---- slabs: n = 1, 2, 3
    say("\n[3] Slab ratio in the ball basis, 2 int p t^{p-1} R_t dt (Remark 7.1), small n")
    for nn in (1, 2, 3):
        rr = {p: slab_ratio(p, nn) for p in (1.5, 2, 4)}
        say(f"  n={nn}: p=1.5: {rr[1.5]:.4f}, p=2: {rr[2]:.4f}, p=4: {rr[4]:.4f}"
            + ("   (exact (p+1)/(p-1): 5, 3, 1.6667)" if nn == 1 else ""))
    say("  => the slab ratio decreases from n=1 to n=2 at p=1.5 and p=2 (paper: 'No tested ball family has")
    say("     ratio decreasing in n'; the same paragraph quotes R_2 = 2.98 < 3 at n = 2).")

    # ---- C(p)
    say("\n[4] C(p) = int_0^1 p t^{p-1} / z_t dt, z_t = Phi^{-1}((1+t)/2) = sqrt2 erfinv(t)")
    mp.mp.dps = 20
    for p, ref in ((1.5, 2.2278), (2, 1.4065), (4, 0.8186)):
        C = mp.quad(lambda t: p * t ** (p - 1) / (mp.sqrt(2) * mp.erfinv(t)), [0, 0.5, 1])
        say(f"  p={p}: C(p) = {mp.nstr(C, 8)} (paper {ref})")

    # ---- slab fraction in Theorem D(b)
    say("\n[5] Slab fraction P(|Z| < a), a = sqrt(2/(n+2)), Z first coordinate of a uniform point of B^n")
    fr = [(betainc(0.5, (nn + 1) / 2.0, 2.0 / (nn + 2)), nn) for nn in range(1, 201)]
    m1 = min(fr)
    m2 = min(f for f in fr if f[1] >= 2)
    say(f"  min over 1<=n<=200: {m1[0]:.7f} at n={m1[1]} (= sqrt(2/3) = {math.sqrt(2 / 3):.7f}); "
        f"min over 2<=n<=200: {m2[0]:.7f} at n={m2[1]}; Chebyshev gives 1/2; paper says 'at least 0.8165'")

    # ---- rho
    say("\n[6] rho(g) = sup_s ||m_s g||_p^p / ||g||_p^p (Theorem C(c))")

    def rho(G, gp_norm, p, smax=50.0):
        def m_s(y, s):
            y = abs(y)
            if y <= s / 2:
                return (G(s / 2) - G(-s / 2)) / s
            return (G(y) - G(y - s)) / s

        def ratio(s):
            val = 2 * quad(lambda y: m_s(y, s) ** p, 0, s / 2)[0] + \
                2 * quad(lambda y: m_s(y, s) ** p, s / 2, s / 2 + 60, limit=200)[0]
            return val / gp_norm

        res = minimize_scalar(lambda s: -ratio(s), bounds=(0.05, smax), method="bounded")
        return -res.fun, res.x

    for p in (1.5, 2, 4):
        G = lambda y: min(max(y, 0.0), 1.0)
        # indicator of [0,1] is not symmetric about 0; shift to [-1/2,1/2]
        Gs = lambda y: min(max(y + 0.5, 0.0), 1.0)
        val, s = rho(Gs, 1.0, p, smax=5.0)
        say(f"  1_[0,1], p={p}: rho = {val:.6f} at s = {s:.4f}; (p+3)/(p+1) = {(p + 3) / (p + 1):.6f}")
    Gg = lambda y: math.sqrt(math.pi / 2) * math.erf(y / math.sqrt(2))
    val, s = rho(Gg, math.sqrt(math.pi), 2)  # ||e^{-y^2/2}||_2^2 = sqrt(pi)
    say(f"  Gaussian e^(-y^2/2), p=2: rho = {val:.4f} (paper about 1.69)")
    Gl = lambda y: (1 - math.exp(-y)) if y >= 0 else -(1 - math.exp(y))
    val, s = rho(Gl, 1.0, 2)  # ||e^{-|y|}||_2^2 = 1
    say(f"  e^(-|y|), p=2: rho = {val:.4f} (paper about 1.64)")

    # ---- cross-polytope threshold
    say("\n[7] Cross-polytope threshold: 1 / min_k E|X - kU|, X ~ Exp(1), U ~ U[0,1]")
    g = lambda k: k / 2 - 1 + 2 * (1 - math.exp(-k)) / k
    res = minimize_scalar(g, bounds=(0.1, 5), method="bounded", options={"xatol": 1e-12})
    say(f"  min at k = {res.x:.5f}, threshold = {1 / res.fun:.5f} (paper 1.3107)")

    # ---- kappa_n
    say("\n[8] kappa_n(lambda) (Theorem E(b))")

    def kappa_grid(n, lam, N=200001):
        v = np.linspace(lam, 1 + lam, N)
        return float(np.max(0.5 * v ** (n - 2) * (n - (n - 2) * (v - lam) ** 2)))

    def kappa_closed(n, lam):
        d = math.sqrt(1 + lam * lam / (n * n)) - lam / n
        return d * (d + lam) ** (n - 1)

    ref = {3: (1.0100, 1.1016, 1.3140), 5: (1.0303, 1.3345, 2.2396), 10: (1.0829, 2.1512, 8.3674)}
    for n, rv in ref.items():
        got = [kappa_closed(n, l) for l in (0.01, 0.1, 0.3)]
        grid = [kappa_grid(n, l) for l in (0.01, 0.1, 0.3)]
        say(f"  n={n}: closed form d(d+lam)^(n-1): " + ", ".join(f"{x:.4f}" for x in got)
            + f" | grid max: " + ", ".join(f"{x:.4f}" for x in grid) + f" | paper {rv}")
    worst = 0.0
    viol = []
    for n in range(3, 301):
        for lam in np.linspace(1e-4, 1 / 6, 400):
            k = kappa_closed(n, lam)
            if not (1 + (n - 2) * lam <= k * (1 + 1e-14) and k <= math.exp((n - 2) * (lam + lam * lam)) * (1 + 1e-14)):
                viol.append((n, lam))
            if lam <= min(1 / 6, 1 / (2 * n)):
                worst = max(worst, (k - 1 - (n - 2) * lam) / (2 * n * n * lam * lam))
    say(f"  bounds 1+(n-2)lam <= kappa <= e^((n-2)(lam+lam^2)) on n=3..300, lam<=1/6 (400 values): "
        f"{len(viol)} violations; max of (kappa-1-(n-2)lam)/(2n^2 lam^2) for lam<=min(1/6,1/(2n)): {worst:.4f}")
    for n in (3, 5, 10, 50):
        lam = 1e-4
        coef = (kappa_closed(n, lam) - 1 - (n - 2) * lam) / lam ** 2
        say(f"  n={n}: (kappa-1-(n-2)lam)/lam^2 at lam=1e-4 = {coef:.4f}; (n-2)(n^2-3n+1)/(2n) = "
            f"{(n - 2) * (n * n - 3 * n + 1) / (2 * n):.4f}")

    # ---- Remark 8.1
    say("\n[9] Remark 8.1 thresholds")
    for n, p in ((10, 2), (100, 2), (100, 4)):
        exact = 2 * (1 - 1 / p) ** (1 / (n * p)) - 1
        approx = 1 - 2 / (n * p) * math.log(p / (p - 1))
        say(f"  n={n}, p={p}: 2(1-1/p)^(1/(np))-1 = {exact:.8f}, 1-(2/(np))log(p/(p-1)) = {approx:.8f}, "
            f"difference*n^2 = {(exact - approx) * n * n:.4f}")
    say(f"\ntotal time {time.time() - t0:.0f} s")
    open(os.path.join(HERE, "audit1_checks.txt"), "w").write("\n".join(OUT) + "\n")


if __name__ == "__main__":
    main()
