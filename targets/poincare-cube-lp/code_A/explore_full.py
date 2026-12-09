import numpy as np, sys, time
from ratio import Blocks, optimize
rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
n = int(sys.argv[1])
B = Blocks((1,)*n)
ps = [1.1, 1.3, 1.5, 1.7, 1.9, 1.95, 1.99]
t0 = time.time()
for p in ps:
    best = (np.inf, None)
    for trial in range(40):
        kind = trial % 4
        if kind == 0:
            f0 = rng.standard_normal(B.shape)
        elif kind == 1:   # random sparse/heavy-tailed
            f0 = rng.standard_cauchy(B.shape)
        elif kind == 2:   # random Boolean
            f0 = np.sign(rng.standard_normal(B.shape)) + 0.1*rng.standard_normal(B.shape)
        else:             # random low degree
            x = np.array(np.meshgrid(*[[1,-1]]*n, indexing='ij'))
            f0 = rng.standard_normal() + np.tensordot(rng.standard_normal(n), x, 1) + 0.3*rng.standard_normal(B.shape)
        R, f = optimize(B, p, f0)
        if R < best[0]:
            best = (R, f)
    print(f'n={n} p={p}: best R = {best[0]:.10f}  (time {time.time()-t0:.1f}s)', flush=True)
