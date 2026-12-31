# Curated by Paata Ivanisvili
# delta(S,tT) = smallest eigenvalue of 1 - P_S P_{tT} P_S by inverse iteration in high precision; slope of log(1/delta).
import sys, time
import numpy as np
from flint import ctx, arb, acb, acb_mat, arb_poly, fmpq
from martin import Martin
ctx.prec=260
def gl(n):
    out=[]
    for k in range(n):
        x,w=arb.legendre_p_root(n,k,weight=True); out.append((x.mid(),w.mid()))
    return out
cache={}
def nodes(n):
    if n not in cache: cache[n]=gl(n)
    return cache[n]
def logdelta(S,T,t):
    xs=[];ws=[]; hull=max(b for a,b in T)-min(a for a,b in T)
    for a,b in S:
        a=arb(a);b=arb(b); L=float(b-a); n=int(24+2.2*np.pi*t*hull*L/2+30*min(1,L*3)); 
        for x,w in nodes(n): xs.append(((a+b)/2+(b-a)/2*x).mid()); ws.append(((b-a)/2*w).sqrt().mid())
    n=len(xs); pi=arb.pi(); M=[[None]*n for _ in range(n)]
    Tt=[((arb(a)+arb(b))/2*t,(arb(b)-arb(a))*t) for a,b in T]
    for i in range(n):
        for j in range(i,n):
            u=xs[i]-xs[j]; s=acb(0)
            for c,l in Tt:
                k=l if i==j else (pi*l*u).sin()/(pi*u)
                s+=acb(0,2*pi*c*u).exp()*k
            v=-s*ws[i]*ws[j]; v=acb(v.real.mid(),v.imag.mid())
            if i==j: M[i][i]=acb(1)+v
            else: M[i][j]=v; M[j][i]=v.conjugate()
    A=acb_mat(M); rng=np.random.default_rng(0); y=acb_mat([[acb(float(rng.normal()),float(rng.normal()))] for _ in range(n)]); lam=None
    I=A.solve(acb_mat([[acb(1) if i==j else acb(0) for j in range(n)] for i in range(n)])) if False else None
    for it in range(40):
        z=A.solve(y,nonstop=True) if True else None
        nz=sum((z[i,0].real**2+z[i,0].imag**2 for i in range(n)),arb(0)).sqrt().mid(); ny=sum((y[i,0].real**2+y[i,0].imag**2 for i in range(n)),arb(0)).sqrt().mid()
        new=float((nz/ny).log()); y=acb_mat([[acb((z[i,0].real/nz).mid(),(z[i,0].imag/nz).mid())] for i in range(n)])
        if lam is not None and abs(new-lam)<1e-7: break
        lam=new
    return new
def slope(S,T,t1,t2):
    a=logdelta(S,T,t1); b=logdelta(S,T,t2); return (b-a+.5*np.log(t2/t1))/(np.pi*(t2-t1)),a,b
if __name__=="__main__":
    K=(-.5,.5)
    t0=time.time(); print("K,K  2A ~",slope([K],[K],8,10)[0],time.time()-t0)
