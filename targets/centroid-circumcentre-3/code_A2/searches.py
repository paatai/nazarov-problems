# Curated by Paata Ivanisvili
"""Numerical evidence for Section 6 of constructor_A2.md (floating point, not used in the proofs).

(1) sup |g-o|/(mean width) in R^3 over polytopes conv(P u Y) in the unit ball, P = 2 antipodal or 4 contact points with 0 in conv P (so o = 0, R = 1);
(2) the inequality  mean width(conv{p_1..p_k,x}) >= sum lam_j * mean width(conv{p_j,-p_j,x})  for random configurations in R^3.
Usage: python3 searches.py [seconds for (1)]"""
import math
import sys
import time
import numpy as np
from scipy.optimize import minimize
from scipy.spatial import ConvexHull

rng = np.random.default_rng(3)


def ratio(X):
    H = ConvexHull(X); c = X[H.vertices].mean(0); T = X[H.simplices]; v = np.abs(np.linalg.det(T - c)); g = ((T.sum(1) + c) / 4 * v[:, None]).sum(0) / v.sum()
    N = H.equations[:, :3]; M = 0.0                                             # sum of edge length * exterior angle = 4 pi * mean width
    for i, (s, nb) in enumerate(zip(H.simplices, H.neighbors)):
        for k in range(3):
            if nb[k] > i: M += np.linalg.norm(X[s[(k + 1) % 3]] - X[s[(k + 2) % 3]]) * math.acos(max(-1, min(1, N[i] @ N[nb[k]])))
    return np.linalg.norm(g) * 4 * math.pi / M


def weights(P):
    A = np.vstack([P.T, np.ones(len(P))]); b = np.r_[np.zeros(P.shape[1]), 1]; l = np.linalg.lstsq(A, b, rcond=None)[0]
    return l if np.abs(A @ l - b).max() < 1e-9 and l.min() > 0 else None


def objective(z, k):
    z = z.reshape(-1, 3); P = z[:k] / np.linalg.norm(z[:k], axis=1)[:, None]
    if k == 2: P[1] = -P[0]
    elif weights(P) is None: return 0.0
    Y = z[k:] / np.maximum(np.linalg.norm(z[k:], axis=1), 1)[:, None]
    try: return -ratio(np.vstack([P, Y]))
    except Exception: return 0.0


def search(seconds):
    best = {2: 0.0, 4: 0.0}; t0 = time.time()
    while time.time() - t0 < seconds:
        k = int(rng.choice([2, 4])); z = rng.normal(size=(k + rng.integers(3, 8), 3))
        if rng.random() < .6: z *= [1, rng.choice([.05, .3, 1]), rng.choice([.05, .3, 1])]
        r = minimize(objective, z.ravel(), args=(k,), method="Nelder-Mead", options=dict(maxiter=2500, fatol=1e-7, xatol=1e-5, adaptive=True)); best[k] = max(best[k], -r.fun)
    print("(1) R^3, largest |g-o|/(mean width): antipodal contact points %.4f, four contact points %.4f   (kappa_3 = 0.5)" % (best[2], best[4]))


def inequality(trials=1500, N=40000):
    k = np.arange(N) + .5; z = 1 - 2 * k / N; ph = np.pi * (1 + 5 ** .5) * k; r = np.sqrt(1 - z * z); U = np.c_[r * np.cos(ph), r * np.sin(ph), z]; U = np.vstack([U, -U])
    worst = math.inf; n = 0
    while n < trials:
        if n % 6 == 0: P = np.array([[1, 0, 0], [-1, 0, 0], [-1, 0, 0]]) + rng.choice([.05, .2, .5]) * rng.normal(size=(3, 3)) * [0, 1, 0]
        elif n % 2: P = rng.normal(size=(4, 3))
        else: P = np.c_[rng.normal(size=(3, 2)), np.zeros(3)]
        P = P / np.linalg.norm(P, axis=1)[:, None]; l = weights(P)
        if l is None: continue
        x = rng.normal(size=3); x *= rng.random() ** (1 / 3) / np.linalg.norm(x)
        if rng.random() < .3: x = P[rng.integers(len(P))] * rng.uniform(.3, 1)
        A = U @ P.T; X = U @ x; d = np.maximum(X, A.max(1)).mean() - sum(w * np.maximum(X, np.abs(A[:, j])).mean() for j, w in enumerate(l)); worst = min(worst, 2 * d); n += 1
    print("(2) smallest difference of the two sides over %d configurations: %.5f (has to be >= 0)" % (trials, worst))


if __name__ == "__main__":
    inequality(); search(float(sys.argv[1]) if len(sys.argv) > 1 else 60)
