"""Robustness rerun of dyadfix_C.py for beta = 1/2 (Question 7.2 family, fixed twist):
lam = rank-1 + floor(log2(rank))/2.  More starts: the deterministic ones, 2 random, two endpoint-concentrated
(h e(-lam/2), h e(-lam/2)(-1)^block), and a continuation start from the previous m (old optimum on the old ranks,
its top block repeated twice with weight 1/rank on the new top block)."""
import numpy as np, sys, time, json
sys.path.insert(0, '.')
from ccore import *

if __name__ == "__main__":
    rng = np.random.default_rng(12)
    out = {}
    prev = None
    ref = json.load(open("out_dyadfix.json"))
    for m in [5, 6, 7, 8, 9, 10]:
        N = 2 ** m - 1
        t0 = time.time()
        j = np.arange(1, N + 1)
        blk = np.floor(np.log2(j))
        lam = (j - 1) + 0.5 * blk
        h = hardy_profile(N).astype(complex)
        extra = [("endp", h * np.exp(-1j * np.pi * lam)), ("endpblk", h * np.exp(-1j * np.pi * lam) * (-1.0) ** blk)]
        if prev is not None:
            No = len(prev)
            top = prev[No // 2:]
            L = len(top)
            ext = np.concatenate([top, top])[: N - No]
            ranks_old = np.arange(No // 2 + 1, No + 1)
            ranks_old = np.concatenate([ranks_old, ranks_old])[: N - No]
            ext = ext * ranks_old / np.arange(No + 1, N + 1)
            extra.append(("cont", np.concatenate([prev, ext])))
        r, a, name = best_fixed(lam, rng, nrand=2, extra=extra, verbose=False)
        prev = a
        rz = ref["m%d_b0.50" % m]["int"]
        r1 = ref["m%d_b0.50" % m]["rho"]
        out["m%d" % m] = dict(N=N, rho=r, start=name, int=rz, rho_first_run=r1)
        print("m=%2d N=%4d beta=1/2: rho=%.5f ratio=%.4f (start %s)   first run: ratio=%.4f   t=%.0fs" %
              (m, N, r, r / rz, name, r1 / rz, time.time() - t0), flush=True)
        json.dump(out, open("out_dyadfix2.json", "w"))
