"""Numerical sanity check of the 3-periodic family (constructor A, Theorem 3(b)).

Configuration (period 3): weight a at 3Z, weight b at 3Z+(1+delta) and 3Z-(1+delta).
1D kernel k(t) = sign(t)|t|^(-beta), beta in (0,1).
Claim: with a/b = -A2(delta)/A1(delta) the regularised field W_reg is constant (= 0) on the support.

A1, A2 are computed (i) by Hurwitz zeta differences and (ii) by brute-force symmetric sums
of the full configuration around each support point (independent of the decomposition).
"""
import mpmath as mp
import numpy as np

mp.mp.dps = 30


def A1(delta, beta):
    # sum_{n>=0} [(3n+1+delta)^-beta - (3n+2-delta)^-beta]
    return 3 ** (-beta) * (mp.zeta(beta, (1 + delta) / 3) - mp.zeta(beta, (2 - delta) / 3))


def A2(delta, beta):
    # sum_{n>=0} [(3n+2+2delta)^-beta - (3n+1-2delta)^-beta]
    return 3 ** (-beta) * (mp.zeta(beta, (2 + 2 * delta) / 3) - mp.zeta(beta, (1 - 2 * delta) / 3))


def A1_series(delta, beta, N=200000):
    n = np.arange(N, dtype=float)
    return np.sum((3 * n + 1 + delta) ** (-beta) - (3 * n + 2 - delta) ** (-beta))


def brute_W(points, weights, p_index, M):
    """Symmetric partial sum of sum_{q != p} w_q k(p-q) over |p-q| <= M (window centred at p)."""
    p = points[p_index]
    d = p - points
    mask = (np.abs(d) <= M) & (np.arange(len(points)) != p_index)
    return np.sum(weights[mask] * np.sign(d[mask]) * np.abs(d[mask]) ** (-beta_glob))


if __name__ == "__main__":
    for beta in [0.1, 0.3, 0.5, 0.7, 0.9]:
        beta_glob = beta
        print(f"beta = {beta}")
        for delta in [-0.24, -0.1, 0.0, 0.1, 0.25, 0.4, 0.49]:
            a1 = A1(mp.mpf(delta), beta)
            a2 = A2(mp.mpf(delta), beta)
            ratio = -a2 / a1
            # brute force
            Mper = 200000
            m = np.arange(-Mper, Mper + 1)
            pts = np.concatenate([3.0 * m, 3.0 * m + 1 + delta, 3.0 * m - 1 - delta])
            wts = np.concatenate([float(ratio) * np.ones_like(m, dtype=float), np.ones_like(m, dtype=float),
                                  np.ones_like(m, dtype=float)])
            order = np.argsort(pts)
            pts, wts = pts[order], wts[order]
            i0 = np.searchsorted(pts, 0.0)
            i1 = np.searchsorted(pts, 1 + delta)
            i2 = np.searchsorted(pts, 2 - delta)
            M = 3.0 * Mper / 2
            W0 = brute_W(pts, wts, i0, M)
            W1 = brute_W(pts, wts, i1, M)
            W2 = brute_W(pts, wts, i2, M)
            print(f"  delta={delta:+.2f}  A1={float(a1):+.6f}  A2={float(a2):+.6f}  a/b={float(ratio):.6f}  "
                  f"W(0)={W0:+.2e} W(1+d)={W1:+.2e} W(2-d)={W2:+.2e}  (A1 series check {A1_series(delta, beta):+.6f})")
