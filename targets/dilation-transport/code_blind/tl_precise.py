import numpy as np
from scipy.optimize import linprog
rng = np.random.default_rng(11)
worst = -1
for trial in range(40):
    n = 250
    d = rng.uniform(0.05, 0.95)
    kind = trial % 3
    if kind == 0:
        w = np.sort(rng.exponential(1.0, n))[::-1] + 0.01
    elif kind == 1:
        w = np.linspace(5, 0.05, n)**rng.uniform(0.2, 4)
    else:
        w = np.where(np.arange(n) < rng.integers(1, n), rng.uniform(1, 50), 1.0)
    U = np.triu(np.ones((n, n)))
    res = linprog(-np.ones(n), A_ub=U * w[None, :], b_ub=d * (U @ w), bounds=[(0, 1)] * n, method="highs")
    # also all suffix Lebesgue sparsities of the optimiser
    xopt = res.x
    suf = np.cumsum(xopt[::-1])[::-1] / (n - np.arange(n))
    worst = max(worst, suf.max() - d)
print("max over trials and suffixes of (|E cap (v,b)|/(b-v) - delta) =", worst)
