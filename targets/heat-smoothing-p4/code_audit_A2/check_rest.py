# Curated by Paata Ivanisvili.
# Audit A2: (i) Proposition 2 in exact arithmetic; (ii) formulas (3.1), (3.2) against quadrature for random f in R^2, R^3; (iii) one certificate as an identity for concrete f in R^2 with rational coefficients (exact).
import itertools,json,sys
import numpy as np
from fractions import Fraction as F
from math import factorial,comb
from check_own import can,kappa,hfun
def He(n):
    a=[F(1)]; b=[F(0),F(1)]
    if n==0: return a
    for k in range(1,n):
        c=[F(0)]+b
        for i,z in enumerate(a): c[i]-=k*z
        a,b=b,c
    return b
def mul(p,q):
    r=[F(0)]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        if x:
            for j,y in enumerate(q): r[i+j]+=x*y
    return r
def EG(p):
    s=F(0); m=1
    for j in range(0,len(p),2):
        if j: m*=(j-1)
        s+=p[j]*m
    return s
def comb1(co):
    N=max(co); r=[F(0)]*(N+1)
    for n,c in co.items():
        for i,z in enumerate(He(n)): r[i]+=c*z
    return r
G={(1,3):{1:F(1),3:-F(41,1000)},(1,5):{1:F(1),3:-F(49,1000),5:F(29,10000)},(2,4):{2:F(1),4:-F(6,125)},(2,6):{2:F(1),4:-F(611,10000),6:F(3,1250)},(3,5):{3:F(1),5:-F(29,625)},(3,7):{3:F(1),5:-F(79,1250),7:F(19,10000)},(4,6):{4:F(1),6:-F(21,500)},(5,7):{5:F(1),7:-F(47,1250)}}
LAM={(1,3):F(23,25),(1,5):F(89,100),(2,4):F(44,25),(2,6):F(42,25),(3,5):F(257,100),(3,7):F(243,100),(4,6):F(84,25),(5,7):F(41,10)}
print("(i) Proposition 2:")
for w,co in G.items():
    g=comb1(co); Lg=comb1({n:n*c for n,c in co.items()}); g3=mul(mul(g,g),g); r=EG(mul(g3,Lg))/EG(mul(g3,g))
    print("   window",w,"r =",r if len(str(r))<40 else "","= %.6f"%float(r),"; lambda/r = %.4f"%float(LAM[w]/r),"; lambda<r:",LAM[w]<r)
# (ii)
rng=np.random.default_rng(5)
def tensors(m,d,D):
    T={}
    for n in range(d,D+1):
        A=rng.standard_normal((m,)*n) if n else rng.standard_normal(()); S=np.zeros_like(A)
        for p in itertools.permutations(range(n)): S=S+np.transpose(A,p)
        T[n]=S/factorial(n)/3.0**n
    return T
def values(T,m,grid):
    x=grid; N=x[0].size; mx=max(T); H=np.ones((m,mx+1,N))
    for i in range(m):
        if mx>0: H[i,1]=x[i]
        for k in range(1,mx): H[i,k+1]=x[i]*H[i,k]-k*H[i,k-1]
    out={}
    for n,t in T.items():
        v=np.zeros(N)
        for al in itertools.product(range(n+1),repeat=m):
            if sum(al)!=n: continue
            w=[i for i in range(m) for _ in range(al[i])]; c=factorial(n)
            for a in al: c//=factorial(a)
            h=np.ones(N)
            for i in range(m): h=h*H[i,al[i]]
            v+=c*t[tuple(w)]*h
        out[n]=v
    return out
def contraction(T,k):
    k12,k13,k14,k23,k24,k34=k; lab=iter("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"); g=[''.join(next(lab) for _ in range(z)) for z in k]
    a,b,c,d,e,f=g; idx=[a+b+c,a+d+e,b+d+f,c+e+f]; ops=[T[len(i)] for i in idx]
    return np.einsum(','.join(idx)+'->',*ops,optimize='greedy')
print("(ii) E f^3 Lf - lambda E f^4 by quadrature and by (3.2):")
for m,d,D in [(2,1,3),(2,2,4),(3,1,3),(3,2,4),(2,3,5)]:
    T=tensors(m,d,D); q=2*D+1; x,w=np.polynomial.hermite_e.hermegauss(q); w=w/w.sum(); gr=np.meshgrid(*([x]*m),indexing='ij'); W=np.ones(q**m)
    for i,g in enumerate(np.meshgrid(*([w]*m),indexing='ij')): W=W*g.ravel()
    v=values(T,m,[g.ravel() for g in gr]); f=sum(v.values()); Lf=sum(n*z for n,z in v.items()); lam=.7*d; lhs=W@(f**3*Lf)-lam*(W@f**4); rhs=0
    for k in itertools.product(range(D+1),repeat=6):
        n=(k[0]+k[1]+k[2],k[0]+k[3]+k[4],k[1]+k[3]+k[5],k[2]+k[4]+k[5])
        if min(n)<d or max(n)>D: continue
        N=1.
        for z in n: N*=factorial(z)
        for z in k: N/=factorial(z)
        rhs+=(sum(k)/2-lam)*N*contraction(T,k)
    print("   m=%d window (%d,%d): %.10e  %.10e  relative difference %.1e"%(m,d,D,lhs,rhs,abs(lhs-rhs)/abs(lhs)))
