"""Search of min R_p over block-symmetric f (mixtures of cube coordinates and symmetric blocks). Evidence only."""
import numpy as np, sys, time, json
from ratio import Blocks, optimize
sizes = tuple(int(a) for a in sys.argv[1].split(',')); trials = int(sys.argv[2]); seed = int(sys.argv[3])
ps = [float(a) for a in sys.argv[4].split(',')] if len(sys.argv) > 4 else [1.05, 1.1, 1.3, 1.5, 1.7, 1.9, 1.95, 1.99]
rng = np.random.default_rng(seed)
B = Blocks(sizes)
Z = []
for i, s in enumerate(sizes):
    k = np.arange(s+1); z = (s - 2*k)/np.sqrt(s)
    sh = [1]*len(sizes); sh[i] = s+1
    Z.append(np.broadcast_to(z.reshape(sh), B.shape))
out = {}; t0 = time.time()
for p in ps:
    best = (np.inf, None); vals = []
    for t in range(trials):
        kind = t % 5
        c = rng.standard_normal(len(sizes))
        L = sum(ci*zi for ci, zi in zip(c, Z))
        if kind == 0: f0 = rng.standard_normal(B.shape)
        elif kind == 1: f0 = np.tanh(rng.uniform(0.5, 6)*L) + rng.uniform(-1, 1)*rng.integers(0, 2) + 0.05*rng.standard_normal(B.shape)
        elif kind == 2: f0 = Z[0] + rng.uniform(0, 1)*np.tanh(rng.uniform(0.5, 6)*L) + 0.05*rng.standard_normal(B.shape)
        elif kind == 3: f0 = np.sign(L)*np.abs(L)**rng.uniform(0.2, 1) + 0.05*rng.standard_normal(B.shape)
        else:           f0 = L + 0.3*rng.standard_normal(B.shape)
        R, f = optimize(B, p, f0, maxiter=20000)
        vals.append(R)
        if R < best[0]: best = (R, f)
    vals = np.sort(vals)
    out[p] = dict(best=float(best[0]), five_smallest=[float(v) for v in vals[:5]])
    print(f'blocks={sizes} p={p}: min R={best[0]:.10f} smallest={np.round(vals[:4],6)} ({time.time()-t0:.0f}s)', flush=True)
json.dump(out, open('results_blocks_' + '_'.join(map(str, sizes)) + '.json', 'w'), indent=1)
