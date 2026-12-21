"""Independent check of dim_F2 H_1(Gamma; F_2) for the 17 wallpaper groups (hostile audit C).

Method 1: abelianisation of the Coxeter-Moser presentations by Smith normal form.
Method 2: models built from the general-position coordinate triplets of the International Tables (conventional cells,
centred cells for cm/cmm, hexagonal axes at 120 degrees for the trigonal/hexagonal groups), with exact rational arithmetic;
dim Hom(Gamma, Z/2) is computed as the dimension of the solution space of the linear system over F_2 given by the
Cayley graph of the finite quotient Gamma / 2Z^2 (2Z^2 = twice the conventional lattice, a normal subgroup consisting of
squares of translations, so Hom(Gamma, Z/2) = Hom(Gamma / 2Z^2, Z/2)).
No code from code_C/ is used.  Run: python3 -B h1_wallpaper.py
"""
import sys
sys.dont_write_bytecode = True
from fractions import Fraction as Fr
from itertools import product

# ------------------------------------------------------------------ method 1: presentations

PRESENTATIONS = {
    # name: (generators, relators); a relator is a word: list of (generator, exponent)
    'p1': ('XY', [[('X', 1), ('Y', 1), ('X', -1), ('Y', -1)]]),
    'p2': (['T1', 'T2', 'T3'], [[('T1', 2)], [('T2', 2)], [('T3', 2)], [('T1', 1), ('T2', 1), ('T3', 1)] * 2]),
    'pm': (['R1', 'R2', 'Y'], [[('R1', 2)], [('R2', 2)], [('R1', 1), ('Y', 1), ('R1', -1), ('Y', -1)],
                              [('R2', 1), ('Y', 1), ('R2', -1), ('Y', -1)]]),
    'pg': ('PQ', [[('P', 2), ('Q', -2)]]),
    'cm': ('RP', [[('R', 2)], [('R', 1), ('P', 2), ('R', -1), ('P', -2)]]),
    'pmm': (['R1', 'R2', 'R3', 'R4'], [[('R%d' % i, 2)] for i in range(1, 5)] +
            [[('R%d' % i, 1), ('R%d' % (i % 4 + 1), 1)] * 2 for i in range(1, 5)]),
    'pmg': (['R', 'T1', 'T2'], [[('R', 2)], [('T1', 2)], [('T2', 2)],
                                [('T1', 1), ('R', 1), ('T1', 1), ('T2', -1), ('R', -1), ('T2', -1)]]),
    'pgg': ('PQ', [[('P', 1), ('Q', 1)] * 2, [('P', -1), ('Q', 1)] * 2]),
    'cmm': (['R1', 'R2', 'T'], [[('R1', 2)], [('R2', 2)], [('T', 2)], [('R1', 1), ('R2', 1)] * 2,
                                [('R1', 1), ('T', 1), ('R2', 1), ('T', 1)] * 2]),
    'p4': ('ST', [[('S', 4)], [('T', 2)], [('S', 1), ('T', 1)] * 4]),
    'p4m': (['R1', 'R2', 'R3'], [[('R1', 2)], [('R2', 2)], [('R3', 2)], [('R1', 1), ('R2', 1)] * 4,
                                 [('R2', 1), ('R3', 1)] * 2, [('R3', 1), ('R1', 1)] * 4]),
    'p4g': ('RS', [[('R', 2)], [('S', 4)], [('R', -1), ('S', -1), ('R', 1), ('S', 1)] * 2]),
    'p3': ('ST', [[('S', 3)], [('T', 3)], [('S', 1), ('T', 1)] * 3]),
    'p3m1': (['R1', 'R2', 'R3'], [[('R1', 2)], [('R2', 2)], [('R3', 2)], [('R1', 1), ('R2', 1)] * 3,
                                  [('R2', 1), ('R3', 1)] * 3, [('R3', 1), ('R1', 1)] * 3]),
    'p31m': ('RS', [[('R', 2)], [('S', 3)], [('R', -1), ('S', -1), ('R', 1), ('S', 1)] * 3]),
    'p6': ('ST', [[('S', 3)], [('T', 2)], [('S', 1), ('T', 1)] * 6]),
    'p6m': (['R1', 'R2', 'R3'], [[('R1', 2)], [('R2', 2)], [('R3', 2)], [('R1', 1), ('R2', 1)] * 6,
                                 [('R2', 1), ('R3', 1)] * 3, [('R3', 1), ('R1', 1)] * 2]),
}


