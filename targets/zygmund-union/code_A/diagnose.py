"""Where does the worst function found by search.py live?  Usage: python3 diagnose.py p m"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import sys
import numpy as np
from probe import erdos_turan, T_matrix
from search import objective

if __name__ == "__main__":
    p = int(sys.argv[1]); m = float(sys.argv[2])
    A = erdos_turan(p)
    B = np.loadtxt(f"bestB_p{p}_m{m}.txt", dtype=np.int64)
    S = np.concatenate([A, B])
    N = int(A.max()) + 1
    G = 1 << int(np.ceil(np.log2(8 * N)))
    lam, E = objective(S, m, G, np.random.default_rng(0), starts=6)
    w, V = np.linalg.eigh(T_matrix(S, E, G))
    c = np.abs(V[:, 0]) ** 2
    order = np.argsort(-c)
    top = [(int(S[i]), "A" if i < len(A) else "B", round(float(c[i]), 3)) for i in order[:8]]
    span = S[order[:5]]
    print(f"p={p} lambda_min={w[0]:.3e} participation={1 / np.sum(c ** 2):.1f} of {len(S)} "
          f"mass_top5={c[order[:5]].sum():.3f} top5_span={int(span.max() - span.min())} top={top}")
