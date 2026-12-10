"""Confirmation round (version 2, revision 1): exact checks of the numbers that are new in Section 5.5 and Table 2.

Arguments: the two certificate files, then the two two-hole log files (one record per line).
"""
import json
import sys
from fractions import Fraction

import numpy as np

from a2v2_verify import parse, expected_mask, L, HOLES

D = 2 ** 20


def mirror_stats(w, name):
    d = np.abs(w - w[::-1, :])
    vals = sorted(d.ravel().tolist())
    n = len(vals)
    med = Fraction(vals[(n - 1) // 2] + vals[n // 2], 2 * D)
    mean = Fraction(sum(vals), n * D)
    print(f"  {name}: mirror x1 -> 128 - x1 over all {n} cells: mean {float(mean):.6e}, median {float(med):.6e}, "
          f"max {float(Fraction(vals[-1], D)):.6f}; mean < 2.45e-3: {mean < Fraction(245, 100000)}, "
          f"mean >= 2.35e-3: {mean >= Fraction(235, 100000)}, mean in [1.15e-3,1.25e-3): "
          f"{Fraction(115, 100000) <= mean < Fraction(125, 100000)}, median < 5e-4: {med < Fraction(5, 10000)}")


def neighbour_ranges(w, name):
    edge, diag = [], []
    for (hi, hj) in HOLES:
        for di in (-1, 0, 1):
            for dj in (-1, 0, 1):
                if (di, dj) == (0, 0):
                    continue
                v = Fraction(int(w[hi + di, hj + dj]), D)
                (edge if di == 0 or dj == 0 else diag).append(v)
    print(f"  {name}: edge neighbours of the holes {float(min(edge)):.4f}..{float(max(edge)):.4f}, "
          f"diagonal neighbours {float(min(diag)):.4f}..{float(max(diag)):.4f}")
    return min(edge), max(edge), min(diag), max(diag)


def boundary_pairs(mask):
    """Pairs (cell of V, vertex of that cell lying on the boundary of V)."""
    def is_v(i, j):
        return 0 <= i < L and 0 <= j < L and mask[i, j] == 1
    count = 0
    for i in range(L):
        for j in range(L):
            if not is_v(i, j):
                continue
            for (a, b) in ((i, j), (i + 1, j), (i, j + 1), (i + 1, j + 1)):
                around = [(a - 1, b - 1), (a - 1, b), (a, b - 1), (a, b)]
                if not all(is_v(p, q) for (p, q) in around):
                    count += 1
    return count


def main():
    inside, cross, scan, runs = sys.argv[1:5]
    ws = {}
    for path, name in ((inside, "inside w"), (cross, "crossing f")):
        hdr, mask, w, scale = parse(path)
        assert scale == Fraction(1, D) and (mask == expected_mask()).all()
        ws[name] = (mask, w.astype(np.int64))
    print("== mirror symmetry (line 412)")
    for name, (mask, w) in ws.items():
        mirror_stats(w, name)
    print("== neighbours of the holes (line 410)")
    lo_e, hi_e, lo_d, hi_d = neighbour_ranges(ws["crossing f"][1], "crossing f")
    print(f"  crossing f: edge in [0.985,0.995]: {Fraction(985, 1000) <= lo_e and hi_e <= Fraction(995, 1000)}; "
          f"diagonal in [0.93,0.96]: {Fraction(93, 100) <= lo_d and hi_d <= Fraction(96, 100)}")
    print("== boundary cells (line 418)")
    for name, (mask, w) in ws.items():
        onv = mask == 1
        bnd = np.zeros((L, L), dtype=bool)
        bnd[0, :] = bnd[-1, :] = bnd[:, 0] = bnd[:, -1] = True
        for (hi, hj) in HOLES:
            bnd[hi - 1:hi + 2, hj - 1:hj + 2] = True
        bnd &= onv
        print(f"  {name}: {int(bnd.sum())} cells with a vertex on the boundary; max there "
              f"{int(w[bnd].max())}/2^20; all <= 1 - 2^-20: {bool((w[bnd] <= D - 1).all())}")
    pairs = boundary_pairs(ws["inside w"][0])
    print(f"== (cell of V, vertex on the boundary) pairs: {pairs}; 65528 - 64484 = {65528 - 64484}; equal: {pairs == 65528 - 64484}")
    print(f"   4 * 32503 = {4 * 32503} (paper: 130012)")
    print("== Table 2 row g=10, h=1 (line 480) and the entries 0 (line 489)")
    rows = []
    for path in (scan, runs):
        with open(path) as fh:
            rows += [json.loads(s) for s in fh if s.strip()]
    print("  L values with g=10, h=1:", sorted(r["L"] for r in rows if r["g"] == 10 and r["h"] == 1))
    zero = [r for r in rows if r["excess_cells"] < 0.01]
    print(f"  entries with excess below 0.01: {len(zero)}; largest of them {max(r['excess_cells'] for r in zero):.3e}")


if __name__ == "__main__":
    main()
