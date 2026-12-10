"""Hostile audit C, independent check (evidence only) of Theorem C1 / step (3) of Theorem C3.

For U = int V, V a voxel set (union of closed unit cells), K = cube (l_inf) or disc (l_2, n = 2), lambda in (0,1]:
    rho_lambda(y) = int_U 1[ ||y-c||_K <= delta(c)/lambda ] * lambda^n / (delta(c)^n |K|) dc,
delta = ||.||_K-distance to R^n minus U, computed exactly as the distance to the closed complement cells.
Claim: rho_lambda(y) >= gamma_n(lambda) for every y in U, and in fact every ray integral is >= gamma_n(lambda).

Written from scratch (no code shared with code_C). Two estimators:
  ray():  cone-measure rays; the support {s : lambda s <= delta(y+s theta)} is located on a grid and refined by
          bisection at every sign change (no monotonicity of g and no inequality (L) is assumed); the integrand
          n lambda^n s^(n-1) delta^-n is integrated by composite Gauss-Legendre on each support interval.
  cart(): plain Monte Carlo over centres c in the l_inf cube of radius D/lambda around y.
"""
import numpy as np
from scipy.integrate import quad


def gamma(n, lam):
    return lam ** n * quad(lambda u: n * u ** (n - 1) / (1 + u), 0, 1 / lam, epsabs=1e-13, epsrel=1e-13)[0]


class Vox:
    def __init__(self, V, norm='inf'):
        V = np.asarray(V, bool)
        self.n = V.ndim
        self.V = V
        P = np.pad(V, 2, constant_values=False)
        self.P = P
        lo = np.argwhere(~P).astype(float) - 2.0          # lower corners of complement cells (incl. 2-cell ring)
        # drop complement cells that cannot be nearest (all neighbours also complement and not on the ring edge)
        self.lo = lo
        self.norm = norm
        self.Kvol = 2.0 ** self.n if norm == 'inf' else np.pi  # |K|; disc only for n = 2
        if norm == '2':
            assert self.n == 2

    def delta(self, X):
        X = np.atleast_2d(X)
        out = np.empty(len(X))
        B = max(1, int(2e7 // (len(self.lo) * self.n + 1)))
        for a in range(0, len(X), B):
            x = X[a:a + B, None, :]
            g = np.maximum(np.maximum(self.lo[None] - x, x - self.lo[None] - 1.0), 0.0)
            d = g.max(axis=2) if self.norm == 'inf' else np.sqrt((g ** 2).sum(axis=2))
            out[a:a + B] = d.min(axis=1)
        # U lies in the box [0, N]^n; outside it the distance to the complement is 0
        inbox = np.all((X > 0) & (X < np.array(self.V.shape, float)), axis=1)
        out[~inbox] = 0.0
        return out

    def knorm(self, Z):
        return np.abs(Z).max(axis=-1) if self.norm == 'inf' else np.sqrt((Z ** 2).sum(axis=-1))

    def sample_theta(self, m, rng):
        if self.norm == 'inf':
            X = 2 * rng.random((m, self.n)) - 1
            return X / np.abs(X).max(axis=1, keepdims=True)
        a = 2 * np.pi * rng.random(m)
        return np.stack([np.cos(a), np.sin(a)], axis=1)


def ray(S, y, lam=1.0, m=600, rng=None, grid=400, panels=6, nodes=10):
    """returns (mean over rays, s.e., min over rays) of the ray integral."""
    rng = np.random.default_rng(rng)
    n = S.n
    th = S.sample_theta(m, rng)
    D = S.delta(np.argwhere(S.V) + 0.5).max() + 1.0
    smax = D / lam + 1.0
    s = np.linspace(0, smax, grid + 1)
    vals = np.empty(m)
    xg, wg = np.polynomial.legendre.leggauss(nodes)
    for k in range(m):
        pts = y[None] + s[:, None] * th[k][None]
        g = S.delta(pts) - lam * s
        sgn = g >= 0
        # support intervals of {g >= 0} on the grid, refined at each transition by bisection
        edges = []
        cur = sgn[0]
        start = 0.0
        for i in range(1, len(s)):
            if sgn[i] != cur:
                a, b = s[i - 1], s[i]
                for _ in range(50):
                    mid = 0.5 * (a + b)
                    gm = S.delta(y + mid * th[k])[0] - lam * mid
                    if (gm >= 0) == cur:
                        a = mid
                    else:
                        b = mid
                t = 0.5 * (a + b)
                if cur:
                    edges.append((start, t))
                else:
                    start = t
                cur = sgn[i]
        if cur:
            edges.append((start, s[-1]))
        tot = 0.0
        for (a, b) in edges:
            if b <= a:
                continue
            for p in range(panels):
                pa = a + (b - a) * p / panels
                pb = a + (b - a) * (p + 1) / panels
                ss = 0.5 * (pb - pa) * xg + 0.5 * (pa + pb)
                dd = S.delta(y[None] + ss[:, None] * th[k][None])
                tot += 0.5 * (pb - pa) * np.sum(wg * n * lam ** n * ss ** (n - 1) / dd ** n)
        vals[k] = tot
    return vals.mean(), vals.std() / np.sqrt(m), vals.min()


def cart(S, y, lam=1.0, N=300000, rng=None):
    rng = np.random.default_rng(rng)
    n = S.n
    D = S.delta(np.argwhere(S.V) + 0.5).max() + 1.0
    R = D / lam
    C = y[None] + R * (2 * rng.random((N, n)) - 1)
    d = S.delta(C)
    ok = (d > 0) & (S.knorm(C - y[None]) <= d / lam)
    w = np.zeros(N)
    w[ok] = lam ** n / (d[ok] ** n * S.Kvol)
    w *= (2 * R) ** n
    return w.mean(), w.std() / np.sqrt(N)
