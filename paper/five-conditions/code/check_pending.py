"""Checks for Section 7 (statements under independent verification).

Run: python3 check_pending.py > check_pending.txt
Part 1 (Example 7.1) is a floating-point check; Part 2 (Lemma 7.4, Propositions 7.5, 7.7, Corollary 7.8) is exact.
"""
import random
from fractions import Fraction as Fr

import numpy as np

from check_theorem1 import family
from fc_lib import build, sqrt_le


def part_e1():
    print("== Block E1: v = 1, w = (3/4) t^(-1/4) on [0,1) (floating point)")
    print("   (1.2) at [0,2^-k) equals 2^(k/4) times its value at [0,1) (homogeneity); predicted value at [0,1): 1/2")

    def P(t):
        return t ** 0.75          # primitive of w

    for D in (8, 12, 16, 20, 24):
        total = 0.0
        for j in range(D):
            h = 2.0 ** -j
            lo = np.arange(2 ** j) * h
            mid, hi = lo + h / 2, lo + h
            left = (P(mid) - P(lo)) / (h / 2)
            right = (P(hi) - P(mid)) / (h / 2)
            total += float(np.sum((left - right) ** 2) * h)
        print(f"   levels < {D:2d}: |J|^-1 sum (D_I w)^2 <v>_I |I| / <w>_J at J = [0,1): {total:.8f}")
    print("   strict (1.2) at [0,h) >= (1/2) 2^(1/4) x (1.2) at [0,h/2): both unbounded as h -> 0;"
          " (1.3), (T0-1), (T0-2) vanish since D_I v = 0")


def wsum(nodes, N, phi, walk="w"):
    """Phi(I) = sum_{I' subset I} pi(I -> I') phi(I') for the w-walk (or v-walk), computed bottom-up."""
    out = {}
    for k in range(N, -1, -1):
        for i in range(2 ** k):
            nd = nodes[(k, i)]
            val = phi(nd)
            if k < N:
                p = nd["y"] if walk == "w" else nd["x"]
                val += (1 + p) / 2 * out[(k + 1, 2 * i)] + (1 - p) / 2 * out[(k + 1, 2 * i + 1)]
            out[(k, i)] = val
    return out


def local_max(N, vals):
    out = {}
    for k in range(N, -1, -1):
        for i in range(2 ** k):
            m = vals[(k, i)]
            if k < N:
                m = max(m, out[(k + 1, 2 * i)], out[(k + 1, 2 * i + 1)])
            out[(k, i)] = m
    return out


def check_tree(v, w):
    nodes, N = build(v, w)
    count = 0
    for (k, i), nd in nodes.items():
        if k < N:
            L, R = nodes[(k + 1, 2 * i)], nodes[(k + 1, 2 * i + 1)]
            m, md = (L["K"] + R["K"]) / 2, (L["K"] - R["K"]) / 2
            nd["m"] = m
            nd["D"] = (md - m * nd["x"]) ** 2 / (nd["s"] * (1 - nd["x"] ** 2))
            nd["Dp"] = (md - m * nd["y"]) ** 2 / (nd["s"] * (1 - nd["y"] ** 2))
            nd["gamma"] = (nd["y"] - nd["x"]) / 2 * (L["t2"] - R["t2"])
        else:
            nd["m"] = nd["D"] = nd["Dp"] = nd["gamma"] = Fr(0)
        nd["G"] = nd["K"] ** 2 / nd["s"]
    Eg = wsum(nodes, N, lambda nd: nd["gamma"])
    ED = wsum(nodes, N, lambda nd: nd["D"])
    EDp = wsum(nodes, N, lambda nd: nd["Dp"], walk="v")
    Vs = wsum(nodes, N, lambda nd: (nd["y"] - nd["x"]) ** 2 / (1 - nd["y"] ** 2))
    Gam = wsum(nodes, N, lambda nd: nd["G"])
    MM = wsum(nodes, N, lambda nd: nd["x"] ** 2 * nd["m"] ** 2 / nd["s"])
    KK = wsum(nodes, N, lambda nd: 4 * nd["x"] ** 2)
    Vloc = local_max(N, Vs)
    Tp = local_max(N, {J: nd["t2"] for J, nd in nodes.items()})
    for J, nd in nodes.items():
        t1, t2, c12, V, T = nd["t1"], nd["t2"], nd["c12"], Vloc[J], Tp[J]
        # Lemma 7.2 (a), (b) (at the depth of the tree the truncation is exact: leaves carry no charge)
        assert t1 == t2 + Eg[J], "Lemma 7.2(a)"
        assert t1 == nd["G"] + ED[J], "Lemma 7.2(b)"
        assert t2 == nd["G"] + EDp[J], "Lemma 7.2(b), v-version"
        # Proposition 7.3, local form: t1 <= T'(1 + sqrt(2V) + 4V)
        assert sqrt_le(t1 - T * (1 + 4 * V), T, 2 * V), "Proposition 7.3"
        # Proposition 7.4
        assert t1 * t1 <= 16 * c12 * Gam[J], "Proposition 7.4(i)"
        assert sqrt_le(t1 - 4 * c12, 4, c12 * MM[J]), "Proposition 7.4(ii)"
        assert t1 * t1 <= 4 * T * KK[J] * c12, "Proposition 7.4(iii)"
        assert MM[J] <= Gam[J] and 4 * MM[J] <= T * KK[J], "Proposition 7.4, bounds for M"
        # Corollary 7.5, quantitative forms
        if t1 >= 8 * c12 and c12 > 0:
            assert MM[J] >= t1 * t1 / (64 * c12), "Corollary 7.5 (M)"
        if T > 0:
            assert 5 * V >= t1 / T - Fr(3, 2), "Corollary 7.5 (V)"
        count += 10
    return count


def part_reductions():
    print("\n== Lemma 7.2, Propositions 7.3-7.4, Corollary 7.5 on random trees (exact arithmetic)")
    rng = random.Random(7)
    names = ["uniform", "heavy", "one-weight", "spikes", "cascade", "spine-random"]
    total = trees = 0
    for (N, count) in ((3, 120), (4, 80), (5, 40), (6, 20), (7, 8)):
        for name in names:
            for _ in range(count):
                v, w = family(rng, name, N)
                total += check_tree(v, w)
                trees += 1
    print(f"   trees: {trees}; exact checks: {total}; no failure")


if __name__ == "__main__":
    part_e1()
    part_reductions()
