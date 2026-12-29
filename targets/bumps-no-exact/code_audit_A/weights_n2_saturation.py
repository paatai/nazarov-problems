# Curated by Paata Ivanisvili
"""Hostile audit A, N019: addition (H3), n = 2: P_Q(u_K)P_Q(v_K) for cubes centred at the centre of a disc of generation k
(the disc nearest to x_1 = 1/2) with side 2^{m-k}, -5 <= m <= 4. The largest value must stay bounded when K grows."""
import numpy as np

EPS = 1 / 16


def disc(nr):
    """nearly uniform points in the unit disc: 1+3 nr (nr+1) points on nr circles"""
    n = 1 + 3 * nr * (nr + 1)
    p = [(0.0, 0.0)]
    for i in range(1, nr + 1):
        q = np.sqrt((1 + 3 * i * i) / n)
        p += [(q * np.cos(2 * np.pi * j / (6 * i)), q * np.sin(2 * np.pi * j / (6 * i))) for j in range(6 * i)]
    return np.array(p)


fine, coarse = disc(20), disc(2)
gx = (np.arange(2 ** 14) + 0.5) / 2 ** 14
for K in (4, 6, 8, 10, 12):
    h = 2.0 ** (-K)
    out = []
    for k in range(1, min(K, 8) + 1):
        idx = 2 ** (k - 1) if k > 1 else 0
        c = np.array([(idx + 0.5) / 2 ** k, 2.0 ** (-k)])
        for m in range(4, -6, -1):
            l = 2.0 ** (m - k)
            pu = np.mean([np.mean((l + np.hypot(gx - c[0], c[1] + t * h)) ** (-4.0)) for t in (0.125, 0.375, 0.625, 0.875)])
            pv = 0.0
            for kk in range(1, K + 1):
                cc = (np.arange(2 ** kk) + 0.5) / 2 ** kk
                r = EPS * 2.0 ** (-kk)
                D = fine if kk == k else coarse
                pv += sum(np.sum((l + np.hypot(cc + a * r - c[0], 2.0 ** (-kk) + b * r - c[1])) ** (-4.0)) for a, b in D) * 8.0 ** (-kk) / len(D)
            out.append((l ** 4 * pu * pv, k, m))
    out.sort(reverse=True)
    print("K=%2d  largest value %.4f at generation k=%d, side 2^%d" % (K, out[0][0], out[0][1], out[0][2] - out[0][1]))
