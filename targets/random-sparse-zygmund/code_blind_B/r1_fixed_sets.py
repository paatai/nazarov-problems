"""R1 evidence: for a FIXED set E, lambda_min(T_E^{A_n}) versus the s_1-point constant
    lambda_{s}(E) = inf{ lambda_min(T_E^U) : U subset Z, 1 <= |U| <= s },
which the reconstruction predicts to be the limit in probability when 1/(1-p) is not an integer
(s = s_1 = floor(1/(1-p))).  Also records ||H_A|| for a threshold tau and the largest component
of the graph on A_n with differences in S_tau = {r != 0 : |hat chi_E(r)| >= tau}.
Evidence only.
"""
import sys
import numpy as np
from common import (uniform_subset, toeplitz_from_breaks, chihat_from_breaks, cells_set,
                    lam_min, c_J)

rng_sets = np.random.default_rng(2026)
G = 64
SETS = {
    "cells32of64": cells_set(G, rng_sets.choice(G, size=32, replace=False)),
    "arc_half": (np.array([0.0, 0.5]), np.array([1.0, 0.0])),
    "cells16of64": cells_set(G, rng_sets.choice(G, size=16, replace=False)),
}


def lam2(x, v, nmax):
    r = np.arange(1, nmax)
    ch = chihat_from_breaks(r, x, v)
    mu = float(np.sum(v * np.diff(np.concatenate([x, [x[0] + 1]]))))
    k = int(np.argmax(np.abs(ch)))
    return mu - np.abs(ch[k]), int(r[k]), mu


def lam3(x, v, R):
    """inf over U = {0, r1, r2}, 0 < r1 < r2 <= R, and over |U| <= 2."""
    r = np.arange(1, R + 1)
    ch = chihat_from_breaks(r, x, v)
    mu = float(np.sum(v * np.diff(np.concatenate([x, [x[0] + 1]]))))
    best = mu - np.max(np.abs(ch))
    arg = None
    r1, r2 = np.triu_indices(R, k=1)  # indices into r
    a = ch[r1]          # hat chi(r1)  entry (0, r1)
    b = ch[r2]          # hat chi(r2)
    c = ch[r2 - r1 - 1]  # hat chi(r2 - r1)
    M = np.zeros((len(r1), 3, 3), dtype=complex)
    M[:, 0, 0] = M[:, 1, 1] = M[:, 2, 2] = mu
    # T_{lam',lam} = hat chi(lam' - lam), U = (0, r1, r2)
    M[:, 1, 0] = a; M[:, 0, 1] = np.conj(a)
    M[:, 2, 0] = b; M[:, 0, 2] = np.conj(b)
    M[:, 2, 1] = c; M[:, 1, 2] = np.conj(c)
    ev = np.linalg.eigvalsh(M)[:, 0]
    k = int(np.argmin(ev))
    if ev[k] < best:
        best, arg = float(ev[k]), (int(r[r1[k]]), int(r[r2[k]]))
    return best, arg, mu


def component_stats(A, x, v, tau):
    """largest component of graph on A with differences in S_tau, and ||H_A||."""
    T, mu = toeplitz_from_breaks(A, x, v)
    off = T - mu * np.eye(len(A))
    big = np.abs(off) >= tau
    # components by BFS
    N = len(A)
    seen = np.zeros(N, bool)
    comp = -np.ones(N, int)
    sizes = []
    for s0 in range(N):
        if seen[s0]:
            continue
        stack = [s0]; seen[s0] = True; cnt = 0
        while stack:
            u = stack.pop(); comp[u] = len(sizes); cnt += 1
            for w in np.nonzero(big[u])[0]:
                if not seen[w]:
                    seen[w] = True; stack.append(w)
        sizes.append(cnt)
    H = np.where(big, 0.0, off)
    normH = float(np.max(np.abs(np.linalg.eigvalsh(H))))
    return max(sizes), normH, lam_min(T)


def run(p, ns, samples, tau, seed=7):
    rng = np.random.default_rng(seed)
    s1 = int(np.floor(1 / (1 - p)))
    print(f"# p={p}  s_1={s1}  1/(1-p)={1/(1-p):.3f}  tau={tau}")
    for name, (x, v) in SETS.items():
        if s1 == 2:
            l2, rstar, mu = lam2(x, v, max(ns))
            print(f"set {name}: mu={mu:.4f}  lambda_2(E)={l2:.5f} (r*={rstar})  c_2(mu)={c_J(2, mu):.2e}")
        else:
            l2, rstar, mu = lam2(x, v, max(ns))
            l3, arg, _ = lam3(x, v, 300)
            print(f"set {name}: mu={mu:.4f}  lambda_2(E)={l2:.5f}  lambda_3(E;r<=300)={l3:.5f} at {arg}  c_3(mu)={c_J(3, mu):.2e}")
        for n in ns:
            N = int(np.floor(n ** p))
            vals, comps, norms = [], [], []
            for _ in range(samples):
                A = uniform_subset(n, N, rng)
                cmax, nh, lm = component_stats(A, x, v, tau)
                vals.append(lm); comps.append(cmax); norms.append(nh)
            vals = np.array(vals)
            print(f"  n={n:6d} N={N:5d}  lam_min: min={vals.min():.5f} med={np.median(vals):.5f} max={vals.max():.5f}"
                  f"  | max comp size (tau) max={max(comps)}  ||H_A|| med={np.median(norms):.4f} max={max(norms):.4f}")
        sys.stdout.flush()


if __name__ == "__main__":
    run(0.6, [500, 1000, 2000, 4000, 8000, 16000], 12, tau=0.03)
    run(0.7, [1000, 4000, 16000, 32000], 6, tau=0.03)
