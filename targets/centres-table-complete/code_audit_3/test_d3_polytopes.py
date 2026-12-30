# Curated by Paata Ivanisvili
# N121, audit 3: both theorems for d=3 on polytopes (floating point, not a proof).  Exact formulas: w = sum(length*exterior angle)/(4 pi), s = sum(vertex*solid angle of the normal cone)/(4 pi),
# centroid and boundary centroid from the facets, smallest ball by Welzl's method.  Ratios: r1 = |c-o|/w (claim < 1/2), r2 = |s-c(bd)|/w (claim < 1/3).  Usage: seed, seconds
import sys, time, numpy as np
from scipy.spatial import ConvexHull, QhullError
rng = np.random.default_rng(int(sys.argv[1])); Tmax = float(sys.argv[2])
def ball(P):                                              # smallest ball
    def circ(S):
        if len(S) == 0: return np.zeros(3), -1.
        A = np.array(S); 
        if len(A) == 1: return A[0], 0.
        B = A[1:]-A[0]; x = np.linalg.lstsq(2*B @ B.T, (B*B).sum(1), rcond=None)[0]; c = A[0]+x @ B; return c, np.linalg.norm(c-A[0])
    P = [p for p in rng.permutation(P)]; c, r = circ(P[:1])
    def rec(Q, S):
        c, r = circ(S)
        if len(S) == 4: return c, r
        for i, p in enumerate(Q):
            if np.linalg.norm(p-c) > r+1e-12: c, r = rec(Q[:i], S+[p])
        return c, r
    return rec(P, [])
def data(P):
    H = ConvexHull(P); T = H.simplices; N = H.equations[:, :3]; A = P[T]; m = P[H.vertices].mean(0); cr = np.cross(A[:, 1]-A[:, 0], A[:, 2]-A[:, 0]); ar = np.linalg.norm(cr, axis=1)/2; g = A.mean(1); S = ar.sum(); cb = (ar[:, None]*g).sum(0)/S
    hgt = -(H.equations[:, 3]+N @ m); vol = ar*hgt/3; c = (vol[:, None]*(m+.75*(g-m))).sum(0)/vol.sum(); w = 0.; adj = {}
    for i in range(len(T)):
        for k in range(3):
            j = H.neighbors[i, k]; e = [T[i, (k+1) % 3], T[i, (k+2) % 3]]
            if j > i: w += np.linalg.norm(P[e[0]]-P[e[1]])*np.arctan2(np.linalg.norm(np.cross(N[i], N[j])), N[i] @ N[j])
            adj.setdefault(e[0], {})[i] = adj.get(e[0], {}).get(i, [])+[j]; adj.setdefault(e[1], {})[i] = adj.get(e[1], {}).get(i, [])+[j]
    s = np.zeros(3); tot = 0.
    for v, ring in adj.items():
        i0 = next(iter(ring)); order = [i0]; prev = None; cur = i0
        while True:
            a, b = ring[cur]; nx = a if a != prev else b; 
            if nx == i0 and len(order) > 1 or len(order) > len(ring): break
            order.append(nx); prev, cur = cur, nx
        om = 0.; q = N[order]
        for a, b in zip(q[1:-1], q[2:]): om += 2*np.arctan2(q[0] @ np.cross(a, b), 1+q[0] @ a+a @ b+b @ q[0])
        s += abs(om)*P[v]; tot += abs(om)
    if abs(tot-4*np.pi) > 1e-6: return None
    return c, cb, s/tot, w/4/np.pi, P[H.vertices]
def ratios(P):
    try: d = data(P)
    except (QhullError, ValueError): return None
    if d is None: return None
    c, cb, s, w, V = d; o, r = ball(V); return np.linalg.norm(c-o)/w, np.linalg.norm(s-cb)/w
cube = np.array([[i, j, k] for i in (0, 1) for j in (0, 1) for k in (0, 1)], float); d = data(cube+1e-9*rng.normal(size=(8, 3))); print("cube: w %.6f (1.5), c %s, cb %s, s %s" % (d[3], d[0].round(5), d[1].round(5), d[2].round(5)))
cone = lambda n, eta, h=1.: np.vstack([[0, 0, h], np.c_[eta*np.cos(2*np.pi*np.arange(n)/n), eta*np.sin(2*np.pi*np.arange(n)/n), np.zeros(n)]])
for eta in (.3, .1, .03, .01): print("cone eta %.2f: |c-o|/w %.6f, |s-cb|/w %.6f" % ((eta,)+ratios(cone(40, eta))))
best = [0, 0]; cnt = 0; t0 = time.time()
while time.time()-t0 < Tmax:
    which = rng.integers(2); n = rng.integers(4, 14); P = rng.normal(size=(n, 3))*10**rng.uniform(-1.3, .3, 3) if rng.random() < .6 else cone(rng.integers(3, 12), 10**rng.uniform(-1.5, 0))+.05*rng.normal(size=(1, 3)); r = ratios(P)
    if r is None: continue
    f = r[which]; h = .3
    for _ in range(150):
        Q = P+h*np.abs(P-P.mean(0)).max(0)*rng.normal(size=P.shape)*(rng.random(P.shape[0])[:, None] < .4); r = ratios(Q); cnt += 1
        if r is None: continue
        best = [max(best[0], r[0]), max(best[1], r[1])]
        if r[which] > f: P, f = Q, r[which]; h = min(.5, h*1.4)
        else: h = max(1e-3, h*.94)
print("%d polytopes: largest |c-o|/w = %.6f (<1/2), largest |s-c(bd)|/w = %.6f (<1/3)" % (cnt, best[0], best[1]))
