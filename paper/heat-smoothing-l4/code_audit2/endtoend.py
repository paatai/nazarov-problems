# Curated by Paata Ivanisvili
"""End-to-end test of Lemma 3.1, (3.1) and (3.2) with random symmetric tensors: window (1,3), m = 2 and 3.
E f^3 L f - lambda E f^4 is computed (i) directly from Gaussian moments of the polynomial f, (ii) as the sum over graphs,
(iii) as the explicit sum of squares of Section 3.3 with the printed matrices."""
import json, numpy as np, itertools, math
from itertools import permutations, product, combinations
from fractions import Fraction as F
from verify_own import graphs, pairings
rng = np.random.default_rng(7)
def sym(T):
    n = T.ndim; return sum(np.transpose(T, p) for p in permutations(range(n)))/math.factorial(n)
def hermite_poly(T, m):
    """[T] as dict exponent -> coefficient: He-products are used monomial by monomial"""
    n = T.ndim; out = {}
    He = {0: {0:1.}, 1: {1:1.}, 2: {2:1.,0:-1.}, 3: {3:1.,1:-3.}}
    for idx in product(range(m), repeat=n):
        c = [idx.count(i) for i in range(m)]; terms = {(): T[idx]}
        for i in range(m): terms = {k+(e,): v*w for k, v in terms.items() for e, w in He[c[i]].items()}
        for k, v in terms.items(): out[k] = out.get(k, 0)+v
    return out
def pmul(a, b):
    r = {}
    for k, v in a.items():
        for l, w in b.items():
            t = tuple(x+y for x, y in zip(k, l)); r[t] = r.get(t, 0)+v*w
    return r
dfact = lambda n: 1 if n <= 0 else n*dfact(n-2)
def E(p): return sum(v*np.prod([dfact(e-1) if e % 2 == 0 else 0 for e in k]) for k, v in p.items())
def contract(g, T):
    """full contraction along the graph g (dict (i,j)->k)"""
    letters = iter('abcdefghijklmnopqrstuvwxyz'); s = ['']*4
    for (i, j), k in g.items():
        for _ in range(k): c = next(letters); s[i] += c; s[j] += c
    return float(np.einsum(','.join(s)+'->', *[T[len(x)] for x in s], optimize=True))
C = [c for c in json.load(open('../code/certificates.json')) if c['window'] == [1, 3]][0]; lam = float(F(C['lambda']))
for m in (2, 3):
    T = {n: sym(rng.normal(size=(m,)*n))*s for n, s in ((1, 1.), (2, .6), (3, .3))}
    parts = {n: hermite_poly(T[n], m) for n in T}
    f, Lf = {}, {}
    for n, p in parts.items():
        for k, v in p.items(): f[k] = f.get(k, 0)+v; Lf[k] = Lf.get(k, 0)+n*v
    f2 = pmul(f, f); f3 = pmul(f2, f); direct = E(pmul(f3, Lf))-lam*E(pmul(f2, f2))
    bygraphs = 0.
    for g in graphs(1, 3):
        deg = [sum(k for e, k in g.items() if i in e) for i in range(4)]
        w = np.prod([math.factorial(x) for x in deg])/np.prod([math.factorial(k) for k in g.values()])
        bygraphs += (sum(g.values())/2-lam)*w*contract(g, T)
    squares = 0.
    for b in C['blocks']:
        l, j, idx = b['l'], b['j'], [tuple(t) for t in b['I']]; N = len(idx)
        M = np.array([[float(F(b['A'][max(x,y)][min(x,y)])) for y in range(N)] for x in range(N)])
        full, sg, base = [], [], []
        for x, (a, bb, k) in enumerate(idx):
            full.append((a, bb, k)); sg.append(1.); base.append(x)
            if a != bb: full.append((bb, a, k)); sg.append((-1.)**j); base.append(x)
        A = np.array([[M[base[x], base[y]]*sg[x]*sg[y] for y in range(len(full))] for x in range(len(full))])
        ev, V = np.linalg.eigh(A); assert ev.min() > -1e-12
        for pi in pairings(range(l), j):
            X = []
            for (a, bb, k) in full:
                tot = np.zeros((m,)*l)
                base_t = np.tensordot(T[a], T[bb], axes=(list(range(a-k, a)), list(range(bb-k, bb)))) if k else np.multiply.outer(T[a], T[bb])
                for S in combinations(range(l), a-k):
                    u = 1
                    for x, y in pi: u *= (x in S)-(y in S)
                    if u == 0: continue
                    rest = [q for q in range(l) if q not in S]; order = list(S)+rest      # axis r of base_t goes to place order[r]
                    tot = tot+u*np.transpose(base_t, np.argsort(order))
                X.append(tot*math.factorial(a)*math.factorial(bb)/math.factorial(k))
            for e, v in zip(ev, V.T):
                Y = sum(c*x for c, x in zip(v, X)); squares += max(e, 0)*float(np.sum(Y*Y))/math.factorial(l)
    print("m = %d: direct %.8f   sum over graphs %.8f   sum of squares %.8f" % (m, direct, bygraphs, squares))
