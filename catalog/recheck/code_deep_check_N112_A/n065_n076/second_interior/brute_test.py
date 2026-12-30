# Curated by Paata Ivanisvili
"""tests of algebra.py, model.py, caps.py by explicit tensors; every T_j=sum_s c_s v_s^{(j)} with isotropic complex vectors v_s (closed under conjugation)"""
import sys, itertools, math, numpy as np
from brute import *
n = int(sys.argv[1]); rng = np.random.default_rng(int(sys.argv[2])); JS = (4, 6, 8, 10, 12, 14, 16)
VC = {}
for j in JS:
    V, C = [], []
    for _ in range(3):
        a = rng.normal(size=n); b = rng.normal(size=n); b -= a*(a @ b)/(a @ a); b *= np.linalg.norm(a)/np.linalg.norm(b); v = (a+1j*b)/np.linalg.norm(a)*.8; c = rng.normal()+1j*rng.normal(); V += [v, v.conj()]; C += [c/2, np.conj(c)/2]
    VC[j] = (np.array(V), np.array(C)*{4: 1., 6: 1., 8: .7, 10: .5, 12: .3, 14: .2, 16: .1}[j])
def graph(degs, e):
    """contraction of four tensors, edges order (01),(02),(03),(12),(13),(23)"""
    G = {}; ix = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    ops = []; let = 'abcd'
    for (p, q), m in zip(ix, e):
        if m: ops += [(VC[degs[p]][0] @ VC[degs[q]][0].T)**m, let[p]+let[q]]
    sub = ','.join(ops[1::2]+list(let[:len(degs)]))+'->'; z = np.einsum(sub, *ops[0::2], *[VC[d][1] for d in degs], optimize=True); return z.real
def triple(a, b, c):
    p, q, r = (a+b-c)//2, (a+c-b)//2, (b+c-a)//2; A, B, C_ = VC[a], VC[b], VC[c]
    return np.einsum('ab,ac,bc,a,b,c->', (A[0] @ B[0].T)**p, (A[0] @ C_[0].T)**q, (B[0] @ C_[0].T)**r, A[1], B[1], C_[1]).real
def nrm(j): V, C = VC[j]; return np.einsum('ab,a,b->', (V @ V.T)**j, C, C).real
val = {}
def value(key):
    if key not in val:
        if key == 1: val[key] = 1.
        elif key[0] == 'e': val[key] = nrm(key[1])
        elif key[0] == 't': val[key] = triple(*key[1])
        elif key[0] == 'q': val[key] = graph(key[1][0], key[1][1])
        else: raise KeyError(key)
    return val[key]
def ev(lf): return sum(F(c)*value(k) for k, c in lf.items())
TH, W = sphere(n, 44); X = TH*math.sqrt(n)
def dj(j): return math.prod(n+2*i for i in range(j))
def ell(j): return j*(j+n-2)
rr = {0: 1.}
for j in range(0, 20, 2): rr[j+2] = -rr[j]*(j+1)/(j+n-1)
POW = {j: X @ VC[j][0].T for j in JS}
fj = {j: dj(j)/(math.factorial(j)*n**j)*(POW[j]**j @ VC[j][1]).real for j in JS}      # f_j=d_j/(j! n^{j/2}) T_j[theta^j], theta=X/sqrt n
def fs(x): return 1+sum(x**(ell(j)/(2*n))*fj[j] for j in JS)
def field(i, k): return POW[i]**(i-k)*VC[i][1]                      # coefficient of v_s^{(k)}
def Dnum(i, j, k, x):
    G = (VC[i][0] @ VC[j][0].T)**k; return np.einsum('x,xa,xb,ab->', W*fs(x), field(i, k), field(j, k), G, optimize=True).real
bad = 0
def cmp(name, a, b):
    global bad; ok = abs(a-b) <= 1e-8*max(1, abs(a), abs(b)); bad += not ok
    if not ok: print('MISMATCH', name, a, b)
ids = (4, 6, 8); cnt = 0
for i in ids:
    for j in ids:
        for k in range(0, min(i, j)+1):
            for x in (1., .43):
                form = sum(ev(g)*x**F(al.rho(m, n)) for m, g in al.Dcoef(i, j, k, n).items()); cmp(('D', i, j, k, x), form, Dnum(i, j, k, x)); cnt += 1
