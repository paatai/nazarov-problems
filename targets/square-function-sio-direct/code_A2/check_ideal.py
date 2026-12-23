# Curated by Paata Ivanisvili
# Check of Lemma 3.2 (constructor_A2.md): in U(g)[E], g = <X,Y,Z>, [X,Y]=X+Y, [Y,Z]=Y+Z, [Z,X]=Z+X, the right ideal
# J = (E^2-X^2)U + (E^2-Y^2)U + (E^2-Z^2)U contains q(E)E^2 and q(E)X, q(E)Y, q(E)Z with q = (E^2-1/4)^b.
# Exact linear algebra modulo a large prime (identities in Q hold iff they hold mod p up to finitely many p).
import itertools, sys
p = 2**61 - 1
def add(a, b, c=1):
    for k, v in b.items():
        a[k] = (a.get(k, 0) + c * v) % p
        if a[k] == 0: del a[k]
    return a
from functools import lru_cache
# monomial (i,j,k,e) = X^i Y^j Z^k E^e ; right multiplication by a generator
@lru_cache(maxsize=None)
def mulgen(m, g):
    i, j, k, e = m
    if g == 'E': return {(i, j, k, e + 1): 1}
    if g == 'Z': return {(i, j, k + 1, e): 1}
    if g == 'Y':
        if k == 0: return {(i, j + 1, 0, e): 1}
        r = {}                                   # Z^k Y = Z^{k-1}(Y Z - Y - Z)
        base = (i, j, k - 1, e)
        t = mulgen(base, 'Y')
        for mm, c in t.items(): add(r, mulgen(mm, 'Z'), c)
        for mm, c in t.items(): add(r, {mm: 1}, -c)
        add(r, mulgen(base, 'Z'), -1)
        return r
    if g == 'X':
        if k > 0:                                # Z X = X Z + Z + X
            base = (i, j, k - 1, e); r = {}
            t = mulgen(base, 'X')
            for mm, c in t.items(): add(r, mulgen(mm, 'Z'), c)
            add(r, mulgen(base, 'Z')); add(r, t)
            return r
        if j > 0:                                # Y X = X Y - X - Y
            base = (i, j - 1, 0, e); r = {}
            t = mulgen(base, 'X')
            for mm, c in t.items(): add(r, mulgen(mm, 'Y'), c)
            add(r, t, -1); add(r, mulgen(base, 'Y'), -1)
            return r
        return {(i + 1, 0, 0, e): 1}
def word(w):
    r = {(0, 0, 0, 0): 1}
    for g in w:
        s = {}
        for m, c in r.items(): add(s, mulgen(m, g), c)
        r = s
    return r
def lincomb(L):
    r = {}
    for c, w in L: add(r, word(w), c % p)
    return r
# sanity: associativity / relations
assert lincomb([(1, 'XY'), (-1, 'YX'), (-1, 'X'), (-1, 'Y')]) == {}
assert lincomb([(1, 'ZX'), (-1, 'XZ'), (-1, 'X'), (-1, 'Z')]) == {}
assert lincomb([(1, 'YZ'), (-1, 'ZY'), (-1, 'Y'), (-1, 'Z')]) == {}

quarter = pow(4, p - 2, p)
def polyE(b, extra):                             # (E^2-1/4)^b * extra word
    from math import comb
    return lincomb([(comb(b, i) * pow(-quarter, b - i, p), 'E' * (2 * i) + extra) for i in range(b + 1)])
D = int(sys.argv[1]) if len(sys.argv) > 1 else 5
gens = []
for deg in range(D - 1):
    for i, j, k, e in itertools.product(range(deg + 1), repeat=4):
        if i + j + k + e != deg: continue
        w = 'X' * i + 'Y' * j + 'Z' * k + 'E' * e
        for g in 'XYZ':
            gens.append(lincomb([(1, 'EE' + w), (-1, g + g + w)]))
# Gaussian elimination
piv = {}
def reduce(v):
    v = dict(v)
    while v:
        m = max(v, key=lambda m: (sum(m), m))
        # reduce every monomial that is a pivot, from the top
        done = True
        for m in sorted(v, key=lambda m: (sum(m), m), reverse=True):
            if m in piv:
                add(v, piv[m], -v[m]); done = False; break
        if done: break
    return v
for g in gens:
    v = reduce(g)
    if v:
        m = max(v, key=lambda m: (sum(m), m)); c = pow(v[m], p - 2, p)
        piv[m] = {k: x * c % p for k, x in v.items()}
from math import comb
total = comb(D + 4, 4)
print(f"degree <= {D}: dim U_D = {total}, dim(J generated in degree <= {D}) = {len(piv)}, codim {total-len(piv)}")
for b in range(0, 3):
    for ex, name in (('EE', 'E^2'), ('X', 'X'), ('Y', 'Y'), ('Z', 'Z')):
        if 2 * b + len(ex) <= D:
            print(f"  (E^2-1/4)^{b} {name:4s} in J: {reduce(polyE(b, ex)) == {}}")
for ex in ('', 'E'):
    for b in range(0, 3):
        if 2 * b + len(ex) <= D: print(f"  (E^2-1/4)^{b} {ex or '1':4s} in J: {reduce(polyE(b, ex)) == {}}")
