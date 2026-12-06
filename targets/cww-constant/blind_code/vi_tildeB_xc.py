"""Least supersolution with B~ = 1/(1+x^2) frozen on [0, x_c]; prints its constant (lower-bound VI).
Floating point exploration: how much does freezing B~ beyond x=1 cost?
"""
import sys
import numpy as np
from explore1 import Phi, M
from explore4 import ratio_closure


def run(n, xc, sweeps=4000, tol=2e-16):
    K = 2 ** n
    half = K // 2
    s = np.arange(K + 1) / K
    g = np.ones(K + 1)
    sc = 1.0 / (1.0 + xc * xc)
    frozen = s >= sc
    g[frozen] = np.sqrt(np.maximum(1.0 / s[frozen] - 1.0, 0.0))
    g[0] = np.inf
    kf = int(np.argmax(frozen))      # first frozen index
    klo = int(0.10 * K)
    for sw in range(sweeps):
        old = g[1:kf].copy()
        ratio_closure(s, g, 1, kf)
        order = range(klo, kf) if sw % 2 == 0 else range(kf - 1, klo - 1, -1)
        for k in order:
            jm = min(k, K - k)
            j = np.arange(1, jm + 1)
            a = g[k - j]; b = g[k + j]
            fin = np.isfinite(a)
            vals = np.ones(jm)
            vals[fin] = M(a[fin], b[fin])
            v = vals.max()
            if v > g[k]:
                g[k] = v
        if np.max(g[1:kf] - old) < tol:
            break
    return ratio_closure(s, g, 1, kf), sw


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 11
    for xc in [1.0, 1.02, 1.05, 1.1, 1.2, 1.3]:
        c, sw = run(n, xc)
        print(f"n={n} x_c={xc}: c(x_c)_lower = {c:.10f}  sweeps={sw}", flush=True)
