# Curated by Paata Ivanisvili
"""Hostile audit A, Section 8 of the report: power series of the limit profile for d = 3 and d = 4
    G(z) = A log z + sum_{k>=1} a_k z^{2k},   Var_t G(S t) = 1/(1-S^2),  t in [0,1] with density const (1-t^2)^((d-4)/2).
Printed: the smallest a_k (k <= 1500) and (1-S^2) Var at S = 0.5, 0.9 (independent quadrature). For d >= 5 the series has a radius of
convergence < 1 (complex singularities), so it says nothing about the real interval (0,1). Floating point; not a proof."""
import numpy as np
from scipy.special import digamma, polygamma, gammaln
def series(d, K):
    a0 = .5; b0 = (d - 2) / 2; k = np.arange(K + 1)
    m = np.exp(gammaln(k + a0) - gammaln(k + a0 + b0) - gammaln(a0) + gammaln(a0 + b0))      # E t^{2k}
    ml = .5 * m * (digamma(k + a0) - digamma(k + a0 + b0)); L = ml[0]
    A = 2 / np.sqrt(polygamma(1, a0) - polygamma(1, a0 + b0)); a = np.zeros(K + 1)
    for n in range(1, K + 1):
        i = np.arange(1, n); q = np.sum(a[i] * a[n - i] * (m[n] - m[i] * m[n - i])) if n > 1 else 0.0
        a[n] = (1 - q) / (2 * A * (ml[n] - L * m[n]))
    return A, a, m, L
for d in (3, 4):
    K = 1500; A, a, m, L = series(d, K); k = np.arange(1, K + 1); gap = lambda S: -A * L + np.sum(a[1:] * S ** (2 * k) * (1 - m[1:]))
    x, w = np.polynomial.legendre.leggauss(400); y = (x + 1) / 2; s = np.pi / 2 * y ** 3; t = np.sin(s); W = w / 2 * np.pi / 2 * 3 * y ** 2 * np.cos(s) ** (d - 3); W /= W.sum(); res = []
    for S in (.5, .9): z = S * t; G = A * np.log(z) + np.polynomial.polynomial.polyval(z * z, np.concatenate([[0], a[1:]])); mu = np.sum(W * G); res.append((1 - S * S) * np.sum(W * (G - mu) ** 2))
    print("d=%2d  A=%.5f  a_1..a_4 = %s  min a_k = %.5f  a_1500 = %.5f  (1-S^2)Var at .5,.9: %.8f %.8f   G(S)-mean at .5,.9,.99: %.3f %.3f %.3f" % (d, A, np.round(a[1:5], 5), a[1:].min(), a[K], *res, gap(.5), gap(.9), gap(.99)))
