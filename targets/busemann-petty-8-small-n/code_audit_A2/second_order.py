# Curated by Paata Ivanisvili
"""Second order part of E Gamma at the ball in R^5: 3 (E t^2 - E (t+xi)_+^2), xi = f (even zonal function without parts of degree 0 and 2), t = 4 R f; compared with the Dirichlet energy/2 (the order of V/v - 1)."""
import numpy as np
from scipy.special import eval_gegenbauer as Ge
N = 4000; th = (np.arange(N) + .5) * np.pi / 2 / N; W = np.sin(th) ** 3; W /= W.sum(); P2 = (5 * np.cos(th) ** 2 - 1) / 4
x = (np.arange(2000) + .5) / 2000 * np.pi / 2; wx = np.cos(x) ** 2; wx /= wx.sum()
R = lambda f: np.array([np.sum(wx * np.interp(np.arccos(np.sin(s) * np.sin(x)), th, f)) for s in th])
def val(f):
    f = f - np.sum(W * f); f = f - np.sum(W * f * P2) / np.sum(W * P2 ** 2) * P2; t = 4 * R(f); g = np.gradient(f, th); return 3 * (np.sum(W * t ** 2) - np.sum(W * np.maximum(t + f, 0) ** 2)), np.sum(W * g ** 2) / 2
print("# Curated by Paata Ivanisvili")
for be in (.05, .1, .2, .3, .5, .8):
    b = np.maximum(1 - (th / be) ** 2, 0) ** 2; a, c = val(-b), val(b); print('dent of angle %.2f: E Gamma ~ %.2e, quotient %.1e;   bump: %.2e, quotient %.1e' % (be, a[0], a[0] / a[1], c[0], c[0] / c[1]))
for k in (4, 6, 8, 10):
    f = Ge(k, 1.5, np.cos(th)) / Ge(k, 1.5, 1.); a, c = val(f), val(-f); print('degree %d: +f: quotient %.1e, -f: quotient %.1e' % (k, a[0] / a[1], c[0] / c[1]))
