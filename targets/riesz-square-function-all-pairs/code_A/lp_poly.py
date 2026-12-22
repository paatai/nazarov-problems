# Curated by Paata Ivanisvili
# LP over polynomial functionals (derivative atoms at lambda=0,1) for many k, plus atoms lambda in (1/2,1) and lambda>1
import numpy as np, sys, math
from scipy.optimize import linprog
from scipy.special import binom
from scipy.linalg import null_space
from mult import *

def poly_space(k):
    """coefficient vectors q (Q=sum q_j binom(w,j)), admissible for this k:
       Q(i)=(-1)^i q_i for integers 0<=i<k ; Q(k)=0 (except k=1).  returns list of q (columns)"""
    N=int(math.floor(k+1e-12))
    rows=[]
    for i in range(N+1):
        if i<k-1e-12:
            r=[binom(i,j) for j in range(N+1)]; r[i]-=(-1)**i; rows.append(r)
    def bn(w,j):
        v=1.0
        for m in range(j): v*=(w-m)/(m+1)
        return v
    rows.append([bn(k,j) for j in range(N+1)])
    A=np.array(rows,float)
    ns=null_space(A,rcond=1e-10)
    return ns,N

def Qpoly(q):
    def f(w):
        v=0;b=1.0
        for j in range(len(q)):
            v=v+q[j]*b; b=b*(w-j)/(j+1)
        return v
    return f

def build(s,d,ks,L,taus,lams=()):
    cols=[];names=[]
    ref=np.concatenate([np.abs(Mk(l,taus,1.0,s,d,const=False))*np.maximum(taus,1e-3)*(1+taus) for l in L])
    for k in ks:
        ns,N=poly_space(k)
        for a in range(ns.shape[1]):
            q=ns[:,a]
            col=np.concatenate([2*np.real(Qpoly(q)(k-1j*taus)*Mk(l,taus,k,s,d,const=False)) for l in L])
            extra=None
            if abs(k-round(k))<1e-12 and int(round(k))%2==1 and k>1.5:
                extra=q[int(round(k))]  # must be >=0 (constant term at degree k)
            if abs(k-round(k))<1e-12 and int(round(k))%2==0 and abs(q[int(round(k))])>1e-9 :
                # constant term int lambda^k d eta = Q(k)-(-1)^k q_k = -q_k must vanish
                extra='zero'
            cols.append(col/ref);names.append((k,'poly',tuple(np.round(q,6)),extra))
    return np.array(cols).T,names,ref

if __name__=="__main__":
    s=float(sys.argv[1]);d=float(sys.argv[2])
    ks=[float(x) for x in sys.argv[3].split(',')]
    taus=np.concatenate([np.geomspace(1e-3,0.2,12),np.linspace(0.25,20,120),np.geomspace(21,2000,50)])
    L=list(range(0,30))+[32,36,40,50,64,80,100,150,200,400,1000]
    A,names,ref=build(s,d,ks,L,taus)
    n=A.shape[1]
    scale=np.abs(A).max(axis=0); A=A/scale
    # maximize delta: A x >= delta*w, |x|<=1
    w=np.concatenate([np.ones_like(taus)*(1.0 if l==1 else 0.0) for l in L])
    # weight for l=1: b_1 >= delta * (1+tau)^{-4} * ref-normalised
    W=np.concatenate([(1+taus)**(-4.0)*(1.0 if l==1 else 0.0) for l in L])
    Aub=np.hstack([-A,W[:,None]]);bub=np.zeros(len(A))
    bounds=[(-1,1)]*n+[(None,None)]
    for i,nm in enumerate(names):
        if nm[3]=='zero': bounds[i]=(0,0)
        elif nm[3] is not None: bounds[i]=(0,1) if nm[3]>1e-9 else ((-1,0) if nm[3]<-1e-9 else (-1,1))
    c=np.zeros(n+1);c[-1]=-1
    r=linprog(c,A_ub=Aub,b_ub=bub,bounds=bounds,method='highs')
    print('s,d',s,d,'delta',-r.fun, r.status)
    for nm,x in zip(names,r.x[:-1]):
        print('  k=%.3f coef=%.4e q=%s'%(nm[0],x,nm[2]))
    b=(A@r.x[:-1]).reshape(len(L),len(taus))
    print('min over rows (normalised):',b.min(axis=1)[:12])
