"""Time-integral and final-integral checks (constructor_A.md, Lemma 5.4' and Section 7). Evidence only.

I(rho) = int_0^1 det(Sigma_t)^{-1/2} dt,  det Sigma_t = prod_i (1 - t^2 + t^2 sigma_i(S)),  S = I - B^T B.
(1) I(rho) <= (1/2)(4/3)^{(m+1)/2} + 2^m I_m sigma_2^{-(m-1)/2},  I_m = int_0^inf (1+u^2)^{-m/2} du;
    rho^{m-1} I(rho) stays bounded as rho -> 0.
(2) For comparison, the route through the Minkowski bound C s^{-(m-1)/(2(m+1))}, s = det S ~ rho^{2m+6}:
    rho^{m-1} s^{-(m-1)/(2(m+1))} ~ rho^{-2(m-1)/(m+1)}, integrable at rho = 0 only for m = 2
    (m = 2: rho^{-2/3}; m = 3: rho^{-1}, logarithmic divergence; m = 4: rho^{-6/5}).
(3) V_n = n^{-m/2} * iint |K| I dV dV = 2|S^m||S^{m-1}| int_0^{pi sqrt n/2} |cos(rho/sqrt n)|^n I(rho)
    (sqrt n sin(rho/sqrt n))^{m-1} d rho is bounded in n (and close to its Bargmann-Fock value).
Usage: python3 time_integral.py
"""
from math import gamma

import mpmath as mp
import numpy as np
from scipy.integrate import quad

mp.mp.dps = 30


def sigmas(rho, n, m):
    """Eigenvalues of S (sorted) from the block formulas; n = None means the Bargmann-Fock limit."""
    rho = mp.mpf(rho)
    if n is None:
        g = mp.e ** (-rho ** 2 / 2)
        k, k1, k2, qt = g, -rho * g, (rho ** 2 - 1) * g, g
    else:
        th = rho / mp.sqrt(n)
        c, s = mp.cos(th), mp.sin(th)
        k, k1, k2, qt = c ** n, -mp.sqrt(n) * s * c ** (n - 1), (n - 1) * s ** 2 * c ** (n - 2) - c ** n, c ** (n - 1)
    a = 1 - k ** 2 - k1 ** 2
    d = 1 - k1 ** 2 - k2 ** 2
    b = -(k * k1 + k1 * k2)
    tr, det2 = a + d, a * d - b * b
    disc = mp.sqrt(max(tr ** 2 - 4 * det2, 0))
    sm, sp = max((tr - disc) / 2, mp.mpf(0)), (tr + disc) / 2
    if sm > 0:
        sm = det2 / sp
    tau = 1 - qt ** 2
    return sorted([sm, sp] + [tau] * (m - 1))


def I_of(sig):
    m1 = len(sig)

    def g_t(t):
        return mp.fprod((1 - t ** 2 + t ** 2 * si) ** (-0.5) for si in sig)

    def g_eps(e):
        t = mp.sqrt(1 - e ** 2)
        return mp.fprod((e ** 2 + t ** 2 * si) ** (-0.5) for si in sig) * e / t

    pts = sorted(set([mp.mpf(0)] + [mp.sqrt(si) for si in sig if 0 < si < 0.74] + [mp.sqrt(3) / 2]))
    return mp.quad(g_t, [0, 0.5]) + mp.quad(g_eps, pts)


def bound(sig, m):
    Im = mp.sqrt(mp.pi) / 2 * mp.gamma(mp.mpf(m - 1) / 2) / mp.gamma(mp.mpf(m) / 2)
    return 0.5 * (mp.mpf(4) / 3) ** (mp.mpf(m + 1) / 2) + 2 ** m * Im * sig[1] ** (-mp.mpf(m - 1) / 2)


