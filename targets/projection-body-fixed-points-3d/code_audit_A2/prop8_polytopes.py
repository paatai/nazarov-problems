# Curated by Paata Ivanisvili
# Hostile audit of Proposition 8, evidence only: random centrally symmetric polytopes N with many vertices on or near the sphere (no symmetry of revolution).
# r(N) = || grad(h_{Pi N}/pi - 2 R h_N) || / || grad h_N ||. Gradients exactly: grad h_N(u) = v(u) - (v(u).u)u with the vertex v(u) in direction u;
# grad h_{Pi N}(X) = tangential part of (1/2) sum A_i sign(n_i.X) n_i;  for t orthogonal to X and a = X x t:  t . grad(R h)(X) = mean over the great circle X-perp of grad h(u) . (a x u).
import numpy as np, math
from scipy.spatial import ConvexHull
rng = np.random.default_rng(8)
def run(V, nX=4000, nc=720):
    V = np.r_[V, -V]; H = ConvexHull(V); n = H.equations[:, :3]; A = H.area if False else None
    T = V[H.simplices]; ar = .5 * np.linalg.norm(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]), axis=1); inr, outr = -H.equations[:, 3].max(), np.linalg.norm(V, axis=1).max()
    U = rng.normal(size=(200000, 3)); U /= np.linalg.norm(U, axis=1)[:, None]; sup = lambda U: np.concatenate([(U[k:k + 4000] @ V.T).argmax(1) for k in range(0, len(U), 4000)])
    iu = sup(U); vu = V[iu]; h = (vu * U).sum(1); mean = h.mean(); g2 = (np.linalg.norm(vu - h[:, None] * U, axis=1)**2).mean()          # <|grad h|^2>
    X = U[:nX]; gP = .5 * (np.sign(X @ n.T) * ar) @ n; gP -= (gP * X).sum(1)[:, None] * X                                                    # gradient of h_{Pi N}
    a = np.cross(X, np.where(np.abs(X[:, :1]) < .7, [[1., 0, 0]], [[0, 1., 0]])); a /= np.linalg.norm(a, axis=1)[:, None]; b = np.cross(X, a); ph = (np.arange(nc) + rng.random()) * 2 * np.pi / nc
    gR = np.zeros((nX, 3)); 
    for c, s in zip(np.cos(ph), np.sin(ph)):
        u = c * a + s * b; v = V[sup(u)]
        for t in (a, b): gR += ((v * np.cross(np.cross(X, t), u)).sum(1) / nc)[:, None] * t                                                  # v and grad h differ by a multiple of u
    d = gP / (np.pi * mean**2) - 2 * gR / mean; return inr / mean, outr / mean, math.sqrt(g2) / mean, math.sqrt((np.linalg.norm(d, axis=1)**2).mean() / (g2 / mean**2))
print('random points on the sphere, perturbed radii')
for k in (10, 20, 40, 80, 160, 320, 640, 1280):
    for rad in (0., 1.):
        P = rng.normal(size=(k, 3)); P /= np.linalg.norm(P, axis=1)[:, None]; P *= (1 + rad * rng.uniform(-1, 1, (k, 1)) * 2 / k)
        print('  %4d vertices, radii +-%.4f: N between %.4f B and %.4f B, |grad h| = %.4f, r = %.4f' % ((2 * k, rad * 2 / k) + run(P)), flush=True)
