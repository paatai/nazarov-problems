# Curated by Paata Ivanisvili.
# Audit A2: own semidefinite program for the largest lambda of the criterion (Theorem 3), floating point.  usage: sos_own.py d D [d D ...]
import sys,time,itertools
import numpy as np, cvxpy as cp, scipy.sparse as sp
from math import factorial,lgamma,exp
from check_own import can,kappa
def setup(d,D):
    blocks={}
    for a in range(d,D+1):
        for b in range(d,a+1):
            for k in range(b+1):
                l=a+b-2*k
                for j in range(0,min(a-k,b-k)+1):
                    if a==b and j%2: continue
                    blocks.setdefault((l,j),[]).append((a,b,k))
    tgt={}
    for n in itertools.product(range(d,D+1),repeat=4):
        if sum(n)%2 or list(n)!=sorted(n): continue
        n1,n2,n3,n4=n
        for k12 in range(min(n1,n2)+1):
            for k13 in range(min(n1-k12,n3)+1):
                k14=n1-k12-k13; s=(n2-k12)+(n3-k13)-(n4-k14)
                if k14>n4 or s<0 or s%2: continue
                k23=s//2; k24=n2-k12-k23; k34=n3-k13-k23
                if min(k24,k34)<0: continue
                kk=(k12,k13,k14,k23,k24,k34); o,sz=can(kk)
                if o not in tgt: tgt[o]=(sum(kk),sz*exp(sum(lgamma(z+1) for z in n)-sum(lgamma(z+1) for z in kk)))
    return blocks,tgt
def solve(d,D,solver='CLARABEL'):
    T=time.time(); blocks,tgt=setup(d,D); ox={o:i for i,o in enumerate(tgt)}; m=len(ox); lf=[lgamma(i+1) for i in range(4*D+2)]
    wt=np.array([1/ (tgt[o][1]) for o in tgt]); cons=[]; expr=0; lam=cp.Variable(); 
    for (l,j),I in blocks.items():
        n=len(I); rows=[];cols=[];vals=[]; sc=[]
        for (a,b,k) in I:      # scale so that the largest coefficient of each diagonal form is 1
            p,q=a-k,b-k; best=0
            for i in range(max(0,p-q),p+1):
                o=can((k,i,p-i,p-i,q-p+i,k))[0]; best=max(best,abs(float(kappa(l,j,p,p,i)))*exp(lf[l]-lf[i]-2*lf[p-i]-lf[q-p+i])*wt[ox[o]])
            sc.append(best**-.5)
        for x,(a,b,k) in enumerate(I):
            for y,(c,e,k2) in enumerate(I):
                p,q=a-k,b-k; p2=c-k2
                for i in range(max(0,p2-q),min(p,p2)+1):
                    r=ox[can((k,i,p-i,p2-i,q-p2+i,k2))[0]]
                    rows.append(r); cols.append(x*n+y); vals.append(float(kappa(l,j,p,p2,i))*exp(lf[l]-lf[i]-lf[p-i]-lf[p2-i]-lf[q-p2+i])*wt[r]*sc[x]*sc[y])
        A=sp.csr_matrix((vals,(rows,cols)),shape=(m,n*n))
        X=cp.Variable((n,n),PSD=True) if n>1 else cp.Variable((1,1),nonneg=True); expr=expr+A@cp.vec(X,order='C')
    Kh=np.array([tgt[o][0]/2 for o in tgt])
    pr=cp.Problem(cp.Maximize(lam),[expr==Kh-lam]); pr.solve(solver=getattr(cp,solver))
    return lam.value,m,len(blocks),max(len(v) for v in blocks.values()),time.time()-T,pr.status
if __name__=="__main__":
    a=list(map(int,sys.argv[1:]))
    for d,D in zip(a[::2],a[1::2]):
        v,m,nb,mx,T,st=solve(d,D); print("window [%d,%d]: largest lambda = %s, lambda/d = %s   (orbits %d, blocks %d, largest %d, %.0f s, %s)"%(d,D,None if v is None else round(float(v),5),None if v is None else round(float(v)/d,5),m,nb,mx,T,st),flush=True)
