"""Numerical check of the formulas C2, C3 and of the exact formula (3.2) of the report (evidence only)."""
import numpy as np
from itertools import product
from scipy.spatial import ConvexHull
rng = np.random.default_rng(1)

def hull_data(P):
    """volume and S_K as a list of vectors area(F) n_F"""
    H = ConvexHull(P); out = {}
    for s, eq in zip(H.simplices, H.equations):
        a, b, c = P[s]; ar = 0.5 * np.linalg.norm(np.cross(b - a, c - a)); key = tuple(np.round(eq[:3], 6))
        old = out.get(key, (eq[:3], 0)); out[key] = (old[0], old[1] + ar)
    return H.volume, np.array([k * v for k, v in out.values()])

def proj_support(S, x):          # h_{Pi K}(x) = 1/2 int |x.n| dS_K
    return 0.5 * np.sum(np.abs(S @ x))

def zonotope_vertices(G):        # sum of the segments [-g, g]
    return np.array([np.sum(np.array(e)[:, None] * G, 0) for e in product((-1, 1), repeat=len(G))])

def second_projection(P):
    """|K| and the function h_{Pi^2 K}, computed from convex hulls"""
    vol, S = hull_data(P)
    G = []                       # generators of Pi K : one per pair of opposite facets
    for v in S:
        if not any(np.linalg.norm(np.cross(v, g)) < 1e-7 * np.linalg.norm(v) * np.linalg.norm(g) for g in G): G.append(v)
    G = np.array(G)
    N = np.array([np.cross(a, b) for i, a in enumerate(G) for b in G[i + 1:]])   # Pi of the zonotope with generators G: 4 sum_{i<j} |x.(g_i x g_j)|
    return vol, lambda x: 4 * np.sum(np.abs(N @ x))

det = lambda a, b, c: np.dot(a, np.cross(b, c))
for trial in range(3):
    V = rng.normal(size=(5, 3)); x = rng.normal(size=3); n = len(V)
    vol, h2 = second_projection(zonotope_vertices(V))
    f1 = 4 / 3 * sum(abs(det(V[i], V[j], V[k])) for i in range(n) for j in range(n) for k in range(n))
    f2 = f3 = 0
    for i, j, k, l in product(range(n), repeat=4):
        a, b, c, d = V[i], V[j], V[k], V[l]
        f2 += 8 * abs(x @ np.cross(np.cross(a, b), np.cross(c, d)))
        q = np.array([(x @ a) * det(b, c, d), -(x @ b) * det(a, c, d), (x @ c) * det(a, b, d), -(x @ d) * det(a, b, c)])
        assert abs(q.sum()) < 1e-9
        if (q > 1e-12).sum() == 2 and (q < -1e-12).sum() == 2: f3 += 16 / 3 * np.abs(q).min()
    hK = np.sum(np.abs(V @ x))
    print('C2: |K| %.10f %.10f   h_{Pi^2K} %.8f %.8f   8|K|h_K - h_{Pi^2K} %.8f %.8f' % (vol, f1, h2(x), f2, 8 * vol * hK - h2(x), f3))

def section_mean_area(P, x, m=6000):
    """4 V_2(int K_x(t) dt), K = conv P, x a unit vector; support function of the integral by the midpoint rule"""
    H = ConvexHull(P); A, b = H.equations[:, :3], -H.equations[:, 3]
    e = np.linalg.svd(x[None])[2][1:]; T = np.max(P @ x); ts = (np.arange(m) + .5) / m * 2 * T - T
    dirs = np.linspace(0, np.pi, 1441)[:-1]; U = np.c_[np.cos(dirs), np.sin(dirs)]; h = np.zeros(len(U))
    E = [(P[i], P[j]) for s in H.simplices for i, j in ((s[0], s[1]), (s[1], s[2]), (s[2], s[0]))]
    p0 = np.array([a for a, _ in E]); p1 = np.array([c for _, c in E]); s0, s1 = p0 @ x, p1 @ x
    for t in ts:
        sel = (s0 - t) * (s1 - t) < 0; lam = ((t - s0[sel]) / (s1[sel] - s0[sel]))[:, None]
        Q = (p0[sel] + lam * (p1[sel] - p0[sel])) @ e.T
        h += np.max(Q @ U.T, axis=0) * 2 * T / m
    # area of the planar body with support function h (even, period pi): intersection of half-planes
    from scipy.spatial import HalfspaceIntersection
    HS = np.r_[np.c_[U, -h], np.c_[-U, -h]]
    return 4 * ConvexHull(HalfspaceIntersection(HS, np.zeros(2)).intersections).volume

for trial in range(3):
    P = rng.normal(size=(7, 3)); P = np.r_[P, -P]; x = rng.normal(size=3); x /= np.linalg.norm(x)
    vol, h2 = second_projection(P)
    print('C3 (K not a zonoid): h_{Pi^2K}(x) = %.5f    4 V_2(int K_x) = %.5f' % (h2(x), section_mean_area(P, x)))

# formula (3.2)
worst = 0
for _ in range(1000):
    o = rng.normal(size=2) * .1; r = rng.random(); at, bt = rng.normal(size=(2, 2)); a, b = o + r * at, o + r * bt
    w, wh = rng.normal(size=(2, 2)); s, sh = rng.normal(size=2) * .3
    p, q, v, vh = np.r_[a, 1], np.r_[b, 1], np.r_[w, s], np.r_[wh, sh]
    z = np.cross(np.cross(p, v), np.cross(q, vh)); wo, who = w - o * s, wh - o * sh
    M = np.linalg.inv(np.c_[wo, who]); xa, ya = M @ at; xb, yb = M @ bt; D = wo[0] * who[1] - wo[1] * who[0]
    z3 = D * (1 - s * r * xa - sh * r * yb + s * sh * r * r * (xa * yb - ya * xb))
    zz = D * (xb * (1 - s * r * xa - sh * r * ya) * wo + ya * (1 - s * r * xb - sh * r * yb) * who)
    worst = max(worst, abs(z3 - z[2]), np.max(np.abs(zz - (z[:2] - o * z[2]) / r)))
print('formula for z: largest error', worst)
