# Curated by Paata Ivanisvili
# Test of the reduction in A3 on random convex polygons: width 1 in direction e_1,
#   2 pi (1/6 - (s_1 - c_1)) >= (2pi/3) mh^2/(1+mh) + (1-mh) c_sigma(M) - I((1+mh)M, x0, M),   diam >= D(M,x0,sigma),
# and the final claim |s-c| < diam/6.     (evidence only)
import numpy as np, importlib.util, io, contextlib
src = open('certify_A3.py').read().replace('\nmain()\n', '\n'); ns = {}; exec(compile(src, 'c', 'exec'), ns); I_up = ns['I_up']
from explore_A3 import centres, hull, diam
rng = np.random.default_rng(11)
def side(H):
    """upper and lower boundary functions of the polygon H as arrays on the union of abscissas"""
    X = np.unique(np.round(H[:, 0], 12)); n = len(H)
    up = np.full(len(X), -np.inf); lo = np.full(len(X), np.inf)
    for i in range(n):
        a, b = H[i], H[(i + 1) % n]
        l, r = (a, b) if a[0] <= b[0] else (b, a)
        k = (X >= l[0] - 1e-12) & (X <= r[0] + 1e-12)
        if r[0] - l[0] < 1e-11: ys = [l[1], r[1]]; up[k] = np.maximum(up[k], max(ys)); lo[k] = np.minimum(lo[k], min(ys)); continue
        y = l[1] + (r[1] - l[1]) * (X[k] - l[0]) / (r[0] - l[0]); up[k] = np.maximum(up[k], y); lo[k] = np.minimum(lo[k], y)
    return X, up, lo
worst = 9; wD = 9; wr = 0; cnt = 0; smallest = 9
for it in range(60000):
    n = rng.integers(3, 14)
    P = rng.random((n, 2)); mode = it % 4
    if mode == 1: P[:, 0] = P[:, 0] ** 3
    if mode == 2: t = rng.random(n) * 2 * np.pi; P = np.c_[np.cos(t), np.sin(t)] * (.6 + .4 * rng.random((n, 1)))
    P[:, 1] *= np.exp(rng.normal() * 1.2)
    P[:, 1] += rng.normal() * P[:, 0]
    if rng.random() < .5: P[:, 0] *= -1
    try: H = hull(P)
    except Exception: continue
    H = H - H[H[:, 0].argmin()]; H = H / np.ptp(H[:, 0])
    s, c, A = centres(H)
    if A < 1e-4: continue
    d = diam(H); wr = max(wr, np.linalg.norm(s - c) / d)
    X, up, lo = side(H); l = up - lo; i0 = l.argmax(); M = l[i0]; x0 = X[i0]
    su = np.diff(up) / np.diff(X); sl = np.diff(lo) / np.diff(X)
    a = max(su[i0] if i0 < len(su) else -np.inf, sl[i0 - 1] if i0 > 0 else -np.inf)      # sigma in [max(g+'(x0+), g-'(x0-)), min(g+'(x0-), g-'(x0+))]
    b = min(su[i0 - 1] if i0 > 0 else np.inf, sl[i0] if i0 < len(sl) else np.inf)
    sg = abs(np.clip(0, a, b))
    right = (0.5 * (l[1:] + l[:-1]) * np.diff(X))[i0:].sum()
    mh = 2 * right / M - 1 + 2 * x0
    T = 2 * A
    assert -1e-9 <= mh - x0 and mh <= 1 + 1e-9 and T <= (1 + mh) * M + 1e-9
    LB = 2 * np.pi / 3 * mh ** 2 / (1 + mh) + (1 - mh) * (np.arctan(sg + M) - np.arctan(sg)) - I_up(np.array([(1 + mh) * M]), np.array([x0]), np.array([M]))[0]
    lhs = 2 * np.pi * (1 / 6 - (s[0] - c[0]))
    r = np.sqrt(1 + sg ** 2); Dl = max(1, M, (1 - x0) * r, x0 * r, np.sqrt(1 + max(0, sg - M) ** 2))
    worst = min(worst, lhs - LB); wD = min(wD, d - Dl); cnt += 1; smallest = min(smallest, (LB + np.pi / 3 * (Dl - 1)) / M)
print('polygons', cnt, ' min(lhs-LB) =', worst, ' min(diam - D_low) =', wD, ' max |s-c|/diam =', wr, ' min Lam/M =', smallest)
