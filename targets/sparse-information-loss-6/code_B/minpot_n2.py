# Curated by Paata Ivanisvili
# n = 2, torus: maximize f(x_min) (mean f = 1) under Var f >= V0; W = potential of the M- or A-field, x_min = global minimum of W on the grid
import numpy as np, sys, time
from scipy.optimize import minimize
N=20; x=2*np.pi*np.arange(N)/N; X,Y=np.meshgrid(x,x,indexing='ij'); k=np.fft.fftfreq(N,1./N); KX,KY=np.meshgrid(k,k,indexing='ij'); K2=KX**2+KY**2; s=np.geomspace(3e-4,30,56); ds=np.gradient(np.log(s))*s; E=np.exp(-s[:,None,None]*K2[None])
def pot(f,kind):
    F=np.fft.fft2(f); u=np.fft.ifft2(F[None]*E).real; h=u*u if kind=='M' else np.fft.ifft2(np.fft.fft2(f[None]*u)*E).real
    return ((h-1)*(s**-.5*ds)[:,None,None]).sum(0)+2*s[0]**.5*(f*f-1)
MD=[(1,0),(0,1),(1,1),(1,-1),(2,0),(0,2),(2,1),(1,2)]
def make(a): lf=sum(a[2*j]*np.cos(m[0]*X+m[1]*Y)+a[2*j+1]*np.sin(m[0]*X+m[1]*Y) for j,m in enumerate(MD)); f=np.exp(lf-lf.max()); return f/f.mean()
def val(a,kind,V0): f=make(a); W=pot(f,kind); return -f.ravel()[W.argmin()]+20*max(0,V0-f.var())
rng=np.random.default_rng(int(sys.argv[1])); t0=time.time()
for kind in ('A','M'):
    for V0 in (.02,.2,1.):
        best=9
        for tr in range(8):
            a0=rng.normal(size=2*len(MD))*rng.choice([.2,.6,1.2]); r=minimize(val,a0,args=(kind,V0),method='Nelder-Mead',options=dict(maxiter=1200,maxfev=1200,adaptive=True)); best=min(best,r.fun)
        print('n = 2',kind,'Var >=',V0,'max f(x_min) = %.4f'%-best,'%.0fs'%(time.time()-t0),flush=True)
