# Curated by Paata Ivanisvili
# Numerical test (evidence only) of constructor_A4.md, Theorem 22(b), m=2, level 0: for K(x) ~ |x|^{-alpha}
#   N_R - E N_R = (1/2) nu''(0) * int (F^2-K(0)) + smaller terms (nu'(0)=0 for the nodal set).
# Field: periodic, spectral density |xi|^{alpha-2} exp(-|xi|^2) on a torus 2 times larger than the window; mesh h=0.4, side R=n*h.
# nu''(0) is measured by shifting the level: ( N_R(F+z)+N_R(F-z)-2N_R(F) )/z^2 / area.
# Regression 1: N_R on int F and int (F^2-1). The slope is half a weighted mean of phi over ALL frequencies, and int phi dmu = 0 at level 0,
#   so phi<0 at high frequencies; their weight decreases only like 1/R.
# Regression 2: F = F_l + F_h, F_l the part with |xi|<=q; N_R on int F, int F_l^2, int F_h^2, int F_l F_h. Prediction for the slope on
#   int F_l^2: (1/2) nu''(0) in the limit q -> 0.
# usage: strong_correlation.py alpha q seed n:samples ...
import os, sys, time
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
from two_waves import count
al=float(sys.argv[1]); q=float(sys.argv[2]); rng=np.random.default_rng(int(sys.argv[3])); h=0.4; z=0.25
def fit(X,y):
    X=np.c_[np.ones(len(y)),X]; b=np.linalg.lstsq(X,y,rcond=None)[0]; r=y-X@b; s2=r@r/(len(y)-X.shape[1])
    return b,np.sqrt(np.diag(np.linalg.inv(X.T@X))*s2),s2
for a in sys.argv[4:]:
    n,ns=map(int,a.split(':')); N=2*n; k=2*np.pi*np.fft.fftfreq(N,h); kx,ky=np.meshgrid(k,k,indexing='ij'); r=np.hypot(kx,ky); r[0,0]=1
    s=r**(al-2)*np.exp(-r**2); s[0,0]=0; s/=s.sum(); amp=np.sqrt(s)*N; low=(r<=q); low[0,0]=False; pl=s[low].sum(); A=(n*h)**2; rows=[]; t0=time.time()
    for _ in range(ns):
        w=np.fft.fft2(rng.standard_normal((N,N)))*amp
        f=np.real(np.fft.ifft2(w))[:n,:n]; g=np.real(np.fft.ifft2(w*low))[:n,:n]; u=f-g
        c0,cp,cm=count(f),count(f+z),count(f-z)
        rows.append((c0,f.sum()*h*h,(f**2-1).sum()*h*h,(g**2-pl).sum()*h*h,(u**2-1+pl).sum()*h*h,(g*u).sum()*h*h,(cp+cm-2*c0)/z**2))
    M=np.array(rows); y=M[:,0]; d2=M[:,6]/A
    b1,e1,s1=fit(M[:,[1,2]],y); b2,e2,s2=fit(M[:,[1,3,4,5]],y)
    print("alpha=%.2f R=%.0f samples=%d EN/R^2=%.5f Var N/R^2=%.4f | half nu''(0)=%.5f(%.5f) | reg1: int F %.5f(%.5f), int(F^2-1) %.5f(%.5f) | reg2 (q=%.3f, variance of F_l %.2f): int F %.5f(%.5f), F_l^2 %.5f(%.5f), F_h^2 %.5f(%.5f), F_l F_h %.5f(%.5f); part of Var N/R^2 by F_l^2 %.4f, residual %.4f | %.0fs"%(
        al,n*h,ns,y.mean()/A,y.var(ddof=1)/A,d2.mean()/2,d2.std()/2/np.sqrt(ns),b1[1],e1[1],b1[2],e1[2],q,pl,b2[1],e2[1],b2[2],e2[2],b2[3],e2[3],b2[4],e2[4],b2[2]**2*M[:,3].var(ddof=1)/A,s2/A,time.time()-t0),flush=True)
