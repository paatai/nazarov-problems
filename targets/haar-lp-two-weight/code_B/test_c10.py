"""Sanity check of conds.py on constructor A's saturated spine C10 (alpha=2: all v-mass at the bottom)."""
import numpy as np
from conds import all_consts, normalized, uniform_norm_lb, quadA_chain_lb


def spine(n, p, alpha, eta=1.0):
    theta = alpha ** (-1.0 / (p - 1))
    N = 2 ** n
    v = np.zeros(N)
    w = np.zeros(N)
    # ring R_k = [2^-k-1, 2^-k) for k < n ; bottom J_n = [0, 2^-n)
    for k in range(n):
        lo, hi = N >> (k + 1), N >> k
        v[lo:hi] = eta * alpha ** k * (2 - alpha)
        w[lo:hi] = theta ** k * (2 - theta)
    v[0] = eta * alpha ** n
    w[0] = theta ** n
    v = np.maximum(v, 1e-14 * v.max())
    return v, w


if __name__ == "__main__":
    p = 3.0
    for alpha in [2.0, 1.9]:
        for n in [6, 8, 10, 12]:
            v, w = spine(n, p, alpha)
            c = all_consts(v, w, p)
            cn = normalized(c, p)
            line = " ".join(f"{k}={cn[k]:.3f}" for k in ["B1", "B2", "B3", "B4", "B5", "LT"])
            if n <= 10:
                q = quadA_chain_lb(v, w, p)
                nn, _ = uniform_norm_lb(v, w, p, iters=100, restarts=2)
                line += f" quadA>={q:.3f} N>={nn:.3f}"
            print(f"alpha={alpha} n={n}: {line}")
