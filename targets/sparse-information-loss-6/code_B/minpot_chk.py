# Curated by Paata Ivanisvili
import numpy as np, sys
from scipy.optimize import minimize
import runpy
src=open('minpot_n2.py').read().split("rng=np.random")[0]
def mod(N,ns):
    g={}; exec(src.replace("N=20;","N=%d;"%N).replace(",30,56)",",30,%d)"%ns).replace("3e-4","1e-5" if ns>60 else "3e-4"),g); return g
A=mod(20,56); val=A['val']; rng=np.random.default_rng(1); best=(9,None); np.set_printoptions(precision=4,suppress=True,linewidth=170)
for tr in range(8):
    a0=rng.normal(size=16)*rng.choice([.2,.6,1.2]); r=minimize(val,a0,args=('A',.02),method='Nelder-Mead',options=dict(maxiter=1200,maxfev=1200,adaptive=True))
    if r.fun<best[0]: best=(r.fun,r.x)
print('found',-best[0],best[1])
for N,ns in ((20,56),(40,56),(40,160),(64,160)):
    B=mod(N,ns); f=B['make'](best[1]); W=B['pot'](f,'A'); i=W.ravel().argmin(); j=np.unravel_index(i,W.shape); srt=np.sort(W.ravel()); print('N',N,'ns',ns,'f(x_min) %.4f'%f.ravel()[i],'at',(B['x'][j[0]],B['x'][j[1]]),'W min %.5f, max %.5f, var f %.4f, min f %.3f'%(W.min(),W.max(),f.var(),f.min()))
    F=np.fft.fft2(f-1); K1=np.sqrt(B['K2']); K1[0,0]=1; W1=np.fft.ifft2(F/K1).real; i1=W1.argmin(); print('    linear potential: f at its minimum %.4f'%f.ravel()[i1],' f at min W: check', 'second smallest W gap %.2e'%(srt[1]-srt[0]))