print('n=%d: D_ijk(x): %d comparisons, bad %d' % (n, cnt, bad)); cnt = 0
# M_i(x)=E_{f_s} T_i[X^{i-1}]X^T and E T_i[X^{i-k}]X^T
def Mnum(i, k, x):  # array (s, dim): coefficient of v_s^{(k)} (x) e_d
    return np.einsum('x,xs,xd->sd', W*fs(x), field(i, k), X, optimize=True)
def ip(i, j, k, A, B): return np.einsum('sd,td,st->', A, B, (VC[i][0] @ VC[j][0].T)**k).real
LF = mo.LINforms(ids, n)
for i in ids:
    for j in ids:
        x = .37; form = sum(ev(g)*x**F(al.rho(a_, n)+al.rho(b_, n)) for (a_, b_), g in LF[(i, j)]); cmp(('LIN', i, j), form, ip(i, j, 1, Mnum(i, 1, x), Mnum(j, 1, x))); cnt += 1
        for k in range(1, min(i, j), 2): cmp(('LinK', i, j, k), ev(mo.LinK(i, j, k, n)), ip(i, j, k, Mnum(i, k, 1.), Mnum(j, k, 1.))); cnt += 1
        for k in range(0, min(i, j)-1, 2):
            A = np.einsum('x,xs->s', W*fs(1.), field(i, k)); B = np.einsum('x,xs->s', W*fs(1.), field(j, k)); num = np.einsum('s,t,st->', A, B, (VC[i][0] @ VC[j][0].T)**k).real
            a_, b_ = i-k, j-k; form = 0. if a_ in (0, 2) or b_ in (0, 2) else value(('q', al.canon((i, a_, j, b_), (a_, k, 0, 0, 0, b_)))); cmp(('mean', i, j, k), form, num); cnt += 1
print('  linear projections and means: %d comparisons, bad %d' % (cnt, bad)); cnt = 0
# traces of products of spherical Hessians and <z_i z_j z_k>, <z_i z_j z_k z_l>
zj = {j: rr[j]*fj[j] for j in JS}; Pi = np.eye(n)-np.einsum('xa,xb->xab', TH, TH)
def Hs(j):
    c = rr[j]*dj(j)/(n**(j/2)*math.factorial(j-2)); s = math.sqrt(n); V, C = VC[j]; t = TH @ V.T
    A = np.einsum('xs,s,sa,sb->xab', t**(j-2), C, V, V, optimize=True).real; A = Pi @ A @ Pi; return c*(A-(t**j @ C).real[:, None, None]*Pi/(j-1))
DD = {j: Hs(j) for j in (4, 6, 8, 10, 12)}
for js in list(itertools.combinations_with_replacement((4, 6, 8, 10, 12), 2))+list(itertools.product((4, 6), (4, 6), (4, 6, 8, 10, 12))):
    M = DD[js[0]]
    for j in js[1:]: M = M @ DD[j]
    num = (W*np.trace(M, axis1=1, axis2=2)).sum()
    if len(js) == 2: form = (1-(n-2)/ell(js[0]))*ell(js[0])**2*(W*zj[js[0]]**2).sum() if js[0] == js[1] else 0.
    else: form = ev(al.trace_form(js, n))
    cmp(('tr', js), form, num); cnt += 1
for js in itertools.product((4, 6), repeat=4): cmp(('tr4', js), ev(al.trace_form(js, n)), (W*np.einsum('xab,xbc,xcd,xda->x', *[DD[j] for j in js], optimize=True)).sum()); cnt += 1
for i, j in ((4, 4), (4, 6), (6, 6)):
    for l in (4, 6, 8, 10, 12): cmp(('z3', l, i, j), ev(ca.z3(l, i, j, n)), (W*zj[i]*zj[j]*zj[l]).sum()); cnt += 1
for js in itertools.product((4, 6), repeat=4): cmp(('z4', js), ev(ca.z4(js, n)), (W*zj[js[0]]*zj[js[1]]*zj[js[2]]*zj[js[3]]).sum()); cnt += 1
print('  traces of Hessians, <z^3>, <z^4>: %d comparisons, bad %d' % (cnt, bad))
for j in JS:
    cmp(('w/e', j), F(__import__('slices').w_over_e(n, j))*nrm(j), ell(j)**2*(W*zj[j]**2).sum())
print('  w_j/e_j ok, bad %d' % bad)