def smith_invariants(rows, ncols):
    """Z^ncols / rowspan(rows) = Z^free + sum Z/d_i; returns (sorted d_i > 1, free) via Smith normal form."""
    A = [list(r) for r in rows] or [[0] * ncols]
    m, n = len(A), ncols
    diag = []
    t = 0
    while t < min(m, n):
        nz = [(abs(A[i][j]), i, j) for i in range(t, m) for j in range(t, n) if A[i][j]]
        if not nz:
            break
        _, i, j = min(nz)
        A[t], A[i] = A[i], A[t]
        for r in A:
            r[t], r[j] = r[j], r[t]
        while True:
            p = A[t][t]
            for i in range(t + 1, m):
                q = A[i][t] // p
                if q:
                    A[i] = [a - q * b for a, b in zip(A[i], A[t])]
            for j in range(t + 1, n):
                q = A[t][j] // p
                if q:
                    for r in A:
                        r[j] -= q * r[t]
            rest = [(abs(A[i][t]), i, t) for i in range(t + 1, m) if A[i][t]] + \
                   [(abs(A[t][j]), t, j) for j in range(t + 1, n) if A[t][j]]
            if rest:
                _, i, j = min(rest)
                if i != t:
                    A[t], A[i] = A[i], A[t]
                if j != t:
                    for r in A:
                        r[t], r[j] = r[j], r[t]
                continue
            bad = [i for i in range(t + 1, m) for j in range(t + 1, n) if A[i][j] % p]
            if bad:
                A[t] = [a + b for a, b in zip(A[t], A[bad[0]])]
                continue
            break
        diag.append(abs(A[t][t]))
        t += 1
    return sorted(d for d in diag if d > 1), n - len(diag)


def abelianisation(name):
    gens, rels = PRESENTATIONS[name]
    gens = list(gens)
    rows = []
    for w in rels:
        v = [0] * len(gens)
        for g, e in w:
            v[gens.index(g)] += e
        rows.append(v)
    return smith_invariants(rows, len(gens))


def f2_dim_from_invariants(inv, free):
    return free + sum(1 for d in inv if d % 2 == 0)


# ------------------------------------------------------------------ method 2: models from coordinate triplets

def parse_triplet(s):
    """'-x+y+1/2,y' -> (M, v) with M integer 2x2 (rows act on (x, y)) and v rational."""
    rows = []
    for comp in s.split(','):
        comp = comp.replace('-', '+-')
        cx = cy = 0
        c = Fr(0)
        for term in comp.split('+'):
            term = term.strip()
            if not term:
                continue
            sign = -1 if term.startswith('-') else 1
            t = term.lstrip('-')
            if t == 'x':
                cx += sign
            elif t == 'y':
                cy += sign
            else:
                c += sign * Fr(t)
        rows.append(((cx, cy), c))
    M = (rows[0][0], rows[1][0])
    v = (rows[0][1], rows[1][1])
    return (M, v)


