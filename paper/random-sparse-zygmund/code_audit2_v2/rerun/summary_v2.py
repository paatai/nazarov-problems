"""Numbers quoted in Section 11.3 (second pass) of the paper, from the outputs of
b1_nonadaptive.py, bohr2_adaptive.py and pseudorandom_sublevel.py in this directory.

(1) b1_nonadaptive.txt: which of the five sets has the smallest lambda = 1/C(E, A_n) in each row,
    and the ranges of lambda for the cell sets at the smallest and the largest n.
(2) bohr2_adaptive.txt: ratios box/periodized arc, the degenerate box, cluster sizes; and, for the
    run (n, seed, m) = (4000, 1, 0.5), the moduli D attaining min_D lambda([-m/2, m/2]^(D), A_n)
    (recomputed with the functions of bohr2_adaptive.py and the same seed; about one minute).
(3) pseudorandom_sublevel.txt: ranges of sqrt(n) max|chi_E^(r)|, of R - phi(m) and of lambda(E).
(4) Theorem 1.11 with p = 0.6, m = 1/4, s = 2, b = 1: the smallest n for which the conditions on n
    hold, and the smallest n for which the first term of the bound is at most 1/2 (both are
    monotone in n in the range considered; computed in log10 n by bisection with mpmath).

Usage: OMP_NUM_THREADS=2 python3 summary_v2.py > summary_v2.txt
"""
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
sys.dont_write_bytecode = True

import mpmath as mp
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def rows_b1():
    rows = []
    with open(os.path.join(HERE, "b1_nonadaptive.txt")) as fh:
        for line in fh:
            parts = line.split()
            if not parts or not parts[0][0].isdigit():
                continue
            p, n, N, seed, m = parts[:5]
            vals = [float(x) for x in parts[6:11]]
            rows.append((float(p), int(n), int(seed), float(m), vals))
    return rows


def part1():
    rows = rows_b1()
    names = ["arc", "cells", "karcs", "per", "bohr2"]
    counts = {name: [] for name in names}
    for p, n, seed, m, v in rows:
        j = int(np.argmin(v))
        counts[names[j]].append((p, n, seed, m, v[0] / v[j]))
    print(f"(1) rows: {len(rows)}")
    for name in names:
        lst = counts[name]
        if name == "arc":
            print(f"    smallest = arc: {len(lst)} rows")
        elif lst:
            ratios = [x[-1] for x in lst]
            print(f"    smallest = {name}: {len(lst)} rows, arc/smallest in [{min(ratios):.2f}, {max(ratios):.2f}]: "
                  + "; ".join(f"p={x[0]} n={x[1]} seed={x[2]} m={x[3]} ({x[4]:.2f})" for x in lst))
    for p in sorted({r[0] for r in rows}):
        ns = sorted({r[1] for r in rows if r[0] == p})
        for m in (0.25, 0.5):
            for n in (ns[0], ns[-1]):
                vals = [r[4][1] for r in rows if r[0] == p and r[1] == n and r[3] == m]
                print(f"    cells p={p} m={m} n={n}: lambda in [{min(vals):.3f}, {max(vals):.3f}]")


def part2():
    runs = []
    with open(os.path.join(HERE, "bohr2_adaptive.txt")) as fh:
        for line in fh:
            parts = line.split()
            if not parts or not parts[0][0].isdigit():
                continue
            n, N, seed, m = int(parts[0]), int(parts[1]), int(parts[2]), float(parts[3])
            per_min, Dstar, bohr_min = float(parts[6]), int(parts[7]), float(parts[8])
            box = parts[9].strip("()").split(",")
            ratio = float(parts[10])
            clus = (int(parts[11].strip("(,")), int(parts[12].strip(")")))
            runs.append((n, seed, m, per_min, Dstar, bohr_min, box, ratio, clus))
    print(f"(2) runs: {len(runs)}")
    nondeg = [r for r in runs if abs(r[7] - 1.0) > 1e-9]
    deg = [r for r in runs if abs(r[7] - 1.0) <= 1e-9]
    print(f"    ratio bohr_min/per_min over the {len(nondeg)} other runs: [{min(r[7] for r in nondeg):.3f}, "
          f"{max(r[7] for r in nondeg):.3f}]")
    for r in deg:
        print(f"    ratio 1 in run n={r[0]} seed={r[1]} m={r[2]}: box (D1,D2,h1,h2) = ({','.join(r[6][:4])})")
    print(f"    largest components, L=1: [{min(r[8][0] for r in runs)}, {max(r[8][0] for r in runs)}], "
          f"L=2: [{min(r[8][1] for r in runs)}, {max(r[8][1] for r in runs)}]")
    for r in runs:
        D1, D2 = int(r[6][0]), int(r[6][1])
        print(f"    n={r[0]} seed={r[1]} m={r[2]}: D* = {r[4]}, minimizing pair ({D1},{D2}), "
              f"contains D*: {r[4] in (D1, D2)}")
    from bohr2_adaptive import P, per_values
    from common import random_A
    n, seed, m = 4000, 1, 0.5
    rng = np.random.default_rng(31 + 1000 * seed + n)
    A, N = random_A(n, P, rng)
    pv = per_values(A, n, m)
    vmin = pv[1:].min()
    tied = [d for d in range(1, n) if abs(pv[d] - vmin) < 1e-12]
    print(f"    run n={n} seed={seed} m={m}: min_D lambda = {vmin:.4e}, attained at D = {tied}")


def part3():
    rows = []
    with open(os.path.join(HERE, "pseudorandom_sublevel.txt")) as fh:
        for line in fh:
            parts = line.split()
            if not parts or not parts[0][0].isdigit():
                continue
            rows.append([float(parts[4])] + [float(x) for x in parts[6:10]])
    print(f"(3) rows: {len(rows)}")
    big = [r[1] for r in rows]
    print(f"    sqrt(n) max|chi^| in [{min(big):.3f}, {max(big):.3f}]")
    for m in (0.25, 0.5):
        sel = [r for r in rows if r[0] == m]
        dev = max(abs(r[2] - r[3]) for r in sel)
        lam = [r[4] for r in sel]
        print(f"    m={m}: phi = {sel[0][3]:.4f}, max |R - phi| = {dev:.4f}, lambda(E) in [{min(lam):.4f}, {max(lam):.4f}]")


def part4():
    mp.mp.dps = 50
    p, m, s, b = mp.mpf("0.6"), mp.mpf(1) / 4, 2, 1
    c = (m / 2) * (m / 28) ** (2 * s - 2)

    def L(x):
        return mp.log(8) + (b + 1) * x * mp.log(10)

    def cond(x):
        return (1 - p) / 2 * x * mp.log(10) - mp.log(4100 * L(x) ** 2 / c ** 2)

    def first_term(x):
        return mp.log(mp.factorial(s) * (1024 * L(x) ** 3 / c ** 2) ** s) + (p - s * (1 - p)) * x * mp.log(10)

    def solve(f, target, lo, hi):
        for _ in range(200):
            mid = (lo + hi) / 2
            if f(mid) >= target:
                hi = mid
            else:
                lo = mid
        return hi

    x1 = solve(cond, 0, mp.mpf(1), mp.mpf(1000))
    x2 = solve(lambda x: -first_term(x), mp.log(2), mp.mpf(1), mp.mpf(2000))
    print(f"(4) c_2(1/4) = {mp.nstr(c, 6)}; the conditions on n hold for log10 n >= {mp.nstr(x1, 6)}; "
          f"the first term is <= 1/2 for log10 n >= {mp.nstr(x2, 6)}")


if __name__ == "__main__":
    part1()
    part2()
    part3()
    part4()
