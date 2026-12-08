"""Convergence study of brute-force symmetric sums for the 3-periodic family.

For the reflectionless choice a/b = -A2/A1 the windowed sums W_M(p) (window |q-p|<=M centred at the
support point p) must tend to the same constant at p = 0, 1+delta, 2-delta.  We show
|W_M(1+delta) - W_M(0)| -> 0 at the rate M^(-beta) (edge effect of the window),
while for a wrong ratio a/b the difference converges to a non-zero limit.
"""
import mpmath as mp
import numpy as np

mp.mp.dps = 30


def A1(delta, beta):
    return 3 ** (-beta) * (mp.zeta(beta, (1 + delta) / 3) - mp.zeta(beta, (2 - delta) / 3))


def A2(delta, beta):
    return 3 ** (-beta) * (mp.zeta(beta, (2 + 2 * delta) / 3) - mp.zeta(beta, (1 - 2 * delta) / 3))


def windowed(p, pts, wts, M, beta):
    d = p - pts
    mask = (np.abs(d) <= M) & (np.abs(d) > 1e-12)
    return np.sum(wts[mask] * np.sign(d[mask]) * np.abs(d[mask]) ** (-beta))


def config(delta, ratio, Mper):
    m = np.arange(-Mper, Mper + 1, dtype=float)
    pts = np.concatenate([3 * m, 3 * m + 1 + delta, 3 * m - 1 - delta])
    wts = np.concatenate([ratio * np.ones_like(m), np.ones_like(m), np.ones_like(m)])
    return pts, wts


if __name__ == "__main__":
    for beta, delta in [(0.3, 0.25), (0.5, -0.1), (0.7, 0.4)]:
        r = float(-A2(mp.mpf(delta), beta) / A1(mp.mpf(delta), beta))
        print(f"beta={beta}, delta={delta}, reflectionless ratio a/b={r:.10f}")
        pts, wts = config(delta, r, 2_000_000)
        ptsw, wtsw = config(delta, 1.3 * r, 2_000_000)
        for M in [3e2, 3e3, 3e4, 3e5, 3e6]:
            diff = windowed(1 + delta, pts, wts, M, beta) - windowed(0.0, pts, wts, M, beta)
            diffw = windowed(1 + delta, ptsw, wtsw, M, beta) - windowed(0.0, ptsw, wtsw, M, beta)
            print(f"   M={M:9.0f}  W(1+d)-W(0) = {diff:+.3e}   (times M^beta: {diff * M ** beta:+.4f})"
                  f"   wrong ratio 1.3*a/b: {diffw:+.6f}")
