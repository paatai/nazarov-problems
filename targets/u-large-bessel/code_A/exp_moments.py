"""Experiment: second moment int_Omega |g|^2 of lifted arctan minimizers (lambda -> 0) for ||f0||_2 = 1.
Usage: python3 exp_moments.py <nu-kind> [theta]
Prints one line per case; results are small text (no arrays saved)."""
import sys
import time
import numpy as np
from lifted import Lifted, weights, test_function

kind = sys.argv[1]
theta = float(sys.argv[2]) if len(sys.argv) > 2 else 0.9
rng = np.random.default_rng(1)

print(f'# nu={kind} theta={theta}')
print('# f0 N Np K | L2 m15 L1 I(g) max|g| max|w| resid | top-fiber-share time')
for fk in ['dirichlet', 'sgn', 'random']:
    for N in [2, 4, 8, 16, 32]:
        for mult in [2, 4]:
            Np = mult * N
            M = 16 * (2 * Np + 1)
            L = Lifted(Np, M, weights(kind, Np, theta))
            for K in ([0, Np - N] if fk == 'dirichlet' else [0]):
                f0 = test_function(fk, N, Np, rng, K=K)
                t0 = time.time()
                c, A, B, gn = L.solve(f0)
                st = L.stats(c, A, B, f0)
                fl = st['fiber_L2'] * L.w
                share = fl.max() / fl.sum()
                print(f"{fk:9s} {N:3d} {Np:4d} {K:3d} | {st['L2']:.4f} {st['m15']:.4f} {st['L1']:.4f} "
                      f"{st['Ig']:.4f} {st['maxg']:.3f} {st['maxw']:.4f} {st['resid']:.1e} | "
                      f"{share:.3f} {time.time() - t0:.1f}s", flush=True)
