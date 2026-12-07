"""Audit check of Section 7.3: Platonic configurations (counts, types, Hessians at edge midpoints, skeletons)."""
import numpy as np
from itertools import combinations
from sk import crit_points, fatou_maxima, hess_S, skeleton

rng = np.random.default_rng(1)
phi = (1 + 5 ** 0.5) / 2
tet = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], float)
octa = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]], float)
ico = np.array([[0, s1, s2 * phi] for s1 in (1, -1) for s2 in (1, -1)]
               + [[s1, s2 * phi, 0] for s1 in (1, -1) for s2 in (1, -1)]
               + [[s2 * phi, 0, s1] for s1 in (1, -1) for s2 in (1, -1)], float)
expected = {"tetrahedron": (-1 - 3 ** 0.5, -1 + 3 ** 0.5), "octahedron": (-4.0, 1.0),
            "icosahedron": (-3 - 11 * 5 ** 0.5 / 5, -3 + 11 * 5 ** 0.5 / 5)}
for name, A in (("tetrahedron", tet), ("octahedron", octa), ("icosahedron", ico)):
    A = A / np.linalg.norm(A, axis=1, keepdims=True)
    N = len(A)
    crit, adR = crit_points(A, rng, nrot=5, ngrid=3000)
    M, S = int(np.sum(adR < 1)), int(np.sum(adR > 1))
    fm = fatou_maxima(A, rng)
    print(f"{name}: N={N} critical points={len(crit)} M={M} S={S} (5N-10={5*N-10}, 2N-4={2*N-4}); "
          f"Fatou maxima={len(fm)}; min ||R'|-1|={np.min(np.abs(adR-1)):.3f}")
    # Hessian at the midpoint of an edge of the polytope (closest pair)
    dists = [(np.linalg.norm(A[i] - A[j]), i, j) for i, j in combinations(range(N), 2)]
    d0 = min(d for d, _, _ in dists)
    _, i, j = min(dists)
    m = (A[i] + A[j]) / np.linalg.norm(A[i] + A[j])
    H, _ = hess_S(m, A)
    ev = np.linalg.eigvalsh(H)
    print(f"   edge-midpoint Hessian eigenvalues {ev.round(6)} expected {np.round(expected[name], 6)}")
    maxima, saddles, Ke, Ge = skeleton(A, crit, adR)
    # check: saddles are edge midpoints, maxima are face centres, K edges join the two faces at the edge
    edges = {(i, j) for d, i, j in dists if abs(d - d0) < 1e-9}
    gset = sorted(tuple(sorted(e)) for e in Ge)
    kset = sorted(tuple(sorted(e)) for e in Ke)
    deg = np.bincount(np.array(kset).ravel(), minlength=len(maxima))
    print(f"   G_A edges = polytope edges: {gset == sorted(edges)}; K_A simple (no loops, no multi-edges): "
          f"{all(a != b for a, b in kset) and len(set(kset)) == len(kset)}; K_A vertex degrees {sorted(set(deg))}; "
          f"#K edges {len(kset)}, failures {sum(-1 in e for e in Ke + Ge)}")
