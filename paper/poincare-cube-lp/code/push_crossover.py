"""Multi-start (asymmetric allowed) optimization of symmetric test functions on {-1,1}^n near the crossover p ~ 1.1;
saves F (max-normalized, 9 decimals) for cert_upper.py."""
import numpy as np, sys, json, time
from ratio import Blocks, optimize
n = int(sys.argv[1]); ps = [float(a) for a in sys.argv[2].split(',')]
k = np.arange(n+1); z = (n - 2*k)/np.sqrt(n)
def transplant(F0):
    m = len(F0) - 1; z0 = (m - 2*np.arange(m+1))/np.sqrt(m)
    return np.interp(-z, -z0, np.asarray(F0))
seeds = [transplant(json.load(open('results_crossover_n1000.json'))['1.1']['F'])]
try: seeds.append(transplant(json.load(open('testfun_n2000.json'))['1.108']['F']))
except Exception: pass
B = Blocks((n,)); out = {}; t0 = time.time(); prev = None
for p in ps:
    starts = ([prev] if prev is not None else []) + seeds + [np.clip((z - s)/eta, -1, 1) for eta in (0.15, 0.3) for s in (0.0, 0.1)]
    best = (np.inf, None)
    for f0 in starts:
        R, f = optimize(B, p, np.asarray(f0, float), maxiter=40000)
        if R < best[0]: best = (R, f.ravel())
    F = best[1]/np.max(np.abs(best[1])); prev = F
    out[str(p)] = dict(R=float(B.value_grad(F, p, False)[0]), F=[round(float(v), 9) for v in F])
    print(f'n={n} p={p}: R={out[str(p)]["R"]:.8f} ({time.time()-t0:.0f}s)', flush=True)
    json.dump(out, open(f'testfun_asym_n{n}.json', 'w'))
