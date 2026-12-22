# Curated by Paata Ivanisvili
"""Exact checks (finite sums, no sampling) of the algebra used in constructor_A.md.
(1) two-replica expansion (identity (3.1)) for a 1-dependent environment, all presence patterns;
(2) the same for Gaussian environments (components = irreducible collections of edges);
(3) generating functions of the one-replica weights with the four boundary conditions, a.a_oo = a_l.a_r."""
import itertools, numpy as np
rng=np.random.default_rng(1)

# ---------- (1) 1-dependent environment: E_k = f_k(U_k,U_{k+1}), U_j uniform on {0,1,2}
q=3
def model(N):
    return [np.exp(0.8*rng.normal(size=(q,q))) for k in range(N)],[np.exp(0.8*rng.normal(size=(q,q))) for k in range(N)]
def mean(fs):
    """fs: list over k=0..N-1 of matrices f_k(U_k,U_{k+1}); mean of the product over i.i.d. uniform U"""
    v=np.ones(q)
    for f in fs: v=(v@f)/q
    return v.sum()/q*1.0 if True else 0
def mean(fs):
    v=np.ones(q)/q
    for f in fs: v=(v@f)/q
    return v.sum()
one=np.ones((q,q))
def runs(S):
    S=sorted(S); out=[]
    for k in S:
        if out and out[-1][-1]==k-1: out[-1].append(k)
        else: out.append([k])
    return out
def check1(N,B,B2):
    E,E2=model(N)
    E=[E[k] if k in B else one for k in range(N)]; E2=[E2[k] if k in B2 else one for k in range(N)]
    phi=[e.mean() for e in E]; phi2=[e.mean() for e in E2]
    eta=[E[k]/phi[k]-1 for k in range(N)]; eta2=[E2[k]/phi2[k]-1 for k in range(N)]
    def ex(S,S2):
        return mean([(eta[k] if k in S else one)*(eta2[k] if k in S2 else one) for k in range(N)])
    def D(I):
        s=0
        for c in itertools.product((1,2,3),repeat=len(I)):
            S={k for k,x in zip(I,c) if x&1}; S2={k for k,x in zip(I,c) if x&2}
            s+=ex(S,S2)-ex(S,())*ex((),S2)
        return s*np.prod([phi[k]*phi2[k] for k in I])
    Dv={(a,b):D(range(a,b+1)) for a in range(N) for b in range(a,N)}
    def A(e,p,a,b,left,right):           # region a..b, decoupled at the marked sides
        if b<a: return 1.0
        inner=[k for k in range(a,b+1) if not(left and k==a) and not(right and k==b)]
        r=mean([e[k] if k in inner else one for k in range(N)])
        for k in range(a,b+1):
            if k not in inner: r*=p[k]
        return r
    def rec(start,first):                # sum over D-intervals from block 'start' on
        s=A(E,phi,start,N-1,not first,False)*A(E2,phi2,start,N-1,not first,False)
        for a in range(start if first else start+1,N):
            pre=A(E,phi,start,a-1,not first,True)*A(E2,phi2,start,a-1,not first,True)
            for b in range(a,N):
                s+=pre*Dv[a,b]*(rec(b+1,False))
        return s
    return mean([E[k]*E2[k] for k in range(N)]),rec(0,True)
worst=0
for N in range(1,8):
    pats=[(set(range(N)),set(range(N)))]
    if N>=5: pats+=[(set(range(N)),{0,1,N-1}),(set(range(N)),{0,N-2,N-1}),({0,1,2},set(range(N)))]
    for B,B2 in pats:
        l,r=check1(N,B,B2); worst=max(worst,abs(l/r-1))
print('(1) 1-dependent environment: largest relative error %.1e'%worst)

# ---------- (2) Gaussian: weights exp(sum of edges)
def check2(N):
    c11=0.3*rng.normal(size=(N,N)); c22=0.3*rng.normal(size=(N,N)); c12=0.3*rng.normal(size=(N,N))
    d1=np.exp(np.diag(c11)); d2=np.exp(np.diag(c22))
    edges=[(1,j,k,np.exp(c11[j,k])-1) for j in range(N) for k in range(j+1,N)]+[(2,j,k,np.exp(c22[j,k])-1) for j in range(N) for k in range(j+1,N)]+[(3,min(j,k),max(j,k),np.exp(c12[j,k])-1) for j in range(N) for k in range(N)]
    def A(c,d,a,b):
        r=1.0
        for j in range(a,b+1):
            r*=d[j]
            for k in range(j+1,b+1): r*=np.exp(c[j,k])
        return r
    def D(a,b):
        es=[e for e in edges if e[1]>=a and e[2]<=b]; s=0
        for m in range(1,2**len(es)):
            T=[es[i] for i in range(len(es)) if m>>i&1]
            if not any(e[0]==3 for e in T): continue
            if a==b or all(any(e[1]<=i<e[2] for e in T) for i in range(a,b)): 
                s+=np.prod([e[3] for e in T])
        return s*np.prod(d1[a:b+1])*np.prod(d2[a:b+1])
    Dv={(a,b):D(a,b) for a in range(N) for b in range(a,N)}
    def rec(st):
        s=A(c11,d1,st,N-1)*A(c22,d2,st,N-1)
        for a in range(st,N):
            for b in range(a,N): s+=A(c11,d1,st,a-1)*A(c22,d2,st,a-1)*Dv[a,b]*rec(b+1)
        return s
    lhs=A(c11,d1,0,N-1)*A(c22,d2,0,N-1)*np.exp(c12.sum())
    return lhs,rec(0)
w=max(abs(l/r-1) for l,r in (check2(N) for N in (1,2,3)))
print('(2) Gaussian environment: largest relative error %.1e'%w)

# ---------- (3) boundary conditions, scalar version: q=mean one-block weight, z_n run weights
qh=1.07; z=lambda n:0.04*(-0.35)**n
def coeffs(M,first,last):
    """sum over words on g sites: letters q (1 site) and runs z_n (n>=2 sites), no two runs adjacent; first/last: site forced to be a q"""
    fr=np.zeros((M+1,2)); fr[0,0]=1  # state 0: last letter q or empty, 1: last letter a run
    K=np.zeros(M+1)
    f=np.zeros((M+1,2)); f[0]=[1,0]
    for g in range(1,M+1):
        f[g,0]=qh*(f[g-1].sum())
        f[g,1]=sum(z(n)*f[g-n,0] for n in range(2,g+1) if not(first and g-n==0))
    for g in range(1,M+1): K[g]=f[g,0] if last else f[g].sum()
    return K
M=60
K={(a,b):coeffs(M,a,b) for a in (0,1) for b in (0,1)}
from numpy.polynomial import polynomial as P
Y=lambda u:sum(z(n)*u**n for n in range(2,200))
from scipy.optimize import brentq
us=brentq(lambda u:1-u*qh*(1+Y(u)),0.5,1.5)
a={k:K[k][M]*us**M for k in K}
print('(3) growth rate error %.1e'%abs(K[0,0][M]/K[0,0][M-1]*us-1),' a*a_oo-a_l*a_r = %.1e'%(a[0,0]*a[1,1]-a[1,0]*a[0,1]), {k:round(v,6) for k,v in a.items()})
