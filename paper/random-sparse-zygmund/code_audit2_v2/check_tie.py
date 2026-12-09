"""Auditor 2 (v2): independent recomputation of the tie in Section 11.3 (run n=4000, seed=1, m=1/2, p=0.6).

A_n is drawn with the generator of bohr2_adaptive.py (seed 31+1000*seed+n); everything else is recomputed here:
lambda([-m/2,m/2]^{(D)}, A) = min over residue classes mod D of lambda_min of the Toeplitz matrix of the arc on the
quotient set (Lemma 2.1 of the paper), for all D in [1, n-1].
"""
import numpy as np

n, seed, m, p = 4000, 1, 0.5, 0.6
rng = np.random.default_rng(31 + 1000 * seed + n)
N = int(np.floor(n ** p))
A = np.sort(rng.choice(np.arange(1, n + 1), size=N, replace=False))


def arc_coef(k, m):
    k = np.asarray(k, dtype=float)
    out = np.empty_like(k)
    z = k == 0
    out[z] = m
    out[~z] = np.sin(np.pi * k[~z] * m) / (np.pi * k[~z])
    return out


vals = np.full(n, m)
for D in range(1, n):
    best = m
    for r in np.unique(A % D):
        q = (A[A % D == r] - r) // D
        if q.size < 2:
            continue
        T = arc_coef(q[None, :] - q[:, None], m)
        best = min(best, np.linalg.eigvalsh(T)[0])
    vals[D] = best
mn = vals[1:].min()
att = [D for D in range(1, n) if abs(vals[D] - mn) <= 1e-12 * max(1.0, mn)]
print(f"N={N}; min_D lambda = {mn:.6e}; attained (rel. tol 1e-12) at D = {att}")
T4 = arc_coef(np.arange(4)[None, :] - np.arange(4)[:, None], m)
print(f"lambda_min of the 4-term progression for m=1/2: {np.linalg.eigvalsh(T4)[0]:.6e}")
for D in (136, 139, 220, 791):
    print(f"D={D}: lambda={vals[D]:.10e}")
print("pair (139,220) contains a minimizer:", 139 in att or 220 in att)
