"""Exact arithmetic in Gamma = Z^2 x|_rho Z (tricosm: rho of order 3; hexacosm: rho of order 6).

Written independently of constructor_A's code.  Elements are tuples (x, y, n) meaning ((x, y), n); the product is
(v, n)(w, m) = (v + rho^n w, n + m).  rho is given by its rows:
  tricosm  rho = [[0, -1], [1, -1]],  rho(x, y) = (-y, x - y);
  hexacosm rho = [[1, -1], [1, 0]],   rho(x, y) = (x - y, x).
Subgroups: <S> = L . <g0> with h(g0) = d = gcd h(S) and L = <S> cap Z^2 = span of rho^(d k) tau_s, tau_s = s g0^(-h(s)/d).
"""

from math import gcd

RHO = {'tri': ((0, -1), (1, -1)), 'hex': ((1, -1), (1, 0))}
ORDER = {'tri': 3, 'hex': 6}


def mat_mul(A, B):
    return ((A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]),
            (A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]))


def mat_vec(A, v):
    return (A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1])


class Gamma:
    def __init__(self, name):
        self.name = name
        self.o = ORDER[name]
        I = ((1, 0), (0, 1))
        self.pw = [I]
        for _ in range(self.o - 1):
            self.pw.append(mat_mul(RHO[name], self.pw[-1]))
        assert mat_mul(RHO[name], self.pw[-1]) == I
        for k in range(1, self.o):
            assert self.pw[k] != I

    def rho(self, n, v):
        return mat_vec(self.pw[n % self.o], v)

    def mul(self, g, k):
        u = self.rho(g[2], (k[0], k[1]))
        return (g[0] + u[0], g[1] + u[1], g[2] + k[2])

    def inv(self, g):
        u = self.rho(-g[2], (g[0], g[1]))
        return (-u[0], -u[1], -g[2])

    def pow(self, g, e):
        r, b = (0, 0, 0), g
        if e < 0:
            b, e = self.inv(g), -e
        while e:
            if e & 1:
                r = self.mul(r, b)
            b = self.mul(b, b)
            e >>= 1
        return r

    def is_central(self, g):
        return g[0] == 0 and g[1] == 0 and g[2] % self.o == 0

    def commute(self, g, k):
        return self.mul(g, k) == self.mul(k, g)

    def word(self, gens, idx):
        r = (0, 0, 0)
        for i in idx:
            r = self.mul(r, gens[i])
        return r

    # ---------- subgroups ----------
    def subgroup(self, gens):
        """Return (d, L, g0): h(<gens>) = dZ, L = <gens> cap Z^2 as a lattice in Hermite normal form (list of
        row vectors), g0 an element of <gens> with h(g0) = d (None if d = 0)."""
        gens = [g for g in gens if g != (0, 0, 0)]
        nz = [g for g in gens if g[2] != 0]
        if not nz:
            return 0, hnf([(g[0], g[1]) for g in gens]), None
        # Euclid on t-exponents with group elements
        work = list(nz)
        while len(work) > 1:
            work.sort(key=lambda g: abs(g[2]))
            x = work[0]
            new = [x]
            for y in work[1:]:
                qq = y[2] // x[2]
                z = self.mul(y, self.pow(x, -qq))
                if z[2] != 0:
                    new.append(z)
            if len(new) == len(work) and all(abs(new[i][2]) == abs(work[i][2]) for i in range(len(new))):
                break
            work = new
        g0 = work[0]
        if g0[2] < 0:
            g0 = self.inv(g0)
        d = g0[2]
        assert all(g[2] % d == 0 for g in gens)
        vecs = []
        for s in gens:
            tau = self.mul(s, self.pow(g0, -(s[2] // d)))
            assert tau[2] == 0
            v = (tau[0], tau[1])
            for k in range(self.o):
                vecs.append(self.rho(d * k, v))
        return d, hnf(vecs), g0

    def index(self, gens):
        """[Gamma : <gens>] (None if infinite)."""
        d, L, _ = self.subgroup(gens)
        if d == 0 or len(L) < 2:
            return None
        return d * abs(L[0][0] * L[1][1] - L[0][1] * L[1][0])

    def generates(self, gens):
        return self.index(gens) == 1

    def in_subgroup(self, g, gens):
        d, L, g0 = self.subgroup(gens)
        if d == 0:
            return g[2] == 0 and lattice_contains(L, (g[0], g[1]))
        if g[2] % d:
            return False
        tau = self.mul(g, self.pow(g0, -(g[2] // d)))
        return lattice_contains(L, (tau[0], tau[1]))


def hnf(vecs):
    """Row Hermite normal form of the lattice spanned by integer 2-vectors (list of 0, 1 or 2 rows)."""
    rows = [list(v) for v in vecs if v != (0, 0)]
    if not rows:
        return []
    # column 0
    a = [r for r in rows]
    piv = None
    while True:
        nzr = [r for r in a if r[0] != 0]
        if len(nzr) <= 1:
            piv = nzr[0] if nzr else None
            break
        nzr.sort(key=lambda r: abs(r[0]))
        p = nzr[0]
        for r in nzr[1:]:
            qq = r[0] // p[0]
            r[0] -= qq * p[0]
            r[1] -= qq * p[1]
    rest = [r for r in a if r is not piv and r[0] == 0]
    g1 = 0
    for r in rest:
        g1 = gcd(g1, r[1])
    out = []
    if piv is not None:
        if piv[0] < 0:
            piv = [-piv[0], -piv[1]]
        out.append(piv)
    if g1:
        if piv is not None:
            piv[1] %= g1
        out.append([0, g1])
    return [tuple(r) for r in out]


def lattice_contains(L, v):
    if not L:
        return v == (0, 0)
    if len(L) == 2:
        (a, b), (_, c) = L
        if v[0] % a:
            return False
        k = v[0] // a
        r = v[1] - k * b
        return r % c == 0
    (a, b) = L[0]
    if a == 0:
        return v[0] == 0 and (v[1] % b == 0 if b else v[1] == 0)
    if v[0] % a:
        return False
    k = v[0] // a
    return v[1] == k * b


def selftest():
    import random
    rnd = random.Random(1)
    for name in ('tri', 'hex'):
        G = Gamma(name)
        for _ in range(2000):
            g = tuple(rnd.randint(-5, 5) for _ in range(3))
            k = tuple(rnd.randint(-5, 5) for _ in range(3))
            l = tuple(rnd.randint(-5, 5) for _ in range(3))
            assert G.mul(G.mul(g, k), l) == G.mul(g, G.mul(k, l))
            assert G.mul(g, G.inv(g)) == (0, 0, 0)
            e = rnd.randint(-7, 7)
            p = (0, 0, 0)
            for _ in range(abs(e)):
                p = G.mul(p, g if e > 0 else G.inv(g))
            assert G.pow(g, e) == p
        # center: t^o
        t = (0, 0, 1)
        assert G.is_central(G.pow(t, G.o))
        for v in [(1, 0, 0), (0, 1, 0), (1, 1, 2)]:
            assert G.commute(G.pow(t, G.o), v)
        # generation and index sanity
        assert G.generates([t, G.inv(t), (1, 0, 0), (-1, 0, 0)])
        assert G.index([(0, 0, 2), (1, 0, 0)]) is not None
        assert not G.generates([(0, 0, 2), (1, 0, 0), (0, 1, 0)])
        # brute-force membership test against products of short words
        for _ in range(30):
            gens = [tuple(rnd.randint(-2, 2) for _ in range(2)) + (rnd.randint(-4, 4),) for _ in range(2)]
            gens = gens + [G.inv(g) for g in gens]
            seen = {(0, 0, 0)}
            frontier = [(0, 0, 0)]
            for _ in range(5):
                nf = []
                for x in frontier:
                    for s in gens:
                        y = G.mul(x, s)
                        if y not in seen:
                            seen.add(y)
                            nf.append(y)
                frontier = nf
            for y in list(seen)[:200]:
                assert G.in_subgroup(y, gens), (name, gens, y)
    print('gamma selftest ok')


if __name__ == '__main__':
    selftest()
