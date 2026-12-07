"""Audit 1: numerical check of Proposition 8.2 (upper bound 1 + n^{1/4}/2).

For fixed predictable d (hence fixed theta), the quantity E[sum_i lambda_i theta_{i-1} d_i] is linear in the
predictable lambda, and the constraints |lambda_i| <= 1 and |E[sum_{l<i<=n} lambda_i d_i | F_l]| <= 1 are linear;
so the supremum over lambda is a linear program, solved exactly here. The outer choice of d is heuristic
(several families), so this is evidence, not a proof. Atoms of F_m are the integers 0..2^m-1 (bits s_1..s_m,
bit value 1 meaning s = +1). Run single-threaded:  OMP_NUM_THREADS=1 python3 check_prop82.py
"""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix


def theta_paths(n, theta0, dfun):
    """d[i][a] for i = 1..n, atoms a of F_{i-1}; theta[m][a] for atoms of F_m."""
    theta = [np.array([theta0])]
    d = [None]
    for i in range(1, n + 1):
        th = theta[-1]
        di = np.array([dfun(i, a, th[a], n) for a in range(len(th))], dtype=float)
        d.append(di)
        nxt = np.empty(2 * len(th))
        nxt[0::2] = th - di
        nxt[1::2] = th + di
        theta.append(nxt)
    return d, theta


def lp_max(n, d, theta):
    offs = [0] * (n + 2)
    for i in range(1, n + 1):
        offs[i + 1] = offs[i] + 2 ** (i - 1)
    nv = offs[n + 1]
    c = np.zeros(nv)
    for i in range(1, n + 1):
        c[offs[i]:offs[i + 1]] = -(2.0 ** -(i - 1)) * theta[i - 1] * d[i]
    rows = []
    for l in range(0, n):
        for b in range(2 ** l):
            row = {}
            for i in range(l + 1, n + 1):
                k = i - 1 - l
                for a in range(b << k, (b + 1) << k):
                    if d[i][a] != 0.0:
                        row[offs[i] + a] = 2.0 ** -k * d[i][a]
            if row:
                rows.append(row)
    A = lil_matrix((2 * len(rows), nv))
    for r, row in enumerate(rows):
        for j, v in row.items():
            A[2 * r, j] = v
            A[2 * r + 1, j] = -v
    res = linprog(c, A_ub=A.tocsr(), b_ub=np.ones(2 * len(rows)), bounds=[(-1, 1)] * nv, method="highs")
    assert res.status == 0, res.message
    return -res.fun


def families(rng):
    yield "constant 1/(2n)", 0.5, lambda i, a, th, n: 1.0 / (2 * n)
    yield "bold min(th,1-th)", 0.5, lambda i, a, th, n: min(th, 1 - th)
    yield "half-bold", 0.5, lambda i, a, th, n: 0.5 * min(th, 1 - th)
    yield "stopped 1/(2(sqrt n+1))", 0.5, lambda i, a, th, n: (
        1.0 / (2 * (np.sqrt(n) + 1)) if abs(th - 0.5) < 0.5 - 1.0 / (2 * (np.sqrt(n) + 1)) - 1e-12 else 0.0)
    for t in range(6):
        u = rng.random(2 ** 13)
        th0 = float(rng.random())
        yield f"random #{t}", th0, (lambda u: lambda i, a, th, n: u[(a * 7919 + i * 104729) % len(u)] * min(th, 1 - th))(u)


def main():
    rng = np.random.default_rng(20261207)
    worst = 0.0
    for n in (4, 6, 8, 10, 12):
        bound = 1 + 0.5 * n ** 0.25
        line = []
        for name, th0, dfun in families(rng):
            d, theta = theta_paths(n, th0, dfun)
            assert all(((t >= -1e-12) & (t <= 1 + 1e-12)).all() for t in theta)
            v = lp_max(n, d, theta)
            worst = max(worst, v / bound)
            line.append(f"{name}: {v:.4f}")
        print(f"n={n:2d} bound={bound:.4f} | " + "; ".join(line))
    print(f"max ratio (LP optimum over lambda) / (1 + n^(1/4)/2) = {worst:.4f}")
    assert worst <= 1.0
    print("Prop. 8.2 not violated on these instances.")


if __name__ == "__main__":
    main()
