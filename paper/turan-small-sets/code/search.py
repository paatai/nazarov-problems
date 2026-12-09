"""Numerical evidence for W001-Q6 (constructor A).  Evidence only, not proof.

For a configuration of frequency clusters (centres w_c, multiplicities n_c, sum n_c = n) we use the closure space
    span{ T_j(2t-1) e^{i w_c t} : c, 0 <= j < n_c }   (limits of sums in E_n with coalescing frequencies),
and approximate
    R(x) = sup_{P, |E|<=x} sup_I|P| / sup_{I\\E}|P|
by alternating:  (1) E := top-measure-x superlevel set of |P| on a grid (optimal E for the current P);
                 (2) SOCP:  max Re P(t*) s.t. |P| <= 1 on grid\\E, t* = argmax|P| (kept in E).
Each step does not decrease the ratio.  Grid sup replaces sup (discretisation error small for N*spacing*Lambda << 1).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
import numpy as np
import cvxpy as cp
from numpy.polynomial import chebyshev as C


def basis(t, centres, mults):
    cols = []
    for w, m in zip(centres, mults):
        ph = np.exp(1j * w * t)
        for j in range(m):
            cols.append(C.chebval(2 * t - 1, [0] * j + [1]) * ph)
    return np.array(cols).T  # (N, n)


def solve_fixed_E(Phi, mask_good, istar):
    n = Phi.shape[1]
    c = cp.Variable(n, complex=True)
    cons = [cp.abs(Phi[mask_good] @ c) <= 1]
    prob = cp.Problem(cp.Maximize(cp.real(Phi[istar] @ c)), cons)
    try:
        prob.solve(solver=cp.CLARABEL)
    except Exception:
        prob.solve(solver=cp.SCS, eps=1e-9, max_iters=20000)
    if c.value is None:
        return None
    return c.value


def ratio_for(P, k):
    """best E of k grid cells for given values P: ratio max|P| / max over complement"""
    a = np.abs(P)
    order = np.argsort(-a)
    E = np.zeros(len(a), bool)
    E[order[:k]] = True
    return a[order[0]] / a[~E].max(), E, order[0]


def search(centres, mults, x, N=3000, starts=("end", "mid", "rand"), iters=25, seed=0):
    rng = np.random.default_rng(seed)
    t = (np.arange(N) + 0.5) / N
    Phi = basis(t, centres, mults)
    k = int(round(x * N))
    best = (1.0, None, None)
    for s in starts:
        if s == "end":
            E = t > 1 - x; istar = N - 1
        elif s == "mid":
            E = np.abs(t - 0.5) < x / 2; istar = N // 2
        else:
            # random union of 8 small intervals
            E = np.zeros(N, bool)
            for cpos in rng.random(8):
                E |= np.abs(t - cpos) < x / 16
            istar = int(np.flatnonzero(E)[0]) if E.any() else N - 1
        r_old = 0.0
        for it in range(iters):
            c = solve_fixed_E(Phi, ~E, istar)
            if c is None:
                break
            P = Phi @ c
            r, E, istar = ratio_for(P, k)
            if r > best[0]:
                best = (r, c, E.copy())
            if r <= r_old * (1 + 1e-7):
                break
            r_old = r
    return best


def cheb_value(n, x):
    y = (1 + x) / (1 - x)
    return np.cosh((n - 1) * np.arccosh(y))


if __name__ == "__main__":
    import sys, time
    x = float(sys.argv[1]) if len(sys.argv) > 1 else 0.02
    for n in (3, 4, 5, 6):
        T = cheb_value(n, x)
        r, _, _ = search([0.0], [n], x)
        print(f"n={n} x={x} polynomial cluster: R={r:.6f}  T_(n-1)={T:.6f}  R/T={r/T:.5f}", flush=True)
