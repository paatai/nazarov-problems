"""Curated by Paata Ivanisvili

Lemma 4.4 and Claim 2 of Lemma 4.5 (evidence only): sigma = length on the crossing segments [-1,1] and 0.3 + i[-1,1] with densities 1 and 0.6,
outer field f = a z, g = -a conj z + b z (dbar f = 0, dbar g + d f = 0), W = k*sigma + f + j g, phi smooth.
Left:  -(1/(pi t)) int e^{tW} D phi dA, D = dbar + j d (area quadrature, graded near the segments), coefficients t^0,...,t^3, both parts.
Right: S = sum_P m_P phi(z_P) e_P(t) e^{t(f+jg)(z_P)} for N point masses on the segments; the difference has to go to 0 when N grows.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from math import factorial
M = 3
a, b = 0.4 - 0.3j, 0.25 + 0.2j
SEG = [(0, 1, 1.0), (0.3, 1j, 0.6)]                                # centre, direction, density; half length 1
phi = lambda z: np.exp(-1.7 * abs(z - 0.15 - 0.1j) ** 2) * (1 + (0.5 - 0.2j) * z)
g0 = lambda z: np.exp(-1.7 * abs(z - 0.15 - 0.1j) ** 2)
dphi = lambda z: g0(z) * ((0.5 - 0.2j) - 1.7 * np.conj(z - 0.15 - 0.1j) * (1 + (0.5 - 0.2j) * z))
dbphi = lambda z: g0(z) * (-1.7 * (z - 0.15 - 0.1j) * (1 + (0.5 - 0.2j) * z))
f, g = (lambda z: a * z), (lambda z: -a * np.conj(z) + b * z)


def fields(z):
    C, u = f(z), g(z)
    for c, e, D in SEG:
        q = (z - c) / e; L = np.log((q + 1) / (q - 1))
        C = C + D * L / e; u = u + D * (L - 2j * q.imag * (1 / (q - 1) - 1 / (q + 1))) * np.conj(e) ** 3
    return C, u


def graded(cuts, lo, hi, levels=22, q=0.35, n=14):
    gx, gw = leggauss(n); pts = sorted({lo, hi, *cuts}); x, w = [], []
    for p, r in zip(pts, pts[1:]):
        h = (r - p) / 2; e = np.concatenate([[0], h * q ** np.arange(levels, -1, -1)])
        for s, t in zip(e, e[1:]):
            for base, sg in ((p, 1), (r, -1)):
                x.append(base + sg * ((s + t) / 2 + (t - s) / 2 * gx)); w.append((t - s) / 2 * gw)
    return np.concatenate(x), np.concatenate(w)


X, WX = graded((-1.0, 0.3, 1.0), -4, 4); Y, WY = graded((-1.0, 0.0, 1.0), -4, 4)
left = np.zeros((2, M + 2), complex)
for y, wy in zip(Y, WY):
    z = X + 1j * y; C, u = fields(z); w = WX * wy
    for m in range(M + 2):
        left[0, m] -= np.sum(w * C ** m / factorial(m) * dbphi(z))
        left[1, m] -= np.sum(w * (C ** m / factorial(m) * dphi(z) + (u * C ** (m - 1) / factorial(m - 1) * dbphi(z) if m else 0)))
left = left[:, 1:] / np.pi                                          # division by pi t; the coefficient t^0 of the integral must vanish
for N in (250, 500, 1000, 2000):
    z = np.concatenate([c + e * (-1 + (2 * np.arange(N) + 1) / N) for c, e, D in SEG]) + 0; m = np.concatenate([np.full(N, 2 * D / N) for _, _, D in SEG])
    A0 = np.zeros((2 * N, M + 1), complex); A1 = np.zeros((2 * N, M + 1), complex)
    w = z[:, None] - z[None]; np.fill_diagonal(w, 1); v = 1 / w; np.fill_diagonal(v, 0); c = m * v; K = np.conj(w) * v * c; p = np.ones_like(c)
    for r in range(1, M + 1): A1[:, r] = (-1) ** (r - 1) * (p * K).sum(1); p = p * c; A0[:, r] = (-1) ** (r - 1) * p.sum(1) / r
    A0[:, 1] += f(z); A1[:, 1] += g(z)
    e0 = np.zeros_like(A0); e0[:, 0] = 1
    for n in range(1, M + 1): e0[:, n] = sum(k * A0[:, k] * e0[:, n - k] for k in range(1, n + 1)) / n
    e1 = np.stack([sum(A1[:, k] * e0[:, n - k] for k in range(n + 1)) for n in range(M + 1)], 1)
    S = np.stack([(m[:, None] * phi(z)[:, None] * e).sum(0) for e in (e0, e1)])
    print(f"N = {N:4d} per segment: |difference| for t^0..t^3, part without j: " + " ".join("%.1e" % v for v in abs(S - left)[0]) + "; part with j: " + " ".join("%.1e" % v for v in abs(S - left)[1]))
print("sizes of the coefficients: " + " ".join("%.2f" % v for v in abs(left)[0]) + "; " + " ".join("%.2f" % v for v in abs(left)[1]))
