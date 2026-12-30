# Curated by Paata Ivanisvili
# N213, Gauss space, bound for every time (blind reader, (G3.1)):  |e^{-tN}f|_p <= (1+(2/p)(e^{2t}-1))^{-d/2} |f|_p  if f has no Hermite terms of degree < d.
# (1) random f on the line; (2) the functions f_{a,d} = g_a^{(d)}/g_1 of paper/heat-smoothing-gauss-space, Section 7.1, exact flow e^{-tN}f_{a,d} = e^{-dt} f_{a_t,d}:
#     the d-th root of the quotient tends to (1+(2/p)(e^{2t}-1))^{-1/2} for every t (a slightly larger than p'/2, d large).  Everything in logarithms.
import numpy as np
from numpy.polynomial.hermite_e import hermegauss, hermeval
from math import lgamma
from scipy.special import logsumexp
X, W = hermegauss(160); W = W / W.sum(); rng = np.random.default_rng(2); worst = -9.
bound = lambda p, t: -.5 * np.log(1 + (2 / p) * (np.exp(2 * t) - 1))
for _ in range(6000):
    p = rng.choice([2.5, 3, 4, 6, 10]); d = int(rng.integers(1, 7)); k = int(rng.integers(1, 7)); c = rng.normal(size=k) * np.exp(-rng.random(k) * 3); t = rng.exponential() * rng.choice([.05, .5, 2])
    al = np.zeros(d + k); al[d:] = c / np.exp([.5 * lgamma(j + 1) for j in range(d, d + k)]); f = hermeval(X, al); g = hermeval(X, al * np.exp(-t * np.arange(d + k)))
    worst = max(worst, np.log((W * abs(g)**p).sum() / (W * abs(f)**p).sum()) / p - d * bound(p, t))
print("random f on the line, 6000 cases: largest value of log(quotient) - log(bound):", f"{worst:.2e}", "(should be <= 0)", flush=True)
def logH(d, u):                                            # log|H_d(u)| by the three term recursion with scaling
    a = np.ones_like(u); b = u.copy(); s = np.zeros_like(u)
    if d == 0: return np.zeros_like(u)
    for k in range(1, d):
        a, b = b, u * b - k * a; m = np.maximum(abs(a), abs(b)); a /= m; b /= m; s += np.log(m)
    return np.log(abs(b) + 1e-300) + s
def lognorm(a, d, p):                                      # log |f_{a,d}|_{L^p(gamma)}, |f_{a,d}| = a^{-(d+1)/2}|H_d(x/sqrt a)| exp((1-1/a)x^2/2)
    x = np.linspace(-1, 1, 20001) * (12 + 4 * np.sqrt(d + 1.)); v = -(d + 1) / 2 * np.log(a) + logH(d, x / np.sqrt(a)) + (1 - 1 / a) * x**2 / 2
    return logsumexp(p * v - x**2 / 2 - .5 * np.log(2 * np.pi)) / p + np.log(x[1] - x[0]) / p
for p in (3., 4., 8.):
    r = p / (p - 1)
    for t in (.1, .5, 1.5):
        row = []
        for d in (20, 100, 400, 1000):
            best = max(-t + (lognorm(1 - (1 - a) * np.exp(-2 * t), d, p) - lognorm(a, d, p)) / d for a in r / 2 + (1 - r / 2) * np.array([.02, .05, .1, .2, .35, .6])); row.append(float(best))
        print(f"p={p}, t={t}: log of the d-th root of the quotient for d = 20, 100, 400, 1000:", [round(v, 4) for v in row], f" bound {bound(p, t):.4f},  -2t/p = {-2*t/p:.4f}, -t = {-t}")
