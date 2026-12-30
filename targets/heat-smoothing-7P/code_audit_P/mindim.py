# Curated by Paata Ivanisvili
# f=x1...xm, symmetric u>=0 on {-1,1}^m, best v: maximize log||P(f (P u)^a)|| - a log||u|| + m s ; start from u=S^2-like functions
import numpy as np
from scipy.optimize import minimize
from math import comb
def kraw(d):
    J=np.zeros((d+1,d+1))
    for i in range(d): J[i,i+1]=J[i+1,i]=-0.5*np.sqrt((i+1)*(d-i))
    J+=np.eye(d+1)*d/2; w,V=np.linalg.eigh(J); return np.sqrt(np.array([comb(d,k) for k in range(d+1)])/2.0**d),V,np.round(w)
rng=np.random.default_rng(0)
for p in (3,4,8):
    a=1-2/p
    for m in (3,4,5,6,7,8,9,10,11,12):
        sp,V,lam=kraw(m); f=(-1.0)**np.arange(m+1); S=m-2*np.arange(m+1); best=(-1e9,)
        for rho in (0.1,0.2,0.35,0.5):
            s=-np.log(rho); E=V*np.exp(-s*lam) @ V.T
            # f*g transforms level j -> m-j : P(f g) = rho^m f * (P_{-s} g)
            Einv=V*np.exp(s*lam) @ V.T
            def fun(w):
                ut=w*w; U=np.maximum(E @ ut/sp,1e-300); G=U**a*sp; H=Einv @ G; q=H @ H; c=(Einv @ H)*a*G/(U*sp); g=(E @ c/q-a*ut/(ut @ ut))*2*w
                return -(0.5*np.log(q)-0.5*a*np.log(ut @ ut)),-g
            st=[np.sqrt(np.abs(S.astype(float))**k*sp+1e-6) for k in (1,2,3,4)]+[np.sqrt((1-np.cos(t*S))*sp+1e-6) for t in (.3,.6,.9)]+[np.sqrt((1+np.cos(t*S))*sp+1e-6) for t in (.6,.9)]+[np.sqrt(np.abs(rng.normal(size=m+1))*sp+1e-9) for _ in range(12)]
            for w0 in st:
                r=minimize(fun,w0,jac=True,method='L-BFGS-B',options=dict(maxiter=4000,ftol=1e-15,gtol=1e-11))
                if -r.fun>best[0]: best=(-r.fun,rho,r.x**2/sp)
        u=best[2]; print("p=%d m=%2d  max of M+m*sigma >= %.5f at rho=%.2f  u by k: %s"%(p,m,best[0],best[1],np.round(u/u.max(),3)),flush=True)
