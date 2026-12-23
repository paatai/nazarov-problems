"""Curated by Paata Ivanisvili
(1) rigorous: the lens O lies in the chart {0 <= lambda <= 1/2}: lambda <= h m (1+m^2) < 1/2; and phi_c < 0.66 (used for the bound of (phi/sin phi)').
(2) evidence: centroids of random bodies in R^3 with balanced contact points, and of thin wedges near the extremal family; all distances must be < c_3 = 0.597082...
"""
import numpy as np
from scipy.spatial import ConvexHull, Delaunay
from verify_A import H_, M_, FC, fl, h
from flint import arb
assert H_*M_*(1+M_*M_) < arb(1)/2 and FC < arb("0.66"); print("h m (1+m^2) =", (H_*M_*(1+M_*M_)).str(12), " phi_c =", FC.str(12))
rng = np.random.default_rng(7)
def centroid(P):
    T = Delaunay(P); S = P[T.simplices]; v = np.abs(np.linalg.det(S[:, 1:]-S[:, :1])); return (S.mean(1)*v[:, None]).sum(0)/v.sum()
best = 0
for _ in range(4000):
    k = rng.integers(2, 5); Q = rng.normal(size=(k, 3)); Q /= np.linalg.norm(Q, axis=1)[:, None]
    if k == 2: Q[1] = -Q[0]
    elif k == 3: a = rng.uniform(0, np.pi, 2); e = np.linalg.qr(rng.normal(size=(3, 3)))[0]; t = [0, np.pi-a[0]*.5, np.pi+a[1]*.5]; Q = np.array([np.cos(s)*e[0]+np.sin(s)*e[1] for s in t])
    else:
        w = np.linalg.solve(np.vstack([Q.T, np.ones(4)]), [0, 0, 0, 1.])
        if w.min() <= 0: continue
    v = np.linalg.qr(rng.normal(size=(3, 3)))[0][0]; X = rng.normal(size=(60, 3)); X = X/np.linalg.norm(X, axis=1)[:, None]*rng.uniform(.6, 1, 60)[:, None]; X = X[X@v > rng.uniform(.3, .9)]
    if len(X) < 3: continue
    best = max(best, np.linalg.norm(centroid(np.vstack([Q, X]))))
print("random bodies: largest |g - o| = %.4f" % best)
hh = fl(h); out = []
for eps in (.5, .2, .05, .01):                                  # wedge conv(+-p, {t >= h, |z| <= eps t} cap B), d = 3
    f = np.linspace(np.arcsin(hh), np.pi-np.arcsin(hh), 400); L = [(np.cos(a)*c, np.sin(a)*c, s*eps*np.sin(a)*c) for a in f for s in (-1, 1) for c in [1/np.sqrt(1+(eps*np.sin(a))**2)]]; out.append((eps, round(float(np.linalg.norm(centroid(np.vstack([[[1, 0, 0], [-1, 0, 0]], L])))), 6)))
print("wedges of opening eps: |g - o| =", out, "; c_3 = %.6f" % (.75*hh))
