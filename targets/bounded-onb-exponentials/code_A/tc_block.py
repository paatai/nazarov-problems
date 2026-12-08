"""Explicit candidate constructions for the two-cluster space (constructor_A §6.3), weight 1_{[-1,2]}:
(a) block-Löwdin: GS ONB V1 of cluster 1, V2 = e^{iDx}V1 (ONB of cluster 2), then [V1 V2] G^{-1/2};
(b) GS in interleaved frequency order; (c) GS in reversed order.  Reports sup over a grid of I and sigma_max of the
cross-Gram X (cosine of the smallest principal angle between the two cluster subspaces).  Output tc_block.txt.
"""
import sys
import numpy as np
import mpmath as mp
import gs_test
from gs_test import hat

mp.mp.dps = int(sys.argv[1]) if len(sys.argv) > 1 else 300
gs_test.DPS = mp.mp.dps
import tc_optimize as T


def coeffs(xis):
    n = len(xis)
    G = mp.matrix(n, n)
    for j in range(n):
        for k in range(n):
            G[j, k] = hat(xis[k] - xis[j], 'leb')
    return mp.inverse(mp.cholesky(G)).H     # column m: coefficients of the m-th GS function


def block_lowdin(n, D, e, ngrid):
    xis = [e * j for j in range(n)]
    A = coeffs(xis)
    X = mp.matrix(n, n)                     # X[k,l] = <e^{iDx} v_l, v_k>
    Hm = mp.matrix(n, n)
    for j in range(n):
        for jp in range(n):
            Hm[jp, j] = hat(D + xis[j] - xis[jp], 'leb')
    X = A.H * Hm * A
    Xd = np.array([[complex(X[k, l]) for l in range(n)] for k in range(n)])
    V1 = np.zeros((ngrid, n), complex)
    xs = [mp.mpf(i) / (ngrid - 1) for i in range(ngrid)]
    for i, x in enumerate(xs):
        ex = [mp.expj(xi * x) for xi in xis]
        for m in range(n):
            V1[i, m] = complex(mp.fsum(A[j, m] * ex[j] for j in range(m + 1)))
    ph = np.array([complex(mp.expj(D * x)) for x in xs])
    V = np.hstack([V1, ph[:, None] * V1])
    G = np.block([[np.eye(n), Xd], [Xd.conj().T, np.eye(n)]])
    ev, Q = np.linalg.eigh(G)
    Gm = Q @ np.diag(ev ** -0.5) @ Q.conj().T
    s = np.linalg.svd(Xd, compute_uv=False)
    return np.abs(V @ Gm).max(), s.max(), np.abs(V).max()


if __name__ == "__main__":
    e = mp.mpf('0.05')
    for n in [int(a) for a in sys.argv[2:]] or [16, 32]:
        for Dfac in [mp.mpf(1) / 2, 1, 2]:
            D = Dfac * n
            bl, smax, blocks = block_lowdin(n, D, e, 801)
            c1 = [e * j for j in range(n)]
            c2 = [D + e * j for j in range(n)]
            inter = [v for pair in zip(c1, c2) for v in pair]
            gi = np.abs(T.onb_on_grid(inter, 801)).max()
            gr = np.abs(T.onb_on_grid((c1 + c2)[::-1], 801)).max()
            print(f"n={n:3d} D={float(Dfac):.1f}n: block-Lowdin={bl:.4f} (sigma_max(X)={smax:.6f}, cluster ONBs {blocks:.4f})"
                  f"  GS interleaved={gi:.4f}  GS reversed={gr:.4f}", flush=True)
