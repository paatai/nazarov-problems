# Curated by Paata Ivanisvili
"""Exact combinatorial test of the jump table of Lemma 5 (blind reconstruction A).

A random smooth function is sampled on a grid and replaced by its piecewise-linear interpolation on the Freudenthal
triangulation of the box. For PL functions the numbers of components of {f >= t} and {f = t} that do not touch the boundary
of the box can be computed exactly (no discretization error):
  * {f >= t} retracts to the full subcomplex on the vertices with f >= t;
  * {f = t} meets every simplex in a convex set, so its components are the components of the graph of cut edges, two cut
    edges being adjacent if they lie in a common triangle.
The index of an interior PL critical vertex is read off from the homology of its lower link (Alexander duality gives the top
reduced Betti number from the upper link). Only simple critical vertices are used. For every one the program computes
Delta = N(just above) - N(just below) for both counts, and tabulates it by index.
"""
import itertools
import sys
from collections import Counter, defaultdict

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components


def offsets(d):
    return [np.array(s) for s in itertools.product((0, 1), repeat=d) if any(s)]


def comparable(a, b):
    diff = b - a
    if not diff.any():
        return False
    return bool(np.all((diff == 0) | (diff == 1)) or np.all((diff == 0) | (diff == -1)))


class Link:
    """Link of an interior vertex of the Freudenthal triangulation (a flag complex)."""

    def __init__(self, d):
        pos = offsets(d)
        self.nb = pos + [-p for p in pos]
        n = len(self.nb)
        self.adj = [[comparable(self.nb[i], self.nb[j]) for j in range(n)] for i in range(n)]
        self.simplices = [(i,) for i in range(n)]
        layer = [(i,) for i in range(n)]
        while layer:
            nxt = []
            for s in layer:
                for j in range(s[-1] + 1, n):
                    if all(self.adj[i][j] for i in s):
                        nxt.append(s + (j,))
            self.simplices += nxt
            layer = nxt
        self.masks = np.array([sum(1 << i for i in s) for s in self.simplices], dtype=object)
        self.signs = np.array([(-1) ** (len(s) - 1) for s in self.simplices])
        self.full = (1 << n) - 1
        self.cache = {}

    def comps(self, mask):
        todo = mask
        count = 0
        n = len(self.nb)
        while todo:
            count += 1
            i = (todo & -todo).bit_length() - 1
            stack = [i]
            todo &= ~(1 << i)
            while stack:
                a = stack.pop()
                for j in range(n):
                    if (todo >> j) & 1 and self.adj[a][j]:
                        todo &= ~(1 << j)
                        stack.append(j)
        return count

    def index(self, low, d):
        """index (number of descending directions), 'reg' or 'multi'."""
        if low in self.cache:
            return self.cache[low]
        up = self.full & ~low
        if low == 0:
            r = 0
        elif up == 0:
            r = d
        else:
            b0 = self.comps(low) - 1            # reduced
            btop = self.comps(up) - 1           # reduced b_{d-2}(low) by Alexander duality in S^{d-1}
            chi = sum(int(s) for m, s in zip(self.masks, self.signs) if (int(m) & ~low) == 0)
            if d == 2:                          # b0 and btop coincide
                red = {1: b0}
                assert b0 == btop
            elif d == 3:
                assert chi - 1 == b0 - btop
                red = {1: b0, 2: btop}
            else:                               # d = 4: chi - 1 = b0 - b1 + b2
                b1 = b0 + btop - (chi - 1)
                red = {1: b0, 2: b1, 3: btop}
            tot = sum(red.values())
            r = 'reg' if tot == 0 else ([k for k, v in red.items() if v == 1][0] if tot == 1 else 'multi')
        self.cache[low] = r
        return r


