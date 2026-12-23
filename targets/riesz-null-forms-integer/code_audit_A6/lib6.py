"""Exact tools for the audit of constructor_A6.md (python-flint, rational arithmetic).  Own formulas and own algorithms:
(K2) by linear algebra, positivity on [0,oo) by Bernstein subdivision (no Sturm sequences)."""
import json, os
from fractions import Fraction as Fr
from math import comb
from flint import fmpq, fmpq_poly, fmpq_mat, fmpq_mpoly_ctx, Ordering
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
q = lambda x: fmpq(Fr(x).numerator, Fr(x).denominator)

def add(D, m, c):
    x = D.get(m, 0)+c
    if x: D[m] = x
    else: D.pop(m, None)
def L_dict(beta, H):
    L = {}
    for (u, v), b in beta.items():
        add(L, (u-H, v-H, 1-u-v), b); add(L, (v-H, u-H, 1-u-v), -b)
    return L
def V(F):                                                   # P d_P - Q d_Q + (P-Q) d_R
    G = {}
    for (a, b, c), x in F.items():
        add(G, (a, b, c), (a-b)*x); add(G, (a+1, b, c-1), c*x); add(G, (a, b+1, c-1), -c*x)
    return G
def vertex_constant(B, H):                                  # B(P,Q,R)+B(P,R,Q)+B(Q,R,P) = c p_s ?  returns c
    S, T = {}, {}
    for (a, b, c), x in B.items(): add(S, (a, b, c), x); add(S, (a, c, b), x); add(S, (c, a, b), x)
    for i, j, k in ((0, 1, 2), (0, 2, 1), (1, 2, 0)):
        for w, sg in ((i, 1), (j, 1), (k, -1)):
            m = [0, 0, 0]; m[i] -= H; m[j] -= H; m[w] += 1; add(T, tuple(m), Fr(sg, 2))
    assert set(S) == set(T); r = {S[m]/T[m] for m in T}; assert len(r) == 1
    return r.pop()

ctx = fmpq_mpoly_ctx.get(('P', 'Q', 'R'), Ordering.lex); P, Q, R = ctx.gens(); D = P**2+Q**2+R**2-2*P*Q-2*Q*R-2*R*P
def structure_K2(L, H, K):
    """own W_0..W_K with L (PQ)^{H+K} R^{H-1+K} = (P-Q) sum_k D^k (PQR)^{K-k} W_k, W_k symmetric, degree H-1+k, W_k(1,0,1)=0"""
    num = ctx.from_dict({(a+H+K, b+H+K, c+H-1+K): q(x) for (a, b, c), x in L.items()}); N, rem = divmod(num, P-Q); assert rem == 0
    unk, cols = [], []
    for k in range(K+1):
        pre = D**k*(P*Q*R)**(K-k)
        for a in range(H+k):
            for b in range(a+1):
                c = H-1+k-a-b
                if c >= 0: unk.append((k, a, b, c)); cols.append(pre*(P**a*Q**b*R**c+(P**b*Q**a*R**c if a != b else 0)))
    idx = {}
    for f in cols+[N]:
        for m in f.monoms(): idx.setdefault(tuple(map(int, m)), len(idx))
    A = fmpq_mat(len(idx)+K+1, len(cols)+1)
    for j, f in enumerate(cols+[N]):
        for m, c in f.terms(): A[idx[tuple(map(int, m))], j] = c
    for j, (k, a, b, c) in enumerate(unk):
        if b == 0: A[len(idx)+k, j] = 1
    rr, rank = A.rref(); W = [0*P for _ in range(K+1)]
    for i in range(rank):
        j = next(j for j in range(len(cols)+1) if rr[i, j] != 0)
        if j == len(cols): return False
        k, a, b, c = unk[j]; W[k] = W[k]+rr[i, len(cols)]*(P**a*Q**b*R**c+(P**b*Q**a*R**c if a != b else 0))
    ok = sum((D**k*(P*Q*R)**(K-k)*W[k] for k in range(K+1)), 0*P) == N
    return ok and all(W[k](q(1), q(0), q(1)) == 0 and all(sum(m) == H-1+k for m in W[k].monoms()) for k in range(K+1))

