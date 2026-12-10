"""Lemma F1d rerun with symmetrised samples (X and -X), so that the equality
cases mu = 0 and t = 0 are exact, and with z-scores for the remaining cases.
Evidence only.  Run:  OMP_NUM_THREADS=1 nice -n 10 python3 poly_caps_sym.py
"""
import numpy as np
from scipy.optimize import linprog

rng = np.random.default_rng(12)
rows = []
for n in (2, 3, 4, 5, 6):
    for trial in range(15):
        m = rng.integers(1, 7)
        A = rng.normal(size=(m, n)) * rng.uniform(0.3, 1.5)
        A = np.r_[A, np.eye(n)]
        chunks, tot = [], 0
        while tot < 100000:
            X = rng.uniform(-1, 1, (400000, n))
            X = X[(np.abs(X @ A.T) <= 1).all(1)]
            chunks.append(X)
            tot += len(X)
        X = np.concatenate(chunks)[:100000]
        X = np.r_[X, -X]
        TH = X / np.abs(X @ A.T).max(1)[:, None]
        dirs = np.r_[A, rng.normal(size=(25, n))]
        for v in dirs:
            res = linprog(-v, A_ub=np.r_[A, -A], b_ub=np.ones(2 * len(A)),
                          bounds=[(None, None)] * n, method="highs")
            v = v / (-res.fun)
            pt, px = TH @ v, X @ v
            for mu in (0.1, 0.3, 0.5, 0.7, 0.9):
                cap = (pt > mu).mean()
                s = np.linspace(0.001, 0.999, 999)
                bnd = ((1 - s * mu) / (2 * (1 - s ** n))).min()
                se = np.sqrt(cap * (1 - cap) / len(X) * 2)
                rows.append(("cap", n, mu, cap, bnd, (cap - bnd) / max(se, 1e-9)))
            for t in (0.1, 0.3, 0.6, 0.9):
                fr = (px > t).mean()
                se = np.sqrt(fr * (1 - fr) / len(X) * 2)
                rows.append(("brunn", n, t, fr, (1 - t) / 2, (fr - (1 - t) / 2) / max(se, 1e-9)))
for kind in ("cap", "brunn"):
    R = [r for r in rows if r[0] == kind]
    worst = max(R, key=lambda r: r[5])
    print("%-6s comparisons=%d  max z=(estimate-bound)/se = %+.2f  at n=%d par=%.1f est=%.4f bound=%.4f"
          % (kind, len(R), worst[5], worst[1], worst[2], worst[3], worst[4]))
    print("        max (estimate - bound) = %+.4f" % max(r[3] - r[4] for r in R))
