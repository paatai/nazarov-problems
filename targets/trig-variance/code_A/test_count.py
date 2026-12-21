"""Checks of nodal_count.count_components on functions with known zero-set topology on the torus
R^2 / (2 pi Z)^2, and a resolution check on random samples."""

import numpy as np
from nodal_count import count_components, grid_values, sample_pair, frequency_set

cases = [
    ("cos x", lambda x, y: np.cos(x), 2),
    ("cos x + 0.5 cos y", lambda x, y: np.cos(x) + 0.5 * np.cos(y), 2),
    ("cos x + cos y + 1.5", lambda x, y: np.cos(x) + np.cos(y) + 1.5, 1),
    ("cos 2x + cos 2y + 1.5", lambda x, y: np.cos(2 * x) + np.cos(2 * y) + 1.5, 4),
    ("cos 3x cos 2y + 0.3", lambda x, y: np.cos(3 * x) * np.cos(2 * y) + 0.3, None),
    ("sin(x + 2y)", lambda x, y: np.sin(x + 2 * y), 2),
    ("cos x cos y - 0.2", lambda x, y: np.cos(x) * np.cos(y) - 0.2, 2),
]
ok = True
for name, f, expect in cases:
    counts = [count_components(*grid_values(f, n)) for n in (64, 128, 256)]
    flag = "" if expect is None or all(c == expect for c in counts) else "  <-- MISMATCH"
    if flag:
        ok = False
    print(f"{name:24s} counts at n=64,128,256: {counts}  expected: {expect}{flag}")

# cos 3x cos 2y + 0.3: the set {cos3x cos2y = -0.3} consists of ovals around the 12 points where
# cos 3x cos 2y = -1, i.e. 3x = pi mod 2pi & 2y = 0 mod 2pi, or 3x = 0 & 2y = pi: 3*2 + 3*2 = 12.
print("expected for cos 3x cos 2y + 0.3: 12")

rng = np.random.default_rng(1)
for cutoff in ("cube", "ball"):
    L = 6
    fr = frequency_set(L, cutoff)
    diffs = []
    for s in range(20):
        st = rng.bit_generator.state
        vals = []
        for n in (16 * L, 32 * L, 64 * L):
            rng.bit_generator.state = st
            (c, ctr), _ = sample_pair(L, cutoff, n, rng, fr)
            vals.append(count_components(c, ctr))
        diffs.append(vals)
    diffs = np.array(diffs)
    print(cutoff, "L=6, counts at n=16L,32L,64L for 20 samples:")
    print(diffs.T)
    print("  max |n=16L - n=64L| =", np.abs(diffs[:, 0] - diffs[:, 2]).max(),
          " max |n=32L - n=64L| =", np.abs(diffs[:, 1] - diffs[:, 2]).max())
print("deterministic checks passed" if ok else "deterministic checks FAILED")
