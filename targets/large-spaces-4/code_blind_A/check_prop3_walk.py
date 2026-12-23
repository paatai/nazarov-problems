"""Sanity check of the walk in the proof of Proposition 3 (blind reconstruction A).

Body: K = A(B_2^2) in R^m with rows phi_j = sqrt(2/m) (cos(pi j/m), sin(pi j/m)),
so N(y) = h_K(y) = |sum_j y_j phi_j|_2, N(e_j) = sqrt(2/m) =: c, and for the flat
vector a = m^{-1/2}(1,...,1) the least lambda with |v| >= a, v in lambda K, is
(sqrt(2) sin(pi/(2m)))^{-1}.  We take Lambda below this value and Lambda >= 2/c,
run the walk with exact dual weights b^sigma (convex quadratic programme solved by
non-negative least squares), and check
    N(D_k) <= 3,  N(W_k) <= 4,  sum_k E N(W_{k+1}-W_k)^2 >= c^2 Lambda.
"""
import numpy as np
from scipy.optimize import nnls

rng = np.random.default_rng(20261222)
m = 40
th = np.pi * np.arange(1, m + 1) / m
Phi = np.sqrt(2.0 / m) * np.vstack([np.cos(th), np.sin(th)])   # 2 x m
c = np.sqrt(2.0 / m)
a = np.full(m, 1.0 / np.sqrt(m))
lam_a = 1.0 / (np.sqrt(2) * np.sin(np.pi / (2 * m)))
Lam = 0.95 * lam_a
assert Lam >= 2.0 / c, (Lam, 2 / c)


def N(y):
    return np.linalg.norm(Phi @ y)


def dual_weight(sigma):
    """b >= 0 with <a,b> = 1 and N(sigma b) (nearly) minimal."""
    P = 1e6
    A = np.vstack([Phi * sigma, P * a])
    rhs = np.array([0.0, 0.0, P])
    b, _ = nnls(A, rhs)
    b = b / (a @ b)
    return b


cache = {}


def weight(sigma):
    key = tuple(sigma > 0)
    if key not in cache:
        b = dual_weight(sigma)
        val = N(sigma * b)
        assert val < 1.0 / Lam, (val, 1 / Lam)
        S = np.sum(b / a)
        cache[key] = (b, S)
    return cache[key]


def run():
    sigma = np.ones(m)
    D = np.zeros(m)
    W = sigma * a - D
    acc = 0.0          # sum of 1/S over steps
    qv = 0.0           # conditional expectation of N(dW)^2, accumulated exactly
    maxD = N(D)
    maxW = N(W)
    steps = 0
    while acc < Lam:
        b, S = weight(sigma)
        pi = b / (a * S)
        drift = -(2.0 / S) * sigma * b
        # exact conditional expectation of N(dW)^2
        for j in np.nonzero(pi > 0)[0]:
            dZ = np.zeros(m)
            dZ[j] = -2 * sigma[j] * a[j]
            qv += pi[j] * N(dZ - drift) ** 2
        j = rng.choice(m, p=pi / pi.sum())
        Z_new = sigma * a
        Z_new[j] = -Z_new[j]
        D_new = D + drift
        W_new = Z_new - D_new
        sigma[j] = -sigma[j]
        D, W = D_new, W_new
        acc += 1.0 / S
        steps += 1
        maxD = max(maxD, N(D))
        maxW = max(maxW, N(W))
    return steps, maxD, maxW, qv


res = [run() for _ in range(40)]
steps = np.array([r[0] for r in res])
print("m =", m, " c =", c, " lambda_a =", lam_a, " Lambda =", Lam, " 2/c =", 2 / c)
print("steps: min/mean/max", steps.min(), steps.mean(), steps.max())
print("max N(D_k) over runs:", max(r[1] for r in res), " (bound 3)")
print("max N(W_k) over runs:", max(r[2] for r in res), " (bound 4)")
print("mean of sum_k E N(dW)^2:", np.mean([r[3] for r in res]),
      " min:", min(r[3] for r in res), " c^2 Lambda =", c ** 2 * Lam)
