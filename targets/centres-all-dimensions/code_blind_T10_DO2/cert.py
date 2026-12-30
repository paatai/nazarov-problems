# Curated by Paata Ivanisvili
"""Rigorous upper bounds for |g| (K in R^d convex, circumball = unit ball, (diam K)^2 <= 2(1+delta)).
The SDP solver only proposes data; the bound is verified afterwards in exact rational arithmetic.
Variables: u=<x,p>, c=<p,e>, s=<x,e>, r=|x|^2 (p a contact point, e=g/|g|)."""
import numpy as np, scipy.sparse as sp, clarabel, time, sys
from fractions import Fraction as Fr
from math import sqrt
SC=2**44
def padd(p,q,t=1):
    r=dict(p)
    for k,v in q.items():
        r[k]=r.get(k,0)+t*v
    return {k:v for k,v in r.items() if v!=0}
def pmul(p,q):
    r={}
    for k,v in p.items():
        for l,w in q.items():
            m=(k[0]+l[0],k[1]+l[1],k[2]+l[2],k[3]+l[3])
            r[m]=r.get(m,0)+v*w
    return {k:v for k,v in r.items() if v!=0}
def der(p,i):
    r={}
    for k,v in p.items():
        if k[i]>0:
            l=list(k); l[i]-=1; r[tuple(l)]=r.get(tuple(l),0)+v*k[i]
    return r
one={(0,0,0,0):Fr(1)}; Uu={(1,0,0,0):Fr(1)}; Cc={(0,1,0,0):Fr(1)}; Ss={(0,0,1,0):Fr(1)}; Rr={(0,0,0,1):Fr(1)}
def LF(F,d):
    # div((x-p)F) = d F + (u-1)F_u + (s-c)F_s + 2(r-u)F_r
    out={k:d*v for k,v in F.items()}
    out=padd(out,pmul(padd(Uu,one,-1),der(F,0)))
    out=padd(out,pmul(padd(Ss,Cc,-1),der(F,2)))
    out=padd(out,pmul(padd(Rr,Uu,-1),der(F,3)),2)
    return out