HEX_P3 = ['x,y', '-y,x-y', '-x+y,-x']
HEX_P6 = HEX_P3 + ['-x,-y', 'y,-x+y', 'x-y,x']
MODELS = {
    'p1': (['x,y'], []),
    'p2': (['x,y', '-x,-y'], []),
    'pm': (['x,y', '-x,y'], []),
    'pg': (['x,y', '-x,y+1/2'], []),
    'cm': (['x,y', '-x,y'], ['1/2,1/2']),
    'pmm': (['x,y', '-x,-y', '-x,y', 'x,-y'], []),
    'pmg': (['x,y', '-x,-y', '-x+1/2,y', 'x+1/2,-y'], []),
    'pgg': (['x,y', '-x,-y', '-x+1/2,y+1/2', 'x+1/2,-y+1/2'], []),
    'cmm': (['x,y', '-x,-y', '-x,y', 'x,-y'], ['1/2,1/2']),
    'p4': (['x,y', '-x,-y', '-y,x', 'y,-x'], []),
    'p4m': (['x,y', '-x,-y', '-y,x', 'y,-x', 'x,-y', '-x,y', 'y,x', '-y,-x'], []),
    'p4g': (['x,y', '-x,-y', '-y,x', 'y,-x', 'x+1/2,-y+1/2', '-x+1/2,y+1/2', 'y+1/2,x+1/2', '-y+1/2,-x+1/2'], []),
    'p3': (HEX_P3, []),
    'p3m1': (HEX_P3 + ['-y,-x', '-x+y,y', 'x,x-y'], []),
    'p31m': (HEX_P3 + ['y,x', 'x-y,-y', '-x,-x+y'], []),
    'p6': (HEX_P6, []),
    'p6m': (HEX_P6 + ['-y,-x', '-x+y,y', 'x,x-y', 'y,x', 'x-y,-y', '-x,-x+y'], []),
}


def mmul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def mvec(A, v):
    return tuple(A[i][0] * v[0] + A[i][1] * v[1] for i in range(2))


def gmul(g, h):
    return (mmul(g[0], h[0]), tuple(a + b for a, b in zip(mvec(g[0], h[1]), g[1])))


def red(g, n=2):
    """Reduce the translation part modulo n Z^2 (conventional lattice)."""
    M, v = g
    return (M, tuple(x - n * (x // n) if isinstance(x, int) else Fr(x) - n * (Fr(x) // n) for x in v))


def model_dim(name):
    ops, cent = MODELS[name]
    gens = [parse_triplet(s) for s in ops]
    I2 = ((1, 0), (0, 1))
    gens += [(I2, (Fr(1), Fr(0))), (I2, (Fr(0), Fr(1)))]
    for c in cent:
        a, b = c.split(',')
        gens.append((I2, (Fr(a), Fr(b))))
    gens = [red(g) for g in gens]
    k = len(gens)
    e = red((I2, (Fr(0), Fr(0))))
    path = {e: 0}           # element -> bitmask (sum of generator indicators along a BFS tree path)
    frontier = [e]
    constraints = []
    while frontier:
        new = []
        for x in frontier:
            for i, g in enumerate(gens):
                y = red(gmul(x, g))
                val = path[x] ^ (1 << i)
                if y not in path:
                    path[y] = val
                    new.append(y)
                else:
                    c = path[y] ^ val
                    if c:
                        constraints.append(c)
        frontier = new
    # rank over F_2 of the constraint vectors
    basis = []
    for c in constraints:
        for b in basis:
            c = min(c, c ^ b)
        if c:
            basis.append(c)
    order = len(path)
    npg = len(set(g[0] for g in path))
    return k - len(basis), order, npg


if __name__ == '__main__':
    expected = {'p1': 2, 'p2': 3, 'pm': 3, 'pg': 2, 'cm': 2, 'pmm': 4, 'pmg': 3, 'pgg': 2, 'cmm': 3, 'p4': 2,
                'p4m': 3, 'p4g': 2, 'p3': 0, 'p3m1': 1, 'p31m': 1, 'p6': 1, 'p6m': 2}
    ok = True
    for name in PRESENTATIONS:
        inv, free = abelianisation(name)
        d1 = f2_dim_from_invariants(inv, free)
        d2, order, npg = model_dim(name)
        ab = ' + '.join((['Z'] * free) + ['Z/%d' % d for d in inv]) or '0'
        flag = (d1 == d2 == expected[name])
        ok &= flag
        print('%-5s H1 = %-14s dim_F2 (presentation) = %d, (model, |Gamma/2Z^2| = %3d, |P| = %2d) = %d, '
              'constructor_C: %d  %s' % (name, ab, d1, order, npg, d2, expected[name], 'OK' if flag else 'MISMATCH'))
    print('ALL AGREE' if ok else 'DISAGREEMENT')
