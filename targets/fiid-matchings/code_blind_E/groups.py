"""Small finite groups Delta, their automorphisms, and Gamma = Z x|_phi Delta (blind reconstruction E).

Element (n, i) of Gamma stands for gamma^n * d_i with gamma d gamma^{-1} = phi(d).  Hence
(n, i)(m, j) = (n + m, phi^{-m}(d_i) d_j) and pi(n, i) = n.  Everything is exact (integer tables).
"""
import itertools
from functools import reduce


def perm_mul(p, q):  # (p*q)(x) = p(q(x))
    return tuple(p[x] for x in q)


def closure(gens):
    n = len(gens[0])
    e = tuple(range(n))
    elems, frontier = {e}, [e]
    while frontier:
        new = []
        for a in frontier:
            for g in gens:
                b = perm_mul(a, g)
                if b not in elems:
                    elems.add(b)
                    new.append(b)
        frontier = new
    return sorted(elems)


class FinGroup:
    def __init__(self, name, gens):
        self.name = name
        els = closure(gens)
        self.els = els
        idx = {g: k for k, g in enumerate(els)}
        self.n = len(els)
        self.e = idx[tuple(range(len(gens[0])))]
        self.mul = [[idx[perm_mul(a, b)] for b in els] for a in els]
        self.inv = [next(j for j in range(self.n) if self.mul[i][j] == self.e) for i in range(self.n)]
        self.gens = [idx[g] for g in gens]

    def order(self, i):
        k, x = 1, i
        while x != self.e:
            x, k = self.mul[x][i], k + 1
        return k

    def subgroup(self, gens):
        S = {self.e}
        frontier = [self.e]
        while frontier:
            new = []
            for a in frontier:
                for g in gens:
                    b = self.mul[a][g]
                    if b not in S:
                        S.add(b)
                        new.append(b)
            frontier = new
        return S

    def automorphisms(self):
        """All automorphisms, as index arrays, found from the images of a generating set."""
        gens = self.gens
        auts = []
        cands = [[j for j in range(self.n) if self.order(j) == self.order(g)] for g in gens]
        for imgs in itertools.product(*cands):
            f = {self.e: self.e}
            frontier = [self.e]
            ok = True
            while frontier and ok:
                new = []
                for a in frontier:
                    for g, h in zip(gens, imgs):
                        b = self.mul[a][g]
                        fb = self.mul[f[a]][h]
                        if b in f:
                            if f[b] != fb:
                                ok = False
                                break
                        else:
                            f[b] = fb
                            new.append(b)
                    if not ok:
                        break
                frontier = new
            if ok and len(set(f.values())) == self.n:
                auts.append(tuple(f[i] for i in range(self.n)))
        return auts


def cyc(n, k=None):
    k = n if k is None else k
    return tuple((i + 1) % n if i < n else i for i in range(k))


def make_groups():
    G = {}
    G['C2'] = FinGroup('C2', [(1, 0)])
    G['C3'] = FinGroup('C3', [(1, 2, 0)])
    G['C4'] = FinGroup('C4', [cyc(4)])
    G['V4'] = FinGroup('V4', [(1, 0, 3, 2), (2, 3, 0, 1)])
    G['C5'] = FinGroup('C5', [cyc(5)])
    G['C6'] = FinGroup('C6', [cyc(6)])
    G['S3'] = FinGroup('S3', [(1, 2, 0), (1, 0, 2)])
    G['C7'] = FinGroup('C7', [cyc(7)])
    G['C8'] = FinGroup('C8', [cyc(8)])
    G['C2xC4'] = FinGroup('C2xC4', [(1, 0, 2, 3, 4, 5), (0, 1, 3, 4, 5, 2)])
    G['C2^3'] = FinGroup('C2^3', [(1, 0, 2, 3, 4, 5), (0, 1, 3, 2, 4, 5), (0, 1, 2, 3, 5, 4)])
    G['D4'] = FinGroup('D4', [(1, 2, 3, 0), (0, 3, 2, 1)])
    # Q8 via left-regular action on {±1,±i,±j,±k} encoded 0..7: 0=1,1=-1,2=i,3=-i,4=j,5=-j,6=k,7=-k
    def qmul(a, b):
        sa, ua = (a % 2), a // 2
        sb, ub = (b % 2), b // 2
        table = {(0, 0): (0, 0), (0, 1): (0, 1), (0, 2): (0, 2), (0, 3): (0, 3),
                 (1, 0): (0, 1), (1, 1): (1, 0), (1, 2): (0, 3), (1, 3): (1, 2),
                 (2, 0): (0, 2), (2, 1): (1, 3), (2, 2): (1, 0), (2, 3): (0, 1),
                 (3, 0): (0, 3), (3, 1): (0, 2), (3, 2): (1, 1), (3, 3): (1, 0)}
        s, u = table[(ua, ub)]
        return 2 * u + ((s + sa + sb) % 2)
    G['Q8'] = FinGroup('Q8', [tuple(qmul(2, x) for x in range(8)), tuple(qmul(4, x) for x in range(8))])
    G['D5'] = FinGroup('D5', [cyc(5), (0, 4, 3, 2, 1)])
    G['C10'] = FinGroup('C10', [cyc(10)])
    G['A4'] = FinGroup('A4', [(1, 2, 0, 3), (0, 2, 3, 1)])
    G['D6'] = FinGroup('D6', [cyc(6), (0, 5, 4, 3, 2, 1)])
    G['C12'] = FinGroup('C12', [cyc(12)])
    G['C3xS3'] = FinGroup('C3xS3', [(1, 2, 0, 3, 4, 5), (0, 1, 2, 4, 5, 3), (0, 1, 2, 4, 3, 5)])
    G['Dic3'] = FinGroup('Dic3', [  # C3 x| C4 on 7 points: 3-cycle on {0,1,2}, 4-cycle on {3..6} inverting
        (1, 2, 0, 3, 4, 5, 6), (0, 2, 1, 4, 5, 6, 3)])
    G['C9'] = FinGroup('C9', [cyc(9)])
    G['C3xC3'] = FinGroup('C3xC3', [(1, 2, 0, 3, 4, 5), (0, 1, 2, 4, 5, 3)])
    G['S4'] = FinGroup('S4', [(1, 2, 3, 0), (1, 0, 2, 3)])
    G['C2xA4'] = FinGroup('C2xA4', [(1, 2, 0, 3, 4, 5), (0, 2, 3, 1, 4, 5), (0, 1, 2, 3, 5, 4)])
    return G


