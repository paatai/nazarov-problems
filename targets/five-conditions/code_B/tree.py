"""Node-level quantities of the five NTV conditions on a finite dyadic tree over [0,1).

Input: cell values v[i], w[i] (i < 2^N), positive; weights are constant on the cells of generation N.
Convention at a node I with averages a = <v>_I, b = <w>_I:
  left child  : a(1+x), b(1+y)        right child: a(1-x), b(1-y)
  s = a b, Xbar(I) = |I|^{-1} sum_{I' subset I} |D v||D w| |I'|  (= sum 4|x'y'| s' |I'|/|I|)
  m = (Xbar_L + Xbar_R)/2, Xbar_L = m(1+d), Xbar_R = m(1-d)
  ell = 4|xy|(4|xy| s + Xbar_L + Xbar_R)
Potentials (normalized left-hand sides, sums over I subset J including J):
  P2  = (1.2)/<w>_J  = sum 4 y^2 s  along the w-walk (child probabilities (1+-y)/2)
  P3  = (1.3)/<v>_J  = sum 4 x^2 s  along the v-walk ((1+-x)/2)
  T1  = (T0-1)/<w>_J = sum ell along the w-walk
  T2  = (T0-2)/<v>_J = sum ell along the v-walk
Works with fractions.Fraction (exact) or floats.
"""
from fractions import Fraction


def build(v, w):
    n = len(v)
    N = n.bit_length() - 1
    assert 2 ** N == n == len(w)
    A = [None] * (N + 1)
    B = [None] * (N + 1)
    A[N] = list(v)
    B[N] = list(w)
    for k in range(N - 1, -1, -1):
        A[k] = [(A[k + 1][2 * i] + A[k + 1][2 * i + 1]) / 2 for i in range(2 ** k)]
        B[k] = [(B[k + 1][2 * i] + B[k + 1][2 * i + 1]) / 2 for i in range(2 ** k)]
    zero = v[0] * 0
    nodes = {}
    for i in range(n):
        nodes[(N, i)] = dict(a=A[N][i], b=B[N][i], s=A[N][i] * B[N][i], x=zero, y=zero,
                             Xbar=zero, ell=zero, P2=zero, P3=zero, T1=zero, T2=zero, leaf=True)
    for k in range(N - 1, -1, -1):
        for i in range(2 ** k):
            a, b = A[k][i], B[k][i]
            L, R = nodes[(k + 1, 2 * i)], nodes[(k + 1, 2 * i + 1)]
            x = (L["a"] - R["a"]) / (2 * a)
            y = (L["b"] - R["b"]) / (2 * b)
            s = a * b
            axy = abs(x * y)
            Xbar = 4 * axy * s + (L["Xbar"] + R["Xbar"]) / 2
            ell = 4 * axy * (4 * axy * s + L["Xbar"] + R["Xbar"])
            pwL, pwR = (1 + y) / 2, (1 - y) / 2
            pvL, pvR = (1 + x) / 2, (1 - x) / 2
            nodes[(k, i)] = dict(
                a=a, b=b, s=s, x=x, y=y, Xbar=Xbar, ell=ell,
                P2=4 * y * y * s + pwL * L["P2"] + pwR * R["P2"],
                P3=4 * x * x * s + pvL * L["P3"] + pvR * R["P3"],
                T1=ell + pwL * L["T1"] + pwR * R["T1"],
                T2=ell + pvL * L["T2"] + pvR * R["T2"],
                leaf=False)
    return nodes, N


def sups(nodes):
    keys = ["s", "P2", "P3", "T1", "T2"]
    return {k: max(nd[k] for nd in nodes.values()) for k in keys}
