# Curated by Paata Ivanisvili
# Numerical test (evidence only) of constructor_A4.md, Theorem 22(b) and (9.11): phi(xi) -> phi(0) = nu''(0) as xi -> 0, m=2, nodal level.
# F = sqrt(1-p) S + sqrt(p) W, S: spectral measure uniform on the ring 0.7<=|xi|<=1 (small components), W: slow part with spectral density
# |xi|^{alpha-2} on |xi|<=q (alpha=0.5, K(x) ~ |x|^{-1/2}). Regression of the number N_R of nodal components on int W, int (W^2-1), int (S^2-1).
# Prediction for the slope on p*int(W^2-1): (1/2) nu''(0), where nu''(0) is measured by shifting the level of the same field (z small).
import os, sys, time
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
from two_waves import count
p=float(sys.argv[1]); q=float(sys.argv[2]); rng=np.random.default_rng(int(sys.argv[3])); al=0.5; h=0.5; z=0.3
def amp(s,N): s=s/s.sum(); return np.sqrt(s)*N
for a in sys.argv[4:]:
    n,ns=map(int,a.split(':')); N=2*n; k=2*np.pi*np.fft.fftfreq(N,h); kx,ky=np.meshgrid(k,k,indexing='ij'); r=np.hypot(kx,ky); r0=r.copy(); r[0,0]=1
    aS=amp(((r0>=0.7)&(r0<=1)).astype(float),N); sl=np.where((r0>0)&(r0<=q),r**(al-2),0.0); aW=amp(sl,N); A=(n*h)**2; rows=[]; t0=time.time()
    for _ in range(ns):
        g=lambda am: np.real(np.fft.ifft2(np.fft.fft2(rng.standard_normal((N,N)))*am))[:n,:n]
        S,W=g(aS),g(aW); f=np.sqrt(1-p)*S+np.sqrt(p)*W
        c0,cp,cm=count(f),count(f+z),count(f-z)
        rows.append((c0,W.sum()*h*h*np.sqrt(p),p*(W**2-1).sum()*h*h,(1-p)*(S**2-1).sum()*h*h,(cp+cm-2*c0)/z**2,(cp-cm)/(2*z)))
    M=np.array(rows); X=np.c_[np.ones(ns),M[:,1:4]]; b,_,_,_=np.linalg.lstsq(X,M[:,0],rcond=None); res=M[:,0]-X@b; sig2=res@res/(ns-4)
    se=np.sqrt(np.diag(np.linalg.inv(X.T@X))*sig2); d2=M[:,4]/A; V=M[:,0].var(ddof=1)
    print("p=%.2f q=%.2f R=%.0f samples=%d EN/R^2=%.5f | half nu''(0)=%.5f(%.5f) slope on slow quadratic=%.5f(%.5f) on int W=%.5f(%.5f) on fast quadratic=%.5f(%.5f) | Var N/R^2=%.4f, by slow quadratic part %.4f, residual %.4f | %.0fs"%(p,q,n*h,ns,M[:,0].mean()/A,d2.mean()/2,d2.std()/2/np.sqrt(ns),b[2],se[2],b[1],se[1],b[3],se[3],V/A,b[2]**2*M[:,2].var(ddof=1)/A,sig2/A,time.time()-t0),flush=True)
