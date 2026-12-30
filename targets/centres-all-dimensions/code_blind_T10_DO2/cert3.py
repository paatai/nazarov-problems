# Curated by Paata Ivanisvili
"""Relaxation of cert.py, equalities eliminated, solved by ipm.py, verified in exact rational arithmetic."""
import numpy as np, time, sys
from fractions import Fraction as Fr
from math import sqrt
from cert import Rel as Rel0, SC
import ipm
def red(m):
    a,b,i,j=m
    if (a,b)==(1,0) or (a,b)==(0,1): return None
    if a==1 and i==0 and j==0: return (0,b+1,1,0)
    return m
class Rel(Rel0):
    def setup(self):
        mons={}
        def idx(m): return mons.setdefault(m,len(mons))
        F=[];F0=[]
        for name,M in self.blocks:
            n=len(M); D={}; f0=np.zeros((n,n))
            for i in range(n):
                for j in range(i,n):
                    for m,v in M[i][j].items():
                        m=red(m)
                        if m is None: continue
                        v=float(v)
                        if m==(0,0,0,0): f0[i,j]-=v; 
                        else: D.setdefault(idx(m),[]).append((i,j,v))
            f0=f0+np.triu(f0,1).T
            I=np.array(sorted(D)); f=np.zeros((len(I),n,n))
            for q,k in enumerate(I):
                for i,j,v in D[k]:
                    f[q,i,j]+=v
                    if i!=j: f[q,j,i]+=v
            F.append((I,f)); F0.append(f0)
        c=np.zeros(len(mons)); c[mons[(0,0,1,0)]]=-1.0
        self.mons=mons
        return F,F0,c
    def solve(self,tol=1e-9,verbose=False,maxit=80):
        F,F0,c=self.setup(); t=time.time()
        r=ipm.solve(F,F0,c,tol=tol,verbose=verbose,maxit=maxit); self.time=time.time()-t; self.r=r; self.status='it%d mu%.0e rp%.0e'%(r['it'],r['mu'],r['rp'])
        self.sizes=[f.shape[0] for f in F0]
        self.fac=[]
        for Z in r['X']:
            w,V=np.linalg.eigh(Z); w=np.maximum(w,0); keep=w>1e-15*max(w.max(),1e-300)
            self.fac.append(V[:,keep]*np.sqrt(w[keep]))
    def verify(self):
        """exact arithmetic. Returns a rational U with |g| <= U."""
        P={}
        for (name,M),L in zip(self.blocks,self.fac):
            Li=[[int(round(t*SC)) for t in row] for row in L.tolist()]
            n=len(Li)
            for i in range(n):
                for j in range(i,n):
                    g=sum(a*b for a,b in zip(Li[i],Li[j]))
                    if g==0: continue
                    g=Fr(g*(1 if i==j else 2),SC*SC)
                    for m,v in M[i][j].items():
                        m=red(m)
                        if m is not None: P[m]=P.get(m,0)+g*v
        self.U0=P.pop((0,0,0,0)); P[(0,0,1,0)]=P.get((0,0,1,0),0)+1
        self.res=sum(abs(v) for v in P.values())
        return self.U0+self.res
def bound(d,delta,k,ce,tol=1e-9,verbose=False):
    R=Rel(d,delta,k,ce); R.solve(tol,verbose); U=R.verify()
    return U,R
if __name__=='__main__':
    d=int(sys.argv[1]);k=int(sys.argv[2]);ce=int(sys.argv[3]);vb=int(sys.argv[4])
    for dl in sys.argv[5:]:
        t=time.time(); U,R=bound(d,Fr(dl),k,ce,verbose=bool(vb))
        print('d',d,'delta',dl,'k',k,'ce',ce,'U0 %.6f'%float(R.U0),'rigorous %.6f'%float(U),'res %.1e'%float(R.res),R.status,'solve %.1fs total %.1fs'%(R.time,time.time()-t),'U/D %.5f'%(float(U)/sqrt(2*(1+float(Fr(dl))))),flush=True)
