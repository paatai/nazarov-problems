# Convex polytopes: volume, centroid, an incentre (LP), circumball (Welzl), Steiner point in the plane.
import numpy as np
from scipy.spatial import ConvexHull
from scipy.optimize import linprog

def centroid(P):
    H = ConvexHull(P, qhull_options='QJ'); c = P[H.vertices].mean(0); V = 0; G = 0
    for s in H.simplices:
        M = P[s]-c; v = abs(np.linalg.det(M)); V += v; G = G+v*(c+P[s].sum(0))/(P.shape[1]+1)
    return G/V, V, H

def incentre(H):
    A = H.equations[:, :-1]; b = -H.equations[:, -1]; n = np.linalg.norm(A, axis=1); d = A.shape[1]
    r = linprog(np.r_[np.zeros(d), -1], A_ub=np.c_[A, n], b_ub=b, bounds=[(None, None)]*d+[(0, None)], method='highs')
    return r.x[:d], r.x[d]

def _ball(S):
    S = np.array(S); 
    if len(S) == 1: return S[0], 0.0
    A = S[1:]-S[0]; 
    x = np.linalg.lstsq(2*A@A.T, (A*A).sum(1), rcond=None)[0]@A
    return S[0]+x, np.linalg.norm(x)

def circumball(P, rng=np.random.default_rng(0)):
    P = np.asarray(P); d = P.shape[1]; idx = rng.permutation(len(P)); L = list(P[idx])
    def welzl(n, S):
        c, r = _ball(S) if S else (np.zeros(d), -1.0)
        if len(S) == d+1: return c, r
        i = 0
        while i < n:
            p = L[i]
            if r < 0 or np.linalg.norm(p-c) > r*(1+1e-12)+1e-13:
                c, r = welzl(i, S+[p])
                L.insert(0, L.pop(i))
            i += 1
        return c, r
    return welzl(len(L), [])

def gauge_difference_body(P, z):
    """max over unit v of <z,v>/w_K(v)  = min{l : z in l(K-K)}"""
    m, d = P.shape
    r = linprog(np.r_[np.ones(m), np.zeros(m)], A_eq=np.r_[np.c_[P.T, -P.T], [np.r_[np.ones(m), -np.ones(m)]]], b_eq=np.r_[z, 0], bounds=[(0, None)]*(2*m), method='highs')
    return r.fun

def diam(P):
    D = P[:, None]-P[None]; return np.sqrt((D**2).sum(-1).max())
