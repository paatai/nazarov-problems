# Curated by Paata Ivanisvili
# n = 1 (periodic): can the ratio rho = |V+v|/P^ be smaller at the bottom than at an interior point?  D(x,t)=p (Poisson extension), V(x,t)= harmonic extension of T(f)  (any reasonable extension)
import numpy as np, sys
from scipy.optimize import minimize
N=128; x=2*np.pi*np.arange(N)/N; k=np.fft.fftfreq(N,1./N); s=np.geomspace(1e-5,40,220); ds=np.gradient(np.log(s))*s; cst=(1+2**-.5)/2
def field(f,kind):
    F=np.fft.fft(f); u=np.fft.ifft(F[None,:]*np.exp(-np.outer(s,k*k)),axis=1).real; f0=f.mean()
    if kind=='M': h=u*u
    else: h=np.fft.ifft(np.fft.fft(f[None,:]*u,axis=1)*np.exp(-np.outer(s,k*k)),axis=1).real
    W=((h-f0*f0)*(s**-.5*ds)[:,None]).sum(0)/np.sqrt(np.pi); return np.fft.ifft(1j*k*np.fft.fft(W)).real   # grad W
def ext(g,t): return np.fft.ifft(np.fft.fft(g)*np.exp(-t*np.abs(k))).real
def obj(par,kind,K,ts):
    a=par[:2*K]; v=par[2*K]; lf=sum(a[2*j]*np.cos((j+1)*x)+a[2*j+1]*np.sin((j+1)*x) for j in range(K)); f=np.exp(lf-lf.max()); f/=f.mean(); w=field(f,kind)+v; c=1. if kind=='M' else cst
    bottom=(np.abs(w)/(c*f*f)).max(); inner=max((np.abs(ext(w,t))/(c*ext(f,t)**2)).max() for t in ts); return bottom/inner
if __name__=="__main__": rng=np.random.default_rng(int(sys.argv[1]))
ts=(.3,.6,1.,1.5,2.5)
for kind in ((("M","A")) if __name__=="__main__" else ()):
    best=9
    for tr in range(12):
        K=3; p0=np.concatenate([rng.normal(size=2*K)*.6,[rng.normal()*1.5]]); r=minimize(obj,p0,args=(kind,K,ts),method='Nelder-Mead',options=dict(maxiter=1500,maxfev=1500,xatol=1e-4,fatol=1e-6)); 
        if r.fun<best: best=r.fun; bp=r.x
    print(kind,'min of (max bottom ratio)/(max inner ratio) = %.4f'%best,'par',np.round(bp,3))
