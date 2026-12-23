# Curated by Paata Ivanisvili
"""Finite d, full class K=0: coefficients of (X'+e+c)^k P(X_{l0}+X',e) >=0; for l<l0 coefficients of (e+c)^k P(X_l,e) >=0."""
import sys,time,json
from coefpos import *
def mulp(p,k,c):
    """multiply dict polynomial in (i,j) by (X+e+c)^k"""
    for _ in range(k):
        r={}
        for (i,j),v in p.items():
            r[(i+1,j)]=r.get((i+1,j),0)+v; r[(i,j+1)]=r.get((i,j+1),0)+v; r[(i,j)]=r.get((i,j),0)+c*v
        p=r
    return p
def scaled(ps,D):
    """X=D X', e=D e' : coefficients scaled, as floats relative (exact Fractions kept)"""
    return [{(i,j):c*D**(i+j) for (i,j),c in p.items()} for p in ps]
def build2(H,d,F,l0,k,c,ps=None):
    ps=ps or polys_fd(H,d,F); D=Fr(d*d,4); A=[]
    sh=[mulp(q,k,c) for q in scaled([shift(p,Xl(l0,d)) for p in ps],D)]; keys=sorted(set(kk for p in sh for kk in p))
    for kk in keys: A.append([p.get(kk,Fr(0)) for p in sh])
    for l in range(l0):
        X=Xl(l,d); un=[]
        for p in ps:
            q={}
            for (i,j),v in p.items(): q[(0,j)]=q.get((0,j),0)+v*X**i*D**j
            for _ in range(k):
                r={}
                for (a,j),v in q.items(): r[(0,j+1)]=r.get((0,j+1),0)+v; r[(0,j)]=r.get((0,j),0)+c*v
                q=r
            un.append(q)
        for kk in sorted(set(kk for q in un for kk in q)): A.append([q.get(kk,Fr(0)) for q in un])
    return ps,A
if __name__=="__main__":
    T=time.time(); l0=int(sys.argv[1])
    for spec in sys.argv[2:]:
        H,ds,kc=spec.split(':'); H=int(H); F=nullspace_forms(H,0)
        for d in eval(ds):
            ps=polys_fd(H,d,F)
            for k,c in eval(kc):
                _,A=build2(H,d,F,l0,k,Fr(c),ps); v,cf=solve(A); print("s=%d d=%d m=%d l0=%d k=%d c=%s rows %d margin %s (%.0fs)"%(2*H-1,d,d-2*H+1,l0,k,c,len(A),None if v is None else '%.4g'%v,time.time()-T),flush=True)
