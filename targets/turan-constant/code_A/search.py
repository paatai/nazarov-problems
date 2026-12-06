"""Search for exponential sums beating the Chebyshev polynomial: maximise V(lam;x0)/T_{n-1}(x0) over frequencies.
Evidence only. Usage: python3 search.py n x0 [trials] [seed]
"""
import sys
import numpy as np
from scipy.optimize import minimize
from extremal import V, cheb

n = int(sys.argv[1]); x0 = float(sys.argv[2])
trials = int(sys.argv[3]) if len(sys.argv) > 3 else 60
seed = int(sys.argv[4]) if len(sys.argv) > 4 else 0
rng = np.random.default_rng(seed)
T = cheb(n - 1, x0)


def ratio(gaps, M=300):
    g = np.abs(gaps)
    lam = np.concatenate([[0.0], np.cumsum(g)])
    vg, vl, _ = V(lam, x0, M=M, Mfine=4000)
    return vl / T


best = (-1, None)
results = []
for tr in range(trials):
    scale = 10 ** rng.uniform(-1.5, 1.5)  # spread relative to |J|=2
    gaps = rng.dirichlet(np.ones(n - 1)) * scale
    val = ratio(gaps)
    results.append((val, scale))
    if val > best[0]:
        best = (val, gaps)
print("random: best ratio", best[0], "gaps", best[1])
# local refinement from the best few
results_sorted = sorted(range(len(results)), key=lambda i: -results[i][0])
g0 = best[1]
res = minimize(lambda g: -ratio(g), g0, method="Nelder-Mead", options=dict(maxiter=150, xatol=1e-4, fatol=1e-7))
gbest = np.abs(res.x)
lam = np.concatenate([[0.0], np.cumsum(gbest)])
vg, vl, _ = V(lam, x0, M=1200, Mfine=40000)
print("refined: ratio(Vlow/T)", vl / T, "ratio(Vgrid/T)", vg / T, "lam", lam)
# scan spread for fixed equal gaps
for sc in [1e-2, 0.1, 0.3, 1, 2, 4, 8, 16]:
    print("equal gaps spread", sc, "ratio", ratio(np.ones(n - 1) * sc / (n - 1), M=600))
