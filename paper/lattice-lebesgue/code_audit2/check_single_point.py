"""Independent check of the single-point additions in Section 8 (paper auditor 2).

For N = 8, 12: min over k in [-N/2, 3N/2)^2 minus Q_N of ||Q_N u {k}|| - ||Q_N||, on half-shifted grids of two sizes.
Also: the unshifted-grid value of ||Q_8|| for M = 256 (the grid of code/example_o.py for this check).
Single-threaded.
"""
import numpy as np


def grid_vals(N, M, shift):
    t = (np.arange(M) + shift) / M
    # F_{Q_N}(x) = D(x1) D(x2), D(t) = sum_{k<N} e(kt)
    D = np.exp(2j * np.pi * np.outer(t, np.arange(N))).sum(axis=1)
    return t, np.outer(D, D)


def run(N, M, shift=0.5):
    t, FQ = grid_vals(N, M, shift)
    n0 = np.mean(np.abs(FQ))
    lo, hi = -N // 2, 3 * N // 2
    best = []
    for k1 in range(lo, hi):
        e1 = np.exp(2j * np.pi * k1 * t)
        for k2 in range(lo, hi):
            if 0 <= k1 < N and 0 <= k2 < N:
                continue
            e2 = np.exp(2j * np.pi * k2 * t)
            d = np.mean(np.abs(FQ + np.outer(e1, e2))) - n0
            best.append((d, (k1, k2)))
    best.sort()
    return n0, best[:4], len(best)


if __name__ == "__main__":
    t, FQ = grid_vals(8, 256, 0.0)
    print(f"unshifted M=256: grid ||Q_8|| = {np.mean(np.abs(FQ)):.4f}")
    for N in [8, 12]:
        for M in [512, 1024]:
            n0, best, cnt = run(N, M)
            s = ", ".join(f"{d:.4f} at {k}" for d, k in best)
            print(f"N={N}, M={M} (shift 1/2): ||Q_N|| = {n0:.5f}; {cnt} points; smallest increments: {s}", flush=True)