c2 = fmpq_mpoly_ctx.get(('X', 'e'), Ordering.lex); X, e = c2.gens()
def calP(beta, H, K, d):
    """(2.1): a_j = X+e+j(h-j)+i eta (h-2j).  Products are kept as A+i eta B."""
    h = Fr(d, 2); Del = h+1; one = X**0
    re = {j: X+e+q(j*(h-j)) for j in range(-K, H+K+1)}; im = {j: q(h-2*j) for j in range(-K, H+K+1)}
    sq = {-K: one}
    for j in range(-K, H+K): sq[j+1] = sq[j]*(re[j]**2+e*im[j]**2)
    def r(n):                                               # Gamma(Del-n)Gamma(H-1)/(Gamma(n-1)Gamma(Del-H))
        x = Fr(1)
        if n <= H:
            for i in range(n, H): x *= (Del-1-i)*(i-1)
        else:
            for i in range(H, n): x /= (Del-1-i)*(i-1)
        return x
    out = 0*X; byv = {}
    for (u, v), b in beta.items():
        assert u > v >= -K and u+v < Del
        if u+v >= 2: byv.setdefault(v, []).append((u, b))
    for v, lst in byv.items():
        A, B = one, 0*X; w = dict(lst); part = 0*X
        for j in range(v, max(w)):
            A, B = A*re[j]-e*B*im[j], B*re[j]+A*im[j]
            if j+1 in w: part = part+q(Fr(w[j+1])*r(j+1+v))*B
        out = out+sq[v]*part
    return out
def as_e(Pm):                                               # list of coefficients of e^j as polynomials in X
    t = {tuple(map(int, m)): c for m, c in Pm.terms()}; de = max(j for i, j in t); dX = max(i for i, j in t)
    return [fmpq_poly([t.get((i, j), fmpq(0)) for i in range(dX+1)]) for j in range(de+1)]

def bern(p, n):
    return [sum((p[i]*comb(k, i)/fmpq(comb(n, i)) for i in range(k+1)), fmpq(0)) for k in range(n+1)]
def pos01(b, depth=0):
    if min(b) > 0: return depth
    if b[0] <= 0 or b[-1] <= 0 or depth > 80: return None
    lo, hi, cur = [], [], b
    while cur:
        lo.append(cur[0]); hi.append(cur[-1]); cur = [(cur[i]+cur[i+1])/2 for i in range(len(cur)-1)]
    r1 = pos01(lo, depth+1)
    if r1 is None: return None
    r2 = pos01(hi[::-1], depth+1)
    return None if r2 is None else max(r1, r2)
def positive(p, scale=1):                                   # p > 0 on [0,oo), also at infinity; e = scale*t
    p = p(fmpq_poly([0, q(scale)])); n = p.degree(); r = fmpq_poly([p[n-i] for i in range(n+1)])
    a = pos01(bern(p, n)); b = pos01(bern(r, n)) if a is not None else None
    return None if a is None or b is None else max(a, b)

def forms6():
    for c in json.load(open(os.path.join(BASE, 'code_A6', 'certificates_fd6.json'))):
        yield dict(s=c['s'], d=c['d'], K=c['K'], l1=c['l1'], k=c['k'], c=c['c'], beta={tuple(map(int, k.split(','))): Fr(v) for k, v in c['beta'].items()})
def forms3():
    for c in json.load(open(os.path.join(BASE, 'code_A3', 'certificates_strip.json'))):
        s = c['s']; H = (s+1)//2; b = {}
        add(b, (H, 0), Fr(1)); add(b, (1, 0), Fr(-1))       # L_0 of [I]
        for t, k in c['kappa'].items():
            p_, q_, r_ = map(int, t.split(',')); k = Fr(k); assert 0 <= p_ < q_ < r_ and p_+q_+r_ == H
            add(b, (q_, p_), k); add(b, (r_, q_), k); add(b, (r_, p_), -k)
        yield dict(s=s, d=c['d'], K=0, beta=b, l0=c['l0'], k=c['k'], c=c['c'])
Xl = lambda l, d: Fr((l-1)*(l+d-1), 4)
