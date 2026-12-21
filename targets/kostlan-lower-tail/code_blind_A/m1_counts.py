#!/usr/bin/env python3
"""Evidence only: Kostlan's ensemble on S^1 (m = 1).

f(cos p, sin p) = sum_l [a_l cos(l p) + b_l sin(l p)],  l = n, n-2, ..., (0 or 1),
  Var a_l = Var b_l = 2 * 2^{-n} C(n, (n-l)/2)  (l > 0),   Var a_0 = 2^{-n} C(n, n/2)  (n even),
so that E f(p) f(q) = cos(p-q)^n.  N = number of zeros on the circle = number of sign changes on a fine grid.

Checks:  E N = 2 sqrt(n) (Edelman-Kostlan; = nu_BF vol(S^1) n^{1/2} with nu_BF = 1/pi),
         lower tail  -log P{N <= sqrt(n)} / sqrt(n)   (K1 speed n^{1/2}),
         persistence -log P{N = 0} / sqrt(n), n even  (K2 speed n^{1/2}).
Run with:  nice -n 10 python3 m1_counts.py
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import math
import numpy as np
from scipy.special import gammaln

rng = np.random.default_rng(1221)


def sample_counts(n, samples, grid_mult=48):
    M = 1 << int(math.ceil(math.log2(max(256, grid_mult * (n + 1)))))
    batch = max(16, (1 << 22) // M)
    ls = np.arange(n % 2, n + 1, 2)
    logC = gammaln(n + 1) - gammaln((n - ls) / 2 + 1) - gammaln((n + ls) / 2 + 1) - n * math.log(2)
    var = np.exp(logC) * np.where(ls > 0, 2.0, 1.0)
    sd = np.sqrt(var)
    counts = []
    done = 0
    while done < samples:
        b = min(batch, samples - done)
        coef = np.zeros((b, M // 2 + 1), dtype=complex)
        a = rng.standard_normal((b, len(ls))) * sd
        c = rng.standard_normal((b, len(ls))) * sd
        # f(p_k) = a_0 + sum_{l>0} Re[(a_l - i c_l) e^{i l p_k}];  M * irfft(X)[k] = X_0 + 2 Re sum_{0<l<M/2} X_l e^{i l p_k}
        coef[:, ls] = np.where(ls > 0, 0.5, 1.0) * (a - 1j * c)
        coef[:, 0] = coef[:, 0].real
        vals = np.fft.irfft(coef, n=M, axis=1) * M
        s = np.signbit(vals)
        ch = np.count_nonzero(s != np.roll(s, -1, axis=1), axis=1)
        counts.append(ch)
        done += b
    return np.concatenate(counts), M


def main():
    print("m=1 Kostlan on S^1: N = #zeros on the circle")
    print("  n      samples  grid   E N      2 sqrt(n)  E N/(2 sqrt n)  P{N<=sqrt n}  -log/sqrt n   P{N=0}     -log/sqrt n")
    for n, S in [(4, 400000), (16, 400000), (36, 400000), (64, 400000), (100, 300000), (144, 300000),
                 (196, 200000), (256, 200000), (400, 100000), (1024, 40000), (4096, 10000)]:
        N, M = sample_counts(n, S)
        EN = N.mean(); se = N.std() / math.sqrt(len(N))
        p_tail = np.mean(N <= math.sqrt(n))
        p0 = np.mean(N == 0)
        lt = -math.log(p_tail) / math.sqrt(n) if p_tail > 0 else float("nan")
        l0 = -math.log(p0) / math.sqrt(n) if p0 > 0 else float("nan")
        print("  %-6d %-8d %-6d %-8.3f %-10.3f %-6.4f(%.4f)  %-12.3e  %-11.3f  %-10.3e %-6.3f" % (
            n, S, M, EN, 2 * math.sqrt(n), EN / (2 * math.sqrt(n)), se / (2 * math.sqrt(n)), p_tail, lt, p0, l0))


if __name__ == "__main__":
    main()
