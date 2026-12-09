"""B6(a): sets E chosen independently of A_n (Theorem B1 regime).

For each (p, n, seed, m) and each set type, prints mu(E) and lambda(E, A_n) = 1/C(E, A_n):
  arc      [0, m)                                   (the worst non-adaptive set by B1 + [P, Thm 1.8])
  cells    random union of grid cells of width 1/(4n), each kept with probability m (~n arcs)
  karcs    union of n/8 random arcs of length m/(n/8) (overlaps merged)
  per      [-m/2, m/2]^(D) with D uniform in [1, n-1]
  bohr2    {||D1 x|| <= h, ||D2 x|| <= h}, D1, D2 uniform in [n/4, n], 4h^2 = m
Expected from B1: lambda bounded below uniformly in n for every type; the arc is the smallest.

Usage: nice -n 10 timeout 600 python3 b1_nonadaptive.py > b1_nonadaptive.txt
"""
import sys
import time

import numpy as np

from common import arcs_fhat, bohr2, cells_fhat, gram, lam_min, normalize_arcs, periodic_arcs, random_A

PS = [0.6, 0.75]
NS = {0.6: [500, 1000, 2000, 4000, 8000], 0.75: [500, 1000, 2000, 4000]}
MS = [0.25, 0.5]
SEEDS = range(4)


def main():
    t0 = time.time()
    print("p     n      N    seed m     | arc        cells      karcs      per        bohr2      | mu(cells,karcs,per,bohr2)")
    for p in PS:
        for n in NS[p]:
            for seed in SEEDS:
                rng = np.random.default_rng(1000 * seed + n)
                A, N = random_A(n, p, rng)
                for m in MS:
                    vals, mus = [], []
                    fh = arcs_fhat([0.0], [m], n)
                    vals.append(lam_min(gram(A, fh)))
                    mask = rng.random(4 * n) < m
                    fh = cells_fhat(mask, n)
                    vals.append(lam_min(gram(A, fh)))
                    mus.append(fh[0].real)
                    k = max(1, n // 8)
                    lo = rng.random(k)
                    lo, hi = normalize_arcs(lo, lo + m / k)
                    fh = arcs_fhat(lo, hi, n)
                    vals.append(lam_min(gram(A, fh)))
                    mus.append(fh[0].real)
                    D = int(rng.integers(1, n))
                    lo, hi = periodic_arcs(D, 0.0, m / 2)
                    fh = arcs_fhat(lo, hi, n)
                    vals.append(lam_min(gram(A, fh)))
                    mus.append(fh[0].real)
                    D1, D2 = (int(x) for x in rng.integers(n // 4, n + 1, size=2))
                    h = np.sqrt(m) / 2
                    lo, hi = bohr2(D1, D2, h, h)
                    fh = arcs_fhat(lo, hi, n)
                    vals.append(lam_min(gram(A, fh)))
                    mus.append(fh[0].real)
                    print(f"{p:<5} {n:<6} {N:<4} {seed:<4} {m:<5} | "
                          + " ".join(f"{v:<10.3e}" for v in vals)
                          + " | " + " ".join(f"{u:.3f}" for u in mus), flush=True)
    print(f"# total time {time.time() - t0:.1f}s", file=sys.stderr)


if __name__ == "__main__":
    main()
