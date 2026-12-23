# Curated by Paata Ivanisvili
"""Tests for the optional section (purely atomic solutions in all dimensions); evidence only.
1  entropy inequality in R^4 (and R^5): H(V) >= H(X_1), equality for P in a direct sum of subspaces of dimension <= 2, strict otherwise.
2  the bound |n_{H_2} ^ ... ^ n_{H_d}| >= |det(x_1..x_d)|^{d-2}, and |proj of n_{H_i} to L| >= |omega_L ^ (x_j, j != 1,i)|.
3  products of two polygons, and of a polygon and two segments, in R^4: N = Phi(M), c^{d-1} M = Phi(N), laws of vertices and hyperplanes."""
import itertools as it, math, random
from collections import defaultdict as dd
from fractions import Fraction
import numpy as np
random.seed(4); rng = np.random.default_rng(4)
def prim(v):
    g = math.gcd(*v)
    if g == 0: return None
    s = next(q for q in v if q); return tuple(q // g * (1 if s > 0 else -1) for q in v)
def idet(m):
    m = [list(r) for r in m]; n = len(m)
    if n == 1: return m[0][0]
    if n == 2: return m[0][0]*m[1][1]-m[0][1]*m[1][0]
    return sum((-1)**j * m[0][j] * idet([r[:j]+r[j+1:] for r in m[1:]]) for j in range(n) if m[0][j])
def normal(vs):
    d = len(vs[0]); return prim(tuple((-1)**j * idet([[v[k] for k in range(d) if k != j] for v in vs]) for j in range(d)))
H = lambda D: -sum(p*math.log(p) for p in D.values() if p > 0)
def rank(vs): return np.linalg.matrix_rank(np.array(vs, float))
def gap(P, b):
    d = len(P[0]); X = dd(float); V = dd(float); nr = {p: math.sqrt(sum(q*q for q in p)) for p in P}
    for c in it.combinations(P, d):
        D = abs(idet(c))
        if D == 0: continue
        w = D * math.prod(b[p]/nr[p] for p in c)
        for i in range(d): X[c[i]] += w; V[normal([c[j] for j in range(d) if j != i])] += w
    s = sum(X.values()); return H({k: v/s for k, v in V.items()}) - H({k: v/s for k, v in X.items()})
def classes(P):          # is P contained in a direct sum of subspaces of dimension <= 2 ?  connected components of the matroid
    d = len(P[0]); B = []
    for p in P:
        if rank(B+[p]) > len(B): B.append(p)
    A = np.linalg.inv(np.array(B, float)); par = list(range(d))
    def f(i):
        while par[i] != i: i = par[i]
        return i
    for p in P:
        S = [i for i, c in enumerate(np.array(p, float) @ A) if abs(c) > 1e-9]
        for i in S[1:]: par[f(i)] = f(S[0])
    return max(sum(f(i) == f(j) for j in range(d)) for i in range(d))
for d, N in ((4, 260), (5, 60)):
    eq = 0; st = 9; ne = ns = big = 0
    while ne + ns < N:
        kind = random.random(); R = random.choice([1, 1, 2])
        if kind < .45:                                     # points in a direct sum of planes and lines, then a unimodular change
            blocks = [2]*(d//2)+[1]*(d % 2) if random.random() < .5 else [2]+[1]*(d-2)
            P = []; o = 0
            for r in blocks:
                for _ in range(1 if r == 1 else random.randint(2, 6)):
                    v = [0]*d; v[o:o+r] = [random.randint(-4, 4) for _ in range(r)]
                    if any(v): P.append(v)
                o += r
            U = np.eye(d, dtype=int)
            for _ in range(4):
                i, j = random.sample(range(d), 2); U[i] += random.choice([-1, 1])*U[j]
            P = [tuple(int(q) for q in np.array(v) @ U) for v in P]
        else: P = [tuple(random.randint(-R, R) if random.random() < .6 else 0 for _ in range(d)) for _ in range(random.randint(d+1, d+4))]
        P = sorted({prim(v) for v in P if any(v)})
        if len(P) < d or rank(P) < d: continue
        g = gap(P, {p: math.exp(random.uniform(-4, 0)) for p in P})
        if classes(P) <= 2: eq = max(eq, abs(g)); ne += 1; big = max(big, len(P))
        else: st = min(st, g); ns += 1
    print('1  d=%d: %d sets (up to %d points) in a direct sum of dimensions <= 2: max|gap| = %.1e;  %d others: min gap = %.2e' % (d, ne, big, eq, ns, st))
vol = lambda *v: math.sqrt(max(0, np.linalg.det(np.array(v) @ np.array(v).T)))
m1 = m2 = 9
for _ in range(20000):
    d = int(rng.integers(3, 7)); x = rng.normal(size=(d, d)) * rng.choice([1, .05], size=(d, 1)) + rng.normal(size=d)*rng.choice([0, 1]); x /= np.linalg.norm(x, axis=1)[:, None]
    D = abs(np.linalg.det(x)); 
    if D < 1e-7: continue
    dual = np.linalg.inv(x).T; n = dual/np.linalg.norm(dual, axis=1)[:, None]
    m1 = min(m1, vol(*n[1:])/D**(d-2))
    e = rng.normal(size=d); e -= (e @ x[0])*x[0]; e /= np.linalg.norm(e); i = int(rng.integers(1, d))
    m2 = min(m2, abs(n[i] @ e) - abs(np.linalg.det(np.array([e, x[0]]+[x[j] for j in range(1, d) if j != i]))))
print('2  min |n_2^..^n_d| / |det|^(d-2) = %.6f (>= 1);  min(|n_i.e| - |omega_L ^ ...|) = %.1e (>= 0)' % (m1, m2))
def merge(vs, ms):
    o = []
    for v, m in zip(vs, ms):
        v = v/np.linalg.norm(v)
        for q in o:
            if abs(abs(q[0] @ v)-1) < 1e-10: q[1] += m; break
        else: o.append([v, m])
    return [q[0] for q in o], np.array([q[1] for q in o])
def nvec(vs):
    d = len(vs[0]); a = np.array(vs); return np.array([(-1)**j*np.linalg.det(np.delete(a, j, 1)) for j in range(d)])
def phi(vs, ms):
    d = len(vs[0]); L, W = [], []
    for c in it.combinations(range(len(vs)), d-1):
        w = nvec([vs[i] for i in c]); a = np.linalg.norm(w)
        if a > 1e-10: L.append(w); W.append(2*a*np.prod([ms[i] for i in c]))   # 2/(d-1)! times (d-1)! orders
    return merge(L, W)
for blocks in ((2, 2), (2, 1, 1)):
    G = []; o = 0
    for r in blocks:
        for _ in range(3 if r == 2 else 1): v = np.zeros(4); v[o:o+r] = rng.normal(size=r); G.append(v)
        o += r
    A = rng.normal(size=(4, 4)); G = [A @ g for g in G]; gv = [g/np.linalg.norm(g) for g in G]; gm = np.array([np.linalg.norm(g) for g in G])
    Mv, Mm = phi(gv, gm); Nv, Nm = phi(Mv, Mm); Qv, Qm = phi(Nv, Nm)
    volK = sum(abs(np.linalg.det(np.array([G[i] for i in c]))) for c in it.combinations(range(len(G)), 4))
    volP = sum(abs(np.linalg.det(np.array([Mv[i]*Mm[i] for i in c]))) for c in it.combinations(range(len(Mv)), 4)); c = volP/volK
    e1 = max(abs(sum(mm for vv, mm in zip(Qv, Qm) if abs(abs(vv @ v)-1) < 1e-8)/(c**3*m)-1) for v, m in zip(Mv, Mm))
    hK = lambda u: .5*sum(m*abs(v @ u) for v, m in zip(gv, gm)); e2 = max(abs(.5*sum(m*abs(v @ u) for v, m in zip(Nv, Nm))/(c*hK(u))-1) for u in rng.normal(size=(4, 4)))
    tot = np.zeros(len(Nv))
    for q in it.combinations(range(len(Nv)), 4): tot[list(q)] += abs(np.linalg.det(np.array([Nv[i] for i in q])))*np.prod(Nm[list(q)])
    hP = lambda u: .5*sum(m*abs(v @ u) for v, m in zip(Mv, Mm)); e3 = abs(tot/tot.sum()-np.array([m*hP(v) for v, m in zip(Nv, Nm)])/(4*volP)).max()
    print('3  product type', blocks, ': c^3 M = Phi(N) error %.1e; c h_K error %.1e; law of A_1 = m\' error %.1e' % (e1, e2, e3))
