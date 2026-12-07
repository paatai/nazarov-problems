"""Best ratio E|W_tau| / E sqrt(tau) over stopping times tau <= N of the simple random walk from 0 (dyadic martingales
with unit increments), computed by bisection on lam: value(lam) = sup_tau E|W_tau| - lam E sqrt(tau) is > 0 iff lam < best.
Single core."""
import sys
import numpy as np


def value(lam, N, first=1.0):
    # first step has size `first` (>0), later steps size 1; S^2 = first^2 + (k-1) after k>=1 steps
    V_next = None
    for k in range(N, 0, -1):
        # positions after k steps on the branch where the first step was +first (the other branch is symmetric)
        pos = first + np.arange(-(k - 1), k, 2)
        q = np.sqrt(first ** 2 + (k - 1))
        payoff = np.abs(pos) - lam * q
        if k == N:
            V = payoff
        else:
            cont = 0.5 * (V_next[:-1] + V_next[1:])
            V = np.maximum(payoff, cont)
        V_next = V
    # time 0: must take the first step (stopping at 0 gives 0); by symmetry both branches equal
    return V_next[0]


def best_ratio(N, first=1.0):
    lo, hi = 0.5, 1.5
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        if value(mid, N, first) > 0:
            lo = mid
        else:
            hi = mid
    return lo


if __name__ == "__main__":
    for N in [10, 30, 100, 300, 1000, 3000]:
        out = [f"N={N:5d}"]
        for first in [1.0, 2.0, 4.0]:
            out.append(f"first={first:g}: {best_ratio(N, first):.5f}")
        print("  ".join(out), flush=True)
