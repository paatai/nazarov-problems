"""Exact (Fraction) checks of the N3 reductions in constructor_B.md, Section 3.

 (a) identity  T1(J) = T2(J) + E_w[ sum_I ((y_I - x_I)/2) (T2(I_-) - T2(I_+)) ]  (finite trees, potentials 0 at leaves);
     and the G-form T1(J) = G(J) + E_w[sum D], T2(J) = G(J) + E_v[sum D'];
 (b) Proposition 3.2: T1 <= T' (1 + sqrt(3V) + 4V),  V = sup_J E_w^J[ sum (y-x)^2/(1-y^2) ],  T' = sup T2;
 (c) Proposition 3.3: T1(J) <= 2 sqrt(T' * K(J) * P2(J)),  K(J) = E_w^J[sum 4x^2]  (P2(J) = (1.2)(J)/<w>_J).
"""
import math
import random
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from tree import build  # noqa: E402
from verify_identities import rand_weights  # noqa: E402


def wpot(nodes, N, charge):
    """w-walk potential of a node charge: returns dict node -> sum_{I' subset I} pi_w(I->I') charge(I')."""
    out = {}
    for i in range(2 ** N):
        out[(N, i)] = Fraction(0)
    for k in range(N - 1, -1, -1):
        for i in range(2 ** k):
            nd = nodes[(k, i)]
            y = nd["y"]
            out[(k, i)] = charge(k, i) + (1 + y) / 2 * out[(k + 1, 2 * i)] + (1 - y) / 2 * out[(k + 1, 2 * i + 1)]
    return out


def vpot(nodes, N, charge):
    out = {}
    for i in range(2 ** N):
        out[(N, i)] = Fraction(0)
    for k in range(N - 1, -1, -1):
        for i in range(2 ** k):
            x = nodes[(k, i)]["x"]
            out[(k, i)] = charge(k, i) + (1 + x) / 2 * out[(k + 1, 2 * i)] + (1 - x) / 2 * out[(k + 1, 2 * i + 1)]
    return out


def check(v, w, worst):
    nodes, N = build(v, w)

    def cross(k, i):
        nd = nodes[(k, i)]
        return (nd["y"] - nd["x"]) / 2 * (nodes[(k + 1, 2 * i)]["T2"] - nodes[(k + 1, 2 * i + 1)]["T2"])

    def mD(k, i):
        L, R = nodes[(k + 1, 2 * i)], nodes[(k + 1, 2 * i + 1)]
        m = (L["Xbar"] + R["Xbar"]) / 2
        if m == 0:
            return Fraction(0), Fraction(0)
        nd = nodes[(k, i)]
        d = (L["Xbar"] - R["Xbar"]) / (2 * m)
        s, x, y = nd["s"], nd["x"], nd["y"]
        return m * m / s * (d - x) ** 2 / (1 - x * x), m * m / s * (d - y) ** 2 / (1 - y * y)

    C = wpot(nodes, N, cross)
    SD = wpot(nodes, N, lambda k, i: mD(k, i)[0])
    SDp = vpot(nodes, N, lambda k, i: mD(k, i)[1])
    Vp = wpot(nodes, N, lambda k, i: (nodes[(k, i)]["y"] - nodes[(k, i)]["x"]) ** 2 / (1 - nodes[(k, i)]["y"] ** 2))
    Kp = wpot(nodes, N, lambda k, i: 4 * nodes[(k, i)]["x"] ** 2)
    Tp = max(nd["T2"] for nd in nodes.values())
    V = max(Vp.values())
    for k in range(N):
        for i in range(2 ** k):
            nd = nodes[(k, i)]
            G = nd["Xbar"] ** 2 / nd["s"]
            assert nd["T1"] == nd["T2"] + C[(k, i)]                      # (a)
            assert nd["T1"] == G + SD[(k, i)] and nd["T2"] == G + SDp[(k, i)]
            # (c), compared in squared form to stay exact
            assert nd["T1"] ** 2 <= 4 * Tp * Kp[(k, i)] * nd["P2"]
    T1max = max(nd["T1"] for nd in nodes.values())
    bound_b = float(Tp) * (1 + math.sqrt(3 * float(V)) + 4 * float(V))
    assert float(T1max) <= bound_b * (1 + 1e-12)                        # (b)
    if bound_b > 0 and V > 0:
        worst[0] = max(worst[0], float(T1max) / bound_b)


if __name__ == "__main__":
    rng = random.Random(2026)
    worst = [0.0]
    cnt = 0
    for N in range(1, 7):
        for mode in ["uniform", "anti", "spike"]:
            for _ in range(30 if N < 6 else 8):
                v, w = rand_weights(N, rng, mode)
                check(v, w, worst)
                cnt += 1
    print("checked", cnt, "random trees exactly: identity (a), G-forms, Prop 3.3 (c) at every node, Prop 3.2 (b) at the sup")
    print("largest ratio sup T1 / [T'(1+sqrt(3V)+4V)] over trees with V>0:", worst[0])
