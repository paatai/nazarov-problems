"""Asynchronous l^p-energy minimization dynamics (Amir-Nazarov-Peres, arXiv:2508.19411, eq. (pdef)).

Step t >= 1: pick v uniformly in V, set f(v) := argmin_y sum_{w ~ v} |f(w) - y|^p.
tau_p(eps) := min{t >= 0 : max f_t - min f_t <= eps}  (every step counts, also no-op updates).

p-mean: exact mean for p == 2, neighbour value for deg 1, midpoint for deg 2 (exact for all p);
otherwise a bracketed Newton iteration on phi(y) = ||(y-b)_+||_{p-1} - ||(b-y)_+||_{p-1}
(same zero as psi'(y)), with bisection fallback, in coordinates normalised to [0,1] and
powers rescaled by max|y-b| (no under/overflow for large p). Tolerance 1e-14 of the range.
"""
import os
os.environ.setdefault("NUMBA_CACHE_DIR", "/tmp/numba_cache_lpcons")
import numpy as np
from numba import njit, prange

XTOL = 1e-14
# osc <= eps is tested as osc <= eps*(1+EPS_REL_TIE): 0/1 profiles produce exact ties osc == eps
# (e.g. the 1.5-mean of {1,0,0} is exactly 1/5), which double rounding would otherwise break randomly.
EPS_REL_TIE = 1e-10

# xoshiro256** with splitmix64 seeding (one independent stream per replicate).
_U = np.uint64


@njit(cache=True, inline="always")
def _rotl(x, k):
    return (x << _U(k)) | (x >> _U(64 - k))


@njit(cache=True)
def rng_seed(s, seed):
    z = _U(seed)
    for i in range(4):
        z = z + _U(0x9E3779B97F4A7C15)
        x = z
        x = (x ^ (x >> _U(30))) * _U(0xBF58476D1CE4E5B9)
        x = (x ^ (x >> _U(27))) * _U(0x94D049BB133111EB)
        s[i] = x ^ (x >> _U(31))


@njit(cache=True, inline="always")
def rng_next(s):
    result = _rotl(s[1] * _U(5), 7) * _U(9)
    t = s[1] << _U(17)
    s[2] ^= s[0]
    s[3] ^= s[1]
    s[1] ^= s[2]
    s[0] ^= s[3]
    s[2] ^= t
    s[3] = _rotl(s[3], 45)
    return result


@njit(cache=True, inline="always")
def rng_below(s, n):
    """uniform integer in [0, n) (53-bit resolution: bias <= n/2^53)."""
    u = np.float64(rng_next(s) >> _U(11)) * (1.0 / 9007199254740992.0)
    r = np.int64(u * n)
    return r if r < n else n - 1


@njit(cache=True, inline="always")
def _sums(b, w, k, y, e, mode):
    """scaled sums at y (b in [0,1]): S = sum w (|y-b|/m)^(p-1), T = sum w (|y-b|/m)^(p-2), split L/R."""
    m = y if y > 1.0 - y else 1.0 - y
    im = 1.0 / m
    SL = 0.0
    SR = 0.0
    TL = 0.0
    TR = 0.0
    hit = False
    for i in range(k):
        d = y - b[i]
        if d == 0.0:
            hit = True
            continue
        r = (d if d > 0.0 else -d) * im
        if mode == 1:
            t = r
        elif mode == 2:
            t = r * r
        elif mode == 3:
            t = r * r
            t = t * t
            t = t * t
        elif mode == 4:
            t = 1.0 / np.sqrt(r)
        elif mode == 5:
            t = np.sqrt(r)
        else:
            t = r ** e
        if d > 0.0:
            SL += w[i] * t * r
            TL += w[i] * t
        else:
            SR += w[i] * t * r
            TR += w[i] * t
    return m, SL, SR, TL, TR, hit


