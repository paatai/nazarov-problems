# Curated by Paata Ivanisvili
# N213, D1, blind reconstruction: numerical test of S3, S4, S5.
# S3: random finite probability spaces, random symmetric weights K scaled so that the spectral gap constant is exactly 1;
#     minimise  sum K G_p(f(x),f(y)) / E|f|^p  over f: Omega -> R^d with E f = 0.   Claim: the minimum is >= 1.
# S4: maximise sum_j ||E_j f||_p^p / ||f||_p^p over mean zero f on the cube.          Claim: the maximum is n-1.
# S5: maximise E|f(eps x)|^p / (rho E|f|^p).                                         Claim: the maximum is 1.
import itertools, sys
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(20261230)
PS = [2.0, 2.05, 2.5, 3.0, 4.0, 5.5, 7.0, 10.0]


def powp(v, p):
    return np.sum(v * v, axis=-1) ** (p / 2)


def gap(K, pi):
    """smallest value of sum K (h(x)-h(y))^2/4 / Var_pi(h)"""
    n = len(pi)
    L = (np.diag(K.sum(1)) - K) / 2
    s = np.sqrt(pi)
    M = L / np.outer(s, s)
    w = np.linalg.eigvalsh((M + M.T) / 2)
    return w[1]


def ratio_s3(z, K, pi, p, d):
    n = len(pi)
    f = z.reshape(n, d)
    f = f - pi @ f
    a = powp(f, p)
    mid = powp((f[:, None, :] + f[None, :, :]) / 2, p)
    G = (a[:, None] + a[None, :]) / 2 - mid
    den = pi @ a
    if den < 1e-280:
        return 1e9
    return float(np.sum(K * G) / den)


def test_s3(trials):
    worst = {p: (9.0, None) for p in PS}
    for t in range(trials):
        n = int(rng.integers(2, 7))
        pi = rng.gamma(rng.choice([0.2, 1.0, 5.0]), size=n) + 1e-3
        pi /= pi.sum()
        kind = rng.integers(0, 3)
        A = rng.random((n, n)) ** rng.choice([1.0, 6.0])
        if kind == 1:
            A *= rng.random((n, n)) < 0.5
        A = np.triu(A, 1)
        if kind == 2:
            A[np.arange(n - 1), np.arange(1, n)] += rng.random(n - 1)
        K = A + A.T
        g = gap(K, pi)
        if not g > 1e-6:
            continue
        K /= g
        d = int(rng.integers(1, 4))
        for p in PS:
            for start in range(2):
                z0 = rng.normal(size=n * d) * np.exp(rng.normal(size=n * d))
                r = minimize(ratio_s3, z0, args=(K, pi, p, d), method="L-BFGS-B", options=dict(maxiter=300))
                if r.fun < worst[p][0]:
                    worst[p] = (float(r.fun), (n, d, int(kind)))
    print("S3: smallest ratio found (claim: >= 1)")
    for p in PS:
        print("  p=%5.2f  min ratio %.12f  (points, dim, type) = %s" % (p, *worst[p]))


def cube(n):
    X = np.array(list(itertools.product([1, -1], repeat=n)))
    idx = {tuple(x): i for i, x in enumerate(X)}
    flip = np.array([[idx[tuple(np.where(np.arange(n) == j, -x, x))] for j in range(n)] for x in X])
    return X, flip


def test_cube(nmax, starts):
    print("S4: largest sum_j ||E_j f||^p / ||f||^p (claim: n-1);  S5: largest quotient over rho (claim: 1)")
    rhos = [0.02, 0.2, 0.5, 0.8, 0.98]
    for n in range(1, nmax + 1):
        X, flip = cube(n)
        N = 2 ** n
        subsets = [T for r in range(n + 1) for T in itertools.combinations(range(n), r)]
        proj = []
        for T in subsets:
            key = X[:, list(T)]
            P = (key[:, None, :] == key[None, :, :]).all(-1).astype(float)
            proj.append(P / P.sum(1, keepdims=True))
        for p in PS:
            best4, best5 = -1.0, -1.0
            for s in range(starts):
                d = int(rng.integers(1, 4))
                z0 = rng.normal(size=N * d) * np.exp(rng.normal(size=N * d))

                def q4(z):
                    f = z.reshape(N, d); f = f - f.mean(0)
                    den = powp(f, p).mean()
                    return -sum(powp((f + f[flip[:, j]]) / 2, p).mean() for j in range(n)) / den

                best4 = max(best4, -minimize(q4, z0, method="L-BFGS-B", options=dict(maxiter=300)).fun)
                rho = rhos[s % len(rhos)]
                wt = [rho ** len(T) * (1 - rho) ** (n - len(T)) for T in subsets]

                def q5(z):
                    f = z.reshape(N, d); f = f - f.mean(0)
                    den = powp(f, p).mean()
                    return -sum(w * powp(P @ f, p).mean() for w, P in zip(wt, proj)) / (rho * den)

                best5 = max(best5, -minimize(q5, z0, method="L-BFGS-B", options=dict(maxiter=300)).fun)
            print("  n=%d p=%5.2f  S4: %.10f (n-1 = %d)   S5: %.10f" % (n, p, best4, n - 1, best5), flush=True)


if __name__ == "__main__":
    test_s3(int(sys.argv[1]))
    test_cube(int(sys.argv[2]), int(sys.argv[3]))
