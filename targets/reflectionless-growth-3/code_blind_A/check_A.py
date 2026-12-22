"""Evidence only (no part of a proof): checks of the lemmas of blind_reconstruction_A.md.

Finite systems F_i(d) = v_i d_i for the gaps d_i = x_{i+1} - x_i of points x_0 < ... < x_n with weights w_j,
F_i(d) = sum_j w_j [k(x_{i+1}-x_j) - k(x_i-x_j)], k(t) = sign(t)|t|^{-beta}.
Solved by a damped Newton method in the variables log d_i.
"""
import numpy as np

rng = np.random.default_rng(11)


def F_and_A(d, w, beta):
    """F_i(d), and the matrix a_il = (d_l/d_i) dF_i/dd_l for l != i (zero diagonal)."""
    n = len(d)
    x = np.concatenate([[0.0], np.cumsum(d)])
    F = np.empty(n)
    A = np.zeros((n, n))
    for i in range(n):
        s = (w[i] + w[i + 1]) * d[i] ** (-beta)
        jr = np.arange(i + 2, n + 1)
        if len(jr):
            a = x[jr] - x[i + 1]
            b = x[jr] - x[i]
            s -= np.sum(w[jr] * (a ** (-beta) - b ** (-beta)))
            c = beta * w[jr] * (a ** (-1 - beta) - b ** (-1 - beta))      # belongs to j = l+1, l+2, ...
            tail = np.cumsum(c[::-1])[::-1]                                # sum_{j >= l+1}, l = i+1..n-1
            A[i, i + 1:n] = tail * d[i + 1:n] / d[i]
        jl = np.arange(0, i)
        if len(jl):
            a = x[i] - x[jl]
            b = x[i + 1] - x[jl]
            s -= np.sum(w[jl] * (a ** (-beta) - b ** (-beta)))
            c = beta * w[jl] * (a ** (-1 - beta) - b ** (-1 - beta))      # belongs to j = l, l-1, ...
            A[i, 0:i] = np.cumsum(c) * d[0:i] / d[i]
        F[i] = s
    return F, A


def solve(w, v, beta, d0=None, tol=1e-12):
    n = len(w) - 1
    v = np.broadcast_to(np.asarray(v, float), (n,))
    y = np.log(d0) if d0 is not None else np.full(n, np.log((np.max(w) / np.min(v)) ** (1 / (1 + beta))))
    F, A = F_and_A(np.exp(y), w, beta)
    r = F / np.exp(y) - v
    for _ in range(400):
        Q = F / np.exp(y)
        J = A - np.diag(A.sum(axis=1) + (1 + beta) * Q)
        step = np.linalg.solve(J, -r)
        m = np.max(np.abs(step))
        t = min(1.0, 1.0 / m)
        for _ in range(60):
            y2 = y + t * step
            F2, A2 = F_and_A(np.exp(y2), w, beta)
            r2 = F2 / np.exp(y2) - v
            if np.max(np.abs(r2) / v) < np.max(np.abs(r) / v) or m < 1e-9:
                break
            t /= 2
        y, F, A, r = y2, F2, A2, r2
        if np.max(np.abs(r) / v) < tol:
            break
    return np.exp(y), np.max(np.abs(r) / v)


def main():
    print("1. inequality (d) and monotonicity: delta^(n)_i nonincreasing in n; quotient nondecreasing in i")
    for beta in (0.1, 0.5, 0.9):
        worst_n = worst_i = -1.0
        res = 0.0
        for trial in range(6):
            w = np.exp(rng.uniform(-3, 3, 26))
            old = None
            for n in (3, 6, 12, 25):
                d, e = solve(w[: n + 1], 1.0, beta)
                res = max(res, e)
                delta = d / d[0]
                if old is not None:
                    m = len(old)
                    worst_n = max(worst_n, np.max(delta[:m] / old - 1))           # should be <= 0
                    q = old / delta[:m]
                    worst_i = max(worst_i, np.max(q[:-1] / q[1:] - 1) if m > 1 else -1)  # should be <= 0
                old = delta
        print(f"   beta={beta}: max(delta^(n')/delta^(n) - 1) = {worst_n:.2e}, "
              f"max relative decrease of the quotient in i = {worst_i:.2e}, residual {res:.1e}")
    print("2. Lemma 4.1 with random nondecreasing v (and a control with random nonmonotone v)")
    for beta in (0.2, 0.7):
        worst = ctrl = -1.0
        for trial in range(10):
            w = np.exp(rng.uniform(-3, 3, 16))
            v = np.sort(np.exp(rng.uniform(-3, 3, 15)))
            d, _ = solve(w, v, beta)
            e, _ = solve(w, 1.0, beta)
            q = e / d
            worst = max(worst, np.max(q[:-1] / q[1:] - 1))
            d, _ = solve(w, rng.permutation(v), beta)
            q = e / d
            ctrl = max(ctrl, np.max(q[:-1] / q[1:] - 1))
        print(f"   beta={beta}: max relative decrease of e_i/d_i = {worst:.2e} (<= 0 expected); control {ctrl:.2e}")
    print("3. w = 1: delta^(n)_i, i = 1, 5, 20, for growing n, and lambda_n -> 0")
    for beta in (0.5,):
        for n in (25, 50, 100, 200, 400):
            d, e = solve(np.ones(n + 1), 1.0, beta)
            print(f"   beta={beta} n={n}: {d[1]/d[0]:.6f} {d[5]/d[0]:.6f} {d[20]/d[0]:.6f}  lambda_n = {d[0]**(1+beta):.5f}")


if __name__ == "__main__":
    main()