@njit(cache=True)
def wpmean(v, w, k, p, guess):
    """argmin_y sum_{i<k} w_i |v_i - y|^p  (w_i > 0).  NOTE: v[0:k] is overwritten (normalised)."""
    lo = v[0]
    hi = v[0]
    for i in range(1, k):
        if v[i] < lo:
            lo = v[i]
        if v[i] > hi:
            hi = v[i]
    if hi <= lo:
        return lo
    if p == 2.0:
        s = 0.0
        ws = 0.0
        for i in range(k):
            s += w[i] * v[i]
            ws += w[i]
        y = s / ws
        if y < lo:
            y = lo
        if y > hi:
            y = hi
        return y
    rng = hi - lo
    inv = 1.0 / rng
    s = 0.0
    ws = 0.0
    for i in range(k):
        v[i] = (v[i] - lo) * inv
        s += w[i] * v[i]
        ws += w[i]
    q = p - 1.0
    e = q - 1.0
    mode = 0
    if e == 1.0:
        mode = 1
    elif e == 2.0:
        mode = 2
    elif e == 8.0:
        mode = 3
    elif e == -0.5:
        mode = 4
    elif e == 0.5:
        mode = 5
    usephi = p > 4.0
    if guess > lo and guess < hi:
        y = (guess - lo) * inv
    else:
        y = s / ws
        if p > 3.0:
            y = 0.5 + (y - 0.5) / (p - 2.0)
    if y <= 0.0 or y >= 1.0:
        y = 0.5
    L = 0.0
    R = 1.0
    dx = 1.0
    dxold = 1.0
    lastbis = False
    for it in range(400):
        m, SL, SR, TL, TR, hit = _sums(v, w, k, y, e, mode)
        if SL > SR:
            R = y
        elif SL < SR:
            L = y
        else:
            break
        if R - L < XTOL:
            break
        dn = 2.0
        if not (hit and q < 1.0):
            if usephi:
                # Newton on phi = ||(y-b)_+||_{p-1} - ||(b-y)_+||_{p-1} (nearly linear for large p)
                den = TL * SL ** ((1.0 - q) / q) + TR * SR ** ((1.0 - q) / q)
                if den > 0.0 and np.isfinite(den):
                    dn = -m * (SL ** (1.0 / q) - SR ** (1.0 / q)) / den
            else:
                # Newton on psi'
                den = q * (TL + TR)
                if den > 0.0 and np.isfinite(den):
                    dn = -m * (SL - SR) / den
        if abs(dn) <= 1e-15:
            if q >= 1.0:
                y = y + dn
                break
            # p < 2: psi'' is unbounded near data points; confirm the root by a sign change
            if L == y:
                c = y + 4e-15
                if c >= R:
                    y = y + dn
                    break
                _, SLc, SRc, _, _, _ = _sums(v, w, k, c, e, mode)
                if SLc >= SRc:
                    y = y + dn
                    break
                L = c
            else:
                a = y - 4e-15
                if a <= L:
                    y = y + dn
                    break
                _, SLa, SRa, _, _, _ = _sums(v, w, k, a, e, mode)
                if SLa <= SRa:
                    y = y + dn
                    break
                R = a
            dxold = dx
            dx = 0.5 * (R - L)
            y = L + dx
            lastbis = True
            continue
        # safeguarded Newton: bisect if Newton leaves the bracket, or (unless the previous
        # step was a bisection) if it does not halve the step before last
        if y + dn <= L or y + dn >= R or (abs(dn) > 0.5 * abs(dxold) and not lastbis):
            dxold = dx
            dx = 0.5 * (R - L)
            y = L + dx
            lastbis = True
        else:
            dxold = dx
            dx = dn
            y = y + dn
            lastbis = False
    res = lo + rng * y
    if res < lo:
        res = lo
    if res > hi:
        res = hi
    return res


@njit(cache=True)
def pmean_buf(buf, ones, k, p, guess):
    if k == 1:
        return buf[0]
    if k == 2:
        return 0.5 * (buf[0] + buf[1])
    return wpmean(buf, ones, k, p, guess)


@njit(cache=True)
def run_once(indptr, indices, f0, p, eps, tmax, seed):
    """One run of the dynamics on a CSR graph; returns tau_p(eps) (or -1 if > tmax)."""
    st = np.empty(4, np.uint64)
    rng_seed(st, seed)
    eps = eps * (1.0 + EPS_REL_TIE)
    n = f0.size
    f = f0.copy()
    maxdeg = 1
    for v in range(n):
        d = indptr[v + 1] - indptr[v]
        if d > maxdeg:
            maxdeg = d
    buf = np.empty(maxdeg)
    ones = np.ones(maxdeg)
    imax = 0
    imin = 0
    for v in range(n):
        if f[v] > f[imax]:
            imax = v
        if f[v] < f[imin]:
            imin = v
    if f[imax] - f[imin] <= eps:
        return 0
    for t in range(1, tmax + 1):
        v = rng_below(st, n)
        a = indptr[v]
        k = indptr[v + 1] - a
        if k == 1:
            nv = f[indices[a]]
        elif k == 2:
            nv = 0.5 * (f[indices[a]] + f[indices[a + 1]])
        else:
            for j in range(k):
                buf[j] = f[indices[a + j]]
            nv = wpmean(buf, ones, k, p, f[v])
        f[v] = nv
        if v == imax or v == imin:
            imax = 0
            imin = 0
            for u in range(n):
                if f[u] > f[imax]:
                    imax = u
                if f[u] < f[imin]:
                    imin = u
        if f[imax] - f[imin] <= eps:
            return t
    return -1


