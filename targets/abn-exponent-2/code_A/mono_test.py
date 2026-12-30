# Curated by Paata Ivanisvili
# Test (M): S fixed, one gap of Sigma is closed a little.  Does log 1/delta increase?
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, sys
from conv_test import delta, build
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
bad = 0; tot = 0; rec = []
for trial in range(400):
    M = rng.integers(1, 4); N = 2 + rng.integers(0, 2)
    sl = rng.random(M) + 0.05; sl = sl / sl.sum() * 2.0
    sg = rng.exponential(0.4, size=M - 1)
    S = build(sl, sg)
    g = rng.exponential(0.6, size=N - 1) + 0.05
    c = rng.random(N) + 0.05; c = c / c.sum() * rng.uniform(1.0, 3.0)
    k = rng.integers(0, N - 1)
    L0 = -np.log(delta(S, build(c, g)))
    g2 = g.copy(); g2[k] *= 0.9
    L1 = -np.log(delta(S, build(c, g2)))
    g3 = g.copy(); g3[k] = 0
    L2 = -np.log(delta(S, build(c, g3)))
    tot += 1
    if L1 < L0 - 1e-6 or L2 < L0 - 1e-6:
        bad += 1
        rec.append((L1 - L0, L2 - L0, L0, np.round(S, 3).tolist(), np.round(c, 3).tolist(), np.round(g, 3).tolist(), int(k)))
print("total", tot, "violations", bad)
rec.sort(key=lambda r: r[1])
for r in rec[:12]:
    print([round(x, 4) for x in r[:3]], *r[3:])
