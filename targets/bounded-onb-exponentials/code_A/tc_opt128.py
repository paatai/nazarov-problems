"""N = 128 two-cluster run of tc_optimize (D = n = 64, spacing 0.05); output tc_opt128.txt."""
import numpy as np
import mpmath as mp
import gs_test
mp.mp.dps = 420
gs_test.DPS = mp.mp.dps
import tc_optimize as T

n = 64
e = mp.mpf('0.05')
for name, xis in [("two clusters D=n", [e * j for j in range(n)] + [n + e * j for j in range(n)])]:
    V = T.onb_on_grid(xis, 241)
    opt, U = T.optimise(V, iters=4000)
    Vf = T.onb_on_grid(xis, 1201)
    lb = np.sqrt((np.abs(Vf) ** 2).sum(axis=1).max() / len(xis))
    print(f"n={n} N={len(xis)} {name}: GS={np.abs(Vf).max():.4f} optimised(coarse)={opt:.4f} "
          f"same U on fine grid={np.abs(Vf @ U).max():.4f} lower bound={lb:.4f}", flush=True)
