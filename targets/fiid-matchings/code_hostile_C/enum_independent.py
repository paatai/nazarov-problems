"""Independent re-implementation (hostile audit C) of the generating-set enumeration of constructor_C.md, Section 7.

Only the group models are taken over from the constructor (they define what the counts mean): the 17 groups are given by
coset representatives (M, v0) over the lattice Z^2 in lattice coordinates (hexagonal basis at 120 degrees for the
trigonal/hexagonal groups), re-entered here by hand in true (unscaled) coordinates; the window is
{(M, v0 + (a, b)) : a, b in [-R, R]} minus the identity, and a generating set is S = union of at most three inverse classes
{g, g^-1} meeting the window. Everything else is new code with different algorithms:
  * subgroups K = <U>: point group by matrix closure, a transversal by breadth-first search on the point group, the
    translation subgroup K n Z^2 from Schreier generators (Schreier's lemma), lattices in Hermite normal form;
  * existence of a homomorphism K -> Z/2 with prescribed values on U (bipartiteness, the C4 parity) is decided exactly by
    a consistent 2-colouring of the Cayley graph of the finite group K / 2(K n Z^2) (every such homomorphism kills squares
    of translations);
  * criteria: E (an element of S of finite even order, Lemma L0), BKS (bipartite + infinite + not Z x| odd, with
    "two-ended and not Z x| odd" decided by the existence of an involution), WEI (abelian, rank 2 or rank 1 with an
    involution), B31 (two order-3 rotations with different fixed points), BP3 (rank 2 and point group C_3), C4 (rank 2,
    r of order 3 in U, homomorphism with r -> 0 and U minus {r, r^-1} -> 1).
Run: python3 -B enum_independent.py R group [group ...]      (default: R = 1, p31m p3m1)
"""
import sys
sys.dont_write_bytecode = True
from fractions import Fraction as Fr
from itertools import combinations, product
from math import gcd, floor
from collections import Counter

I2 = ((1, 0), (0, 1))
R4 = ((0, -1), (1, 0))
MX = ((-1, 0), (0, 1))
MY = ((1, 0), (0, -1))
NEG = ((-1, 0), (0, -1))
SWAP = ((0, 1), (1, 0))
NSWAP = ((0, -1), (-1, 0))
R3 = ((0, -1), (1, -1))
R6 = ((1, -1), (1, 0))
h = Fr(1, 2)
Z0 = (Fr(0), Fr(0))


def mm(A, B):
    return tuple(tuple(A[i][0] * B[0][j] + A[i][1] * B[1][j] for j in range(2)) for i in range(2))


def mv(A, v):
    return (A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1])


def det(A):
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


def mul(g, k):
    return (mm(g[0], k[0]), (mv(g[0], k[1])[0] + g[1][0], mv(g[0], k[1])[1] + g[1][1]))


def inv(g):
    M, v = g
    d = det(M)
    Mi = ((M[1][1] * d, -M[0][1] * d), (-M[1][0] * d, M[0][0] * d))
    w = mv(Mi, v)
    return (Mi, (-w[0], -w[1]))


def closure(mats):
    S = {I2}
    todo = [I2]
    while todo:
        A = todo.pop()
        for B in mats:
            C = mm(A, B)
            if C not in S:
                S.add(C)
                todo.append(C)
    return S


def model(name):
    if name in ('p4', 'p4m', 'p4g', 'p3', 'p6', 'p6m'):
        gen = {'p4': [R4], 'p4m': [R4, MX], 'p4g': [R4, MX], 'p3': [R3], 'p6': [R6], 'p6m': [R6, SWAP]}[name]
        out = []
        for M in sorted(closure(gen)):
            v = (h, h) if (name == 'p4g' and det(M) == -1) else Z0
            out.append((M, v))
        return out
    if name in ('p3m1', 'p31m'):
        mirror = NSWAP if name == 'p3m1' else SWAP
        rots = [I2, R3, mm(R3, R3)]
        return [(M, Z0) for M in rots + [mm(r, mirror) for r in rots]]
    return {
        'p1': [(I2, Z0)], 'p2': [(I2, Z0), (NEG, Z0)], 'pm': [(I2, Z0), (MX, Z0)], 'pg': [(I2, Z0), (MX, (Fr(0), h))],
        'cm': [(I2, Z0), (SWAP, Z0)], 'pmm': [(I2, Z0), (NEG, Z0), (MX, Z0), (MY, Z0)],
        'pmg': [(I2, Z0), (NEG, Z0), (MX, (h, Fr(0))), (MY, (h, Fr(0)))],
        'pgg': [(I2, Z0), (NEG, Z0), (MX, (h, h)), (MY, (h, h))],
        'cmm': [(I2, Z0), (NEG, Z0), (SWAP, Z0), (NSWAP, Z0)],
    }[name]


