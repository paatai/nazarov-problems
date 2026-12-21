"""Consequences of constructor_A's Corollary Z for the current N196 sheet (items (5)(d), (7)(c)); auditor's code.

For Gamma_n = Z^n x|_rho Z (rho of finite order, column vectors, (v,m)(w,k) = (v + rho^m w, m + k)) and a symmetric
set S, every symmetric subset T is examined: K = <T>, h(K) = dZ, M = K cap Z^n (Hermite normal form), sigma = rho^d on M.
If rank M = 2 and sigma has characteristic polynomial x^2 + x + 1 (tricosm) or x^2 - x + 1 (hexacosm), K is
isomorphic to the standard group (Z[zeta_3] has class number 1): (l,0) g0^j -> (P c(l), j), where g0 in K has
h(g0) = d, c(l) are the M-coordinates of l and P sigma P^-1 = rho_std.  The isomorphism is checked on products, and the
image of T is routed through case_split.py (Lemma 6.1, Corollaries B4/B5, O1, and the Borel results).
Cases:
 1. the hexacosm example of (5)(d), {(e1 t^3)^+-1, (e1 t^2)^+-1}, and the tricosm one, {(e1 t^3)^+-1, (t^4)^+-1}: every
    proper symmetric subset generates a cyclic group (so the credit for settling them needs no subset caveat);
 2. the two three-element O2 sets of constructor_D: through T, the hexacosm one is covered by (5)(b) (Theorem B'' in a
    tricosm subgroup), the tricosm one by (4)(b)/(5)(c) (FIID only) and by nothing Borel; the whole tricosm set is
    covered by constructor_A's Corollary K4 (Borel);
 3. the Phi_3 + Phi_6 example of sheet item (7)(c), {(t^5)^+-1, (e3 t^6)^+-1, (e1 t^8)^+-1} in Z^4 x| Z: its three
    two-element subsets generate one hexacosm and two tricosm groups, and constructor_A's results cover all three.

Usage: python3 subset_check.py
"""

from fractions import Fraction
from itertools import combinations, product
from math import gcd

from gamma import Gamma
import case_split as CS


def matmul(A, B):
    n, m, p = len(A), len(B), len(B[0])
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(m)) for j in range(p)) for i in range(n))


def matvec(A, v):
    return tuple(sum(A[i][k] * v[k] for k in range(len(v))) for i in range(len(A)))


def block(*blocks):
    n = sum(len(b) for b in blocks)
    out = [[0] * n for _ in range(n)]
    o = 0
    for b in blocks:
        for i in range(len(b)):
            for j in range(len(b)):
                out[o + i][o + j] = b[i][j]
        o += len(b)
    return tuple(tuple(r) for r in out)