@njit(parallel=True, cache=True)
def run_many(indptr, indices, f0, p, eps, tmax, seeds):
    R = seeds.size
    out = np.empty(R, np.int64)
    for r in prange(R):
        out[r] = run_once(indptr, indices, f0, p, eps, tmax, seeds[r])
    return out


@njit(cache=True)
def run_trajectory(indptr, indices, f0, p, tsteps, seed):
    """Final profile and brute-force oscillation after each step (for validation)."""
    st = np.empty(4, np.uint64)
    rng_seed(st, seed)
    n = f0.size
    f = f0.copy()
    maxdeg = 1
    for v in range(n):
        d = indptr[v + 1] - indptr[v]
        if d > maxdeg:
            maxdeg = d
    buf = np.empty(maxdeg)
    ones = np.ones(maxdeg)
    osc = np.empty(tsteps + 1)
    osc[0] = f.max() - f.min()
    for t in range(1, tsteps + 1):
        v = rng_below(st, n)
        a = indptr[v]
        k = indptr[v + 1] - a
        for j in range(k):
            buf[j] = f[indices[a + j]]
        f[v] = pmean_buf(buf, ones, k, p, f[v])
        osc[t] = f.max() - f.min()
    return f, osc


@njit(cache=True)
def run_snapshots(indptr, indices, f0, p, times, seed):
    """Profiles f_t at the sorted step counts `times` (same vertex sequence as run_once)."""
    st = np.empty(4, np.uint64)
    rng_seed(st, seed)
    n = f0.size
    f = f0.copy()
    maxdeg = 1
    for v in range(n):
        d = indptr[v + 1] - indptr[v]
        if d > maxdeg:
            maxdeg = d
    buf = np.empty(maxdeg)
    ones = np.ones(maxdeg)
    out = np.empty((times.size, n))
    j = 0
    while j < times.size and times[j] <= 0:
        out[j] = f
        j += 1
    t = 0
    while j < times.size:
        t += 1
        v = rng_below(st, n)
        a = indptr[v]
        k = indptr[v + 1] - a
        for i in range(k):
            buf[i] = f[indices[a + i]]
        f[v] = pmean_buf(buf, ones, k, p, f[v])
        while j < times.size and times[j] == t:
            out[j] = f
            j += 1
    return out


