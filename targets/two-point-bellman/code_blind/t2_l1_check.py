"""Numerical sanity checks for T2(ii) (evidence only).

Convention: d_j f(x) = (f(x) - f(S_j x))/2, |grad f|^2 = sum_j (d_j f)^2.
 (a) exhaustive over Boolean f: {-1,1}^n -> {0,1}, n <= 4: max E|f - Ef| / E|grad f|
 (b) multistart Nelder-Mead / Powell over real f, n <= 4: same ratio
 (c) exhaustive over sign functions g, n <= 4: max_x |grad L^{-1}(g - Eg)|(x)   (proved: <= pi/2)
All three should be <= pi/2 = 1.5707963...
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
import itertools
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(7)


def flips(n):
    idx = np.arange(2 ** n)
    return [idx ^ (1 << j) for j in range(n)]


def grad_norm(f, F):
    s = np.zeros(f.shape)
    for Fj in F:
        s = s + (0.5 * (f - f[..., Fj])) ** 2
    return np.sqrt(s)


def walsh_matrix(n):
    N = 2 ** n
    x = np.array([[1 - 2 * ((i >> j) & 1) for j in range(n)] for i in range(N)])  # x_j in {+1,-1}
    W = np.ones((N, N))
    sizes = np.zeros(N, dtype=int)
    for S in range(N):
        for j in range(n):
            if (S >> j) & 1:
                W[:, S] *= x[:, j]
                sizes[S] += 1
    return W, sizes


def ratio(f, F):
    num = np.mean(np.abs(f - f.mean()))
    den = np.mean(grad_norm(f, F))
    return num / den if den > 1e-14 else 0.0


if __name__ == "__main__":
    print("(a) Boolean f, exhaustive")
    for n in range(1, 5):
        F = flips(n)
        N = 2 ** n
        allf = np.array(list(itertools.product([0.0, 1.0], repeat=N)))
        num = np.mean(np.abs(allf - allf.mean(axis=1, keepdims=True)), axis=1)
        den = np.mean(grad_norm(allf, F), axis=1)
        mask = den > 0
        print(f"  n={n}: max ratio = {np.max(num[mask] / den[mask]):.6f}")

    print("(b) real f, multistart local search")
    for n, R in [(1, 50), (2, 200), (3, 200), (4, 100)]:
        F = flips(n)
        N = 2 ** n
        best = 0.0
        for _ in range(R):
            v0 = rng.standard_normal(N)
            if rng.random() < 0.5:
                v0 = (rng.random(N) < rng.random()).astype(float) + 0.1 * rng.standard_normal(N)
            r = minimize(lambda v: -ratio(v, F), v0, method="Powell", options={"maxiter": 20000, "xtol": 1e-9, "ftol": 1e-12})
            best = max(best, -r.fun)
        print(f"  n={n}: best ratio found = {best:.6f}")

    print("(c) max_x |grad L^{-1} g|, g sign function, exhaustive")
    for n in range(1, 5):
        F = flips(n)
        N = 2 ** n
        W, sizes = walsh_matrix(n)
        inv = np.zeros(N)
        inv[sizes > 0] = 1.0 / sizes[sizes > 0]
        G = np.array(list(itertools.product([-1.0, 1.0], repeat=N)))
        ghat = G @ W / N                      # Fourier coefficients
        h = (ghat * inv) @ W.T                # L^{-1}(g - Eg)
        m = np.max(grad_norm(h, F))
        print(f"  n={n}: max |grad L^-1 g|_inf = {m:.6f}")
    print(f"pi/2 = {np.pi/2:.6f};  sqrt(pi/2) = {np.sqrt(np.pi/2):.6f}")
