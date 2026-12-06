"""Least supersolution with boundary data B~ = 1/(1+x^2) frozen on [0,1] (instead of 1-A^{-1}).
Its constant c' is an (unconditional-route) target for upper bounds: c <= c'.  Floating point.
"""
import sys
import numpy as np
from explore1 import Phi, M
from explore4 import Psi, ratio_closure


def run(n=12, sweeps=4000, tol=2e-16):
    K = 2 ** n
    half = K // 2
    s = np.arange(K + 1) / K
    g = np.empty(K + 1)
    g[half:] = np.sqrt(np.maximum(1.0 / s[half:] - 1.0, 0.0))  # G = B~^{-1} on [1/2,1]
    g[0] = np.inf
    g[1:half] = 1.0
    klo = int(0.10 * K)
    for sw in range(sweeps):
        old = g[1:half].copy()
        c = ratio_closure(s, g, 1, half)
        order = range(klo, half) if sw % 2 == 0 else range(half - 1, klo - 1, -1)
        for k in order:
            j = np.arange(1, k + 1)
            a = g[k - j]; b = g[k + j]
            fin = np.isfinite(a)
            vals = np.ones(k)
            vals[fin] = M(a[fin], b[fin])
            v = vals.max()
            if v > g[k]:
                g[k] = v
        if np.max(g[1:half] - old) < tol:
            break
    return ratio_closure(s, g, 1, half), sw


if __name__ == "__main__":
    for n in range(9, int(sys.argv[1]) + 1 if len(sys.argv) > 1 else 13):
        c, sw = run(n)
        print(f"n={n} c'_lower={c:.12f} sweeps={sw}", flush=True)
