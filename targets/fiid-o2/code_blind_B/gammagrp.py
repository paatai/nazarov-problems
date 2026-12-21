"""Exact arithmetic in Gamma = Z^2 x|_rho Z (tricosm / hexacosm), as in the N196 sheet, item (5).

Elements are tuples (x, y, n) standing for ((x, y), n); (v,n)(w,m) = (v + rho^n w, n + m).
rho is given by its rows: tricosm rows (0,-1),(1,-1); hexacosm rows (1,-1),(1,0).
Evidence only; nothing here is a proof.
"""
from math import gcd
from functools import reduce

RHO = {"tri": ((0, -1), (1, -1)), "hex": ((1, -1), (1, 0))}
ORD = {"tri": 3, "hex": 6}


def mat_vec(M, v):
    return (M[0][0] * v[0] + M[0][1] * v[1], M[1][0] * v[0] + M[1][1] * v[1])


def mat_mul(A, B):
    return ((A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]),
            (A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]))


class Group:
    def __init__(self, name):
        self.name = name
        self.o = ORD[name]
        r = RHO[name]
        self.pows = [((1, 0), (0, 1))]
        for _ in range(self.o - 1):
            self.pows.append(mat_mul(r, self.pows[-1]))
        assert mat_mul(r, self.pows[-1]) == ((1, 0), (0, 1)), "order check"
        for k in range(1, self.o):
            assert self.pows[k] != ((1, 0), (0, 1))

    def rp(self, n, v):
        """rho^n v"""
        return mat_vec(self.pows[n % self.o], v)

    def mul(self, g, h):
        w = self.rp(g[2], (h[0], h[1]))
        return (g[0] + w[0], g[1] + w[1], g[2] + h[2])

    def inv(self, g):
        w = self.rp(-g[2], (g[0], g[1]))
        return (-w[0], -w[1], -g[2])

    def pw(self, g, k):
        r = (0, 0, 0)
        b = g if k >= 0 else self.inv(g)
        for _ in range(abs(k)):
            r = self.mul(r, b)
        return r

    def is_central(self, g):
        return g[0] == 0 and g[1] == 0 and g[2] % self.o == 0

    def commute(self, g, h):
        return self.mul(g, h) == self.mul(h, g)


def hnf_rank_index(vectors):
    """Lattice spanned by integer 2-vectors: returns (rank, index in Z^2 or None if rank < 2)."""
    vs = [tuple(v) for v in vectors if v != (0, 0)]
    if not vs:
        return 0, None
    # gcd-based reduction to a basis of the lattice (2D Hermite normal form)
    a = [list(v) for v in vs]
    # column-0 gcd elimination
    rows = a
    # Make first column: gcd of first coords
    piv = None
    while True:
        nz = [r for r in rows if r[0] != 0]
        if len(nz) <= 1:
            break
        nz.sort(key=lambda r: abs(r[0]))
        p = nz[0]
        for r in nz[1:]:
            q = r[0] // p[0]
            r[0] -= q * p[0]
            r[1] -= q * p[1]
    nz = [r for r in rows if r[0] != 0]
    rest = [r[1] for r in rows if r[0] == 0]
    g2 = reduce(gcd, [abs(x) for x in rest], 0)
    if nz:
        p = nz[0]
        if g2 == 0:
            return 1, None
        return 2, abs(p[0]) * g2
    else:
        if g2 == 0:
            return 0, None
        return 1, None


def subgroup_info(G, S):
    """For H = <S>: returns (d, rank, index_in_Z2_or_None, full_index_or_None) where h(H) = dZ."""
    hs = [s[2] for s in S]
    d = reduce(gcd, [abs(x) for x in hs], 0)
    if d == 0:
        # H inside Z^2
        r, ix = hnf_rank_index([(s[0], s[1]) for s in S])
        return 0, r, ix, None
    # element g0 with h(g0) = d via extended Euclid on the list
    coeffs = ext_coeffs(hs)
    g0 = (0, 0, 0)
    for s, c in zip(S, coeffs):
        g0 = G.mul(g0, G.pw(s, c))
    assert g0[2] == d
    taus = []
    for s in S:
        t = G.mul(s, G.pw(g0, -(s[2] // d)))
        assert t[2] == 0
        taus.append((t[0], t[1]))
    vecs = []
    for t in taus:
        for i in range(G.o):
            vecs.append(G.rp(d * i, t))
    r, ix = hnf_rank_index(vecs)
    full = None if ix is None else d * ix
    return d, r, ix, full


def ext_coeffs(hs):
    """integers c_i with sum c_i h_i = gcd(h_i) (gcd >= 0)."""
    g = 0
    cs = []
    for h in hs:
        # combine (g, cs) with h
        if g == 0 and h == 0:
            cs.append(0)
            continue
        x, y, gg = egcd(g, h)
        cs = [c * x for c in cs] + [y]
        g = gg
    if g < 0:
        cs = [-c for c in cs]
    return cs


def egcd(a, b):
    if b == 0:
        return (1 if a >= 0 else -1), 0, abs(a)
    x, y, g = egcd(b, a % b)
    return y, x - (a // b) * y, g


def generates(G, S):
    d, r, ix, full = subgroup_info(G, S)
    return full == 1


def sym(gens, G):
    out = []
    for g in gens:
        for x in (g, G.inv(g)):
            if x not in out:
                out.append(x)
    return out


if __name__ == "__main__":
    import random
    random.seed(1)
    for name in ("tri", "hex"):
        G = Group(name)
        # associativity and inverse on random elements
        for _ in range(2000):
            g = tuple(random.randint(-5, 5) for _ in range(3))
            h = tuple(random.randint(-5, 5) for _ in range(3))
            k = tuple(random.randint(-5, 5) for _ in range(3))
            assert G.mul(G.mul(g, h), k) == G.mul(g, G.mul(h, k))
            assert G.mul(g, G.inv(g)) == (0, 0, 0)
        # standard generators generate
        assert generates(G, [(0, 0, 1), (1, 0, 0)])
        assert not generates(G, [(0, 0, 3), (0, 0, 4)])
        print(name, "group checks ok; rho^k:", G.pows)