class Grid:
    def __init__(self, n, d):
        self.n, self.d = n, d
        shape = (n,) * d
        idx = np.arange(n ** d).reshape(shape)
        self.idx = idx
        coords = np.array(np.unravel_index(np.arange(n ** d), shape)).T
        self.coords = coords
        self.bd = np.any((coords == 0) | (coords == n - 1), axis=1)
        strides = np.array([n ** (d - 1 - i) for i in range(d)])
        self.strides = strides
        eid = {}
        E = []
        # edges: v, v + e_S ; triangles: v, v + e_S, v + e_T with S strictly inside T
        offs = offsets(d)
        self.edge_index = {}
        for o in offs:
            ok = np.all(coords + o < n, axis=1)
            v = np.nonzero(ok)[0]
            w = v + int(o @ strides)
            table = -np.ones(n ** d, dtype=np.int64)
            table[v] = np.arange(len(v)) + len(E and np.concatenate([e[0] for e in E]) if E else [])
            E.append((v, w))
            self.edge_index[tuple(o)] = table
        self.ea = np.concatenate([e[0] for e in E])
        self.eb = np.concatenate([e[1] for e in E])
        # an edge lies in the boundary of the box iff both end points lie in a common facet of the box
        ca, cb = coords[self.ea], coords[self.eb]
        self.ebd = np.any(((ca == 0) & (cb == 0)) | ((ca == n - 1) & (cb == n - 1)), axis=1)
        T = []
        for s in offs:
            for t in offs:
                if np.all(s <= t) and np.any(s < t):
                    ok = np.all(coords + t < n, axis=1)
                    v = np.nonzero(ok)[0]
                    e1 = self.edge_index[tuple(s)][v]
                    e2 = self.edge_index[tuple(t)][v]
                    e3 = self.edge_index[tuple(t - s)][v + int(s @ strides)]
                    T.append(np.stack([e1, e2, e3]))
        self.tri = np.concatenate(T, axis=1)

    def count_es(self, above):
        keep = above[self.ea] & above[self.eb]
        N = self.n ** self.d
        g = coo_matrix((np.ones(keep.sum()), (self.ea[keep], self.eb[keep])), shape=(N, N))
        _, lab = connected_components(g, directed=False)
        labs = np.unique(lab[above])
        touching = np.unique(lab[above & self.bd])
        return len(labs) - len(touching)

    def count_ls(self, above):
        cut = above[self.ea] != above[self.eb]
        M = len(cut)
        t = self.tri
        c = cut[t]
        rows, cols = [], []
        for i, j in ((0, 1), (0, 2), (1, 2)):
            k = c[i] & c[j]
            rows.append(t[i][k])
            cols.append(t[j][k])
        r, co = np.concatenate(rows), np.concatenate(cols)
        g = coo_matrix((np.ones(len(r)), (r, co)), shape=(M, M))
        _, lab = connected_components(g, directed=False)
        labs = np.unique(lab[cut])
        touching = np.unique(lab[cut & self.ebd])
        return len(labs) - len(touching)


def random_function(grid, rng, waves, wavelength):
    x = grid.coords.astype(float)
    f = np.zeros(len(x))
    for _ in range(waves):
        om = rng.normal(size=grid.d) * (2 * np.pi / wavelength)
        f += rng.normal() * np.cos(x @ om + rng.uniform(0, 2 * np.pi))
    return f + 1e-9 * rng.normal(size=len(x))


def run(d, n, wavelength, samples, seed):
    rng = np.random.default_rng(seed)
    grid, link = Grid(n, d), Link(d)
    nbo = [int(o @ grid.strides) for o in link.nb]
    tab_es, tab_ls = defaultdict(Counter), defaultdict(Counter)
    interior = np.nonzero(~grid.bd)[0]
    multi = 0
    for _ in range(samples):
        f = random_function(grid, rng, 30, wavelength)
        for v in interior:
            low = 0
            for i, o in enumerate(nbo):
                if f[v + o] < f[v]:
                    low |= 1 << i
            k = link.index(low, d)
            if k == 'reg':
                continue
            if k == 'multi':
                multi += 1
                continue
            up = f > f[v]                 # level just above f(v): v is not in {f >= t}
            dn = f >= f[v]                # level just below f(v): v is in {f >= t}
            tab_es[k][grid.count_es(up) - grid.count_es(dn)] += 1
            tab_ls[k][grid.count_ls(up) - grid.count_ls(dn)] += 1
    print(f"d={d}, grid {n}^{d}, wavelength {wavelength}, samples {samples}, skipped multiple saddles: {multi}")
    for k in range(d, -1, -1):
        print(f"  index {k}:  ES {dict(sorted(tab_es[k].items()))}   LS {dict(sorted(tab_ls[k].items()))}")
    allowed_es = {d: {-1}, d - 1: {0, 1}}
    allowed_ls = {d: {-1}, 0: {1}}
    if d == 2:
        allowed_ls[1] = {-1, 0, 1}
    else:
        allowed_ls[d - 1] = {0, 1}
        allowed_ls[1] = {-1, 0}
    bad = 0
    for k in range(d + 1):
        bad += sum(c for j, c in tab_es[k].items() if j not in allowed_es.get(k, {0}))
        bad += sum(c for j, c in tab_ls[k].items() if j not in allowed_ls.get(k, {0}))
    print(f"  violations of the table of Lemma 5: {bad}")
    sys.stdout.flush()


def run_boundary(d, n, wavelength, samples, seed):
    """Jumps of the counts when the level passes the value at a vertex on the boundary of the box (Lemma 5 (B))."""
    rng = np.random.default_rng(seed)
    grid = Grid(n, d)
    es, ls = Counter(), Counter()
    for _ in range(samples):
        f = random_function(grid, rng, 30, wavelength)
        for v in np.nonzero(grid.bd)[0]:
            up, dn = f > f[v], f >= f[v]
            es[grid.count_es(up) - grid.count_es(dn)] += 1
            ls[grid.count_ls(up) - grid.count_ls(dn)] += 1
    print(f"boundary vertices, d={d}, grid {n}^{d}, samples {samples}:  ES {dict(sorted(es.items()))}   LS {dict(sorted(ls.items()))}")
    sys.stdout.flush()


if __name__ == "__main__":
    run(2, 40, 14.0, 12, 1)
    run(3, 16, 9.0, 8, 2)
    run(4, 8, 6.5, 2, 3)
    run_boundary(2, 40, 14.0, 12, 4)
    run_boundary(3, 14, 9.0, 3, 5)
