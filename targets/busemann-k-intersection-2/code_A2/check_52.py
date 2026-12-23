# Curated by Paata Ivanisvili
"""Zonal bodies K in R^n (default n=5,k=2).  Normalised: int rho^n dsigma=1.  U=Lambda_k[rho^{n-k}] (ball: U=1).
 a = int |U|^{n/k} dsigma              = |{|F^|>1}| relative to the ball   (KPZ: a<=1 when U>=0)
 b = int (g/g_B)^{-n/beta} dsigma,  g(w)=int rho^{n+beta}|t.w|^beta dsigma(t), beta=n-2k   = |Gamma_beta^o K| relative to the ball
 T2: a^{2k} b^beta <= 1  (Theorem A);   Petty/Lutwak-Zhang: b<=1
 T1: c = int (R[U^2])^n dsigma <= 1 for n=2k+1 (intersection body of I_k K)"""
import numpy as np, sys
from scipy.special import eval_gegenbauer, roots_jacobi
def setup(n,J=60,Q=400):
    lam=(n-2)/2; t,w=roots_jacobi(Q,(n-3)/2,(n-3)/2); w=w/w.sum()
    P=np.array([eval_gegenbauer(2*j,lam,t)/eval_gegenbauer(2*j,lam,1.0) for j in range(J)])
    N=(P**2*w).sum(1)          # ||P_j||^2
    return t,w,P,N
def mult(n,s,J):              # Lambda_s on H_{2j}
    m=np.ones(J)
    for j in range(1,J): m[j]=m[j-1]*(-1)*(2*(j-1)+s)/(2*(j-1)+n-s)
    return m
def fh(n,beta,P,t,w):          # Funk-Hecke eigenvalue of |t|^beta relative to its mean
    e=(P*np.abs(t)**beta*w).sum(1); return e/e[0]
def run(n,k,trials,seed,amp,verbose=False):
    t,w,P,N=setup(n); J=len(P); beta=n-2*k
    mk=mult(n,k,J); m1=mult(n,1,J); e=fh(n,beta,P,t,w)
    ap=lambda f,m: ((P*f*w).sum(1)/N*m)@P
    rng=np.random.default_rng(seed); worst=-9; res=[]
    for T in range(trials):
        if T==0: q=2.5; r=(t**2+(1-t**2)/q**2)**-0.5      # ellipsoid of revolution
        else:
            c=rng.normal(size=8)*amp/np.arange(1,9)**.7; r=np.exp(sum(c[i]*P[i+1] for i in range(8)))
        r=r/((r**n*w).sum())**(1/n)
        U=ap(r**(n-k),mk); a=(np.abs(U)**(n/k)*w).sum()
        g=ap(r**(n+beta),e); b=(np.maximum(g,1e-300)**(-n/beta)*w).sum()
        c1=(np.abs(ap(U**2,m1))**n*w).sum() if n==2*k+1 else np.nan
        val=a**(2*k)*b**beta; res.append((a,b,val,c1,U.min()))
        if verbose or T==0: print('  T=%d a=%.6f b=%.6f a^2k b^beta=%.6f T1=%.6f minU=%.3f'%(T,a,b,val,c1,U.min()))
    R=np.array(res[1:]); pos=R[:,4]>0
    print('n=%d k=%g beta=%g amp=%g: %d bodies, max a^{2k}b^beta=%.5f, max a=%.5f (U>0: %.5f), max b=%.5f, max T1=%s, U>0 in %d'%(
        n,k,beta,amp,len(R),R[:,2].max(),R[:,0].max(),R[pos,0].max() if pos.any() else np.nan,R[:,1].max(),'%.5f'%np.nanmax(R[:,3]) if n==2*k+1 else '-',pos.sum()))
for n,k in ((5,2),(7,3),(9,4),(5,1.8),(7,2.7)):
    for amp in (.15,.4,.8): run(n,k,150,int(100*amp)+n,amp)
