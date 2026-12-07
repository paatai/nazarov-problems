"""Numerical search for large ratios sup_I|P| / sup_{I\\E}|P|, |E| <= x (Section 10 of the paper).

Evidence only: floating point, a grid instead of the interval, and a local search.

A configuration is a list of cluster centres w_c with multiplicities n_c (n = sum of n_c).  P ranges over
    span{ T_j(2t-1) e^{i w_c t} : c, 0 <= j < n_c },
the closure of the sums in E_n whose frequencies coalesce at the centres (Lemma 2.2 of the paper), sampled at
t_i = (i + 1/2)/N, i < N.  Alternating ascent from several starting sets E:
  (1) for fixed E, maximise Re P(t_*) subject to |P(t_i)| <= 1 for the grid points t_i outside E (second-order cone
      program, solver CLARABEL);
  (2) replace E by the round(xN) grid points where |P| is largest and t_* by the maximum point of |P|.
Neither step decreases the ratio.  R is the best ratio found, T = T_{n-1}((1+x)/(1-x)) is the polynomial value of
Theorem B, and "comp" is the number of components of the best E.  At most two threads are used.
"""
import os
import sys
import warnings

os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
warnings.filterwarnings("ignore")

import numpy as np
import cvxpy as cp
from numpy.polynomial import chebyshev as C

OUT = []


def pr(s):
    print(s, flush=True)
    OUT.append(s)


def basis(t, centres, mults):
    cols = []
    for w, m in zip(centres, mults):
        ph = np.exp(1j * w * t)
        for j in range(m):
            cols.append(C.chebval(2 * t - 1, [0] * j + [1]) * ph)
    return np.array(cols).T


def solve_fixed_E(Phi, good, istar):
    c = cp.Variable(Phi.shape[1], complex=True)
    prob = cp.Problem(cp.Maximize(cp.real(Phi[istar] @ c)), [cp.abs(Phi[good] @ c) <= 1])
    try:
        prob.solve(solver=cp.CLARABEL)
    except Exception:
        try:
            prob.solve(solver=cp.SCS, eps=1e-9, max_iters=20000)
        except Exception:
            return None
    return c.value


def top_set(a, k):
    order = np.argsort(-a)
    E = np.zeros(len(a), bool)
    E[order[:k]] = True
    return a[order[0]] / a[~E].max(), E, order[0]


def ncomp(E):
    return int(np.sum(np.diff(E.astype(int)) == 1) + E[0])


def cheb_value(n, x):
    return np.cosh((n - 1) * np.arccosh((1 + x) / (1 - x)))


def starting_sets(t, x, w_fast, rng):
    N = len(t)
    sets = [("end", t > 1 - x, N - 1), ("mid", np.abs(t - 0.5) < x / 2, N // 2)]
    E = np.zeros(N, bool)
    for cpos in rng.random(8):
        E |= np.abs(t - cpos) < x / 16
    sets.append(("rand", E, int(np.flatnonzero(E)[0]) if E.any() else N - 1))
    if w_fast is not None:
        frac = (w_fast * t / (2 * np.pi)) % 1.0
        for dens in (0.25, 0.5):
            Ec = (t > 1 - x / dens) & (frac < dens)
            sets.append((f"comb{dens}", Ec, int(np.flatnonzero(Ec)[-1]) if Ec.any() else N - 1))
    return sets


def search(centres, mults, x, N=4000, iters=20, seed=0, combs=False):
    rng = np.random.default_rng(seed)
    t = (np.arange(N) + 0.5) / N
    Phi = basis(t, centres, mults)
    k = int(round(x * N))
    best = (1.0, None, 0)
    w_fast = centres[1] - centres[0] if (combs and len(centres) > 1) else None
    for name, E, istar in starting_sets(t, x, w_fast, rng):
        r_old = 0.0
        for _ in range(iters):
            c = solve_fixed_E(Phi, ~E, istar)
            if c is None:
                break
            r, E, istar = top_set(np.abs(Phi @ c), k)
            if r > best[0]:
                best = (r, name, ncomp(E))
            if r <= r_old * (1 + 1e-7):
                break
            r_old = r
    return best


def scan(label, cfgs, n, x, N=4000, combs=False):
    T = cheb_value(n, x)
    best = (0.0, None)
    for cen, mul in cfgs:
        r, name, nc = search(cen, mul, x, N=N, combs=combs)
        if r > best[0]:
            best = (r, (cen, mul, nc, name))
    r, (cen, mul, nc, name) = best
    cen_s = "[" + ", ".join(f"{float(w):.4g}" for w in cen) + "]"
    pr(f"{label:13s} n={n} x={x:<5} R={r:.5f} T={T:.5f} R/T={r / T:.4f} comp={nc} start={name} "
       f"centres={cen_s} mult={mul}")
    return r / T


if __name__ == "__main__":
    pr("Sanity check: one polynomial cluster (all frequencies coalesced), x = 0.02; R/T should be 1")
    for n in (3, 4, 5, 6):
        scan("polynomial", [([0.0], [n])], n, 0.02, N=3000)

    pr("\nFamilies (best over the scan of positions):")
    Om = np.concatenate([np.linspace(2, 40, 20), np.linspace(45, 200, 12)])
    ratios = {}
    for x in (0.01, 0.04):
        for n in (4, 6, 8):
            ratios[("outlier", x, n)] = scan("clus+outlier", [([0.0, w], [n - 1, 1]) for w in Om], n, x)
            ratios[("two", x, n)] = scan("two clusters", [([0.0, w], [n - n // 2, n // 2]) for w in Om], n, x)
            ratios[("two_out", x, n)] = scan("clus+2 out", [([0.0, w, 2.3 * w], [n - 2, 1, 1]) for w in Om[::2]], n, x)
            ratios[("ap", x, n)] = scan("AP spacing", [(list(w * np.arange(n)), [1] * n)
                                                       for w in np.linspace(0.5, 12, 24)], n, x)
            rng = np.random.default_rng(n)
            ratios[("rand", x, n)] = scan("random", [(list(np.sort(rng.uniform(0, s, n))), [1] * n)
                                                     for s in (5, 10, 20, 40, 80) for _ in range(3)], n, x)

    pr("\nThree lattice clusters (centres 0, w, 2w), x = 0.01, extra comb-shaped starting sets:")
    for mults in ([2, 2, 2], [3, 3, 2]):
        n = sum(mults)
        for w in (5, 20, 50, 100, 200, 400):
            scan(f"lattice w={w}", [([0.0, float(w), 2.0 * w], mults)], n, 0.01, combs=True)

    pr(f"\nLargest R/T over the families: {max(ratios.values()):.4f}")
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "worst_case.txt"), "w") as f:
        f.write("\n".join(OUT) + "\n")
