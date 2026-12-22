# Curated by Paata Ivanisvili
# Step 4 of the proof for arbitrary (non-solution) K = -K: if h_K has exactly one maximum and one minimum on the half-turn circle, then so has the
# support function of K_delta, both non-degenerate; and the two chord ends at a critical point lie on arcs of different monotonicity.
import sys
import numpy as np
from common import Body

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
KS = np.arange(2, 17, 2).astype(float)
nk = len(KS)
phi = np.pi * (np.arange(700) + 0.31) / 700
tested = bad = skipped = 0
minsl = 9.0
while tested < 300:
    x = rng.normal(size=2 * nk) / np.tile(KS, 2) ** rng.uniform(1.6, 2.6)
    x[[0, nk]] *= rng.uniform(1, 6)
    b = Body(KS, x[:nk], x[nk:])
    while b.R(phi).min() < 0.02:
        x *= 0.9
        b = Body(KS, x[:nk], x[nk:])
    s = np.sign(b.dh(phi))
    if np.sum(s != np.roll(s, 1)) != 2:
        skipped += 1
        continue
    D = rng.uniform(0.01, 0.49)
    area = b.area()
    h = b.h(phi)
    t = 0.5 * h
    for _ in range(9):                              # Newton: d(cap area)/dt = -(chord length); concave start inside (0,h)
        A, pm, pp, w = b.cap(phi, t)
        t = np.clip(t + (A - D * area) / w, 0.02 * t, 0.5 * (t + h))
    A, pm, pp, w = b.cap(phi, t)
    assert np.abs(A - D * area).max() < 1e-9 * area
    F = np.sum(b.X(pp) ** 2, -1) - np.sum(b.X(pm) ** 2, -1)      # = 2 w h_{K_delta}'
    s = np.sign(F)
    z = np.nonzero(s != np.roll(s, -1))[0]
    slope = np.abs((np.roll(F, -1) - F)[z]) / (np.pi / 700)
    ends = [np.sign(b.dh(pm[i]) * b.dh(pp[i])) for i in z]
    tested += 1
    minsl = min(minsl, slope.min())
    if len(z) != 2 or any(e > 0 for e in ends):
        bad += 1
print(f"tested {tested} (skipped {skipped} with more critical points), violations {bad}, smallest |F'| at a critical point {minsl:.2e}")
