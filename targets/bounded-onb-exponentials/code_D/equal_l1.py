"""Constructor D: equal clusters m = n.  Coefficient structure of the degree-order Gram-Schmidt basis of V.

For the GS basis e_j = sum_{k>=n} Q[k,j] U_k (j < m) reports: max_j ||Q[.,j]||_1 (then sup_I |e_j| <= b_L ||.||_1),
the median of the l1 norms, min_j |Q[n+j, j]| (overlap with U_{n+j}), and the mean of |Q[n+j, j]|^2.
Evidence only."""
import os, sys, time
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np
import mpmath as mp
from equal_kernel import coeffs, tonp

if __name__ == "__main__":
    L = float(sys.argv[1])
    ns = [int(s) for s in sys.argv[2].split(",")]
    rs = [float(s) for s in sys.argv[3].split(",")]
    mp.mp.dps = int(sys.argv[4])
    out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "equal_l1.txt"), "a")
    out.write(f"# L = {L}, dps = {mp.mp.dps}; m = n; GS basis coefficients on U_n, U_(n+1), ...\n")
    for n in ns:
        for r in rs:
            t0 = time.time()
            Y = coeffs(n, n, r * n, L, fast=True)
            R = mp.cholesky(Y.H * Y).H
            Q = tonp(Y * R ** -1)
            l1 = np.abs(Q).sum(axis=0)
            diag = np.abs(np.array([Q[j, j] for j in range(n)]))
            line = (f"n=m={n:3d} D/n={r:4.2f}  max l1={l1.max():7.3f}  median l1={np.median(l1):7.3f}  "
                    f"b_L*max l1={l1.max() / np.sqrt(1 - 1 / L ** 2):7.3f}  min|Q[n+j,j]|={diag.min():.3f}  "
                    f"mean|Q[n+j,j]|^2={np.mean(diag ** 2):.3f}  {time.time() - t0:4.1f}s")
            print(line, flush=True)
            out.write(line + "\n")
    out.close()
