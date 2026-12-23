# Curated by Paata Ivanisvili
# Hostile audit A: Corollary 2.3 (iteration of Lemma 2.2) for very tight clusters, M = 2, multiprecision.
# K nodes; T = 3^l s, t = 2^l s; A = -log s_K(T); A_0 = 2^{-l} A + (5M/2) log T + 2M + 1.
# The corollary: N(t, e^{-A_0}) >= K / [2^{M+2} (3 + 2 log T)^M]^l.  Printed: the true proportion N/K.
import math
import mpmath as mp
import numpy as np

rng = np.random.default_rng(23)
M = 2


def sv(X, t):
    """all singular values of P_t(R^2) -> C^X, through the K x K Gram matrix"""
    K = len(X)
    T = []
    for x in X:
        row = []
        for c in x:
            a, b = mp.mpf(1), c
            r = [a, b * mp.sqrt(2)]
            for _ in range(2, t + 1):
                a, b = b, 2 * c * b - a
                r.append(b * mp.sqrt(2))
            row.append(r[: t + 1])
        T.append(row)
    G = mp.matrix(K, K)
    for i in range(K):
        for j in range(i + 1):
            v = mp.mpf(1)
            for r in range(M):
                v *= mp.fsum(p * q for p, q in zip(T[i][r], T[j][r]))
            G[i, j] = G[j, i] = v
    return sorted((mp.sqrt(abs(e)) for e in mp.eigsy(G, eigvals_only=True)), reverse=True)


def test(name, X, s, l, dps):
    mp.mp.dps = dps
    T, t = 3 ** l * s, 2 ** l * s
    hi, lo = sv(X, T), sv(X, t)
    A = -mp.log(hi[-1])
    A0 = A / 2 ** l + mp.mpf(5 * M) / 2 * mp.log(T) + 2 * M + 1
    n = sum(v >= mp.exp(-A0) for v in lo)
    b = len(X) / (2 ** (M + 2) * (3 + 2 * math.log(T)) ** M) ** l
    print(f"{name}: K = {len(X)}, T = {T}, t = {t}, l = {l}: A = {mp.nstr(A, 5)}, A_0 = {mp.nstr(A0, 5)}, N(t, e^-A_0) = {n}, proportion {n / len(X):.3f} (guaranteed: N >= {b:.3f})", flush=True)
    assert n >= b


def cluster(K, eps, dps, curve=None):
    mp.mp.dps = dps
    c = [mp.mpf("0.21"), mp.mpf("-0.13")]
    X = []
    for _ in range(K):
        u, v = (mp.mpf(float(a)) for a in rng.uniform(-1, 1, 2))
        if curve == "line":
            v = u / 3
        if curve == "parabola":
            v = u * u
        if curve == "near a line":
            v = u / 3 + v * mp.mpf("1e-20")
        X.append((c[0] + eps * u, c[1] + eps * v))
    return X


if __name__ == "__main__":
    E = mp.mpf("1e-30")
    test("cluster 1e-30", cluster(15, E, 500), 3, 1, 500)
    test("cluster 1e-30", cluster(15, E, 500), 1, 2, 500)
    test("cluster 1e-30", cluster(36, E, 900), 5, 1, 900)
    test("cluster 1e-30", cluster(36, E, 900), 2, 2, 900)
    test("cluster 1e-30 on a line", cluster(12, E, 900, "line"), 5, 1, 900)
    test("cluster 1e-30 on a line", cluster(12, E, 900, "line"), 2, 2, 900)
    test("cluster 1e-30 on a parabola", cluster(18, E, 900, "parabola"), 5, 1, 900)
    test("cluster 1e-30 on a parabola", cluster(18, E, 900, "parabola"), 2, 2, 900)
    test("cluster 1e-30 near a line", cluster(18, E, 900, "near a line"), 5, 1, 900)
    test("cluster 1e-30 near a line", cluster(18, E, 900, "near a line"), 2, 2, 900)
