# Curated by Paata Ivanisvili
"""Finite d: null forms (full class, K=0) such that P(X_{l0}+X',e) has nonnegative coefficients (covers l>=l0) and P(X_l,e), l<l0, has nonnegative coefficients in e
(or is positive on a grid).  X_l=(l-1)(l+d-1)/4, Z=X+e."""
import sys,time,json
import numpy as np
from fractions import Fraction as Fr
from math import comb
from scipy.optimize import linprog
from polys import Fam, padd
from full import nullspace_forms, beta
def toXe(p):
    """polynomial in Z,e -> X,e with Z=X+e"""
    r={}
    for (i,j),c in p.items():
        for k in range(i+1): r[(i-k,j+k)]=r.get((i-k,j+k),0)+c*comb(i,k)
    return {k:v for k,v in r.items() if v!=0}
def shift(p,X0):
    r={}
    for (i,j),c in p.items():
        for k in range(i+1): r[(k,j)]=r.get((k,j),0)+c*comb(i,k)*X0**(i-k)
    return {k:v for k,v in r.items() if v!=0}
def polys_fd(H,d,F):
    fam=Fam(H,Fr(d)/2); ps=[toXe(fam.base())]
    for f in F:
        q={}
        for (u,v),c in beta(f).items(): q=padd(q,fam.E(v,u),c)
        ps.append(toXe(q))
    return ps
def Xl(l,d): return Fr((l-1)*(l+d-1),4)
def build(H,d,F,l0,ps=None):
    ps=ps or polys_fd(H,d,F); A=[];tags=[]
    sh=[shift(p,Xl(l0,d)) for p in ps]; keys=sorted(set(k for p in sh for k in p)); D=Fr(d*d,4)
    for (i,j) in keys: A.append([p.get((i,j),Fr(0))*D**(i+j) for p in sh]); tags.append(("c",i,j))
    for l in range(l0):
        X=Xl(l,d); un=[]
        for p in ps:
            q={}
            for (i,j),c in p.items(): q[j]=q.get(j,0)+c*X**i
            un.append(q)
        for j in range(max(max(q) if q else 0 for q in un)+1): A.append([q.get(j,Fr(0))*D**j for q in un]); tags.append(("l%d"%l,j))
    return ps,A,tags
def solve(A,box=1e7):
    M=np.array([[float(v) for v in r] for r in A]); rs=np.abs(M).max(axis=1); rs[rs==0]=1; M=M/rs[:,None]
    b=M[:,0]; B=M[:,1:]; m=B.shape[1]
    U,s,Vt=np.linalg.svd(B,full_matrices=False); keep=s>1e-13*s[0]; U=U[:,keep]*np.sqrt(len(b))
    r=linprog(np.r_[np.zeros(U.shape[1]),-1.0],A_ub=np.c_[-U,np.ones(len(b))],b_ub=b,bounds=[(-box,box)]*U.shape[1]+[(None,10)],method='highs')
    if r.status!=0: return None,None
    y=r.x[:-1]*np.sqrt(len(b)); c=Vt[keep].T@(y/s[keep]); return -r.fun,c
if __name__=="__main__":
    for spec in sys.argv[1:]:
        H,ds,l0s=spec.split(':'); H=int(H); F=nullspace_forms(H,0)
        for d in eval(ds):
            ps=None
            for l0 in eval(l0s):
                t0=time.time(); ps,A,tags=build(H,d,F,l0,ps); m,c=solve(A); print("s=%d d=%d l0=%d params %d rows %d: margin %s (%.0fs)"%(2*H-1,d,l0,len(F),len(A),None if m is None else '%.3g'%m,time.time()-t0),flush=True)
