r"""Independent check of Lemma B1 (constructor_B.md, Section 2), written from the statement only.

Lemma B1: for G in T, grid of N intervals of length l = 1/N, 0 <= s <= l, gamma, beta in (0,1]:
    m((G+s)\G) <= m(W_gamma \ G) + m(G cap B_gamma) + m(G cap B_beta) + s/(beta l) m(G),
W_gamma = union of grid intervals J with m(G cap J) >= gamma l, B_gamma = the others; for N = 1 the last term may be dropped.
The inequality is per section (it is then integrated over omega), so one section suffices.

Part 1: exhaustive over all 2^K subsets of Z/K (unions of cells), K = 16, all N | K, all integer shifts 0 <= s <= l,
        all thresholds gamma, beta in {k/l} (these are the only distinct values on the lattice) plus a tiny one.
Part 2: hill climbing (random bit flips) maximizing Delta - RHS on finer lattices, including the N = 1 version without leak.
Exact integer arithmetic in units of cells (s/(beta l) m(G) is a rational number; compared exactly via fractions).
"""
import itertools
from fractions import Fraction
import numpy as np

rng = np.random.default_rng(2026)


def terms(g, N, s):
    """g: (S, K) bool array of sets; returns per-set Delta and helper arrays (cells)."""
    S, K = g.shape
    l = K // N
    delta = np.sum(np.roll(g, s, axis=1) & ~g, axis=1)
    dens = g.reshape(S, N, l).sum(axis=2)
    mG = g.sum(axis=1)
    return delta, dens, mG, l


def rhs_exact(dens, mG, l, s, gk, bk, N):
    """gamma = gk/l, beta = bk/l (integers gk, bk >= 1 in cell units). Returns (RHS * bk, bk), integers.
    For N = 1 the leak term is omitted (the stronger form claimed in the lemma).
    Integer bk is the worst case: for beta in ((k-1)/l, k/l] the set B_beta is the same and the leak term is smallest at k/l."""
    white = dens >= gk
    gain = np.sum(np.where(white, l - dens, 0), axis=1)
    black_g = np.sum(np.where(~white, dens, 0), axis=1)
    black_b = np.sum(np.where(dens < bk, dens, 0), axis=1)
    base = gain + black_g + black_b
    if N > 1:
        return base * bk + s * mG, bk
    return base * bk, bk


def part1(K=16):
    allsets = ((np.arange(2 ** K)[:, None] >> np.arange(K)[None, :]) & 1).astype(bool)
    worst = Fraction(0)
    nchecks = 0
    viol = 0
    for N in [d for d in range(1, K + 1) if K % d == 0]:
        l = K // N
        for s in range(0, l + 1):
            delta, dens, mG, _ = terms(allsets, N, s)
            for gk in range(1, l + 1):
                for bk in range(1, l + 1):
                    r, den = rhs_exact(dens, mG, l, s, gk, bk, N)
                    lhs = delta * den
                    nchecks += len(lhs)
                    viol += int(np.sum(lhs > r))
                    pos = r > 0
                    if pos.any():
                        q = np.max(lhs[pos] / r[pos])
                        worst = max(worst, Fraction(q).limit_denominator(10 ** 6))
    return nchecks, viol, float(worst)


def part2(K, trials, steps):
    worst = 0.0
    viol = 0
    for _ in range(trials):
        N = int(rng.choice([d for d in [1, 2, 4, 8, 16, 32, 64] if K % d == 0 and d <= K]))
        l = K // N
        s = int(rng.integers(0, l + 1))
        gk = int(rng.integers(1, l + 1))
        bk = int(rng.integers(1, l + 1))
        g = rng.random((1, K)) < rng.uniform(0.02, 0.6)

        def score(gg):
            d, dens, mG, _ = terms(gg, N, s)
            r, den = rhs_exact(dens, mG, l, s, gk, bk, N)
            return int(d[0]) * den - int(r[0]), (int(d[0]) * den) / max(int(r[0]), 1)

        best, bestq = score(g)
        for _ in range(steps):
            h = g.copy()
            idx = rng.integers(0, K, size=int(rng.integers(1, 4)))
            h[0, idx] = ~h[0, idx]
            sc, q = score(h)
            if sc >= best:
                g, best, bestq = h, sc, q
        if best > 0:
            viol += 1
        worst = max(worst, bestq)
    return viol, worst


if __name__ == "__main__":
    n, v, w = part1(16)
    print(f"Part 1 (exhaustive, K=16, all N|16, all s<=l, all gamma,beta on the lattice, N=1 without leak term): "
          f"{n} (set, parameter) checks, violations = {v}, max LHS/RHS = {w:.4f}")
    for K, trials, steps in [(64, 300, 400), (256, 200, 400)]:
        v, w = part2(K, trials, steps)
        print(f"Part 2 (hill climbing, K={K}, {trials} random parameter draws x {steps} flips): "
              f"violations = {v}, max LHS/RHS found = {w:.4f}")
