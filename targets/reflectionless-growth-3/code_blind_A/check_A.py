"""Evidence only (no part of a proof): checks of the lemmas of blind_reconstruction_A.md.

Finite systems F_i(d) = v_i d_i for the gaps d_i = x_{i+1} - x_i of points x_0 < ... < x_n with weights w_j,
F_i(d) = sum_j w_j [k(x_{i+1}-x_j) - k(x_i-x_j)], k(t) = sign(t)|t|^{-beta}.
Solved by a Newton method for the convex energy (v = 1) and by path-following in v (general v).
"""
import numpy as np

rng = np.random.default_rng(11)


def phi(D, s, g):
    """D^{-g} - (D+s)^{-g}, without cancellation"""
    return -D ** (-g) * np.expm1(-g * np.log1p(s / D))


def F_and_A(d, w, beta):
    """F_i(d), and the matrix a_il = (d_l/d_i) dF_i/dd_l for l != i (zero diagonal)."""
    n = len(d)
    x = np.concatenate([[0.0], np.cumsum(d)])
    F = np.empty(n)
    A = np.zeros((n, n))
    for i in range(n):
        s = (w[i] + w[i + 1]) * d[i] ** (-beta)
        if i + 2 <= n:
            D = np.cumsum(d[i + 1:])                       # distances of x_{i+2}, ..., x_n from x_{i+1}
            ww = w[i + 2:]
            s -= np.sum(ww * phi(D, d[i], beta))
            c = beta * ww * phi(D, d[i], 1 + beta)
            A[i, i + 1:n] = np.cumsum(c[::-1])[::-1] * d[i + 1:n] / d[i]
        if i >= 1:
            D = np.cumsum(d[:i][::-1])[::-1]               # distances of x_0, ..., x_{i-1} from x_i
            ww = w[:i]
            s -= np.sum(ww * phi(D, d[i], beta))
            c = beta * ww * phi(D, d[i], 1 + beta)
            A[i, 0:i] = np.cumsum(c) * d[0:i] / d[i]
        F[i] = s
    return F, A


def solve1(w, beta):
    """gaps of the solution of sum_j w_j k(x_i-x_j) = x_i: Newton method for the convex energy E."""
    n = len(w) - 1
    W = np.sum(w)
    L = 4 * W ** (1 / (1 + beta))
    x = np.linspace(-L, L, n + 1)

    def E(x):
        D = x[:, None] - x[None, :]
        return 0.5 * np.sum(w * x * x) - np.sum(np.outer(w, w) * np.abs(D) ** (1 - beta)) / (2 * (1 - beta))

    e = E(x)
    for _ in range(500):
        D = x[:, None] - x[None, :]
        np.fill_diagonal(D, 1.0)
        a = np.abs(D)
        k = np.sign(D) * a ** (-beta)
        np.fill_diagonal(k, 0.0)
        g = w * (x - k @ w)
        H = -beta * np.outer(w, w) * a ** (-1 - beta)
        np.fill_diagonal(H, 0.0)
        np.fill_diagonal(H, w - H.sum(axis=1))
        st = np.linalg.solve(H, -g)
        t = 1.0
        while np.any(np.diff(x + t * st) < 0.1 * np.diff(x)):
            t /= 2
        while E(x + t * st) > e + 1e-13 * abs(e) and t > 1e-12:
            t /= 2
        x = x + t * st
        e = E(x)
        if np.max(np.abs(st) / np.max(np.abs(x))) < 1e-14:
            break
    d = np.diff(x)
    return follow(w, np.ones(n), np.ones(n), beta, d, 1)


def follow(w, v0, v1, beta, d, steps):
    """path-following for F_i(d) = v_i d_i from v0 to v1, Newton in log d."""
    y = np.log(d)
    for s in range(1, steps + 1):
        v = np.exp((1 - s / steps) * np.log(v0) + s / steps * np.log(v1))
        for _ in range(60):
            F, A = F_and_A(np.exp(y), w, beta)
            Q = F / np.exp(y)
            r = Q - v
            J = A - np.diag(A.sum(axis=1) + (1 + beta) * v)
            st = np.linalg.solve(J, -r)
            y = y + st * min(1.0, 1.0 / max(1e-300, np.max(np.abs(st))))
            if np.max(np.abs(st)) < 1e-13:
                break
    F, A = F_and_A(np.exp(y), w, beta)
    return np.exp(y), np.max(np.abs(F / np.exp(y) - v1) / v1)


def main():
    print("1. inequality (d) and monotonicity: delta^(n)_i nonincreasing in n; quotient nondecreasing in i")
    for beta in (0.1, 0.5, 0.9):
        worst_n = worst_i = -1.0
        res = 0.0
        for trial in range(6):
            w = np.exp(rng.uniform(-3, 3, 26))
            old = None
            for n in (3, 6, 12, 25):
                d, e = solve1(w[: n + 1], beta)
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
        res = 0.0
        for trial in range(10):
            w = np.exp(rng.uniform(-3, 3, 16))
            v = np.sort(np.exp(rng.uniform(-3, 3, 15)))
            e, r0 = solve1(w, beta)
            d, r1 = follow(w, np.ones(15), v, beta, e, 40)
            res = max(res, r0, r1)
            q = e / d
            worst = max(worst, np.max(q[:-1] / q[1:] - 1))
            d, r1 = follow(w, np.ones(15), rng.permutation(v), beta, e, 40)
            res = max(res, r1)
            q = e / d
            ctrl = max(ctrl, np.max(q[:-1] / q[1:] - 1))
        print(f"   beta={beta}: max relative decrease of e_i/d_i = {worst:.2e} (<= 0 expected); control {ctrl:.2e}; residual {res:.1e}")
    print("3. w = 1: delta^(n)_i, i = 1, 5, 20, for growing n, and lambda_n -> 0")
    for beta in (0.5,):
        for n in (25, 50, 100, 200, 400):
            d, e = solve1(np.ones(n + 1), beta)
            print(f"   beta={beta} n={n}: {d[1]/d[0]:.6f} {d[5]/d[0]:.6f} {d[20]/d[0]:.6f}  lambda_n = {d[0]**(1+beta):.5f}")


if __name__ == "__main__":
    main()
