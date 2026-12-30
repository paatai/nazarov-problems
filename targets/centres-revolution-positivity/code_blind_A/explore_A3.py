# Curated by Paata Ivanisvili
# Exploration for A3 (evidence only): maximize |s-c| / diam over convex polygons with prescribed area/diam^2.
import numpy as np
from scipy.optimize import minimize
from scipy.spatial import ConvexHull
rng = np.random.default_rng(3)

def centres(P):
    """P: vertices of a convex polygon, counterclockwise"""
    Q = np.roll(P, -1, 0); E = Q - P
    ang = np.arctan2(E[:, 1], E[:, 0])
    ext = (ang - np.roll(ang, 1) + np.pi) % (2 * np.pi) - np.pi      # exterior angle at P[i]
    s = (ext[:, None] * P).sum(0) / (2 * np.pi)
    cr = P[:, 0] * Q[:, 1] - Q[:, 0] * P[:, 1]
    A = cr.sum() / 2
    c = ((P + Q) * cr[:, None]).sum(0) / (6 * A)
    return s, c, A

def hull(P):
    return P[ConvexHull(P).vertices]

def diam(P):
    return np.sqrt(((P[:, None] - P[None]) ** 2).sum(-1).max())

def val(x, A0, full=False):
    P = x.reshape(-1, 2)
    try:
        H = hull(P)
    except Exception:
        return 1.0
    s, c, A = centres(H); D = diam(H)
    r = np.linalg.norm(s - c) / D; a = A / D ** 2
    if full: return r, a, H / D, s / D, c / D
    return -r + 20 * max(0, A0 - a)

if __name__ == '__main__':
    for A0 in (.02, .05, .1, .15, .2, .3, .4, .5):
        best = (1, None)
        for tr in range(14):
            n = rng.integers(3, 8)
            x = rng.random((n, 2)) * [1, max(.1, 3 * A0)]
            f = x.ravel()
            for rep in range(3):
                r = minimize(val, f, args=(A0,), method='Nelder-Mead', options=dict(maxiter=4000, maxfev=4000, xatol=1e-7, fatol=1e-10, adaptive=True)); f = r.x
            if r.fun < best[0]: best = (r.fun, r.x)
        r, a, H, s, c = val(best[1], A0, True)
        H = H - H[0]
        print('area/D^2 >=', A0, ': max |s-c|/D =', round(r, 5), ' deficit 1/6-r =', round(1 / 6 - r, 5), ' deficit/area', round((1 / 6 - r) / a, 4), 'vertices', len(H))
        print('     ', np.round(H, 3).tolist(), 's', np.round(s, 3), 'c', np.round(c, 3))
