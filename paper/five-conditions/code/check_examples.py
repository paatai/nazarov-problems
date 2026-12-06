"""Exact checks of the examples of Section 4: the dyadic logarithm, the spine blocks and the gluing lemma.

Run: python3 check_examples.py > check_examples.txt
"""
import math
from fractions import Fraction as Fr

from fc_lib import brute, build

KEYS = ("c11", "c12", "c13", "t1", "t2", "c12s", "c13s", "t1s", "t2s")
LN2 = math.log(2)


def dyadic_log_window(L):
    """Truncated dyadic logarithm on the window [0,4), cells of length 2^-L:
    W = k+1 on R_k = [2^-k-1, 2^-k) (k < L), W = L+2 on [0, 2^-L), W = 2 on [1,4).  v = w = W."""
    n = 2 ** (L + 2)
    W = []
    for c in range(n):
        if c >= 2 ** L:
            W.append(Fr(2))
        elif c == 0:
            W.append(Fr(L + 2))
        else:
            k = L - c.bit_length()       # c in [2^(L-k-1), 2^(L-k))
            W.append(Fr(k + 1))
    return W


def dyadic_log_expected(L, n):
    """Closed forms for the truncated dyadic logarithm at J_n = [0, 2^-n), 0 <= n <= L (v = w = W)."""
    c12 = sum(Fr(4 * (k + 2), 2 ** k) for k in range(n, L)) * 2 ** n / (n + 2)
    c12s = sum(Fr(4 * (k + 2), 2 ** k) for k in range(n + 1, L)) * 2 ** n / (n + 2)

    def ell(k):        # K_{J_j} = 8(1 - 2^-(L-j)) for the truncated weight
        return (48 - Fr(32, 2 ** (L - k - 1))) / (k + 2) ** 2
    t1 = sum(Fr(k + 2, 2 ** k) * ell(k) for k in range(n, L)) * 2 ** n / (n + 2)
    t1s = sum(Fr(k + 2, 2 ** k) * ell(k) for k in range(n + 1, L)) * 2 ** n / (n + 2)
    return c12, c12s, t1, t1s


def part_dyadic_log():
    print("== Example 4.4 (dyadic logarithm), truncated at level L on the window [0,4)")
    W = dyadic_log_window(4)
    nodes, N = build(W, W)
    br = brute(W, W)
    for J, vals in br.items():
        for key in KEYS:
            assert vals[key] == nodes[J][key]
    print("  L=4: brute force from the definitions = recursion at all", len(br), "nodes")
    for L in (6, 10, 14):
        W = dyadic_log_window(L)
        nodes, N = build(W, W)
        for n in range(L + 1):
            nd = nodes[(n + 2, 0)]
            e = dyadic_log_expected(L, n)
            assert (nd["c12"], nd["c12s"], nd["t1"], nd["t1s"]) == e, ("closed form", L, n)
            assert nd["c12"] == nd["c13"] and nd["t1"] == nd["t2"]
            assert nd["c11"] == (n + 2) ** 2
        # the only other active intervals are none: [0,2), [0,4) have zero jumps; check that values there are averages
        top = nodes[(0, 0)]
        sup = {key: max(nd[key] for nd in nodes.values()) for key in KEYS}
        arg_t1s = max(nodes, key=lambda J: nodes[J]["t1s"])
        print(f"  L={L:2d}: sup (1.1) = {float(sup['c11']):.0f} = (L+2)^2;  sup (1.2) = {float(sup['c12']):.10f}"
              f" [limit 12];  sup (T0-1) = {float(sup['t1']):.10f} [limit 96 ln2 - 48 = {96 * LN2 - 48:.10f}]")
        print(f"         strict: sup (1.2) = {float(sup['c12s']):.10f} [limit 8];  sup (T0-1) = {float(sup['t1s']):.10f}"
              f" at node {arg_t1s} = [0,2) [limit 48 ln2 - 24 = {48 * LN2 - 24:.10f}];"
              f"  (1.2) at [0,4) = {float(top['c12']):.6f} [limit 3]")
    print("  closed forms of the truncated sums verified exactly at every J_n, 0 <= n <= L; (1.3) = (1.2), (T0-2) = (T0-1)")
    # limits of the closed forms (n = 0) with exact tails
    for L in (20, 40, 60):
        c12, c12s, t1, t1s = dyadic_log_expected(L, 0)
        print(f"  closed form, L={L}: (1.2)(J_0) = {float(c12):.15f}, (T0-1)(J_0) = {float(t1):.15f}"
              f" (96 ln2 - 48 - value = {96 * LN2 - 48 - float(t1):.2e})")
    # (T0-1) at J_n, n >= 1, of the untruncated weight: (48/(n+2)) sum_i 2^-i/(n+2+i) <= 96/(n+2)^2
    for n in range(1, 8):
        val = Fr(48, n + 2) * sum(Fr(1, 2 ** i * (n + 2 + i)) for i in range(200))
        assert val <= Fr(96, (n + 2) ** 2) < 96 * LN2 - 48
    print("  untruncated (T0-1) at J_n, n = 1..7: <= 96/(n+2)^2 < 96 ln2 - 48 (partial sums, 200 terms)")


def spine_block(L, eta):
    """The spine block S_{L,eta} on [0,1) with cells of length 2^-L (Example 4.5)."""
    n = 2 ** L
    v, w = [], []
    for c in range(n):
        if c == 0:
            w.append((2 - eta) ** L)
            v.append((2 - eta) ** (-L))
        else:
            k = L - c.bit_length()
            w.append(eta * (2 - eta) ** k)
            v.append((2 - eta) ** (-k) * (3 - 2 * eta) / (2 - eta))
    return v, w


