# Curated by Paata Ivanisvili
# Remark 2.2: walk on the cycle {1..M,-1..-M}, pi(x) = beta^|x|, odd functions; min of I_p(f)/d over T_d (odd part), low modes sin(x theta_j) removed with high precision
import numpy as np, mpmath as mp, sys
from scipy.optimize import minimize
b,p,th0=9.,4.,1.2; d=1+b-2*np.sqrt(b)*np.cos(th0); lp=1+b-b**(1/p)-b**(1-1/p); print('d = %.4f, limit of the quotient <= %.4f'%(d,lp/d)); rng=np.random.default_rng(0)
for M in (12,24,48,96,160):
    mp.mp.dps=int(40+M*np.log10(b)*.5); low=[j for j in range(1,M+1) if 1+b-2*np.sqrt(b)*np.cos(np.pi*j/(M+1))<d]; O=[]
    for j in low:
        v=[mp.mpf(b)**(x*(mp.mpf(1)/2-1/mp.mpf(p)))*mp.sin(mp.pi*j*x/(M+1)) for x in range(1,M+1)]
        for _ in range(2):
            n=mp.sqrt(mp.fdot(v,v)); v=[a/n for a in v]
            for o in O: c=mp.fdot(o,v); v=[a-c*q for a,q in zip(v,o)]
        n=mp.sqrt(mp.fdot(v,v)); O.append([a/n for a in v])
    Om=np.array([[float(a) for a in o] for o in O]); w,V=np.linalg.eigh(np.eye(M)-Om.T @ Om); B=V[:,w>.5]; A=np.diag(np.full(M,1+b))-np.diag(np.full(M-1,b*b**(-1/p)),1)-np.diag(np.full(M-1,b**(1/p)),-1)
    def ob(c): v=B @ c; a=abs(v); S=(a**p).sum(); vp=a**(p-2)*v; Av=A @ v; E=vp @ Av; g=(p-1)*a**(p-2)*Av+A.T @ vp; return E/S/d,B.T @ (g/S-E/S**2*p*vp)/d
    best=9
    for i in range(10):
        x=np.arange(1,M+1); L=rng.uniform(3,max(5,.6*M)); v0=np.where(x<L,np.sin(np.pi*x/L),0) if i<8 else rng.normal(size=M); best=min(best,minimize(ob,B.T @ v0,jac=True,method='L-BFGS-B',options=dict(maxiter=20000,maxfun=40000,ftol=1e-15,gtol=1e-12)).fun)
    print('M %d: %.3f'%(M,best),flush=True)
