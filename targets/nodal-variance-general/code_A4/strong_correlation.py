# Curated by Paata Ivanisvili
# Numerical test (evidence only) of constructor_A4.md, Theorem 22(a), m=2, level 0: for K(x) ~ |x|^{-alpha}
#   N_R - E N_R = (1/2) nu''(0) * int (F^2-K(0)) + smaller terms (nu'(0)=0 for the nodal set).
# Regression of the number N_R of nodal components in a square on int F and int (F^2-1); nu''(0) is measured independently by shifting the
# level: ( N_R(F+z)+N_R(F-z)-2N_R(F) )/z^2 / area. Field: periodic, spectral density |xi|^{alpha-2} exp(-|xi|^2) on a torus 2 times larger.
import os, sys, time
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
from two_waves import count
al=float(sys.argv[1]); rng=np.random.default_rng(int(sys.argv[2])); h=0.4; z=0.25
for a in sys.argv[3:]:
    n,ns=map(int,a.split(':')); N=2*n; k=2*np.pi*np.fft.fftfreq(N,h); kx,ky=np.meshgrid(k,k,indexing='ij'); r=np.hypot(kx,ky); r[0,0]=1
    s=r**(al-2)*np.exp(-r**2); s[0,0]=0; s/=s.sum(); amp=np.sqrt(s)*N; A=(n*h)**2; rows=[]; t0=time.time()
    for _ in range(ns):
        f=np.real(np.fft.ifft2(np.fft.fft2(rng.standard_normal((N,N)))*amp))[:n,:n]
        c0,cp,cm=count(f),count(f+z),count(f-z)
        rows.append((c0,f.sum()*h*h,(f**2-1).sum()*h*h,(cp+cm-2*c0)/z**2))
    M=np.array(rows); X=np.c_[np.ones(ns),M[:,1],M[:,2]]; b,_,_,_=np.linalg.lstsq(X,M[:,0],rcond=None); res=M[:,0]-X@b; sig2=res@res/(ns-3)
    se=np.sqrt(np.diag(np.linalg.inv(X.T@X))*sig2); d2=M[:,3]/A; V=M[:,0].var(ddof=1); g=(M[:,2]-M[:,2].mean())/M[:,2].std()
    print("alpha=%.2f R=%.0f samples=%d EN/R^2=%.5f | half nu''(0)=%.5f(%.5f) slope on int(F^2-1)=%.5f(%.5f) slope on int F=%.5f(%.5f) | Var N/R^2=%.4f explained by int(F^2-1): %.4f residual %.4f | skewness of int(F^2-1) %.2f | %.0fs"%(al,n*h,ns,M[:,0].mean()/A,d2.mean()/2,d2.std()/2/np.sqrt(ns),b[2],se[2],b[1],se[1],V/A,b[2]**2*M[:,2].var(ddof=1)/A,sig2/A,(g**3).mean(),time.time()-t0),flush=True)
