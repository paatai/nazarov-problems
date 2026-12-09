"""Minimal R_p over symmetric f on {-1,1}^n for large n near p = 1 (crossover where Gaussian-type f stop beating 1)."""
import numpy as np, sys, time, json
from ratio import Blocks, optimize
n = int(sys.argv[1]); ps = [float(a) for a in sys.argv[2].split(',')]
B = Blocks((n,)); k = np.arange(n+1); z = (n - 2*k)/np.sqrt(n)
res = {}; t0 = time.time()
for p in ps:
    best = (np.inf, None)
    for eta in [0.05, 0.1, 0.2, 0.4, 0.8]:
        for f0 in [np.clip(z/eta, -1, 1), np.tanh(z/eta), np.sign(z)*np.abs(z)**eta]:
            R, f = optimize(B, p, f0.astype(float), maxiter=30000)
            if R < best[0]: best = (R, f)
    f = best[1].ravel()
    res[p] = dict(R=float(best[0]), F=[float(v) for v in f/np.max(np.abs(f))])
    print(f'n={n} p={p}: min R = {best[0]:.8f}  ({time.time()-t0:.0f}s)', flush=True)
json.dump(res, open(f'results_crossover_n{n}.json', 'w'))
