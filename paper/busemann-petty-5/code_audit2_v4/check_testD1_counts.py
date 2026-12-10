"""Paper audit 2 (version 4): replicate the random stream of code/test_D1.py without the 2e5-point evaluations,
to count the polygons that were actually tested and their numbers of vertices (Section 8.9 says '300 random convex
polygons with 6 to 60 vertices ... and 20 random arcs each' and '5980 arcs').  Same RNG calls in the same order."""
import numpy as np
from scipy.spatial import ConvexHull

rng = np.random.default_rng(12345)
NGRID = 200000
accepted, rejected, npts, nverts, arcs = 0, 0, [], [], 0
for trial in range(300):
    nv = int(rng.integers(6, 60))
    amp = float(rng.uniform(0.01, 0.2))
    ang = np.sort(rng.uniform(0, 2 * np.pi, nv))
    rad = 1.0 + amp * rng.uniform(-1, 1, nv)
    P = np.stack([rad * np.cos(ang), rad * np.sin(ang)], axis=1)
    hull = ConvexHull(P)
    c = -hull.equations[:, 2]
    if np.min(c) <= 0:
        rejected += 1
        continue
    accepted += 1
    npts.append(nv)
    nverts.append(len(hull.vertices))
    for _ in range(20):
        rng.integers(0, NGRID)
        rng.integers(NGRID // 200, NGRID // 2)
        arcs += 1
print("trials 300, accepted", accepted, "rejected", rejected, "arcs", arcs)
print("random points per polygon: min", min(npts), "max", max(npts))
print("hull vertices per tested polygon: min", min(nverts), "max", max(nverts))
