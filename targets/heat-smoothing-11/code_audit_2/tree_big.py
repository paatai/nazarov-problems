# Curated by Paata Ivanisvili
# P4 Remark (a), depth M = 160: smallest k/d found (p = 4), basis of T orthogonalised with 200 bits after the weight pi^{1/p} (double precision is not enough: condition number 2^{M/4})
import numpy as np, flint, sys
from flint import arb_mat, arb, ctx
from thm2_chain import spec
from scipy.optimize import minimize
ctx.prec=320; p=4
def run(M,js):
    n=M+1; y=np.arange(n); pi=2.0**y; W=np.zeros((n,n))
    for i in range(M): W[i,i+1]=W[i+1,i]=2.0**(i+1)
    r2=arb(2).sqrt(); sq=[r2**k for k in range(n)]; w=[arb(2)**(arb(k)*(arb(1)/p-arb(1)/2)) for k in range(n)]
    A=pi[:,None]**(1/p)*(np.diag(W.sum(1))-W)/pi[:,None]/pi[None,:]**(1/p); best=(9,)
    for j in js:                    # eigenvalue number k>=1: 3-2sqrt2 cos(k pi/(M+1)); eigenvector in L2 coordinates sin((i+1)x)-2^{-1/2} sin(i x)
        th=[arb.pi()*k/(M+1) for k in range(j,M+1)]; B=[[((i+1)*t).sin()-(i*t).sin()/r2 for i in range(n)] for t in th]; Q=[]
        for v in B:
            v=[(a*b).mid() for a,b in zip(v,w)]
            for rep in range(2):
                for u in Q:
                    c=sum((a*b for a,b in zip(u,v)),arb(0)).mid(); v=[(a-c*b).mid() for a,b in zip(v,u)]
            s=sum((a*a for a in v),arb(0)).sqrt(); Q.append([(a/s).mid() for a in v])
        Qf=np.array([[float(a) for a in u] for u in Q]).T; AQ=A @ Qf; d=3-2*2**.5*np.cos(j*np.pi/(M+1))
        def fg(c):
            h=Qf @ c; m=abs(h).max(); h=h/m; g=AQ @ c/m; a=h*h; u=a*h; D=(a*a).sum(); q=(u*g).sum()/D; return q,(Qf.T @ (3*a*g+A.T @ u-q*4*u))/D/m
        for Y in (M/8,M/4,M/2,M):
            for s in (0,3): 
                h0=np.where((y>=s)&(y<=s+Y),np.sin(np.pi*(y-s+.5)/(Y+1)),0.); o=minimize(fg,Qf.T @ h0,jac=True,method="L-BFGS-B",options=dict(maxiter=4000,maxfun=8000,maxcor=30,ftol=1e-13)); best=min(best,(o.fun/d,j,d,o.fun))
    print("M",M,"min k/d = %.3f at number %d, d = %.3f, k = %.4f"%best,flush=True)
run(40,range(4,9)); run(80,range(10,17)); run(160,range(22,36,3))
