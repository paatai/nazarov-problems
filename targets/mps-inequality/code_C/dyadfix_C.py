"""Question 7.2 family with FIXED twist: lam = rank-1 + beta * floor(log2(rank)) (jump beta at every dyadic rank 2^i),
coefficients optimised (multi-start), compared with the integer optimum at the same N."""
import numpy as np, sys, time, json
sys.path.insert(0, '.')
from ccore import *

if __name__ == "__main__":
    rng = np.random.default_rng(11)
    out = {}
    for m in [5, 6, 7, 8, 9, 10]:
        N = 2 ** m - 1
        t0 = time.time()
        j = np.arange(1, N + 1)
        rz = best_fixed(np.arange(N, dtype=float), rng, nrand=0)[0]
        row = []
        for beta in [0.5, 0.25]:
            lam = (j - 1) + beta * np.floor(np.log2(j))
            r = best_fixed(lam, rng, nrand=0)[0]
            row.append(r)
            out["m%d_b%.2f" % (m, beta)] = dict(N=N, beta=beta, rho=r, int=rz)
        print("m=%2d N=%4d int=%.5f  beta=1/2: rho=%.5f ratio=%.4f   beta=1/4: rho=%.5f ratio=%.4f   t=%.0fs" %
              (m, N, rz, row[0], row[0] / rz, row[1], row[1] / rz, time.time() - t0), flush=True)
        json.dump(out, open("out_dyadfix.json", "w"))