def basis(k,ce):
    if k<0: return []
    return [(u,c,s,r) for r in range(k//2+1) for u in range(k-2*r+1) for s in range(k-2*r-u+1) for c in range(ce+1)]
class Rel:
    def __init__(self,d,delta,k,ce):
        self.d=d; self.delta=delta=Fr(delta); self.k=k; self.ce=ce
        Y=padd(one,Rr,-1); ell={(1,0,0,0):Fr(1),(0,0,0,0):delta+Fr(1,2),(0,0,0,1):Fr(-1,2)}; Yell=pmul(Y,ell)
        self.blocks=[]
        def loc(name,g,bas,op=None):
            if not bas: return
            n=len(bas); M=[[None]*n for _ in range(n)]
            for i in range(n):
                for j in range(i,n):
                    p=pmul(g,{tuple(bas[i][t]+bas[j][t] for t in range(4)):Fr(1)})
                    M[i][j]=op(p) if op else p
            self.blocks.append((name,M))
        op=lambda p: LF(p,d)
        loc('F1',one,basis(k,ce),op); loc('FY',Y,basis(k-1,ce),op); loc('Fl',ell,basis(k-1,ce),op); loc('FYl',Yell,basis(k-2,ce),op)
        cq=ce+1
        loc('Q1',one,basis(k,cq)); loc('QY',Y,basis(k-1,cq)); loc('Ql',ell,basis(k-1,cq)); loc('QYl',Yell,basis(k-2,cq))
        def locmat(name,W,bases,g):
            idx=[(q,b) for q in range(2) for b in bases[q]]
            if not idx: return
            n=len(idx); M=[[None]*n for _ in range(n)]
            for i in range(n):
                for j in range(i,n):
                    M[i][j]=pmul(pmul(W[idx[i][0]][idx[j][0]],{tuple(idx[i][1][t]+idx[j][1][t] for t in range(4)):Fr(1)}),g)
            self.blocks.append((name,M))
        W01={(1,0,0,0):Fr(1),(0,1,1,0):Fr(-1)}
        W=[[{(0,0,0,1):Fr(1),(0,0,2,0):Fr(-1)},W01],[W01,{(0,0,0,0):Fr(1),(0,2,0,0):Fr(-1)}]]
        locmat('W',W,[basis(k-1,cq),basis(k,cq-1)],one); locmat('WY',W,[basis(k-2,cq),basis(k-1,cq-1)],Y)
        C01={(0,0,1,0):delta,(1,1,0,0):Fr(-1)}
        CC=[[{(0,0,0,1):delta,(2,0,0,0):Fr(-1)},C01],[C01,{(0,0,0,0):delta,(0,2,0,0):Fr(-1)}]]
        bsr=lambda k:[(0,0,s,r) for r in range(k//2+1) for s in range(k-2*r+1)] if k>=0 else []
        locmat('C',CC,[bsr(k-1),bsr(k)],one); locmat('CY',CC,[bsr(k-2),bsr(k-1)],Y)
        self.eq=[]
        for r in range(k+1):
            for s in range(2*k-2*r+1):
                if s+2*r+1<=2*k: self.eq.append({(1,0,s,r):Fr(1)})
                self.eq.append({(0,1,s,r):Fr(1)})
        for a in range(2*ce+2): self.eq.append({(1,a,0,0):Fr(1),(0,a+1,1,0):Fr(-1)})
    def solve(self,tol=1e-8,verbose=False):
        mons={(0,0,0,0):0}
        def idx(m): return mons.setdefault(m,len(mons))
        rows=[0];cols=[0];vals=[1.0];b=[1.0];nr=1
        for e in self.eq:
            for m,v in e.items(): rows.append(nr);cols.append(idx(m));vals.append(float(v))
            b.append(0.0);nr+=1
        cones=[clarabel.ZeroConeT(nr)]; sizes=[]
        r2=sqrt(2)
        for name,M in self.blocks:
            n=len(M); sizes.append(n)
            for j in range(n):
                for i in range(j+1):
                    f=1.0 if i==j else r2
                    for m,v in M[i][j].items(): rows.append(nr);cols.append(idx(m));vals.append(-f*float(v))
                    b.append(0.0);nr+=1
            cones.append(clarabel.PSDTriangleConeT(n))
        nv=len(mons); A=sp.csc_matrix((vals,(rows,cols)),shape=(nr,nv))
        q=np.zeros(nv); q[idx((0,0,1,0))]=-1.0
        st=clarabel.DefaultSettings(); st.verbose=verbose; st.tol_gap_abs=tol; st.tol_gap_rel=tol; st.tol_feas=tol; st.max_iter=80
        t=time.time(); sol=clarabel.DefaultSolver(sp.csc_matrix((nv,nv)),q,A,np.array(b),cones,st).solve()
        z=np.array(sol.z); self.status=str(sol.status); self.time=time.time()-t; self.sizes=sizes
        self.U0=z[0]; self.zeq=z[1:1+len(self.eq)]; pos=1+len(self.eq); self.Z=[]
        for n in sizes:
            N=n*(n+1)//2; v=z[pos:pos+N]; pos+=N; Z=np.zeros((n,n)); t_=0
            for j in range(n):
                for i in range(j+1):
                    Z[i,j]=Z[j,i]=v[t_] if i==j else v[t_]/r2
                    t_+=1
            self.Z.append(Z)
        self.fac=[]
        for Z in self.Z:
            w,V=np.linalg.eigh(Z); w=np.maximum(w,0); keep=w>1e-14*max(w.max(),1e-300)
            self.fac.append(V[:,keep]*np.sqrt(w[keep]))
        return self.U0
    def verify(self):
        """exact: P = sum <L L^T, M> - sum z_eq e  (nonnegative in the mean); P = U0 - s + res; returns U0+|res|_1 (Fraction)"""
        P={}
        for (name,M),L in zip(self.blocks,self.fac):
            Li=[[int(round(t*SC)) for t in row] for row in L.tolist()]
            n=len(Li)
            for i in range(n):
                for j in range(i,n):
                    g=sum(a*b for a,b in zip(Li[i],Li[j]))
                    if g==0: continue
                    g=Fr(g*(1 if i==j else 2),SC*SC)
                    for m,v in M[i][j].items(): P[m]=P.get(m,0)+g*v
        for e,z in zip(self.eq,self.zeq):
            z=Fr(float(z))
            for m,v in e.items(): P[m]=P.get(m,0)-z*v
        U0=Fr(float(self.U0))
        P[(0,0,0,0)]=P.get((0,0,0,0),0)-U0
        P[(0,0,1,0)]=P.get((0,0,1,0),0)+1
        self.res=sum(abs(v) for v in P.values())
        return U0+self.res
def bound(d,delta,k,ce,tol=1e-8):
    R=Rel(d,delta,k,ce); R.solve(tol); U=R.verify()
    return U,R
if __name__=='__main__':
    d=int(sys.argv[1]);k=int(sys.argv[2]);ce=int(sys.argv[3])
    for dl in sys.argv[4:]:
        t=time.time(); U,R=bound(d,Fr(dl),k,ce)
        print('d',d,'delta',dl,'k',k,'ce',ce,'solver %.6f'%R.U0,'rigorous %.6f'%float(U),'res %.1e'%float(R.res),R.status,'solve %.1fs total %.1fs'%(R.time,time.time()-t),'U/D %.5f'%(float(U)/sqrt(2*(1+float(Fr(dl))))),flush=True)
