"""Direct geometric check of Lemma 2: for h = rho_K^{n-k} with g = T_k h > 0 and rho_L^k = (kappa_{n-k}/kappa_k) g,
vol_k(L cap H) = vol_{n-k}(K cap H^perp) for random k-dimensional H (non-zonal h: harmonics about several axes).
Section integrals are computed by exact cubature (Gauss product rules on the subspheres for polynomials).
Curated by Paata Ivanisvili.  Evidence only."""
import numpy as np
from scipy.special import eval_gegenbauer, gammaln, roots_jacobi

rng = np.random.default_rng(4)


def kappa(p): return np.exp(p / 2 * np.log(np.pi) - gammaln(p / 2 + 1))


def G(n, j, t):
    lam = n / 2 - 1
    return eval_gegenbauer(j, lam, t) / eval_gegenbauer(j, lam, 1.0)


def tj(n, k, j):
    out = 1.0
    for i in range(j // 2):
        out *= -(2 * i + k) / (2 * i + n - k)
    return out


def sphere_rule(d, m=12):
    """nodes and probability weights on S^{d-1}, exact for polynomials of degree < 2m-1"""
    if d == 1:
        return np.array([[1.0], [-1.0]]), np.array([0.5, 0.5])
    if d == 2:
        a = 2 * np.pi * np.arange(4 * m) / (4 * m)
        return np.stack([np.cos(a), np.sin(a)], -1), np.full(4 * m, 1 / (4 * m))
    X, W = sphere_rule(d - 1, m)
    x, w = roots_jacobi(m, (d - 3) / 2, (d - 3) / 2)
    w = w / w.sum()
    P = np.concatenate([np.concatenate([np.full((len(X), 1), a), np.sqrt(1 - a * a) * X], 1) for a in x])
    return P, np.concatenate([b * W for b in w])


for n, k in ((5, 2), (6, 2), (7, 3), (6, 4), (6, 3)):
    axes = rng.normal(size=(4, n)); axes /= np.linalg.norm(axes, axis=1)[:, None]
    js = [2, 4, 4, 6]
    c = [0.25, 0.2, -0.15, 0.1]
    # scale so that h > 0 and T_k h > 0 (|G_j| <= 1)
    sc = 0.9 / max(sum(abs(ci) for ci in c), sum(abs(ci * tj(n, k, j)) for ci, j in zip(c, js)))
    h = lambda u: 1 + sc * sum(ci * G(n, j, u @ a) for ci, j, a in zip(c, js, axes))
    g = lambda u: 1 + sc * sum(ci * tj(n, k, j) * G(n, j, u @ a) for ci, j, a in zip(c, js, axes))
    err = 0
    for _ in range(20):
        Q, _r = np.linalg.qr(rng.normal(size=(n, n)))
        H, Hp = Q[:, :k], Q[:, k:]
        X, W = sphere_rule(k); Y, V = sphere_rule(n - k)
        volL = kappa(k) * (W @ (kappa(n - k) / kappa(k) * g(X @ H.T)))      # vol_k(L cap H) = kappa_k * mean rho_L^k
        volK = kappa(n - k) * (V @ h(Y @ Hp.T))
        err = max(err, abs(volL - volK) / volK)
    print((n, k), "max relative error over 20 random subspaces: %.1e" % err)
