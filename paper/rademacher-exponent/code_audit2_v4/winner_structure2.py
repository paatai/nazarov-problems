"""Auditor 2 (v4): same replay as winner_structure.py (same random streams), with a finer description of each
omega-section class: its cells as circular runs, and the event formed by its sign patterns, given by the
coordinates j for which xi_j / xi_0 is constant on the class.

Run:  OMP_NUM_THREADS=1 nice -n 10 python3 winner_structure2.py 10 > winner_structure2.txt
"""
from math import comb

import numpy as np

import winner_structure as ws


def runs(cells, R):
    s = set(cells)
    starts = [c for c in cells if (c - 1) % R not in s]
    out = []
    for c0 in sorted(starts):
        L = 0
        while (c0 + L) % R in s and L < R:
            L += 1
        out.append((c0, L))
    return out


def describe2(E, a, xi):
    R = E.shape[1]
    rows = {}
    for w in range(E.shape[0]):
        rows.setdefault(tuple(np.nonzero(E[w])[0]), []).append(w)
    print("   omega-section classes:")
    for key, wl in sorted(rows.items(), key=lambda t: -len(t[0])):
        if len(key) == 0:
            print(f"      {len(wl):5d} patterns: empty section")
            continue
        X = xi[wl]
        rat = X * X[:, [0]]
        const = [(j, int(rat[0, j])) for j in range(1, X.shape[1]) if np.all(rat[:, j] == rat[0, j])]
        rr = runs(list(key), R)
        print(f"      {len(wl):5d} patterns, {len(key):3d} cells in {len(rr)} run(s) {rr[:4]}{' ...' if len(rr) > 4 else ''}; "
              f"xi_j/xi_0 fixed for (j, value) = {const}")
    an = np.abs(a) / np.linalg.norm(a)
    k = int(np.sum(an > 1e-3)) - 1
    bino = np.array([comb(k, j) for j in range(k + 1)], float)
    bino /= np.linalg.norm(bino)
    print(f"   k = {k}; max_j | |a_j| / (normalised binom(k, j)) - 1 | = {np.max(np.abs(an[:k + 1] / bino - 1)):.3f}; "
          f"|a_j| for j > k: max {an[k + 1:].max() if k + 1 < len(an) else 0:.1e}")


ws.describe = describe2

if __name__ == "__main__":
    import sys
    ws.EMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    ws.main()
