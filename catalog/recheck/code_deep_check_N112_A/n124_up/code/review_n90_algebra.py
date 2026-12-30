# Curated by Paata Ivanisvili
"""Independent test of the exact algebra of the n90 system (its algebra.py, LINforms, LinK, one-sided moments) against direct quadrature on S^{n-1}, n=3,4.
Tensors T_j=sum Re(c a^{(x)j}) with null vectors a, j=4,...,12 ; density f=1+sum_j d_j n^{-j/2}/j! T_j[theta^j] (then STF E X^j=T_j, E XX^T=Id); heat flow f_s with x in (0,1).
Coordinates are evaluated from dot products of null vectors (own code), nothing is taken from the n90 tests.   usage: python3 review_n90_algebra.py DIR [n ...]      DIR = folder code/ of the joint system, n=3,4 by default"""
import sys, itertools, functools
import numpy as np
from math import factorial
from scipy.special import roots_jacobi
sys.path.insert(0, sys.argv[1])
import os; os.environ['NOCACHE'] = '1'
import algebra as al
import model as md
import caps as cp
from flint import arb, fmpq
fl = lambda x: float(x.mid()) if isinstance(x, arb) else (int(x.p)/int(x.q) if isinstance(x, fmpq) else float(x))
rng = np.random.default_rng(11)
def sphere(n, deg):
    m = deg//2+1
    if n == 2:
        k = deg+2; a = 2*np.pi*(np.arange(k)+.3)/k; return np.stack([np.cos(a), np.sin(a)], 1), np.full(k, 1/k)
    x, w = roots_jacobi(m, (n-3)/2, (n-3)/2); w = w/w.sum(); P, W = sphere(n-1, deg)
    return np.concatenate([np.concatenate([np.full((len(P), 1), t), np.sqrt(1-t*t)*P], 1) for t in x]), np.concatenate([wi*W for wi in w])
