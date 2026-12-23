# Curated by Paata Ivanisvili
# Hostile audit of Theorem 6 (N108, additions A2), evidence only.
# (1) Step 1, inequality (2.2), for the known solutions K (balls, oblique prisms), normalised by Pi^2 K = K, and random symmetric polytopes M.
# (2) Theorem 6 for pairs of known solutions (ellipsoids, oblique prisms), in both directions.   (3) the identity  int S(K,[-X,X];.) dS_L(X) = S(K, 2 Pi L; .)  for arbitrary polytopes K, L, tested against a body Q.
import numpy as np, itertools, math
from scipy.spatial import ConvexHull
rng = np.random.default_rng(6); unit = lambda v: v / np.linalg.norm(v, axis=-1, keepdims=True)
class Poly:                                                               # symmetric polytope by vertices; normals and areas
    def __init__(s, V):
        s.V = np.r_[V, -V]; H = ConvexHull(s.V); T = s.V[H.simplices]; s.n = H.equations[:, :3]; s.a = .5 * np.linalg.norm(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]), axis=1); s.vol = H.volume
    def h(s, U): return (np.atleast_2d(U) @ s.V.T).max(1)
    def hP(s, U): return .5 * np.abs(np.atleast_2d(U) @ s.n.T) @ s.a      # support function of the projection body
def prism(A):                                                             # A(C x [-1,1]) with a random centrally symmetric polygon C
    k = rng.integers(2, 6); g = rng.normal(size=(k, 2)); C = np.array([sum(e * q for e, q in zip(E, g)) for E in itertools.product((1, -1), repeat=int(k))]); return Poly(np.c_[C, np.ones(len(C))] @ A.T)
S = unit(rng.normal(size=(60000, 3))); S = np.r_[S, -S]
class Ell:
    def __init__(s, A): s.A = A; s.vol = 4 * math.pi / 3 * abs(np.linalg.det(A)); B = abs(np.linalg.det(A)) * np.linalg.inv(A).T; s.B = B
    def h(s, U): return np.linalg.norm(np.atleast_2d(U) @ s.A, axis=1)
    def hP(s, U): return math.pi * np.linalg.norm(np.atleast_2d(U) @ s.B, axis=1)
def meanlog(K, F, dual=False):                                            # mean of F with respect to the cone-volume measure of K (dual: of Pi K)
    if isinstance(K, Poly) and not dual: w = K.h(K.n) * K.a; return (w * F(K.n)).sum() / w.sum()
    if isinstance(K, Ell):                                                # cone-volume measure of A B: image of the uniform measure under u -> unit normal A^{-t} u
        A = K.B if dual else K.A; n = unit(S @ np.linalg.inv(A)); return F(n).mean()
def dualmean_prism(K, F):                                                 # Pi K of a zonotope-prism: facets from pairs of facet normals of K
    n, a = [], []
    for v, b in zip(K.n, K.a):                                            # merge normals
        for r in range(len(n)):
            if abs(n[r] @ v) > 1 - 1e-9: a[r] += b; break
        else: n.append(v); a.append(b)
    G = np.array(n) * (np.array(a) / 2)[:, None]; done = set(); N, W = [], []
    for i, j in itertools.combinations(range(len(G)), 2):
        if (i, j) in done: continue
        c = np.cross(G[i], G[j]); c /= np.linalg.norm(c); on = [k for k in range(len(G)) if abs(G[k] @ c) < 1e-9 * np.linalg.norm(G[k])]; done.update(itertools.combinations(on, 2))
        N.append(c); W.append(sum(4 * np.linalg.norm(np.cross(G[p], G[q])) for p, q in itertools.combinations(on, 2)) * np.abs(G @ c).sum())
    N, W = np.array(N), np.array(W); return (W * F(N)).sum() / W.sum()
def cst(K): return (3 * math.pi**2 / 4 if isinstance(K, Ell) else 8) * K.vol
low = [np.inf] * 4
for t in range(300):
    M = Poly(rng.normal(size=(rng.integers(3, 12), 3)) @ np.diag(np.exp(rng.normal(size=3) * .7))); A = rng.normal(size=(3, 3)); K = Ell(A) if t % 2 else prism(A); c = cst(K); s = c ** (-1 / 3)      # K' = s K, L' = s^2 Pi K
    lhs = meanlog(K, lambda n: np.log(M.h(n) / (s * K.h(n)))); G = lambda n: np.log(M.hP(n) / (s * s * K.hP(n))); rhs = .5 * (meanlog(K, G, dual=True) if t % 2 else dualmean_prism(K, G)); low[t % 2] = min(low[t % 2], lhs - rhs)
    N = Ell(rng.normal(size=(3, 3))) if rng.random() < .5 else prism(rng.normal(size=(3, 3))); low[2 + t % 2] = min(low[2 + t % 2], meanlog(K, lambda n: np.log(N.h(n) / K.h(n))) - math.log(cst(N) / c) / 3)
print('(1) smallest left minus right side of (2.2): prisms %.4f, ellipsoids %.4f' % (low[0], low[1])); print('(2) smallest left minus right side of Theorem 6: K prism %.4f, K ellipsoid %.4f' % (low[2], low[3]))
# (3): for a random body Q: 3V(K,Q,[-X,X]) = |(K+Q)|X| - |K|X| - |Q|X| (areas of projections), integrated dS_L(X), against 3V(K,Q,2 Pi L) from volumes of Minkowski sums
hull = lambda pts: ConvexHull(pts).volume; add = lambda P, Q: (P[:, None, :] + Q[None, :, :]).reshape(-1, 3); vert = lambda P: P[ConvexHull(P).vertices]; worst = 0
for t in range(6):
    K, L, Q = (Poly(rng.normal(size=(4, 3))) for _ in range(3)); KQ = Poly(vert(add(K.V, Q.V))); left = (L.a * (KQ.hP(L.n) - K.hP(L.n) - Q.hP(L.n))).sum(); n, a = [], []
    for v, b in zip(L.n, L.a):                                            # Pi L as a sum of segments [-g, g]
        for r in range(len(n)):
            if abs(n[r] @ v) > 1 - 1e-9: a[r] += b; break
        else: n.append(v); a.append(b)
    Z = np.zeros((1, 3))
    for g in np.array(n) * np.array(a)[:, None] / 2: Z = np.r_[Z - 2 * g, Z + 2 * g]                                                                                    # Z = 2 Pi L
    Z = vert(Z); k, q = vert(K.V), vert(Q.V); kq = vert(add(k, q)); right = .5 * (hull(add(kq, Z)) - hull(kq) - hull(add(k, Z)) - hull(add(q, Z)) + hull(k) + hull(q) + hull(Z)); worst = max(worst, abs(left / right - 1))
print('(3) largest relative error of the mixed volume identity: %.1e' % worst)
