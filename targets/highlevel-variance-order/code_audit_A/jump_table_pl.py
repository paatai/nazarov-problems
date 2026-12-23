"""Hostile audit A: exact combinatorial test of the jump table (Lemma 2.4).

Random trigonometric polynomials are sampled on a grid of the box D and extended linearly over the
Freudenthal triangulation (d = 2, 3).  For the piecewise linear (PL) function everything below is exact:
  - ES components of {f >= t}: components of the graph spanned by the vertices with f >= t;
    a component meets the boundary of D iff it contains a boundary vertex.
  - LS components of {f = t} (t not a vertex value): components of the graph whose nodes are the edges cut
    by the level, two cut edges being adjacent if they lie in a common triangle; a component meets the
    boundary iff it contains a cut edge lying in a facet of D.
  - an interior vertex v is a simple critical point of index k iff its lower link is homotopy equivalent to
    S^{k-1}: k = d (maximum), k = 0 (minimum), saddles by the numbers of components of lower/upper link.
J = N(just below f(v)) - N(just above f(v)), components touching the boundary of D not counted.

Run: OMP_NUM_THREADS=1 nice -n 10 python3 -B jump_table_pl.py
"""

import itertools
import math
import sys
import time
from collections import Counter

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components


class Mesh:
    def __init__(self, d, n):
        self.d, self.n = d, n
        self.shape = (n,) * d
        self.N = n**d
        coords = np.stack(np.meshgrid(*[np.arange(n)] * d, indexing="ij"), axis=-1).reshape(-1, d)
        self.coords = coords
        self.strides = np.array([n ** (d - 1 - i) for i in range(d)])
        self.bd = np.any((coords == 0) | (coords == n - 1), axis=1)
        dirs = [np.array(v) for v in itertools.product((0, 1), repeat=d) if any(v)]
        self.dirs = dirs
        # edges v -> v + e for the 2^d - 1 Freudenthal directions
        E, Ebd = [], []
        self.eid = {}
        off = 0
        for j, e in enumerate(dirs):
            ok = np.all(coords + e <= n - 1, axis=1)
            a = np.nonzero(ok)[0]
            b = a + int(e @ self.strides)
            idx = -np.ones(self.N, dtype=np.int64)
            idx[a] = off + np.arange(a.size)
            self.eid[j] = idx
            E.append(np.stack([a, b], axis=1))
            ca, cb = coords[a], coords[b]
            Ebd.append(np.any(((ca == 0) & (cb == 0)) | ((ca == n - 1) & (cb == n - 1)), axis=1))
            off += a.size
        self.E = np.concatenate(E)
        self.Ebd = np.concatenate(Ebd)
        # triangles v, v + e, v + e' with e < e' (componentwise, e' - e in {0,1}^d)
        T = []
        index = {tuple(e): j for j, e in enumerate(dirs)}
        for e, f in itertools.permutations(dirs, 2):
            if np.all(f >= e) and np.any(f > e):
                g = f - e
                a = np.nonzero(np.all(coords + f <= n - 1, axis=1))[0]
                T.append(np.stack([self.eid[index[tuple(e)]][a],
                                   self.eid[index[tuple(f)]][a],
                                   self.eid[index[tuple(g)]][a + int(e @ self.strides)]], axis=1))
        self.T = np.concatenate(T)
        # link of an interior vertex: 2(2^d - 1) neighbours, adjacent iff they span an edge of the mesh
        nb = [e for e in dirs] + [-e for e in dirs]
        self.nb = np.array(nb)
        m = len(nb)
        self.linkadj = np.zeros((m, m), dtype=bool)
        dirset = {tuple(e) for e in dirs} | {tuple(-e) for e in dirs}
        for i in range(m):
            for j in range(m):
                if i != j and tuple(nb[i] - nb[j]) in dirset:
                    self.linkadj[i, j] = True

    def n_es(self, above):
        keep = above[self.E[:, 0]] & above[self.E[:, 1]]
        e = self.E[keep]
        _, lab = connected_components(coo_matrix((np.ones(len(e), bool), (e[:, 0], e[:, 1])),
                                                 shape=(self.N, self.N)), directed=False)
        all_l = np.unique(lab[above])
        bad = np.unique(lab[above & self.bd])
        return all_l.size - bad.size

    def n_ls(self, above):
        cut = above[self.E[:, 0]] != above[self.E[:, 1]]
        t = self.T
        c = cut[t]
        rows, cols = [], []
        for i, j in ((0, 1), (0, 2), (1, 2)):
            s = c[:, i] & c[:, j]
            rows.append(t[s, i])
            cols.append(t[s, j])
        rows, cols = np.concatenate(rows), np.concatenate(cols)
        M = len(self.E)
        _, lab = connected_components(coo_matrix((np.ones(rows.size, bool), (rows, cols)), shape=(M, M)),
                                      directed=False)
        all_l = np.unique(lab[cut])
        bad = np.unique(lab[cut & self.Ebd])
        return all_l.size - bad.size

    def ncomp(self, mask):
        idx = np.nonzero(mask)[0]
        if idx.size == 0:
            return 0
        seen, comps = set(), 0
        s = set(idx.tolist())
        while s:
            comps += 1
            st = [s.pop()]
            while st:
                x = st.pop()
                for y in np.nonzero(self.linkadj[x])[0]:
                    if y in s:
                        s.remove(y)
                        st.append(int(y))
        return comps

    def index(self, f, v):
        """Morse index (number of descending directions) of interior vertex v, None if regular, 'deg' if multiple."""
        w = v + self.nb @ self.strides
        up = f[w] > f[v]
        cu, cl = self.ncomp(up), self.ncomp(~up)
        d = self.d
        if cu == 0:
            return d
        if cl == 0:
            return 0
        if cu == 1 and cl == 1:
            return None
        if d == 2:
            return 1 if (cu, cl) == (2, 2) else "deg"
        if (cu, cl) == (1, 2):
            return 1
        if (cu, cl) == (2, 1):
            return 2
        return "deg"


