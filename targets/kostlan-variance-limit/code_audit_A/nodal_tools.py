"""Shared tools for the hostile audit A numerics (evidence only).

Counting conventions
- 2D grids: same-sign nearest neighbours are joined; in a cell with a checkerboard
  sign pattern the diagonal is resolved by the sign of the bilinear interpolant at
  its saddle point (asymptotic decider). Polar caps of a latitude-longitude grid are
  fans of triangles around a pole node. This gives a consistent planar decomposition.
- 3D grids: (6,26) digital topology: positive clusters use face neighbours, negative
  clusters use all 26 neighbours.
"""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.special import gammaln


def _components(nnodes, rows, cols):
    rows = np.concatenate(rows) if rows else np.zeros(0, dtype=np.int64)
    cols = np.concatenate(cols) if cols else np.zeros(0, dtype=np.int64)
    g = coo_matrix((np.ones(rows.size, dtype=np.int8), (rows, cols)), shape=(nnodes, nnodes))
    return connected_components(g, directed=False)


def edges_2d(f, periodic_x=False, offset=0):
    """Edges of the sign-cluster graph of a 2D array f (rows = y, columns = x)."""
    ny, nx = f.shape
    s = f > 0
    idx = offset + np.arange(ny * nx, dtype=np.int64).reshape(ny, nx)
    rows, cols = [], []
    if periodic_x:
        idr, sr, fr = np.roll(idx, -1, axis=1), np.roll(s, -1, axis=1), np.roll(f, -1, axis=1)
        a, b, sa, sb = idx, idr, s, sr
    else:
        a, b, sa, sb = idx[:, :-1], idx[:, 1:], s[:, :-1], s[:, 1:]
    m = sa == sb
    rows.append(a[m]); cols.append(b[m])
    m = s[:-1, :] == s[1:, :]
    rows.append(idx[:-1, :][m]); cols.append(idx[1:, :][m])
    if periodic_x:
        f00, f01, f10, f11 = f[:-1, :], fr[:-1, :], f[1:, :], fr[1:, :]
        i00, i01, i10, i11 = idx[:-1, :], idr[:-1, :], idx[1:, :], idr[1:, :]
    else:
        f00, f01, f10, f11 = f[:-1, :-1], f[:-1, 1:], f[1:, :-1], f[1:, 1:]
        i00, i01, i10, i11 = idx[:-1, :-1], idx[:-1, 1:], idx[1:, :-1], idx[1:, 1:]
    s00, s01, s10, s11 = f00 > 0, f01 > 0, f10 > 0, f11 > 0
    checker = (s00 == s11) & (s01 == s10) & (s00 != s01)
    if checker.any():
        F00, F01, F10, F11 = f00[checker], f01[checker], f10[checker], f11[checker]
        saddle = (F00 * F11 - F01 * F10) / (F00 + F11 - F01 - F10)
        main = (saddle > 0) == (F00 > 0)
        rows.append(i00[checker][main]); cols.append(i11[checker][main])
        rows.append(i01[checker][~main]); cols.append(i10[checker][~main])
    return rows, cols


def count_inner_domains_box(f):
    """Number of sign clusters of the 2D array f that do not touch the array boundary.

    For a planar field with 0 a regular value this equals the number of nodal
    components contained in the box (bijection: a closed nodal curve <-> the nodal
    domain adjacent to it from inside)."""
    ny, nx = f.shape
    rows, cols = edges_2d(f, periodic_x=False)
    ncomp, lab = _components(ny * nx, rows, cols)
    lab = lab.reshape(ny, nx)
    bnd = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    return ncomp - bnd.size


