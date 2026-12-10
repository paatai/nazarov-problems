"""Explore min of the centred-cube transport density rho over deep cells (Riemann-sum proxy for the continuum)."""
import numpy as np, json, sys
from centered_transport import rho_centered

def refine(V, K):
    for ax in range(V.ndim):
        V = np.repeat(V, K, axis=ax)
    return V

def stats(V, K, name, D0s=(1, 8, 16)):
    W = refine(V, K)
    rho, d = rho_centered(W)
    out = dict(name=name, n=V.ndim, coarse_shape=V.shape, K=K)
    for D0 in D0s:
        m = W & (d >= D0)
        if m.any():
            out[f"min_d>={D0}"] = round(float(rho[m].min()), 4)
    return out

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
res = []
# 2D: two-hole square V(32,6,1), Swiss cheese, random
def two_holes(L, g, h, n=2):
    V = np.ones((L,) * n, bool)
    r = (L - h) // 2
    c1 = (L - g) // 2 - h; c2 = c1 + h + g
    idx1 = [slice(r, r + h)] * (n - 1) + [slice(c1, c1 + h)]
    idx2 = [slice(r, r + h)] * (n - 1) + [slice(c2, c2 + h)]
    V[tuple(idx1)] = False; V[tuple(idx2)] = False
    return V
res.append(stats(two_holes(32, 6, 1), 8, "2D two-hole 32,6,1"))
for t in range(3):
    V = rng.random((24, 24)) < 0.85
    res.append(stats(V, 8, f"2D random p=.85 #{t}"))
for t in range(3):
    V = rng.random((10, 10, 10)) < 0.85
    res.append(stats(V, 6, f"3D random p=.85 #{t}"))
res.append(stats(two_holes(16, 4, 1, 3), 6, "3D two-hole 16,4,1"))
for t in range(2):
    V = rng.random((6, 6, 6, 6)) < 0.9
    res.append(stats(V, 4, f"4D random p=.9 #{t}", D0s=(1, 8, 12)))
res.append(stats(np.ones((5,)*4, bool), 6, "4D cube", D0s=(1, 8, 12)))
for r in res:
    print(json.dumps(r))
