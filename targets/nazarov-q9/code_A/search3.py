"""Larger-depth alternating LP search with structured initialisations (compositions of good small patterns)."""
import numpy as np, sys, time
from dyadic_lp import alternate

D = int(sys.argv[1]); seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
rng = np.random.default_rng(seed)
A = D
N = 1 << D
t0 = time.time()
inits = []
# composition: coarse random + fine gadget-like pattern
for rep in range(3):
    d = 2 + rep
    coarse = rng.integers(0, max(2, D - d), N >> d)
    fine = rng.integers(0, d + 1, 1 << d)
    inits.append(('comp%d' % d, np.repeat(coarse, 1 << d) + np.tile(fine, N >> d)))
for rep in range(3):
    inits.append(('rand%d' % rep, rng.integers(0, rng.integers(3, D + 1), N)))
best = 0
for name, t in inits:
    r, tau, leaf = alternate(D, A, t, iters=80)
    for k in range(6):
        t2 = tau.copy()
        mask = rng.random(N) < 0.08
        t2[mask] += rng.integers(-2, 3, mask.sum())
        r2, tau2, leaf2 = alternate(D, A, t2, iters=80)
        if r2 > r:
            r, tau, leaf = r2, tau2, leaf2
    print(f'D={D} init {name}: {r:.4f} ({time.time()-t0:.0f}s)', flush=True)
    if r > best:
        best = r
        np.save(f'best3_D{D}_s{seed}.npy', tau)
print('BEST', D, best)
