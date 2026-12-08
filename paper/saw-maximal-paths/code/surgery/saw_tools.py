"""Brute-force tools for self-avoiding walks (SAW) with site weights.

All walks start at the origin of Z^d. Vertices are integer tuples. For vectorised weight
evaluation, the walks are also stored as flat indices into a cube [-L, L]^d with L = n + pad.
"""
import itertools
import numpy as np


def unit_vectors(d):
    vs = []
    for i in range(d):
        for s in (1, -1):
            v = [0] * d
            v[i] = s
            vs.append(tuple(v))
    return vs


def enumerate_saws(n, d=2):
    """Return a list of all n-step SAWs from the origin, each a tuple of vertices."""
    steps = unit_vectors(d)
    origin = tuple([0] * d)
    out = []
    path = [origin]
    seen = {origin}

    def rec():
        if len(path) == n + 1:
            out.append(tuple(path))
            return
        x = path[-1]
        for s in steps:
            y = tuple(a + b for a, b in zip(x, s))
            if y not in seen:
                seen.add(y)
                path.append(y)
                rec()
                path.pop()
                seen.discard(y)

    rec()
    return out


class Grid:
    """Flat indexing of the cube [-L, L]^d."""

    def __init__(self, L, d):
        self.L, self.d = L, d
        self.side = 2 * L + 1
        self.size = self.side ** d

    def idx(self, v):
        k = 0
        for c in v:
            k = k * self.side + (c + self.L)
        return k

    def vertex(self, k):
        cs = []
        for _ in range(self.d):
            cs.append(k % self.side - self.L)
            k //= self.side
        return tuple(reversed(cs))

    def all_vertices(self):
        return itertools.product(range(-self.L, self.L + 1), repeat=self.d)


class SAWSet:
    def __init__(self, n, d=2, pad=4):
        self.n, self.d = n, d
        self.walks = enumerate_saws(n, d)
        self.grid = Grid(n + pad, d)
        self.idx = np.array([[self.grid.idx(v) for v in w] for w in self.walks], dtype=np.int64)
        self.pos = {w: i for i, w in enumerate(self.walks)}

    def weights(self, omega_flat):
        return omega_flat[self.idx].sum(axis=1)

    def maximal(self, omega_flat, tol=1e-9):
        W = self.weights(omega_flat)
        M = W.max()
        return M, np.nonzero(W >= M - tol)[0], W


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def ystar(w, k):
    """Fourth corner pi_{k-1} + pi_{k+1} - pi_k."""
    return tuple(a + c - b for a, b, c in zip(w[k - 1], w[k], w[k + 1]))


def is_turn(w, k):
    n = len(w) - 1
    if not (0 < k < n):
        return False
    return sub(w[k + 1], w[k]) != sub(w[k], w[k - 1])


def free_turns(w):
    s = set(w)
    return [k for k in range(1, len(w) - 1) if is_turn(w, k) and ystar(w, k) not in s]


def switch(w, k):
    w = list(w)
    w[k] = ystar(tuple(w), k)
    return tuple(w)


def box(center, r):
    d = len(center)
    return [add(center, off) for off in itertools.product(range(-r, r + 1), repeat=d)]


def is_saw_from_origin(w, d):
    if w[0] != tuple([0] * d):
        return False
    if len(set(w)) != len(w):
        return False
    for a, b in zip(w, w[1:]):
        if sum(abs(x - y) for x, y in zip(a, b)) != 1:
            return False
    return True


def neutralise(omega_flat, grid, pi, k, B):
    """Neutralising surgery at the free turn y = pi[k] in the box B (list of vertices)."""
    om = omega_flat.copy()
    y = pi[k]
    ys = ystar(pi, k)
    piset = set(pi)
    for z in B:
        if z == y or z == ys:
            om[grid.idx(z)] = 0.0
        elif z in piset:
            om[grid.idx(z)] = 1.0
        else:
            om[grid.idx(z)] = 0.0
    return om
