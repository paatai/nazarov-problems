# Curated by Paata Ivanisvili
# Hostile audit of N069, three points: exactly isosceles triangles (probability zero, excluded in Theorem 1). Evidence only.
#  Apex a_1 at the north pole, legs theta, apex angle phi. The great circle through a_1 and the midpoint of the base is invariant.
#  A saddle p on it with g_1 > g_2 = g_3 has its descending separatrices along the circle; if the one that leaves a_1 meets no point
#  of A, it is a saddle connection. Then the triangle is perturbed (legs theta, theta +- 1e-6) and the zero graph is computed on both sides.
import numpy as np, sys
from three_check import critical, end, X
rng = np.random.default_rng(6903)
def tri(th, ph, d=0.0):
    return np.array([[0, 0, 1], [np.sin(th), 0, np.cos(th)], [np.sin(th + d) * np.cos(ph), np.sin(th + d) * np.sin(ph), np.cos(th + d)]])
def graph(A):
    P = critical(A); ed = []; M = 0
    if len(P) not in (3, 5): return None
    for p in P:
        c = A @ p; g = np.sqrt((1 + c) / (1 - c)); u = A - c[:, None] * p; u /= np.linalg.norm(u, axis=1)[:, None]; v = g[:, None] * u
        e = u[0]; f = np.cross(p, e); w = (v @ e) + 1j * (v @ f); W = (w ** 2).sum()
        if abs(W) < 3: M += 1; continue
        xi = np.sqrt(W / abs(W)); xi = xi.real * e + xi.imag * f; h = 1e-6 * min(1, np.linalg.norm(A - p, axis=1).min()); E = []
        for sg in (1, -1):
            y = p + sg * h * xi; E.append(end(A, y / np.linalg.norm(y)))
        ed.append(tuple(sorted(E)))
    return M, tuple(sorted(ed))
tot = conn = 0; stats = {}
for _ in range(int(sys.argv[1]) if len(sys.argv) > 1 else 200):
    th = np.arccos(rng.uniform(-1, 1)); ph = rng.uniform(0.05, np.pi - 0.05); A = tri(th, ph); P = critical(A)
    base = 2 * np.sin(th) * np.sin(ph / 2); leg = 2 * np.sin(th / 2)
    if len(P) not in (3, 5) or abs(base - leg) < 1e-3: continue
    n = A[1] - A[2]; n /= np.linalg.norm(n); axis = [p for p in P if abs(n @ p) < 1e-7]; c1 = False
    for p in axis:
        c = A @ p; g = np.sqrt((1 + c) / (1 - c))
        if g @ g > 3 and g[0] > g[1] and 2 * (g[0] ** 2 - g[1] ** 2) > 3: c1 = True          # |W| = 2(g_1^2-g_2^2) > 3: saddle, descending along the circle
    tot += 1; conn += c1; gp, gm = graph(tri(th, ph, 1e-6)), graph(tri(th, ph, -1e-6))
    key = ('base shorter' if base < leg else 'base longer', 'saddle connection' if c1 else 'no connection on the axis', 'M=%s' % (gp and gp[0]), 'same zero graph on both sides' if gp == gm else 'zero graph changes', str(gp and gp[1]), str(gm and gm[1]))
    stats[key] = stats.get(key, 0) + 1
print("isosceles triangles:", tot, " with a saddle connection:", conn)
for k in sorted(stats): print("  ", stats[k], " | ".join(k))
