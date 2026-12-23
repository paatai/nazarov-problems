# Curated by Paata Ivanisvili
# Exact rational certificates for Lemma 3.2 (constructor_A2.md): find u_x,u_y,u_z in U(g)[E] with
#   (E^2-1/4) X = (E^2-X^2)u_x + (E^2-Y^2)u_y + (E^2-Z^2)u_z,   and the same for (E^2-1/4)E^2.
# g: [X,Y]=X+Y, [Y,Z]=Y+Z, [Z,X]=Z+X.  PBW basis X^i Y^j Z^k E^e.
import itertools, sys
from fractions import Fraction as Fr
from functools import lru_cache
def add(a, b, c=Fr(1)):
    for k, v in b.items():
        a[k] = a.get(k, Fr(0)) + c * v
        if a[k] == 0: del a[k]
    return a
@lru_cache(maxsize=None)
def mg(m, g):                      # m * g in normal form, returned as tuple of items
    i, j, k, e = m
    if g == 'E': return (((i, j, k, e + 1), Fr(1)),)
    if g == 'Z': return (((i, j, k + 1, e), Fr(1)),)
    r = {}
    if g == 'Y':
        if k == 0: return (((i, j + 1, 0, e), Fr(1)),)
        base = (i, j, k - 1, e); t = dict(mg(base, 'Y'))          # Z Y = Y Z - Y - Z
        for mm, c in t.items(): add(r, dict(mg(mm, 'Z')), c)
        add(r, t, Fr(-1)); add(r, dict(mg(base, 'Z')), Fr(-1))
        return tuple(r.items())
    if k > 0:                                                   # Z X = X Z + Z + X
        base = (i, j, k - 1, e); t = dict(mg(base, 'X'))
        for mm, c in t.items(): add(r, dict(mg(mm, 'Z')), c)
        add(r, dict(mg(base, 'Z'))); add(r, t); return tuple(r.items())
    if j > 0:                                                   # Y X = X Y - X - Y
        base = (i, j - 1, 0, e); t = dict(mg(base, 'X'))
        for mm, c in t.items(): add(r, dict(mg(mm, 'Y')), c)
        add(r, t, Fr(-1)); add(r, dict(mg(base, 'Y')), Fr(-1)); return tuple(r.items())
    return (((i + 1, 0, 0, e), Fr(1)),)
def mulword(p, w):
    for g in w:
        s = {}
        for m, c in p.items(): add(s, dict(mg(m, g)), c)
        p = s
    return p
def poly(terms):
    r = {}
    for c, w in terms: add(r, mulword({(0, 0, 0, 0): Fr(1)}, w), Fr(c))
    return r
def monoms(D): return [m for m in itertools.product(range(D + 1), repeat=4) if sum(m) <= D]
def word(m): return 'X' * m[0] + 'Y' * m[1] + 'Z' * m[2] + 'E' * m[3]
def solve(target, D):
    cols = []; labels = []
    for g in 'XYZ':
        gen = poly([(1, 'EE'), (-1, g + g)])
        for m in monoms(D):
            cols.append(mulword(gen, word(m))); labels.append((g, m))
    rows = sorted(set(k for c in cols for k in c) | set(target))
    idx = {r: i for i, r in enumerate(rows)}
    n = len(cols)
    M = [[Fr(0)] * (n + 1) for _ in rows]
    for j, c in enumerate(cols):
        for k, v in c.items(): M[idx[k]][j] = v
    for k, v in target.items(): M[idx[k]][n] = v
    piv = []; r = 0
    # prefer pivots on low-degree monomials (sparser certificates): order columns by degree
    order = sorted(range(n), key=lambda j: (sum(labels[j][1]), labels[j]))
    for j in order:
        p = next((i for i in range(r, len(M)) if M[i][j] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; inv = 1 / M[r][j]; M[r] = [x * inv for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][j] != 0:
                f = M[i][j]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv.append(j); r += 1
    if any(all(x == 0 for x in row[:n]) and row[n] != 0 for row in M): return None
    sol = {labels[j]: M[i][n] for i, j in enumerate(piv) if M[i][n] != 0}
    return sol
def show(sol):
    out = []
    for g in 'XYZ':
        terms = [(m, c) for (gg, m), c in sol.items() if gg == g]
        out.append(f"  u_{g} = " + (" + ".join(f"({c}){word(m) or '1'}" for m, c in sorted(terms, key=lambda t: (sum(t[0]), t[0]))) or "0"))
    return "\n".join(out)
def verify(target, sol):
    r = {}
    for (g, m), c in sol.items(): add(r, mulword(poly([(1, 'EE'), (-1, g + g)]), word(m)), c)
    return r == target
q = [(1, 'EE'), (Fr(-1, 4), '')]
tX = poly([(c, w + 'X') for c, w in q]); tE = poly([(c, w + 'EE') for c, w in q])
for name, t in (('(E^2-1/4)X', tX), ('(E^2-1/4)E^2', tE)):
    for D in range(1, 5):
        sol = solve(t, D)
        if sol: print(f"{name}: certificate with deg u <= {D}; verified: {verify(t, sol)}\n{show(sol)}"); break
    else: print(name, "no certificate up to degree 4")
