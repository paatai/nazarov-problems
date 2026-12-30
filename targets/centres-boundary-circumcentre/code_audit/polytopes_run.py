# Curated by Paata Ivanisvili
# (1) longer runs for the antipodal pair; structure of the best polytope against Theorem 4(c);  (2) other contact sets, among them random triples and
# quadruples with 0 in their convex hull.
import sys
import numpy as np
from polytopes import ascend, value_grad

e = np.array([[1., 0, 0], [-1, 0, 0]])
best = (-1, None)
for N, it, sd in ((400, 6000, 1), (400, 6000, 2), (700, 9000, 3)):
    v, P = ascend(e, N, sd, it=it)
    best = max(best, (v, P), key=lambda t: t[0])
    print(f'antipodal pair, N = {N}, {it} steps, seed {sd}: {v:.5f}'); sys.stdout.flush()
lam, P = best
_, _, H = value_grad(P)
n = H.equations[:, :3]; ar = 0.5 * np.linalg.norm(np.cross(P[H.simplices[:, 1]] - P[H.simplices[:, 0]], P[H.simplices[:, 2]] - P[H.simplices[:, 0]]), axis=1)
low = n[:, 2] < -0.05
hv = P[H.simplices[low]][:, :, 2]; isc = H.simplices[low] < 2
bad = (hv < lam - 0.03) & ~isc
print(f'best value {lam:.5f}; facets with n_v < -0.05 carry {ar[low].sum()/ar.sum():.3f} of the area; area share of those with a vertex below the level of b that is no contact point: '
      f'{ar[low][bad.any(axis=1)].sum()/ar.sum():.4f}')
R = np.linalg.norm(P[H.vertices], axis=1); y = P[H.vertices, 2]
print(f'vertices: {len(H.vertices)}, on the sphere (|x| > 1-1e-6): {(R > 1-1e-6).sum()}; lowest height of the free vertices on the sphere: {y[(R > 1-1e-6) & (H.vertices >= 2)].min():.3f}')
np.save('/tmp/best3.npy', P)

print('other contact sets, 150 free points, 1200 steps')
rng = np.random.default_rng(4)
c = lambda a, h=0.0: [np.sqrt(1 - h * h) * np.cos(a), np.sqrt(1 - h * h) * np.sin(a), h]
sets = {'antipodal, height 0 (reference)': e, 'antipodal, tilt 0.1': np.array([[np.cos(.1), 0, np.sin(.1)], [-np.cos(.1), 0, -np.sin(.1)]]),
        'regular triangle': np.array([c(0), c(2.0944), c(4.18879)]), 'triangle 0, pi-0.1, pi+0.1': np.array([c(0), c(np.pi - .1), c(np.pi + .1)]),
        'square': np.array([c(0), c(np.pi / 2), c(np.pi), c(3 * np.pi / 2)]), 'pair at -0.05 and the top': np.array([c(0, -.05), c(np.pi, -.05), [0, 0, 1]])}
for nm, C in sets.items():
    print(f'   {nm}: {ascend(np.array(C, float), 150, 0, it=1200)[0]:.4f}')
vals = []
for t in range(40):
    m = 3 if t % 2 else 4
    while True:
        C = rng.normal(size=(m, 3)); C /= np.linalg.norm(C, axis=1)[:, None]
        if m == 3:                      # last point in the plane of the first two, 0 in the triangle
            w = -(rng.uniform(0.2, 1) * C[0] + rng.uniform(0.2, 1) * C[1]); C[2] = w / np.linalg.norm(w); break
        l = np.linalg.solve(np.vstack([C.T, np.ones(4)]), [0, 0, 0, 1])
        if (l > 0).all(): break
    vals.append((ascend(C, 120, t, it=700)[0], m, np.round(np.sort(C[:, 2]), 2)))
vals.sort(key=lambda t: -t[0])
print('   random triples and quadruples (40): best five:', [(round(v, 4), m, list(map(float, h))) for v, m, h in vals[:5]])
