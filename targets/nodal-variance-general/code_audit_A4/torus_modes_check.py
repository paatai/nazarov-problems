"""Curated by Paata Ivanisvili.
Hostile test of (0.1), (0.4) and (9.11) at the nodal level (evidence only), alpha=1/2, m=2, spectral density |xi|^(-3/2) exp(-|xi|^2) on a torus of side L (zero mode removed).
All nodal domains of the torus are counted, so there is no boundary effect, and by translation invariance the regression coefficient of the count on the square of a
single mode is exactly phi(xi)/2 (derivative of the mean count in the variance of this mode).  Compared with nu''(0)/2 from shifts z of the level, z -> 0.
usage: L samples seed"""
import os
os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np, sys
from scipy import ndimage, fft
al,L,ns,seed=0.5,float(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); h=0.5; N=int(round(L/h)); rng=np.random.default_rng(seed)
k=2*np.pi*np.fft.fftfreq(N,h); kr=2*np.pi*np.fft.rfftfreq(N,h); r=np.hypot(*np.meshgrid(k,kr,indexing='ij')); r[0,0]=1
F2=np.hypot(*np.meshgrid(k,k,indexing='ij')); F2[0,0]=1; sf=F2**(al-2)*np.exp(-F2**2); sf[0,0]=0
s=r**(al-2)*np.exp(-r**2)/sf.sum(); s[0,0]=0; amp=np.sqrt(s)*N; TRI=np.array([[1,1,0],[1,1,1],[0,1,1]])
def count(F):   # domains of both signs on the torus: label and glue
    t=0
    for P in (F>0,F<=0):
        A,m=ndimage.label(P,structure=TRI); par=np.arange(m+1)
        def f(a):
            while par[a]!=a: par[a]=par[par[a]]; a=par[a]
            return a
        for a,b in [(A[-1],A[0]),(A[-1],np.roll(A[0],-1)),(A[:,-1],A[:,0]),(A[:,-1],np.roll(A[:,0],-1))]:
            ok=(a>0)&(b>0)
            for p in set(zip(a[ok].tolist(),b[ok].tolist())):
                x,y=f(p[0]),f(p[1])
                if x!=y: par[y]=x; m-=1
        t+=m
    return t
zs=[0.15,0.2,0.3,0.45,0.7,1.0]; rows=[]
for i in range(ns):
    f=fft.irfft2(fft.rfft2(rng.standard_normal((N,N)))*amp,s=(N,N)); c0=count(f); p=np.abs(fft.rfft2(f))**2*h**4/L**2     # periodogram
    low=[(p[1,0]+p[0,1]),(p[1,1]+p[-1,1]),(p[2,0]+p[0,2]),(p[1,2]+p[2,1]+p[-1,2]+p[-2,1])]
    rows.append([c0]+[count(f+z)+count(f-z)-2*c0 for z in zs]+low)
M=np.array(rows,float)
print("L=%g samples=%d nu(0)=%.5f"%(L,ns,M[:,0].mean()/L**2)); 
for j,z in enumerate(zs): d=M[:,j+1]/(2*z*z*L*L); print("  z=%.2f: nu''/2 estimate %.5f(%.5f)"%(z,d.mean(),d.std()/ns**.5))
X=np.c_[np.ones(ns),M[:,7:]]; b,res,_,_=np.linalg.lstsq(X,M[:,0],rcond=None); e=M[:,0]-X@b; C=np.linalg.inv(X.T@X); se=np.sqrt(np.diag(C@(X.T*(e*e))@X@C))
# contribution of the modes +-k to int F^2 is 2*p(k); slope of N on int F^2 restricted to these modes = b/2
for j,nm in enumerate(["|n|=1","|n|=sqrt2","|n|=2","|n|=sqrt5"]): print("  regression slope on int F_k^2, shell %s, wave length %.0f: phi/2 = %.5f(%.5f)"%(nm,L/[1,2**.5,2,5**.5][j],b[j+1]/2,se[j+1]/2))
