# Curated by Paata Ivanisvili
"""Numerical check (evidence only) of Corollary 2: for h = T_k f / lambda(k), f = sum c_i (x^T A_i x)^{-(n-k)/2}, and an ellipsoid
E = {x^T S x <= 1} with det S = 1:   int h^j rho_E^{n-jk} d sigma <= ||f||_{n/(n-k)}^j ,  jk < n.
Equality for one ellipsoid A and S = A^{-1}.  Importance sampling as in check_mixtures.py."""
import numpy as np

rng = np.random.default_rng(4)
M = 20_000


def quad(th, S):
    return np.einsum("ij,jk,ik->i", th, S, th)


def sphere_mean(fun, Sig):
    r, n = len(Sig), Sig[0].shape[0]
    X = np.concatenate([rng.normal(size=(M, n)) @ np.linalg.cholesky(S).T for S in Sig])
    X /= np.linalg.norm(X, axis=1)[:, None]
    dens = sum(np.linalg.det(S) ** -0.5 * quad(X, np.linalg.inv(S)) ** (-n / 2) for S in Sig) / r
    v = fun(X) / dens
    return v.mean(), v.std() / np.sqrt(len(v))


def rnd(n, eps):
    B = np.eye(n) + eps * rng.normal(size=(n, n))
    S = B @ B.T
    return S / np.linalg.det(S) ** (1 / n)


for n, k, j in [(5, 2, 2), (7, 3, 2), (7, 2, 3), (7, 2, 2), (11, 4, 2)]:
    p = n / (n - k)
    A = rnd(n, 0.4)
    Ai = np.linalg.inv(A)
    a, _ = sphere_mean(lambda x: quad(x, Ai) ** (-j * k / 2) * quad(x, Ai) ** (-(n - j * k) / 2), [A])
    b, _ = sphere_mean(lambda x: quad(x, A) ** (-n / 2), [Ai])
    eq = a / b ** (j / p)
    best = (0, 0)
    for t in range(150):
        r = int(rng.integers(1, 4))
        eps = rng.uniform(0.02, 0.6)
        As = [rnd(n, eps) for _ in range(r)]
        Ais = [np.linalg.inv(S) for S in As]
        S = rnd(n, eps) if t % 2 else Ais[0]
        c = rng.uniform(0.2, 1, size=r)
        a, ea = sphere_mean(lambda x: sum(ci * quad(x, T) ** (-k / 2) for ci, T in zip(c, Ais)) ** j * quad(x, S) ** (-(n - j * k) / 2),
                            As + [np.linalg.inv(S)])
        b, eb = sphere_mean(lambda x: sum(ci * quad(x, T) ** (-(n - k) / 2) for ci, T in zip(c, As)) ** p, Ais)
        q = a / b ** (j / p)
        best = max(best, (q, q * (ea / a + j / p * eb / b)))
    print("n=%d k=%d j=%d: equality case %.6f ; max of the quotient over random (f,E): %.5f +- %.5f" % (n, k, j, eq, *best))
