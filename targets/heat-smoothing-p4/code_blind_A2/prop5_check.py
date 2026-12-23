# Curated by Paata Ivanisvili
"""Numerical check of Proposition 5 (evidence only), p = 4: (min_a R(P_n - a P_{n+1}) - 2n - 2)/sqrt(n) for the line (alpha = -1/2) and for alpha = n/2, 2n (radial functions on R^{n+2}, R^{4n+2});
limits -2 mu sqrt(2) and -2 mu/sqrt(e_4(theta))."""
import numpy as np
from math import sqrt, log
from scipy.optimize import minimize_scalar
mu = -minimize_scalar(lambda k: -(k ** 3 + 3 * k) / (k ** 4 + 6 * k * k + 3), bounds=(0, 3), method='bounded').fun
def e4(th):
    c = 1 + th; w = 1 + sqrt(1 + 3 * c); u = 1 + c + w + c / w; return u * w * w / ((w * w - c) * (w * w + 3 * c))
def R(n, al):
    th = max(al, 0) / n; c = 1 + th; w = 1 + sqrt(1 + 3 * c); us = 1 + c + w + c / w; smax = n * us + 40 * sqrt(n * us) + 200
    x, g = np.polynomial.legendre.leggauss(24); e = np.linspace(0, sqrt(smax), 1501); r = (((e[1:] + e[:-1]) / 2)[:, None] + ((e[1:] - e[:-1]) / 2)[:, None] * x).ravel(); W = (((e[1:] - e[:-1]) / 2)[:, None] * g).ravel(); s = r * r
    A, B, lg = np.ones_like(s), 1 + al - s, np.zeros_like(s)
    for k in range(1, n + 1):
        A, B = B, ((2 * k + 1 + al - s) * B - (k + al) * A) / (k + 1); m = np.maximum(abs(A), abs(B)) + 1e-300; A, B = A / m, B / m; lg += np.log(m)
    ex = 4 * lg + (2 * al + 1) * np.log(r) - s; M = W * np.exp(ex - ex.max()); q = ((A ** 3 * B) @ M) / ((A ** 4) @ M)   # typical size of L_{n+1}/L_n
    def F(b):
        f = A - b / q * B; return 2 * n + 2 - 2 * ((f ** 3 * A) @ M) / ((f ** 4) @ M)
    return min(minimize_scalar(F, bounds=(lo, lo + .1), method='bounded', options={'xatol': 1e-9}).fun for lo in np.arange(-1, 2.5, .1))
print('mu = %.6f' % mu); print('limits: line %.5f   theta=1/2 %.5f   theta=2 %.5f' % (-2 * mu * sqrt(2), -2 * mu / sqrt(e4(.5)), -2 * mu / sqrt(e4(2))))
for n in (5, 10, 20, 40, 80, 160, 320, 640):
    a, b, c = R(n, -.5), R(n, n / 2), R(n, 2.0 * n); print('n = %4d   line %.5f   alpha=n/2 %.5f   alpha=2n %.5f     lambda_line - quotient(alpha=2n) = %.4f' % (n, (a - 2 * n - 2) / sqrt(n), (b - 2 * n - 2) / sqrt(n), (c - 2 * n - 2) / sqrt(n), a - c), flush=True)
