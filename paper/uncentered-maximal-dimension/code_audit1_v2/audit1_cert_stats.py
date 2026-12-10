"""Exact checks of the descriptive statements about the two certificates in Section 5.5."""
import sys
from fractions import Fraction

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from audit1_exact_verify import load_certificate  # noqa: E402

D = 2 ** 20


def count_band(W, M, lo_num, lo_den, hi_num, hi_den, strict):
    """number of V-cells with lo < w < hi (strict) or lo <= w <= hi, exactly (w = W / D)."""
    A = W * lo_den
    B = W * hi_den
    lo = lo_num * D
    hi = hi_num * D
    if strict:
        sel = (W * lo_den > lo_num * D) & (W * hi_den < hi_num * D)
    else:
        sel = (W * lo_den >= lo_num * D) & (W * hi_den <= hi_num * D)
    del A, B, lo, hi
    return int((sel & (M == 1)).sum())


def main():
    base = sys.argv[1] if len(sys.argv) > 1 else "."
    holes = [(55, 63), (72, 63)]
    for fname in ("cert_inside_L128_g16_h1.txt", "cert_cross_L128_g16_h1.txt"):
        header, M, W = load_certificate(f"{base}/{fname}")
        L = M.shape[0]
        print("=" * 90)
        print(fname)
        onV = M == 1
        nV = int(onV.sum())
        # within 0.02 of 1: 0.98 <= w <= 1.02  (closed) and 0.98 < w < 1.02 (open)
        print(f"  cells of V: {nV}")
        print(f"  |w-1| <= 0.02: {count_band(W, M, 98, 100, 102, 100, False)};  |w-1| < 0.02: {count_band(W, M, 98, 100, 102, 100, True)}")
        for tol in ("0.015", "0.0199", "0.0201", "0.025"):
            t = Fraction(tol)
            lo, hi = 1 - t, 1 + t
            print(f"    |w-1| <= {tol}: {count_band(W, M, lo.numerator, lo.denominator, hi.numerator, hi.denominator, False)}")
        print(f"  w < 1/2: {int(((2 * W < D) & onV).sum())};  w <= 1/2: {int(((2 * W <= D) & onV).sum())}")
        print(f"  w > 3/2: {int(((2 * W > 3 * D) & onV).sum())};  w >= 3/2: {int(((2 * W >= 3 * D) & onV).sum())}")
        wmin = int(W[onV].min())
        wmax = int(W[onV].max())
        print(f"  min over V: {Fraction(wmin, D)} = {wmin / D:.6f};  max: {Fraction(wmax, D)} = {wmax / D:.6f}")
        # the 524 cells with a vertex on dV_*: boundary cells of the box and the 8 neighbours of each hole
        bd = np.zeros_like(M)
        bd[0, :] = bd[-1, :] = bd[:, 0] = bd[:, -1] = 1
        for (hx, hy) in holes:
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    if (dx, dy) != (0, 0):
                        bd[hx + dx, hy + dy] = 1
        nb = int(bd.sum())
        mx_bd = int(W[bd == 1].max())
        print(f"  cells with a vertex on dV_*: {nb}; max w there = {Fraction(mx_bd, D)} ; <= 1 - 2^-20: {mx_bd <= D - 1}")
        # cells next to the holes (8 neighbours each)
        for (hx, hy) in holes:
            vals = [(dx, dy, round(int(W[hx + dx, hy + dy]) / D, 4)) for dx in (-1, 0, 1) for dy in (-1, 0, 1)
                    if (dx, dy) != (0, 0)]
            print(f"  neighbours of hole {(hx, hy)}: {vals}")
        # lines through the holes: cells (i, 63), (55, j), (72, j)
        lines = np.zeros_like(M)
        lines[:, 63] = 1
        lines[55, :] = 1
        lines[72, :] = 1
        order = np.argsort(-W, axis=None, kind="stable")
        top = [np.unravel_index(k, W.shape) for k in order[:60]]
        on = [bool(lines[i, j]) for (i, j) in top]
        first_off = next((r for r, b in enumerate(on) if not b), None)
        print(f"  top-60 values on the lines through the holes: {sum(on)}; first rank off the lines: {first_off}")
        print(f"  top 12: {[(int(i), int(j), round(int(W[i, j]) / D, 4), bool(lines[i, j])) for (i, j) in top[:12]]}")
        big = (2 * W > 3 * D) & onV
        print(f"  cells with w > 3/2: {int(big.sum())}, of which on the three lines: {int((big & (lines == 1)).sum())}")
        # near symmetry x1 -> 128 - x1, i.e. cell row i -> 127 - i ; and x2 -> 126 - x2 about the hole row
        Wr = W[::-1, :]
        diff = np.abs(W - Wr)
        print(f"  symmetry i -> 127-i: max |w - w'| = {int(diff.max()) / D:.6f}, mean = {float(diff.mean()) / D:.3e}, "
              f"exact matches = {int((diff == 0).sum())} of {L * L}, |diff| <= 2^-10: {int((diff <= D >> 10).sum())}")
        # integral and ratios
        print(f"  sum w_int = {int(W.sum())}")


if __name__ == "__main__":
    main()
