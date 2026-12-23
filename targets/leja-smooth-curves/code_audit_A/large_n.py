"""Growth of lambda_n / log(en) for larger n (no Lebesgue constants).  usage: large_n.py n G [first last]   (cases first..last-1 of the list CASES)"""
import sys
import numpy as np
from analyse import Param, run, NAMES
n, G = int(sys.argv[1]), int(sys.argv[2])
CASES = [(1, 0, 1.0, 0), (2, 0, 1.0, 0), (3, 0, 1.0, 0), (3, 0, 1.0, 1), (1, 3, .1, 0), (2, 4, .1, 0), (3, 1, .1, 0)]
for S, rule, tau, start in CASES[int(sys.argv[3]) if len(sys.argv) > 3 else 0:int(sys.argv[4]) if len(sys.argv) > 4 else None]:
    P = Param(S)
    c, t, z, lm = run(S, n, G, rule, tau, start, "large_%d_%d" % (S, rule))
    M = lm - np.arange(n) * P.gamma
    M[0] = 0
    ell = 1 + np.log(1 / tau)
    out = []
    N = 64
    while N <= n:
        out.append("%d: %.3f" % (N, M[:N].max() / (ell * np.log(np.e * N))))
        N *= 2
    # derivative at the nodes for the full set
    X = z
    ld = np.empty(n)
    for k in range(0, n, 256):
        D = np.abs(X[k:k + 256, None] - X[None, :])
        D[np.arange(D.shape[0]), np.arange(k, k + D.shape[0])] = 1
        ld[k:k + 256] = np.log(D).sum(1)
    ld -= (n - 1) * P.gamma
    print("%-22s rule=%d tau=%g start=%d  lambda/(l log en) at n = %s;  min_k log(|w_n'(x_k)|/c^(n-1))/log n = %.3f" % (NAMES[S], rule, tau, start, ", ".join(out), ld.min() / np.log(n)), flush=True)
