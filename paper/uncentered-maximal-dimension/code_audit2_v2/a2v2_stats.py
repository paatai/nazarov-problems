"""Exact cell statistics of the two certificates, for the descriptive claims of Section 5.5."""
import sys
from fractions import Fraction

import numpy as np

from a2v2_verify import parse, expected_mask, L, HOLES

D = 2 ** 20


def fr(x):
    f = Fraction(int(x), D)
    return f"{f.numerator}/{f.denominator} = {float(f):.6f}"


def boundary_vertex_cells(mask):
    """Cells of V having a vertex on the boundary of V (outer boundary or a hole)."""
    out = np.zeros((L, L), dtype=bool)
    out[0, :] = out[-1, :] = out[:, 0] = out[:, -1] = True
    for (hi, hj) in HOLES:
        out[max(hi - 1, 0):hi + 2, max(hj - 1, 0):hj + 2] = True
    return out & (mask == 1)


def stats(path, name):
    hdr, mask, w, scale = parse(path)
    assert scale == Fraction(1, D) and (mask == expected_mask()).all()
    onV = mask == 1
    v = w[onV]
    print(f"== {name}: {path}")
    print(f"  cells of V: {int(onV.sum())}")
    print(f"  max w on V: {fr(v.max())}   min w on V: {fr(v.min())}")
    tol = Fraction(2, 100) * D                        # |w - 1| <= 0.02  <=>  |w_int - D| <= 20971.52
    near1 = sum(1 for x in v.tolist() if abs(x - D) <= tol)
    near1_strict = sum(1 for x in v.tolist() if abs(x - D) < tol)
    print(f"  |w-1| <= 0.02 on {near1} cells (strict <: {near1_strict})")
    print(f"  w < 1/2 on {int((v * 2 < D).sum())} cells, w <= 1/2 on {int((v * 2 <= D).sum())}")
    print(f"  w > 3/2 on {int((2 * v > 3 * D).sum())} cells, w >= 3/2 on {int((2 * v >= 3 * D).sum())}")
    lines = np.zeros((L, L), dtype=bool)
    lines[:, 63] = True                               # horizontal line through the holes: x2 in [63,64]
    lines[55, :] = True
    lines[72, :] = True                               # vertical lines through the holes
    big = (2 * w > 3 * D) & onV
    print(f"  cells with w > 3/2 on the lines through the holes: {int((big & lines).sum())} of {int(big.sum())}")
    order = np.argsort(-w, axis=None)
    top = [np.unravel_index(k, w.shape) for k in order[:40]]
    on = sum(1 for (i, j) in top if lines[i, j])
    print(f"  of the 40 largest cells, {on} lie on these lines; the 10 largest:")
    for (i, j) in top[:10]:
        print(f"     cell ({i},{j}) w = {fr(w[i, j])} on_line={bool(lines[i, j])}")
    bnd = boundary_vertex_cells(mask)
    print(f"  cells with a vertex on dV: {int(bnd.sum())}; max w there: {fr(w[bnd].max())}; "
          f"all <= 1 - 2^-20: {bool((w[bnd] <= D - 1).all())}")
    nb = np.zeros((L, L), dtype=bool)
    for (hi, hj) in HOLES:
        nb[hi - 1:hi + 2, hj - 1:hj + 2] = True
    nb &= onV
    print("  cells next to the holes (8-neighbours):", sorted(fr(x).split(' = ')[1] for x in w[nb].tolist()))
    refl = w[::-1, :]                                  # x1 -> 128 - x1 maps cell i to 127 - i
    diff = np.abs(w - refl)
    print(f"  symmetry x1 -> 128 - x1: cells with w != reflected: {int((diff > 0).sum())}; "
          f"max |difference| = {fr(diff.max())}")
    refl2 = w[:, ::-1]
    print(f"  (for comparison, x2 -> 128 - x2: cells differing {int((np.abs(w - refl2) > 0).sum())}, "
          f"max {fr(np.abs(w - refl2).max())})")


if __name__ == "__main__":
    stats("../code/cert_inside_L128_g16_h1.txt", "inside certificate w")
    stats("../code/cert_cross_L128_g16_h1.txt", "crossing certificate f")
