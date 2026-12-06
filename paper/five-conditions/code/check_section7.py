"""Checks for Section 7.

Run: python3 check_section7.py > check_section7.txt
Part 1 (Example 7.1) is a floating-point check; Part 2 (Lemma 7.4, Propositions 7.5, 7.7, Corollary 7.8) and
Part 3 (Remark 7.6(i)) are exact.
"""
import random
from fractions import Fraction as Fr

import numpy as np

from check_theorem1 import family
from fc_lib import brute, build, sqrt_le


def part_e1():
    print("== Example 7.1: v = 1, w = (3/4) t^(-1/4) on [0,1) (floating point)")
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
          " (1.3), (T1), (T2) vanish since D_I v = 0")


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
        # Lemma 7.4 (a), (b) (at the depth of the tree the truncation is exact: leaves carry no charge)
        assert t1 == t2 + Eg[J], "Lemma 7.4(a)"
        assert t1 == nd["G"] + ED[J], "Lemma 7.4(b)"
        assert t2 == nd["G"] + EDp[J], "Lemma 7.4(b), v-version"
        # Proposition 7.5, local form: t1 <= T'(1 + sqrt(2V) + 4V)
        assert sqrt_le(t1 - T * (1 + 4 * V), T, 2 * V), "Proposition 7.5"
        # Proposition 7.7
        assert t1 * t1 <= 16 * c12 * Gam[J], "Proposition 7.7(i)"
        assert sqrt_le(t1 - 4 * c12, 4, c12 * MM[J]), "Proposition 7.7(ii)"
        assert t1 * t1 <= 4 * T * KK[J] * c12, "Proposition 7.7(iii)"
        assert MM[J] <= Gam[J] and 4 * MM[J] <= T * KK[J], "Proposition 7.7(iii), bounds for M"
        # Corollary 7.8, quantitative forms
        if t1 >= 8 * c12 and c12 > 0:
            assert MM[J] >= t1 * t1 / (64 * c12), "Corollary 7.8 (M)"
        assert t1 <= T * (Fr(3, 2) + 5 * V), "Corollary 7.8 (V)"
        count += 10
    return count


def part_reductions():
    print("\n== Lemma 7.4, Propositions 7.5 and 7.7, Corollary 7.8 on random trees (exact arithmetic)")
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


def part_strict():
    print("\n== Remark 7.6(i): Proposition 7.5 fails in the strict reading (exact; the window is J = [0,1))")
    print("   (at the ancestors [0,2^k) all values are 2^-k times those at J, so they are not larger)")
    for eps in (Fr(1, 2), Fr(1, 10), Fr(1, 1000), Fr(1, 10 ** 6)):
        v = [Fr(3, 2) * eps, eps / 2, 2 - eps, 2 - eps]
        w = [Fr(3, 2), Fr(1, 2), Fr(1), Fr(1)]
        nodes, N = build(v, w)
        br = brute(v, w)
        for J, vals in br.items():
            for key, val in vals.items():
                assert val == nodes[J][key], ("brute force mismatch", J, key)
        J, K = nodes[(0, 0)], nodes[(1, 0)]
        assert (J["a"], J["b"], K["a"], K["b"]) == (1, 1, eps, 1)
        assert (J["x"], J["y"], K["x"], K["y"]) == (eps - 1, 0, Fr(1, 2), Fr(1, 2))
        assert all(nd["x"] == nd["y"] == 0 for key, nd in nodes.items() if key not in ((0, 0), (1, 0)))
        Vs = wsum(nodes, N, lambda nd: (nd["y"] - nd["x"]) ** 2 / (1 - nd["y"] ** 2))
        assert Vs[(0, 0)] == (1 - eps) ** 2 == max(Vs.values())
        assert J["t1s"] == eps / 2
        assert max(nd["t2s"] for nd in nodes.values()) == J["t2s"] == eps ** 2 / 2
        assert max(nd["t1"] for nd in nodes.values()) == eps == max(nd["t2"] for nd in nodes.values())
        V = Vs[(0, 0)]
        ratio = J["t1s"] / J["t2s"]
        assert ratio == 1 / eps
        # Proposition 7.5 in the strict reading would give ratio <= 1 + sqrt(2V) + 4V; decide ratio > that exactly
        fails = ratio - 1 - 4 * V > 0 and (ratio - 1 - 4 * V) ** 2 > 2 * V
        assert fails == (eps < Fr(1, 2)), "expected failure exactly for the small eps in this list"
        print(f"   eps = {str(eps):9s}: V = (1-eps)^2 = {float(V):.6f};  strict (T1) at J = eps/2;"
              f"  strict (T2) constant = eps^2/2;  ratio = {ratio} = 1/eps;"
              f"  inclusive constants: (T1) = (T2) = eps;"
              f"  ratio > 1 + sqrt(2V) + 4V: {fails}")
    print("   (1 + sqrt(2V) + 4V < 5 + sqrt 2 for V < 1, so the strict reading of Proposition 7.5 fails"
          " for every eps < 1/(5 + sqrt 2) = 0.1559...)")


if __name__ == "__main__":
    part_e1()
    part_reductions()
    part_strict()