EDG = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
def run(n):
    T = {}
    for j in (4, 6, 8, 10, 12):
        L = []
        for _ in range(2):
            A = np.linalg.qr(rng.normal(size=(n, 2)))[0]; a = A[:, 0]+1j*A[:, 1]; c = rng.normal()*np.exp(1j*rng.uniform(0, 6.28))*.5**(j/2)
            L += [(c/2, a), (np.conj(c)/2, np.conj(a))]
        T[j] = L
    def graph(degs, e):
        s = 0
        for tt in itertools.product(*[T[d] for d in degs]):
            z = 1
            for c, _ in tt: z = z*c
            for (p, q), m in zip(EDG, e):
                if m: z = z*(tt[p][1] @ tt[q][1])**m
            s += z
        return s.real
    @ functools.lru_cache(maxsize=None)
    def coord(k):
        if any(j not in T for j in ([k[1]] if k[0] == 'e' else k[1] if k[0] == 't' else k[1][0])): return 0.0      # f has no component of degree 14, 16
        if k[0] == 'e': return sum(c*d*(a @ b)**k[1] for c, a in T[k[1]] for d, b in T[k[1]]).real
        if k[0] == 't':
            a_, b_, c_ = k[1]; m12, m13, m23 = (a_+b_-c_)//2, (a_+c_-b_)//2, (b_+c_-a_)//2
            return sum(x*y*z*(a @ b)**m12*(a @ c)**m13*(b @ c)**m23 for x, a in T[a_] for y, b in T[b_] for z, c in T[c_]).real
        return graph(*k[1])
    val = lambda lf: sum(fl(v)*coord(k) for k, v in lf.items())
    th, w = sphere(n, 30); X = np.sqrt(n)*th; d = lambda i: np.prod([float(n+2*l) for l in range(i)])
    ev = {j: sum(c*(th @ a)**j for c, a in T[j]).real*d(j)*n**(-j/2)/factorial(j) for j in T}
    rho = lambda j: j*(j+n-2)/(2*n)
    def dens(x): return w*(1+sum(x**rho(j)*ev[j] for j in T))
    def inner(i, k, j, l, W, u, v):   # E <T_i[X^{i-u}],T_j[X^{j-u}]> with u free indices
        return sum(c*d_*(a @ b)**u*(W*(X @ a)**(i-u)*(X @ b)**(j-u)).sum() for c, a in T[i] for d_, b in T[j]).real
    worst = {}
    def cmp_(name, a, b): worst[name] = max(worst.get(name, 0), abs(a-b)/(1e-9+abs(a)+abs(b)))
    for x in (1.0, .7, .35):
        W = dens(x)
        for i in (4, 6, 8):
            for j in (4, 6, 8):
                for k in range(0, min(i, j)):
                    cmp_('D_ijk(x)', inner(i, k, j, k, W, k, k), sum(val(g)*x**fl(al.rho(m, n)) for m, g in al.Dcoef(i, j, k, n).items()))
        # linear projections M_i(x)=E T_i[X^{i-1}]X^T
        M = {i: sum(c*np.einsum('p,p,pb->b', W, (X @ a)**(i-1), X)[None, :]*a[:, None] for c, a in T[i]).real for i in (4, 6, 8)}
        F = md.LINforms((4, 6, 8), n)
        for i in M:
            for j in M: cmp_('LINforms', (M[i]*M[j]).sum(), sum(val(g)*x**fl(al.rho(a_, n)+al.rho(b_, n)) for (a_, b_), g in F[(i, j)]))
    W = dens(1.0)
    for k in (1, 3, 5, 7):
        ids = [i for i in (4, 6, 8) if i-k >= 1]
        # E T_i[X^{i-k}]X^T : tensor in k free indices and one more; inner products by null vectors
        V = {i: [(c*np.einsum('p,p,pb->b', W, (X @ a)**(i-k), X), a) for c, a in T[i]] for i in ids}
        for i in ids:
            for j in ids: cmp_('LinK', sum((u @ v)*(a @ b)**k for u, a in V[i] for v, b in V[j]).real, val(md.LinK(i, j, k, n)))
    # traces of products of spherical Hessians
    I = np.eye(n); Pi = I[None]-np.einsum('pa,pb->pab', th, th); r = {0: 1.0}
    for j in range(0, 12, 2): r[j+2] = -(j+1)/(j+n-1)*r[j]
    H = {}; z = {}
    for j in T:
        Lj = r[j]*d(j)/(n**(j/2)*factorial(j-2)); A = sum((c*(th @ a)**(j-2))[:, None, None]*np.outer(a, a)[None] for c, a in T[j]).real; p = sum(c*(th @ a)**j for c, a in T[j]).real
        H[j] = Lj*(Pi @ A @ Pi-(p/(j-1))[:, None, None]*Pi); z[j] = Lj*p/(j*(j-1))
    for js in ((4, 4), (6, 6), (8, 8), (4, 4, 4), (4, 4, 6), (4, 4, 8), (4, 6, 6), (4, 6, 8), (4, 6, 10), (6, 6, 6), (6, 6, 8), (6, 6, 10), (6, 6, 12), (4, 4, 4, 4), (4, 4, 4, 6), (4, 4, 6, 6), (4, 6, 4, 6), (4, 6, 6, 6), (6, 6, 6, 6)):
        P = functools.reduce(np.matmul, [H[j] for j in js]); cmp_('trace_form %d factors' % len(js), (w*np.einsum('pii->p', P)).sum(), val(al.trace_form(js, n)))
    for js in ((4, 4, 4), (4, 4, 6), (4, 6, 6), (4, 6, 10), (6, 6, 12), (4, 4, 8)): cmp_('z3', (w*z[js[0]]*z[js[1]]*z[js[2]]).sum(), val(cp.z3(*js, n)))
    for js in ((4, 4, 4, 4), (4, 4, 4, 6), (4, 4, 6, 6), (4, 6, 6, 6), (6, 6, 6, 6)): cmp_('z4', (w*z[js[0]]*z[js[1]]*z[js[2]]*z[js[3]]).sum(), val(cp.z4(js, n)))
    # operator inequalities used as rows: contraction blocks are Gram matrices (smallest eigenvalue relative to the largest)
    mn = 0
    for M_ in range(2, 13, 2):
        ty = [(i, j, c) for i in (4, 6) for j in (4, 6) if i <= j for c in range(0, i+1) if i+j-2*c == M_ and not (i == j and c >= i)]
        for k in range(0, M_//2+1):
            t, B = al.contraction_block(M_, k, ty, withT=M_ >= 4)
            if not t: continue
            G = np.array([[val(e) for e in row] for row in B]); s = np.sqrt(np.maximum(np.diag(G), 1e-300)); G = G/np.outer(s, s); mn = min(mn, np.linalg.eigvalsh(G)[0])
    print('n=%d  worst relative deviations:' % n, {k: float('%.2g' % v) for k, v in worst.items()}, ' smallest normalized eigenvalue of the contraction blocks %.2g' % mn, flush=True)
for n in ([int(x) for x in sys.argv[2:]] or (3, 4)): run(n)
