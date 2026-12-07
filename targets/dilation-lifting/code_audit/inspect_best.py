"""Re-run the optimizer start that produced the best candidate and print it at full precision (helper for verify_M2.py)."""
import sys
import numpy as np
from scipy.optimize import minimize
import attack_M2 as A

np.seterr(all="ignore")
seed, target = int(sys.argv[1]), int(sys.argv[2])
rng = np.random.default_rng(seed)
cfgs = [(nl, nr, li, ri) for nl in (1, 2, 3) for nr in (1, 2, 3) for li in (False, True) for ri in (False, True)]
for it in range(target + 1):
    cfg = cfgs[rng.integers(len(cfgs))]
    th0 = rng.normal(0, 1.5, size=A.nparams(cfg))
    th0[-2] = rng.uniform(np.log(0.1), np.log(20))
    th0[-1] = rng.normal(0, 2)
    if it < target:
        continue
    res = minimize(A.objective, th0, args=(cfg,), method="Nelder-Mead",
                   options={"maxiter": 3000, "maxfev": 3000, "xatol": 1e-7, "fatol": 1e-11})
    pcs = A.build(res.x[:-2], *cfg)
    m = np.exp(res.x[-2]); d = 1 / (1 + np.exp(-res.x[-1]))
    print("cfg", cfg, "rel", res.fun)
    print("m =", repr(m), " delta =", repr(d))
    for pc in pcs:
        print("piece", [repr(v) for v in pc])
    for npts in (4000, 40000, 200000):
        print(npts, A.evaluate(pcs, m, d, npts=npts))
