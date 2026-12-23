# Curated by Paata Ivanisvili
# Near the cube: m4(x) = int^4 m(x;v1..v4) dN^4 = (3/16)(8|K| h_K(x) - h_{Pi^2 K}(x)) for three clusters of size eps
# around e1, e2, e3. Claim used in Section 5: m4 is of first order in eps for generic x, of second order at x = e_k,
# and W(N) = int^6 m dN^6 is of second order.
import numpy as np, itertools
rng = np.random.default_rng(5); n = 4
base = [rng.standard_normal((n, 3)) for _ in range(3)]
def gens(eps):
    V = []
    for k in range(3):
        P = eps * base[k]; P[:, k] = 0; P = P - P.mean(0); P[:, k] = 1; V += list(P / n)
    return np.array(V)
def pg(V): return np.array([4 * np.cross(V[i], V[j]) for i, j in itertools.combinations(range(len(V)), 2)])
def vol(V): return 8 * sum(abs(np.linalg.det(V[list(t)])) for t in itertools.combinations(range(len(V)), 3))
def pivol(V):                                   # |Pi K| = (1/3) sum over facets h * area
    G = pg(V); tot = 0                          # facets of Pi K have normals a x b; use |Pi K| = V1(K, Pi^2 K)
    for i, j in itertools.combinations(range(len(V)), 2):
        u = np.cross(V[i], V[j]); tot += 2 * 4 * h2(u, V)       # facet pairs of K, area 4|u|
    return tot / 3
def h2(x, V):
    G = pg(V); s = 0
    for g in G: s += np.abs(np.cross(g, G) @ x).sum()
    return 2 * s                                # h_{Pi^2K}(x) = 4 * sum_{i<j} |x.(g_i x g_j)|
for eps in (.1, .05, .025, .0125):
    V = gens(eps); K = vol(V); f = lambda x: 3 / 16 * (8 * K * np.abs(V @ x).sum() - h2(x, V))
    g = [f(np.array(s) * np.array([1, .8, .6])) for s in ((1, 1, 1), (1, -1, 1), (1, 1, -1), (-1, 1, 1))]
    e = [f(np.eye(3)[k]) for k in range(3)]; w = 9 / 64 * (8 * K * K - pivol(V))
    print("eps=%.4f  generic/eps: %s   e_k/eps^2: %s   W/eps^2: %.4f" % (eps, np.round(np.array(g) / eps, 4), np.round(np.array(e) / eps ** 2, 3), w / eps ** 2))
