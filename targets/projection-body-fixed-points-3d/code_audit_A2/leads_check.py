# Curated by Paata Ivanisvili
# Hostile audit of Section 4 (N108, additions A2), evidence only: independent test of two numerical leads for random symmetric polytopes in R^3.
# (1) |Pi K||(Pi K)^o| >= |K||K^o|;   (2) b(Pi K) <= b(K), b(K) = min over SL(3) of <h_{AK}>^3 / |K|.
import numpy as np, math, sys
from scipy.spatial import ConvexHull
from scipy.optimize import minimize
rng = np.random.default_rng(42)
def facets(V):                                                            # merged facets of a symmetric polytope: normals (one of each pair), areas, support numbers
    H = ConvexHull(V); T = V[H.simplices]; ar = .5 * np.linalg.norm(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]), axis=1); n, h = H.equations[:, :3], -H.equations[:, 3]; key = {}
    for v, a, b in zip(n, ar, h):
        i = np.argmax(np.abs(v) > 1e-7); s = 1 if v[i] > 0 else -1; k = tuple(np.round(s * v, 7)); key.setdefault(k, [s * v, 0., b]); key[k][1] += a / 2
    return np.array([q[0] for q in key.values()]), np.array([q[1] for q in key.values()]), np.array([q[2] for q in key.values()]), H.volume
def zonotope(g):                                                          # vertices of sum [-g_i, g_i]: sign vectors of generic directions next to all edges
    P = []
    for i in range(len(g)):
        for j in range(i):
            u = np.cross(g[i], g[j]); 
            if np.linalg.norm(u) < 1e-12: continue
            s = g @ u; on = np.abs(s) < 1e-9 * np.linalg.norm(u); base = np.sign(np.where(on, 0, s)) @ g; k = np.where(on)[0]; e = g[k]; a = e[0] / np.linalg.norm(e[0]); b = np.cross(u / np.linalg.norm(u), a); an = np.arctan2(e @ b, e @ a)
            for t in np.concatenate([an, an + np.pi]) + np.pi / 2 + 1e-5: w = np.cos(t) * a + np.sin(t) * b; P.append(base + np.sign(e @ w) @ e)
    P = np.array(P); P = np.r_[P, -P]; return P[ConvexHull(P).vertices]
def polar_volume(n, h): W = n / h[:, None]; return ConvexHull(np.r_[W, -W]).volume
U = rng.normal(size=(4000, 3)); U /= np.linalg.norm(U, axis=1)[:, None]
def b(V, vol):
    def f(p):
        S = np.array([[p[0], p[1], p[2]], [p[1], p[3], p[4]], [p[2], p[4], -p[0] - p[3]]]); w, Q = np.linalg.eigh(S); A = Q @ np.diag(np.exp(w)) @ Q.T; return np.log(((U @ A) @ V.T).max(1).mean())
    r = min((minimize(f, x0, method='BFGS', options={'gtol': 1e-7}) for x0 in (np.zeros(5), rng.normal(size=5) * .3)), key=lambda r: r.fun); return math.exp(3 * r.fun) / vol
lo, hi, cnt, kinds = np.inf, -np.inf, 0, {}
for t in range(1500):
    k = int(rng.integers(3, 12)); kind = t % 3; V = rng.normal(size=(k, 3))
    if kind == 1: V = np.c_[V[:, :2], np.where(rng.random(k) < .8, 1., .8)]                                                                                # close to prisms
    if kind == 2: V = V / np.linalg.norm(V, axis=1)[:, None]
    V = np.r_[V, -V]; n, a, h, vol = facets(V); G = n * a[:, None]; Z = zonotope(G); nz, az, hz, vz = facets(Z); r = vz * polar_volume(nz, hz) / (vol * polar_volume(n, h)); cnt += 1; kinds[kind] = min(kinds.get(kind, 9), r)
    if t < 90:
        q = b(Z, vz) / b(V[ConvexHull(V).vertices], vol); hi = max(hi, q)
print('(1) %d polytopes: smallest ratio of the volume products: general %.6f, close to prisms %.6f, inscribed in the sphere %.6f' % (cnt, kinds[0], kinds[1], kinds[2])); print('(2) 90 polytopes: largest b(Pi K)/b(K) = %.6f' % hi)
