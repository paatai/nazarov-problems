import numpy as np, sys, time
from dyadic_lp import alternate, solve_lp, weak_ratio

rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 0)
D = int(sys.argv[1]) if len(sys.argv) > 1 else 8
A = D
N = 1 << D
t0 = time.time()
best = (0, None, None)
for rep in range(6):
    tau0 = rng.integers(0, rng.integers(2, D + 1), N)
    r, tau, leaf = alternate(D, A, tau0, iters=60)
    # perturbation rounds
    for k in range(15):
        t2 = tau.copy()
        mask = rng.random(N) < 0.1
        t2[mask] += rng.integers(-2, 3, mask.sum())
        r2, tau2, leaf2 = alternate(D, A, t2, iters=60)
        if r2 > r:
            r, tau, leaf = r2, tau2, leaf2
    print(f'D={D} rep {rep}: ratio {r:.4f}  ({time.time()-t0:.0f}s)', flush=True)
    if r > best[0]:
        best = (r, tau, leaf)
np.save(f'best_D{D}.npy', best[1])
print('BEST', D, best[0])
