# M(K) >= sum lam_j J_phi(tau_j) (Section 4) in R^3 with exact formulas (centroid, mean width from the edges, J by the closed form or quadrature); evidence only.
# The true r = (d+1)G/(d-1) is used (also r < 1, with s = min(.95, b'/(1-rho/d)) in function 2).  Random bodies and an adversarial descent of the difference.
import numpy as np, math
from scipy.spatial import ConvexHull
import test_formulas as F
rng = np.random.default_rng(5); d = 3; T = (np.arange(3000)+.5)/3000*np.pi-np.pi/2; ct, tt = np.cos(T), np.tan(T)
def centroid(P):
    H = ConvexHull(P); c0 = P[H.vertices].mean(0); V = P[H.simplices]-c0; w = np.abs(np.linalg.det(V)); return c0+(w[:, None]*V.sum(1)).sum(0)/4/w.sum(), H
def M3(P, H):                  # wbar/(2 gamma_3), gamma_3 = 1/2: sum of length * exterior angle / (4 pi)
    s = 0
    for f, nb in enumerate(H.neighbors):
        for j, g in enumerate(nb):
            if g > f: e = np.delete(H.simplices[f], j); s += np.linalg.norm(P[e[0]]-P[e[1]])*np.arccos(np.clip(H.equations[f, :3]@H.equations[g, :3], -1, 1))
    return s/(4*np.pi)
def clip(X): return X/np.maximum(np.linalg.norm(X, axis=1), 1)[:, None]
def diffs(Q, lam, X):
    Q = Q/np.linalg.norm(Q, axis=1)[:, None]; z = -(lam@Q); n = np.linalg.norm(z); p = np.r_[Q, [z/n]]; l = np.r_[lam, n]/(1+n); P = np.r_[p, clip(X)]; g, H = centroid(P); G = np.linalg.norm(g); M = M3(P, H); r = 2*G; bp = 2*r/3; tau = np.clip(p@(g/G), -1, 1); out = []
    F.S = min(.95, bp/(1-F.RHO/d))
    for f in (F.phi_sharp(d, r), F.phi_def(d, bp)[0]): out.append(M-sum(a*(ct*f(t+math.sqrt(1-t*t)*tt)).mean()*np.pi/4 for a, t in zip(l, tau)))
    return out, r, M
low = {0: [9, 9], 1: [9, 9]}; cnt = 0
for run in range(60):
    k = rng.integers(2, 5); lam = rng.dirichlet(np.ones(k-1)*3); Q = rng.normal(size=(k-1, 3)); X = rng.normal(size=(rng.integers(2, 7), 3))*np.r_[1, rng.choice([.05, .3, 1], 2)]
    if run % 3 == 0: Q = np.array([[0, 1., 0]]); lam = np.ones(1); X = np.c_[np.abs(X[:, 0])+.5, X[:, 1], X[:, 2]]
    try: v, r, M = diffs(Q, lam, X)
    except Exception: continue
    i = run % 2; st = .3
    for it in range(400):
        q = Q+st*.3*rng.normal(size=Q.shape)*rng.choice([0, .1, 1]); Y = X+st*rng.normal(size=X.shape)*rng.choice([.03, .3, 1])
        try: u, r1, M1 = diffs(q, lam, Y)
        except Exception: continue
        cnt += 1
        for j in (0, 1): low[int(r1 > 1)][j] = min(low[int(r1 > 1)][j], u[j])
        if u[i] < v[i]: Q, X, v = q, clip(Y), u
        else: st = max(st*.99, 3e-3)
print('d=3, %d bodies: smallest M(K)-sum lam J: function 1 %.5f, function 2 %.5f (r <= 1);  function 1 %.5f, function 2 %.5f (r > 1); all have to be >= 0' % (cnt, *low[0], *low[1]))