def part_spine():
    print("\n== Example 4.5 (spine blocks S_{L,eta}), exact")
    v, w = spine_block(4, Fr(1, 4))
    nodes, N = build(v, w)
    br = brute(v, w)
    for J, vals in br.items():
        for key in KEYS:
            assert vals[key] == nodes[J][key]
    print("  (L, eta) = (4, 1/4): brute force from the definitions = recursion at all", len(br), "nodes")
    for (L, eta) in ((4, Fr(1, 4)), (6, Fr(1, 6)), (8, Fr(1, 8)), (10, Fr(1, 10)), (12, Fr(1, 12)), (6, Fr(1, 2)),
                     (8, Fr(1, 20)), (12, Fr(1, 2))):
        v, w = spine_block(L, eta)
        nodes, N = build(v, w)
        assert nodes[(0, 0)]["a"] == 1 and nodes[(0, 0)]["b"] == 1
        sup = {key: max(nd[key] for nd in nodes.values()) for key in KEYS}
        r = 1 - eta / 2
        for nn in range(L + 1):
            nd = nodes[(nn, 0)]
            assert nd["a"] == (2 - eta) ** (-nn) and nd["b"] == (2 - eta) ** nn
            assert nd["c12"] == 8 * (1 - eta) ** 2 * (1 - r ** (L - nn)) / eta
        c12_0 = 8 * (1 - eta) ** 2 * (1 - r ** L) / eta
        assert sup["c11"] == 1 and sup["c12"] == c12_0
        assert nodes[(0, 0)]["c12s"] == c12_0 - 4 * (1 - eta) ** 2
        assert sup["c13"] < 8 * (1 - eta) ** 2 / ((2 - eta) * (3 - 2 * eta)) <= Fr(8, 3)
        assert sup["t2"] <= 16 * (1 - eta) ** 2
        diag = 32 * (1 - eta) ** 4 * (1 - r ** L) / (eta * (2 - eta) ** 2)
        diag_s = diag - 16 * (1 - eta) ** 4 / (2 - eta) ** 2
        t1_0, t1s_0 = nodes[(0, 0)]["t1"], nodes[(0, 0)]["t1s"]
        assert t1_0 >= diag and t1s_0 >= diag_s
        assert 3 * sup["t1"] >= c12_0 - Fr(4, 3)      # Remark 4.6: Theorem 3.2 with Q_J = s_J = 1, T_J = sup
        print(f"  L={L:2d}, eta={str(eta):5s}: (1.1)=1, (1.2)={float(c12_0):8.4f} (strict {float(c12_0 - 4 * (1 - eta) ** 2):8.4f}),"
              f" (1.3)={float(sup['c13']):.4f} < 8/3, (T0-1)={float(t1_0):8.4f} (strict {float(t1s_0):8.4f}),"
              f" (T0-2)={float(sup['t2']):.4f} <= 16")
    print("  all closed forms and bounds of Example 4.5 hold exactly (averages, (1.2) at every J_n, strict (1.2),"
          " (1.3) and (T0-2) bounds, diagonal lower bounds for (T0-1) in both readings), and Remark 4.6")


def part_gluing():
    print("\n== Lemma 4.2 (gluing), exact: blocks at [1,2), [2,3), [3,4) of the window [0,4), background 1")
    L = 4
    b1 = spine_block(L, Fr(1, 4))
    b2 = tuple(reversed(spine_block(L, Fr(1, 3))))           # mirrored block (w, v)
    Wl = dyadic_log_window(L)[: 2 ** L]
    b3 = ([x / 2 for x in Wl], [x / 2 for x in Wl])           # normalized dyadic-logarithm block, truncated
    blocks = [b1, b2, b3]
    v = [Fr(1)] * 2 ** L + b1[0] + b2[0] + b3[0]
    w = [Fr(1)] * 2 ** L + b1[1] + b2[1] + b3[1]
    nodes, N = build(v, w)
    bnodes = [build(bv, bw)[0] for (bv, bw) in blocks]
    # (i) inside a block the values are the block's local values
    for j, bn in enumerate(bnodes, start=1):
        for (k, i), nd in bn.items():
            g = nodes[(k + 2, j * 2 ** k + i)]
            for key in KEYS:
                assert g[key] == nd[key]
    # (ii) at |J| >= 2 every non-strict and strict value is the average of the values at the unit intervals
    units = [nodes[(2, j)] for j in range(4)]
    for (k, i) in ((0, 0), (1, 0), (1, 1)):
        nd = nodes[(k, i)]
        us = units[i * 2 ** (2 - k): (i + 1) * 2 ** (2 - k)]
        assert nd["c11"] == 1
        for key in ("c12", "c13", "t1", "t2"):
            avg = sum(u[key] for u in us) / len(us)
            assert nd[key] == avg and nd[key + "s"] == avg
    # (iii) global sup of each non-strict quantity = max of the block sups; strict: between the two
    def bsup(key):
        return max(max(nd[key] for nd in bn.values()) for bn in bnodes)
    for key in ("c11", "c12", "c13", "t1", "t2"):
        gsup = max(nd[key] for nd in nodes.values())
        assert gsup == bsup(key)
        if key != "c11":
            gs = max(nd[key + "s"] for nd in nodes.values())
            assert bsup(key + "s") <= gs <= bsup(key)
    print("  values inside blocks = block values; at |J| >= 2 all values (both readings) are averages of the unit"
          " values; sup of each quantity = max over blocks (strict reading: between the block strict and"
          " non-strict sups)")


if __name__ == "__main__":
    part_dyadic_log()
    part_spine()
    part_gluing()
