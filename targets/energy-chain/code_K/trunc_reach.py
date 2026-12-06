"""How far back does the right-boundary closure influence the solution? Compare bc=0 and bc=1 final states."""
import numpy as np
from core import rk4_run
rng = np.random.default_rng(5)
N = 3000
u0 = (rng.random(N) < 0.5).astype(float)
for T in [50.0, 200.0, 400.0]:
    a = rk4_run(u0, np.ones(1), 1.0, T, 0.02, 0, -1, -1)[0]
    b = rk4_run(u0, np.ones(1), 1.0, T, 0.02, 1, -1, -1)[0]
    d = np.abs(a - b)
    for tol in [1e-12, 1e-6, 1e-2]:
        idx = np.nonzero(d > tol)[0]
        print(f"T={T}: first site with |diff|>{tol:g}: N-1-{N-1-idx.min() if len(idx) else 'none'};", end=" ")
    print(f" u_last(bc0)={a[-1]:.2f} u_last(bc1)={b[-1]:.3f}")
