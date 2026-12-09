"""Theorem 1.4(a),(b), evidence only: longest run of consecutive integers and longest arithmetic
progression (AP) in A_n (uniform floor(n^p)-subset of [n]), with the expected numbers of runs and APs.

Longest AP via the pair recursion: L[a,b] = length of the longest AP whose last two terms are A[a] < A[b];
#{(a,b): L[a,b] >= l} = number of l-term APs contained in A_n.

Usage: python3 progressions.py 0.7 4 > progressions.txt
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import sys
import numpy as np
from math import comb, floor


def longest_run(A):
    A = np.sort(A)
    best = cur = 1
    for i in range(1, len(A)):
        cur = cur + 1 if A[i] == A[i - 1] + 1 else 1
        best = max(best, cur)
    return best


def ap_counts(A, n, lmax=12):
    A = np.sort(np.asarray(A, dtype=np.int64))
    N = len(A)
    idx = -np.ones(n + 1, dtype=np.int64)
    idx[A] = np.arange(N)
    L = np.zeros((N, N), dtype=np.int8)
    for a in range(N - 1):
        b = np.arange(a + 1, N)
        prev = 2 * A[a] - A[b]
        k = np.where(prev >= 1, idx[np.clip(prev, 0, n)], -1)
        row = np.full(len(b), 2, dtype=np.int8)
        ok = k >= 0
        row[ok] = L[k[ok], a] + 1
        L[a, a + 1:] = row
    counts = {l: int((L >= l).sum()) for l in range(3, lmax + 1)}
    return int(L.max()), counts


def expected_ap(n, N, l):
    # number of l-APs in [n] times P(fixed l-set in A_n)
    nap = sum(n - (l - 1) * d for d in range(1, (n - 1) // (l - 1) + 1))
    pr = 1.0
    for i in range(l):
        pr *= (N - i) / (n - i)
    return nap * pr


def main():
    p = float(sys.argv[1]) if len(sys.argv) > 1 else 0.7
    ns = [10**4, 3 * 10**4, 10**5]
    reps = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    rng = np.random.default_rng(20261207)
    l1 = int(np.ceil(1 / (1 - p))) - 1
    l2 = int(np.ceil(2 / (1 - p))) - 1
    print(f"p={p}: l1={l1} (runs), l2={l2} (APs)")
    for n in ns:
        N = floor(n**p)
        er = {l: (n - l + 1) * np.prod([(N - i) / (n - i) for i in range(l)]) for l in (l1, l1 + 1)}
        ea = {l: expected_ap(n, N, l) for l in (l2 - 1, l2, l2 + 1)}
        print(f"n={n} N={N}  E#runs: " + ", ".join(f"l={l}:{v:.3g}" for l, v in er.items())
              + "  E#APs: " + ", ".join(f"l={l}:{v:.3g}" for l, v in ea.items()))
        for r in range(reps):
            A = rng.choice(np.arange(1, n + 1), size=N, replace=False)
            lr = longest_run(A)
            la, c = ap_counts(A, n)
            print(f"   rep {r}: longest run={lr}, longest AP={la}, #APs l={l2-1}:{c.get(l2-1,0)} l={l2}:{c.get(l2,0)} l={l2+1}:{c.get(l2+1,0)}")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
