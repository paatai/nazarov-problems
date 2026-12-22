# Curated by Paata Ivanisvili
"""Exact polynomials for integer triples.  Z = X+e, X=(l-1)(l+d-1)/4, e=eta^2, dl=d/2.
a_j = Z + j(dl-j) + i eta (dl-2j);  E(u,v)/(|G_0|^2 eta c(H)) = r(u+v) prod_{j<u}|a_j|^2 Im prod_{u<=j<v} a_j / eta."""
from fractions import Fraction as Fr
from functools import lru_cache
import itertools


def padd(p, q, c=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + c * v
        if r[k] == 0: del r[k]
    return r


def pmul(p, q):
    r = {}
    for (a, b), v in p.items():
        for (c, d), w in q.items():
            k = (a + c, b + d); r[k] = r.get(k, 0) + v * w
    return {k: v for k, v in r.items() if v != 0}


class Fam:
    """fixed H (integer >=3) and dl=d/2 (Fraction): polynomials in (Z,e), exponents (i,j) of Z^i e^j"""
    def __init__(self, H, dl):
        self.H, self.dl = H, Fr(dl)
        # complex numbers: (re, im/eta), products use eta^2=e
        self.a = [({(1, 0): Fr(1), (0, 0): j * (self.dl - j)}, {(0, 0): self.dl - 2 * j}) for j in range(H)]
        for re, im in self.a:
            for q in (re, im):
                for k in [k for k in q if q[k] == 0]: del q[k]
        self.E1 = {(0, 1): Fr(1)}
        self.abs2 = [padd(pmul(re, re), pmul(self.E1, pmul(im, im))) for re, im in self.a]
        self.cache = {}

    def r(self, n):                        # c(n)/c(H)
        H, dl = self.H, self.dl
        if n < 2: return Fr(0)
        v = Fr(1)
        for k in range(n, H): v *= (dl - k) * (k - 1)      # c(k)/c(k+1) = (dl-k)(k-1)
        for k in range(H, n): v /= (dl - k) * (k - 1)
        return v

    def impart(self, u, v):
        re, im = {(0, 0): Fr(1)}, {}
        for j in range(u, v):
            A, B = self.a[j]
            re, im = padd(pmul(re, A), pmul(self.E1, pmul(im, B)), -1), padd(pmul(re, B), pmul(im, A))
        return im

    def E(self, u, v):
        if u == v: return {}
        if u > v: return {k: -c for k, c in self.E(v, u).items()}
        if (u, v) not in self.cache:
            p = self.impart(u, v)
            for j in range(u): p = pmul(p, self.abs2[j])
            self.cache[(u, v)] = {k: c * self.r(u + v) for k, c in p.items() if c * self.r(u + v) != 0}
        return self.cache[(u, v)]

    def N(self, u, v, w):
        return padd(padd(self.E(u, v), self.E(v, w)), self.E(w, u))

    def base(self):
        return self.E(0, self.H)

    def triples(self):
        H = self.H
        return [(u, v, H - u - v) for u in range(H) for v in range(u + 1, H) if H - u - v > v]


def ev(p, Z, e):
    return sum(c * Z**i * e**j for (i, j), c in p.items())
