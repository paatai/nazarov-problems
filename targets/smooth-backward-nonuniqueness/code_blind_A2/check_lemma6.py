# Curated by Paata Ivanisvili
# Lemma 6 (resolvent bound for most r), used in Theorem 6(a).
# For test operators P0 with ||P0|| <= 1/4 and A with n eigenvalues in the window and further ones outside,
# compute R(r) = max_sigma ||(I - P0 - (r + i sigma) A)^{-1}|| on a grid r in [1, 3/2] (scale 2^k = 1)
# and report the 75%-quantile of log R(r) / (n+1).  It should stay bounded in n.  Evidence only.
import numpy as np

rng = np.random.default_rng(3)
gam = 0.25
L = 8 / (1 - gam)
rs = np.linspace(1.0, 1.5, 61)
sig = np.concatenate([np.linspace(-3, 3, 121), np.linspace(3.5, 40, 30), -np.linspace(3.5, 40, 30)])


def quant(A, P0):
    N = len(A)
    out = []
    for r in rs:
        worst = 0.0
        for s in sig:
            M = np.eye(N) - P0 - (r + 1j * s) * np.diag(A)
            worst = max(worst, 1 / np.linalg.svd(M, compute_uv=False)[-1])
        out.append(np.log(worst))
    return np.quantile(out, 0.75), np.max(out)


for n in (1, 2, 4, 8, 12, 16):
    outside = np.array([1 / L / 1.05 ** (j + 1) for j in range(4)] + [L * 1.05 ** (j + 1) for j in range(4)] + [-0.5, 0.0])
    res = []
    # (1) all eigenvalues equal, P0 = shift inside the window (Jordan block), coupled to the outside modes
    A1 = np.concatenate([np.full(n, 0.8), outside])
    S = np.zeros((n + 10, n + 10))
    for i in range(n + 9):
        S[i, i + 1] = 1
    res.append(quant(A1, gam * S))
    # (2) eigenvalues spread in [1/1.5, 1], random contraction
    A2 = np.concatenate([np.linspace(1 / 1.5, 1.0, n), outside])
    X = rng.standard_normal((n + 10, n + 10))
    res.append(quant(A2, gam * X / np.linalg.norm(X, 2)))
    # (3) eigenvalues spread, shift
    res.append(quant(A2, gam * S))
    print('n = %2d:' % n, '  '.join('75%%-quantile of log R/(n+1) = %.3f (max %.2f)' % (a / (n + 1), b / (n + 1)) for a, b in res))
