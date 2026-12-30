# Curated by Paata Ivanisvili
# N213, D1, blind reconstruction: the double precision maximisers of |E F(f)|^2/(kappa^2 Var|f|^q) exceeded 1 by about 4e-7.
# Here every maximiser is evaluated again with 60 digits (the mean of f is removed again in high precision).
import numpy as np, mpmath as mp
from scipy.optimize import minimize
mp.mp.dps = 60
rng = np.random.default_rng(7)
def dbl(z, n, d, q, k, cut):
    w = np.exp(z[:n] - z[:n].max()); w = w / w.sum()
    f = z[n:].reshape(n, d); f = f - w @ f
    r = np.sqrt((f * f).sum(1)); s = r.max()
    if s == 0: return 0.0
    f = f / s; r = r / s
    v = w @ r ** (2 * q) - (w @ r**q) ** 2
    if v < cut: return 0.0
    g = f * np.where(r > 0, r, 1.0)[:, None] ** (q - 1)
    return float(((w @ g) ** 2).sum() / (k * k * v))
def exact(z, n, d, p):
    q = mp.mpf(p) / 2; k = 1 - 2 / mp.mpf(p)
    w = [mp.exp(mp.mpf(float(x))) for x in z[:n]]; W = sum(w); w = [x / W for x in w]
    f = [[mp.mpf(float(x)) for x in row] for row in z[n:].reshape(n, d)]
    m = [sum(w[i] * f[i][j] for i in range(n)) for j in range(d)]
    f = [[f[i][j] - m[j] for j in range(d)] for i in range(n)]
    r = [mp.sqrt(sum(x * x for x in row)) for row in f]
    EF = [sum(w[i] * (r[i] ** (q - 1) if r[i] > 0 else 0) * f[i][j] for i in range(n)) for j in range(d)]
    v = sum(w[i] * r[i] ** (2 * q) for i in range(n)) - sum(w[i] * r[i] ** q for i in range(n)) ** 2
    return sum(x * x for x in EF) / (k * k * v)
for p in (2.01, 2.2, 2.5, 3.0, 4.0, 5.0, 7.0, 10.0, 25.0):
    q, k = p / 2, 1 - 2 / p
    bd, be, gap = 0.0, mp.mpf(0), None
    for s in range(60):
        n, d = int(rng.integers(2, 6)), int(rng.integers(1, 4))
        r = minimize(lambda z: -dbl(z, n, d, q, k, 1e-9), rng.normal(size=n + n * d), method="Nelder-Mead", options=dict(maxiter=4000, xatol=1e-10, fatol=1e-13))
        if r.fun == 0: continue
        e = exact(r.x, n, d, p); bd = max(bd, -r.fun); be = max(be, e)
    print("p=%5.2f  double: %.9f   60 digits: 1 - %s" % (p, bd, mp.nstr(1 - be, 4)), flush=True)