GROUPS = ['p1', 'p2', 'pm', 'pg', 'cm', 'pmm', 'pmg', 'pgg', 'cmm', 'p4', 'p4m', 'p4g', 'p3', 'p3m1', 'p31m', 'p6', 'p6m']


def window(name, R):
    out = []
    for M, v0 in model(name):
        for a, b in product(range(-R, R + 1), repeat=2):
            g = (M, (v0[0] + a, v0[1] + b))
            if g != (I2, Z0):
                out.append(g)
    return out


def order(g):
    M, v = g
    P, k = M, 1
    while P != I2:
        P, k = mm(P, M), k + 1
    s = Z0
    Q = I2
    for _ in range(k):
        s = (s[0] + mv(Q, v)[0], s[1] + mv(Q, v)[1])
        Q = mm(Q, M)
    if k == 1:
        return 1 if v == Z0 else 0
    return k if s == Z0 else 0


def kind(g):
    M, v = g
    if M == I2:
        return 'trans'
    if det(M) == 1:
        return 'rot%d' % order(g)
    return 'refl' if order(g) == 2 else 'glide'


def centre(g):
    """fixed point of a rotation"""
    M, v = g
    a, b, c, d = 1 - M[0][0], -M[0][1], -M[1][0], 1 - M[1][1]
    D = a * d - b * c
    return (Fr(d * v[0] - b * v[1], 1) / D, Fr(-c * v[0] + a * v[1], 1) / D)


# ------------------------------------------------------------------ lattices

def hnf(vecs):
    """Hermite basis of the Z-span of integer vectors of Z^2: [] | [(a,b)] with a>0 or (0,d) d>0 | [(a,b),(0,d)]."""
    vecs = [(int(x), int(y)) for x, y in vecs if (x, y) != (0, 0)]
    for x, y in vecs:
        pass
    a, b = 0, 0      # running vector with first coordinate gcd
    ys = []          # vectors with first coordinate 0
    for x, y in vecs:
        # combine (a, b) and (x, y) by Euclid on the first coordinate
        while x:
            q = a // x if x else 0
            a, b, x, y = x, y, a - q * x, b - q * y
        ys.append(y)
        # (x, y) now has x == 0 and is a kernel vector
    if a < 0:
        a, b = -a, -b
    d = 0
    for y in ys:
        d = gcd(d, y)
    if a == 0:
        return [(0, d)] if d else []
    if d == 0:
        return [(a, b)]
    return [(a, b % d), (0, d)]


def reduce_mod(v, L):
    x, y = v
    if not L:
        return (x, y)
    if len(L) == 1:
        a, b = L[0]
        if a:
            q = floor(Fr(x) / a)
            return (x - q * a, y - q * b)
        q = floor(Fr(y) / b)
        return (x, y - q * b)
    (a, b), (_, d) = L
    q = floor(Fr(x) / a)
    x, y = x - q * a, y - q * b
    q = floor(Fr(y) / d)
    return (x, y - q * d)


