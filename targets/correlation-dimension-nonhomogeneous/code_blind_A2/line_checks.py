"""Checks for Theorems A, B, Proposition C, Corollaries D, D' (evidence only)."""
import math, random, itertools
from fractions import Fraction as F
from math import factorial
from collections import defaultdict
import numpy as np
from scipy.optimize import brentq

# ---------------------------------------------------------------- Proposition C, brute force
def multinom(n):
    r = factorial(sum(n))
    for x in n: r //= factorial(x)
    return r
def relations(A, B, bound):
    """all (n,m) != 0 with entries <= bound and sum n_i A_i = sum m_j B_j (A_i, B_j in Z^2: exponents of 1/2 and 1/3)"""
    da = defaultdict(list)
    for n in itertools.product(range(bound+1), repeat=len(A)):
        da[tuple(sum(x*a[c] for x, a in zip(n, A)) for c in (0, 1))].append(n)
    db = defaultdict(list)
    for m in itertools.product(range(bound+1), repeat=len(B)):
        db[tuple(sum(x*b[c] for x, b in zip(m, B)) for c in (0, 1))].append(m)
    return {k: (da[k], db[k]) for k in da if k in db and k != (0, 0)}
def single_letter(rel):
    ns = [n for k in rel for n in rel[k][0]]; ms = [m for k in rel for m in rel[k][1]]
    f = lambda vs: any(all(all(x == 0 for i, x in enumerate(v) if i != i0) for v in vs) for i0 in range(len(vs[0])))
    return f(ns) or f(ms)
def doubled(rel):
    return any(sum(map(multinom, rel[k][0])) >= 2 and sum(map(multinom, rel[k][1])) >= 2 for k in rel)
random.seed(1)
cnt = defaultdict(int); bad = 0
for trial in range(3000):
    vec = lambda: random.choice([(1, 0), (0, 1), (1, 1), (2, 0), (0, 2), (2, 1), (1, 2), (3, 0), (2, 2), (1, 3)])
    A = [vec(), vec()]; B = [vec(), vec()]
    small = relations(A, B, 3)
    if not small: cnt['no small relation'] += 1; continue
    big = relations(A, B, 12)
    crit_small = single_letter(small); crit_big = single_letter(big); D = doubled(big)
    if not crit_small and not D: bad += 1                 # Prop C, "if no such letter then (D)"
    if D and crit_big: bad += 1                            # Prop C, "if such a letter exists then not (D)"
    cnt['D' if D else 'not D'] += 1
print("Prop C: random systems with ratios 2^-a 3^-b:", dict(cnt), " contradictions:", bad)

# ---------------------------------------------------------------- psi = 1 for commensurable ratios (residual life chain)
def psi_commensurable(a, P, b, Q):
    na, nb = max(a), max(b)
    idx = {(x, y): i for i, (x, y) in enumerate(itertools.product(range(na), range(nb)))}
    M = np.zeros((len(idx), len(idx)))
    for (x, y), i in idx.items():
        xs = [(x-1, 1.0)] if x > 0 else [(ai-1, Pi) for ai, Pi in zip(a, P)]
        ys = [(y-1, 1.0)] if y > 0 else [(bj-1, Qj) for bj, Qj in zip(b, Q)]
        for x1, p1 in xs:
            for y1, p2 in ys: M[i, idx[(x1, y1)]] += p1*p2
    # reachable states, then hitting probability of (0,0)
    reach = {(0, 0)}; stack = [(0, 0)]; inv = {i: s for s, i in idx.items()}
    while stack:
        s = stack.pop()
        for j in np.nonzero(M[idx[s]])[0]:
            if inv[j] not in reach: reach.add(inv[j]); stack.append(inv[j])
    R = [idx[s] for s in reach if s != (0, 0)]; z = idx[(0, 0)]
    h = np.linalg.solve(np.eye(len(R))-M[np.ix_(R, R)], M[R, z])
    return M[z, z]+float(M[z, R]@h)
print("psi for commensurable ratios:", [round(psi_commensurable(*x), 12) for x in
      [((2, 4), (.9, .1), (3, 3), (.5, .5)), ((6, 10), (.3, .7), (15, 4), (.01, .99)), ((2, 2), (.5, .5), (4, 6), (.2, .8)), ((5, 7, 12), (.2, .3, .5), (8, 9), (.6, .4))]])

# ---------------------------------------------------------------- Theorem B / Corollary D: merged primitive pairs
def primitive_pairs(a, b, K):
    """all primitive pairs (u,v) with common level k <= K; a_i, b_j = exponents of the ratios to base r"""
    out = []
    def rec(A, B, u, v):
        # advance the process that is behind; both start with one letter
        if u and v and A == B: out.append((tuple(u), tuple(v), A)); return
        if not u or (v and A < B):
            for i, ai in enumerate(a):
                if A+ai <= K: rec(A+ai, B, u+[i], v)
        else:
            for j, bj in enumerate(b):
                if B+bj <= K: rec(A, B+bj, u, v+[j])
    rec(0, 0, [], [])
    return out
def merged_root(items, q, T0):
    """items: list of (class key, mass, ratio); returns (sum unmerged at T0, sum merged at T0, root T of the merged sum)"""
    cl = defaultdict(float); rat = {}
    for key, m, r in items: cl[key] += m; rat[key] = r
    un = sum(m**q*r**(-T0) for _, m, r in items)
    f = lambda T: sum(m**q*rat[k]**(-T) for k, m in cl.items())
    return un, f(T0), (brentq(lambda T: f(T)-1, 0, T0+5) if f(0) < 1 else float('nan')), len(items), len(cl)