def field(coords, h, rng, nwaves=300):
    d = coords.shape[1]
    om = rng.standard_normal((nwaves, d))
    ph = rng.uniform(0, 2 * math.pi, nwaves)
    x = coords * h
    out = np.zeros(len(x))
    for s in range(0, nwaves, 50):
        out += np.cos(x @ om[s:s + 50].T + ph[s:s + 50]).sum(axis=1)
    return out * math.sqrt(2.0 / nwaves)


def jump_test(d, n, h, samples, rng, tmax):
    mesh = Mesh(d, n)
    tab_es, tab_ls, bdj = Counter(), Counter(), Counter()
    deg = 0
    viol = 0
    t0 = time.time()
    done = 0
    for _ in range(samples):
        if time.time() - t0 > tmax:
            break
        f = field(mesh.coords, h, rng)
        interior = np.nonzero(~mesh.bd)[0]
        for v in interior:
            k = mesh.index(f, v)
            if k is None:
                continue
            if k == "deg":
                deg += 1
                continue
            lo, hi = f >= f[v], f > f[v]
            je = mesh.n_es(lo) - mesh.n_es(hi)
            jl = mesh.n_ls(lo) - mesh.n_ls(hi)
            tab_es[(k, je)] += 1
            tab_ls[(k, jl)] += 1
            if je < (k == d) - (k == d - 1) or jl < (k == d) - (k == d - 1) - (k == 0):
                viol += 1
        # boundary vertices: jumps of both counts (a random subset)
        bdv = np.nonzero(mesh.bd)[0]
        for v in rng.choice(bdv, size=min(60, bdv.size), replace=False):
            lo, hi = f >= f[v], f > f[v]
            bdj[("ES", mesh.n_es(lo) - mesh.n_es(hi))] += 1
            bdj[("LS", mesh.n_ls(lo) - mesh.n_ls(hi))] += 1
        done += 1
    print(f"d = {d}, grid {n}^{d}, spacing {h}, {done} samples, {time.time() - t0:.0f} s; "
          f"multiple (non-Morse) PL vertices skipped: {deg}; violations of J_ES >= 1(k=d)-1(k=d-1), "
          f"J_LS >= 1(k=d)-1(k=d-1)-1(k=0): {viol}")
    for name, tab in (("ES", tab_es), ("LS", tab_ls)):
        for k in range(d, -1, -1):
            row = {j: c for (kk, j), c in sorted(tab.items()) if kk == k}
            print(f"  {name} index k = {k}: jumps {row}")
    print("  boundary vertices (all, regular or critical):", dict(sorted(bdj.items())))
    sys.stdout.flush()


if __name__ == "__main__":
    rng = np.random.default_rng(20261221)
    jump_test(2, 40, 0.35, 200, rng, 120)
    jump_test(3, 16, 0.5, 200, rng, 420)
