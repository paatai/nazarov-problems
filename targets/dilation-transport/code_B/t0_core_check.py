import numpy as np
from common import core_mask, core_mask_fast, comb
rng = np.random.default_rng(1)
xs = np.linspace(0, 1, 20001)
bad = 0
for trial in range(30):
    m = rng.integers(1, 8)
    pts = np.sort(rng.uniform(0, 1, 2*m))
    B = [(pts[2*i], pts[2*i+1]) for i in range(m)]
    if trial % 3 == 0:
        B = comb(0.2, 0.7, 0.5, 0.05, phase='left')
    d = rng.uniform(0.1, 0.9)
    a = core_mask(xs, B, d, 0, 1); b = core_mask_fast(xs, B, d)
    bad += np.sum(a != b)
print("mismatches:", bad)
