"""Bodies of revolution K in R^n, h = 1 + P(cos theta), in the position of Theorem A ((rho^(n-1))_2 = 0), max rho/min rho <= 1+eta_n.
Tests (evidence only): (1.1), (1.2), (2.3) with the true chi of K; (2.4) with chi replaced by -E[u G^(n+1)]/E G^(n+1)
(for a solution of Problem 8 the two numbers are equal; the proof of (2.4) holds for every K in the position).
Two families: P = even polynomial of degree <= 10; P = sum a_j cos(w_j c) with w_j up to 3 sqrt n (L^2 norm comparable with the maximum for large n).
Bodies with x = ||u|| < 1e-7 are left out: there the quantities in (2.4) are below 1e-15, the size of the rounding errors."""
import numpy as np
from math import log
from scipy.optimize import brentq
from scipy.interpolate import CubicSpline

rng = np.random.default_rng(11)
X, W = np.polynomial.legendre.leggauss(600)
th = (X + 1) * np.pi / 2; wq = W * np.pi / 2; c, s = np.cos(th), np.sin(th)
xb, wb0 = np.polynomial.legendre.leggauss(80); b80 = (xb + 1) * np.pi / 2
eta = lambda n: min(1 / (7 * n), 1.6 * log(n) / n ** 2)


def mean(F, n):
    d = s ** (n - 2) * wq
    return np.sum(F * d) / np.sum(d)


def geo(P, P1, P2):                       # h, h', radii of curvature
    return 1 + P, -s * P1, 1 + P - c * P1 + s * s * P2, 1 + P - c * P1


def rho_of(h, h1):
    ph = np.arctan2(h * s + h1 * c, h * c - h1 * s); i = np.argsort(ph)
    return 1 + CubicSpline(ph[i], np.hypot(h, h1)[i] - 1)(th)


def Rad(F, n):                            # mean over great subspheres: <w,e> = sin(alpha) t, density (1-t^2)^((n-4)/2)
    wb = wb0 * np.sin(b80) ** (n - 3); wb /= wb.sum()
    return CubicSpline(th, F)(np.arccos(np.clip(np.outer(s, np.cos(b80)), -1, 1))) @ wb


for fam in ("polynomials", "cosines"):
    w = {k: -1e9 for k in ('1.1', '1.2', '2.3', '2.4')}; cnt = 0; small = 0; mxr = 0
    for n in (3, 4, 5, 8, 15, 40, 60, 100):
        e = eta(n)
        for t in range(150):
            amp = e * 10 ** rng.uniform(-1.5, .3)
            if fam == "polynomials":
                ks = np.array([4, 6, 8, 10])[:rng.integers(1, 5)]; a = rng.normal(size=len(ks)); a *= amp / np.abs(a).sum()
                P, P1, P2 = sum(x * c ** k for x, k in zip(a, ks)), sum(x * k * c ** (k - 1) for x, k in zip(a, ks)), sum(x * k * (k - 1) * c ** (k - 2) for x, k in zip(a, ks))
            else:
                m0 = rng.integers(1, 4); om = rng.uniform(.5, 3, size=m0) * np.sqrt(n); a = rng.normal(size=m0); a *= amp / np.abs(a).sum()
                P, P1, P2 = sum(x * np.cos(o * c) for x, o in zip(a, om)), sum(-x * o * np.sin(o * c) for x, o in zip(a, om)), sum(-x * o * o * np.cos(o * c) for x, o in zip(a, om))
            tri = lambda z: geo(P + z * c * c, P1 + 2 * z * c, P2 + 2 * z)
            def deg2(z):
                h, h1, r1, r2 = tri(z); return mean((rho_of(h, h1) ** (n - 1) - 1) * (c * c - 1 / n), n)
            try: z = brentq(deg2, -10 * n * amp, 10 * n * amp, xtol=1e-17)
            except ValueError: continue
            h, h1, r1, r2 = tri(z)
            if min(r1.min(), r2.min()) <= 0: continue
            m = mean(h, n); h, h1, r1, r2 = h / m, h1 / m, r1 / m, r2 / m; rho = rho_of(h, h1)
            if rho.max() / rho.min() > 1 + e: continue
            f = r1 * r2 ** (n - 2); u = h - 1; x2 = mean(u * u, n)
            if x2 < 1e-14: small += 1; continue
            cnt += 1; mxr = max(mxr, (rho.max() / rho.min() - 1) / e)
            chi = -mean(u * (f - 1), n) / mean(f, n); N = mean(rho ** (n - 1), n); Q = (1 + e) ** (n - 1)
            Psi = (1 + u) ** (n - 1) - 1 - (n - 1) * u; D = h ** (n - 1) - rho ** (n - 1); p = np.sqrt(mean((Psi - D) ** 2, n)) / (n - 1)
            z2 = c * c - 1 / n; z4 = c ** 4 - 6 / (n + 4) * c ** 2 + 3 / ((n + 2) * (n + 4))
            u2 = mean(u * z2, n) / mean(z2 ** 2, n) * z2; u4 = mean(u * z4, n) / mean(z4 ** 2, n) * z4
            y = np.sqrt(mean((u - u2) ** 2, n)); y6 = np.sqrt(mean((u - u2 - u4) ** 2, n))
            g = Rad(rho ** (n - 1) - N, n) / N; chiG = -mean(u * np.expm1((n + 1) * np.log1p(g)), n) / mean((1 + g) ** (n + 1), n)
            w['1.1'] = max(w['1.1'], (mean(h1 ** 2, n) - (n - 1) * x2) / ((n - 1) * chi))
            w['1.2'] = max(w['1.2'], ((1 - chi) ** n - mean(rho ** n, n)) / x2)
            w['2.3'] = max(w['2.3'], p * p / (.096 * x2 + .162 / n * chi))
            w['2.4'] = max(w['2.4'], chiG / (15 * Q / (n + 3) * y6 ** 2 + 3 * Q * y * p + .63 * (y + p) ** 2))
    print(f"{fam}: {cnt} bodies ({small} left out), (max rho/min rho - 1)/eta_n up to {mxr:.2f}; largest quotients left/right (must be <= 1):",
          {k: round(float(v), 4) for k, v in w.items() if k != '1.2'}, f"; (1.2): largest ((1-chi)^n - E rho^n)/x^2 (must be <= 0): {w['1.2']:.3f}", flush=True)