def count_components_sphere_latlong(f, f_north, f_south):
    """Number of nodal components on S^2 from values on a lat-long grid
    (rows = theta, offset half a step from the poles; columns = phi, periodic)
    plus the two pole values. Returns (#domains - 1)."""
    nth, nph = f.shape
    rows, cols = edges_2d(f, periodic_x=True)
    npole_n, npole_s = nth * nph, nth * nph + 1
    first = np.arange(nph, dtype=np.int64)
    last = (nth - 1) * nph + np.arange(nph, dtype=np.int64)
    m = (f[0] > 0) == (f_north > 0)
    rows.append(np.full(m.sum(), npole_n, dtype=np.int64)); cols.append(first[m])
    m = (f[-1] > 0) == (f_south > 0)
    rows.append(np.full(m.sum(), npole_s, dtype=np.int64)); cols.append(last[m])
    ncomp, _ = _components(nth * nph + 2, rows, cols)
    return ncomp - 1


def logbinom(k, a):
    return gammaln(k + 1) - gammaln(a + 1) - gammaln(k - a + 1)


class KostlanS2:
    """Exact sampler of the Kostlan field of degree n on a lat-long grid of S^2.

    f(theta,phi) = sum_c sqrt(C(n,c)) cos^c(theta) sin^(n-c)(theta) S_c(phi),
    S_c(phi) = sum_a sqrt(C(n-c,a)) cos^a(phi) sin^(n-c-a)(phi) xi_{a,n-c-a,c},
    which is sum_alpha sqrt(n!/alpha!) xi_alpha u^alpha with covariance (u.v)^n."""

    def __init__(self, n, nth, nph):
        self.n, self.nth, self.nph = n, nth, nph
        th = (np.arange(nth) + 0.5) * np.pi / nth
        ph = (np.arange(nph) + 0.5) * 2 * np.pi / nph
        c = np.arange(n + 1)
        ct, st = np.cos(th), np.sin(th)
        logA = 0.5 * logbinom(n, c)[None, :] + c[None, :] * np.log(np.abs(ct))[:, None] \
            + (n - c)[None, :] * np.log(st)[:, None]
        self.A = np.where((c[None, :] % 2 == 1) & (ct[:, None] < 0), -1.0, 1.0) * np.exp(logA)
        cp, sp = np.cos(ph), np.sin(ph)
        lc, ls = np.log(np.abs(cp)), np.log(np.abs(sp))
        self.M = []
        for k in range(n + 1):
            a = np.arange(k + 1)
            logM = 0.5 * logbinom(k, a)[None, :] + a[None, :] * lc[:, None] + (k - a)[None, :] * ls[:, None]
            sgn = np.where((a[None, :] % 2 == 1) & (cp[:, None] < 0), -1.0, 1.0) \
                * np.where(((k - a)[None, :] % 2 == 1) & (sp[:, None] < 0), -1.0, 1.0)
            self.M.append(sgn * np.exp(logM))
        self.ncoef = (n + 1) * (n + 2) // 2

    def sample(self, rng, batch):
        """Returns (fields[batch,nth,nph], north[batch], south[batch])."""
        n = self.n
        S = np.empty((n + 1, self.nph, batch))
        north = np.empty(batch)
        south = np.empty(batch)
        for c in range(n + 1):
            k = n - c
            xi = rng.standard_normal((k + 1, batch))
            S[c] = self.M[k] @ xi
            if c == n:  # the monomial z^n: value at the poles (+1)^n and (-1)^n
                north[:] = xi[0]
                south[:] = xi[0] * (-1) ** n
        f = np.einsum('tc,cpb->btp', self.A, S, optimize=True)
        return f, north, south


class BFTorus:
    """Exact sampler of the periodised Bargmann-Fock field (K = exp(-|x|^2/2)) on a
    square torus of side L with grid step h, by circulant embedding."""

    def __init__(self, L, h):
        self.N = int(round(L / h))
        self.L = self.N * h
        x = np.arange(self.N) * h
        x = np.minimum(x, self.L - x)
        c = np.exp(-(x[:, None] ** 2 + x[None, :] ** 2) / 2)
        lam = np.fft.fft2(c).real
        self.min_lam = lam.min()
        self.sqrtlam = np.sqrt(np.clip(lam, 0, None))

    def sample(self, rng):
        w = rng.standard_normal((self.N, self.N))
        return np.fft.ifft2(self.sqrtlam * np.fft.fft2(w)).real