# ---------------------------------------------------------------------------------------------
# Star K_{1,n} (centre + n leaves) with grouped leaves: a leaf always copies the centre, so leaf
# values are among {initial values} U {past centre values}; leaves with equal history are
# exchangeable, so tracking group counts is an exact (in law) simulation.
# Initial profile: centre c0, leaves: values init_vals[j] with multiplicities init_cnt[j].
# ---------------------------------------------------------------------------------------------
@njit(cache=True)
def star_once(nleaves, c0, init_vals, init_cnt, p, eps, tmax, seed):
    st = np.empty(4, np.uint64)
    rng_seed(st, seed)
    eps = eps * (1.0 + EPS_REL_TIE)
    N = nleaves + 1
    cap = init_vals.size + 64
    gval = np.empty(cap)
    gcnt = np.zeros(cap, np.int64)
    G = 0
    for j in range(init_vals.size):
        if init_cnt[j] > 0:
            gval[G] = init_vals[j]
            gcnt[G] = init_cnt[j]
            G += 1
    c = c0
    gval[G] = c
    gcnt[G] = 0
    cur = G
    G += 1
    # oscillation
    mx = c
    mn = c
    for j in range(G):
        if gcnt[j] > 0:
            if gval[j] > mx:
                mx = gval[j]
            if gval[j] < mn:
                mn = gval[j]
    if mx - mn <= eps:
        return 0
    wbuf = np.empty(cap)
    vbuf = np.empty(cap)
    for t in range(1, tmax + 1):
        u = rng_below(st, N)
        if u == nleaves:
            # centre update: p-mean of leaf values (weighted by counts)
            kk = 0
            for j in range(G):
                if gcnt[j] > 0:
                    vbuf[kk] = gval[j]
                    wbuf[kk] = gcnt[j]
                    kk += 1
            c = wpmean(vbuf, wbuf, kk, p, c)
            # compact: drop empty groups, then append the new centre group
            H = 0
            for j in range(G):
                if gcnt[j] > 0:
                    gval[H] = gval[j]
                    gcnt[H] = gcnt[j]
                    H += 1
            G = H
            if G + 2 > gval.size:
                ng = np.empty(2 * gval.size)
                nc = np.zeros(2 * gval.size, np.int64)
                ng[:G] = gval[:G]
                nc[:G] = gcnt[:G]
                gval = ng
                gcnt = nc
                wbuf = np.empty(2 * wbuf.size)
                vbuf = np.empty(2 * vbuf.size)
            gval[G] = c
            gcnt[G] = 0
            cur = G
            G += 1
        else:
            # uniformly random leaf: its group is j with prob gcnt[j]/nleaves
            r = u  # u is uniform in [0, nleaves)
            j = 0
            acc = gcnt[0]
            while acc <= r:
                j += 1
                acc += gcnt[j]
            if j == cur:
                continue
            gcnt[j] -= 1
            gcnt[cur] += 1
            if gcnt[j] > 0:
                # only the centre-valued group gained; osc cannot increase; check below
                if mx - mn <= eps:
                    return t
                continue
        mx = c
        mn = c
        for j in range(G):
            if gcnt[j] > 0:
                if gval[j] > mx:
                    mx = gval[j]
                if gval[j] < mn:
                    mn = gval[j]
        if mx - mn <= eps:
            return t
    return -1


@njit(parallel=True, cache=True)
def star_many(nleaves, c0, init_vals, init_cnt, p, eps, tmax, seeds):
    R = seeds.size
    out = np.empty(R, np.int64)
    for r in prange(R):
        out[r] = star_once(nleaves, c0, init_vals, init_cnt, p, eps, tmax, seeds[r])
    return out


# ---------------------------------------------------------------------------------------------
# Graph constructors: return (indptr, indices) CSR int64 arrays; vertices 0..n-1.
# ---------------------------------------------------------------------------------------------
def csr_from_edges(n, edges):
    edges = np.asarray(edges, dtype=np.int64).reshape(-1, 2)
    assert np.all(edges[:, 0] != edges[:, 1]), "self loop"
    a = np.concatenate([edges[:, 0], edges[:, 1]])
    b = np.concatenate([edges[:, 1], edges[:, 0]])
    key = np.unique(a * n + b)
    a = key // n
    b = key % n
    deg = np.bincount(a, minlength=n)
    assert np.all(deg > 0), "isolated vertex"
    indptr = np.zeros(n + 1, np.int64)
    indptr[1:] = np.cumsum(deg)
    return indptr, b.astype(np.int64)


def is_connected(indptr, indices):
    n = indptr.size - 1
    seen = np.zeros(n, bool)
    seen[0] = True
    stack = [0]
    while stack:
        v = stack.pop()
        for w in indices[indptr[v]:indptr[v + 1]]:
            if not seen[w]:
                seen[w] = True
                stack.append(int(w))
    return bool(seen.all())


def star(nl):
    return nl + 1, [(0, i) for i in range(1, nl + 1)]


def path(n):
    return n, [(i, i + 1) for i in range(n - 1)]


def cycle(n):
    return n, [(i, (i + 1) % n) for i in range(n)]


def double_star(a, b):
    e = [(0, 1)] + [(0, 2 + i) for i in range(a)] + [(1, 2 + a + i) for i in range(b)]
    return 2 + a + b, e


def broom(L, M):
    """path 0..L-1, vertex L-1 is the hub of M extra leaves."""
    e = [(i, i + 1) for i in range(L - 1)] + [(L - 1, L + j) for j in range(M)]
    return L + M, e


def complete_bipartite(a, b):
    return a + b, [(i, a + j) for i in range(a) for j in range(b)]


def complete(n):
    return n, [(i, j) for i in range(n) for j in range(i + 1, n)]


