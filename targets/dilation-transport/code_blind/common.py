import numpy as np


def Mk(x, y, th, k):
    """power mean (th*x^k+(1-th)*y^k)^(1/k); geometric for k=0."""
    x = np.asarray(x, float); y = np.asarray(y, float)
    if k == 0:
        with np.errstate(divide="ignore"):
            return np.where((x > 0) & (y > 0), x**th * y**(1 - th), 0.0)
    if k < 0:
        with np.errstate(divide="ignore"):
            return np.where((x > 0) & (y > 0), (th * x**k + (1 - th) * y**k)**(1.0 / k), 0.0)
    return (th * x**k + (1 - th) * y**k)**(1.0 / k)


def Phi(s, d, k):
    return Mk(s, 1.0, d, k)


def Lfun(g, d, k):
    return 1.0 - Phi(1.0 - g, d, k)


def random_density(k, rng, nx=200001):
    """density on K=(0,1) that is k-concave; returns grid x, density p (unnormalized ok)."""
    x = np.linspace(0.0, 1.0, nx)
    xi = 0.5 * (x[1:] + x[:-1])
    nk = rng.integers(1, 5)
    if k == 1:
        p = np.ones_like(xi)
    elif 0 < k < 1:
        # phi concave positive: min of positive affine functions
        A = rng.exponential(1.0, nk) * rng.choice([0.0, 1.0], nk, p=[0.2, 0.8])
        B = rng.exponential(1.0, nk) * rng.choice([0.0, 1.0], nk, p=[0.2, 0.8])
        A[A + B == 0] = 1.0
        phi = np.min(A[:, None] * (1 - xi)[None, :] + B[:, None] * xi[None, :], axis=0) + 1e-300
        p = phi**((1 - k) / k)
    elif k == 0:
        sl = rng.uniform(-40, 40, nk)
        x0 = rng.uniform(0, 1, nk)
        psi = np.min(sl[:, None] * (xi[None, :] - x0[:, None]), axis=0)
        p = np.exp(psi - psi.max())
    else:
        # psi convex positive: max of positive affine functions; p = psi^((1-k)/k)
        A = rng.exponential(1.0, nk) + 1e-3
        B = rng.exponential(1.0, nk) + 1e-3
        sc = rng.choice([1.0, 30.0])
        A = A * np.where(rng.random(nk) < 0.5, sc, 1.0)
        psi = np.max(A[:, None] * (1 - xi)[None, :] + B[:, None] * xi[None, :], axis=0)
        p = psi**((1 - k) / k)
    return x, p


class Measure:
    """probability on (0,1) from cell densities on a fine grid; exact cumulative via midpoint rule."""

    def __init__(self, x, p):
        self.x = x
        h = np.diff(x)
        w = p * h
        self.c = np.concatenate([[0.0], np.cumsum(w)])
        self.c /= self.c[-1]

    def F(self, t):
        return np.interp(t, self.x, self.c)

    def R(self, t):
        return 1.0 - self.F(t)

    def mass(self, a, b):
        return self.F(b) - self.F(a)


def model_density(k, nx=200001):
    """nu_k for k>0 on (0,1/k), rescaled to (0,1): u = t/k."""
    x = np.linspace(0.0, 1.0, nx)
    xi = 0.5 * (x[1:] + x[:-1])
    p = (1 - xi)**(1.0 / k - 1)
    return x, p
