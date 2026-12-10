"""Numerical evaluation (evidence only) of the continuum coverage function
    rho_U(y) = int_U 1[|c-y|_inf <= delta(c)] (2 delta(c))^{-n} dc,   delta = dist_inf(., R^n \\ U),
for U = int V, V a voxel set (union of closed unit cells), with delta computed exactly.

Two independent estimators:
  * cartesian(): plain Monte Carlo over c uniform in the cube B(y, D), D = max delta;
  * polar():     rays y + s*theta, theta ~ cone measure of [-1,1]^n, s* found by bisection, inner integral
                 int_0^{s*} n s^{n-1} delta(y+s theta)^{-n} ds by composite Gauss-Legendre on the true delta
                 (the inequality delta <= 2s*-s of the proof is NOT used).
Theorem C1 of constructor_C.md predicts rho_U(y) >= kappa_n = int_0^1 n u^{n-1}/(1+u) du everywhere.
"""
import numpy as np
from scipy import ndimage


def kappa(n):
    from scipy.integrate import quad
    return quad(lambda u: n * u ** (n - 1) / (1 + u), 0, 1, epsabs=1e-14, epsrel=1e-14)[0]


class VoxelSet:
    def __init__(self, V):
        V = np.asarray(V, bool)
        self.n = V.ndim
        Vp = np.pad(V, 1, constant_values=False)
        self.Vp = Vp
        # complement cells that touch V (share at least a vertex): the nearest point of R^n \ U lies in one of them
        near = ndimage.binary_dilation(Vp, structure=np.ones((3,) * self.n, bool))
        cells = np.argwhere(near & ~Vp).astype(np.float64) - 1.0  # lower corners, original coordinates
        self.lo = cells
        self.hi = cells + 1.0
        self.D = None

    def delta(self, X):
        """exact dist_inf from points X (m,n) to the union of closed non-V cells; X assumed inside the padded box."""
        out = np.empty(len(X))
        B = max(1, int(4e7 // (len(self.lo) * self.n + 1)))
        for a in range(0, len(X), B):
            x = X[a:a + B, None, :]
            d = np.maximum(np.maximum(self.lo[None] - x, x - self.hi[None]), 0.0).max(axis=2)
            out[a:a + B] = d.min(axis=1)
        return out

    def inside(self, X):
        idx = np.floor(X).astype(int) + 1
        ok = np.all((idx >= 0) & (idx < np.array(self.Vp.shape)), axis=1)
        res = np.zeros(len(X), bool)
        res[ok] = self.Vp[tuple(idx[ok].T)]
        return res


def cartesian(S, y, N=400000, rng=None, D=None):
    rng = np.random.default_rng(rng)
    n = S.n
    if D is None:
        D = S.D
    vals = np.zeros(N)
    C = y + D * (2 * rng.random((N, n)) - 1)
    d = S.delta(C)
    m = (np.abs(C - y).max(axis=1) <= d) & (d > 0)
    vals[m] = (2 * d[m]) ** (-n)
    vals *= (2 * D) ** n
    return vals.mean(), vals.std() / np.sqrt(N)


def cone_sample(n, m, rng):
    X = 2 * rng.random((m, n)) - 1
    return X / np.abs(X).max(axis=1, keepdims=True)


def polar(S, y, m=2000, rng=None, panels=8, nodes=8):
    rng = np.random.default_rng(rng)
    n = S.n
    th = cone_sample(n, m, rng)
    lo = np.zeros(m)
    hi = np.full(m, S.D + 1.0)
    for _ in range(45):
        mid = 0.5 * (lo + hi)
        g = S.delta(y + mid[:, None] * th) - mid
        lo = np.where(g >= 0, mid, lo)
        hi = np.where(g >= 0, hi, mid)
    sstar = lo
    xg, wg = np.polynomial.legendre.leggauss(nodes)
    inner = np.zeros(m)
    for p in range(panels):
        a = p / panels
        b = (p + 1) / panels
        for x, w in zip(xg, wg):
            t = 0.5 * (b - a) * x + 0.5 * (a + b)
            s = t * sstar
            d = S.delta(y + s[:, None] * th)
            inner += 0.5 * (b - a) * w * n * t ** (n - 1) * (sstar / d) ** n
    # inner = int_0^1 n t^{n-1} (s*/delta(y + t s* theta))^n dt = int_0^{s*} n s^{n-1} delta^{-n} ds
    return inner.mean(), inner.std() / np.sqrt(m), inner.min()
