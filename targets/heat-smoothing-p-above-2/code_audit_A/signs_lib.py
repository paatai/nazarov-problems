import itertools
import numpy as np


def cube(n):
    x = np.array(list(itertools.product((1, -1), repeat=n)), float); S = np.array(list(itertools.product((0, 1), repeat=n)))
    return x, S.sum(1), np.array([[np.prod(np.where(s == 1, y, 1.0)) for s in S] for y in x])


def ratio(f, p, deg, W):
    N = W @ (deg * (W.T @ f / len(f))); return float(np.mean(np.sign(f) * np.abs(f) ** (p - 1) * N) / np.mean(np.abs(f) ** p))


cF = lambda p: 2 * (p - 1) / (p * p - 2 * p + 2)


def solve(sig, x, low, rng):
    """Gauss-Newton for E f w_S = 0, |S| <= 1, f = sig prod(1+a_i x_i), a in [-1,1]^n; None if no solution was found"""
    n = x.shape[1]; a = rng.uniform(-1, 1, n) * rng.choice([.1, .9])
    for _ in range(50):
        F = low.T @ (sig * np.prod(1 + a * x, axis=1)) / len(x)
        if np.abs(F).max() < 1e-13: break
        J = np.array([low.T @ (sig * np.prod(1 + np.delete(a, i) * np.delete(x, i, 1), axis=1) * x[:, i]) / len(x) for i in range(n)]).T
        a = np.clip(a - np.linalg.lstsq(J, F, rcond=None)[0], -1, 1)
    f = sig * np.prod(1 + a * x, axis=1); return a if np.abs(low.T @ f).max() / len(x) < 1e-11 and np.abs(f).max() > 1e-6 else None


def is_tensor(f, n):
    """f = g(x_A) h(x_B) with E g = E h = 0 for some partition A, B?"""
    F = f.reshape((2,) * n)
    for r in range(1, n // 2 + 1):
        for A in itertools.combinations(range(n), r):
            B = [i for i in range(n) if i not in A]; M = F.transpose(list(A) + B).reshape(2 ** r, -1); s = np.linalg.svd(M, compute_uv=False)
            if s[1] < 1e-7 * s[0] and abs(M.sum(0)).max() < 1e-7 * s[0] and abs(M.sum(1)).max() < 1e-7 * s[0]: return True
    return False
