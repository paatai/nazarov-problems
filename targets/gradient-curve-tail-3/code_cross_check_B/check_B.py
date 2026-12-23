# Curated by Paata Ivanisvili
# Numerical sanity checks for exact_order_B.md (evidence only, no part of a proof).
#  T1  Lemma 1 of part A: |U({|grad U| <= d} in D_0)| <= 126 rho d when F is almost constant.
#  T2  Lemma B7: number of local maxima of log|P| + Re int T - |z|^2/2 against 2 deg(S) - 2.
#  T3  Section 6: a crest perturbed by eps*Re cos(k z) carries the predicted number of local maxima.
#  T4  Lemma B4: Dirichlet integral of the truncated log|F| against the stated bound.
import numpy as np
from numpy.polynomial import chebyshev as Ch

rng = np.random.default_rng(20261222)
np.seterr(all="ignore")   # diverging Newton iterates are discarded below


def t1(trials=300, n=241):
    worst = 0.0
    for _ in range(trials):
        rho = 10 ** rng.uniform(-1, 1)
        F0 = 10 ** rng.uniform(-1.5, 1.5) * np.exp(2j * np.pi * rng.random())
        a = 1 + abs(F0)
        c1, c2 = rng.normal(size=2) + 1j * rng.normal(size=2)
        t = a / 4 / (abs(c1) * rho + abs(c2) * rho ** 2)   # |F - F0| <= a/4 on the disc
        c1, c2 = c1 * t, c2 * t
        g = (rng.normal() + 1j * rng.normal()) * a * rho * 10 ** rng.uniform(-3, 0)
        x = np.linspace(-rho, rho, n)
        X, Y = np.meshgrid(x, x)
        z = X + 1j * Y
        S = g + F0 * z + c1 * z ** 2 / 2 + c2 * z ** 3 / 3
        U = (g * z + F0 * z ** 2 / 2 + c1 * z ** 3 / 6 + c2 * z ** 4 / 12).real - abs(z) ** 2 / 2
        G = abs(np.conj(S) - z)
        h = x[1] - x[0]
        for d in a * rho * np.array([1.0, 0.3, 0.1, 0.05]):
            W = (abs(z) < rho) & (G <= d)
            if W.any():
                gaps = np.diff(np.sort(U[W]))
                tol = 2 * h * (d + 1.25 * a * h)
                worst = max(worst, (gaps[gaps <= tol].sum() + tol) / (126 * rho * d))
    return worst


def newton_maxima(S, dS, start, tol, radius):
    """Newton's method for conj(S(z)) = z; returns the distinct solutions with |S'| < 1 (local maxima of U)."""
    z = start.astype(complex)
    for _ in range(300):
        d = dS(z)
        r = np.conj(S(z)) - z
        h = (r + np.conj(d) * np.conj(r)) / (1 - abs(d) ** 2)
        big = abs(h) > 0.02
        h[big] *= 0.02 / abs(h[big])
        z = z + h
        z[~np.isfinite(z) | (abs(z) > 50)] = 0
    ok = (abs(np.conj(S(z)) - z) < tol) & (abs(dS(z)) < 1) & (abs(z) < radius)
    out = []
    for w in z[ok]:
        if all(abs(w - v) > 1e-3 for v in out):
            out.append(w)
    return out


def t2():
    # straight crest (f'/f = z) plus eps*T_m(z/2) plus N weak poles far from the crest
    rows = []
    for m in (6, 9, 12, 16):
        for N in (0, 3):
            c = np.zeros(m + 1)
            c[m] = 1
            c1, c2 = Ch.chebder(c), Ch.chebder(c, 2)
            eps = 2e-3 / m ** 2
            b = 4 * np.exp(2j * np.pi * (np.arange(N) + 0.25) / max(N, 1))
            wt = 1e-5
            S = lambda z: z + eps * Ch.chebval(z / 2, c1) / 2 + sum(wt / (z - p) for p in b)
            dS = lambda z: 1 + eps * Ch.chebval(z / 2, c2) / 4 - sum(wt / (z - p) ** 2 for p in b)
            x = np.linspace(-1.999, 1.999, 1201)
            deg = m - 1 + N
            rows.append((m, N, len(newton_maxima(S, dS, x, 1e-13, 2.0)), (m - 1) // 2, 2 * deg - 2))
    return rows


def t3():
    # crest |z| = sqrt(n) of f = z^n; coordinate origin at the point sqrt(n), where the crest is vertical
    rows = []
    for n, r, k in ((400, 4.0, 2.0), (400, 4.0, 3.0), (900, 5.0, 2.5), (2500, 5.0, 3.0)):
        q = np.sqrt(n)
        eps = 1e-5
        S = lambda z: n / (z + q) - q + eps * k * np.sinh(k * z)
        dS = lambda z: -n / (z + q) ** 2 + eps * k ** 2 * np.cosh(k * z)
        t = np.linspace(-1.2 * r / q, 1.2 * r / q, 1501)
        found = newton_maxima(S, dS, q * np.exp(1j * t) - q, 1e-12, r)
        ym = q * np.sin(np.arccos(1 - r * r / (2 * n)))    # the crest leaves D(0,r) at height ym
        rows.append((n, r, k, len(found), 2 * int(ym * k / (2 * np.pi)) + 1))
    return rows


def t4(trials=6):
    rows = []
    for _ in range(trials):
        N = int(rng.integers(3, 40))
        r = 2.0
        b = 6 * r * np.sqrt(rng.random(N)) * np.exp(2j * np.pi * rng.random(N))
        x = np.linspace(-2 * r, 2 * r, 1201)
        X, Y = np.meshgrid(x, x)
        z = X + 1j * Y + 1e-7
        F = 1.0 - sum(1 / (z - c) ** 2 for c in b)
        dF = 2 * sum(1 / (z - c) ** 3 for c in b)
        g2 = np.where(abs(np.log(abs(F))) < 2, abs(dF / F) ** 2, 0) * (abs(z) < 2 * r)
        rows.append((N, round(float(g2.sum() * (x[1] - x[0]) ** 2), 1), round(28 * np.pi * 4 * N)))
    return rows


print("T1 worst ratio |U(W)| / (126 rho d):", round(float(t1()), 4), "(must be <= 1)", flush=True)
print("T2 (m, number of poles, maxima on the crest, predicted, 2d-2):", t2(), flush=True)
print("T3 (n, r, k, maxima on the crest in D(0,r), predicted):", t3(), flush=True)
print("T4 (N, energy, bound 28 pi 4N):", t4(), flush=True)