def part1_2():
    print("(1),(2): ratio I/bound (must be <= 1); rho^{m-1} I(rho) (bounded); "
          "rho^{m-1} * Minkowski-route quantity (~ rho^{-2(m-1)/(m+1)})")
    for m in (2, 3, 4, 6):
        for n in (3, 10, 1000, None):
            worst = 0
            for r in [0.003, 0.03, 0.2, 0.5, 1.0, 2.0, 4.0]:
                sig = sigmas(r, n, m)
                worst = max(worst, I_of(sig) / bound(sig, m))
            lines = []
            for r in (mp.mpf('1e-1'), mp.mpf('1e-2'), mp.mpf('1e-3')):
                sig = sigmas(r, n, m)
                s = mp.fprod(sig)
                lines.append((float(r), float(r ** (m - 1) * I_of(sig)),
                              float(r ** (m - 1) * s ** (-mp.mpf(m - 1) / (2 * (m + 1))))))
            nn = "BF" if n is None else n
            print(f"  m={m} n={nn}: max I/bound = {float(worst):.3f};  (rho, rho^(m-1) I, rho^(m-1) s^-(m-1)/(2m+2)) = "
                  + "; ".join(f"({a:.0e}, {b:.3f}, {c:.3g})" for a, b, c in lines))


def I_fast(sig):
    """Double-precision version of I_of (used only for rho >= 1e-2, where it agrees with I_of)."""
    sig = np.array([float(s) for s in sig])

    def g_t(t):
        return np.prod((1 - t * t + t * t * sig) ** -0.5)

    def g_eps(e):
        return np.prod((e * e + (1 - e * e) * sig) ** -0.5) * e / np.sqrt(1 - e * e)

    pts = sorted(set(float(np.sqrt(s)) for s in sig if 0 < s < 0.74))
    return quad(g_t, 0, 0.5)[0] + quad(g_eps, 0, np.sqrt(3) / 2, points=pts or None, limit=400)[0]


def V(n, m, r0=0.01, nodes=48):
    """Gauss-Legendre in rho on [r0, top]; the piece [0, r0] is r0 times the integrand at r0
    (rho^{m-1} I(rho) tends to a finite limit as rho -> 0, by Lemma 5.4' and Lemma 6.2)."""
    Sm = 2 * np.pi ** ((m + 1) / 2) / gamma((m + 1) / 2)
    Sm1 = 2 * np.pi ** (m / 2) / gamma(m / 2)
    top = np.pi * np.sqrt(n) / 2 if n is not None else 12.0

    def integrand(r):
        if n is None:
            w, jac = np.exp(-r ** 2 / 2), r ** (m - 1)
        else:
            th = r / np.sqrt(n)
            w, jac = np.cos(th) ** n, (np.sqrt(n) * np.sin(th)) ** (m - 1)
        return w * jac * I_fast(sigmas(r, n, m))

    cuts = [r0] + [x for x in (0.5, 2.0, 5.0) if x < top] + [min(top, 12.0)]
    xg, wg = np.polynomial.legendre.leggauss(nodes)
    total = r0 * float(integrand(r0))
    for a, b in zip(cuts[:-1], cuts[1:]):
        xs = 0.5 * (b - a) * xg + 0.5 * (b + a)
        total += 0.5 * (b - a) * sum(w * integrand(x) for x, w in zip(xs, wg))
    return 2 * Sm * Sm1 * total


def part3():
    err = max(abs(I_fast(sigmas(r, n, m)) / float(I_of(sigmas(r, n, m))) - 1)
              for m in (2, 3) for n in (3, 100, None) for r in (0.01, 0.1, 1.0, 2.5))
    print(f"(3): V_n = n^{{-m/2}} iint |K| I dV dV   [double vs high-precision I: max rel. diff {err:.1e}]")
    for m in (2, 3):
        row = []
        for n in (3, 10, 100, 1000, None):
            row.append(("BF" if n is None else str(n), float(V(n, m))))
        print(f"  m={m}: " + ", ".join(f"n={a}: {b:.2f}" for a, b in row))


if __name__ == "__main__":
    part1_2()
    part3()
