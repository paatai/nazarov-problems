"""Curated by Paata Ivanisvili.
Hostile test of Theorem 22(b) and (9.11) at the nodal level (evidence only), m=2, spectral density |xi|^(alpha-2) exp(-|xi|^2) on a torus of side 2R (zero mode
removed), window = square of side R, mesh 0.5, triangular (self-dual) connectivity.  Regressors: int F_l^2 (|xi|<=q), int F_h^2, int F_l F_h, int F.
Prediction: slope on int(F_l^2 - E) -> (1/2) nu''(0) as q -> 0, R -> infinity.  nu''(0)/2 is measured by level shifts and phi/2 at wave length w by an added wave, with the
same samples.  Errors: batches (robust against heavy tails), given in brackets.   usage: alpha q R samples seed w"""
import os
os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"
import sys, numpy as np
from scipy import ndimage, fft
al,q,R,ns,seed,wl=float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6])
h=0.5; n=int(round(R/h)); N=2*n; rng=np.random.default_rng(seed); z=0.3
k=2*np.pi*np.fft.fftfreq(N,h); kr=2*np.pi*np.fft.rfftfreq(N,h); r=np.hypot(*np.meshgrid(k,kr,indexing='ij')); r[0,0]=1
full=np.hypot(*np.meshgrid(k,k,indexing='ij')); full[0,0]=1; sf=full**(al-2)*np.exp(-full**2); sf[0,0]=0; tot=sf.sum()
s=r**(al-2)*np.exp(-r**2)/tot; s[0,0]=0; amp=np.sqrt(s)*N; low=(r<=q); low[0,0]=False; pl=sf[(full<=q)].sum()/tot
TRI=np.array([[1,1,0],[1,1,1],[0,1,1]])
def count(F):
    t=0
    for P in (F>0,F<=0):
        L,m=ndimage.label(P,structure=TRI); e=np.unique(np.concatenate([L[0],L[-1],L[:,0],L[:,-1]])); t+=m-np.count_nonzero(e)
    return t
x=(np.arange(n)*h)[:,None]; rows=[]
for i in range(ns):
    W=fft.rfft2(rng.standard_normal((N,N)))*amp
    f=fft.irfft2(W,s=(N,N))[:n,:n]; g=fft.irfft2(W*low,s=(N,N))[:n,:n]; u=f-g; c0=count(f)
    wv=z*np.sqrt(2)*np.cos(2*np.pi*x/wl+rng.uniform(0,2*np.pi))
    rows.append((c0,(g*g-pl).sum()*h*h,(u*u-1+pl).sum()*h*h,(g*u).sum()*h*h,f.sum()*h*h,(f*f-1).sum()*h*h,
                 (count(f+z)+count(f-z)-2*c0)/(2*z*z*R*R),(count(f+wv)+count(f-wv)-2*c0)/(2*z*z*R*R)))
M=np.array(rows)
def est(M):
    X=np.c_[np.ones(len(M)),M[:,1:5]]; b=np.linalg.lstsq(X,M[:,0],rcond=None)[0]; X1=np.c_[np.ones(len(M)),M[:,4:6]]; b1=np.linalg.lstsq(X1,M[:,0],rcond=None)[0]
    return np.array([M[:,6].mean(),M[:,7].mean(),b[1],b[2],b[4],b1[2],M[:,0].var(ddof=1)/R**2])
e=est(M); B=20; idx=np.arange(ns)*B//ns; jk=np.array([est(M[idx!=j]) for j in range(B)]); se=np.sqrt((B-1)/B*((jk-jk.mean(0))**2).sum(0))
print("alpha=%.2f R=%g samples=%d, Var F_l=%.2f (q=%g): nu''/2=%.5f(%.5f)  phi/2 at w=%g: %.5f(%.5f)  slope F_l^2=%.5f(%.5f)  slope F_h^2=%.5f(%.5f)  slope int F=%.5f(%.5f)  slope F^2 (full)=%.5f(%.5f)  Var N/R^2=%.4f(%.4f)"
 %(al,R,ns,pl,q,e[0],se[0],wl,e[1],se[1],e[2],se[2],e[3],se[3],e[4],se[4],e[5],se[5],e[6],se[6]),flush=True)
