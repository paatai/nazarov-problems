# Curated by Paata Ivanisvili
"""Numerical check (evidence only) of |I_kK| <= |I_kB_K| for star bodies without symmetry.

||x||_K^{-(n-k)} = sum_i c_i (x^T A_i x)^{-(n-k)/2}, A_i positive definite, c_i > 0.  The Fourier transform (exponent -2 pi i) is
lambda(k) sum_i c_i det(A_i)^{-1/2} (xi^T A_i^{-1} xi)^{-k/2} > 0, so I_kK exists and is explicit.  Printed: the maximum over random
choices of  || T_k f ||_{n/k} / (lambda(k) ||f||_{n/(n-k)}).  Both integrals over the sphere are computed by importance sampling from
mixtures of angular central Gaussian distributions (density det(S)^{-1/2} (t^T S^{-1} t)^{-n/2} with respect to sigma), for which the
weights are bounded; for a single ellipsoid the estimate is exact (value 1).
"""
import numpy as np

rng = np.random.default_rng(2)
M = 20_000


def quad(th, S):
    return np.einsum("ij,jk,ik->i", th, S, th)


def sphere_mean(fun, Sig):
    """int fun d sigma, sampling from the equal mixture of ACG(Sig_i)"""
    r, n = len(Sig), Sig[0].shape[0]
    X = np.concatenate([rng.normal(size=(M, n)) @ np.linalg.cholesky(S).T for S in Sig])
    X /= np.linalg.norm(X, axis=1)[:, None]
    dens = sum(np.linalg.det(S) ** -0.5 * quad(X, np.linalg.inv(S)) ** (-n / 2) for S in Sig) / r
    v = fun(X) / dens
    return v.mean(), v.std() / np.sqrt(len(v))


for n, k in [(6, 2), (8, 2), (9, 3), (12, 4), (5, 2), (7, 2), (7, 3), (8, 3)]:
    q, p = n / k, n / (n - k)
    best, err, single = 0, 0, []
    for t in range(200):
        r = 1 if t < 5 else int(rng.integers(2, 5))
        eps = rng.uniform(0.02, 0.6)
        A = []
        for i in range(r):
            B = np.eye(n) + eps * rng.normal(size=(n, n))
            S = B @ B.T
            A.append(S / np.linalg.det(S) ** (1 / n))
        c = rng.uniform(0.2, 1, size=r)
        Ai = [np.linalg.inv(S) for S in A]
        h = lambda x: sum(ci * quad(x, S) ** (-k / 2) for ci, S in zip(c, Ai)) ** q
        f = lambda x: sum(ci * quad(x, S) ** (-(n - k) / 2) for ci, S in zip(c, A)) ** p
        a, ea = sphere_mean(h, A)
        b, eb = sphere_mean(f, Ai)
        ratio = a ** (1 / q) / b ** (1 / p)
        if r == 1:
            single.append(ratio)
        elif ratio > best:
            best, err = ratio, ratio * (ea / a / q + eb / b / p)
    print("n=%d k=%d (n/k=%.3f): max over mixtures %.5f +- %.5f ; single ellipsoids %.6f .. %.6f" % (n, k, n / k, best, err, min(single), max(single)))
