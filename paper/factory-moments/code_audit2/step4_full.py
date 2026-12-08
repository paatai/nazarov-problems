"""Independent spot check (paper audit 2): Step 4 consistency of Lemma 4.1 over all k, on the grid of Sec. 6.

Evidence only. sum_j H_{2n,n}(k,j) K((j/n-xi) sqrt(n)/c0) >= 2^{-alpha/2} K((x-xi) sqrt(2n)/c0), x = k/(2n),
K(u) = (1+u^2)^{-beta/2}, beta = max{1, floor(2 alpha)} + 1, c0 = max{beta/2, beta/(4(1-2^{-alpha/2}))};
n in {4, 16, 64, 256, 1024}, xi in {0.5, 0.3, 0.05}, all k. Also the least c0 (on a grid) for which it holds.
"""
import numpy as np

from width_threshold import LAWS, NS, XIS


def margin(alpha, c0):
    beta = max(1, int(np.floor(2 * alpha))) + 1
    worst = np.inf
    for n in NS:
        for xi in XIS:
            for k, (y, pm) in enumerate(LAWS[n]):
                x = k / (2 * n)
                lhs = np.sum(pm * (1 + ((y - xi) * np.sqrt(n) / c0) ** 2) ** (-beta / 2))
                rhs = 2 ** (-alpha / 2) * (1 + ((x - xi) * np.sqrt(2 * n) / c0) ** 2) ** (-beta / 2)
                worst = min(worst, lhs / rhs - 1)
    return beta, worst


if __name__ == "__main__":
    for alpha in [0.25, 0.5, 0.9, 1.5, 3.0]:
        beta = max(1, int(np.floor(2 * alpha))) + 1
        c0 = max(beta / 2, beta / (4 * (1 - 2 ** (-alpha / 2))))
        _, m = margin(alpha, c0)
        lo, hi = 0.05, c0
        for _ in range(14):
            mid = (lo + hi) / 2
            if margin(alpha, mid)[1] >= 0:
                hi = mid
            else:
                lo = mid
        print(f"alpha={alpha:4.2f} beta={beta} c0={c0:.3f}: min rel. margin {m:.4f}; holds already for c0 >= {hi:.3f}"
              f" (bisection; assumes monotonicity in c0)")
