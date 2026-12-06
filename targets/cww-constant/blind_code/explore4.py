"""Lower-bound value iteration in the value variable s with *ratio closure* (no frozen c).

g_k <= G(s_k) maintained (in exact arithmetic) via:
  (split)  g_k <- max(g_k, M[g_{k-j}, g_{k+j}])            (G(s_0)=inf, M[inf,b]=1)
  (ratio)  g_r <- max(g_r, Psi(s_r / max_{k>=r} s_k/Phi(g_k)))  (B/Phi nondecreasing)
  (bridge) g_k = A(1-s_k) for s_k >= 1/2 (B >= 1-A^{-1}, non-computer-assisted)
Lower bound for c: max_k s_k / Phi(g_k).  Floating point here (exploration).
"""
import sys
import numpy as np
from scipy.special import erfc, erfcinv
from explore1 import Phi, M, bridge

S3 = np.sqrt(3.0)


def Psi(u):
    return np.sqrt(2.0) * erfcinv(u / np.sqrt(np.pi / 2))


def ratio_closure(s, g, lo, hi):
    """apply ratio closure on indices [1, hi)."""
    rho = s[1:hi] / Phi(g[1:hi])
    suf = np.maximum.accumulate(rho[::-1])[::-1]
    cand = Psi(s[1:hi] / suf)
    g[1:hi] = np.maximum(g[1:hi], cand)
    return suf[0]


def run(n=12, sweeps=3000, jmax=None, tol=1e-15, verbose=True, g_init=None, klo_frac=0.10):
    K = 2 ** n
    half = K // 2
    s = np.arange(K + 1) / K
    t, A = bridge(n)
    g = np.empty(K + 1)
    g[half:] = A[::-1]
    g[0] = np.inf
    if g_init is None:
        g[1:half] = 1.0
    else:
        g[1:half] = g_init[1:half]
    klo = int(klo_frac * K)
    best_j = np.zeros(K + 1, dtype=int)
    c = 0
    for sw in range(sweeps):
        gold = g[1:half].copy()
        c = ratio_closure(s, g, 1, half)
        order = range(klo, half) if sw % 2 == 0 else range(half - 1, klo - 1, -1)
        for k in order:
            jm = k if jmax is None else min(k, jmax)
            j = np.arange(1, jm + 1)
            a = g[k - j]
            b = g[k + j]
            vals = np.where(np.isinf(a), 1.0, M(np.where(np.isinf(a), 0.0, a), b))
            m = np.argmax(vals)
            if vals[m] > g[k]:
                g[k] = vals[m]
                best_j[k] = j[m]
        diff = np.max(g[1:half] - gold)
        if verbose and sw % 50 == 0:
            print(sw, f"{diff:.3e}", f"{c:.12f}", flush=True)
        if diff < tol:
            break
    c = ratio_closure(s, g, 1, half)
    return s, g, best_j, c


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    jmax = int(sys.argv[2]) if len(sys.argv) > 2 else None
    s, g, bj, c = run(n=n, jmax=jmax)
    np.savez("/tmp/lb_%d.npz" % n, s=s, g=g, bj=bj, c=c)
    K = 2 ** n
    print("c_lower(n=%d) = %.12f" % (n, c))
    rho = s[1:K // 2] / Phi(g[1:K // 2])
    kbest = np.argmax(rho) + 1
    print("argmax ratio at s=%.6f x=%.6f" % (s[kbest], g[kbest]))
    hist = np.bincount(bj[int(0.1 * K):K // 2])
    print("j histogram (first 40):", hist[:40])
    print("large j used:", sorted(set(bj[bj > 40]))[:50])