class ZExt:
    """Gamma = Z x|_phi Delta with phi an automorphism of Delta (index array)."""

    def __init__(self, D, phi):
        self.D = D
        self.phi = phi
        pw = [tuple(range(D.n))]
        while True:
            nxt = tuple(phi[x] for x in pw[-1])
            if nxt == pw[0]:
                break
            pw.append(nxt)
        self.r = len(pw)  # order of phi; (r, e) is central
        self.pw = pw

    def phipow(self, k, i):
        return self.pw[k % self.r][i]

    def mul(self, a, b):
        (n, i), (m, j) = a, b
        return (n + m, self.D.mul[self.phipow(-m, i)][j])

    def inv(self, a):
        n, i = a
        # (n,i)^{-1} = (-n, phi^{n}(i^{-1}))
        return (-n, self.phipow(n, self.D.inv[i]))

    def word_pow(self, a, k):
        res = (0, self.D.e)
        b = a if k >= 0 else self.inv(a)
        for _ in range(abs(k)):
            res = self.mul(res, b)
        return res

    def kernel_and_index(self, S):
        """Exact: returns (e, K) with pi(<S>) = eZ and K = <S> cap Delta (set of indices)."""
        vals = [s[0] for s in S]
        e = reduce(lambda x, y: __import__('math').gcd(x, y), vals, 0)
        D = self.D
        if e == 0:
            return 0, D.subgroup([s[1] for s in S])
        # h0 with pi(h0) = e via extended gcd over the generators
        coeffs = [0] * len(S)
        g = 0
        for k, v in enumerate(vals):
            if v == 0:
                continue
            if g == 0:
                g, coeffs[k] = v, 1
                continue
            # extended gcd of g and v
            a0, b0, x0, y0 = g, v, 1, 0
            x1, y1 = 0, 1
            while b0:
                q = a0 // b0
                a0, b0 = b0, a0 - q * b0
                x0, x1 = x1, x0 - q * x1
                y0, y1 = y1, y0 - q * y1
            coeffs = [c * x0 for c in coeffs]
            coeffs[k] += y0
            g = a0
        if g < 0:
            coeffs = [-c for c in coeffs]
            g = -g
        h0 = (0, D.e)
        for s, c in zip(S, coeffs):
            h0 = self.mul(h0, self.word_pow(s, c))
        assert h0[0] == e
        us = []
        for s in S:
            u = self.mul(s, self.word_pow(h0, -(s[0] // e)))
            assert u[0] == 0
            us.append(u)
        gens = set()
        hk = (0, D.e)
        while True:
            for u in us:
                c = self.mul(self.mul(hk, u), self.inv(hk))
                gens.add(c[1])
            hk = self.mul(hk, h0)
            # stop once conjugation by h0^k is the identity on Delta
            if all(self.mul(self.mul(hk, (0, g)), self.inv(hk)) == (0, g) for g in D.gens):
                break
        return e, D.subgroup(sorted(gens))

    def generates(self, S):
        e, K = self.kernel_and_index(S)
        return e == 1 and len(K) == self.D.n
