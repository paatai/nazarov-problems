"""Monte Carlo of E N and Var N for the random trigonometric polynomial on T^2 = R^2/(2 pi Z)^2,
f = Re sum_{k in Lambda_L} g_k e^{i k.x} (g_k iid standard complex Gaussian), cube cutoff
|k|_inf <= L (the NS16 ensemble) or ball cutoff |k| <= L. N = number of zero-set components.

usage: python3 mc_var.py cutoff pairs nfac seed L1 L2 ...   (each pair gives two independent samples)
Writes one JSON line per L to out/mc_<cutoff>.jsonl.
"""

import json
import os
import sys
import time

import numpy as np
from nodal_count import count_components, frequency_set, sample_pair


def stats(x):
    x = np.asarray(x, dtype=float)
    n = x.size
    m = x.mean()
    v = x.var(ddof=1)
    m4 = ((x - m) ** 4).mean()
    se_v = np.sqrt(max(m4 - v * v, 0.0) / n)
    return m, np.sqrt(v / n), v, se_v


def main():
    cutoff = sys.argv[1]
    pairs = int(sys.argv[2])
    nfac = int(sys.argv[3])
    seed = int(sys.argv[4])
    Ls = [int(a) for a in sys.argv[5:]]
    os.makedirs("out", exist_ok=True)
    path = f"out/mc_{cutoff}.jsonl"
    for L in Ls:
        rng = np.random.default_rng([seed, L])
        n = nfac * L
        fr = frequency_set(L, cutoff)
        counts = []
        t0 = time.time()
        for _ in range(pairs):
            for c, ctr in sample_pair(L, cutoff, n, rng, fr):
                counts.append(count_components(c, ctr))
        m, se_m, v, se_v = stats(counts)
        rec = dict(cutoff=cutoff, L=L, grid=n, samples=len(counts), seed=seed, mean=m, se_mean=se_m,
                   var=v, se_var=se_v, mean_over_L2=m / L ** 2, var_over_L2=v / L ** 2,
                   var_over_L2log2=v / (L ** 2 * np.log(L) ** 2), var_over_L25=v / L ** 2.5,
                   seconds=round(time.time() - t0, 1))
        with open(path, "a") as fh:
            fh.write(json.dumps(rec) + "\n")
        print(json.dumps(rec), flush=True)


if __name__ == "__main__":
    main()
