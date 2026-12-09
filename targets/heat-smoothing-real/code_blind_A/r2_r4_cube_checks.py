"""R2 (splitting inequality), Clarkson, R3 constant, R4 reverse heat bound, R9 barrier: brute-force checks on small cubes.

R2: ||Delta g||^r + ||(n-Delta) g||^r <= n^r ||g||^r, r = max(p,p'), all real g.  (random + adversarial local maximization)
Clarkson (1<p<2): ||(u+v)/2||^{p'} + ||(u-v)/2||^{p'} <= (||u||^p/2 + ||v||^p/2)^{p'/p}.
R4: for g in P^n_k: ||e^{t Delta} g||_p <= K_p^k e^{kt} ||g||_p (equivalent to R4 via f = g w_[n]).
R9: f = w_[d] prod_{i>d}(1 + a x_i):  ||T_rho f||_2/||f||_p = rho^d phi(a)^{n-d}.
Run: OMP_NUM_THREADS=1 nice -n 10 python3 r2_r4_cube_checks.py > r2_r4_cube_checks.txt
"""
import itertools
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(7)


def cube(n):
    return np.array(list(itertools.product([1, -1], repeat=n)), dtype=float)


def walsh_matrix(n):
    X = cube(n)
    subsets = list(itertools.product([0, 1], repeat=n))
    W = np.array([[np.prod(x[np.array(s, dtype=bool)]) for s in subsets] for x in X])
    sizes = np.array([sum(s) for s in subsets])
    return W, sizes  # f(x) = W @ a ; a = W.T @ f / 2^n


def norm(f, p):
    return np.mean(np.abs(f) ** p) ** (1 / p)


def mult(W, sizes, phi):
    N = W.shape[0]
    return W @ np.diag(phi(sizes)) @ W.T / N


def r2():
    print("R2: max of (||Dg||^r + ||(n-D)g||^r)/(n^r ||g||^r)")
    for n in [3, 4, 5, 6]:
        W, sizes = walsh_matrix(n)
        D = mult(W, sizes, lambda s: s.astype(float))
        Dc = n * np.eye(W.shape[0]) - D
        for p in [1.1, 1.5, 3.0, 6.0]:
            r = max(p, p / (p - 1))

            def ratio(g):
                return (norm(D @ g, p) ** r + norm(Dc @ g, p) ** r) / (n ** r * norm(g, p) ** r)

            best = 0.0
            for _ in range(60):
                g0 = rng.normal(size=W.shape[0]) * rng.choice([1, 0.1], size=W.shape[0])
                res = minimize(lambda g: -ratio(g), g0, method="L-BFGS-B", options={"maxiter": 2000})
                best = max(best, -res.fun)
            print(f"  n={n} p={p:3.1f} r={r:5.2f}  max ratio = {best:.10f}")


def clarkson():
    print("Clarkson (1<p<2) and (p>=2) random check: max LHS/RHS")
    for p in [1.1, 1.5, 1.9, 2.5, 4.0]:
        worst = 0.0
        for _ in range(20000):
            m = rng.integers(1, 6)
            u, v = rng.normal(size=m), rng.normal(size=m)
            if p < 2:
                q = p / (p - 1)
                lhs = norm((u + v) / 2, p) ** q + norm((u - v) / 2, p) ** q
                rhs = (0.5 * norm(u, p) ** p + 0.5 * norm(v, p) ** p) ** (q / p)
            else:
                lhs = norm((u + v) / 2, p) ** p + norm((u - v) / 2, p) ** p
                rhs = 0.5 * norm(u, p) ** p + 0.5 * norm(v, p) ** p
            worst = max(worst, lhs / rhs)
        print(f"  p={p}: max LHS/RHS = {worst:.10f}")


def r3_constant():
    print("R3: lambda = n - (n^r - a^r)^{1/r} >= a^r/(r n^{r-1}); (C1) constant from (W) with c', d >= theta n")
    for p in [1.5, 3.0]:
        r = max(p, p / (p - 1))
        for th in [0.25, 0.5, 1.0]:
            for cp in [0.1, 0.5]:
                if cp * th > 1:
                    continue
                exact = (1 - (1 - (cp * th) ** r) ** (1 / r)) / th
                lower = cp ** r * th ** (r - 1) / r
                # brute force: min over n, d >= theta n of lambda/d with a = c' d
                mn = np.inf
                for n in range(1, 200):
                    for d in range(max(1, int(np.ceil(th * n))), n + 1):
                        a = cp * d
                        lam = n - (n ** r - a ** r) ** (1 / r)
                        mn = min(mn, lam / d)
                print(f"  p={p} r={r:.2f} theta={th} c'={cp}: formula c={exact:.6g}, brute min lambda/d={mn:.6g}, "
                      f"simple lower bound={lower:.6g}")


def r4():
    print("R4 (dual form): max over random g in P^n_k of ||e^{tD}g||_p / (K_p^k e^{kt} ||g||_p)")
    for n in [4, 6]:
        W, sizes = walsh_matrix(n)
        for k in [1, 2, 3]:
            for p in [1.2, 1.5, 3.0, 5.0]:
                Kp = max(np.sqrt(p - 1), 1 / np.sqrt(p - 1))
                worst = 0.0
                for t in [0.05, 0.3, 1.0]:
                    E = mult(W, sizes, lambda s: np.exp(t * s))
                    for _ in range(300):
                        a = rng.normal(size=W.shape[1]) * (sizes <= k)
                        g = W @ a
                        worst = max(worst, norm(E @ g, p) / (Kp ** k * np.exp(k * t) * norm(g, p)))
                print(f"  n={n} k={k} p={p}: max ratio = {worst:.4f}")


def r9():
    print("R9: f = w_[d] prod_{i>d}(1 + a x_i), ratio ||T_rho f||_2/||f||_p, brute force vs formula")
    for p, rho, a, d in [(1.5, 0.75, 0.3, 1), (1.2, 0.5, 0.4, 2)]:
        assert rho > np.sqrt(p - 1)
        phi = np.sqrt(1 + rho ** 2 * a ** 2) / (((1 + a) ** p + (1 - a) ** p) / 2) ** (1 / p)
        for n in [4, 8, 12]:
            X = cube(n)
            f = np.prod(X[:, :d], axis=1) * np.prod(1 + a * X[:, d:], axis=1)
            Tf = rho ** d * np.prod(X[:, :d], axis=1) * np.prod(1 + rho * a * X[:, d:], axis=1)
            brute = norm(Tf, 2) / norm(f, p)
            print(f"  p={p} rho={rho} a={a} d={d} n={n}: brute={brute:.10f} formula={rho**d*phi**(n-d):.10f} phi(a)={phi:.6f}")


if __name__ == "__main__":
    clarkson()
    r2()
    r3_constant()
    r4()
    r9()
