"""Asynchronous l^p-relaxation with boundary (evidence only; see constructor_A.md).

Graph on vertices 0..N-1 in CSR form, boundary mask `isb`, boundary data in f[B].
Step: pick v uniformly among the interior vertices, set f(v) := argmin_y sum_{w~v} |y - f(w)|^p.
The p-mean solver `wpmean` is the validated one from targets/lp-consensus/code_comp/lpdyn.py (copied
to lpdyn_base.py).
"""
import os
os.environ.setdefault("NUMBA_CACHE_DIR", "/tmp/numba_cache_lpbd")
import numpy as np
from numba import njit, prange
from lpdyn_base import wpmean, rng_seed, rng_below, csr_from_edges, is_connected


@njit(cache=True)
def pmean_at(ip, ix, f, v, p, buf, ones):
    a = ip[v]
    k = ip[v + 1] - a
    if k == 1:
        return f[ix[a]]
    if k == 2:
        return 0.5 * (f[ix[a]] + f[ix[a + 1]])
    for j in range(k):
        buf[j] = f[ix[a + j]]
    return wpmean(buf, ones, k, p, f[v])


@njit(cache=True)
def harmonic_ext(ip, ix, interior, f0, p, tol, maxsweeps):
    """p-harmonic extension by Gauss-Seidel sweeps (each sweep updates every interior vertex once)."""
    f = f0.copy()
    maxdeg = 1
    for v in range(f.size):
        d = ip[v + 1] - ip[v]
        if d > maxdeg:
            maxdeg = d
    buf = np.empty(maxdeg)
    ones = np.ones(maxdeg)
    for s in range(maxsweeps):
        ch = 0.0
        for v in interior:
            nv = pmean_at(ip, ix, f, v, p, buf, ones)
            c = abs(nv - f[v])
            if c > ch:
                ch = c
            f[v] = nv
        if ch < tol:
            return f, s + 1
    return f, -1


@njit(cache=True)
def hit_once(ip, ix, interior, f0, h, p, target, tmax, seed):
    """Process from a p-superharmonic f0 >= h; returns min{t: max_I (f_t - h) <= target} (or -1)."""
    st = np.empty(4, np.uint64)
    rng_seed(st, seed)
    n = interior.size
    f = f0.copy()
    maxdeg = 1
    for v in range(f.size):
        d = ip[v + 1] - ip[v]
        if d > maxdeg:
            maxdeg = d
    buf = np.empty(maxdeg)
    ones = np.ones(maxdeg)
    am = interior[0]
    for v in interior:
        if f[v] - h[v] > f[am] - h[am]:
            am = v
    if f[am] - h[am] <= target:
        return 0
    for t in range(1, tmax + 1):
        v = interior[rng_below(st, n)]
        f[v] = pmean_at(ip, ix, f, v, p, buf, ones)
        if v == am:
            for u in interior:
                if f[u] - h[u] > f[am] - h[am]:
                    am = u
            if f[am] - h[am] <= target:
                return t
    return -1


@njit(parallel=True, cache=True)
def hit_many(ip, ix, interior, f0, h, p, target, tmax, seeds):
    R = seeds.size
    out = np.empty(R, np.int64)
    for r in prange(R):
        out[r] = hit_once(ip, ix, interior, f0, h, p, target, tmax, seeds[r])
    return out


# ------------------------------------------------------------------------------------------------
# graphs with boundary: return (N, edges, boundary_vertices, boundary_values)
# ------------------------------------------------------------------------------------------------
def lollipop_bd(m, L, top=1.0):
    """clique 0..m-1; path m..m+L-1 hanging from m-1; b0 (value 0) at the path end, b1 (value top)
    attached to clique vertex 0.  Interior n = m + L."""
    e = [(i, j) for i in range(m) for j in range(i + 1, m)]
    e += [(m - 1, m)] + [(m + i, m + i + 1) for i in range(L - 1)]
    b0, b1 = m + L, m + L + 1
    e += [(m + L - 1, b0), (0, b1)]
    return m + L + 2, e, [b0, b1], [0.0, top]


def clique_one_edge(m):
    """K_m interior, one boundary vertex (value 0) attached to vertex 0 (constant data)."""
    e = [(i, j) for i in range(m) for j in range(i + 1, m)]
    e += [(0, m)]
    return m + 1, e, [m], [0.0]


def broom_bd(L, M, top=1.0):
    """path b0=0 - 0 - 1 - ... - L-1 (hub); hub has M interior leaves, each leaf also adjacent to b1=top."""
    e = [(i, i + 1) for i in range(L - 1)]
    b0 = L + M
    b1 = L + M + 1
    e += [(0, b0)]
    e += [(L - 1, L + j) for j in range(M)] + [(L + j, b1) for j in range(M)]
    return L + M + 2, e, [b0, b1], [0.0, top]


def dumbbell_bd(m, L, top=1.0):
    """cliques A = 0..m-1 and C = m..2m-1 joined by a path of L interior vertices (A's vertex m-1 to
    C's vertex m); b0 (value 0) attached to vertex 0 of A, b1 (value top) to vertex 2m-1 of C."""
    e = [(i, j) for i in range(m) for j in range(i + 1, m)]
    e += [(m + i, m + j) for i in range(m) for j in range(i + 1, m)]
    chain = [m - 1] + [2 * m + i for i in range(L)] + [m]
    e += [(chain[i], chain[i + 1]) for i in range(len(chain) - 1)]
    b0, b1 = 2 * m + L, 2 * m + L + 1
    e += [(0, b0), (2 * m - 1, b1)]
    return 2 * m + L + 2, e, [b0, b1], [0.0, top]


def tree_bd(depth, rng):
    """complete binary tree of given depth (interior); each leaf gets its own boundary child with
    a uniform random value in [0,1]."""
    edges = []
    n_int = 2 ** (depth + 1) - 1
    for v in range(1, n_int):
        edges.append(((v - 1) // 2, v))
    leaves = list(range(2 ** depth - 1, n_int))
    bnd, vals = [], []
    for j, lf in enumerate(leaves):
        b = n_int + j
        edges.append((lf, b))
        bnd.append(b)
        vals.append(float(rng.random()))
    return n_int + len(leaves), edges, bnd, vals


def setup(N, edges, bnd, vals, p, tol=1e-13, maxsweeps=50_000_000):
    ip, ix = csr_from_edges(N, edges)
    assert is_connected(ip, ix)
    isb = np.zeros(N, bool)
    isb[bnd] = True
    interior = np.where(~isb)[0].astype(np.int64)
    f0 = np.zeros(N)
    f0[bnd] = vals
    lo, hi = min(vals), max(vals)
    f0[interior] = 0.5 * (lo + hi)
    h, sw = harmonic_ext(ip, ix, interior, f0, float(p), tol, maxsweeps)
    if sw < 0:
        raise RuntimeError("harmonic extension did not converge")
    return ip, ix, interior, h


def green_trace(ip, ix, interior):
    """Tr of the Green function of SRW killed on B, and t_B = max_x E_x tau_B (p = 2 quantities)."""
    n = interior.size
    pos = -np.ones(ip.size - 1, np.int64)
    pos[interior] = np.arange(n)
    P = np.zeros((n, n))
    for a, v in enumerate(interior):
        d = ip[v + 1] - ip[v]
        for w in ix[ip[v]:ip[v + 1]]:
            if pos[w] >= 0:
                P[a, pos[w]] += 1.0 / d
    Gm = np.linalg.inv(np.eye(n) - P)
    return float(np.trace(Gm)), float(Gm.sum(1).max())
