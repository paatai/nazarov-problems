"""Theorem A (star) experiments: E tau_2 vs 1.0002 N and E tau_{p2} vs 0.1 N ln n."""
import sys
import math
import numpy as np
from multiprocessing import Pool
from sim_audit import star_run


def job(args):
    n, p, eps, seed = args
    return star_run(n, p, eps, seed, 10**10)


def stats(n, p, eps, runs, seed0):
    with Pool(8) as pool:
        res = pool.map(job, [(n, p, eps, seed0 + r) for r in range(runs)], chunksize=max(1, runs // 64))
    ts = np.array([r[0] for r in res], float)
    so = np.array([r[1] for r in res], float)
    sl = np.array([r[2] for r in res], float)
    assert (ts >= 0).all()
    return ts, so, sl


if __name__ == "__main__":
    runs = int(sys.argv[1]) if len(sys.argv) > 1 else 4000
    ns = [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else [1000, 10000]
    for n in ns:
        N = n + 1
        lnn = math.log(n)
        cases = [("i  c=1/ln3", 1 + lnn / math.log(3), 0.25),
                 ("i  c=1    ", 1 + lnn, 0.25),
                 ("ii p=3    ", 3.0, 0.5 / math.sqrt(n))]
        for name, p2, eps in cases:
            v1 = 1 / (1 + (n - 1) ** (1 / (p2 - 1)))
            t2, _, _ = stats(n, 2.0, eps, runs, 10**6)
            tp, so, sl = stats(n, p2, eps, runs, 2 * 10**6)
            A = (so > 0) & (so < sl)
            print(f"n={n} ({name}) p2={p2:.4f} eps={eps:.5f} v1={v1:.6f}: "
                  f"E tau2/N={t2.mean()/N:.4f}+-{t2.std()/N/math.sqrt(runs):.4f}  "
                  f"E tau_p2/N={tp.mean()/N:.3f}+-{tp.std()/N/math.sqrt(runs):.3f}  "
                  f"E tau_p2/(N ln n)={tp.mean()/(N*lnn):.3f} (claim >=0.1)  "
                  f"P(A)={A.mean():.3f}  E[tau_p2 ; A^c]/N={tp[~A].sum()/runs/N:.3f}", flush=True)
