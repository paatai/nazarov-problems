#!/usr/bin/env python3
"""Evidence only: larger samples for m = 1 (uses the sampler of m1_counts.py).

For even n, N = 2 #(real roots) and #(real roots) = n mod 2, so N is a multiple of 4; the threshold sqrt(n) = E N / 2 is
then attained exactly only when sqrt(n) = 0 mod 4 (n = 16, 64, 144, 256, 400, 576, 1024, ...).
Usage:  nice -n 10 python3 m1_extra.py tail   |   nice -n 10 python3 m1_extra.py persist
"""
import os
import sys
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import math
import numpy as np
import m1_counts

if sys.argv[1:] == ["tail"]:
    m1_counts.rng = np.random.default_rng(5761024)
    for n, S in [(576, 400000), (1024, 400000)]:
        N, M = m1_counts.sample_counts(n, S)
        p = np.mean(N <= math.sqrt(n))
        k = int(np.sum(N <= math.sqrt(n)))
        print("n=%d samples=%d grid=%d  E N/(2 sqrt n)=%.4f  P{N<=sqrt n}=%.3e (%d events)  -log P/sqrt n=%.3f" % (
            n, S, M, N.mean() / (2 * math.sqrt(n)), p, k, -math.log(p) / math.sqrt(n) if p > 0 else float("nan")),
            flush=True)
elif sys.argv[1:] == ["persist"]:
    m1_counts.rng = np.random.default_rng(100100)
    for n, S in [(100, 3000000)]:
        N, M = m1_counts.sample_counts(n, S)
        k = int(np.sum(N == 0))
        p = k / S
        print("n=%d samples=%d grid=%d  P{N=0}=%.3e (%d events)  -log P/sqrt n=%.3f" % (
            n, S, M, p, k, -math.log(p) / math.sqrt(n) if p > 0 else float("nan")), flush=True)
