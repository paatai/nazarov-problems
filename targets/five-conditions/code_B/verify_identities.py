"""Exact (Fraction) verification of the node identities and of Theorem 1 (constructor_B.md, Section 1).

For random positive rational step weights on 2^N cells:
 (i)   potentials agree with code_A/dyadic.py (independent implementation of the five conditions);
 (ii)  E_w[s_c] - s = s(y^2 + 2xy);  E_w[Xbar_c] - Xbar = y m d - 4|xy| s;
 (iii) E_w[G_c] - G = D - ell,  E_v[G_c] - G = D' - ell   (G = Xbar^2/s, D = (m^2/s)(d-x)^2/(1-x^2),
       D' = (m^2/s)(d-y)^2/(1-y^2));
 (iv)  Bellman inequality: E_w[Psi_c] - Psi >= (3/4) y^2 s - (5/16) ell,  Psi = s - Xbar/2 + G/4;
 (v)   G <= T1 and G <= T2 at every node;
 (vi)  Theorem 1: P2 <= (16/3) Q + 3 T at every node (Q = max s, T = max T1), and the mirror P3 <= (16/3)Q + 3 max T2.
"""
import random
import sys
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/code_A")
from tree import build  # noqa: E402
from dyadic import evaluate_exact  # noqa: E402


def check(v, w, worst):
    nodes, N = build(v, w)
    res = evaluate_exact(v, w)
    # (i) cross-check with code_A
    for k in range(N + 1):
        for i in range(2 ** k):
            nd = nodes[(k, i)]
            b, a = nd["b"], nd["a"]
            assert nd["P2"] == res[k]["c12"][i], ("P2", k, i)
            assert nd["P3"] == res[k]["c13"][i], ("P3", k, i)
            assert nd["T1"] == res[k]["t01"][i], ("T1", k, i)
            assert nd["T2"] == res[k]["t02"][i], ("T2", k, i)
    Q = max(nd["s"] for nd in nodes.values())
    T = max(nd["T1"] for nd in nodes.values())
    T2max = max(nd["T2"] for nd in nodes.values())
    for k in range(N):
        for i in range(2 ** k):
            nd = nodes[(k, i)]
            L, R = nodes[(k + 1, 2 * i)], nodes[(k + 1, 2 * i + 1)]
            s, x, y, X, ell = nd["s"], nd["x"], nd["y"], nd["Xbar"], nd["ell"]
            pwL, pwR = (1 + y) / 2, (1 - y) / 2
            pvL, pvR = (1 + x) / 2, (1 - x) / 2
            m = (L["Xbar"] + R["Xbar"]) / 2
            # (ii)
            assert pwL * L["s"] + pwR * R["s"] - s == s * (y * y + 2 * x * y)
            if m > 0:
                d = (L["Xbar"] - R["Xbar"]) / (2 * m)
            else:
                d = Fraction(0)
            assert pwL * L["Xbar"] + pwR * R["Xbar"] - X == y * m * d - 4 * abs(x * y) * s
            # (iii)
            G = X * X / s
            GL, GR = L["Xbar"] ** 2 / L["s"], R["Xbar"] ** 2 / R["s"]
            D = m * m / s * (d - x) ** 2 / (1 - x * x)
            Dp = m * m / s * (d - y) ** 2 / (1 - y * y)
            assert pwL * GL + pwR * GR - G == D - ell
            assert pvL * GL + pvR * GR - G == Dp - ell
            # (iv)
            Psi = s - X / 2 + G / 4
            PsiL = L["s"] - L["Xbar"] / 2 + GL / 4
            PsiR = R["s"] - R["Xbar"] / 2 + GR / 4
            lhs = pwL * PsiL + pwR * PsiR - Psi
            rhs = Fraction(3, 4) * y * y * s - Fraction(5, 16) * ell
            assert lhs >= rhs
            # (v)
            assert G <= nd["T1"] and G <= nd["T2"]
    # (vi)
    P2max = max(nd["P2"] for nd in nodes.values())
    P3max = max(nd["P3"] for nd in nodes.values())
    bound = Fraction(16, 3) * Q + 3 * T
    assert P2max <= bound
    assert P3max <= Fraction(16, 3) * Q + 3 * T2max
    r = P2max / bound
    if r > worst[0]:
        worst[0] = r
    return r


def rand_weights(N, rng, mode):
    n = 2 ** N
    if mode == "uniform":
        v = [Fraction(rng.randint(1, 50), rng.randint(1, 50)) for _ in range(n)]
        w = [Fraction(rng.randint(1, 50), rng.randint(1, 50)) for _ in range(n)]
    elif mode == "anti":  # anticorrelated, heavy-tailed
        v, w = [], []
        for _ in range(n):
            e = rng.randint(-6, 6)
            v.append(Fraction(2) ** e * Fraction(rng.randint(1, 9), rng.randint(1, 9)))
            w.append(Fraction(2) ** (-e + rng.randint(-1, 1)) * Fraction(rng.randint(1, 9), rng.randint(1, 9)))
    else:  # sparse spikes
        v = [Fraction(1, 2 ** rng.randint(0, 10)) for _ in range(n)]
        w = [Fraction(2 ** rng.randint(0, 10)) if rng.random() < 0.2 else Fraction(1, 1000) for _ in range(n)]
    return v, w


if __name__ == "__main__":
    rng = random.Random(12345)
    worst = [Fraction(0)]
    count = 0
    for N in range(1, 7):
        for mode in ["uniform", "anti", "spike"]:
            for _ in range(40 if N < 6 else 10):
                v, w = rand_weights(N, rng, mode)
                check(v, w, worst)
                count += 1
    print("checked", count, "random trees exactly; all identities and inequalities hold")
    print("largest ratio P2max / ((16/3)Q + 3T) observed:", float(worst[0]))
