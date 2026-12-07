"""Debug: reproduce the apparent violation s_x > (1+T)/2 and recompute T by brute force."""
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
from scipy.optimize import minimize
from scipy.spatial import ConvexHull
import adversarial_B6 as A
from poly3_audit import Poly3

A.N = 6
rng = np.random.default_rng(1)


def brute_T(K, nom=4000, nt=2001):
    om = np.linspace(0, 2 * np.pi, nom, endpoint=False)
    W = np.stack([np.cos(om), np.sin(om)], 1)
    ts = np.linspace(0, 1, nt)
    wid = np.zeros((nt, nom))
    for i, t in enumerate(ts):
        Q = K.section(t)
        pr = Q @ W.T
        wid[i] = pr.max(0) - pr.min(0)
    # smallest maximizer per omega (with tolerance relative to max)
    mx = wid.max(0)
    tau = np.array([ts[np.argmax(wid[:, j] >= mx[j] * (1 - 1e-12) - 1e-15)] for j in range(nom)])
    return tau.max(), wid, ts, W


best = None
for r in range(6):
    z0 = np.concatenate([rng.normal(size=3 * A.N), rng.uniform(-4, 4, size=2)])
    res = minimize(A.obj_refined_s, z0, method="Nelder-Mead", options=dict(maxiter=3000, maxfev=3000))
    if best is None or res.fun < best.fun:
        best = res
z = best.x
K, s, c = A.quantities(z)
T = K.peak_time()
print("value s_x-(1+T)/2 =", -best.fun, " s_x =", s[0], " T(code) =", T)
P = A.build(z)
print("vertices (normalized):\n", P[K.hull.vertices])
Tb, wid, ts, W = brute_T(K)
print("T (brute force, 4000 directions, 2001 levels) =", Tb)
print("levels:", K.levels())
