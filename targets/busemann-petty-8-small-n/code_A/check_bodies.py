# Curated by Paata Ivanisvili
"""Floating point tests (evidence only) of every inequality of constructor_A.md on origin-symmetric polytopes in R^n in isotropic position.
K = { |<x,n_i>| <= h_i }.  Monte Carlo over the sphere (antithetic), exact radial function, normals and secants."""
import math
import sys
import numpy as np
from scipy.spatial import ConvexHull

rng = np.random.default_rng(4)
kap = lambda n: math.pi ** (n / 2) / math.gamma(n / 2 + 1)


def sphere(n, N):
    U = rng.normal(size=(N, n)); return U / np.linalg.norm(U, axis=1)[:, None]


def isotropic(A, n, W):
    """A: rows n_i/h_i.  linear image in isotropic position with E rho^{n-1} = 1"""
    for _ in range(12):
        rho = 1 / np.abs(W @ A.T).max(1); M = np.einsum("i,ij,ik->jk", rho ** (n + 2), W, W) / len(W)
        L = np.linalg.cholesky(np.linalg.inv(M)).T; L /= np.linalg.det(L) ** (1 / n)            # new body L K
        A = A @ np.linalg.inv(L)
    rho = 1 / np.abs(W @ A.T).max(1); return A * (rho ** (n - 1)).mean() ** (1 / (n - 1))


def omega(n, r):
    g = np.linspace(0.3, 4, 40001); f = np.sqrt(r * g ** (n - 3) / (r + g)); c = np.r_[0, np.cumsum((f[1:] + f[:-1]) / 2 * np.diff(g))]
    return lambda x: np.interp(x, g, c - np.interp(1.0, g, c))


def test(name, A, n, W, Us):
    A = isotropic(A, n, W); P = W @ A.T; i = np.abs(P).argmax(1); rho = 1 / np.abs(P[np.arange(len(W)), i]); h = 1 / np.linalg.norm(A, axis=1)[i]; sec = rho / h
    E = lambda f: f.mean(); z = rho ** (n - 1); lam = E(rho ** (n + 2)) / E(rho ** n); r = math.sqrt(3 * lam / (n + 2)); R = math.sqrt((n + 1) * lam / 2)
    D = E(z * (sec - 1)); w = omega(n, r); om = w(rho); T2 = sec ** 2 - 1; grad = r * rho ** (n - 3) / (r + rho) * rho ** 2 * T2
    a = []
    for u in Us:
        X = sphere(n, 40000); X -= np.outer(X @ u, u); X /= np.linalg.norm(X, axis=1)[:, None]; a.append((1 / np.abs(X @ A.T).max(1) ** (n - 1)).mean())
    a = np.array(a); a2 = a / a.mean(); J = np.log((a2 ** (n + 1)).mean()) - (n + 1) / n * np.log((a2 ** n).mean()); v = a2.var()
    M = kap(n) / kap(n - 1) * n / math.sqrt(2 * (n + 1)); amax = M * E(rho ** n) / math.sqrt(lam); CJ = sum(j * amax ** (j - 1) for j in range(1, n + 1)) / n
    Q = rho ** (n + 2) - 1; y = z - 1; n2, n4 = 1 / (n - 1) ** 2, 9 / ((n - 1) ** 2 * (n + 1) ** 2)
    best = min((np.mean((y - c * Q - np.mean(y - c * Q)) ** 2) for c in np.linspace(0, .6, 61))); vub = n4 * y.var() + (n2 - n4) * best
    bo = min((np.var(om - c * Q) for c in np.linspace(0, .1, 101))); low = 4 * (n + 2) * om.var() - (2 * n + 8) * bo
    mom = {p: E(rho ** (n + p)) / E(rho ** n) / lam ** (p / 2) for p in (1, 4, 12)}
    es = lambda p: math.gamma((p + 1) / 2) * math.gamma(n / 2) / (math.gamma(.5) * math.gamma((n + p) / 2))
    cp = {p: (n + p) / (n * es(p)) * math.gamma(p + 1) * math.gamma(n + 1) / math.gamma(n + p + 1) * ((n + 1) / 2) ** (p / 2) for p in mom}
    lhs = math.log(1 + D) - (n - 1) / n * math.log(E(rho ** n))
    print("%-18s lam %.3f r %.3f<=%.3f R %.3f>=%.3f | LHS %.4f J %.4f | D %.4f >= E|grad w|^2 %.4f >= %.4f | Var a %.5f <= %.5f, J/Var %.2f <= C_J %.2f, max a %.3f <= %.3f | moments p=1: %.3f>=%.3f, p=4: %.3f<=%.3f, p=12: %.3f<=%.3f"
          % (name, lam, r, rho.min(), R, rho.max(), lhs, J, D, E(grad), low, v, vub, J / v, CJ, a.max(), amax, mom[1], cp[1], mom[4], cp[4], mom[12], cp[12]), flush=True)
    assert lhs > J and D > E(grad) * .999 and E(grad) > low and v < vub * 1.1 and J < CJ * v and mom[1] > cp[1] and mom[4] < cp[4] and mom[12] < cp[12] and lam >= 1 and r <= rho.min() * 1.01 and rho.max() <= R * 1.01


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    W = sphere(n, 200000); W = np.vstack([W[:100000]] + [W[:100000] * s for s in ([1] * (n - 1) + [-1],)]); Us = sphere(n, 250)
    test("cube", np.eye(n), n, W, Us)
    S = np.array(np.meshgrid(*[[-1, 1]] * n)).reshape(n, -1).T; test("cross-polytope", S.astype(float), n, W, Us)
    B = sphere(n - 1, 60); test("cylinder", np.vstack([np.c_[B, np.zeros(60)], np.eye(n)[-1:]]), n, W, Us)
    test("double cone", np.vstack([np.c_[B, np.ones(60)], np.c_[B, -np.ones(60)]]), n, W, Us)
    for m in (n + 2, 2 * n, 4 * n, 12 * n): test("random %d facets" % (2 * m), rng.normal(size=(m, n)), n, W, Us)
    for m in (n + 1, 2 * n, 5 * n):
        X = rng.normal(size=(m, n)); H = ConvexHull(np.vstack([X, -X])); test("random %d vertices" % (2 * m), H.equations[:, :-1] / -H.equations[:, -1:], n, W, Us)
    print("all inequalities hold in all tests")
