"""Baseline for search.py: the same local search over a single set S with R(S) <= Rmax, |S| = 2p.

Usage: python3 search_single.py p m iters seed Rmax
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
    Rmax = int(sys.argv[5])
    rng = np.random.default_rng(seed)
    A = erdos_turan(p)
    N = int(A.max()) + 1
    G = 1 << int(np.ceil(np.log2(8 * N)))
    p2 = next(q for q in range(2 * p, 4 * p) if all(q % d for d in range(2, int(q ** .5) + 1)))
    S = erdos_turan(p2)[: 2 * p]
    cur, curE = objective(S, m, G, rng)
    print(f"p={p} m={m} Rmax={Rmax} start={cur:.3e}", flush=True)
    for it in range(iters):
        Sn = S.copy()
        j = rng.integers(len(S))
        if rng.random() < 0.7:
            Sn[j] = S[rng.integers(len(S))] + rng.integers(-p, p + 1)
        else:
            Sn[j] = rng.integers(0, N + p)
        if len(set(Sn.tolist())) < len(Sn) or R_of(Sn) > Rmax:
            continue
        val, Ev = objective(Sn, m, G, rng, E_warm=curE, starts=1)
        if val < cur:
            S, cur, curE = Sn, val, Ev
    final, _ = objective(S, m, G, rng, E_warm=curE, starts=6)
    print(f"p={p} single Rmax={Rmax} final={final:.3e}")
