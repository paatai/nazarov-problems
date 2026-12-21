"""Exact arithmetic in Gamma = Z^2 x|_rho Z (tricosm: rho of order 3, hexacosm: rho of order 6).

Elements are tuples (x, y, n) meaning ((x, y), n); the law is (v, n)(w, m) = (v + rho^n w, n + m).
Written independently for hostile audit D (does not import code_D).
"""
from collections import deque

RHO = {'tri': ((0, -1), (1, -1)), 'hex': ((1, -1), (1, 0))}
ORDER = {'tri': 3, 'hex': 6}


def mmul(A, B):
    return ((A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]),
            (A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]))


def mvec(A, v):
    return (A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1])


I2 = ((1, 0), (0, 1))


class Group:
    def __init__(self, name):
        self.name = name
        self.o = ORDER[name]
        r = RHO[name]
        self.pw = [I2]
        for _ in range(self.o - 1):
            self.pw.append(mmul(r, self.pw[-1]))
        assert mmul(r, self.pw[-1]) == I2
        self.rho = r

    def rp(self, k):
        return self.pw[k % self.o]

    def mul(self, g, h):
        w = mvec(self.rp(g[2]), (h[0], h[1]))
        return (g[0] + w[0], g[1] + w[1], g[2] + h[2])

    def inv(self, g):
        w = mvec(self.rp(-g[2]), (g[0], g[1]))
        return (-w[0], -w[1], -g[2])

    def pow(self, g, k):
        r = (0, 0, 0)
        b = g if k >= 0 else self.inv(g)
        for _ in range(abs(k)):
            r = self.mul(r, b)
        return r

    def words(self, S, radius):
        """Word metric |g|_S for all g with |g|_S <= radius (BFS from the identity)."""
        dist = {(0, 0, 0): 0}
        q = deque([(0, 0, 0)])
        while q:
            g = q.popleft()
            if dist[g] == radius:
                continue
            for s in S:
                h = self.mul(g, s)
                if h not in dist:
                    dist[h] = dist[g] + 1
                    q.append(h)
        return dist


def sym(elems, G):
    out = []
    for e in elems:
        for f in (e, G.inv(e)):
            if f not in out:
                out.append(f)
    return out
