# Curated by Paata Ivanisvili
"""Random search with the basis-independent determinant (nullspace.detA).  Exploration only."""
import numpy as np, sys, time
from nullspace import detA
from search import body
m = int(sys.argv[1]); seed = int(sys.argv[2]); T = float(sys.argv[3]); n = int(sys.argv[4]); rng = np.random.default_rng(seed); t0 = time.time(); k = 0; hits = []; small = []
while time.time() - t0 < T:
    J = rng.integers(1, 5); a = np.exp(rng.uniform(-3, 0, J)); b = np.exp(rng.uniform(-3, 0, J)); p = rng.choice([4, 6, 8, 12]); h = np.exp(rng.uniform(np.log(.2), np.log(15))); bd = body(a, b, p)
    d = detA(bd, h, m, n, 6); k += 1
    if d < 0:
        d2 = [detA(bd, h, m, q, 8) for q in (2 * n, 3 * n)]
        hits.append((h, p, np.round(a, 4).tolist(), np.round(b, 4).tolist(), d, d2)); print("neg m=%d h=%.3f p=%d a=%s b=%s d=%.2e refined %s" % (m, h, p, np.round(a, 4).tolist(), np.round(b, 4).tolist(), d, ["%.2e" % q for q in d2]), flush=True)
        if len(hits) > 8: break
print("m=%d samples %d negative %d confirmed %d" % (m, k, len(hits), sum(all(q < 0 for q in t[-1]) for t in hits)))
