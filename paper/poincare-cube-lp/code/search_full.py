"""Global search of min R_p over ALL f on {-1,1}^n (n given), many random starts. Evidence only."""
import numpy as np, sys, time, json
from ratio import Blocks, optimize
n = int(sys.argv[1]); trials = int(sys.argv[2]); seed = int(sys.argv[3])
ps = [1.1, 1.3, 1.5, 1.7, 1.9, 1.95, 1.99]
rng = np.random.default_rng(seed)
B = Blocks((1,)*n)
X = np.array(np.meshgrid(*[[1.0, -1.0]]*n, indexing='ij'))       # X[j] = x_j
S = X.sum(0)
out = {}
t0 = time.time()
for p in ps:
    best = (np.inf, None); vals = []
    for t in range(trials):
        kind = t % 6
        if kind == 0: f0 = rng.standard_normal(B.shape)
        elif kind == 1: f0 = rng.standard_cauchy(B.shape)
        elif kind == 2: f0 = np.sign(rng.standard_normal(B.shape)) + 0.1*rng.standard_normal(B.shape)
        elif kind == 3: f0 = rng.standard_normal() + np.tensordot(rng.standard_normal(n), X, 1) + 0.3*rng.standard_normal(B.shape)
        elif kind == 4: f0 = np.tanh(rng.uniform(0.5, 5)*S/np.sqrt(n)) + rng.uniform(-1, 1) + 0.2*rng.standard_normal(B.shape)
        else:           f0 = X[0] + rng.uniform(0.3, 2)*rng.standard_normal(B.shape)
        R, f = optimize(B, p, f0)
        vals.append(R)
        if R < best[0]: best = (R, f)
    f = best[1]
    # how close is the best f to a (scaled) dictator?
    cf = [np.mean(f*X[j]) for j in range(n)]
    j = int(np.argmax(np.abs(cf)))
    resid = np.linalg.norm(f - cf[j]*X[j])/np.linalg.norm(f)
    vals = np.sort(vals)
    out[p] = dict(best=float(best[0]), dist_to_dictator=float(resid), five_smallest=[float(v) for v in vals[:5]])
    print(f'n={n} p={p}: min R={best[0]:.12f} |f-c x_j|/|f|={resid:.2e} 5 smallest local minima={np.round(vals[:5],6)} ({time.time()-t0:.0f}s)', flush=True)
json.dump(out, open(f'results_full_n{n}.json', 'w'), indent=1)
