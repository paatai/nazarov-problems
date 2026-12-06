"""Exact (Fraction) checks of the N3 statements in constructor_B.md, Section 3.

Finite trees (potentials vanish at the leaves).  tau2 = T2-potential, gamma = ((y-x)/2)(tau2(I_+) - tau2(I_-)).
 Lemma 3.1  (a) T1(J) = T2(J) + E_w^J[sum gamma]
            (b) T1(J) = G(J) + E_w^J[sum D],  T2(J) = G(J) + E_v^J[sum D']
 Prop 3.2   sup T1 <= T'(1 + sqrt(2V) + 4V),   V = sup_J E_w^J[sum (y-x)^2/(1-y^2)],  T' = sup T2
 Prop 3.3   (i)   T1(J)^2 <= 16 P2(J) Gam(J),            Gam(J) = E_w^J[sum G]
            (ii)  T1(J) <= 4 P2(J) + 4 sqrt(P2(J) M(J)),  M(J)   = E_w^J[sum x^2 m^2/s]
            (iii) T1(J)^2 <= 4 T' K(J) P2(J),            K(J)   = E_w^J[sum 4x^2]
"""
import math
import random
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from tree import build  # noqa: E402
from verify_identities import rand_weights  # noqa: E402


def pot(nodes, N, charge, walk):
    """walk-potential of a node charge: node -> sum_{I' subset I} pi(I->I') charge(I'); walk 'w' uses y, 'v' uses x."""
    out = {(N, i): Fraction(0) for i in range(2 ** N)}
    for k in range(N - 1, -1, -1):
        for i in range(2 ** k):
            t = nodes[(k, i)]["y" if walk == "w" else "x"]
            out[(k, i)] = charge(k, i) + (1 + t) / 2 * out[(k + 1, 2 * i)] + (1 - t) / 2 * out[(k + 1, 2 * i + 1)]
    return out


def check(v, w, worst):
    nodes, N = build(v, w)

    def kids(k, i):
        return nodes[(k + 1, 2 * i)], nodes[(k + 1, 2 * i + 1)]

    def gamma(k, i):
        nd = nodes[(k, i)]
        L, R = kids(k, i)
        return (nd["y"] - nd["x"]) / 2 * (L["T2"] - R["T2"])

    def m_of(k, i):
        L, R = kids(k, i)
        return (L["Xbar"] + R["Xbar"]) / 2

    def DD(k, i):
        L, R = kids(k, i)
        m = m_of(k, i)
        if m == 0:
            return Fraction(0), Fraction(0)
        nd = nodes[(k, i)]
        d = (L["Xbar"] - R["Xbar"]) / (2 * m)
        s, x, y = nd["s"], nd["x"], nd["y"]
        return m * m / s * (d - x) ** 2 / (1 - x * x), m * m / s * (d - y) ** 2 / (1 - y * y)

    nd_ = lambda k, i: nodes[(k, i)]  # noqa: E731
    C = pot(nodes, N, gamma, "w")
    SD = pot(nodes, N, lambda k, i: DD(k, i)[0], "w")
    SDp = pot(nodes, N, lambda k, i: DD(k, i)[1], "v")
    Vp = pot(nodes, N, lambda k, i: (nd_(k, i)["y"] - nd_(k, i)["x"]) ** 2 / (1 - nd_(k, i)["y"] ** 2), "w")
    Kp = pot(nodes, N, lambda k, i: 4 * nd_(k, i)["x"] ** 2, "w")
    Gp = pot(nodes, N, lambda k, i: nd_(k, i)["Xbar"] ** 2 / nd_(k, i)["s"], "w")
    Mp = pot(nodes, N, lambda k, i: nd_(k, i)["x"] ** 2 * m_of(k, i) ** 2 / nd_(k, i)["s"], "w")
    Tp = max(nd["T2"] for nd in nodes.values())
    V = max(Vp.values())
    for k in range(N):
        for i in range(2 ** k):
            nd = nodes[(k, i)]
            T1, P2 = nd["T1"], nd["P2"]
            G = nd["Xbar"] ** 2 / nd["s"]
            assert T1 == nd["T2"] + C[(k, i)]                                   # 3.1(a)
            assert T1 == G + SD[(k, i)] and nd["T2"] == G + SDp[(k, i)]         # 3.1(b)
            assert T1 ** 2 <= 16 * P2 * Gp[(k, i)]                              # 3.3(i)
            assert T1 <= 4 * P2 or (T1 - 4 * P2) ** 2 <= 16 * P2 * Mp[(k, i)]  # 3.3(ii)
            assert T1 ** 2 <= 4 * Tp * Kp[(k, i)] * P2                          # 3.3(iii)
    T1max = max(nd["T1"] for nd in nodes.values())
    bound = float(Tp) * (1 + math.sqrt(2 * float(V)) + 4 * float(V))
    assert float(T1max) <= bound * (1 + 1e-12)                                  # 3.2
    if bound > 0 and V > 0:
        worst[0] = max(worst[0], float(T1max) / bound)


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
    print("checked", cnt, "random trees exactly: Lemma 3.1(a),(b) and Prop 3.3(i)-(iii) at every node, Prop 3.2 at the sup")
    print("largest ratio sup T1 / [T'(1+sqrt(2V)+4V)] over trees with V>0:", worst[0])
