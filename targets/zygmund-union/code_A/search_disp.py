"""Test case A7.2: A = Erdos-Turan Sidon set, B = {a + i(a)}, 1 <= i(a) <= q, R(B) <= Rmax.

Local search over the displacement function i (one coordinate at a time), minimizing the adversarial
lambda_min(T_E) at measure m.  Usage: python3 search_disp.py p m iters seed q1,q2,...
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import sys
import numpy as np
from probe import erdos_turan, R_of
from search import objective

if __name__ == "__main__":
    p = int(sys.argv[1]); m = float(sys.argv[2]); iters = int(sys.argv[3]); seed = int(sys.argv[4])
    qs = [int(x) for x in sys.argv[5].split(",")]
    Rmax = 2
    A = erdos_turan(p)
    N = int(A.max()) + 1
    G = 1 << int(np.ceil(np.log2(8 * (N + max(qs)))))
    Aset = set(A.tolist())
    for q in qs:
        rng = np.random.default_rng(seed + q)
        disp = np.ones(len(A), dtype=np.int64)
        best_overall = np.inf
        for restart in range(2):
            if restart == 1:
                for _ in range(500):
                    d = rng.integers(1, q + 1, size=len(A))
                    Bt = A + d
                    if R_of(Bt) <= Rmax and not (set(Bt.tolist()) & Aset):
                        disp = d
                        break
            B = A + disp
            cur, curE = objective(np.concatenate([A, B]), m, G, rng)
            for it in range(iters):
                dn = disp.copy()
                dn[rng.integers(len(A))] = rng.integers(1, q + 1)
                Bn = A + dn
                if len(set(Bn.tolist())) < len(Bn) or (set(Bn.tolist()) & Aset) or R_of(Bn) > Rmax:
                    continue
                val, Ev = objective(np.concatenate([A, Bn]), m, G, rng, E_warm=curE, starts=1)
                if val < cur:
                    disp, cur, curE = dn, val, Ev
            final, _ = objective(np.concatenate([A, A + disp]), m, G, rng, E_warm=curE, starts=6)
            best_overall = min(best_overall, final)
        Bf = A + disp
        print(f"p={p} q={q} m={m} inf_lambda_min={best_overall:.3e} R(B)={R_of(Bf)} R(AuB)={R_of(np.concatenate([A, Bf]))}",
              flush=True)