def branching_tree(br):
    """rooted tree: root 0 has br[0] children, each of those has br[1] children, ...
    Returns n, edges, levels (list of vertex-index arrays per depth)."""
    edges = []
    levels = [np.array([0])]
    nxt = 1
    for b in br:
        cur = []
        for v in levels[-1]:
            for _ in range(b):
                edges.append((int(v), nxt))
                cur.append(nxt)
                nxt += 1
        levels.append(np.array(cur, dtype=np.int64))
    return nxt, edges, levels


def lollipop(m, L):
    """clique on 0..m-1, path m..m+L-1 attached to vertex m-1."""
    e = [(i, j) for i in range(m) for j in range(i + 1, m)]
    e += [(m - 1, m)] + [(m + i, m + i + 1) for i in range(L - 1)]
    return m + L, e


def spider(legs, L):
    e = []
    for g in range(legs):
        base = 1 + g * L
        e.append((0, base))
        e += [(base + i, base + i + 1) for i in range(L - 1)]
    return 1 + legs * L, e


def dumbbell(m, L):
    """two cliques K_m joined by a path with L internal vertices (L = 0: single edge)."""
    e = [(i, j) for i in range(m) for j in range(i + 1, m)]
    e += [(m + i, m + j) for i in range(m) for j in range(i + 1, m)]
    chain = [m - 1] + [2 * m + i for i in range(L)] + [m]
    e += [(chain[i], chain[i + 1]) for i in range(len(chain) - 1)]
    return 2 * m + L, e


def erdos_renyi_giant(n, c, rng):
    """G(n, c/n), largest component, relabelled."""
    m = rng.binomial(n * (n - 1) // 2, c / n)
    a = rng.integers(0, n, size=int(1.3 * m) + 10)
    b = rng.integers(0, n, size=a.size)
    ok = a != b
    a, b = np.minimum(a[ok], b[ok]), np.maximum(a[ok], b[ok])
    key = np.unique(a * n + b)[:m]
    edges = np.stack([key // n, key % n], 1)
    # components via union-find
    par = np.arange(n)

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x
    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru != rv:
            par[ru] = rv
    roots = np.array([find(x) for x in range(n)])
    big = np.bincount(roots).argmax()
    keep = np.where(roots == big)[0]
    relab = -np.ones(n, np.int64)
    relab[keep] = np.arange(keep.size)
    sel = (relab[edges[:, 0]] >= 0) & (relab[edges[:, 1]] >= 0)
    e2 = np.stack([relab[edges[sel, 0]], relab[edges[sel, 1]]], 1)
    return keep.size, e2


def barabasi_albert(n, m, rng):
    edges = []
    targets = list(range(m))
    repeated = []
    for v in range(m, n):
        for t in set(targets):
            edges.append((v, t))
        repeated.extend(targets)
        repeated.extend([v] * m)
        targets = []
        while len(set(targets)) < m:
            targets.append(repeated[rng.integers(0, len(repeated))])
        targets = list(set(targets))[:m]
    return n, edges


def random_regular(n, d, rng, tries=200):
    for _ in range(tries):
        stubs = np.repeat(np.arange(n), d)
        rng.shuffle(stubs)
        e = stubs.reshape(-1, 2)
        if np.any(e[:, 0] == e[:, 1]):
            continue
        key = np.minimum(e[:, 0], e[:, 1]) * n + np.maximum(e[:, 0], e[:, 1])
        if np.unique(key).size != key.size:
            continue
        ip, ix = csr_from_edges(n, e)
        if is_connected(ip, ix):
            return n, e
    raise RuntimeError("random regular failed")


def graph(n, edges):
    ip, ix = csr_from_edges(n, edges)
    assert is_connected(ip, ix), "graph not connected"
    return ip, ix


# ---------------------------------------------------------------------------------------------
# statistics helpers
# ---------------------------------------------------------------------------------------------
def mc(ip, ix, f0, p, eps, R, seed0, tmax=2_000_000_000):
    seeds = np.arange(seed0, seed0 + R, dtype=np.int64)
    t = run_many(ip, ix, np.asarray(f0, float), float(p), float(eps), np.int64(tmax), seeds)
    if np.any(t < 0):
        raise RuntimeError("censored run")
    return t


def summary(t):
    t = np.asarray(t, float)
    return float(t.mean()), float(t.std(ddof=1) / np.sqrt(t.size))


def ratio_se(m2, s2, m1, s1):
    r = m2 / m1
    return r, r * np.sqrt((s2 / m2) ** 2 + (s1 / m1) ** 2)