def fx(word, maps):
    r, b = F(1), F(0)
    for i in word: b += r*maps[i][1]; r *= maps[i][0]
    return r, b
def tau(p, l, q): return brentq(lambda t: sum(x**q*y**(-t) for x, y in zip(p, map(float, l)))-1, 0, 60)

Phi = [(F(1, 4), F(0)), (F(1, 16), F(15, 16))]; Psi = [(F(1, 8), F(0)), (F(1, 8), F(7, 8))]
a, b = (2, 4), (3, 3)
u1, u2, v1, v2 = (0, 1), (1, 0), (1, 0), (0, 0)
lamstar = (fx(u1, Phi)[1]-fx(u2, Phi)[1])/(fx(v2, Psi)[1]-fx(v1, Psi)[1])
print("Cor D example: ratios 1/4,1/16 and 1/8,1/8; lambda_* =", lamstar)
for q, p, pp in ((2, (.5, .5), (.5, .5)), (2, (.8, .2), (.3, .7)), (1.3, (.5, .5), (.5, .5)), (4, (.6, .4), (.5, .5))):
    T0 = tau(p, [m[0] for m in Phi], q)+tau(pp, [m[0] for m in Psi], q)
    for K in (6, 12, 24):
        items = []
        for u, v, k in primitive_pairs(a, b, K):
            m = math.prod(p[i] for i in u)*math.prod(pp[j] for j in v)
            r, bu = fx(u, Phi); _, bv = fx(v, Psi)
            items.append(((r, bu+lamstar*bv), m, float(r)))
        un, me, T, n, nc = merged_root(items, q, T0)
        print("  q=%s p=%s p'=%s K=%2d: primitive pairs %5d, classes %5d, sum %.6f (->psi=1), merged sum %.6f; sum of dims %.5f, bound %.5f  drop: %s"
              % (q, p, pp, K, n, nc, un, me, T0/(q-1), T/(q-1), me > 1))

# ---------------------------------------------------------------- Theorem A: example with psi < 1
s = brentq(lambda x: 5**-x+20**-x-1, .01, 1); s1 = math.log(2)/math.log(10)
print("Theorem A example: ratios 1/5,1/20 and 1/10,1/10, natural weights: s=%.5f s'=%.5f, psi=2min(P1,P2)=%.4f<1" % (s, s1, 2*20**-s))
Phi = [(F(1, 5), F(0)), (F(1, 20), F(19, 20))]; Psi = [(F(1, 10), F(0)), (F(1, 10), F(9, 10))]
u1, u2, v1, v2 = (0, 1), (1, 0), (1, 0), (0, 0)
ls = (fx(u1, Phi)[1]-fx(u2, Phi)[1])/(fx(v2, Psi)[1]-fx(v1, Psi)[1])
print("  lambda_* =", ls, "; translations of the four pairs:", [float(fx(u, Phi)[1]+ls*fx(v, Psi)[1]) for u in (u1, u2) for v in (v1, v2)])
def cyl(maps, wts, h):
    X, W, L = np.array([0.0]), np.array([1.0]), np.array([1.0]); ox, ow = [], []
    while len(X):
        nx, nw, nl = [], [], []
        for (lam, t), p in zip(maps, wts): nx.append(X+L*float(t)); nw.append(W*p); nl.append(L*float(lam))
        X, W, L = map(np.concatenate, (nx, nw, nl)); d = L <= h*(1+1e-12)
        ox.append(X[d]); ow.append(W[d]); X, W, L = X[~d], W[~d], L[~d]
    return np.concatenate(ox), np.concatenate(ow)
def Iq(z, w, r, qs):
    cs = np.concatenate([[0.0], np.cumsum(w)])
    c = cs[np.searchsorted(z, z+r, side='right')]-cs[np.searchsorted(z, z-r, side='left')]
    return [float(np.dot(w, c**(q-1))) for q in qs]
rho = 1/100; S = s+s1; qs = (2, 4, 6, 10)
bnd = [S-(math.log(2+2**q)-S*math.log(100))/((q-1)*math.log(100)) for q in qs]
print("  s+s' = %.4f; bounds (i) for q=2,4,6,10: %s (a real drop only if < s+s')" % (S, [round(x, 4) for x in bnd]))
h = 10.0**-7
A = cyl(Phi, [5**-s, 20**-s], h); B = cyl(Psi, [.5, .5], h)
z = (A[0][:, None]+float(ls)*B[0][None, :]).ravel(); w = (A[1][:, None]*B[1][None, :]).ravel()
o = np.argsort(z, kind='stable'); z, w = z[o], w[o]
Rad = 1+float(abs(ls)); prev = None
for n in (1, 2, 3):
    v = Iq(z, w, Rad*rho**n+4*h, qs)
    low = [(rho**(q*S)*(2+2**q))**n for q in qs]
    e = "" if prev is None else "  exponents over ratio 1/100: %s" % [round(math.log(x/y)/((q-1)*math.log(100)), 4) for x, y, q in zip(prev, v, qs)]
    print("  n=%d (points %d): I_q >= proved lower bound: %s%s" % (n, len(z), [x >= y for x, y in zip(v, low)], e))
    prev = v