class GammaN:
    def __init__(self, rho):
        self.n = len(rho)
        I = tuple(tuple(int(i == j) for j in range(self.n)) for i in range(self.n))
        self.pw = [I]
        while True:
            nx = matmul(rho, self.pw[-1])
            if nx == I:
                break
            self.pw.append(nx)
        self.o = len(self.pw)

    def rho(self, m, v):
        return matvec(self.pw[m % self.o], v)

    def mul(self, g, k):
        u = self.rho(g[1], k[0])
        return (tuple(a + b for a, b in zip(g[0], u)), g[1] + k[1])

    def inv(self, g):
        u = self.rho(-g[1], g[0])
        return (tuple(-a for a in u), -g[1])

    def pow(self, g, e):
        r = (tuple([0] * self.n), 0)
        b = g if e >= 0 else self.inv(g)
        for _ in range(abs(e)):
            r = self.mul(r, b)
        return r

    def subgroup(self, gens):
        nz = [g for g in gens if g[1] != 0]
        if not nz:
            return 0, hnf([g[0] for g in gens]), None
        work = list(nz)
        while len(work) > 1:
            work.sort(key=lambda g: abs(g[1]))
            x = work[0]
            new = [x]
            for y in work[1:]:
                z = self.mul(y, self.pow(x, -(y[1] // x[1])))
                if z[1] != 0:
                    new.append(z)
            work = new
        g0 = work[0] if work[0][1] > 0 else self.inv(work[0])
        d = g0[1]
        vecs = []
        for s in gens:
            tau = self.mul(s, self.pow(g0, -(s[1] // d)))
            assert tau[1] == 0
            for k in range(self.o):
                vecs.append(self.rho(d * k, tau[0]))
        return d, hnf(vecs), g0


def hnf(vecs):
    rows = [list(v) for v in vecs if any(v)]
    if not rows:
        return []
    n = len(rows[0])
    out = []
    col = 0
    while rows and col < n:
        nzr = [r for r in rows if r[col] != 0]
        if not nzr:
            col += 1
            continue
        while len(nzr) > 1:
            nzr.sort(key=lambda r: abs(r[col]))
            p = nzr[0]
            for r in nzr[1:]:
                qq = r[col] // p[col]
                for j in range(n):
                    r[j] -= qq * p[j]
            nzr = [r for r in nzr if r[col] != 0]
        p = nzr[0]
        if p[col] < 0:
            p[:] = [-x for x in p]
        out.append(tuple(p))
        rows = [r for r in rows if r is not p and any(r)]
        col += 1
    return out


def coords(B, v):
    """rational coordinates of v in the row basis B (rank 2), None if v is not in the Q-span."""
    # least squares free: solve with two independent coordinates
    n = len(v)
    for i, j in combinations(range(n), 2):
        det = B[0][i] * B[1][j] - B[0][j] * B[1][i]
        if det:
            a = Fraction(v[i] * B[1][j] - v[j] * B[1][i], det)
            b = Fraction(B[0][i] * v[j] - B[0][j] * v[i], det)
            if all(a * B[0][k] + b * B[1][k] == v[k] for k in range(n)):
                return a, b
            return None
    return None


def analyze(GN, T, std_groups):
    d, Mb, g0 = GN.subgroup(T)
    if d == 0 or len(Mb) != 2:
        return ('rank %d' % len(Mb)) + (' d=0' if d == 0 else ''), None
    sig = []
    for b in Mb:
        c = coords(Mb, GN.rho(d, b))
        assert c is not None and all(x.denominator == 1 for x in c)
        sig.append((int(c[0]), int(c[1])))
    # matrix of sigma acting on coordinate columns: sigma(b_i) = sum_j sig[i][j] b_j -> column action is transpose
    S2 = ((sig[0][0], sig[1][0]), (sig[0][1], sig[1][1]))
    tr = S2[0][0] + S2[1][1]
    det = S2[0][0] * S2[1][1] - S2[0][1] * S2[1][0]
    name = {(-1, 1): 'tri', (1, 1): 'hex'}.get((tr, det))
    if name is None:
        return 'sigma tr=%d det=%d' % (tr, det), None
    G = std_groups[name]
    R = G.pw[1]
    P = None
    for a, b, c, e in product(range(-3, 4), repeat=4):
        if a * e - b * c in (1, -1):
            Pm = ((a, b), (c, e))
            if matmul(Pm, S2) == matmul(R, Pm):
                P = Pm
                break
    assert P is not None

    def iso(x):
        j = x[1] // d
        l = GN.mul(x, GN.pow(g0, -j))
        assert l[1] == 0
        c = coords(Mb, l[0])
        assert c is not None and all(z.denominator == 1 for z in c)
        v = matvec(P, (int(c[0]), int(c[1])))
        return (v[0], v[1], j)

    # homomorphism check on words in T
    import random
    rnd = random.Random(5)
    for _ in range(200):
        x = T[rnd.randrange(len(T))]
        y = T[rnd.randrange(len(T))]
        for _ in range(rnd.randint(0, 3)):
            x = GN.mul(x, T[rnd.randrange(len(T))])
        assert iso(GN.mul(x, y)) == G.mul(iso(x), iso(y))
    Timg = sorted({iso(x) for x in T})
    return name, (G, Timg)


def sym(GN, gens):
    out = []
    for g in gens:
        for x in (g, GN.inv(g)):
            if x not in out:
                out.append(x)
    return out


def report(label, GN, gens, std):
    print('==', label)
    pairs = [[g, GN.inv(g)] for g in gens]
    bad = 0
    for r in range(1, len(pairs) + 1):
        for sub in combinations(range(len(pairs)), r):
            T = [x for i in sub for x in pairs[i]]
            name, data = analyze(GN, T, std)
            desc = 'subset %s: <T> ' % [gens[i] for i in sub]
            if data is None:
                print('  ' + desc + ('cyclic or abelian (%s)' % name))
                continue
            G, Timg = data
            gen = G.generates(Timg)
            cov = CS.classify(G, Timg)
            br = CS.borel_results(G, Timg)
            dcl = cov[3] and cov[4] and cov[5]
            route = CS.route_dclass(G, Timg)[:2] if dcl else None
            print('  ' + desc + '%s group; image of T %s generates it: %s; B/B\'\'/C\' = %s; Borel results: %s; '
                  'class (5)(d): %s %s' % (name, Timg, gen, cov[:3], br, dcl, route or ''))
            if not gen:
                bad += 1
    return bad


def main():
    tri, hexg = Gamma('tri'), Gamma('hex')
    std = {'tri': tri, 'hex': hexg}
    C3 = ((0, -1), (1, -1))
    C6 = ((0, -1), (1, 1))
    bad = 0
    # standard groups as GammaN with the sheet's rho (rows as in gamma.py)
    Gt = GammaN(((0, -1), (1, -1)))
    Gh = GammaN(((1, -1), (1, 0)))
    e1 = (1, 0)
    z = (0, 0)
    bad += report('hexacosm (5)(d) example {(e1t^3)^+-1, (e1t^2)^+-1}', Gh, [(e1, 3), (e1, 2)], std)
    bad += report('tricosm (5)(d) example {(e1t^3)^+-1, (t^4)^+-1}', Gt, [(e1, 3), (z, 4)], std)
    bad += report('tricosm O2 example {(t^3)^+-1, (t^4)^+-1, (e1t^4)^+-1}', Gt, [(z, 3), (z, 4), (e1, 4)], std)
    bad += report('hexacosm O2 example {(t^3)^+-1, (t^4)^+-1, (e1t^2)^+-1}', Gh, [(z, 3), (z, 4), (e1, 2)], std)
    G4 = GammaN(block(C3, C6))
    E1, E3 = (1, 0, 0, 0), (0, 0, 1, 0)
    Z4 = (0, 0, 0, 0)
    S = [(Z4, 5), (E3, 6), (E1, 8)]
    d, Mb, _ = G4.subgroup(sym(G4, S))
    print('== Phi3+Phi6: <S> has h-image %dZ and translation lattice of rank %d, index %s' % (
        d, len(Mb), abs(Mb[0][0] * Mb[1][1] * Mb[2][2] * Mb[3][3]) if len(Mb) == 4 else None))
    if not (d == 1 and len(Mb) == 4 and abs(Mb[0][0] * Mb[1][1] * Mb[2][2] * Mb[3][3]) == 1):
        bad += 1
    bad += report('Phi3+Phi6 example of (7)(c) {(t^5)^+-1, (e3t^6)^+-1, (e1t^8)^+-1}', G4, S, std)
    print('TOTAL bad =', bad)


if __name__ == '__main__':
    main()
