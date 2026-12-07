"""Scan frequency configurations; report best ratio found / T_{n-1}((1+x)/(1-x)).  Evidence only."""
import os, sys, time
os.environ.setdefault("OMP_NUM_THREADS", "2")
import numpy as np
from search import search, cheb_value

def run(label, cfgs, n, x, N):
    T = cheb_value(n, x)
    best = (0, None)
    for cen, mul in cfgs:
        r, c, E = search(cen, mul, x, N=N, iters=20)
        if r > best[0]:
            ncomp = 0 if E is None else int(np.sum(np.diff(E.astype(int)) == 1) + E[0])
            best = (r, (cen, mul, ncomp))
    r, info = best
    print(f"{label:14s} n={n} x={x:<5} best R={r:.5f} T={T:.5f} R/T={r/T:.4f} "
          f"(1/(n-1))log R={np.log(r)/(n-1):.4f} L(x)={np.log((1+np.sqrt(x))/(1-np.sqrt(x))):.4f} "
          f"cfg={info[0]} mult={info[1]} E-components={info[2]}", flush=True)

if __name__ == "__main__":
    N = 4000
    for x in (0.01, 0.04):
        for n in (4, 6, 8):
            Om = np.concatenate([np.linspace(2, 40, 20), np.linspace(45, 200, 12)])
            run("clus+outlier", [([0.0, w], [n - 1, 1]) for w in Om], n, x, N)
            run("two clusters", [([0.0, w], [n - n // 2, n // 2]) for w in Om], n, x, N)
            run("clus+2 out", [([0.0, w, 2.3 * w], [n - 2, 1, 1]) for w in Om[::2]], n, x, N)
            run("AP spacing", [(list(w * np.arange(n)), [1] * n) for w in np.linspace(0.5, 12, 24)], n, x, N)
            rng = np.random.default_rng(n)
            run("random", [(list(np.sort(rng.uniform(0, s, n))), [1] * n) for s in (5, 10, 20, 40, 80) for _ in range(3)], n, x, N)
