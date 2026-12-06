"""max over frequency shapes of V(lam;x0)/T_{n-1}(x0) at FIXED spread Lambda (lam in [0,Lambda], endpoints included).
Evidence only. Usage: python3 fixed_spread.py n x0 seed
"""
import sys
import numpy as np
from scipy.optimize import minimize
from extremal import V, cheb

n = int(sys.argv[1]); x0 = float(sys.argv[2]); seed = int(sys.argv[3])
rng = np.random.default_rng(seed)
T = cheb(n - 1, x0)


def ratio_shape(u, Lam, M=300):
    u = np.clip(np.abs(u), 0, 1)
    lam = np.concatenate([[0.0], np.sort(u), [1.0]]) * Lam
    vg, vl, _ = V(lam, x0, M=M, Mfine=3000)
    return vl / T


for Lam in [0.5, 1.0, 2.0, 4.0, 8.0]:
    best = (-1, None)
    for tr in range(25):
        if tr == 0:
            u = np.full(n - 2, 0.5)  # two endpoint frequencies + interior cluster at the middle
        elif tr == 1:
            u = np.linspace(0, 1, n)[1:-1]
        elif tr == 2:
            u = np.full(n - 2, 1e-3)  # cluster at one end + one outlier
        else:
            u = rng.uniform(0, 1, n - 2)
        val = ratio_shape(u, Lam)
        if val > best[0]:
            best = (val, u)
    res = minimize(lambda u: -ratio_shape(u, Lam), best[1], method="Nelder-Mead",
                   options=dict(maxiter=80, xatol=1e-3, fatol=1e-6))
    u = np.clip(np.abs(res.x), 0, 1)
    lam = np.concatenate([[0.0], np.sort(u), [1.0]]) * Lam
    vg, vl, _ = V(lam, x0, M=1000, Mfine=20000)
    print(f"n={n} x0={x0} Lambda={Lam}: max V/T ~ {vl / T:.6f} (grid {vg / T:.6f}); best lam = {np.round(lam, 4)}", flush=True)