class Sub:
    def __init__(self, U):
        U = list(U)
        self.U = U
        mats = [g[0] for g in U]
        self.P = closure(mats + [inv(g)[0] for g in U])
        rep = {I2: (I2, Z0)}
        todo = [I2]
        while todo:
            M = todo.pop(0)
            for g in U + [inv(x) for x in U]:
                k = mul(rep[M], g)
                if k[0] not in rep:
                    rep[k[0]] = k
                    todo.append(k[0])
        assert set(rep) == self.P
        self.rep = rep
        sch = []
        for M in self.P:
            for g in U:
                s = mul(mul(rep[M], g), inv(rep[mm(M, g[0])]))
                assert s[0] == I2 and all(Fr(c).denominator == 1 for c in s[1])
                sch.append(s[1])
        self.L = hnf(sch)
        self.rank = len(self.L)

    def generates_full(self, name):
        return len(self.P) == len(model(name)) and self.L == [(1, 0), (0, 1)]

    def hom_exists(self, values):
        """values: dict generator -> 0/1 (for g in U); is there a hom K -> Z/2 with these values (inverses alike)?"""
        L2 = hnf([(2 * a, 2 * b) for a, b in self.L])

        def red(g):
            return (g[0], reduce_mod(g[1], L2))
        gens = []
        for g in self.U:
            gens.append((g, values[g]))
            gens.append((inv(g), values[g]))
        e = (I2, Z0)
        col = {red(e): 0}
        todo = [red(e)]
        while todo:
            x = todo.pop()
            for g, val in gens:
                y = red(mul(x, g))
                c = col[x] ^ val
                if y in col:
                    if col[y] != c:
                        return False
                else:
                    col[y] = c
                    todo.append(y)
        return True

    def has_involution(self):
        for M, c in self.rep.items():
            if M == I2 or mm(M, M) != I2:
                continue
            A = ((M[0][0] + 1, M[0][1]), (M[1][0], M[1][1] + 1))
            base = mv(A, c[1])
            imgs = [mv(A, l) for l in self.L]
            # need l in L with A(c + l) = 0, i.e. -base in span_Z(imgs)
            tgt = (-base[0], -base[1])
            if tgt == (0, 0):
                return True
            if any(Fr(t).denominator != 1 for t in tgt):
                continue
            span = hnf(imgs)
            if span and reduce_mod(tgt, span) == (0, 0):
                return True
        return False

    def abelian(self):
        return all(mul(a, b) == mul(b, a) for a in self.U for b in self.U)


def classify(S_classes, cache):
    """S_classes: tuple of inverse classes (each a tuple of 1 or 2 elements). Returns dict of criteria flags."""
    S = [g for c in S_classes for g in c]
    flags = Counter()
    flags['E'] = any(order(g) > 0 and order(g) % 2 == 0 for g in S)
    rots = [g for g in S if kind(g) == 'rot3']
    if len({centre(r) for r in rots}) >= 2:
        flags['B31'] = 1
    for k in range(1, len(S_classes) + 1):
        for sub in combinations(S_classes, k):
            U = tuple(c[0] for c in sub)         # one element per class suffices to generate
            key = tuple(sorted(U))
            if key not in cache:
                cache[key] = Sub(U)
            K = cache[key]
            if K.rank >= 1 and K.hom_exists({g: 1 for g in U}) and (K.rank == 2 or K.has_involution()):
                flags['BKS'] = 1
            if K.abelian() and (K.rank == 2 or (K.rank == 1 and K.has_involution())):
                flags['WEI'] = 1
            if K.rank == 2 and len(K.P) == 3 and all(det(M) == 1 for M in K.P):
                flags['BP3'] = 1
            if K.rank == 2:
                for r in U:
                    if kind(r) != 'rot3':
                        continue
                    others = [g for g in U if g != r]
                    if not others:
                        continue
                    if K.hom_exists({g: (0 if g == r else 1) for g in U}):
                        flags['C4'] = 1
    flags['known'] = int(any(flags[x] for x in ('E', 'BKS', 'WEI', 'B31', 'BP3')))
    return flags


def run(name, R, classify_sets=True):
    W = window(name, R)
    classes = []
    seen = set()
    for g in W:
        if g in seen:
            continue
        c = (g,) if inv(g) == g else (g, inv(g))
        seen.update(c)
        classes.append(c)
    stats = Counter()
    types = Counter()
    example = {}
    cache = {}
    for k in (1, 2, 3):
        for Sc in combinations(classes, k):
            U = [c[0] for c in Sc]
            if not Sub(U).generates_full(name):
                continue
            stats['gensets'] += 1
            if not classify_sets:
                continue
            f = classify(Sc, cache)
            if f['known']:
                stats['known'] += 1
            elif f['C4']:
                stats['C4-only'] += 1
                t = tuple(sorted(kind(c[0]) for c in Sc))
                types[t] += 1
                example.setdefault(t, U)
            else:
                stats['uncovered'] += 1
                types[('UNCOVERED',) + tuple(sorted(kind(c[0]) for c in Sc))] += 1
    return stats, types, example


if __name__ == '__main__':
    R = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    names = sys.argv[2:] or ['p31m', 'p3m1']
    countonly = False
    if names and names[0] == '--count-only':
        countonly = True
        names = names[1:] or GROUPS
    tot = Counter()
    for name in names:
        stats, types, ex = run(name, R, classify_sets=not countonly)
        tot.update(stats)
        print('%-5s R=%d %s' % (name, R, dict(stats)), flush=True)
        for t, c in sorted(types.items()):
            print('      type %s: %d  e.g. %s' % (t, c, [(g[0], tuple(str(x) for x in g[1])) for g in ex.get(t, [])]))
    print('TOTAL', dict(tot))
