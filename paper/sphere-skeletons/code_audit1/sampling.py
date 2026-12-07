"""Audit check of Section 8: N = 3 sampling (M histogram, theta vs figure-eight) and M histograms for N = 4..8.
Usage: python3 sampling.py N nsamples seed"""
import sys
import numpy as np
from sk import uniform_points, crit_points, poly_crit, fatou_maxima, trace_sep, hess_S

N, ns, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rng = np.random.default_rng(seed)
hist, bad, types, fat_mismatch = {}, 0, {}, 0
for t in range(ns):
    A = uniform_points(N, rng)
    if N <= 4:
        crit, adR = poly_crit(A, rng)
    else:
        crit, adR = crit_points(A, rng, nrot=3, ngrid=900)
    M, S = int(np.sum(adR < 1)), int(np.sum(adR > 1))
    if S - M != N - 2 or M > 2 * N - 4 or np.min(np.abs(adR - 1)) < 1e-6:
        crit, adR = crit_points(A, rng, nrot=6, ngrid=3000)
        M, S = int(np.sum(adR < 1)), int(np.sum(adR > 1))
        if S - M != N - 2:
            bad += 1
            continue
    if t < 2000 and len(fatou_maxima(A, rng, iters=1500)) != M:
        fat_mismatch += 1
    hist[M] = hist.get(M, 0) + 1
    if N == 3 and M == 2:
        maxima, saddles = crit[adR < 1], crit[adR > 1]
        loops = 0
        fails = 0
        for s in saddles:
            H, T = hess_S(s, A)
            w, V = np.linalg.eigh(H)
            vpos = V[0, 1] * T[0] + V[1, 1] * T[1]
            ends = []
            for sg in (1, -1):
                y = s + sg * 1e-4 * vpos
                ends.append(trace_sep(y / np.linalg.norm(y), A, maxima, True, rtol=1e-9))
            fails += -1 in ends
            loops += ends[0] == ends[1]
        key = "fail" if fails else ("theta" if loops == 0 else f"{loops} loop(s)")
        types[key] = types.get(key, 0) + 1
print(f"N={N} samples={ns} seed={seed} rejected={bad} M-histogram={dict(sorted(hist.items()))} "
      f"max M={max(hist)} (2N-4={2*N-4}) Fatou mismatches (first 2000)={fat_mismatch}"
      + (f" N=3,M=2 types={types}" if N == 3 else ""))
