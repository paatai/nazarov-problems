"""Unrestricted lower-bound value iteration (all dyadic splits + ratio closure) for increasing n,
warm-started from level n-1.  Floating point (numerical evidence; every iterate is a valid lower
bound in exact arithmetic).  Prints c_lower(n) to compare with the anchor-chain value.
"""
import sys, time
import numpy as np
from explore1 import Phi, M, bridge
from explore4 import Psi, ratio_closure


def sweep(s, g, klo, half, direction):
    order = range(klo, half) if direction == 0 else range(half - 1, klo - 1, -1)
    for k in order:
        j = np.arange(1, k + 1)
        a = g[k - j]
        b = g[k + j]
        fin = np.isfinite(a)
        vals = np.empty(k)
        vals[~fin] = 1.0
        vals[fin] = M(a[fin], b[fin])
        v = vals.max()
        if v > g[k]:
            g[k] = v


def run_level(n, g_prev=None, max_sweeps=2000, tol=2e-16):
    K = 2 ** n
    half = K // 2
    s = np.arange(K + 1) / K
    t, A = bridge(n)
    g = np.ones(K + 1)
    g[half:] = A[::-1]
    g[0] = np.inf
    if g_prev is None:
        g[1:half] = 1.0
    else:
        # warm start: values at even indices from previous level (valid lower bounds), odd: neighbour min
        g[0:K + 1:2] = np.maximum(g[0:K + 1:2], g_prev)
        g[1:half:2] = np.minimum(g[0:half - 1:2], g[2:half + 1:2])
        g[half:] = A[::-1]
        g[0] = np.inf
    klo = int(0.10 * K)
    c = 0.0
    for sw in range(max_sweeps):
        old = g[1:half].copy()
        c = ratio_closure(s, g, 1, half)
        sweep(s, g, klo, half, sw % 2)
        d = np.max(g[1:half] - old)
        if d < tol:
            break
    c = ratio_closure(s, g, 1, half)
    return g, c, sw


if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 15
    nstart = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    g = None if nstart == 8 else np.load(f"/tmp/vi_g_{nstart-1}.npy")
    for n in range(nstart, nmax + 1):
        t0 = time.time()
        g, c, sw = run_level(n, g)
        print(f"n={n:2d}  c_lower={c:.13f}  sweeps={sw}  time={time.time()-t0:.1f}s", flush=True)
        np.save(f"/tmp/vi_g_{n}.npy", g)
