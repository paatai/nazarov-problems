# Curated by Paata Ivanisvili
# Minimum of the reduced function Lambda of claim A3 on a grid (evidence only; the certificate is certify_A3.py).  mh in [x0,1], T=(1+mh)M,
# Lam = (2pi/3) mh^2/(1+mh) + (1-mh) c_sigma(M) - I(T,x0,M) + (pi/3)(D-1),  D = max(1, M, max(x0,1-x0) sqrt(1+sigma^2)),
# I(T,x0,M) = min_{lam>=0} { lam M + 2 int_0^{x0} gamma0(min(1, Bh(y)+lam)) dy },  Bh = monotone envelope of B on [0,x0].
import numpy as np
def gamma0(B):
    B = np.clip(B, 1e-9, 1); r = np.sqrt(1 / B - 1)
    return np.arctan(r) - np.sqrt(B * (1 - B))
b = lambda y: y - 1.5 * y * y
def I(T, x0, M, n=240):
    if x0 <= 0: return 0.
    y = (np.arange(n) + .5) / n * x0
    # finer near 0
    e = x0 * np.linspace(0, 1, n + 1) ** 2; y = (e[1:] + e[:-1]) / 2; w = np.diff(e)
    y2 = (1 - x0) / 2 if x0 > 1 / 3 else 1.
    Bh = 4 * np.pi / (3 * T) * np.where(y < y2, b(y), b(y2) if x0 > 1 / 3 else b(y))
    lam = np.r_[0, np.geomspace(.01, 1, 25)][:, None]
    return (lam[:, 0] * M + 2 * (gamma0(Bh[None] + lam) * w).sum(1)).min()
out = {}
for M in (.02, .05, .1, .2, .3, .4, .5, .6, .7, .8, .9, 1.0, 1.1, 1.2, 1.35, 1.5):
    res = (9,)
    for x0 in np.linspace(0, 1, 41):
        for mh in np.linspace(x0, 1, max(2, int(round((1 - x0) * 40)) + 1)):
            T = (1 + mh) * M; v = I(T, x0, M)
            s = np.r_[np.linspace(0, 1.5, 61), np.linspace(1.55, 4, 50)]
            D = np.maximum(np.maximum(max(1, M), max(x0, 1 - x0) * np.sqrt(1 + s * s)), np.sqrt(1 + np.maximum(0, s - M) ** 2))
            Vm = np.sqrt(D * D - 1) + D * D * np.arcsin(1 / D)
            L = 2 * np.pi / 3 * mh ** 2 / (1 + mh) + (1 - mh) * (np.arctan(s + M) - np.arctan(s)) - v + np.pi / 3 * (D - 1)
            j = L.argmin()
            if L[j] / M < res[0]: res = (L[j] / M, mh, s[j], x0, D[j], L[j], v)
    print('M', M, 'min Lam/M = %.4f' % res[0], ' at mh=%.3f sigma=%.2f x0=%.3f D=%.3f  Lam=%.4f I=%.4f' % res[1:], flush=True)
