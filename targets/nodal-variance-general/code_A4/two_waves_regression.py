# Curated by Paata Ivanisvili
# Sharper numerical test (evidence only) of constructor_A4.md, Theorems 15 and 20(c), m=2. By the theorems
#   N_R - E N_R = - D * E_1 + D * E_lam + o(R^{3/2}),  E_k = int_{square} (G_k^2 - 1) dx,  D = s(1-s) nu'(s) = d nu / d log(s/(1-s)).
# Regression of N_R on (E_1, E_lam); comparison of the two slopes with -D, +D, where D is measured by a finite difference in s.
import os, sys, time
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
from scipy.special import j0
from two_waves import wave, count
lam=float(sys.argv[1]); h=float(sys.argv[2]); rng=np.random.default_rng(int(sys.argv[3])); s=float(sys.argv[4]); ds=0.15
sp,sm=[1/(1+np.exp(-(np.log(s/(1-s))+d))) for d in (ds,-ds)]
def dbl(k,R):   # int int_{square^2} J_0(k|x-y|)^2 dx dy by a fine midpoint rule in the difference variable
    n=1200; u=(np.arange(n)+.5)*R/n; X,Y=np.meshgrid(u,u); return 4*np.sum(j0(k*np.hypot(X,Y))**2*(R-X)*(R-Y))*(R/n)**2
for a in sys.argv[5:]:
    R,ns=map(int,a.split(':')); n=int(R/h); A=(n*h)**2; rows=[]; t0=time.time()
    for _ in range(ns):
        g1,g2=wave(rng,1.0,n,h,1)[0],wave(rng,lam,n,h,1)[0]
        N=count(np.sqrt(1-s)*g1+np.sqrt(s)*g2); d=(count(np.sqrt(1-sp)*g1+np.sqrt(sp)*g2)-count(np.sqrt(1-sm)*g1+np.sqrt(sm)*g2))/(2*ds)
        rows.append((N,(g1**2-1).sum()*h*h,(g2**2-1).sum()*h*h,d))
    M=np.array(rows); X=np.c_[np.ones(ns),M[:,1],M[:,2]]; b,_,_,_=np.linalg.lstsq(X,M[:,0],rcond=None); res=M[:,0]-X@b
    sig2=res@res/(ns-3); se=np.sqrt(np.diag(np.linalg.inv(X.T@X))*sig2); D=M[:,3].mean()/A; seD=M[:,3].std()/A/np.sqrt(ns); L=n*h
    I1,I2=dbl(1.0,L),dbl(lam,L); V=M[:,0].var(ddof=1)
    print("s=%.2f R=%d samples=%d | D=%.5f(%.5f) slope on E_1=%.5f(%.5f) slope on E_lam=%.5f(%.5f) | Var N/R^2=%.4f(+-%.0f%%) predicted leading 2D^2(I1+I2)/R^2=%.4f residual Var/R^2=%.4f | Var E_1/(2 I1)=%.2f Var E_lam/(2 I2)=%.2f | %.0fs"%(s,R,ns,D,seD,b[1],se[1],b[2],se[2],V/A,100*np.sqrt(2/(ns-1)),2*D*D*(I1+I2)/A,sig2/A,M[:,1].var(ddof=1)/(2*I1),M[:,2].var(ddof=1)/(2*I2),time.time()-t0),flush=True)
