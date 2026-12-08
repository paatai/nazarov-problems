"""Two clusters of n = N/2 frequencies (spacing eps) separated by a gap g*n: growth of the frequency-ordered
Gram-Schmidt basis (weights 'leb' = 1_{[-1,2]} and 'semi'), sup over I and the location of the maximum.
Usage: python3 gs_two_clusters.py dps
"""
import sys
import mpmath as mp
import gs_test
from gs_test import hat

mp.mp.dps = int(sys.argv[1]) if len(sys.argv) > 1 else 360
gs_test.DPS = mp.mp.dps


def gs_sup(xis, kind, ngrid=121):
    n = len(xis)
    G = mp.matrix(n, n)
    for j in range(n):
        for k in range(j, n):
            G[j, k] = hat(xis[k] - xis[j], kind)
            G[k, j] = mp.conj(G[j, k])
    L = mp.cholesky(G)
    A = mp.inverse(L).H
    best = (0, None, None)
    for i in range(ngrid):
        x = mp.mpf(i) / (ngrid - 1)
        ex = [mp.expj(xi * x) for xi in xis]
        for m in range(n):
            v = abs(mp.fsum(A[j, m] * ex[j] for j in range(m + 1)))
            if v > best[0]:
                best = (v, m, x)
    return best


if __name__ == "__main__":
    e = mp.mpf('0.05')
    for g in [1, 2]:
        for N in [32, 64, 96, 128]:
            n = N // 2
            xis = [e * j for j in range(n)] + [g * n + e * j for j in range(n)]
            for kind in ['leb', 'semi']:
                v, m, x = gs_sup(xis, kind)
                print(f"gap={g}n N={N:3d} {kind}: GS sup={float(v):.4f} at m={m} x={float(x):.3f}", flush=True)
