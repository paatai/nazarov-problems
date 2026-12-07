"""Theorems 1.6 and 1.8, evidence only.

For one random A_n (p = 0.7, so l_1 = 3 and l_2 = 6) compute
  * C_arc(m) = C(I_m, A_n), I_m an arc of length m (all arcs of length m are equivalent by rotation);
  * C_per(m) = max over D and residues rho of C(I_m, Lambda'_rho) = sup over the periodized arcs {Dx in I_m}
    (Lemma 2.1);
and compare with the cluster mechanism of Lemma 2.4:
  * G-clusters (maximal runs with gaps < G), the maximal cluster size, and the maximum over clusters of
    C(I_m, cluster);
  * the Schur sum max_lambda sum_{|lambda'-lambda| >= G} 1/(pi |lambda'-lambda|) (one arc, k = 1);
  * the reference values C(I_m, {0, ..., l-1}) for l = l_1 (runs) and l = l_2 (APs).

Usage: python3 arcs.py 100000 > arcs_n1e5.txt;  python3 arcs.py 10000 per > arcs_n1e4.txt
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import sys
import numpy as np
from math import floor
from scipy.linalg import eigvalsh


def chi_hat(r, m):
    r = np.asarray(r, dtype=float)
    out = np.empty_like(r)
    z = r == 0
    out[z] = m
    out[~z] = np.sin(np.pi * r[~z] * m) / (np.pi * r[~z])
    return out


def C_arc(L, m):
    L = np.asarray(L)
    if len(L) == 1:
        return 1.0 / m
    T = chi_hat(L[None, :] - L[:, None], m)
    lam = eigvalsh(T, subset_by_index=[0, 0])[0]
    return 1.0 / lam if lam > 0 else np.inf


def clusters(L, G):
    L = np.sort(np.asarray(L))
    cuts = np.where(np.diff(L) >= G)[0] + 1
    return np.split(L, cuts)


def schur_sum(L, G):
    L = np.sort(np.asarray(L, dtype=float))
    best = 0.0
    for x in L:
        d = np.abs(L - x)
        d = d[d >= G]
        if len(d):
            best = max(best, np.sum(1.0 / (np.pi * d)))
    return best


def per_sup(A, m, Dmax):
    """max over 1<=D<=Dmax and residues of C(I_m, Lambda'_rho); classes of size 2 handled exactly too."""
    best, argbest = 1.0 / m, (None, None)
    A = np.sort(A)
    for D in range(1, Dmax + 1):
        res = A % D
        order = np.argsort(res, kind="stable")
        rs = res[order]
        starts = np.flatnonzero(np.r_[True, rs[1:] != rs[:-1]])
        ends = np.r_[starts[1:], len(rs)]
        for s0, e0 in zip(starts, ends):
            if e0 - s0 < 2:
                continue
            cls = A[order[s0:e0]]
            Lp = (cls - cls[0] % D) // D
            c = C_arc(Lp, m)
            if c > best:
                best, argbest = c, (D, len(Lp))
    return best, argbest


def main():
    p = 0.7
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10**4
    do_per = (len(sys.argv) > 2 and sys.argv[2] == "per")
    rng = np.random.default_rng(7 + n)
    N = floor(n**p)
    A = np.sort(rng.choice(np.arange(1, n + 1), size=N, replace=False))
    l1, l2 = 3, 6
    print(f"p={p} n={n} N={N} (l1={l1}, l2={l2}); one sample")
    for m in (0.5, 0.25, 0.125):
        ca = C_arc(A, m)
        ref1 = C_arc(np.arange(l1), m)
        ref2 = C_arc(np.arange(l2), m)
        line = f" m={m}: C_arc={ca:.4g}  ref C(I_m,[0,{l1})={ref1:.4g}  ref C(I_m,[0,{l2})={ref2:.4g}"
        print(line)
        for G in (2, 4, 8, 16, 32):
            cl = clusters(A, G)
            smax = max(len(c) for c in cl)
            cmax = max(C_arc(c, m) for c in cl if len(c) >= 1)
            sig = schur_sum(A, G)
            print(f"     G={G:3d}: max cluster size={smax}, max_cluster C={cmax:.4g}, ratio C_arc/max_cluster={ca/cmax:.3f}, Schur sum={sig:.3g}")
        sys.stdout.flush()
    if do_per:
        Dmax = n - 1
        for m in (0.5, 0.25):
            cp, arg = per_sup(A, m, Dmax)
            print(f" periodized m={m}: sup_D C = {cp:.4g} at (D, class size)={arg};  ref C(I_m,[0,{l2})={C_arc(np.arange(l2), m):.4g}, ref l=5: {C_arc(np.arange(5), m):.4g}")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
