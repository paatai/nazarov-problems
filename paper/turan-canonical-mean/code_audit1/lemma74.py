# Curated by Paata Ivanisvili
# Independent check of Lemma 7.4 of turan-canonical-mean: Theta_0(s,d) - (1/2) log(1+s^2/4) <= log 9 - 0.009.
# (1) the exact value by Gauss-Legendre quadrature on a grid; (2) own rigorous-type cell bound: on a cell mu, B, s are replaced by their maxima, the integral
#     int_0^1 log(sqrt(4mu^2+s^2 t^2)+B t) dt by the upper sum over 40 intervals (integrand increasing in t), with a relative safety of 1e-9.
import numpy as np
x, w = np.polynomial.legendre.leggauss(60); x = (x + 1) / 2; w = w / 2; pi = np.pi; v = np.log(9)
def B(mu, d, s): return (1.308 + .4502 * v + mu) / 5 + 3.98 * d + 1.15 * s
def exact(s, d):
    mu = 1 + 3 * s / (4 * pi) - d; b = B(mu, d, s); t = x[:, None] ** 2                     # t = x^2 for the behaviour at 0
    return 1 + (2 * w[:, None] * x[:, None] * np.log(np.sqrt(4 * mu ** 2 + s * s * t * t) + b * t)).sum(0) - .5 * np.log(1 + s * s / 4)
best = (-9,)
for s in np.linspace(0, 30, 3001):
    d = np.linspace(0, 1 + 3 * s / (4 * pi), 300); f = exact(s, d); i = f.argmax()
    if f[i] > best[0]: best = (f[i], s, d[i])
print("exact maximum on a grid: %.6f at s=%.2f d=%.3f; log 9 = %.6f, log 9 - 0.009 = %.6f" % (*best, v, v - .009))
T = np.linspace(0, 1, 401)[1:, None]
def cell(s1, s2, d1, d2):
    mu = np.maximum(1 + 3 * s2 / (4 * pi) - d1, 0); b = B(mu, d2, s2); return 1 + np.log(np.sqrt(4 * mu ** 2 + s2 ** 2 * T * T) + b * T).mean(0) + 1e-9 - .5 * np.log(1 + s1 * s1 / 4)
h = .004; worst = (-9,)
for s1 in np.arange(0, 8, h):
    d = np.arange(0, 1 + 3 * (s1 + h) / (4 * pi) + h, h); f = cell(s1, s1 + h, d, d + h); i = f.argmax()
    if f[i] > worst[0]: worst = (f[i], s1, d[i])
print("own cell bound, 0<=s<=8, side %.3f: %.6f at s=%.2f d=%.3f" % (h, *worst))
s = 8.; d = np.arange(0, 1 + 6 / pi + h, h); mu = np.maximum(1 + 6 / pi - d, 0); b = B(mu, d + h, s)
print("s>=8: %.6f" % (1 + np.log(np.sqrt(4 * mu ** 2 + s * s * T * T) + b * T).mean(0) - np.log(4)).max())
