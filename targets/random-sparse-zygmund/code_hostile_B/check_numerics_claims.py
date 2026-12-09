"""Hostile check of two wording claims of constructor_B.md §7.

(1) §7(a): "In most rows the arc [0,m) is the smallest; a periodized arc ... is sometimes smaller, by a factor up to 9."
    Parses code_B/b1_nonadaptive.txt (plain text table) and counts.
(2) §7(b): "The minimizing pairs always contain the progression-rich modulus."
    Re-runs the per-modulus values of code_B/bohr2_adaptive.py for the run (n, seed, m) = (4000, 1, 0.5)
    (same RNG seeding, the constructor's own functions) and lists the moduli tied at the minimum.
"""
import os
import sys

import numpy as np

sys.dont_write_bytecode = True  # never write into code_B/
HERE = os.path.dirname(os.path.abspath(__file__))
CODE_B = os.path.join(HERE, "..", "code_B")
sys.path.insert(0, CODE_B)


def part1():
    rows = []
    with open(os.path.join(CODE_B, "b1_nonadaptive.txt")) as fh:
        for line in fh:
            parts = line.split()
            if not parts or not parts[0][0].isdigit():
                continue
            p, n, N, seed, m = parts[:5]
            vals = [float(x) for x in parts[6:11]]
            rows.append((p, int(n), int(seed), m, vals))
    names = ["arc", "cells", "karcs", "per", "bohr2"]
    arc_min = 0
    others = []
    for p, n, seed, m, v in rows:
        j = int(np.argmin(v))
        if j == 0:
            arc_min += 1
        else:
            others.append((p, n, seed, m, names[j], v[0] / v[j]))
    print(f"(1) rows: {len(rows)}; arc smallest in {arc_min}; otherwise:")
    for o in others:
        print(f"    p={o[0]} n={o[1]} seed={o[2]} m={o[3]}: smallest = {o[4]}, arc/smallest = {o[5]:.2f}")


def part2():
    from bohr2_adaptive import per_values, P
    from common import random_A

    n, seed, m = 4000, 1, 0.5
    rng = np.random.default_rng(31 + 1000 * seed + n)
    A, N = random_A(n, P, rng)
    pv = per_values(A, n, m)
    order = np.argsort(pv[1:]) + 1
    vmin = pv[order[0]]
    tied = [int(d) for d in range(1, n) if abs(pv[d] - vmin) < 1e-12]
    print(f"(2) run n={n} seed={seed} m={m}: per_min = {vmin:.4e}; D* = {int(order[0])}; top-6 = {[int(d) for d in order[:6]]}")
    print(f"    moduli tied at the minimum (|pv - min| < 1e-12): {len(tied)}: {tied[:40]}")
    for d in (136, 139, 220):
        print(f"    pv[{d}] = {pv[d]:.4e}")


if __name__ == "__main__":
    part1()
    part2()
