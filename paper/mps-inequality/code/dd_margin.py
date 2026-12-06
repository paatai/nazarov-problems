"""Best diagonal-dominance margin over bounded windows on the two-block configuration
Lambda_M^theta = {0,...,M-1} U {M+theta,...,2M-1+theta}, ranks j = J+1,...,J+2M (Section 4).

For a window phi on I = [-1/2,1/2] with phihat(0) = 1 the margin is
    eta(phi) = 1 - max_{j0} sum_{j != j0} |phihat(lam_j - lam_j0)| * j0 / j,
so DD(phi; Lambda, J, eta) holds iff eta <= eta(phi).  We maximise eta(phi) over
  * even real step windows, constant on n = max(128, 8M) cells of [0,1/2], |phi| <= B   (linear program, HiGHS);
  * complex step windows, constant on n = 6M cells of [-1/2,1/2], |phi| <= B           (SOCP, Clarabel).
Restricting to step windows only lowers the optimum, so every entry is a lower bound for the best margin of the
corresponding class.  The last column (no shift, B = 1) is the indicator window on the consecutive integers.

usage: OMP_NUM_THREADS=1 python3 -u dd_margin.py > dd_margin.txt
"""
import time
import warnings

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

warnings.filterwarnings("ignore")


def config(M, theta, shifted=True):
    return np.concatenate([np.arange(M, dtype=float), M + np.arange(M, dtype=float) + (theta if shifted else 0.0)])


def _rows(lam, J, signed):
    N = len(lam)
    D = lam[None, :] - lam[:, None]
    if not signed:
        D = np.abs(D)
    off = ~np.eye(N, dtype=bool)
    uniq, inv = np.unique(np.round(D[off] * 1e6).astype(np.int64), return_inverse=True)
    W = np.zeros((N, len(uniq)))
    jidx = J + 1 + np.arange(N)
    rr, cc = np.nonzero(off)
    np.add.at(W, (rr, inv), jidx[rr] / jidx[cc])
    return uniq / 1e6, W


def margin_even_real(M, theta, B, n, J=0, shifted=True):
    lam = config(M, theta, shifted)
    xi, W = _rows(lam, J, signed=False)
    K, N = len(xi), len(lam)
    edges = np.arange(n + 1) * (0.5 / n)
    S = np.sin(2 * np.pi * xi[:, None] * edges[None, :]) / (2 * np.pi * xi[:, None])
    F = 2 * (S[:, 1:] - S[:, :-1])
    A1 = np.hstack([F, -np.eye(K), np.zeros((K, 1))])
    A2 = np.hstack([-F, -np.eye(K), np.zeros((K, 1))])
    A3 = np.hstack([np.zeros((N, n)), W, np.ones((N, 1))])
    A_eq = csr_matrix(np.concatenate([np.full(n, 1.0 / n), np.zeros(K), [0.0]])[None, :])
    c = np.zeros(n + K + 1)
    c[-1] = -1.0
    res = linprog(c, A_ub=csr_matrix(np.vstack([A1, A2, A3])), b_ub=np.concatenate([np.zeros(2 * K), np.ones(N)]),
                  A_eq=A_eq, b_eq=[1.0], bounds=[(-B, B)] * n + [(0, None)] * K + [(None, 1.0)], method="highs")
    return -res.fun if res.status == 0 else np.nan


def margin_complex(M, theta, B, n, J=0):
    import cvxpy as cp
    lam = config(M, theta)
    xi, W = _rows(lam, J, signed=True)
    h = 1.0 / n
    edges = -0.5 + np.arange(n + 1) * h
    E = np.exp(-2j * np.pi * xi[:, None] * edges[None, :]) / (-2j * np.pi * xi[:, None])
    F = E[:, 1:] - E[:, :-1]
    x, y, u, eta = cp.Variable(n), cp.Variable(n), cp.Variable(len(xi)), cp.Variable()
    re, im = F.real @ x - F.imag @ y, F.real @ y + F.imag @ x
    cons = [cp.sum(x) * h == 1, cp.sum(y) * h == 0, cp.norm(cp.vstack([x, y]), 2, axis=0) <= B,
            cp.norm(cp.vstack([re, im]), 2, axis=0) <= u, W @ u + eta <= 1]
    prob = cp.Problem(cp.Maximize(eta), cons)
    prob.solve(solver="CLARABEL")
    return float(eta.value) if prob.status in ("optimal", "optimal_inaccurate") else np.nan


if __name__ == "__main__":
    theta, J = 0.5, 0
    print(f"theta = {theta}, J = {J}")
    print("discretisation check (even real, M = 16, B = 2):")
    for n in [64, 128, 256, 512]:
        print(f"  n = {n:4d}: {margin_even_real(16, theta, 2.0, n, J):.5f}")
    print()
    Bs = [1.0, 1.5, 2.0, 8.0]
    print("     M" + "".join(f"{'even B=%g' % B:>12}" for B in Bs) + f"{'complex B=2':>14}{'noshift B=1':>14}")
    for M in [4, 8, 16, 32, 64, 128]:
        t0 = time.time()
        n = max(128, 8 * M)
        row = [margin_even_real(M, theta, B, n, J) for B in Bs]
        cx = margin_complex(M, theta, 2.0, 6 * M, J) if M <= 64 else np.nan
        e0 = margin_even_real(M, theta, 1.0, n, J, shifted=False)
        print(f"{M:6d}" + "".join(f"{e:12.5f}" for e in row) + f"{cx:14.5f}{e0:14.5f}   ({time.time() - t0:.0f}s)",
              flush=True)
